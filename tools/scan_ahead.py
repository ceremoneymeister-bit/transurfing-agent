"""scan_ahead — format a 2–3-step variant scan with premortem and soul-comfort vocab.

The agent assembles soul/importance/flow assessments + premortem-per-option,
and scan_ahead formats them into the canonical output. Hard-checks the
recommend-line against the soul-comfort vocab (refuses to emit if forbidden
efficiency-words are present).

NOT a decision-maker. NOT an option-generator. Just a formatter + linter
that enforces the disciplines from kernel.md.

CLI:
    python -m tools.scan_ahead format <json-options-file>
        # JSON shape:
        # {
        #   "question": "…",
        #   "options": [
        #     {"key":"A","text":"…","soul":"тянет","importance":"↑","flow":"шероховато",
        #      "premortem":"маятник идеала съест"},
        #     {"key":"B","text":"…","soul":"даётся","importance":"=","flow":"течёт",
        #      "premortem":"задача поменяется по пути"},
        #     {"key":"C","text":"подождать","soul":"спокойно","importance":"↓","flow":"собирается"}
        #   ],
        #   "recommend": {"key":"B","reason":"даётся легко, и если поменяется по пути — это нормально"}
        # }

    python -m tools.scan_ahead lint --reason "X is more efficient"
        # exits 1 if the reason uses forbidden vocab
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

# Forbidden efficiency-vocab (RU + EN). If present in the recommend-line, refuse.
FORBIDDEN = [
    # RU
    r"\bбыстрее\b", r"\bэффективнее\b", r"\bоптимальнее\b",
    r"\bбольше\b", r"\bкороче\b", r"\bперформ\w*\b",
    r"\bсразу\b", r"\bнадо\b", r"\bдолжно\b",
    # EN
    r"\bfaster\b", r"\bmore efficient\b", r"\boptimal\b",
    r"\bmore\b", r"\bshorter\b", r"\bproductive\b",
    r"\boptimi[sz]e\b",
]
_FORBIDDEN_RX = [re.compile(p, re.IGNORECASE | re.UNICODE) for p in FORBIDDEN]


def lint_reason(reason: str) -> list[str]:
    """Return list of forbidden tokens found, empty if clean."""
    if not reason:
        return []
    bad: list[str] = []
    for rx in _FORBIDDEN_RX:
        m = rx.search(reason)
        if m:
            bad.append(m.group(0))
    return bad


def format_scan(spec: dict) -> str:
    """Render the canonical scan_ahead block."""
    q = spec.get("question", "").strip()
    options = spec.get("options") or []
    rec = spec.get("recommend") or {}

    if len(options) > 3:
        raise ValueError(
            "scan_ahead caps at 3 options (anti-paralysis). "
            "Drop weak ones or wrap them as 'C: подождать'."
        )

    lines = ["🎲 Variant space:"]
    if q:
        lines.append(f"  Q: {q}")

    for opt in options:
        key = opt.get("key", "?")
        text = opt.get("text", "")
        soul = opt.get("soul", "—")
        imp = opt.get("importance", "—")
        flow = opt.get("flow", "—")
        pm = (opt.get("premortem") or "").strip()
        lines.append(f"  → {key}: {text}")
        lines.append(f"     • soul: {soul} · importance: {imp} · flow: {flow}")
        if pm:
            lines.append(f"     💀 if this fails — because: {pm}")
        elif key.lower() not in ("c", "wait", "подождать", "пауза"):
            # premortem REQUIRED for non-wait options (kernel discipline)
            lines.append(f"     ⚠️ missing premortem — add one before recommending")

    if rec:
        rk = rec.get("key", "?")
        reason = rec.get("reason", "").strip()
        bad = lint_reason(reason)
        if bad:
            lines.append("")
            lines.append(
                f"⛔ recommend-line uses forbidden efficiency-vocab: {bad}. "
                "Rewrite in soul-comfort vocab (knowledge/SOUL_COMFORT_VOCAB.md) "
                "or pause instead of recommending."
            )
        else:
            lines.append("")
            lines.append(f"Recommend: {rk} — {reason}")

    lines.append("")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="scan_ahead", description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd", required=True)

    sp = sub.add_parser("format", help="format a scan from a JSON spec file (or '-' for stdin)")
    sp.add_argument("spec_file")

    sl = sub.add_parser("lint", help="check a recommend-line for forbidden efficiency-vocab")
    sl.add_argument("--reason", required=True)

    args = p.parse_args(argv)

    if args.cmd == "format":
        MAX_INPUT_BYTES = 1_048_576  # 1 MB — scan specs are tiny; reject obviously-pathological inputs.
        if args.spec_file == "-":
            raw = sys.stdin.read(MAX_INPUT_BYTES + 1)
        else:
            raw = Path(args.spec_file).read_text(encoding="utf-8")
        if len(raw) > MAX_INPUT_BYTES:
            print(f"⛔ spec exceeds {MAX_INPUT_BYTES} bytes — refusing.", file=sys.stderr)
            return 1
        try:
            spec = json.loads(raw)
        except (json.JSONDecodeError, RecursionError, ValueError) as e:
            print(f"⛔ invalid spec: {e}", file=sys.stderr)
            return 1
        if not isinstance(spec, dict):
            print(f"⛔ spec must be a JSON object, got {type(spec).__name__}", file=sys.stderr)
            return 1
        try:
            sys.stdout.write(format_scan(spec))
            return 0
        except (ValueError, RecursionError, TypeError, KeyError) as e:
            print(f"⛔ {e}", file=sys.stderr)
            return 1

    if args.cmd == "lint":
        bad = lint_reason(args.reason)
        if not bad:
            print("✓ clean (soul-comfort vocab respected)")
            return 0
        print(f"⛔ forbidden efficiency-vocab present: {bad}", file=sys.stderr)
        return 1

    return 2


if __name__ == "__main__":
    sys.exit(main())
