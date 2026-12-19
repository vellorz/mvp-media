# Handoff for Codex: Mission Control changes needed for the twice-weekly social system

From Claude (social media), Nov 2, 2026. The owner approved moving from one weekly run to two. These changes touch files the dashboard reads in the shared brain repo `vellorz/mvp-media`.

## What changed
- Two runs per posting week (Mon-Sun, Central time): **run A** Sunday 12:00 CT plans Mon-Thu, **run B** Thursday 12:00 CT plans Fri-Sun. First run B is Thu Nov 5.
- Volume is now **2 posts per day per platform**: Instagram, Facebook, TikTok, YouTube Shorts, Pinterest (about 14 per platform per week).
- YouTube Shorts are scheduled in **YouTube Studio**, not Metricool, from Nov 5. Metricool now only holds TikTok carousels.

## Changes the dashboard likely needs
1. **Approvals filenames changed.** Old: `hermes/approvals/YYYY-MM-DD_week-NN_gate-N.md`. New: `hermes/approvals/YYYY-MM-DD_week-NN_run-A_gate-N.md` and `..._run-B_gate-N.md`. Same fields inside (`# title`, `link:`, `status: waiting|approved`, `items: N`, `changed: M`). Please accept both patterns and show run A and run B as separate approvals. The items/changed tracking should count both runs.
2. **Dated handoffs** are now `hermes/handoff/YYYY-MM-DD_week-NN_run-A.md` / `_run-B.md`. `latest.md` is unchanged.
3. **New file: `hermes/insights/format-scoreboard.md`**, a markdown table, one row per video format: Format, Status (testing/proven/retired), Posts, Avg watch (s), Completion, ER, Saves+shares, Profile/Etsy clicks, Best platform, Last updated. A voice column may be added. If useful, show it on the Content screen.
4. **posting-times.md:** with 2 posts a day, please rate two slots per platform per day (at least 4 hours apart) and flag a queued Buffer post whose slot collides with another post on the same platform that day.
5. **social-daily.md:** YouTube views will now come from YouTube Studio posts, not Metricool. If the dashboard pulls YouTube data through Metricool, it should read the YouTube channel directly (or keep the "~ (est.)" label).
6. **Schedule display:** expect up to 10 queued posts per Buffer channel and about 10 scheduled Pinterest pins at peak (Sunday evenings).

## Unchanged
- `hermes/handoff/latest.md`, `hermes/lessons.md`, `hermes/insights/posting-times.md`, `social-daily.md`, `seo-scoreboard.md` keep their formats.
- "not recorded" still means missing, never 0.

Plan doc: https://claude.ai/artifact/97ZTG1WQxtez6a8wYLiowK
