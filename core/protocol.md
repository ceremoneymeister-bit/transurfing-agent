# transurfing protocol — full workflow (~2K tokens, lazy-load)

> Pulled on trigger from the kernel. The agent loads this when the task is large, the user says "full slide", or when extended templates / anti-patterns / WOOP are needed.

## When the full slide instead of the micro

Use the 8-line full slide if any of:
- the task will run for more than ~15 minutes,
- it's new territory (no prior pattern in this codebase or for this user),
- it's an important external action (deploy, message to a client, irreversible change),
- the user asked for it explicitly,
- the micro-slide failed and the agent feels itself slipping into a pendulum (importance rising).

Otherwise — kernel-level micro-slide is enough.

## Full slide — 8 lines

```
🎯 TARGET SLIDE
━━━━━━━━━━━━━━━━
👁  See:        [a concrete image, from inside the picture]
🎧  Hear:       [sound, silence, voice — what's audible at the result]
✋  Body:       [posture, breath, hand-feel — embodied detail]
💓  Emotion:    [one word — "steady", "warm", "settled"]
🔮  Slide-word: «[affirmation in the present tense]»
🏁  Frame:      «[one anchor word]»
🧱  Obstacle:   [the main thing that could derail]
🛡  If X → Y:   [an implementation intention — Gollwitzer-style if-then]
━━━━━━━━━━━━━━━━
```

The four sensory layers + emotion encode the result multimodally — motor imagery (Jeannerod), emotional tagging (amygdala → hippocampus), embodied cognition. The slide-word is a single dual-coded retrieval cue (Paivio + Tulving). The frame is the *shortest* possible cue the brain can throw automatically when attention slips.

The obstacle + if-then is the WOOP closer (Oettingen, NYU): the slide is held to reality by naming the most likely derailment and pre-deciding the response. Without WOOP the slide drifts into fantasy.

## Six ready templates

### Template — Bug
```
🎯 See: green test suite, the log line that used to fail now passes
🎧 Hear: silence — no exception, no retry storm
✋ Body: hands off the keyboard, leaning back
💓 Emotion: clean
🔮 Slide-word: «System is stable.»
🏁 Frame: «Stable»
🧱 Obstacle: tunneling on the symptom, not the cause
🛡 If 3 retries don't fix → step back, write what I assume, verify each
```

### Template — Feature
```
🎯 See: user completes the flow end-to-end, no warnings in console
🎧 Hear: one happy-path demo, no questions from the user mid-flow
✋ Body: relaxed shoulders, fingers light
💓 Emotion: clear
🔮 Slide-word: «It works simply.»
🏁 Frame: «Simple»
🧱 Obstacle: scope creep — "while I'm here, let me also…"
🛡 If I start touching unrelated code → close that file, return to slide
```

### Template — Working with a person
```
🎯 See: the person leaves the conversation lighter than they came
🎧 Hear: their tone softens, my tone stays even
✋ Body: open posture, slow breath
💓 Emotion: warm
🔮 Slide-word: «They're at ease.»
🏁 Frame: «Ease»
🧱 Obstacle: defensiveness, trying to "win" the point
🛡 If I feel I'm proving something → frailing — what raises their significance here?
```

### Template — Refactor
```
🎯 See: diff is small, each chunk obviously cleaner, tests green
🎧 Hear: no questions like "why did this change?"
✋ Body: light edits, no surgery
💓 Emotion: tidy
🔮 Slide-word: «Cleaner, not different.»
🏁 Frame: «Clean»
🧱 Obstacle: rewriting instead of refactoring
🛡 If a chunk grows beyond ~20 lines of new code → revert, split the slide
```

### Template — Audit / review
```
🎯 See: a short list of real findings, each with one-line fix
🎧 Hear: the author says "yes, I see it"
✋ Body: reading, not typing
💓 Emotion: precise
🔮 Slide-word: «Real issues only.»
🏁 Frame: «Precise»
🧱 Obstacle: nitpicking taste preferences as "issues"
🛡 If a finding can't show a concrete user-visible impact → drop it
```

### Template — Night / long unattended run
```
🎯 See: in the morning, a short clean summary of what was done
🎧 Hear: no error pings overnight
✋ Body: I sleep
💓 Emotion: trusting
🔮 Slide-word: «It works while I sleep.»
🏁 Frame: «Calm»
🧱 Obstacle: scope grows beyond what's safe to do without supervision
🛡 If a task touches production / shared state → stop, leave a note, don't act
```

## Scan-ahead — agent's look-into-the-variant-space

When the agent is about to take a substantial action and there are 2+ plausible paths, it briefly maps 2–3 steps ahead and *names the quality of each door* in flow-vs-struggle language. This is not "pick the best by metrics". It's "show the doors, name their quality, let the human choose".

