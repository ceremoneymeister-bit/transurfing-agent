"""Vault path resolution and tiny shared helpers.

The vault is an Obsidian-compatible folder. Layout matches vault-template/.
Env override: TRANSURFING_VAULT. Default: ~/.transurfing-vault/.
"""

from __future__ import annotations

import datetime as _dt
import os
from pathlib import Path


def vault_path() -> Path:
    override = os.environ.get("TRANSURFING_VAULT")
    if override:
        return Path(override).expanduser().resolve()
    return Path.home() / ".transurfing-vault"


def ensure_subdir(name: str) -> Path:
    p = vault_path() / name
    p.mkdir(parents=True, exist_ok=True)
    return p


def iso_now() -> str:
    return _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def iso_week(when: _dt.datetime | None = None) -> str:
    when = when or _dt.datetime.now(_dt.timezone.utc)
    y, w, _ = when.isocalendar()
    return f"{y}-W{w:02d}"
