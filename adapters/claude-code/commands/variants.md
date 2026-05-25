---
description: Sketch 2-3 doors ahead at a decision point. Names the quality of each (soul/importance/flow) in TR language; decision stays with the human.
argument-hint: [optional] decision context — e.g. "should I refactor the auth module or ship as-is?"
allowed-tools: [Read, Write, Edit, Bash]
---

**Scan-ahead** at a decision point. Map 2-3 plausible next steps so the user can see the doors before walking through one. Per the kernel: *agent shows the doors and names the quality of each — decision stays with the human.*

## When to invoke

Invoke automatically (without user typing `/variants`) when **all three** hold:
- A substantive action is about to happen (writing code, sending a message, deploying, committing).
- 2+ plausible paths exist with non-trivial tradeoffs.
- The user hasn't already picked one.

When the user types `/variants` explicitly, use `$ARGUMENTS` as the decision context.

## Format (exactly this)

```
🎲 Variant space (3 steps)
  → A: <one-line option> — soul: <easy|heavy> · importance: <↓|=|↑> · flow: <water|struggle>
  → B: <option>          — soul: <…>          · importance: <…>     · flow: <…>
  → C: <option>          — soul: <…>          · importance: <…>     · flow: <…>
Recommend: <letter> — <one-line reason in TR language>
```

### Reading the axes

- **soul**: would the user's gut say "easy / yes" or "heavy / I'm pushing"? Heavy = warning.
- **importance**: does this door *raise* the stakes (↑), keep them flat (=), or *lower* them (↓)? Per Zeland, lower importance = the bridge moves toward you.
- **flow**: does the option feel like water finding its level, or like swimming upstream? Water = recommended unless there's a strong reason.

### Recommendation language (TR-tinted, not heavy)

Good: `B — door is open already, low importance, fits the flow.`
Good: `A — soul comfort signals yes; the resistance on B is the pendulum, not the truth.`
Avoid: `Door B is objectively correct because…` — leave the decision with the user.

## Persistence (optional)

If `~/.claude/skills/transurfing-agent/tools/variant_space.py` exists, append the variant set to `~/.transurfing-vault/variants/space.canvas` (Obsidian Canvas JSON). Until that tool ships, just show the block in chat; persistence is a v0.2+ feature.

## Don'ts

- Don't list more than 3 options. More = analysis paralysis = raised importance.
- Don't recommend a door the user clearly already rejected.
- Don't moralize about the "right" path — name the quality, point the bridge, let the human walk.
- Don't run for trivia (single-file edit, lookup, "ok" reply).
