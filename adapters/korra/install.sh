#!/usr/bin/env bash
# transurfing-agent — Korra adapter installer
# Idempotent: re-running yields the same state. No docker restart (user decides).
#
# Default environment:
#   KORRA_HOME            — host bind-mount root (default: /root/.korra)
#   TRANSURFING_REPO      — local path OR git URL to transurfing-agent
#                           (default: https://github.com/ceremoneymeister-bit/transurfing-agent.git)
#                           Override with a local path for offline / dev installs.
#   TRANSURFING_VAULT     — vault folder name under $KORRA_HOME
#                           (default: transurfing-vault)
#   KORRA_UID / KORRA_GID — container user (default: 10000 / 10000)
#
# What it does (idempotent):
#   1. Verify host (Korra bind-mount present).
#   2. Place transurfing-agent into $KORRA_HOME/skills/domain/transurfing/.
#   3. Provision vault from vault-template (does not overwrite user files).
#   4. Symlink knowledge/ into vault.
#   5. Inject ~800-char kernel block into $KORRA_HOME/SOUL.md between markers.
#   6. chown 10000:10000 + chmod every file we touched.
#   7. Print next steps. DOES NOT restart Korra.
#
# Safety: no rm -rf without explicit narrow targets, no sudo escalation, no --force flags.

set -euo pipefail

# ---------- config ----------
KORRA_HOME="${KORRA_HOME:-/root/.korra}"
TRANSURFING_REPO="${TRANSURFING_REPO:-https://github.com/ceremoneymeister-bit/transurfing-agent.git}"
TRANSURFING_VAULT_NAME="${TRANSURFING_VAULT:-transurfing-vault}"
KORRA_UID="${KORRA_UID:-10000}"
KORRA_GID="${KORRA_GID:-10000}"

