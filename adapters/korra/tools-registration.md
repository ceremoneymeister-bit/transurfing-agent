# Tools registration — Korra adapter

## How Korra discovers this skill

Korra auto-loads skills from `~/.korra/skills/` (CWD inside container: `/opt/data/skills/`). The transurfing skill ships as:

```
~/.korra/skills/domain/transurfing/
├── SKILL.md                   # discovery file (front-matter + description + triggers)
├── core/
│   └── kernel.md              # full ~800-token kernel (lazy-loaded by agent on trigger)
├── knowledge/                 # Zeland sources + TARGET_SLIDE_DEEP.md + TECHNIQUES.md
├── tools/
│   ├── pulse.py               # attention-pulse log (JSONL)
│   ├── pendulum.py            # importance/pendulum regex classifier
│   ├── frame.py               # current active frame retrieval cue
│   └── variant_space.py       # variant-space graph (Obsidian Canvas JSON)
├── vault-template/            # source for ~/.korra/transurfing-vault/
└── adapters/korra/            # this adapter (kernel-injection.md, install.sh, README.md, REPORT.md)
```

Korra discovers `SKILL.md` via its skill-loader (same mechanism as `skills/note-taking/obsidian/` and `skills/domain/fleet-admin/`). No registry edit, no config change. Drop in → Korra sees it.

## Persistent-context wiring (kernel injection)

Korra reads `~/.korra/SOUL.md` on every message (with 20 000-char truncation per file). The installer injects an ~700-character snippet between idempotent markers:

```
<!-- transurfing-agent kernel: start -->
... (content of kernel-injection.md) ...
<!-- transurfing-agent kernel: end -->
```

This is the **always-loaded layer**. The full `core/kernel.md` (~800 tokens) is only pulled in when the agent reads it from the skill folder on trigger (see triggers in `SKILL.md`).

## Tool invocation contract

Tools are pure stdlib Python with both a CLI and importable functions (see `ARCHITECTURE.md §Tools`). Korra invokes them through its `terminal` tool (same way it runs `python3 /opt/korra/...` for built-ins).

Inside the container, the canonical path is:

```
/opt/data/skills/domain/transurfing/tools/<name>.py
```

For each tool the CLI form is:

| Tool             | CLI                                                              |
|------------------|------------------------------------------------------------------|
| `pulse.py`       | `python3 -m tools.pulse log --slide '<id>' --frame '<word>' --closed realized\|partial\|branch [--reanchor N] [--flag X] [--summary '...']`<br>`python3 -m tools.pulse review [--week 2026-W21] [--weeks 4] [--save]` |
| `pendulum.py`    | `python3 -m tools.pendulum check "<text>" [--lang ru\|en] [--json]` → prints `Метка: <label> · напоминание: <reframe>` (or `{label,reframe,score,matches}` JSON with `--json`)<br>`python3 -m tools.pendulum let-go --reanchor N --minutes M [--label <word>] [--reset-session]` |
| `frame.py`       | `python3 -m tools.frame set "<word>" [--slide-id ID] [--note '...']`  /  `python3 -m tools.frame get`  /  `python3 -m tools.frame clear` |
| `variant_space.py` | `python3 -m tools.variant_space add --question "Q?" --options "A:text" "B:text" --chose B [--reason "soul-comfort one-liner"] [--premortem A=text --premortem B=text]`<br>`python3 -m tools.variant_space mermaid` / `show` |
| `scan_ahead.py`  | `python3 -m tools.scan_ahead format <spec.json\|->` (formats a variant scan; refuses if recommend-line uses forbidden efficiency-vocab)<br>`python3 -m tools.scan_ahead lint --reason "..."` |

Korra is expected to run them with `cwd = ~/.korra/skills/domain/transurfing/` so that `python3 -m tools.<name>` resolves. The `SKILL.md` examples include the `cd` step.

Vault path resolution: tools read `$TRANSURFING_VAULT` env if set, else default to `~/.korra/transurfing-vault/`. The installer creates the vault — tools never need to mkdir on first use.

## Tool shipping status

All five tools (`pulse.py`, `pendulum.py`, `frame.py`, `variant_space.py`, `scan_ahead.py`) are shipped in v0.1 and smoke-tested end-to-end. The installer is idempotent — re-running brings the skill folder back in sync with the upstream repo at any time. No adapter changes needed.

## Optional Korra integrations (deferred to TODO)

- **`heartbeat.yaml` hooks** — daily/weekly slide review pings ("опубликуй pulse за неделю"). NOT installed by v0.1; user can add manually after install. Pattern in `SKILL.md` for copy-paste.
- **Hindsight/vector memory** — `knowledge/*.txt` (Zeland compendiums) could be ingested into Hindsight when present. Skipped in v0.1 to keep adapter dependency-free.
- **Korra `memory` tool integration** — `pulse.jsonl` entries could mirror as Korra MEMORY blocks. Not done; pulse log is the source of truth for now.

## What the adapter does NOT do (by design)

- Does not modify `~/.korra/config.yaml`.
- Does not modify `~/.korra/memories/MEMORY.md` or `USER.md`.
- Does not restart the container.
- Does not write outside `~/.korra/skills/domain/transurfing/`, `~/.korra/transurfing-vault/`, and the injection block inside `~/.korra/SOUL.md`.
- Does not install Python packages or apt packages — all tools are stdlib.
