"""frame — get/set the current active frame as a retrieval cue.

The frame is the agent's one-word anchor for the current target slide.
Stored in vault/frames/current.md as a tiny markdown file with frontmatter
so Obsidian Smart Connections / Dataview can index it.

CLI:
    python -m tools.frame set "Stable" [--slide-id ID] [--note "..."]
    python -m tools.frame get
    python -m tools.frame clear
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from ._vault import ensure_subdir, iso_now


def _frame_file() -> Path:
    return ensure_subdir("frames") / "current.md"


def set_frame(word: str, slide_id: str | None = None, note: str | None = None) -> Path:
    f = _frame_file()
    lines = [
        "---",
        f"frame: {word}",
        f"set_at: {iso_now()}",
    ]
    if slide_id:
        lines.append(f"slide_id: {slide_id}")
    if note:
        lines.append(f"note: {note}")
    lines += ["type: frame", "---", "", f"# {word}", ""]
    f.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return f


def get_frame() -> str | None:
    f = _frame_file()
    if not f.exists():
        return None
    in_fm = False
    for raw in f.read_text(encoding="utf-8").splitlines():
        if raw.strip() == "---":
            in_fm = not in_fm
            continue
        if in_fm and raw.startswith("frame:"):
            return raw.split(":", 1)[1].strip()
    return None


def clear_frame() -> bool:
    f = _frame_file()
    if f.exists():
        f.unlink()
        return True
    return False


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="frame", description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd", required=True)

    sp_set = sub.add_parser("set", help="set the active frame")
    sp_set.add_argument("word")
    sp_set.add_argument("--slide-id", default=None)
    sp_set.add_argument("--note", default=None)

    sub.add_parser("get", help="print the active frame, or nothing if unset")
    sub.add_parser("clear", help="remove the active frame")

    args = p.parse_args(argv)

    if args.cmd == "set":
        f = set_frame(args.word, args.slide_id, args.note)
        print(f"✓ frame set: «{args.word}» → {f}")
        return 0
    if args.cmd == "get":
        word = get_frame()
        if word:
            print(word)
            return 0
        print("(no active frame)", file=sys.stderr)
        return 1
    if args.cmd == "clear":
        removed = clear_frame()
        print("✓ frame cleared" if removed else "(no frame to clear)")
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
