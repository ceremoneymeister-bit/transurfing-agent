#!/usr/bin/env bash
#
# transurfing-agent — Claude Code adapter installer
# Idempotent. Safe to re-run. Backs up CLAUDE.md before touching it.
#
# What it does:
#   1. Clone (or update) transurfing-agent repo to ~/.claude/skills/transurfing-agent/
#      (or use $TRANSURFING_LOCAL_REPO if set — for offline / dev installs)
#   2. Provision vault at ~/.transurfing-vault/ from vault-template/
#   3. Symlink knowledge/ into the vault for lazy access
#   4. Install slash commands (/slide /pulse /pendulum /frame /variants) into
#      ~/.claude/commands/transurfing/  (no collision with existing user commands)
#   5. Inject kernel snippet into ~/.claude/CLAUDE.md (user-level rules)
#      between markers — safe to re-run.
#
# Usage:
#   curl -sSL https://raw.githubusercontent.com/ceremoneymeister-bit/transurfing-agent/main/adapters/claude-code/install.sh | bash
#
# Or offline:
#   TRANSURFING_LOCAL_REPO=/path/to/transurfing-agent bash install.sh
#
# Flags via env:
#   TRANSURFING_VAULT          — vault path        (default: ~/.transurfing-vault)
#   TRANSURFING_SKILL_DIR      — skill dir         (default: ~/.claude/skills/transurfing-agent)
#   TRANSURFING_CMD_DIR        — slash commands    (default: ~/.claude/commands/transurfing)
#   TRANSURFING_NO_KERNEL=1    — skip CLAUDE.md injection, just print snippet
#   TRANSURFING_LOCAL_REPO     — copy from local path instead of git clone

set -euo pipefail

# ---------- helpers ----------
say()  { printf '  %s\n' "$*"; }
ok()   { printf '  [ok] %s\n' "$*"; }
warn() { printf '  [warn] %s\n' "$*" >&2; }
err()  { printf '  [err] %s\n' "$*" >&2; }

REPO_URL="${TRANSURFING_REPO_URL:-https://github.com/ceremoneymeister-bit/transurfing-agent.git}"
SKILL_DIR="${TRANSURFING_SKILL_DIR:-$HOME/.claude/skills/transurfing-agent}"
VAULT_DIR="${TRANSURFING_VAULT:-$HOME/.transurfing-vault}"
CLAUDE_RULES="$HOME/.claude/CLAUDE.md"
CMD_DIR="${TRANSURFING_CMD_DIR:-$HOME/.claude/commands/transurfing}"
LOCAL_SRC="${TRANSURFING_LOCAL_REPO:-}"

# Markers MUST stay in sync with adapters/korra/install.sh — both adapters share the kernel block format.
KERNEL_MARK_START="<!-- transurfing-agent kernel: start -->"
KERNEL_MARK_END="<!-- transurfing-agent kernel: end -->"

# ---------- preflight ----------
echo
echo "=============================================="
echo "  transurfing-agent — Claude Code installer"
echo "=============================================="
echo

mkdir -p "$HOME/.claude" "$HOME/.claude/commands" "$HOME/.claude/skills"

if [[ -n "$LOCAL_SRC" ]] && [[ ! -d "$LOCAL_SRC" ]]; then
  err "TRANSURFING_LOCAL_REPO points to a non-existent dir: $LOCAL_SRC"
  exit 1
fi

# ---------- 1. fetch repo ----------
say "step 1/5 — fetch repo into $SKILL_DIR"
if [[ -n "$LOCAL_SRC" ]]; then
  # offline / dev mode: copy from local checkout
  if [[ -d "$SKILL_DIR/.git" ]] || [[ -f "$SKILL_DIR/core/kernel.md" ]]; then
    say "    found existing install — refreshing files from $LOCAL_SRC"
    # mirror without nuking custom additions
    rsync -a --delete --exclude='.git/objects' "$LOCAL_SRC/" "$SKILL_DIR/" 2>/dev/null || cp -R "$LOCAL_SRC/." "$SKILL_DIR/"
  else
    mkdir -p "$SKILL_DIR"
    cp -R "$LOCAL_SRC/." "$SKILL_DIR/"
  fi
  ok "copied from $LOCAL_SRC"
elif [[ -d "$SKILL_DIR/.git" ]]; then
  say "    repo already cloned — pulling updates"
  if git -C "$SKILL_DIR" pull --ff-only --quiet; then
    ok "repo updated"
  else
    warn "git pull failed — keeping existing checkout"
  fi
else
  command -v git >/dev/null 2>&1 || { err "git is required (or set TRANSURFING_LOCAL_REPO)"; exit 1; }
  git clone --quiet --depth 1 "$REPO_URL" "$SKILL_DIR"
  ok "cloned from $REPO_URL"
fi

# sanity check
if [[ ! -f "$SKILL_DIR/core/kernel.md" ]]; then
  err "$SKILL_DIR/core/kernel.md missing — repo layout unexpected. Aborting."
  exit 1
fi

# ---------- 2. provision vault ----------
say "step 2/5 — provision vault at $VAULT_DIR"
if [[ -d "$VAULT_DIR" ]]; then
  ok "vault already exists — preserving user files, topping up missing dirs"
else
  ok "creating fresh vault"
fi

# copy template dirs (cp -R is fine; we never overwrite real .md content because
# template ships only .gitkeep placeholders)
mkdir -p "$VAULT_DIR"
for sub in slides/active slides/closed slides/platform variants pulse frames insights; do
  mkdir -p "$VAULT_DIR/$sub"
  if [[ -f "$SKILL_DIR/vault-template/$sub/.gitkeep" ]] && [[ ! -f "$VAULT_DIR/$sub/.gitkeep" ]]; then
    cp "$SKILL_DIR/vault-template/$sub/.gitkeep" "$VAULT_DIR/$sub/.gitkeep"
  fi
