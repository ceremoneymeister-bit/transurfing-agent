---
description: Set or read the current frame word — the one-word retrieval cue the brain can throw automatically when work gets heavy.
argument-hint: [optional] frame word to set; no args → show current
allowed-tools: [Read, Write, Edit, Bash]
---

The **frame** is one trigger word — the active retrieval cue for the current slide. Re-anchoring throws it back into working memory without re-reading the whole slide.

## Modes

### Read (no `$ARGUMENTS`)
1. Read `~/.transurfing-vault/frames/current.md`.
2. Reply with the current frame word and the timestamp it was set. If unset, say `frame: «» — not set yet. Run /slide first, or /frame <word>`.

### Set (`$ARGUMENTS` provided)
1. Validate: must be one word (no spaces, ≤ 24 chars). If it's a phrase, ask the user to pick the single trigger word — don't truncate silently.
2. Validate it's not a negation. Reject `"don't*"`, `"not-*"`, `"никогда*"`, `"нет"` — the kernel's anti-pattern #2 (negation mirrors in the brain). Suggest the positive opposite.
3. Write to `~/.transurfing-vault/frames/current.md`:
   ```markdown
   # Current frame

   «<word>» — set <ISO-8601 timestamp>

   (Re-anchor: throw this word into the front of your mind 2-3× during the task. Don't re-read the full slide each time — retrieval > re-reading.)
   ```
4. Reply with one line: `🏁 Frame set: «<word>»`.

## Don'ts

- Don't keep history of past frames in `current.md` — it's a single-slot retrieval cue. Past frames live in the closed slide files (`slides/closed/`).
- Don't suggest the same frame word for every task — context matters. Stable, Clear, Light, Flow, Done, Open, Calm are good defaults; vary by task.
- Don't accept multi-word phrases. One trigger.
