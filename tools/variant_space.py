"""variant_space — append nodes/edges to Obsidian Canvas (vault/variants/space.canvas).

Canvas file is a JSON document (Obsidian Canvas 1.0 spec): {"nodes": [...], "edges": [...]}.
Open in Obsidian for the visual; works as a plain JSON map without Obsidian too.

CLI:
    python -m tools.variant_space add --question "Q?" \\
        --options "A:one-line" "B:one-line" "C:one-line" --chose B \\
        [--reason "соул-комфорт фраза"] [--premortem-a "..." --premortem-b "..."]

    python -m tools.variant_space mermaid     # print current canvas as Mermaid
"""

from __future__ import annotations

import argparse
import json
import sys
import uuid
from pathlib import Path

from ._vault import ensure_subdir, iso_now


def _canvas_file() -> Path:
    return ensure_subdir("variants") / "space.canvas"


def _load() -> dict:
    f = _canvas_file()
    if not f.exists():
        return {"nodes": [], "edges": []}
    try:
        return json.loads(f.read_text(encoding="utf-8") or "{}")
    except json.JSONDecodeError:
        return {"nodes": [], "edges": []}


def _save(canvas: dict) -> None:
    _canvas_file().write_text(json.dumps(canvas, ensure_ascii=False, indent=2), encoding="utf-8")


def _new_id() -> str:
    return uuid.uuid4().hex[:16]


def _node(text: str, x: int, y: int, color: str | None = None, width: int = 280, height: int = 80) -> dict:
    n = {"id": _new_id(), "type": "text", "text": text, "x": x, "y": y, "width": width, "height": height}
    if color:
        n["color"] = color
    return n


def _edge(from_id: str, to_id: str, label: str | None = None) -> dict:
    e = {"id": _new_id(), "fromNode": from_id, "toNode": to_id, "fromSide": "right", "toSide": "left"}
    if label:
        e["label"] = label
    return e


# Obsidian Canvas color codes: 1=red, 2=orange, 3=yellow, 4=green, 5=cyan, 6=purple
# Convention:
#   chosen path = green ("4")
#   considered-not-chosen = yellow ("3")
#   wait/pause = cyan ("5")
COLOR_CHOSEN = "4"
COLOR_CONSIDERED = "3"
COLOR_WAIT = "5"


def add_variant(
    question: str,
    options: list[tuple[str, str]],
    chose: str,
    reason: str | None = None,
    premortems: dict[str, str] | None = None,
) -> tuple[Path, str]:
    """Add a question-node + option-nodes + edges to the canvas.

    Returns (canvas_path, question_node_id).
    """
    canvas = _load()

    # find next vertical slot for this question (stack downward)
    existing_y = [n.get("y", 0) for n in canvas["nodes"]]
    base_y = (max(existing_y) + 200) if existing_y else 0

    q_text = f"### {question}\n_asked: {iso_now()}_"
    q_node = _node(q_text, x=0, y=base_y, color="6", width=320, height=80)
    canvas["nodes"].append(q_node)

    for i, (key, text) in enumerate(options):
        is_chosen = (key == chose)
        is_wait = key.lower() in ("c", "wait", "пауза", "подождать") and not is_chosen
        color = COLOR_CHOSEN if is_chosen else (COLOR_WAIT if is_wait else COLOR_CONSIDERED)

        body = f"**{key}.** {text}"
        if premortems and key in premortems and premortems[key]:
            body += f"\n\n💀 if this fails: {premortems[key]}"
        if is_chosen and reason:
            body += f"\n\n✅ chose because: {reason}"

        opt_node = _node(body, x=400, y=base_y + (i * 140), color=color, width=360, height=120)
        canvas["nodes"].append(opt_node)

        canvas["edges"].append(_edge(q_node["id"], opt_node["id"], label=("CHOSE" if is_chosen else None)))

    _save(canvas)
    return _canvas_file(), q_node["id"]


def to_mermaid() -> str:
    canvas = _load()
    if not canvas.get("nodes"):
        return "graph LR\n  empty[\"(no variants yet)\"]\n"
    id_to_label: dict[str, str] = {}
    lines = ["graph LR"]
    for n in canvas["nodes"]:
        nid = n["id"][:8]
        text = (n.get("text") or "").splitlines()[0][:60].replace('"', "'")
        id_to_label[n["id"]] = nid
        color = n.get("color")
        marker = ""
        if color == COLOR_CHOSEN:
            marker = ":::chosen"
        elif color == COLOR_WAIT:
            marker = ":::wait"
        elif color == COLOR_CONSIDERED:
            marker = ":::considered"
        lines.append(f'  {nid}["{text}"]{marker}')
    for e in canvas["edges"]:
        a = id_to_label.get(e["fromNode"])
        b = id_to_label.get(e["toNode"])
        if a and b:
            label = e.get("label")
            arrow = f' -- "{label}" --> ' if label else " --> "
            lines.append(f"  {a}{arrow}{b}")
    lines += [
        "  classDef chosen fill:#c8e6c9,stroke:#388e3c;",
        "  classDef wait fill:#b2ebf2,stroke:#0097a7;",
        "  classDef considered fill:#fff9c4,stroke:#fbc02d;",
    ]
    return "\n".join(lines) + "\n"


def _parse_option(s: str) -> tuple[str, str]:
    if ":" not in s:
        raise argparse.ArgumentTypeError(f"option must be 'KEY:text', got: {s!r}")
    key, text = s.split(":", 1)
    return key.strip(), text.strip()


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="variant_space", description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd", required=True)

    sp = sub.add_parser("add", help="append a variant question + options to the canvas")
    sp.add_argument("--question", required=True)
    sp.add_argument("--options", nargs="+", required=True, type=_parse_option,
                    help='one or more KEY:"one-line text"')
    sp.add_argument("--chose", required=True, help="the KEY of the chosen option")
    sp.add_argument("--reason", default=None, help="one line in soul-comfort vocab (forbidden: efficiency-words)")
    sp.add_argument("--premortem", action="append", default=[],
                    help='KEY=text — premortem per option. Repeatable.')

    sub.add_parser("mermaid", help="print current canvas as Mermaid")
    sub.add_parser("show", help="print canvas JSON")

    args = p.parse_args(argv)

    if args.cmd == "add":
        premortems = {}
        for pm in args.premortem:
            if "=" in pm:
                k, v = pm.split("=", 1)
                premortems[k.strip()] = v.strip()
        f, qid = add_variant(args.question, args.options, args.chose, args.reason, premortems)
        print(f"✓ added question {qid[:8]} → {f}")
        return 0

    if args.cmd == "mermaid":
        sys.stdout.write(to_mermaid())
        return 0

    if args.cmd == "show":
        print(json.dumps(_load(), ensure_ascii=False, indent=2))
        return 0

    return 2


if __name__ == "__main__":
    sys.exit(main())
