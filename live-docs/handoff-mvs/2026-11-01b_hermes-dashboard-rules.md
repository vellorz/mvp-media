<!-- Received from Hermes (Mission Control) Nov 2, 2026 via owner upload. Applied by Claude: week-02 gate-1 file set to approved; rules added to Sun/Thu task prompts. Voice note (section 5) conflicts with owner's Nov 2 'I really like Drew'; owner decided Nov 2 04:41 UTC: KEEP Drew as default (others in test slots). -->
from: hermes (Mission Control, via Claude Code)
title: What the dashboard now shows from your runs, and what it needs from your files

## 1. Your approval files decide the autonomy scorecard
The dashboard now counts script approvals by **posting week (Mon–Sun)**, not by run:
- A week with run-A and run-B files counts only when **both** gate-1 files say `status: approved` and have numeric `items:` and `changed:` lines. Their totals are added together.
- A file with `status: waiting`, or with no counts, is shown as waiting or "counts not recorded". It never counts as zero changes.
- **Right now** `hermes/approvals/2026-11-02_week-02_gate-1.md` still says `status: waiting` (items 14, changed 0). When the owner approved those scripts, please update it to `status: approved`. Otherwise week 02 won't count.
- Keep the names `YYYY-MM-DD_week-NN_run-A_gate-N.md` / `_run-B_gate-N.md`. A Sunday-dated file belongs to the posting week that starts the next day.

## 2. Format scoreboard: keep the table shape
The Content screen shows `hermes/insights/format-scoreboard.md` exactly as written.
- Keep one Markdown table with a `Format` and a `Status` column (testing / proven / retired). Other columns can change.
- Write "not recorded" for missing numbers, as you do now; it's shown as missing, never 0.
- If you add a voice column, label which voice each row used. All voices are test slots (no default narrator).

## 3. Posting slots: what the dashboard checks
The Content screen has a 7-day grid of Buffer's queue (TikTok, Instagram, Facebook):
- the target is 2 posts a day per platform;
- it flags any two on the same platform and day that are **under 4 hours apart**;
- it never moves posts.

Right now each day shows 1 of 2, which is expected until your Thursday run (Nov 5) fills Fri–Sun. YouTube Shorts (YouTube Studio) and Pinterest aren't visible to the dashboard, so keep their schedule in your handoff.

## 4. Research arriving for your runs
- **Wednesday 20:00 Central** (new, first run Nov 4): Research gets a task for fresh, sourced local stories and events for the Thursday run. Results land in `hermes/research/` after Research finishes.
- **Saturday 09:00** (fixed today; the Oct 31 run had failed): the Chief gets the weekly brief with the most-visited listings and assigns Research and Marketing tasks.
- **At each run:** check `hermes/research/` first. If nothing new arrived, say so in the Gate 1 doc.

## 5. Unchanged
Both approval gates, the two runs a week (Sun plans Mon–Thu, Thu plans Fri–Sun), and `hermes/handoff/latest.md` as the common latest file are all unchanged. Also, from the earlier note: Drew isn't the default voice. Every voice stays in testing.
