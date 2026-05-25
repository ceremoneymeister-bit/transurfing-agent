# transurfing-agent — Korra adapter

Drop-in attention/intention framework for [Korra](https://github.com/ceremoneymeister-bit/korra-agent) agents. One install, and Korra starts running the **🎯 slide → 🏁 re-anchor → 🎯 close-loop → 🌊 ТР** discipline in every substantial conversation with you.

> v0.1 — works without restart caveats; full tool suite arrives in TaskList #6-#9. Until then the kernel itself is fully functional.

## What you get

- A ~700-character kernel block injected into `~/.korra/SOUL.md` (the file Korra reads every message). DNA-loop is always in context.
- A skill at `~/.korra/skills/domain/transurfing/` with the full ~800-token kernel, neuroscience-grounded protocol, and the four-tool API.
- An Obsidian-compatible vault at `~/.korra/transurfing-vault/` — `slides/`, `variants/`, `pulse/`, `frames/`, `insights/`, `knowledge/` (symlink). Open it in Obsidian Desktop if you want, or just let Korra work the files.
- Korra knows the method, knows when to apply it, and can invoke the tools once they ship.

Inspired by Reality Transurfing (Vadim Zeland) + Tafti + modern attention neuroscience (WOOP, implementation intentions, retrieval practice). Method is **not** about cranking output — it's about which **door** you walk through and how much **importance** is on the brake.

## Install (one-liner)

```bash
# from a local checkout (typical during v0.1)
TRANSURFING_REPO=/root/Antigravity/projects/transurfing-agent \
  bash /root/Antigravity/projects/transurfing-agent/adapters/korra/install.sh

# once the repo goes public:
TRANSURFING_REPO=https://github.com/ceremoneymeister-bit/transurfing-agent.git \
  bash <(curl -fsSL https://raw.githubusercontent.com/ceremoneymeister-bit/transurfing-agent/main/adapters/korra/install.sh)
```

The installer is **idempotent** — run it twice, same result. It will NOT restart Korra (you decide).

After install:

```bash
docker restart korra      # # approved   (your call, when you're ready)
```

Then open a fresh Telegram / Web chat — existing sessions keep the old SOUL.md until they roll.

## Environment knobs

| Variable | Default | What it does |
|---|---|---|
| `KORRA_HOME` | `/root/.korra` | Korra bind-mount root on the host |
| `TRANSURFING_REPO` | `/root/Antigravity/projects/transurfing-agent` | Local path OR `https://github.com/...` URL |
| `TRANSURFING_VAULT` | `transurfing-vault` | Vault folder name under `$KORRA_HOME` |
| `KORRA_UID` / `KORRA_GID` | `10000` / `10000` | Container user (Korra's default) |

## What changes on your host

```
~/.korra/
├── SOUL.md                                  # appended: <!-- transurfing-agent kernel: start/end --> block (~700 chars)
├── skills/
│   └── domain/
│       └── transurfing/                     # the skill
│           ├── SKILL.md
│           ├── core/kernel.md
│           ├── knowledge/                   # Zeland sources + TARGET_SLIDE_DEEP.md + TECHNIQUES.md
│           ├── tools/                       # pulse, pendulum, frame, variant_space (when shipped)
│           └── vault-template/
└── transurfing-vault/                       # your vault (Obsidian-compatible, app-optional)
    ├── slides/{active,closed,platform}/
    ├── variants/
    ├── pulse/
    ├── frames/
    ├── insights/
    └── knowledge -> ../skills/domain/transurfing/knowledge   (symlink)
```

The installer **does not touch**: `config.yaml`, `memories/MEMORY.md`, `memories/USER.md`, or any container code. Nothing outside the paths above.

## How Korra will use it

### Example 1 — coding session start

```
You:   Помоги отрефакторить транзакции в payment-service. Там накопилось.
Korra: 🎯 Слайд: модуль платежей понятен, отдельные ответственности, тесты зелёные.
       🏁 Фрэйм: «Чисто.»
       🛡 Если упрусь в зависимость БД → выделяю интерфейс, тесты на моки.

       Начинаю с inventoryyam transactions.py… [инструменты]

       🏁 Фрэйм: «Чисто.» — продолжаю.   ← через 5-7 шагов

       🎯 Слайд: реализован ✓ (3 файла, 4 теста, миграция мягкая).
       🌊 Поток вариантов сам подвёл к чистой границе — не пришлось ломать API.
```

### Example 2 — decision point

```
You:   Стоит ли двигать релиз сегодня или на завтра?
Korra: 🎲 Пространство вариантов (3 шага):
         → A: релиз сегодня вечером — важность ↑ · поток struggle (спешка) · душа: тяжело
         → B: завтра утром — важность = · поток water · душа: легко
         → C: разбить на две части (фронт сейчас, бэк завтра) — важность ↓ · смешанный поток
       Рекомендую B — снижение важности само сэкономит 2 часа дебага.
       (Решение — за тобой.)
```

### Example 3 — blocker

```
You:   Бот молчит уже час, ничего не нахожу.
Korra: Сначала уроним важность.
       🛠 «Это просто бот. Отпусти ручку — увидишь больше.»
       Теперь без давления: что в логах за последние 60 мин? [проверяет]
       Ага, telegram_bot_api перезапустился в 14:02, токен в .env вернулся в шаблон. Чиню.
       🌊 Маятник снят, картина прояснилась.
```

## ASCII workflow

```
   user message
       │
       ▼
 ┌──────────────────┐
 │ SOUL.md (always) │  ← ~700-char kernel injected here
 │  + skill on disk │
 └────────┬─────────┘
          │ trigger: substantial task, "слайд", decision, blocker
          ▼
 ┌──────────────────────────────────────────────┐
 │ Korra runs the loop:                          │
 │   🎯 slide  →  🏁 re-anchor (×2-3)            │
 │           →  🎯 close  →  🌊 ТР               │
 │                                                │
 │   On demand: pulse / pendulum / frame /       │
 │              variant_space (when shipped)      │
 └──────────────┬────────────────────────────────┘
                │ writes
                ▼
        ~/.korra/transurfing-vault/
        ├── slides/active/<task>.md
        ├── pulse/2026-Wxx.jsonl
        ├── frames/current.md
        └── variants/space.canvas
```

## Uninstall

```bash
# 1. Remove kernel block from SOUL.md
sed -i '/<!-- transurfing-agent kernel: start -->/,/<!-- transurfing-agent kernel: end -->/d' ~/.korra/SOUL.md

# 2. Remove skill
rm -rf ~/.korra/skills/domain/transurfing

# 3. (optional) Keep the vault — your notes are valuable. Or:
# rm -rf ~/.korra/transurfing-vault    # only if you're sure
```

## Safety

- No `rm -rf` in the installer.
- No `sudo`, no `--force`, no `docker` commands.
- No edits outside the three paths above.
- chown 10000:10000 on every file touched (Korra's container user) — prevents `PermissionError` after host-side edits.

## License

MIT. Method by Vadim Zeland (Reality Transurfing, Tafti) — knowledge files credit the source author. See [`LICENSE`](../../LICENSE) at repo root.
