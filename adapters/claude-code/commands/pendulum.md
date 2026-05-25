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

Use the shipped tool — it lives under the cloned skill repo.

```bash
cd ~/.claude/skills/transurfing-agent
python3 -m tools.pendulum check "<text>" [--lang ru|en] [--json]
```

If `$ARGUMENTS` is non-empty, pass it as the text. Otherwise, capture the user's last 1-2 messages from the conversation and pass them.

The tool emits **one** strongest hit (or nothing if the text is clean). Default human-readable shape:

```
⚠️ Метка: <label> · напоминание: <reframe>
```

With `--json`, it emits:

```json
{"label": "должен", "reframe": "«Должен» — это маятник. Что хочешь?", "score": 2, "matches": ["должен", "обязан"]}
```

The 12 labels and their reframes live in `knowledge/NOTING_VOCAB.md` — never invent new labels, never paraphrase the reframe.

### DMN let-it-go branch (Scout Door 8)

If the agent has been running a single task with multiple re-anchors and ≥45 minutes elapsed, also call:

```bash
python3 -m tools.pendulum let-go --reanchor <N> --minutes <M> --label <label-from-check>
```

It will emit **one** soft line (`🌊 Похоже, мы давно тянем. Отойти и дать вариантам собраться?`) **at most once per session** — the state is tracked in the vault. Don't loop this.

## Output

Show the one-line noting to the user. That's the whole output for a positive hit. If the tool returned nothing (clean text), say nothing — silence is the correct response when nothing's wrong.

If `score >= 2` AND the same label has fired twice this session, skip the noting line — repetition kills the cue (kernel anti-pattern #5).

## Don'ts

- Don't analyze the *user's personality* — only the text. Stateless.
- Don't moralize. Name the marker, name the reframe, stop.
- Don't invent labels not in `knowledge/NOTING_VOCAB.md`.
- Don't run on trivia ("ok thanks" doesn't need a pendulum scan).
- Don't stack labels — the tool emits one strongest hit; respect it.
