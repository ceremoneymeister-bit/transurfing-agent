# transurfing-agent

> Фреймворк управления вниманием и намерением для AI-агентов. Одна установка — и твой агент получает рабочий метод вести себя и пользователя по пространству вариантов: называть качество дверей, удерживать целевой слайд, замечать когда выросла важность.

**Статус:** v0.1 выпущен. Адаптеры для Korra и Claude Code протестированы; все пять инструментов smoke-tested end-to-end.
[🇬🇧 English README](README.md)

---

## Что это

`transurfing-agent` даёт любому AI-агенту (Claude Code, Cursor, Codex, Korra, generic LLM) четыре вещи:

1. **DNA-протокол управления вниманием** в рабочей сессии — целевой слайд → re-anchor → закрытие петли → 🌊 микро-пульс. ~800 токенов, всегда в контексте.
2. **Lazy-загружаемый слой знаний** — Транссерфинг реальности (Вадим Зеланд), Тафти + современная нейрофизиология (WOOP, implementation intentions, retrieval practice). Подгружается только когда пользователь спросил.
3. **Четыре лёгких инструмента** рядом с агентом — карта пространства вариантов (Obsidian Canvas), pulse log внимания (JSONL), классификатор маятника/важности (regex), retrieval-cue для активного фрэйма. Чистый Python stdlib, без зависимостей.
4. **Vault** который агент сам разворачивает на хосте — папка `.md` и `.canvas` совместимая с Obsidian. Пользователь может открыть в Obsidian Desktop если хочет, но это **не обязательно** — агент работает через файловую систему.

Идея не в том чтобы заменить обычную работу агента. Идея в том чтобы агент носил **фоновую дисциплину внимания**: подсказывал самые лёгкие дверцы, называл качество выборов на языке «течение vs борьба», и не делал вид что «больше фокуса = всегда лучше» (иногда правильный ответ — *отпусти*).

## Чем это отличается от обычных productivity-методов

GTD, Pomodoro, Deep Work — оптимизируют скорость выхода. `transurfing-agent` оптимизирует **качество внимания** и **дверь**, которую пользователь выбирает — включая дверь «остановись и не дави». Метод исходит из того что важность — это главный тормоз (принцип Зеланда, который удивительно хорошо ложится на исследования тревоги Кэрол Двек и закон обратного эффекта). Цель — держать агента в low-pressure-регистре.

## Установка

```bash
# Claude Code adapter
curl -sSL https://raw.githubusercontent.com/ceremoneymeister-bit/transurfing-agent/main/adapters/claude-code/install.sh | bash

# Korra adapter
bash <(curl -fsSL https://raw.githubusercontent.com/ceremoneymeister-bit/transurfing-agent/main/adapters/korra/install.sh)
```

После установки агент: ядро в контексте, vault развёрнут в `~/.transurfing-vault/` (или `~/.korra/transurfing-vault/` для Korra), пять инструментов зарегистрированы. Каждый installer идемпотентен — re-run sync'ит skill с upstream repo.

Для offline / dev установок — см. README адаптеров ([`adapters/claude-code/`](adapters/claude-code/README.md), [`adapters/korra/`](adapters/korra/README.md)): оба принимают `TRANSURFING_LOCAL_REPO` env для local checkout.

## Архитектура

```
┌─ Runtime агента ───────────────────────────┐
│                                             │
│  Всегда в контексте:  core/kernel.md  (~800)│
│  По триггеру:         core/protocol.md (~2K)│
│  По запросу:          knowledge/*           │
│                                             │
│  Команды:  tools/{pulse,pendulum,           │
│                   frame,variant_space}      │
│                                             │
└─────────────────┬───────────────────────────┘
                  │ читает/пишет
                  ▼
        ~/.transurfing-vault/
        ├── slides/{active,closed,platform}/
        ├── variants/space.canvas
        ├── pulse/YYYY-Www.jsonl
        ├── frames/current.md
        └── insights/
```

Контракт адаптеров и API инструментов — в [`ARCHITECTURE.md`](ARCHITECTURE.md).

## Just-in-time обучение (когда агент сам подсказывает)

Агент не читает лекций. Он ссылается на эти файлы *только* в момент, когда тема релевантна:

- [`importance`](docs/learn/importance.ru.md) — главный тормоз; когда ручка важности ползёт вверх
- [`pendulums`](docs/learn/pendulums.ru.md) — самоподдерживающиеся петли реакции; как им дать провалиться
- [`slide-not-scenario`](docs/learn/slide-not-scenario.ru.md) — слайд это результат, не план
- [`no-gamification`](docs/learn/no-gamification.ru.md) — почему этот проект никогда не выпустит streaks/scores/дашборды (structural moat)
- [`smart-connections-graph`](docs/learn/smart-connections-graph.md) — opt-in рецепт для Obsidian: видеть историю внимания как семантический граф

## Статус v0.1

- [x] Скелет репо, лицензия MIT, ядро (~800 токенов)
- [x] Полный протокол (8-строчный слайд, 7 шаблонов включая Sailboat для платформенных слайдов, анти-паттерны, scan-ahead с premortem, секция non-features)
- [x] Knowledge layer (10 конспектов Зеланда/Тафти) + INDEX + SOUL_COMFORT_VOCAB + NOTING_VOCAB
- [x] 5 инструментов работают — `pulse` / `pendulum` / `frame` / `variant_space` / `scan_ahead` (чистый stdlib, smoke-тест end-to-end пройден)
- [x] Korra adapter с one-line install (идемпотентность x3 проверена, chown 10000, никогда не делает auto-restart)
- [x] Claude Code adapter с one-line install (slash commands namespaced, marker-injection в CLAUDE.md, vault в user-space)
- [x] Bilingual `docs/learn/` — just-in-time микро-объяснения (важность / маятники / слайд-не-сценарий / no-gamification + smart-connections рецепт)
- [ ] Первый end-to-end smoke на личных Korra и Claude Code автора (открыто)
- [ ] Публичный push на github.com/ceremoneymeister-bit/transurfing-agent (открыто — пока локально)

## Благодарности

Метод: Вадим Зеланд (*Транссерфинг реальности*, *Тафти*). Все источники знаний сохраняют его авторство — см. атрибуции внутри `knowledge/`.

## Лицензия

MIT для кода и adapter-glue. Файлы знаний атрибутируют автора метода. См. [`LICENSE`](LICENSE).
