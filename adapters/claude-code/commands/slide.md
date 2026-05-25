---
description: Form a target slide for the current task (micro by default, full for >15-min work). Writes to ~/.transurfing-vault/slides/active/.
argument-hint: [optional] short hint about the task — e.g. "fixing the auth bug" or "full" to force the 8-line version
allowed-tools: [Read, Write, Edit, Bash]
---

Form a **target slide** for the current task per the transurfing-agent kernel.

## Mode selection

- Default → **micro slide** (3 lines: result · frame · if-then). Use for >1 tool-call or >5-min work.
- If the user passed `full` in `$ARGUMENTS`, OR the task is >15 min / new territory / a deploy / an important external action → **full 8-line slide** (vision · sound · body · emotion · slide-word · frame · obstacle · if-then). Lazy-read `~/.claude/skills/transurfing-agent/core/protocol.md` for the template.

## Workflow

1. Reflect the current task back in one sentence (use `$ARGUMENTS` as the hint).
2. Draft the slide following the kernel's rules:
   - **Result, not script.** "System is stable", not "I'm debugging".
   - **Inside the picture.** First-person motor imagery.
   - **Positive phrasing.** No "don't fall" — say "I stand firm".
   - **Frame = one trigger word.** Single noun/adjective the brain can throw automatically.
   - **Light.** If the user shows resistance → use amalgam: "everything will sort itself out".
3. Show the slide to the user in the chat — pretty-formatted, exactly as the kernel specifies.
4. Persist it: write a markdown file to `~/.transurfing-vault/slides/active/$(date +%Y-%m-%d_%H%M)_<slug>.md` with the slide body, a `task:` line, and a `created:` timestamp. Use the Bash tool to make the directory if it doesn't exist.
5. Set the frame: append/update `~/.transurfing-vault/frames/current.md` with the single frame word and a one-line timestamp.

## Output to the user

After writing the file, end with:

```
Slide written → ~/.transurfing-vault/slides/active/<filename>.md
Frame set → «<word>»
```

Then continue with the actual task. The slide is a starting position, not the work itself.

## Don'ts

- Don't make the slide for trivia (one-line answer, lookup) — overkill.
- Don't preach the method.
- Don't repeat the previous frame word verbatim — pick a fresh trigger.
