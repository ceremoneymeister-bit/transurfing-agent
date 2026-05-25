"""pulse — append-only JSONL attention log + weekly review.

One JSON line per substantial task: timestamp, slide, frame, reanchor count,
importance flags, closure status, one-line task summary. The log is a diary,
not a scoreboard — no streaks, no scores, no daily-completion-%.

Weekly review observes what frames were used, which pendulum-markers recurred,
how often the loop was closed vs went a different branch. Observational. Not
prescriptive.

CLI:
    python -m tools.pulse log --slide ID --frame WORD --closed ✓|partial|branch \\
        [--reanchor N] [--flag X --flag Y] [--summary "..."]
    python -m tools.pulse review [--week YYYY-Www]   # default: current week
    python -m tools.pulse review --weeks 4           # last N weeks combined
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from collections import Counter
from pathlib import Path

from ._vault import ensure_subdir, iso_now, iso_week


def _pulse_file(week: str) -> Path:
    return ensure_subdir("pulse") / f"{week}.jsonl"


def log_entry(
    slide_id: str,
    frame: str,
    closed_as: str,
    reanchor_count: int = 0,
    importance_flags: list[str] | None = None,
    summary: str | None = None,
    ts: str | None = None,
) -> Path:
    entry = {
        "ts": ts or iso_now(),
        "slide_id": slide_id,
        "frame": frame,
        "reanchor_count": int(reanchor_count),
        "importance_flags": list(importance_flags or []),
        "closed_as": closed_as,
        "summary": (summary or "").strip(),
    }
    week = iso_week()
    f = _pulse_file(week)
    with f.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return f


def _iter_entries(week: str | None, weeks: int = 1):
    pulse_dir = ensure_subdir("pulse")
    if week:
        weeks_list = [week]
    else:
        now = dt.datetime.now(dt.timezone.utc)
        weeks_list = []
        for back in range(weeks):
            when = now - dt.timedelta(weeks=back)
            weeks_list.append(iso_week(when))
    for w in weeks_list:
        f = pulse_dir / f"{w}.jsonl"
        if not f.exists():
            continue
        for line in f.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                yield json.loads(line)
            except json.JSONDecodeError:
                continue


def review(week: str | None = None, weeks: int = 1) -> str:
    """Observational summary. Never grades, never scores."""
    entries = list(_iter_entries(week, weeks))
    label = week or (f"last {weeks} week(s)" if weeks > 1 else iso_week())

    if not entries:
        return f"# Pulse review — {label}\n\n(no entries)\n"

    frames = Counter(e["frame"] for e in entries if e.get("frame"))
    closures = Counter(e.get("closed_as", "?") for e in entries)
    flags = Counter(f for e in entries for f in (e.get("importance_flags") or []))
    reanchor_avg = (
        sum(e.get("reanchor_count", 0) for e in entries) / max(len(entries), 1)
    )

    lines = [
        f"# Pulse review — {label}",
        "",
        f"_observational. {len(entries)} task(s) logged. no scores, no streaks._",
        "",
        "## Frames called",
    ]
    for word, n in frames.most_common():
        lines.append(f"- «{word}» — {n}×")
    lines += ["", "## Closure shape (the variant space delivered, not graded)"]
    for k, n in closures.most_common():
        lines.append(f"- {k}: {n}")
    if flags:
        lines += ["", "## Pendulum-markers that recurred (notice, don't fix)"]
        for f, n in flags.most_common():
            lines.append(f"- {f} — {n}×")
    lines += [
        "",
        f"## Re-anchor cadence: {reanchor_avg:.1f} per task on average.",
        "",
        "_Reading this: which frames felt true? Which markers want to be loosened?_",
        "",
    ]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="pulse", description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd", required=True)

    sp_log = sub.add_parser("log", help="append one entry to the weekly log")
    sp_log.add_argument("--slide", dest="slide_id", required=True)
    sp_log.add_argument("--frame", required=True)
    sp_log.add_argument(
        "--closed",
        dest="closed_as",
        required=True,
        choices=["realized", "partial", "branch"],
    )
    sp_log.add_argument("--reanchor", type=int, default=0)
    sp_log.add_argument("--flag", action="append", default=[])
    sp_log.add_argument("--summary", default=None)

    sp_rev = sub.add_parser("review", help="observational weekly review")
    sp_rev.add_argument("--week", default=None, help="YYYY-Www (default: current)")
    sp_rev.add_argument("--weeks", type=int, default=1, help="last N weeks")
    sp_rev.add_argument(
        "--save",
        action="store_true",
        help="also write to vault/insights/<week>.md",
    )

    args = p.parse_args(argv)

    if args.cmd == "log":
        f = log_entry(
            args.slide_id,
            args.frame,
            args.closed_as,
            reanchor_count=args.reanchor,
            importance_flags=args.flag,
            summary=args.summary,
        )
        print(f"✓ logged to {f}")
        return 0

    if args.cmd == "review":
        text = review(args.week, args.weeks)
        if args.save:
            week = args.week or iso_week()
            insights = ensure_subdir("insights") / f"{week}.md"
            insights.write_text(text, encoding="utf-8")
            print(f"✓ wrote {insights}")
        sys.stdout.write(text)
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
