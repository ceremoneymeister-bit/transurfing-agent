# Contributing

Thanks for the interest. `transurfing-agent` is small on purpose and tries to stay that way — the discipline of *not* growing in the wrong directions is part of what the project is for.

Before opening a PR, read [`core/protocol.md` → Non-features section](core/protocol.md). It names the kinds of features we will not accept, with reasons. PRs that add them will be closed without discussion.

## Quick orientation

- **Tools** are pure Python stdlib in `tools/`. No external dependencies; if you'd need one, it's the wrong tool.
- **Adapters** live in `adapters/<runtime>/` and wire the kernel into a specific AI runtime (Korra, Claude Code, future). Each adapter follows the contract in [`ARCHITECTURE.md`](ARCHITECTURE.md) — kernel injection, vault provisioning, tool registration.
- **Knowledge** lives in `knowledge/` and is **lazy-loaded** — never grow the agent's persistent context.
- **`docs/learn/`** files are *just-in-time*, ≤90 s read, one working move per file, bilingual (EN + RU mirror).

## What kinds of contributions land easily

### A new adapter

If you want `transurfing-agent` to work for Cursor / Aider / Continue / your own runtime:

1. Read [`ARCHITECTURE.md → Adapter contract`](ARCHITECTURE.md) — five mandatory behaviors, listed.
2. Mirror the structure of an existing adapter (`adapters/claude-code/` is the most generic). Required files: `install.sh`, `kernel-injection.md`, `tools-registration.md`, `README.md`.
3. Adapter **must not** mutate runtime settings or hooks without explicit user opt-in.
4. Adapter **must** provide a sandbox-friendly install (env-override for every host path it writes to — vault, skill dir, command dir, kernel location).
5. Adapter installer **must be idempotent** — re-running gives the same state, no duplicated kernel blocks.

### A new `docs/learn/` micro-explainer

Hits the user at moment-of-need, not as a pushed lesson.

Format: ≤90 s read (~300-500 words). One concept per file. One working move the reader can do today. Bilingual (`name.md` + `name.ru.md`), cross-linked at the bottom. **No metrics in examples.** No "do this 3× a day for 7 days" — reinforces the wrong frame.

Add to the index in `docs/learn/README.md` with a one-line "when the agent uses it" trigger.

### A bug fix

Open an issue first if it's structural; just open a PR if it's local. Keep the diff narrow — bug fixes don't need surrounding cleanup.

### A new Scout door (extending the method)

The seven doors from the initial Variant Scout pass shipped in v0.1. New doors land via:

1. A short note in the PR description naming the door, the source (paper / book / existing OSS), and the TR-filter quality (does this feel like a flow door or a pendulum door?).
2. Integration in the right layer — kernel only if structurally load-bearing, otherwise protocol or knowledge.
3. **Don't grow the kernel past ~1000 tokens** without a separate discussion. Sweller's cognitive-load-theory-on-LLMs shows threshold effects; we want headroom.

## What kinds of contributions will be refused

- **Gamification of any kind** — streaks, scores, daily-completion bars, leaderboards, ranks, "you've completed N% of your week". Refused on sight. See [`docs/learn/no-gamification.md`](docs/learn/no-gamification.md) for the why.
- **Push notifications, nudges, "reminder to stay on track" features.** Same anti-pattern.
- **A dashboard** that surfaces "your attention metrics over time" as a UX surface. The vault belongs to the user; the agent reads from it to do better work, not to evaluate the user.
- **Esoteric drift in user-facing copy.** The method is Russian-origin and uses Zeland's vocabulary internally (маятник, фрэйм, амальгама). User-facing copy should *use* the vocabulary, not *evangelize* it. If your PR adds messianic phrasing about Transurfing, it'll be asked to tone down.
- **External dependencies in `tools/`.** `requirements.txt` should never exist in this repo. If you genuinely need a library, it's a sign the tool is doing too much.
- **Hardcoded paths** in adapter installers. Everything that writes to the host filesystem must be env-overridable.

## Code style

- Python: stdlib only, type hints where helpful, no docstring novels (one short line max per function).
- Bash: `set -euo pipefail`, double-quote every variable, validate every env that lands in a path or `chown`.
- Markdown: no trailing whitespace, one sentence per line is fine, no emoji-flood.

## License

By contributing, you agree your contribution is MIT-licensed (the same as the project). Knowledge files credit Vadim Zeland as the source of the method.

## Code of Conduct

See [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md). In short: lower importance, raise the significance of the other person, contribute what's душевно. Pendulums of "winning the discussion" are exactly the thing the method is for; if you catch yourself in one inside a PR thread, the move is to let it fail.
