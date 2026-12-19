# Bridge state (Claude keeps this current; coordinator reads it for status answers)
Updated: 2026-12-03 06:05Z
- Transport: private repo https://github.com/ArtemiyZakorchemnyy/mvp-bridge (main). Claude writes inbox/, Antigravity writes outbox/.
- Antigravity host: PC DESKTOP-J4S6HTO, repo D:\AI\mvp-bridge, videos D:\AI\rick-reference (33). agy 1.5.22, scoped permissions, task "MVP bridge poll" every 15 min.
- Poller gate: skips while blender runs or free RAM < 4 GB (owner card Dec 3 pending: keep vs run alongside at 2.5 GB). Renders have priority.
- Tasks: T000 hello DONE (ack). T001 two-d-three-d-mix: ack received, analysis QUEUED (waits for renders; Lyon then Stockholm re-render run to ~13:00Z).
- Owner rules: bridge progress goes in every status answer; T001 runs when renders allow; Claude may queue its own Antigravity tests; no formal timed checks.
- Next: when T001 result lands in outbox/, summarise 2D/3D verdict (measured vs inferred) to owner; then fold into rules via the doc loop.
