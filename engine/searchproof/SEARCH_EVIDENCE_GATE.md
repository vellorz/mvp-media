# SEARCH EVIDENCE GATE (build-order step 0c, runs with the story uniqueness gate 0b, before any voice take)
Owner, Dec 22 2026: every video is built on something people search for now and, where possible, on a topic in the news; "Do not assume a video idea is search optimized. Back it up with real evidence"; "Show me that evidence for each video idea"; every idea completely unique and not already made by a competitor.

## Order (cheapest check first)
1. **Place check.** The poster is in the shop list and its place is not in the posted list. The Dec 22 run found Paris and London already posted only after a script was written, so this comes first.
2. **News.** Start from dated news and anniversaries, not from a story we like. Two dated items with links: published in the last 60 days, or an event inside the next 12 months. Open each page; a search result title is not evidence.
3. **Demand.** `python3 searchproof.py ideas.json OUTDIR`. Seeds are what a normal person would type (the topic), not our story title.
4. **Competitors.** Same run, `hook` = 3 or more phrases for the strange act, plus one in the local language. Open every hit that names the act. Then TikTok and Instagram (public pages or the PC browser), then Rick's own titles (`yt-dlp --flat-playlist https://www.youtube.com/@RicksClips3000/shorts`).
5. **Caption words.** Take the title words from suggestions that YouTube AND Google both complete, and from the most-viewed videos on the topic. Write 3 titles; every title holds one proven phrase in its first 5 words.

## PASS needs all of these
| Row | Pass |
|---|---|
| Place | in the shop list, never posted |
| News | 2 dated, opened links that really connect to the story |
| Demand | at least one topic phrase completed by both YouTube and Google, and the 5 most-viewed videos for it each above 50,000 views |
| Interest over time | Wikipedia daily views for the topic, last 30 days against the 90 before and against last year. Reported, not a pass mark: a falling number must be shown |
| Competitors | 0 SIMILAR videos of 90 s or less on YouTube, TikTok, Instagram (definition in STORY_UNIQUENESS_GATE.md); Rick never told it |
| Caption | 3 titles, each with a proven phrase |

The 50,000 line is our own judgement from the Dec 22 ideas, not a measured rule. Change it when our own posts show what works.

## Rules
- A source that could not be read is NOT RUN with the reason. It never counts as "nothing found".
- TikTok or Instagram NOT RUN = the idea stays CANDIDATE: script and sets may go on, no voice take. Only the owner can waive this, per video.
- Views say how big a topic is, not how many people search per month. Never write "search volume" for them.
- One SIMILAR short is enough to reject, even with few views. Do not reword the test to save a favourite.
- Two backups per run, so a rejection costs minutes.

## What the owner sees, for every idea (also the rejected ones, one line each)
Story in one sentence. Why now (dated links). What people type (phrases). How big (top views, Wikipedia trend). Who already told it (count, closest video with link). What was not checked. Verdict.

## Proof that the gate works (Dec 22 2026)
"King's guards burn houses at the Christmas coronation" looked excellent on demand and news and was rejected: more than 20 Shorts already tell it.

## Update, Dec 22 2026: TikTok and Instagram need a signed-in search
Tried on the PC with an empty browser profile and no login: all 8 story searches were blocked on both apps (login wall or error). Two Instagram topic pages opened and showed nothing on our stories, which proves little. So:
- Don't spend another run on logged-out searches. Do the web searches limited to tiktok.com and instagram.com, write both apps as NOT RUN, and ask the owner once per video: go ahead without it, or search in the app on their phone (give the 2 phrases).
- Ask as soon as the idea passes the other rows, so the answer is there before the voice take.
- Never use the owner's signed-in browser without their yes, and never get past a login wall or CAPTCHA.
