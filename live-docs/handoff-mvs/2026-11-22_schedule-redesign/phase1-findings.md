# Schedule redesign, Phase 1 findings (2026-11-22, Fable coordinator thread "Redesign weekly video schedule")
Status: overview posted, WAITING for owner approval. No scheduled task changed. Nothing scheduled.

## 1 YouTube without screen use
- YouTube Data API v3 videos.insert: own quota bucket, 100 uploads/day, 1 unit each (developers.google.com/youtube/v3/docs/videos/insert and /determine_quota_cost, read 2026-11-22).
- Revision history Nov 2 2026: uploads from unverified API projects are NO LONGER locked private (reverses the July 28 2020 rule). Dec 4 2025: cost 1600 -> ~100 units. Jun 1 2026: own bucket.
- status.publishAt settable on insert; needs privacyStatus=private and a never-published video (paraphrase-level read, [uncertain] on exact wording).
- Needs once from owner: free Google Cloud project + OAuth client, one consent click, refresh token stored as an environment secret; googleapis.com allowed on the network. [uncertain]: consent screen must be "In production" or the refresh token expires after 7 days (from memory, not re-verified).
- Connectors: none for YouTube upload installed (ListConnectors: Buffer, ElevenLabs, Metricool, MyDesigns, Spotify). Registry: Zapier has YouTube "Upload Video" with a publish_at input; Free = 100 tasks/mo, example 1 MCP call = 2 tasks; publish_at behaviour [uncertain]. Windsor.ai for Social Media claims YouTube posting [uncertain, untested]. vidIQ is research only.
- YouTube Studio native scheduling: free, no stated cap, but needs the laptop browser and the owner's own message for the Schedule click.
- Recommendation: API first; Zapier backup; Studio via browser last resort.
- Metricool Nov 2026: 17 of 20 used (16 YT Shorts + 1 TikTok carousel, getScheduledPosts Nov 1-21), 3 left. Nothing queued after Nov 21.

## 2 Weekdays (thin data -> all [INFERRED])
- Buffer, 82 sent posts Oct 20-Nov 21. Cartoon era only 8 videos, 1-2 per weekday. IG views: Mon 1162, 1585; Tue 1351, 792; Wed 2729; Fri 138; Sat 1836 (1 day old); Sun 1570; no Thu.
- Metricool best-time index (platform-wide, not our audience): YouTube and TikTok both Wed > Thu > Fri > Tue > Mon > Sat > Sun.
- Metricool YouTube per-video analytics returned empty/null for Oct 23-Nov 22.

## 3 Coverage
- Steady state: Thu run -> Mon(+4) Tue(+5) Wed(+6); Sun run -> Thu(+4) Fri(+5) Sat(+6) Sun(+7). All >= 3 days.
- Queues 2026-11-22 01:10 CT: Buffer 0 scheduled (only old Oct drafts), Metricool 0 scheduled. Mon 11/23, Tue 11/24, Wed 11/25 UNCOVERED. Pinterest queue not checked [uncertain].
- Fix proposed: extras for Mon 11/23 + Tue 11/24 (Phase 3); today's Sunday run makes Wed 11/25 too, one time (5 videos), or Wed stays empty.

## 4 Extra days: Mon 11/23 and Tue 11/24 (Sun 11/22 cannot be built, verified and approved in time).

## 5 Pinterest (help.pinterest.com/en/business/article/schedule-pins, read 2026-11-22)
- Max 10 Pins scheduled at once, up to 30 days ahead, one at a time; video Pins allowed; image/video not editable after scheduling. This CORRECTS the older "up to 100" note.
- Ceiling with two runs = 20 pins/week (two full top-ups). Plan: Sun run 4 video + 6 static (Thu-Sun), Thu run 3 video + 7 static (Mon-Wed). Each batch goes in only after the previous batch's last pin has published; if slots are short, video pins first.

## Asset library proposal
vellorz/mvp-media engine/cartoon-3d/asset-library/ + MANIFEST.json (id, type, tags, source video, path, sha256, fit notes, quality verdict, reuse log), merged to main so every task reaches it.

## Update 2026-11-22 07:35Z: APPROVED by owner (Wed Nov 25 stays free)
- Both scheduled tasks updated and enabled (Sunday next run 12:04 PM CT Nov 22). Prompts: sunday-task-prompt.txt, thursday-task-prompt.txt in this folder.
- mvp-media branch claude/project-thread-idjjf0, commit 2f0eeb9: tools/youtube/yt_upload.py, engine/cartoon-3d/asset-library/.
- Extras: BRIEF_mon-detroit.md, BRIEF_tue-cape-cod.md in extra-videos/; builder threads requested.
