# tools-registration — Claude Code

> How this adapter wires the four tools (and the kernel) into Claude Code.

## Decision: **slash commands** as the primary surface

Claude Code exposes three runtime extension points relevant here:

| Mechanism | Fit for our tools | Verdict |
|---|---|---|
| **Slash commands** (`~/.claude/commands/<name>.md`) — markdown files with frontmatter, the user types `/<name> <args>`, Claude reads the .md as an instruction wrapper. | Native discovery (auto-listed in slash menu), markdown is editable by anyone, frontmatter declares `allowed-tools` and `argument-hint`, instructions to the agent are first-class. | **Primary surface — chosen.** |
| **Skills** (`~/.claude/skills/<name>/SKILL.md`) — keyword-triggered, agent reads SKILL.md on detected trigger. Heavier (proactive triggers, frontmatter `proactive_enabled`, learning). | Better for the kernel + protocol + knowledge (which is exactly the rules-cascade play we're already doing via `CLAUDE.md` injection). | Used for the **repo location** (we install to `~/.claude/skills/transurfing-agent/` so the agent has a known path) but **not** for the tool entry points. |
| **`allowed-tools` Bash** (`settings.json` `permissions.allow`) — permits the agent to run `python -m tools.X` without prompting. | Necessary if the tools become real Python files. | **Complementary** — install.sh does NOT touch `settings.json` for v0.1, but slash commands declare `allowed-tools: [Bash, …]` so first-run prompts are scoped and predictable. |

### Why not pure skills

A skill is a *passive trigger surface* — the agent reads SKILL.md when keywords appear, then decides what to do. For `/slide`, `/pulse`, `/pendulum`, `/frame`, `/variants` we want the **user** to explicitly invoke and pass arguments. Slash commands give that with zero ambiguity, show up in the `/` menu, and surface argument hints. Skills would have to layer over `CLAUDE.md` keyword triggers, which we're already using for `full slide`, `template`, `pendulum`, etc. (those *are* trigger-style, so they remain in the kernel snippet).

### Why not Bash-only

Bash permissions don't give the agent the *instructions* — only the permission. We need to tell the agent how to interpret `/slide`, which output template to use, what to write to the vault, when to fall back if the underlying tool doesn't exist yet. Markdown commands carry that prose.

## Install layout

```
~/.claude/
├── CLAUDE.md                       ← marker-bracketed kernel snippet (≤1500 chars)
├── commands/
│   └── transurfing/                ← namespaced — no collision with user commands
│       ├── slide.md
│       ├── pulse.md
│       ├── pendulum.md
│       ├── frame.md
│       └── variants.md
└── skills/
    └── transurfing-agent/          ← whole repo (git clone, idempotent pull on re-run)
        ├── core/{kernel,protocol}.md
        ├── knowledge/*.txt + *.md
        ├── tools/*.py              ← v0.2+ — commands gracefully fall back if missing
        ├── vault-template/
        └── adapters/claude-code/
```

User-side **outside** of `~/.claude/`:

```
~/.transurfing-vault/               ← user-space data (not under ~/.claude)
├── slides/{active,closed,platform}/
├── frames/current.md
├── pulse/YYYY-Www.jsonl
├── variants/space.canvas
├── insights/
└── knowledge/                       → symlink → ~/.claude/skills/transurfing-agent/knowledge/
```

The vault is **user-space** (not `~/.claude/`) because:
1. It's user data, not agent configuration — survives a `rm -rf ~/.claude/` cleanup.
2. Obsidian-friendly path users can mount as a vault if they want.
3. Multiple agents (Claude Code + Cursor + Codex via their respective adapters) can point at the same vault.

## Trigger surfaces summary

| Surface | Trigger | What happens |
|---|---|---|
| **Persistent rule** (`CLAUDE.md` block) | Every session — always in context. | Agent runs the 4-phase loop on substantial tasks. |
| **Slash command** `/slide /pulse /pendulum /frame /variants` | User types `/<name>`. | Agent reads `~/.claude/commands/transurfing/<name>.md` and executes. |
| **Keyword lazy-load** | User says `full slide`, `template`, `obstacle`, `pendulum`, `frame`, `wave`. | Agent reads `@~/.claude/skills/transurfing-agent/core/protocol.md` or files in `knowledge/`. |

## Future (v0.2+)

- Once `tools/pendulum.py` ships, `/pendulum` calls `python3 -m tools.pendulum` instead of inline regex. The .md file already documents both code paths (`if exists → use, else → inline fallback`).
- Same for `/pulse` (statistics) and `/variants` (Obsidian Canvas persistence).
- **Hook integration** (optional, opt-in): a PostToolUse hook on `Bash`/`Write` could auto-call `pulse log` after every substantial tool-call. Not in v0.1 because it touches `settings.json` and risks colliding with user hooks. Document in v0.2 release notes if we add it.

## Idempotency contract

`install.sh` can be re-run safely:
- Repo: `git pull --ff-only` (or `rsync` from local path).
- Vault: dirs are `mkdir -p`; `frames/current.md` and `.gitkeep`s only seeded if missing.
- Symlink: re-pointed (handles skill-dir relocations).
- Slash commands: `cp -f` (latest wins).
- Kernel block: removed (by markers) and re-injected; daily backup written once per day.

## What we explicitly chose NOT to do

- **No `~/.claude/settings.json` mutation** in v0.1. Users with custom permissions/hooks would be at risk; the commands declare `allowed-tools` themselves so the first `/slide` prompts cleanly. Mention in REPORT.md as an open question for v0.2.
- **No global skill auto-invocation.** The kernel block in `CLAUDE.md` is what makes the agent proactive. We didn't add a SKILL.md in `~/.claude/skills/transurfing-agent/` with `proactive_enabled: true` because that's an internal-Korra concept; Claude Code reads SKILL.md as documentation, not a behavior contract.
- **No telemetry hook.** Architecture rule.
