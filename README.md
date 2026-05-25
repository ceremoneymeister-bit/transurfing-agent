# transurfing-agent

> Attention/intention framework for AI agents. One install — your agent gets a working method to manage focus, name decision-doors in flow-language, and help its user move through their variant space.

**Status:** v0.1 released. Adapters tested for Korra and Claude Code; smoke-tested end-to-end with all five tools.
[🇷🇺 README на русском](README.ru.md)

---

## What this is

`transurfing-agent` gives any AI agent (Claude Code, Cursor, Codex, Korra, generic LLM) four things:

1. **A DNA-protocol** for attention in working sessions — target slide → re-anchor → close-the-loop → micro-pulse. Roughly 800 tokens, always in context.
2. **A lazy-loadable knowledge layer** — Reality Transurfing (Vadim Zeland), Tafti, and modern neuroscience (WOOP, implementation intentions, retrieval practice). The agent only pulls knowledge when the user asks.
3. **Four lightweight tools** living next to the agent — a variant-space map (Obsidian Canvas), an attention pulse log (JSONL), a pendulum/importance classifier (regex), and a frame retrieval cue. All Python stdlib, no extra deps.
4. **A vault** the agent provisions on the host — Obsidian-compatible folder of `.md` and `.canvas` files. Users can open it in Obsidian Desktop if they want, but it's not required — the agent works through the filesystem.

The point is not to replace the agent's normal work. It's to give the agent a *background attention discipline* that nudges its user toward less-effortful doors, names the quality of decisions in flow-vs-struggle language, and doesn't pretend that "more focus" is always the answer (sometimes the right answer is *let it go*).

## Why this is not just another productivity skill

Productivity frameworks (GTD, Pomodoro, Deep Work) optimize the agent's output rate. `transurfing-agent` optimizes the *quality of attention* and the *door* the user picks — including the door "stop and don't push". It assumes that importance is the main brake (a Transurfing principle that maps neatly onto Carol Dweck's anxiety research and the law of inverted effort), and it tries to keep the agent on a low-pressure register.

## Installation

```bash
# Claude Code adapter
curl -sSL https://raw.githubusercontent.com/ceremoneymeister-bit/transurfing-agent/main/adapters/claude-code/install.sh | bash

# Korra adapter
bash <(curl -fsSL https://raw.githubusercontent.com/ceremoneymeister-bit/transurfing-agent/main/adapters/korra/install.sh)
```

After install the agent has the kernel loaded, the vault provisioned at `~/.transurfing-vault/` (or `~/.korra/transurfing-vault/` for Korra), and the five tools registered. Each installer is idempotent — re-running keeps the skill in sync with the upstream repo.

For offline / dev installs see the adapter READMEs ([`adapters/claude-code/`](adapters/claude-code/README.md), [`adapters/korra/`](adapters/korra/README.md)) — both honor `TRANSURFING_LOCAL_REPO` env to point at a local checkout.

## Architecture in one diagram

```
┌─ Agent runtime ────────────────────────────┐
│                                             │
│  Always in context:  core/kernel.md  (~800t)│
│  On trigger:         core/protocol.md (~2K) │
│  On user request:    knowledge/*            │
│                                             │
│  Commands wired:     tools/{pulse,pendulum, │
│                       frame,variant_space}  │
│                                             │
└─────────────────┬───────────────────────────┘
                  │ reads/writes
                  ▼
        ~/.transurfing-vault/
        ├── slides/{active,closed,platform}/
        ├── variants/space.canvas
        ├── pulse/YYYY-Www.jsonl
        ├── frames/current.md
        └── insights/
```

See [`ARCHITECTURE.md`](ARCHITECTURE.md) for the adapter contract and tool API.

## Learn just-in-time (when the agent surfaces it)

The agent doesn't lecture. It links to these *only* at the moment one is relevant:

- [`importance`](docs/learn/importance.md) — the main brake; when your importance dial is creeping up
- [`pendulums`](docs/learn/pendulums.md) — self-reinforcing reaction loops; how to let them fail
- [`slide-not-scenario`](docs/learn/slide-not-scenario.md) — the slide is a result, not a plan
- [`no-gamification`](docs/learn/no-gamification.md) — why this project ships no streaks/scores/dashboards, ever (structural moat)
- [`smart-connections-graph`](docs/learn/smart-connections-graph.md) — opt-in Obsidian recipe to see your attention-history as a semantic graph

## Status of v0.1

- [x] Repo skeleton, MIT license, kernel (~800 tokens)
- [x] Full protocol document (8-line slide, 7 templates incl. Sailboat for platform, anti-patterns, scan-ahead with premortem, non-features section)
- [x] Knowledge layer (10 Zeland/Tafti compendiums) + INDEX + SOUL_COMFORT_VOCAB + NOTING_VOCAB
- [x] Five tools functional — `pulse` / `pendulum` / `frame` / `variant_space` / `scan_ahead` (pure stdlib, smoke-tested end-to-end)
- [x] Korra adapter with one-line install (idempotent x3 tested, chown 10000, never auto-restarts)
- [x] Claude Code adapter with one-line install (slash commands namespaced, marker-bracketed kernel injection, vault in user-space)
- [x] Bilingual `docs/learn/` — just-in-time micro-explainers (importance / pendulums / slide-not-scenario / no-gamification + smart-connections recipe)
- [ ] First end-to-end smoke on author's own Korra and Claude Code (pending)
- [ ] Public push to github.com/ceremoneymeister-bit/transurfing-agent (pending — local-only until then)

## Acknowledgements

Method: Vadim Zeland (*Reality Transurfing*, *Tafti*). All knowledge sources retain his authorship — see attributions inside `knowledge/`.

## License

MIT for code and adapter glue. Knowledge files attribute the source author. See [`LICENSE`](LICENSE).