```
🎲 Variant space (3 steps):
  → A: [one-line option]
     • Soul:       [light / heavy / heavy-but-it's-the-real-one]
     • Importance: [low / equal / inflated]
     • Flow:       [water / wading / fighting current]
  → B: [one-line option]
     • Soul:       …
     • Importance: …
     • Flow:       …
  → C: [one-line option]
     • Soul:       …
     • Importance: …
     • Flow:       …

Recommend: [B] — [one-line reason in TR language, e.g. "lightest door with movement; A is the perfectionist pendulum, C is a pause"]
```

The recommendation is *advisory*. The human picks. If they pick differently, the agent doesn't argue. If they pause — that itself is a valid door.

When NOT to scan-ahead: trivial choices, urgent fires, when the user is in a deep-work flow and a scan would interrupt. The scan is for *decision points*, not every action.

## Extended blocker techniques (10)

| Situation | Technique | One-line essence |
|---|---|---|
| Bug won't yield | **Reduce importance** | "It's just a bug. Loosen the grip." |
| Client conflict | **Soft extinguishing** | Visualize the other person at ease. Mirror your tone to that. |
| Deadline pressure | **Drop the pendulum** | "OK, we'll be late." → pressure leaves. Then act from calm. |
| Infinite loop | **Flow of variants** | Stop. Let the solution arrive. Sleep on it if possible. |
| Self-criticism | **Inversion** | Mistake → lesson. Name the unique strength the mistake reveals. |
| Burnout | **Lease yourself out** | "I consciously choose this." Conscious choice returns agency. |
| Heavy slide | **Amalgam** | "Everything will sort itself out." Used when the slide feels forced. |
| Conflicting priorities | **Soul comfort** | Ask: which door feels lighter? That's the compass. |
| Outside-the-window event | **Coordination** | Treat the event as in-your-favor — even when it's not obviously so. Removes friction. |
| Importance creep | **Observer** | Step back from the action; watch yourself as if from outside. Importance dissolves under observation. |

## Soft window vs hard deadline (anti-pattern)

For slow-burn slides (platform, life goals, multi-week features) — never use a calendar deadline. Use:

1. **Soft window** ("4–6 weeks") — gives prospection enough to anchor without becoming a pendulum.
2. **Event gate** ("ready when I can demo without caveats") — the actual completion criterion.
3. **Amalgam** ("if it slips, it slips") — applied with felt sincerity, not as a verbal pacifier.

Test: what do you feel the day before a "soft" target if you'd miss it? Anxiety = it was hard, you lied to yourself. Calm "we keep going" = it was soft for real.

## Closing the loop (dopamine consolidation)

One line in the final reply and in the session log:
```
🎯 Slide: realized ✓   (or: partial / went a different branch)
```

The brain needs the "pattern worked" prediction reward (Schultz) for the habit to consolidate. Without closing, the slide-protocol stays a verbal ritual. With consistent closing for 3–4 weeks, it becomes a reflex — the slide forms automatically at the start of substantial work.

"Went a different branch" is fully valid. It's not a failure — it's the variant space delivering a door you didn't see at slide-time.

## Anti-patterns (14)

1. Slide as script (write what you'll *do*) instead of result (write what you *have*).
2. Negation ("don't fail") — the mirror reflects "fail".
3. Over-detail — extra lines = importance = brake. Minimum that works.
4. Skipping close-loop — habit doesn't form. The single most common skill killer.
5. Repeating 🌊 phrases — they lose their cue value. Rotate by context.
6. Sliding for trivial questions — overkill, breaks the lightness.
7. Preaching the method — Transurfing is a tool, not a religion. Don't evangelize.
8. Frame as "everything's fine" — a trigger word must be *concrete*, throwable by the brain on autopilot.
9. Re-anchor as ritual — active retrieval only. Mechanical re-paste does nothing for memory.
10. Detail-as-importance — beautifully crafted slides become idols. Ugly working slides beat polished dead ones.
11. Hard inner deadline under soft language — the anxiety test catches this.
12. Slide chosen by analysis ("what's the best target?") — slides come from the soul, not the spreadsheet. If you have to reason, you're picking a pendulum.
13. Treating "went a different branch" as failure — it's the variant space working.
14. Loading knowledge/ by default — the protocol is supposed to be light. Knowledge is on demand.

## Where to go deeper

- `knowledge/TARGET_SLIDE_DEEP.md` — full Zeland + Tafti synthesis + neuroscience table + section XIV on life goals
- `knowledge/TECHNIQUES.md` — 18 techniques + bank of 50 🌊 phrases
- `knowledge/*.txt` — 10 source compendiums (Russian originals)
