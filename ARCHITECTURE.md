# Architecture — transurfing-agent v0.1

> Internal spec. Single source of truth for builders and adapters.
> Audience: agents writing adapters and tools. Not user-facing.

## Goal

A drop-in attention/intention framework for AI agents. Any agent (Claude Code, Codex, Cursor, Korra, generic LLM) can install the kernel via one command, get a DNA-protocol for attention-management in user sessions, plus four tools (Variant Space, Pulse Log, Pendulum classifier, Frame-cue) backed by an Obsidian-compatible vault on the agent's host.

## Three-tier token economy

```
LAYER 1 — KERNEL    (core/kernel.md)   ~800 tokens, always in agent context
LAYER 2 — PROTOCOL  (core/protocol.md) ~2K tokens, lazy-loaded on trigger
LAYER 3 — KNOWLEDGE (knowledge/*)      large, lazy-loaded on explicit request
```

**Hard rule:** the kernel alone must be enough for an agent to do `slide → re-anchor → close-loop → ТР-pulse` workflow. Protocol expands templates; knowledge expands sources. Never make agents load knowledge by default.

## Adapter contract

An adapter wires the kernel into a specific agent runtime. It must:

1. **Inject `core/kernel.md`** into the agent's persistent context (rules file, system prompt, SOUL block — whatever the runtime exposes).
2. **Provide a lazy-load mechanism** so the agent can pull `core/protocol.md` on trigger words (`полный слайд`, `шаблон`, `препятствие`) and pull `knowledge/*.md` files on explicit user request.
3. **Wire the four tools** as runnable commands the agent can invoke. Tools live in `tools/` (pure Python stdlib, no external deps).
4. **Provision the vault** on the host filesystem (default `~/.transurfing-vault/`, override via env `TRANSURFING_VAULT`). Layout in `vault-template/`.
5. **Provide an install command** so an end user runs one line and the adapter sets everything up.

What an adapter must NOT do:
- Rewrite the kernel or protocol — only consume.
- Add esoteric language beyond what's already in the kernel.
- Make the vault dependent on the Obsidian desktop app.
- Send telemetry anywhere.

## Adapter directory layout (mandatory)

```
adapters/<name>/
├── README.md          # how to install for this agent
├── install.sh         # one-shot installer (or install.py)
├── kernel-injection.md # the snippet the user (or the agent) pastes into rules
└── tools-registration.<ext>  # how this runtime knows about tools/*
```

## Tools — minimal API

All four tools are Python files under `tools/` with no external dependencies (stdlib only). Each exposes a CLI via `python -m tools.<name>` and importable functions.

| Tool | Purpose | Storage |
|---|---|---|
| `variant_space.py` | Add a node to the variant graph (Obsidian Canvas JSON). Optionally render Mermaid for non-Obsidian users. | `vault/variants/space.canvas` |
| `pulse.py` | Append one JSON line per task (slide, frame, reanchor_count, importance_flags, closed_as). Weekly review subcommand. | `vault/pulse/YYYY-Www.jsonl` |
| `pendulum.py` | Regex+scoring classifier for pendulum/importance markers in text. Returns flags + score (no LLM call). | stateless |
| `frame.py` | Set/get the current active frame as retrieval cue. | `vault/frames/current.md` |

A fifth helper, `scan_ahead.py`, builds a 2-3-step variant tree at decision points. Lives under `tools/` but called by the agent reactively (not user-invoked).

## Vault layout (Obsidian-compatible, but app-optional)

```
~/.transurfing-vault/
├── slides/
│   ├── active/         # current target slides (per task)
│   ├── closed/         # archived (loop closed)
│   └── platform/       # long-burn project slides
├── variants/
│   └── space.canvas    # Obsidian Canvas JSON (works as plain JSON too)
├── pulse/
│   └── 2026-W21.jsonl  # weekly append-only log
├── frames/
│   └── current.md      # one-line active frame (retrieval cue)
├── insights/
│   └── 2026-W21.md     # weekly auto-generated review
└── knowledge/          # symlink to repo's knowledge/ (lazy-loadable)
```

User MAY open vault in Obsidian Desktop. NOT required. Agent reads/writes via filesystem.

## Languages

README and `docs/learn/` are bilingual: `docs/en/` + `docs/ru/`. Top-level `README.md` is English; `README.ru.md` is Russian mirror. Knowledge sources stay Russian (Zeland's books are Russian primary).

## License

MIT for everything. Knowledge files include attribution to Vadim Zeland and Tafti where source-derived.

## What "v0.1 ready" means

- [x] `core/kernel.md` (~800 tokens) and `core/protocol.md` (~2K, lazy-load) written
- [x] `knowledge/` copied from source skill, `INDEX.md` written, plus `SOUL_COMFORT_VOCAB.md` (forbidden efficiency-words + allowed flow-words) and `NOTING_VOCAB.md` (12 noting labels)
- [x] `vault-template/` structure with `.gitkeep` placeholders
- [x] Five tools functional (pulse, pendulum, frame, variant_space, scan_ahead) — smoke-tested end-to-end
- [x] `adapters/korra/` complete with one-line install
- [x] `adapters/claude-code/` complete with one-line install
- [x] `README.md` (EN) + `README.ru.md` (RU)
- [x] `docs/learn/` — five just-in-time micro-explainers (importance / pendulums / slide-not-scenario / no-gamification + smart-connections-graph recipe)
- [x] Adapter dry-run smoke (CC end-to-end via `TRANSURFING_NO_KERNEL=1`; Korra syntax-validated and idempotent x3 on synthetic `$KORRA_HOME`)