# Validate user-controlled env that ends up in shell paths and chown targets.
# TRANSURFING_VAULT must be a plain folder name — no slashes, no .. — so an attacker
# who controls env (CI, shared runner, Docker build args) can't make VAULT_DST escape KORRA_HOME.
if [[ "$TRANSURFING_VAULT_NAME" == */* ]] || [[ "$TRANSURFING_VAULT_NAME" == *..* ]] || [[ -z "$TRANSURFING_VAULT_NAME" ]]; then
  printf '\033[1;31m✗\033[0m TRANSURFING_VAULT must be a plain directory name (no /, no ..), got: %q\n' "$TRANSURFING_VAULT_NAME" >&2
  exit 1
fi
# KORRA_UID/GID must be positive integers — never 0 (we will not chown root-owned files into root unintentionally).
if ! [[ "$KORRA_UID" =~ ^[1-9][0-9]*$ ]] || ! [[ "$KORRA_GID" =~ ^[1-9][0-9]*$ ]]; then
  printf '\033[1;31m✗\033[0m KORRA_UID/GID must be a positive integer (not 0). Got: %q / %q\n' "$KORRA_UID" "$KORRA_GID" >&2
  exit 1
fi

SKILL_DST="$KORRA_HOME/skills/domain/transurfing"
VAULT_DST="$KORRA_HOME/$TRANSURFING_VAULT_NAME"
SOUL_FILE="$KORRA_HOME/SOUL.md"

MARK_START="<!-- transurfing-agent kernel: start -->"
MARK_END="<!-- transurfing-agent kernel: end -->"

# ---------- helpers ----------
say()  { printf '\033[1;36m▸\033[0m %s\n' "$*"; }
ok()   { printf '\033[1;32m✓\033[0m %s\n' "$*"; }
warn() { printf '\033[1;33m!\033[0m %s\n' "$*" >&2; }
die()  { printf '\033[1;31m✗\033[0m %s\n' "$*" >&2; exit 1; }

need() { command -v "$1" >/dev/null 2>&1 || die "Missing required command: $1"; }

# Reset permissions on the entire path we own.
fix_perms() {
  local path="$1"
  [ -e "$path" ] || return 0
  chown -R "${KORRA_UID}:${KORRA_GID}" "$path"
  # Conservative: dirs 755, files 644. Symlinks skipped automatically by chmod.
  find "$path" -type d -exec chmod 755 {} +
  find "$path" -type f -exec chmod 644 {} +
}

# ---------- step 1: verify host ----------
say "Verifying host..."
need install
need find
need mkdir
need chmod
need chown

if [ ! -d "$KORRA_HOME" ]; then
  die "Korra home not found: $KORRA_HOME
   This installer must run on a host where a Korra container is mounted, or inside
   a Korra container with /opt/data → \$KORRA_HOME bind-mount.
   Set KORRA_HOME=/path/to/korra-home and re-run."
fi
ok "Korra home: $KORRA_HOME"

# Soft check — these signal a real Korra install, but we don't bail if missing.
[ -f "$SOUL_FILE" ]                          && ok "Found SOUL.md"               || warn "No SOUL.md yet — will create."
[ -f "$KORRA_HOME/config.yaml" ]             && ok "Found config.yaml"           || warn "No config.yaml — is this really a Korra home?"
[ -d "$KORRA_HOME/memories" ]                && ok "Found memories/"             || warn "No memories/ — Korra may be new."

# ---------- step 2: place skill ----------
say "Placing skill at $SKILL_DST ..."
mkdir -p "$(dirname "$SKILL_DST")"

if [ -d "$TRANSURFING_REPO" ]; then
  ok "Using local repo: $TRANSURFING_REPO"
  # Idempotent copy. We do NOT rm-rf the destination — we mirror with rsync-style
  # behavior via cp + targeted cleanup of our own files only (kernel injection).
  if [ -d "$SKILL_DST" ]; then
    ok "Skill folder exists — refreshing files (existing user edits will NOT be removed)."
  else
    mkdir -p "$SKILL_DST"
  fi

  # Copy core, knowledge, tools, vault-template, adapters/korra/skill (SKILL.md).
  # We use install -m 644 to keep things simple and dep-free (no rsync requirement).
  copy_tree() {
    local src="$1" dst="$2"
    [ -d "$src" ] || return 0
    mkdir -p "$dst"
    # shellcheck disable=SC2044
    find "$src" -type d | while read -r d; do
      rel="${d#"$src"}"
      mkdir -p "$dst$rel"
    done
    # shellcheck disable=SC2044
    find "$src" -type f | while read -r f; do
      rel="${f#"$src"}"
      install -m 644 "$f" "$dst$rel"
    done
  }

  copy_tree "$TRANSURFING_REPO/core"           "$SKILL_DST/core"
  copy_tree "$TRANSURFING_REPO/knowledge"      "$SKILL_DST/knowledge"
  copy_tree "$TRANSURFING_REPO/tools"          "$SKILL_DST/tools"
  copy_tree "$TRANSURFING_REPO/vault-template" "$SKILL_DST/vault-template"

  # Top-level docs we want next to the skill (best-effort).
  for f in README.md README.ru.md LICENSE ARCHITECTURE.md; do
    [ -f "$TRANSURFING_REPO/$f" ] && install -m 644 "$TRANSURFING_REPO/$f" "$SKILL_DST/$f"
  done

  # SKILL.md (Korra discovery file) shipped by this adapter:
  ADAPTER_SKILL="$TRANSURFING_REPO/adapters/korra/skill/SKILL.md"
  if [ -f "$ADAPTER_SKILL" ]; then
    install -m 644 "$ADAPTER_SKILL" "$SKILL_DST/SKILL.md"
  else
    warn "adapters/korra/skill/SKILL.md not found in repo — Korra may not discover this skill."
  fi
elif [[ "$TRANSURFING_REPO" =~ ^https?://|^git@ ]]; then
  need git
  if [ -d "$SKILL_DST/.git" ]; then
    ok "Skill already cloned — pulling latest."
    git -C "$SKILL_DST" pull --ff-only || warn "git pull failed (non-fatal); keeping existing checkout."
  else
    mkdir -p "$(dirname "$SKILL_DST")"
    git clone --depth 1 "$TRANSURFING_REPO" "$SKILL_DST" || die "git clone failed: $TRANSURFING_REPO"
  fi
  # If the repo ships its own SKILL.md (post-merge of adapter into root), prefer adapters/korra/skill/SKILL.md.
  if [ -f "$SKILL_DST/adapters/korra/skill/SKILL.md" ]; then
    install -m 644 "$SKILL_DST/adapters/korra/skill/SKILL.md" "$SKILL_DST/SKILL.md"
  fi
else
  die "TRANSURFING_REPO must be a local directory or a git URL. Got: $TRANSURFING_REPO"
fi
ok "Skill placed."

# ---------- step 3: provision vault ----------
say "Provisioning vault at $VAULT_DST ..."
mkdir -p "$VAULT_DST"

VAULT_TEMPLATE="$SKILL_DST/vault-template"
if [ -d "$VAULT_TEMPLATE" ]; then
  # Copy directory structure (mkdir -p is idempotent).
  find "$VAULT_TEMPLATE" -type d | while read -r d; do
    rel="${d#"$VAULT_TEMPLATE"}"
    mkdir -p "$VAULT_DST$rel"
  done
  # Copy template files ONLY if missing (never overwrite user content in vault).
  find "$VAULT_TEMPLATE" -type f | while read -r f; do
    rel="${f#"$VAULT_TEMPLATE"}"
    target="$VAULT_DST$rel"
    if [ ! -e "$target" ]; then
      install -m 644 "$f" "$target"
    fi
  done
  ok "Vault structure ready (existing files preserved)."
else
  warn "No vault-template/ in skill — created empty vault directory only."
fi

# ---------- step 4: symlink knowledge ----------
say "Symlinking knowledge/ into vault ..."
KNOW_SRC="$SKILL_DST/knowledge"
KNOW_LINK="$VAULT_DST/knowledge"
if [ -d "$KNOW_SRC" ]; then
  # If a real directory already lives at the target — keep it, don't clobber user content.
  if [ -L "$KNOW_LINK" ]; then
    # Replace if it points at a stale path; ln -sfn is idempotent.
    ln -sfn "$KNOW_SRC" "$KNOW_LINK"
    ok "Refreshed knowledge symlink → $KNOW_SRC"
  elif [ -e "$KNOW_LINK" ]; then
    warn "$KNOW_LINK exists and is not a symlink — leaving it alone."
  else
    ln -s "$KNOW_SRC" "$KNOW_LINK"
    ok "Created knowledge symlink → $KNOW_SRC"
  fi
else
  warn "No knowledge/ in skill — skipping symlink."
fi

# ---------- step 5: inject kernel into SOUL.md ----------
say "Injecting kernel block into $SOUL_FILE ..."

# Build kernel snippet (small, ≤1000 chars — see kernel-injection.md for source of truth).
KERNEL_SNIPPET_FILE="$SKILL_DST/adapters/korra/kernel-injection.md"
if [ ! -f "$KERNEL_SNIPPET_FILE" ]; then
  # When run from local repo path, the adapter dir is not copied into the skill.
  # Fall back to the repo directly.
  KERNEL_SNIPPET_FILE="$TRANSURFING_REPO/adapters/korra/kernel-injection.md"
fi
if [ ! -f "$KERNEL_SNIPPET_FILE" ]; then
  warn "kernel-injection.md not found ($KERNEL_SNIPPET_FILE) — SOUL.md left untouched."
else
  # Make sure SOUL.md exists.
  if [ ! -f "$SOUL_FILE" ]; then
    : > "$SOUL_FILE"
    warn "SOUL.md did not exist — created empty."
  fi

  # Idempotency: if markers already present, replace block. Otherwise append.
  if grep -qF "$MARK_START" "$SOUL_FILE"; then
    # Replace between markers using awk (no GNU-sed -i quirks).
    tmp="$(mktemp)"
    awk -v start="$MARK_START" -v end="$MARK_END" -v snippet_file="$KERNEL_SNIPPET_FILE" '
      BEGIN {
        # Slurp snippet file into a string.
        while ((getline line < snippet_file) > 0) {
          snippet = snippet (snippet=="" ? "" : "\n") line
        }
        close(snippet_file)
        inside = 0
        printed_block = 0
      }
      $0 == start { inside = 1; print start; print snippet; printed_block = 1; next }
      $0 == end   { inside = 0; print end; next }
      inside == 0 { print }
    ' "$SOUL_FILE" > "$tmp"
    mv "$tmp" "$SOUL_FILE"
    ok "Kernel block refreshed in SOUL.md."
  else
    # Append fresh block (with a leading blank line for readability).
    {
      [ -s "$SOUL_FILE" ] && printf '\n'
      printf '%s\n' "$MARK_START"
      cat "$KERNEL_SNIPPET_FILE"
      printf '%s\n' "$MARK_END"
    } >> "$SOUL_FILE"
    ok "Kernel block appended to SOUL.md."
  fi
fi

# ---------- step 6: chown + chmod ----------
say "Fixing ownership and permissions (uid ${KORRA_UID}:${KORRA_GID}) ..."
fix_perms "$SKILL_DST"
fix_perms "$VAULT_DST"
if [ -f "$SOUL_FILE" ]; then
  chown "${KORRA_UID}:${KORRA_GID}" "$SOUL_FILE"
  # SOUL.md is read every message — keep it readable by the container user.
  chmod 644 "$SOUL_FILE"
fi
ok "Permissions set."

# ---------- step 7: next steps ----------
echo ""
ok "transurfing-agent (Korra adapter) installed."
echo ""
echo "  Skill:           $SKILL_DST"
echo "  Vault:           $VAULT_DST"
echo "  Kernel in SOUL:  ${MARK_START} … ${MARK_END}"
echo ""
echo "Next steps (run when you are ready):"
echo "  1. Restart Korra to pick up the SOUL.md change:"
echo "       docker restart korra      # # approved  (Dmitry's confirmation required)"
echo "  2. Open a fresh chat / new session in Telegram or Web UI — old sessions"
echo "     keep their pre-injection SOUL until they roll."
echo "  3. Try: 'спланируй мой следующий час с целевым слайдом'"
echo "          'построй пространство вариантов'"
echo "          'проверь важность'"
echo ""
echo "Re-running this installer is safe — it converges to the same state."
