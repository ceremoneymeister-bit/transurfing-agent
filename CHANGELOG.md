# Changelog

All notable changes to `transurfing-agent` will be documented in this file. Format loosely follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), versioning is [SemVer](https://semver.org/).

## [Unreleased]

## [0.1.1] — 2026-05-25

### Fixed

- **Critical** — adapter tool CLI documentation was out of sync with the shipped `tools/` API. Synced `adapters/korra/skill/SKILL.md`, `adapters/korra/tools-registration.md`, and the five Claude Code slash commands (`/slide /pulse /pendulum /frame /variants`) against real tool subcommands and flags (e.g. `pendulum check` not `classify`, `pulse log --closed realized|partial|branch` not `--closed-as done`, `variant_space add --question/--options/--chose` not `--label/--soul/--importance/--flow`).
- **Critical** — `adapters/claude-code/install.sh` `CMD_DIR` was hardcoded; added `TRANSURFING_CMD_DIR` env override so dry-runs can sandbox slash command installation.
- **Critical** — README and adapter docs disagreed on whether tools shipped. README's "v0.1 in build / not ready for production" + every-checkbox-green list was internally contradictory. Aligned status across `README.md`, `README.ru.md`, `ARCHITECTURE.md`, `adapters/korra/skill/SKILL.md`, and `adapters/korra/tools-registration.md`.
- **High (security)** — path traversal in `adapters/korra/install.sh`: `TRANSURFING_VAULT` was concatenated into `mkdir`/`chown` paths without validation. Now rejects names containing `/` or `..`.
- **High (privacy)** — `knowledge/TARGET_SLIDE_DEEP.md` carried personal references (the author's first name, internal tooling vocabulary `NIGHT_LOG` / `HANDOFF` / «капсула») from its source as a personal skill. Sanitized to generic vocabulary so the file reads as a method document, not as private workflow context.
- **Medium (security)** — `KORRA_UID` / `KORRA_GID` now validated as positive integers (rejects `0` to prevent unintended root chown).
- **Medium (robustness)** — `tools/scan_ahead.py` `format` subcommand caps input at 1 MB and guards against `RecursionError` from pathologically nested JSON.
- **Low (hygiene)** — `.gitignore` extended with `*.key`, `*.pem`, `*.session`, `*.secret` for defensive coverage adjacent to AI agent credentials.
- **Low** — Korra adapter `TRANSURFING_REPO` default was a hardcoded path from the author's machine; default switched to the public git URL (local path is now the offline/dev override). Markers used by Korra and Claude Code kernel injection synchronized.
- Removed a Unicode-normalization-form duplicate of one Zeland compendium in `knowledge/` (NFD form deleted, NFC kept).

## [0.1.0] — 2026-05-25

Initial release.

### Added

- Three-tier token economy: `core/kernel.md` (~800 tokens, always loaded), `core/protocol.md` (~2K, lazy-loaded on trigger), `knowledge/` (large, on-demand only).
- Knowledge layer: ten Zeland and Tafti compendiums (Russian originals), `TARGET_SLIDE_DEEP.md` (neuroscience synthesis), `TECHNIQUES.md` (18 techniques + 50 ТР micro-phrases), `INDEX.md`, plus `SOUL_COMFORT_VOCAB.md` (constraint dictionary for the agent's recommend-line) and `NOTING_VOCAB.md` (12 labels for `pendulum.py`).
- Five tools, pure Python stdlib: `frame.py`, `pulse.py` (append-only JSONL + observational weekly review), `pendulum.py` (12-label noting classifier + DMN let-it-go branch), `variant_space.py` (Obsidian Canvas JSON + Mermaid fallback), `scan_ahead.py` (premortem + soul-comfort-vocab lint).
- Korra adapter: idempotent installer, SOUL.md kernel injection between markers, skill placement at `~/.korra/skills/domain/transurfing/`, vault provisioning at `~/.korra/transurfing-vault/`, never restarts the container.
- Claude Code adapter: idempotent installer, marker-bracketed kernel injection into `~/.claude/CLAUDE.md` with daily backup, five namespaced slash commands under `~/.claude/commands/transurfing/`, vault at `~/.transurfing-vault/` (user-space, survives `~/.claude/` wipe).
- Obsidian-compatible vault template: `slides/{active,closed,platform}`, `variants/space.canvas`, `pulse/YYYY-Www.jsonl`, `frames/current.md`, `insights/`. Works through the filesystem; opening in Obsidian Desktop is optional.
- Bilingual `docs/learn/` just-in-time micro-explainers (≤90 s read each): `importance`, `pendulums`, `slide-not-scenario`, `no-gamification`, plus a Smart Connections recipe for opt-in semantic graph view.
- Structural commitments documented as non-features in `core/protocol.md`: no streaks, no scores, no daily-completion-%, no leaderboards, no push notifications — *the agent is the customer, the user is the protected party*.
