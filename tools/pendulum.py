"""pendulum — lightweight pendulum/importance classifier.

Regex+scoring on agent or user text. Emits ≤1 noting label per call. Vocabulary
in knowledge/NOTING_VOCAB.md (12 labels: спешка/починка/сравнение/должен/
доделать/если-не/доказать/избегать/идеал/объясняю/шлифую/стремлюсь).

Door 8 (DMN let-it-go): when classify() is called with state hints that align
(long-running + reanchor-heavy + pendulum-hit), the let_go_door() helper emits
ONE soft line per session: «🌊 Похоже, мы давно тянем. Отойти и дать
вариантам собраться?». State is tracked in vault/frames/pendulum-state.json.

CLI:
    python -m tools.pendulum check "text to analyze"
    python -m tools.pendulum check --stdin
    python -m tools.pendulum let-go --reanchor 4 --minutes 90 \\
        [--label должен] [--reset-session]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

from ._vault import ensure_subdir, iso_now


# ── vocabulary ───────────────────────────────────────────────────────────────
# (label, reframe, list-of-regex-patterns). RU primary.
# Keep patterns word-boundary anchored to avoid false positives.

LABELS: list[tuple[str, str, list[str]]] = [
    (
        "спешка",
        "Спешка добавляет важности, не скорости. Один вдох.",
        [r"\bсроч(но|ный)\b", r"\bпоскор(ее|ей)\b", r"\bпоторопись\b",
         r"\bбыстр(ее|о)\b", r"\bуспеть\b", r"\bсейчас же\b"],
    ),
    (
        "починка",
        "Это просто баг. Ослабь хватку.",
        [r"\bобязательно (надо|должен) починить\b", r"\bдолжно работать\b",
         r"\bне может быть чтобы\b", r"\bещ(ё|е) попытка\b",
         r"\bпоследний раз попроб\w*\b"],
    ),
    (
        "сравнение",
        "Чужая дверь — чужой путь. Твоя своя.",
        [r"\bкак у \w+\b", r"\bне хуже чем\b", r"\bу других уже\b",
         r"\bдолжен был как они\b", r"\bкак (все|остальные)\b"],
    ),
    (
        "должен",
        "«Должен» — это маятник. Что хочешь?",
        [r"\bдолжен\b", r"\bобязан\b", r"\bнадо обязательно\b",
         r"\bпо-хорошему надо\b", r"\bнельзя не\b"],
    ),
    (
        "доделать",
        "Незавершённое не равно проигранному. Сон важнее.",
        [r"\bнадо до конца\b", r"\bнельзя бросить\b",
         r"\bя начал[а]? . закончу\b", r"\bосталось чуть-чуть\b",
         r"\bещ(ё|е) капельку\b"],
    ),
    (
        "если-не",
        "Стоп-кадр. Что в худшем? Обычно — урок.",
        [r"\bа вдруг\b", r"\bчто если\b", r"\bстрашно что\b",
         r"\bне получ(ится|ил)\b", r"\bпровал[июя]\w*\b"],
    ),
    (
        "доказать",
        "Кому? Сам себе ты уже знаешь.",
        [r"\bя же говорил\b", r"\bнадо показать что\b",
         r"\bдоказать\b", r"\bникто не поверит пока\b"],
    ),
    (
        "избегать",
        "Избегание — это тоже выбор, но обычно тяжёлый.",
        [r"\bпотом сделаю\b", r"\bне сейчас\b", r"\bне хочу думать\b",
         r"\bотлож[уи]\b", r"\bещ(ё|е) посмотрю\b"],
    ),
    (
        "идеал",
        "Идеал — маятник. Достаточно хорошо лучше.",
        [r"\bидеально\b", r"\bбезупречн\w*\b", r"\bкак должно быть\b",
         r"\bединственно правильн\w*\b", r"\bточно так\b"],
    ),
    (
        "объясняю",
        "Если приходится много объяснять — что-то не своё.",
        [r"\bпозволь объяснить\b", r"\bуточню что\b",
         r"\bхочу пояснить\b", r"(потому что.*){3,}"],
    ),
    (
        "шлифую",
        "Готовое побеждает идеальное. Останови шлифовку.",
        [r"\bещ(ё|е) чуть-чуть\b", r"\bпочти готов\w*\b",
         r"\bдовед[ёе]м до\b", r"\bотполиру\w*\b", r"\bпоследний штрих\b"],
    ),
    (
        "стремлюсь",
        "Чем выше важность — тем дальше цель. Амальгама.",
        [r"\bочень хочу\b", r"\bстрастно\b", r"\bлюбой ценой\b",
         r"\bне остановлюсь пока\b", r"\bво что бы то ни стало\b"],
    ),
]

_COMPILED = [
    (label, reframe, [re.compile(p, re.IGNORECASE | re.UNICODE) for p in patterns])
    for label, reframe, patterns in LABELS
]


# ── classifier ───────────────────────────────────────────────────────────────


@dataclass
class Hit:
    label: str
    reframe: str
    score: int
    matches: list[str] = field(default_factory=list)


def classify(text: str) -> Hit | None:
    """Return the single strongest pendulum-hit, or None.

    Score = number of distinct patterns that matched in this label.
    Ties broken by label order (earlier = more universal pendulum).
    """
    if not text:
        return None
    best: Hit | None = None
    for label, reframe, regexes in _COMPILED:
        matches: list[str] = []
        for rx in regexes:
            m = rx.search(text)
            if m:
                matches.append(m.group(0))
        if not matches:
            continue
        hit = Hit(label=label, reframe=reframe, score=len(matches), matches=matches)
        if best is None or hit.score > best.score:
            best = hit
    return best


def format_noting(hit: Hit, lang: str = "ru") -> str:
    if lang == "en":
        return f"⚠️ Noting: {hit.label} · reframe: {hit.reframe}"
    return f"⚠️ Метка: {hit.label} · напоминание: {hit.reframe}"


# ── DMN let-it-go door (Scout Door 8) ────────────────────────────────────────


_STATE_FILE_NAME = "pendulum-state.json"


def _state_path() -> Path:
    return ensure_subdir("frames") / _STATE_FILE_NAME


def _load_state() -> dict:
    p = _state_path()
    if not p.exists():
        return {"session": iso_now(), "let_go_emitted": False}
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return {"session": iso_now(), "let_go_emitted": False}


def _save_state(state: dict) -> None:
    _state_path().write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")


def reset_session() -> None:
    _save_state({"session": iso_now(), "let_go_emitted": False})


def let_go_door(reanchor_count: int, minutes_elapsed: int, pendulum_hit: bool) -> str | None:
    """Emit the let-it-go line if triple-align, else None.

    Triple-align thresholds (conservative — fires rarely):
        reanchor_count >= 3
        minutes_elapsed >= 45
        pendulum_hit == True
    Max one emission per session (tracked in state file).
    """
    if not (reanchor_count >= 3 and minutes_elapsed >= 45 and pendulum_hit):
        return None
    state = _load_state()
    if state.get("let_go_emitted"):
        return None
    state["let_go_emitted"] = True
    state["last_let_go_at"] = iso_now()
    _save_state(state)
    return "🌊 Похоже, мы давно тянем. Отойти и дать вариантам собраться?"


# ── CLI ──────────────────────────────────────────────────────────────────────


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="pendulum", description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd", required=True)

    sp_chk = sub.add_parser("check", help="classify a text snippet")
    sp_chk.add_argument("text", nargs="?", default=None)
    sp_chk.add_argument("--stdin", action="store_true")
    sp_chk.add_argument("--lang", choices=["ru", "en"], default="ru")
    sp_chk.add_argument("--json", action="store_true", help="emit JSON")

    sp_lg = sub.add_parser("let-go", help="emit DMN let-it-go door if triple-align")
    sp_lg.add_argument("--reanchor", type=int, required=True)
    sp_lg.add_argument("--minutes", type=int, required=True)
    sp_lg.add_argument("--label", default=None, help="if set, treats pendulum_hit=True")
    sp_lg.add_argument("--reset-session", action="store_true")

    args = p.parse_args(argv)

    if args.cmd == "check":
        text = args.text or (sys.stdin.read() if args.stdin else "")
        hit = classify(text)
        if not hit:
            if args.json:
                print(json.dumps(None))
            return 0
        if args.json:
            print(
                json.dumps(
                    {
                        "label": hit.label,
                        "reframe": hit.reframe,
                        "score": hit.score,
                        "matches": hit.matches,
                    },
                    ensure_ascii=False,
                )
            )
        else:
            print(format_noting(hit, args.lang))
        return 0

    if args.cmd == "let-go":
        if args.reset_session:
            reset_session()
        line = let_go_door(args.reanchor, args.minutes, pendulum_hit=bool(args.label))
        if line:
            print(line)
        return 0

    return 2


if __name__ == "__main__":
    sys.exit(main())
