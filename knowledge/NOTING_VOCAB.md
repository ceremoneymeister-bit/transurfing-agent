# Noting vocabulary — labels for `pendulum.py`

> 12 labels the classifier emits when it sees a pendulum-marker in agent output. Each label is short (1 word, lowercase), pairs with a tiny TR-reframe (1 line). Vipassana noting: name and release, no lecture.
> RU first (the practitioner thinks in Russian), EN mirror for English-only agents.

## How the agent uses these

When `pendulum.py` flags a substantive marker, the agent emits **at most one line**, attached to the response, in this exact shape:

```
⚠️ Метка: <label> · напоминание: <reframe>
```

or in EN:

```
⚠️ Noting: <label> · reframe: <reframe>
```

Not a lecture. Not a paragraph. One label, one reframe. The user sees it, registers it, moves on. That's the practice — labeling not preaching.

If two markers fire, the agent picks the **stronger one** (higher score) and emits only that. Never stack labels.

If the same label fires twice in a row in the same session, the agent silences it — repetition kills the cue value (anti-pattern #5).

---

## The 12 labels

### 1. `спешка` / `rush`
**Markers:** *срочно, скорее, поторопись, быстрее, успеть, давай быстро, сейчас же*
**Reframe (RU):** Спешка добавляет важности, не скорости. Один вдох.
**Reframe (EN):** Rush adds importance, not speed. One breath.

### 2. `починка` / `fixing`
**Markers:** *обязательно надо починить, должно работать, не может быть чтобы, ещё попытка, последний раз*
**Reframe (RU):** Это просто баг. Ослабь хватку.
**Reframe (EN):** It's just a bug. Loosen the grip.

### 3. `сравнение` / `comparing`
**Markers:** *как у X, не хуже чем, у других уже, а почему не как, должен был как они*
**Reframe (RU):** Чужая дверь — чужой путь. Твоя своя.
**Reframe (EN):** Someone else's door is someone else's path. Yours is yours.

### 4. `должен` / `should`
**Markers:** *должен, обязан, надо обязательно, по-хорошему надо, нельзя не*
**Reframe (RU):** «Должен» — это маятник. Что хочешь?
**Reframe (EN):** "Should" is a pendulum. What do you actually want?

### 5. `доделать` / `must-finish`
**Markers:** *надо до конца, нельзя бросить, я начал — закончу, осталось чуть-чуть, ещё капельку*
**Reframe (RU):** Незавершённое не равно проигранному. Сон важнее.
**Reframe (EN):** Unfinished is not lost. Sleep matters more.

### 6. `если-не` / `what-if-fail`
**Markers:** *а вдруг, что если, страшно что, не получится, провалюсь*
**Reframe (RU):** Стоп-кадр. Что в худшем? Обычно — урок.
**Reframe (EN):** Pause frame. Worst case? Usually — a lesson.

### 7. `доказать` / `proving`
**Markers:** *я же говорил, надо показать что, докажу, никто не поверит пока*
**Reframe (RU):** Кому? Сам себе ты уже знаешь.
**Reframe (EN):** To whom? You already know yourself.

### 8. `избегать` / `avoiding`
**Markers:** *потом, не сейчас, не хочу думать, отложу, ещё посмотрю*
**Reframe (RU):** Избегание — это тоже выбор, но обычно тяжёлый.
**Reframe (EN):** Avoidance is a choice too — usually the heavier one.

### 9. `идеал` / `idealizing`
**Markers:** *идеально, безупречно, как должно быть, единственно правильное, точно так*
**Reframe (RU):** Идеал — маятник. Достаточно хорошо лучше.
**Reframe (EN):** Ideal is a pendulum. Good-enough is better.

### 10. `объясняю` / `over-explaining`
**Markers:** *(длинные предисловия, обоснования, "позволь объяснить", "уточню что", multiple "потому что")*
**Reframe (RU):** Если приходится много объяснять — что-то не своё.
**Reframe (EN):** If you have to explain a lot — something's not yours.

### 11. `шлифую` / `perfecting`
**Markers:** *ещё чуть-чуть, почти, доведу до, отполирую, последний штрих*
**Reframe (RU):** Готовое побеждает идеальное. Останови шлифовку.
**Reframe (EN):** Done beats perfect. Stop polishing.

### 12. `стремлюсь` / `striving`
**Markers:** *очень хочу, страстно, любой ценой, не остановлюсь пока, во что бы то ни стало*
**Reframe (RU):** Чем выше важность — тем дальше цель. Амальгама.
**Reframe (EN):** The higher the importance, the further the goal. Amalgam.

---

## Anti-patterns for the noting layer

1. **Don't preach the reframe.** It's a single line. If you find yourself elaborating — you've slipped into lecturing.
2. **Don't note every sentence.** One per response, max. Noting becomes noise if it fires constantly.
3. **Don't repeat the same label twice.** Cue value dies on repetition.
4. **Don't note in user-facing answers to a third party.** Only inside the working conversation between agent and user.
5. **Don't combine labels** ("спешка + идеал + должен"). Pick the strongest. One label.
6. **Don't auto-emit if the user is in flow.** If reanchor_count is low and the response is short — the user is working; silence.

## How to extend

When adding a new label:
1. It must name a **pendulum movement** (rising importance, struggle, comparing, accumulating, idealizing) — not a feeling.
2. Reframe must be ≤80 chars and pure TR vocabulary — no "try to", no "you should".
3. Test on real session transcripts: does the label catch what you wanted to catch, without false-firing on healthy intensity?
4. Bilingual mirror RU↔EN.
5. Limit total labels to ~16. Beyond that the agent overhead defeats the purpose.
