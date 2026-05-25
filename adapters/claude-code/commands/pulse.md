---
description: Append one attention-pulse entry (slide+frame+importance+close-state) to this week's JSONL. Or pass "week" to summarize.
argument-hint: [optional] "week" for weekly review, otherwise close-state hint ("realized" | "partial" | "different branch")
allowed-tools: [Read, Write, Edit, Bash]
---

Log an **attention pulse** for the current task — one JSON line per task.

## Two modes

### A — append (default)
1. Determine close-state: if `$ARGUMENTS` matches `realized|partial|different|drop`, use it. Otherwise infer from the recent conversation (`realized ✓` = task done as imagined; `partial` = some done; `different branch` = went another way).
2. Build the JSON record. Required keys (snake_case):
   ```json
   {"ts":"<ISO-8601>","slide":"<one-line>","frame":"<word>","reanchor_count":<int>,"importance_flags":[],"closed_as":"<realized|partial|different|drop>","task":"<one-line>"}
   ```
   - `slide` and `frame` come from `~/.transurfing-vault/slides/active/` (latest file) and `~/.transurfing-vault/frames/current.md`. Fall back to "—" if not set.
   - `reanchor_count`: count of 🏁 re-anchor lines seen in this conversation, or 0.
   - `importance_flags`: leave `[]` for v0.1 (until `pendulum.py` exists; once written, call `python -m tools.pendulum` on the recent task text).
3. Append one line to `~/.transurfing-vault/pulse/$(date -u +%Y-W%V).jsonl` (ISO week, UTC). Create the file if missing.
4. If the slide was in `slides/active/`, **move** the matching file to `slides/closed/` with the close-state appended to the body. Use `git mv`-style logic with `mv` via Bash.
5. Reply with one line: `pulse logged → ~/.transurfing-vault/pulse/<file>.jsonl · slide closed as <state>`.

### B — week summary
If `$ARGUMENTS` starts with `week`:
1. Read the current week's JSONL (`pulse/$(date -u +%Y-W%V).jsonl`).
2. Compute: total pulses · % closed as `realized` vs `partial` vs `different` · most-used frame word · average `reanchor_count` · top 3 most-flagged importance markers (if any).
3. Write a markdown summary to `~/.transurfing-vault/insights/$(date -u +%Y-W%V).md` (overwrite if exists — it's a snapshot).
4. Show the summary inline to the user.

## Don'ts

- Don't fabricate slide/frame data — if missing in the vault, write `"—"`.
- Don't rewrite past JSONL lines (append-only).
- Don't run the weekly summary unless asked (`week` keyword) — it's noisy in mid-task.
