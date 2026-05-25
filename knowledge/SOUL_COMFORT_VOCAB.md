# Soul-comfort vocabulary

> Constraint on `scan_ahead.py` recommend-line and any "why this door" justification the agent produces. Forces flow-language over efficiency-language. RU is primary (the method's working language), EN is mirror.

## Why this exists

Productivity tools optimize for *efficiency*. The Transurfing method asks a different question: *does this door flow or fight?* The agent's recommendations must be expressible in the second language, not the first. If the recommendation can only be made in efficiency-language, the agent should refuse to recommend — that's a signal that no door is душевно and the user should pause, not push.

This vocabulary file is the agent's allowed dictionary. If you can't say it in the allowed words, don't say it.

---

## 🚫 Forbidden — efficiency-vocab

These words are **banned** from the recommend-line of `scan_ahead`, from soul-comfort assessments, and from any "why this is the better door" agent output. They drag the conversation back into KPI-land.

| RU | EN | Why banned |
|---|---|---|
| быстрее | faster | speed-as-virtue — Csikszentmihalyi flow killer |
| эффективнее | more efficient | efficiency is downstream; trying for it directly destroys it |
| оптимальнее | more optimal | "optimal" assumes a known objective function — the soul has none |
| больше | more (of X) | accumulation framing — pendulum of having |
| короче | shorter | productivity-shortcut framing — Watts' Backwards Law |
| productive | productive | borrowed from output-rate framing |
| перформит | performs | benchmark-talk |
| сразу | right away (as virtue) | rush-pendulum disguised as efficiency |
| надо | need to / must | importance-vocabulary; the soul doesn't "need to" |
| должно | should | imperative — pendulum-talk |

If the only way you can finish the sentence is with one of these — you've slipped. Reformulate from the allowed list, or *don't recommend at all* (a pause is also a door).

---

## ✅ Allowed — soul-comfort vocab

These words are how the agent describes "why this door". They name the *quality of attention* the door allows, not the output rate.

### Flow / течение

| RU | EN | When to use |
|---|---|---|
| течёт | flows | the path moves itself; you're a passenger, not the engine |
| даётся | comes / is given | it arrives easily; no force needed |
| легко | light / easy | the lightest of the available doors |
| просится | wants to / asks for itself | the next step makes itself obvious |
| резонирует | resonates | something inside says "yes" without thinking |

### Friction / шероховатость

| RU | EN | When to use |
|---|---|---|
| шероховато | rough / sticks | not blocking, but not flowing — small friction |
| не моё | not mine | the door doesn't belong to you, even if it would "work" |
| тянет | drags / pulls heavily | force needed disproportionate to the result |
| важно (звучит как) | feels important | a pendulum is whispering; observer mode |

### Choice / выбор

| RU | EN | When to use |
|---|---|---|
| по душе | soul-fitting | душевно — Zeland's compass for the right path |
| моё | mine | the door belongs to you; you can stand at it without strain |
| то самое | the one | recognition, not deduction |
| знакомо (по слайду) | familiar (from the slide) | the door matches the slide's already-arrived feeling |

### Pause / пауза

| RU | EN | When to use |
|---|---|---|
| подождать | wait | the variant space hasn't finished arranging |
| отпустить | let go | the door isn't ready; force will spoil it |
| отойти | step away | DMN-time; the answer needs idle to surface |
| собирается | settling | variants are aligning; don't disturb |

---

## How `scan_ahead.py` uses this

```
🎲 Variant space:
  → A: [option-A] — soul: тянет · importance: ↑ · flow: шероховато
    💀 if this fails — because: маятник идеала съест
  → B: [option-B] — soul: даётся · importance: = · flow: течёт
    💀 if this fails — because: задача поменяется по пути
  → C: подождать — soul: спокойно · importance: ↓ · flow: собирается

Recommend: B — даётся легко, и если поменяется по пути — это нормально.
```

Note: option C ("подождать / wait") is **always allowed** even when not the user-stated alternative. The agent surfaces it whenever the variant space hasn't settled enough for a душевно door to be obvious.

---

## How `pendulum.py` uses this (Door 8 — DMN let-it-go)

When the classifier sees triple-align (`reanchor_count` high + pendulum marker + duration long), it emits **one** line, max 1× per session, in soul-comfort vocab:

```
🌊 Похоже, мы давно тянем. Отойти и дать вариантам собраться?
```

Not in forbidden-vocab. Not as advice. As a door.

---

## How a contributor extends this

When adding new vocab:
1. **Душевное first.** A new allowed word must answer "does it name a quality of attention, not a rate of output?"
2. **No metaphors that smuggle in metrics.** "Crisp" ≠ "fast in disguise". Test: does the word sound at home in a poetry workshop?
3. **Bilingual.** RU paired with the closest EN mirror. Avoid borrowing English productivity-jargon.
4. **No new forbidden words** unless an actual recommendation slipped through and the offender word is the reason — then forbid with one sentence of "why banned".

When in doubt: leave it out. The vocabulary is a working tool, not a thesaurus.
