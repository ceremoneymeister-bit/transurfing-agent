# transurfing-agent — Claude Code adapter

> Attention/intention framework for Claude Code. One install, your Claude
> gets a working method to manage focus during sessions, name decision-doors
> in flow-vs-struggle language, and help you move through your variant space
> — without pretending that "more focus" is always the answer.

## One-liner install

```bash
curl -sSL https://raw.githubusercontent.com/ceremoneymeister-bit/transurfing-agent/main/adapters/claude-code/install.sh | bash
```

That's it. The installer is idempotent — safe to re-run any time to update.

**Offline / dev install** (from a local checkout):

```bash
TRANSURFING_LOCAL_REPO=/path/to/transurfing-agent bash install.sh
```

**Inspect-before-injecting** (review the kernel snippet, paste manually):

```bash
TRANSURFING_NO_KERNEL=1 bash install.sh
```

## What gets installed

```
  ~/.claude/CLAUDE.md            ← marker-bracketed kernel block (≤1500 chars)
  ~/.claude/commands/transurfing/
      slide.md   pulse.md   pendulum.md   frame.md   variants.md
  ~/.claude/skills/transurfing-agent/   ← cloned repo (git pull on re-run)
  ~/.transurfing-vault/          ← your slides, frames, pulse log, variants
      └── knowledge/             ← symlink to repo's knowledge layer
```

A daily backup of `~/.claude/CLAUDE.md` is written to `~/.claude/CLAUDE.md.bak.YYYYMMDD` before any edit.

## How it shows up in your Claude Code session

```
┌──────────────────────────────────────────────────────────────┐
│  You: rewrite the auth module to use JWT                     │
│                                                               │
│  Claude:                                                      │
│    🎯 Slide: auth module clean and signed, tests green       │
│    🏁 Frame: «Clean»                                          │
│    🛡 If schema drift breaks login → migrate in one txn       │
│                                                               │
│    [proceeds with the refactor]                              │
│    ...                                                        │
│    🏁 Frame: «Clean» — continuing.   ← re-anchor after 6 calls│
│    ...                                                        │
│    [task done]                                                │
│    🎯 Slide: realized ✓                                       │
│    🌊 ТР: Reduce importance — the auth was never the brake.  │
└──────────────────────────────────────────────────────────────┘
```

The slide is written to `~/.transurfing-vault/slides/active/2026-05-25_1430_auth-jwt.md`. When you close the loop, it moves to `slides/closed/`. After a week you can ask for `/pulse week` and see what your attention actually did vs what you intended.

## Examples

### 1. Manual slide

```
You: /slide refactor the email pipeline
Claude:
  🎯 Slide: email pipeline ships clean, queue empties on first deploy
  🏁 Frame: «Clean»
  🛡 If a downstream consumer fails → roll forward with a circuit breaker

  Slide written → ~/.transurfing-vault/slides/active/2026-05-25_0945_email.md
  Frame set → «Clean»
```

### 2. Pendulum scan when you're stuck

```
You: I MUST get this shipped today, everyone's waiting and it's a disaster
You: /pendulum
Claude:
  🏴 Pendulum scan
    flags: obligation, urgency, social, catastrophe
    score: 4 / 6  (elevated)
    → Technique: drop the pendulum. Say "OK, we'll be late" out loud once.
      Feel the pressure leave. The work usually goes faster after.
```

### 3. Variants at a decision point (auto-invoked)

```
You: should I rewrite the migration script or patch the existing one?
Claude:
  🎲 Variant space (3 steps)
    → A: full rewrite — soul: heavy   · importance: ↑ · flow: struggle
    → B: surgical patch — soul: easy  · importance: = · flow: water
    → C: ship as-is, ticket the rewrite — soul: easy · importance: ↓ · flow: water
  Recommend: B — door is open, low importance, lets you ship today.
            C is also a clean option if you trust your future self.
```

## Slash commands

| Command | What it does |
|---|---|
| `/slide [hint]` | Form a target slide (micro by default; pass `full` for the 8-line version). |
| `/pulse [state]` | Log an attention pulse and close the active slide. Pass `week` for weekly review. |
| `/pendulum [text]` | Scan for importance/pendulum markers — regex + scoring, no LLM call. |
| `/frame [word]` | Set/get the one-word retrieval cue. |
| `/variants [decision]` | Sketch 2-3 doors at a decision point. Decision stays with you. |

## Trigger words (lazy expand)

When you say any of these in your message, Claude reads the deeper doc on-demand:

- `full slide` / `template` / `obstacle` → `core/protocol.md` (8-line slide, 6 templates, WOOP)
- `pendulum` / `importance` / `frame` / `wave` → relevant section of `knowledge/`
- `Zeland` / `Tafti` / `transurfing` → `knowledge/*.txt` (10 source compendiums)

## What it's not

- Not a productivity framework. Doesn't optimize your output rate.
- Not esoteric. The kernel is one A4 of practical protocol; the science layer (WOOP, implementation intentions, retrieval practice) carries half the load.
- Not a religion. Don't preach the method. Most of the time the right move is to slide, work, close, move on.

## Configuration

| Env var | Default | What |
|---|---|---|
| `TRANSURFING_VAULT` | `~/.transurfing-vault` | Where slides/frames/pulse live. |
| `TRANSURFING_SKILL_DIR` | `~/.claude/skills/transurfing-agent` | Where the repo is cloned. |
| `TRANSURFING_NO_KERNEL` | unset | If `=1`, skip `CLAUDE.md` edit — print snippet to paste manually. |
| `TRANSURFING_LOCAL_REPO` | unset | Copy from local path instead of git clone (offline / dev). |
| `TRANSURFING_REPO_URL` | `https://github.com/ceremoneymeister-bit/transurfing-agent.git` | Override the upstream. |

## Uninstall

```bash
rm -rf ~/.claude/skills/transurfing-agent ~/.claude/commands/transurfing
# then delete the marker-bracketed block from ~/.claude/CLAUDE.md
# (your daily backup is at ~/.claude/CLAUDE.md.bak.YYYYMMDD)
```

The vault at `~/.transurfing-vault/` is left alone — it's your data. Delete it separately if you want.

## License

MIT for the adapter glue. Knowledge files attribute Vadim Zeland and Tafti. See the repo `LICENSE`.

## See also

- `kernel-injection.md` — exact snippet injected into `~/.claude/CLAUDE.md`
- `tools-registration.md` — design rationale for the slash-command approach
- Upstream repo `ARCHITECTURE.md` — full adapter contract