done

# seed empty current frame so /frame works on day-one
if [[ ! -f "$VAULT_DIR/frames/current.md" ]]; then
  cat > "$VAULT_DIR/frames/current.md" <<'EOF'
# Current frame

«» — not set

(Set with `/frame <word>` in Claude Code. One trigger word. The brain throws it automatically when the work gets heavy.)
EOF
fi
ok "vault dirs ready"

# ---------- 3. symlink knowledge ----------
say "step 3/5 — link knowledge layer (lazy-loadable)"
KNOWLEDGE_LINK="$VAULT_DIR/knowledge"
if [[ -L "$KNOWLEDGE_LINK" ]]; then
  # already a symlink — repoint in case skill dir moved
  rm -f "$KNOWLEDGE_LINK"
  ln -s "$SKILL_DIR/knowledge" "$KNOWLEDGE_LINK"
  ok "knowledge symlink refreshed"
elif [[ -e "$KNOWLEDGE_LINK" ]]; then
  warn "$KNOWLEDGE_LINK exists and is NOT a symlink — leaving as-is"
else
  ln -s "$SKILL_DIR/knowledge" "$KNOWLEDGE_LINK"
  ok "linked $KNOWLEDGE_LINK → $SKILL_DIR/knowledge"
fi

# ---------- 4. install slash commands ----------
say "step 4/5 — install slash commands → $CMD_DIR"
mkdir -p "$CMD_DIR"
SRC_CMDS="$SKILL_DIR/adapters/claude-code/commands"
if [[ -d "$SRC_CMDS" ]]; then
  cp -f "$SRC_CMDS"/*.md "$CMD_DIR/" 2>/dev/null || true
  count=$(ls -1 "$CMD_DIR"/*.md 2>/dev/null | wc -l | tr -d ' ')
  ok "installed $count slash commands (/slide /pulse /pendulum /frame /variants)"
else
  warn "commands source dir missing ($SRC_CMDS) — skipping"
fi

# ---------- 5. inject kernel into CLAUDE.md ----------
say "step 5/5 — inject kernel into $CLAUDE_RULES"

if [[ "${TRANSURFING_NO_KERNEL:-}" == "1" ]]; then
  say "    TRANSURFING_NO_KERNEL=1 — skipping injection."
  say "    Paste this snippet into ~/.claude/CLAUDE.md manually:"
  echo
  cat "$SKILL_DIR/adapters/claude-code/kernel-injection.md"
  echo
else
  snippet="$SKILL_DIR/adapters/claude-code/kernel-injection.md"
  if [[ ! -f "$snippet" ]]; then
    err "kernel snippet missing: $snippet — skipping injection"
  else
    # backup once per day if file exists and isn't already a backup
    if [[ -f "$CLAUDE_RULES" ]]; then
      stamp="$(date +%Y%m%d)"
      bk="$CLAUDE_RULES.bak.$stamp"
      if [[ ! -f "$bk" ]]; then
        cp "$CLAUDE_RULES" "$bk"
        ok "backup → $bk"
      fi
    else
      : > "$CLAUDE_RULES"
      ok "created empty $CLAUDE_RULES"
    fi

    # remove any existing managed block, then append fresh
    if grep -qF "$KERNEL_MARK_START" "$CLAUDE_RULES"; then
      python3 - "$CLAUDE_RULES" "$KERNEL_MARK_START" "$KERNEL_MARK_END" <<'PY'
import sys, re, pathlib
path, start, end = sys.argv[1], sys.argv[2], sys.argv[3]
src = pathlib.Path(path).read_text(encoding="utf-8")
pat = re.compile(re.escape(start) + r".*?" + re.escape(end) + r"\n?", re.DOTALL)
new = pat.sub("", src).rstrip() + "\n"
pathlib.Path(path).write_text(new, encoding="utf-8")
PY
      ok "stripped previous managed block (re-installing fresh)"
    fi

    {
      # leading blank line for readability, but only if file is non-empty
      if [[ -s "$CLAUDE_RULES" ]]; then echo; fi
      echo "$KERNEL_MARK_START"
      cat "$snippet"
      echo "$KERNEL_MARK_END"
    } >> "$CLAUDE_RULES"
    ok "kernel snippet injected (idempotent, marker-bracketed)"
  fi
fi

# ---------- done ----------
echo
echo "----------------------------------------------"
echo "  done — transurfing-agent ready in Claude Code"
echo "----------------------------------------------"
cat <<EOF

  Skill repo  : $SKILL_DIR
  Vault       : $VAULT_DIR
  Commands    : $CMD_DIR/*.md
  Rules       : $CLAUDE_RULES (marker-bracketed kernel block)

  Try these in your next Claude Code session:

    /slide       — form a target slide for the current task
    /pulse       — log an attention pulse (slide + frame + close-state)
    /pendulum    — check current message for importance/pendulum markers
    /frame       — set or get the current frame word
    /variants    — sketch 2-3 doors ahead at a decision point

  The kernel (~800 tokens) is now in your rules and will run the
  slide → re-anchor → close-loop → wave loop on substantial tasks.

  To uninstall:
    rm -rf "$SKILL_DIR" "$CMD_DIR"
    # then delete the marker-bracketed block from $CLAUDE_RULES
    # (the daily backup is at $CLAUDE_RULES.bak.YYYYMMDD)

EOF
