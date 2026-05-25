# Knowledge — Index

> Lazy-loadable layer. Agents read these only on explicit user request or when the kernel/protocol references them. Do not pull into context by default.

## Primary working files (start here)

| File | Size | What it is |
|---|---|---|
| `TARGET_SLIDE_DEEP.md` | 34 KB | ⭐ The single deepest source. 7 Zeland principles + 5 layers of neuroscience + 6 templates + soft-window vs hard-deadline + life-goal section. Pull when the user asks about target slides, WOOP, implementation intentions, or how the method works. |
| `TECHNIQUES.md` | 18 KB | 18 techniques (importance, pendulums, frailing, transmutation, observer, amalgam, Tafti's pigtail, soul comfort, …) + bank of 50 micro-phrases for the 🌊 end-of-reply pulse. Pull when the user hits a blocker or asks for a technique. |
| `SOUL_COMFORT_VOCAB.md` | ~3 KB | Constraint dictionary for the agent's recommend-line in `scan_ahead.py`. Forbidden words (efficiency-vocab) and allowed words (flow-vocab). RU primary + EN mirror. Pull when wiring or reviewing scan_ahead or any "why this door" output. |
| `NOTING_VOCAB.md` | ~3 KB | 12 labels for `pendulum.py` (rush / fixing / comparing / should / must-finish / what-if-fail / proving / avoiding / idealizing / over-explaining / perfecting / striving) each with a one-line TR reframe. RU + EN. Pull when wiring pendulum or extending its vocabulary. |

## Source compendiums (Vadim Zeland, Russian originals)

These are condensed reading notes from the originals. Pull only when the user wants depth on a specific book.

| File | Source book | Pull when |
|---|---|---|
| `1. Конспект - 5 ступеней.txt` | *Reality Transurfing I-V* | User wants the canonical method foundation: variant space, pendulums, importance, intention, frailing, coordination |
| `2. Конспект - Апокрифический Трансерфинг.txt` | *Apocryphal Transurfing* | Extensions and refinements beyond the original five |
| `3. Конспект - Взлом техногенной системы.txt` | *Hacking the Technogenic System* | Practical autonomy techniques in modern systems |
| `4. Конспект - Практический курс Трансерфинга за 78 дней.txt` | *Practical 78-day Course* | Day-by-day systematic implementation; useful when the user wants a structured practice plan |
| `6. ТРАНЗАКЦИЯ (Путешествие в Пространстве вариантов).txt` | *Transaction* | Advanced practice in the variant space |
| `Конспект - Тафти Жрица.txt` | *Tafti the Priestess* | The Tafti method — moving the next frame instead of fighting the current |
| `Конспект - Способы активации Косицы.txt` | *Pigtail Activation Methods* | Specific techniques for the Tafti "pigtail" intention channel |
| `Личная безопасность и свобода в техногенной системе.txt` | *Personal Safety and Freedom* | Boundaries, autonomy, navigating systemic pressure |
| `Сновидения наяву.txt` | *Waking Dreams* | Supporting technique — directed imagination and the awake state |
| `!!! РЕЗЮМЕ 5 ступеней + Взлом техногенной системы !!!.txt` | Combined digest | Compressed summary of the two main bodies — useful as a quick read |

## How an agent uses this

```
1. Default state: agent has core/kernel.md in context, knows where this index is.
2. User asks "what's a pendulum?" → agent pulls TECHNIQUES.md, finds the section, answers, doesn't keep the whole file.
3. User asks "show me the deep version of target slide" → agent pulls TARGET_SLIDE_DEEP.md.
4. User asks "what does Tafti say about X?" → agent pulls one compendium .txt, searches, answers.
5. After answering, the agent drops the file from working context (the index entry stays).
```

For non-Claude runtimes without selective context loading, use the stdlib BM25 search shipped alongside (see `adapters/<name>/` for the search command).

## Attribution

All source compendiums are reading notes from Vadim Zeland's published works. Originals: Russian-language editions, primarily 2004–2017. This project does not redistribute the original books — only condensed notes for educational use. Buy the originals to support the author.

## What NOT to do with this layer

- Don't load `.txt` files into the agent's persistent context — they're large and pulled on demand.
- Don't translate the compendiums on the fly during a session — translate offline and store under `knowledge/en/` if needed.
- Don't paraphrase Zeland's wording when quoting in user-facing answers — attribute the source.
- Don't treat the knowledge as scripture. The agent's job is to make the *practice* work, not to defend the *theory*.
