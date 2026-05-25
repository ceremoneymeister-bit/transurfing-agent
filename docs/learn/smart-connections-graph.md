# Smart Connections — opt-in semantic graph view

> ~90 seconds. For users who *do* use Obsidian and want to see their attention-history as a navigable graph. Zero new code. Just frontmatter discipline.

The `transurfing-agent` vault is a folder of `.md` and `.canvas` files. If you open it in **Obsidian Desktop** and install the free **Smart Connections** plugin (brianpetro/obsidian-smart-connections), you get an automatic local-embeddings semantic graph (bge-micro-v2, ~384 dim, no API). Slides connect to related slides, frames to frames, variants to past variants — without you writing any plugin code.

This works because every file our tools create includes structured frontmatter. Smart Connections reads frontmatter natively.

## What you get

A **Smart Graph** view where:
- The same frame (e.g. «Stable») clusters its slides across weeks.
- A new variant question pulls in past similar variants (the variant space, literalized).
- Pendulum-flagged tasks form their own constellation — so you can *see* what's been pulling on you.
- Closed-loop slides connect by closure type (realized / partial / branch).

It's an **opt-in** convenience for users who think visually. No installation = no graph, everything still works.

## Frontmatter conventions (already shipped)

Our tools write these by default:

```yaml
---
frame: Stable           # the anchor word
slide_id: abc123        # if part of a slide
set_at: 2026-05-25T09:30:00Z
type: frame             # one of: frame | slide | variant | pulse | insight
---
```

You don't have to do anything — `tools/frame.py` and friends already write this shape.

## Optional: extend it

If you want the graph to surface more connections, add these *optional* fields when you create slides manually:

```yaml
---
type: slide
slide_id: xyz789
frame: Clean
project: korra-onboarding    # group related slides
phase: build | review | ship
closure: realized | partial | branch | open
---
```

Smart Connections will find slides with shared `project` / `phase` and cluster them. Useful for multi-week projects (`slides/platform/`).

## What to *not* do

Don't add metric fields. Don't add `score`, `completion_pct`, `time_elapsed_target`, `days_in_streak`, `priority_rank`. These are the kind of fields that drag the vault into productivity-scoreboard land — see `no-gamification.md`. Frontmatter is for **structural links**, not metrics.

If you find yourself wanting a "dashboard" view of slides over time — Obsidian's Dataview plugin will let you build it. We deliberately don't ship one. The vault belongs to you; if you build a dashboard for yourself, that's your choice. We just won't build it for you, because then it becomes a default the next user inherits.

## Install Smart Connections

In Obsidian:
- **Settings → Community plugins → Browse → "Smart Connections" → Install → Enable.**
- Open command palette → "Smart Connections: Open Smart Graph view".
- Wait for initial embedding pass (~minutes on a small vault, longer on a large one).
- The first time, point it at the vault folder. It indexes locally; no data leaves your machine.

That's the whole recipe. The frontmatter discipline our tools already follow does the rest.
