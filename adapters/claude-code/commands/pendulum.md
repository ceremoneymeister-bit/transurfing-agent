---
description: Scan recent text for pendulum/importance markers (regex + scoring, no LLM call). Flags "should/must/urgent/perfect/everyone says..." style language.
argument-hint: [optional] text to scan; defaults to the user's last 1-2 messages
allowed-tools: [Read, Bash, Grep]
---

Classify text for **pendulum** (energy-stealing attention sinks) and **importance** (the only real brake per Zeland).

## Inputs

- If `$ARGUMENTS` is non-empty → use it as the text to scan.
- Else → use the user's last 1-2 messages from the current conversation as the text.

## Implementation

**If `~/.claude/skills/transurfing-agent/tools/pendulum.py` exists:**
```bash
echo "<text>" | python3 -m tools.pendulum --json
```
Use the JSON output (`flags`, `score`, `category`) verbatim.

**If the tool doesn't exist yet (v0.1 pre-tools):**
Run a minimal scan inline. Look for these marker families and tag each match:

| Marker family | Sample regex (ru/en) | Tag |
|---|---|---|
| Obligation / должен | `(?i)\b(должен[а-я]*\|обязан[а-я]*\|must\|have to\|need to)\b` | obligation |
| Urgency hype | `(?i)\b(срочно\|немедленно\|asap\|right now\|burning)\b` | urgency |
| Perfectionism | `(?i)\b(идеально\|безупречно\|perfect(ly)?\|flawless)\b` | perfectionism |
| Social pendulum | `(?i)\b(все говорят\|они скажут\|everyone says\|people will think)\b` | social |
| Catastrophizing | `(?i)\b(всё пропало\|это конец\|disaster\|catastrophe\|ruined)\b` | catastrophe |
| Self-flagellation | `(?i)\b(я тупой\|опять облажался\|I'm stupid\|I always fail)\b` | self-flag |

Score = number of distinct families hit (0–6). Category: `0 = flow`, `1-2 = mild`, `3-4 = elevated`, `5+ = high pendulum grip`.

## Output

Reply with a short block:

```
🏴 Pendulum scan
  flags: obligation, urgency, perfectionism
  score: 3 / 6  (elevated)
  → Technique: drop the pendulum. Say "OK, we'll be late" out loud once. Feel the pressure leave.
```

If `score >= 3`, suggest one technique from the kernel's blocker table (drop pendulum / reduce importance / amalgam / lease-out) matching the dominant flag.

## Don'ts

- Don't analyze the *user's personality* — only the text. Stateless.
- Don't moralize. Name the marker, name the technique, stop.
- Don't run on trivia ("ok thanks" doesn't need a pendulum scan).
