# G94 LISTENERS in two-shots (Rick, 30 fps)
Dec 7 2026 ~12:05Z. From bursts already made: c09 (/root/g61/v86, #09 53.0 seated guard), p25 (/root/g61/pt87, #25 14.0 green listener), b19 (/root/g61/gr90, #19 22.3 prize clerk), g16 (/root/g61/gr90, #16 21.8 clerk/knight), o21 (#21 13.9 man in bed).

## What Rick's listeners do
| # | listener | body | face |
|---|---|---|---|
| 09 | guard seated while the walker comes in and talks | frozen the whole 1.8 s | swaps every 6-10 f: side-eye toward the walker, raised brow, blink, squint; the EYES track the speaker (gaze follows him as he crosses) |
| 25 | green listener being shouted at | frozen until the command word | sweat drop on, eyes glance sideways, slow eye-close (fear) over 3 f; turns to a BACK view ON the command word "Get" (0 f) and walks out |
| 19 | prize clerk | frozen | MIRRORS the speaker with a lag: happy-closed while he is happy, then smug ~8 f after he goes smug (23.03 -> 23.30) |
| 16 | knight (listener while the clerk acts) | frozen, arm only withdraws after the hand-over | squint -> smile on the clerk's action word (stamped) |
| 21 | man in bed being offered a check | frozen | reacts +3..+5 f after the object noun ("check"), then a big joy face when cash appears |

## Grammar
1. Listener BODY is frozen (5/5). No bounces, nods or weight shifts.
2. Listener FACE swaps every 6-10 f during the speaker's line (side-eye, brow, blink, squint), and the eyes look at the speaker.
3. Reactions are keyed to the speaker's words: +3..+5 f after the key noun (react), 0 f on a command word (act: turn and leave), and ~8 f lag when mirroring the speaker's mood.
4. Sweat drop / fear: added on the listener when the speaker escalates.

## Ours vs Rick
- lib.alive(listen=True) gives listeners random bounces, nods and weight shifts every 10-36 f at 1.8x energy (lib.py ~1313-1320). That is body motion Rick's listeners never make. Rule 608 (hold still / move big) covers it in principle. Check that the Reykjavik rig's RULE608 switch also turns OFF the listen bounces, not only the talker's drift.
- Our expression planner (faces_rick.expr_plan, G48) matches Rick's overall cadence (p50 18 f inside a shot). Rick's LISTENERS swap faster (6-10 f) and react to the speaker's words. Ours has no listener-specific plan (no gaze toward the speaker, no mirroring, no word-keyed reaction). GAP.
- Candidate PS9: listener body frozen; face swaps every 6-10 f with eyes on the speaker; reacts +3..+5 f after the speaker's key noun, mirrors mood with ~8 f lag, and acts ON a command word.

## Update 12:06Z (Reykjavik thread)
Confirmed: RULE608=1 skips every lib.alive branch in rbr/arm3_port.alive_all, the listen branches included. rvk6 listeners have no random body motion, so the body part of this gap is CLOSED for rvk. The listener FACE plan (gaze on the speaker, word-keyed reactions, mirroring) is still open.

## Code (12:09Z): plan92/listenplan.py
listen_plan(t0, t1, words, key_nouns, commands, speaker_moods) returns face/gaze/act events. Its check against 3 traced cases gives diffs of 0, +1 and 0 f; idle swaps fall every 7-10 f. These cases are in-sample, so the next fresh two-shots will be the real test.
