---
description: Append one attention-pulse entry (slide+frame+importance+close-state) to this week's JSONL. Or pass "week" to summarize.
argument-hint: [optional] "week" for weekly review, otherwise close-state hint ("realized" | "partial" | "different branch")
allowed-tools: [Read, Write, Edit, Bash]
---

Log an **attention pulse** for the current task — one JSON line per task.

## Two modes

### A — append (default)

1. Determine close-state: if `$ARGUMENTS` matches `realized|partial|branch`, use it. Otherwise infer from the recent conversation (`realized` = task done as imagined; `partial` = some done; `branch` = went a different way).
2. Read the latest slide-id from `~/.transurfing-vault/slides/active/` (most recent file, by mtime; fall back to `"—"` if none).
3. Read the current frame from `~/.transurfing-vault/frames/current.md` (or `"—"` if not set).
4. Count 🏁 re-anchor lines you've seen in this conversation (or 0).
5. Call the shipped tool — it handles ISO week, UTC timestamp, JSONL append, file create:

   ```bash
   cd ~/.claude/skills/transurfing-agent
   python3 -m tools.pulse log \
     --slide '<slide-id>' \
     --frame '<frame-word>' \
     --closed realized|partial|branch \
     [--reanchor <N>] \
     [--flag <pendulum-label-from-pendulum-tool>] \
     [--summary '<one-line task summary>']
   ```

   `--flag` is repeatable (one per noting label). Leave it off if `tools.pendulum check` returned nothing.
6. If the slide was in `slides/active/`, move the matching file to `slides/closed/` with the close-state appended to the body (`mv` via Bash).
7. Reply with one line: `pulse logged → ~/.transurfing-vault/pulse/<week>.jsonl · slide closed as <state>`.

### B — week summary

If `$ARGUMENTS` starts with `week`:

```bash
cd ~/.claude/skills/transurfing-agent
python3 -m tools.pulse review [--week 2026-W21] [--weeks 4] [--save]
```

- Without `--week`, defaults to the current ISO week.
- `--weeks N` aggregates the last N weeks.
- `--save` also writes the summary to `~/.transurfing-vault/insights/<week>.md`.

The review is **observational, never prescriptive** — it shows which frames recurred, which closure shapes happened, which pendulum markers kept coming up. It does **not** score, grade, or rank. Show the markdown output inline. If user asked for it explicitly via `week`, pass `--save`.

## Don'ts

- Don't fabricate slide/frame data — if missing in the vault, write `"—"`.
- Don't rewrite past JSONL lines (append-only).
- Don't run the weekly summary unless asked (`week` keyword) — it's noisy in mid-task.
