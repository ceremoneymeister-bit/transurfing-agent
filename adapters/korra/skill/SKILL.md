---
name: transurfing
description: Управление вниманием в задачах через целевой слайд → re-anchor → закрытие петли. Метод Транссерфинга реальности (Зеланд, Тафти) плюс нейрофизиология (WOOP, implementation intentions, retrieval practice). Загружай когда пользователь начинает существенную задачу (>1 шаг или >5 мин), просит «слайд», «фрэйм», «снизь важность», «проверь маятник», «пространство вариантов», «как мне подойти к…», или когда нужно помочь выбрать дверь в развилке (work/decision).
license: MIT
metadata:
  korra:
    tags: [attention, intention, focus, transurfing, zeland, tafti, slides, woop, decision, coaching]
    triggers:
      - any substantial user task (>1 step or >5 min)
      - keywords: слайд, фрэйм, маятник, важность, пространство вариантов, косица, амальгама, душевный комфорт, фрейлинг, поток, dvers, doors, target slide, frame, pendulum
      - decision points with 2+ plausible paths
      - user reports блок / stuck / stress / over-trying
  origin: https://github.com/ceremoneymeister-bit/transurfing-agent
---

# transurfing — управление вниманием и намерением

Practical attention-management framework for working sessions. Three layers, lazy-loaded:

1. **Kernel** (~800 tokens, always in SOUL.md via adapter) — DNA-loop: 🎯 slide → 🏁 re-anchor → 🎯 close → 🌊 ТР.
2. **Full kernel** (`core/kernel.md`, ~800 tokens) — full text of the loop with examples and anti-patterns. Load this when the user asks for the full slide or you hit a slide-related blocker.
3. **Knowledge** (`knowledge/`) — primary sources (Vadim Zeland compendiums, Tafti) + `TARGET_SLIDE_DEEP.md` (neuroscience synthesis) + `TECHNIQUES.md` (18 techniques + 50 🌊 phrases). Load only on explicit request or when looking up a specific technique.

## The loop in one screen

```
1. ДО работы       → 🎯 СЛАЙД  (microformat, 3 lines by default)
2. В процессе      → 🏁 RE-ANCHOR  2-3 times max
3. ПОСЛЕ           → 🎯 ЗАКРЫТИЕ петли (реализован / частично / другая ветка)
4. КОНЕЦ ОТВЕТА    → 🌊 ТР-микрофраза (по контексту)
```

## When to use

| Trigger | Action |
|---|---|
| Substantial task (>1 step, >5 min) | Form slide — micro mode by default |
| Big task (>15 min, new territory, deploy, important conversation) | Full 8-line slide (see `core/kernel.md` → `core/protocol.md`) |
| Short question / one-line answer | Skip slide. Use 🌊 ТР only if reply is substantive. |
| After 5-7 tool calls in a row | One-line re-anchor |
| After a blocker / bug | Re-anchor + check importance (`pendulum` tool) |
| Before a new phase / external action | Re-anchor |
| Task done | Close the loop — log to `pulse` tool |
| Blocker / stress / pushing too hard | Pull a technique from `knowledge/TECHNIQUES.md` (drop importance, dissolve pendulum, amalgam) |
| Decision / dilemma | Душевный комфорт as compass; map 2-3 variants ahead with `variant_space` tool |
| Working with people | Фрейлинг (`knowledge/TECHNIQUES.md`) |
| User says: «слайд», «фрэйм», «важность», «маятник», «пространство вариантов», «косица» | Switch into method mode |

## Before starting (when loaded)

1. Read `core/kernel.md` for the full loop, the 8-line slide format, and anti-patterns.
2. Read `knowledge/TARGET_SLIDE_DEEP.md` for the neuroscience source (motor imagery, WOOP, implementation intentions, retrieval practice).
3. Read `knowledge/TECHNIQUES.md` for the 18-technique reference and the 50-phrase 🌊 ТР bank.

The vault lives at `~/.korra/transurfing-vault/` (env: `TRANSURFING_VAULT`). It's an Obsidian-compatible folder of `.md` and `.canvas` files — the user can open it in Obsidian Desktop if they want, but the agent works through the filesystem regardless.

## Tools (lazy, stdlib only)

All tools live in `tools/` next to this SKILL.md. They are pure Python stdlib — no installs required.

**Run from the skill root:**

```bash
cd ~/.korra/skills/domain/transurfing && \
python3 -m tools.<name> <subcommand> [args]
```

| Tool | Purpose | Storage |
|---|---|---|
| `pulse.py` | Append one JSON line per task (slide, frame, reanchor_count, importance_flags, closed_as). `review --week` subcommand for weekly retrospective. | `~/.korra/transurfing-vault/pulse/YYYY-Www.jsonl` |
| `pendulum.py` | Regex+scoring classifier for pendulum/importance markers in a text snippet. Returns flags + score. Pure regex, no LLM call. | stateless |
| `frame.py` | Set / get the currently active frame (one anchor word) as retrieval cue. | `~/.korra/transurfing-vault/frames/current.md` |
| `variant_space.py` | Add a node to the variant-space graph (stored as Obsidian Canvas JSON, but it's just JSON). | `~/.korra/transurfing-vault/variants/space.canvas` |

A fifth helper, `scan_ahead.py`, sketches a 2-3 step variant tree at decision points. Reactive helper — called by the agent, not the user.

**Tool status (v0.1):** the four tools are wired by the adapter and the SKILL.md but **not yet shipped** in `tools/` (project TaskList items #6-#9). Until they appear the agent runs the loop from the kernel only. As soon as the tools land in `tools/`, re-running the adapter `install.sh` pulls them in (idempotent).

## Anti-patterns (don't)

1. **Don't make the slide a script.** Result only. The path finds itself.
2. **Don't negate.** "Don't fail" mirrors to "fail". Positive phrasing.
3. **Don't over-detail.** Extra lines = importance = brake.
4. **Don't skip closing the loop.** No close = no habit (no dopamine prediction signal).
5. **Don't repeat 🌊 phrases.** Rotate by context.
6. **Don't slide for one-line answers.** Overkill.
7. **Don't preach the method.** Transurfing is a tool, not a religion.
8. **Frame ≠ "everything's fine".** A concrete trigger word the brain can throw.
9. **Re-anchor ≠ ritual.** Active retrieval, not mechanical insertion.
10. **Soft deadline with hard inner urgency** = it was actually hard. Use soft window + event gate for slow burns.

## Optional: heartbeat hook

Want a weekly pulse review? Add to `~/.korra/heartbeat.yaml`:

```yaml
- name: transurfing_weekly_review
  message: "Прогони `python3 -m tools.pulse review --week current` и пришли мне краткие выводы (3-5 строк)."
  schedule: "sunday 20:00"
  type: task
  enabled: true
```

Not auto-installed by the adapter (heartbeat is per-user).

## Author / license

Method: Vadim Zeland (*Reality Transurfing*, *Tafti*) — knowledge files retain his authorship. Adapter & framework: Dmitry Rostovtsev (ceremoneymeister). MIT license.
