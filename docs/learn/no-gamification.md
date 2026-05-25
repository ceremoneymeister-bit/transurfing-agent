# Why this project will never gamify

> ~60 seconds. The agent linked here because someone (maybe a contributor) suggested adding streaks, scores, or a daily-completion bar.

`transurfing-agent` deliberately ships **no** gamification — no streaks, no points, no daily-percent bars, no leaderboards, no nudge-notifications, no DAU dashboards. This is a load-bearing design choice, not a styling decision.

## The reason

Every adjacent player in the attention/wellbeing space — Headspace, Calm, Pomodoro AI agents, Bullet Journal apps, ChatGPT's memory features, the broader $113B "emotion AI" market — converged on the same failure mode: **they treat user attention as a resource to extract** (engagement, streak, retention, return-DAU). Even well-intentioned ones (Headspace's anxiety-SOS) ship push notifications — using the same mechanism that causes the anxiety they treat.

Streaks-break-forever, scores-as-progress, and percent-complete bars all *convert a practice into metric-anxiety*. The day you break the streak is louder than the days you held it. The "you've completed 78% of your week" produces the same internal click as a deadline. The leaderboard imports the comparison-pendulum (see `pendulums.md`) directly into the tool.

## How this project is structurally different

`transurfing-agent` is **a framework the agent installs on itself**, not an app the user must engage with. The user never opens us. They might open Obsidian one day and find a vault their own agent quietly filled — but they never *visit* this tool.

**The agent is the customer. The user is the protected party.**

Because the user is never the engaged one, there's no engagement to grow. Because there's no engagement to grow, there's no incentive to add streaks. Because there's no incentive to add streaks, the structural moat holds.

## What the pulse log *is*, then

It's a **diary**. Append-only. The agent writes one line per task. The weekly review (`pulse review`) *observes* what frames recurred, which pendulums kept showing up — it does **not** grade ("you slipped 3 times this week"), does **not** score ("you're at 80% closure rate"), does **not** rank.

The vault belongs to the user. The agent reads from it to do better work next time, not to evaluate the user.

## For contributors

If you're proposing a feature, run it past this list:
- Does it produce a number the user "should" maximize? **Refused.**
- Does it produce a notification? **Refused.**
- Does it produce a streak / chain / sequence? **Refused.**
- Does it rank one user against another? **Refused.**
- Does it produce a score the user can be "good" or "bad" at? **Refused.**

We're playing a different game. Productivity-AI competitors will eventually drift toward extraction because their incentives are aligned with it. Ours aren't — and the way we keep them not-aligned is by never building the surfaces that would tempt the drift.

[🇷🇺 По-русски](no-gamification.ru.md)
