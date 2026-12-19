# CAM2 Rick camera movement, two independent measurers (Dec 10 2026 ~03:30Z, thread "Copy Rick's camera movement")
Why: every earlier camera number (G22, G148, G162, G168, rule 634) came from ONE measurer, and 2D probes could not separate pan from truck. The owner asked whether our camera insight is enough. It was not; this run measures Rick shot by shot with two independent measurers and grades each field.
Scripts and raw stats: cam2/ (measure.py, moves.py, stats.py; st_rick_ver.json = 10 videos with hand-verified joins, st_rick_auto.json = the other 15 with auto joins, st_pilot.json = rvk7p_pilot_v2).

## Method
- Frames at 270x480, every frame pair, caption band masked.
- **Measurer A**: ORB features on the frame EDGES only (centre below the top 22 % masked, where the characters are), RANSAC similarity (zoom, pan, tilt, roll).
- **Measurer B**: Farneback DENSE flow on a 12 px grid over the whole frame, robust IRLS affine fit. It also gives a far/near split: the translation of the top third vs the bottom third, to tell pan (equal) from truck (near faster) from orbit (opposite).
- Per frame: speed = |zoom| px at the top edge + |translation| + roll px. Smoothing: 7 f median, then a 5 f mean. Hold < 0.17 px/f (0.7 px/f at 1080). Fast >= 5 px/f (20 px/f at 1080, same as kineticcheck). Family = the largest component.
- Moves = runs of one family of 6 f or longer. Shape = where the speed peak sits (< 0.3 snap, > 0.7 build, else in-out).
- Shots = between verified joins (10 videos), or auto joins (15 videos; the auto joins over-split on fast whips).
- Grade = A/B agreement on the same frames or moves: >= 99 % = RULE, 75-98 % = GUIDANCE (rate printed), < 75 % = [uncertain].

## Rick (verified-join set 537 s; auto set 718 s in brackets) vs our pilot v2 (21 s)
| field | A/B agree | grade | Rick A / B | pilot A / B | gap |
|---|---|---|---|---|---|
| camera moving (frames) | 91-92 % | GUIDANCE | 90 / 87 % (89/86) | 99 / 94 % | ours slightly too busy: Rick has short holds |
| hold length when he holds | (from moving) | GUIDANCE | median 14-16 f, p90 30-45 f | one 38 f hold | add short holds between moves |
| fast frames (>= 20 px/f @1080) | 85-89 % | GUIDANCE | 34 / 22 % (27/19) | 21 / 14 % | ours about 35 % slower |
| peak speed per move p50 / p90 (px/f @270) | - | GUIDANCE (both agree on the gap) | 5.7/20.9 ; 3.9/17.5 | 3.1/11.4 ; 4.4/13.6 | p90 too low by about 35 % |
| moves per 10 s | 77-79 % (+-1 per shot) | GUIDANCE | 12.4 / 10.9 (10.7/9.8) | 15.9 / 8.4 (measurers split) | Rick: ~1 move per second, chained |
| move length p10/p50/p90 | as above | GUIDANCE | 8/17/41 ; 8/20/46 f | B: 10/37/56 f | ours are ~2x longer single moves |
| enters the shot already moving | 88-94 % | GUIDANCE | 94 / 92 % | 88 / 89 % | OK |
| still moving at the join | 88-90 % | GUIDANCE | 83 / 80 % | 100 / 89 % | OK |
| family mix of moving frames | 68-72 % per frame | [uncertain] per frame; the AGGREGATE mix matches within 4 pts on both measurers | push 39-47, pull 15-17, pan 16-21, tilt 13-18, roll 3-11 % | push 32-49, pull 6, pan 31-44, tilt 2-3, roll 11-16 % | BOTH measurers: too much pan, almost no tilt/crane, too few pulls |
| easing shape | 69-70 % | [uncertain] (G148 found the same 1/3 split) | snap 33-37, in-out 33-38, build 27-31 % | snap 17-28, build 39-56 % | too few snap starts |
| full-speed share of a move | - | GUIDANCE (both agree) | median 0.33-0.37 | 0.46-0.52 | ours too linear |
| push size p50 / p90 | - | GUIDANCE | +13-16 % / +100-140 % | +8-22 % / +38-65 % | big crash pushes missing |
| handheld jitter (slow shots, px @270) | - | GUIDANCE | A .12-.13, B .04-.07 (= tracking noise) | A .14, B .03 | NO handheld shake in Rick: keep cameras clean |
| far vs near motion (B only) | single measurer | INFERRED | pan-like 79-81 %, near-faster truck 9 %, orbit 1-2 % | pan-like 60 %, truck 23 % | Rick's lateral moves are mostly ROTATIONS (pan/tilt from a near-fixed spot), not dollies |
| move start on a word onset (+-3 f) | - | [uncertain] | 65-67 % vs chance 63-68 % | - | no word lock found beyond chance (words are too dense for +-3 f; G162's key-word timing stands) |

## By eye (rick_tilt_pull_snap_examples.jpg, 6 moves both measurers agree on)
- TILTS follow something down or along a line to where it lands: oil poured off a ship down to the sea (#04 f21-61), a rope from a coffin up to the bell (#10 f46-90).
- PULLS reveal the next person or place: close-up to a two-shot (#03 f1326), deck to the captain at the wheel (#04 f613).
- SNAP PUSHES enter a space and settle: through a carriage window to the seated boss (#03 f796, +110 %).

## Recipe (camrick, default for builds)
1. Break each shot into a CHAIN of moves about 0.6 s long (8-46 f), with a short hold (about 15 f) in about 1 of 3 gaps. Moving frames about 87-90 %.
2. Family budget for a video: push ~40 %, pull ~15 %, pan ~18 %, TILT/CRANE ~15 %, roll <= 7 %. Tilts follow a falling or connected object to where it lands. Pulls reveal the second character or the place.
3. Lateral moves are pans and tilts of a camera at a near-fixed spot (rotate the aim), not dollies. Keep trucks for travelling subjects (G162 airborne/vehicle follow).
4. Easing: rotate snap / in-out / build about equally. The full-speed stretch is about a third of the move. No linear keys.
5. Peak speeds: p50 ~4-6 px/f at 270 wide (16-24 px/f at 1080), p90 ~18-21 (70-84 at 1080). Fast frames 19-34 % on this probe.
6. Enter about 90 % of shots already moving. No handheld shake.
Rule 634 per-action moves and G162 action defaults still win inside an action window; this recipe fills the rest.

## Result of the camrick pass (Dec 10 04:45Z; mvp-media alpiq3 ee5b899 = v2, fe4978b = v3)
- v4 day blend, S04/S06/S07/S11 preview (Cycles 270x480, step 2), re-measured with the same probe. Before -> after: tilt 0 -> 8-10 % of moving frames (Rick 13-18), moving 100 -> 90-94 % (Rick 87-90), snap starts 2-5 -> 5 of 9-11 moves, full-speed share .35-.41 -> .23-.38 (Rick .33-.37). Pans 53-62 -> 40-50 % (Rick 16-21): NOT closed.
- v3 adds RAY mode: a pan-led shot (lateral travel > 1.5x along-view) becomes a PULL REVEAL that starts halfway to the lead head and lands on the base path by 70 % of the shot, or a push along the end view ray. S11 became a pull reveal (close on the postman, snap back to the street). Guards pass.
- LESSON: a post-pass cannot remove pans that the shot design needs (walk tracks); after the reveal the base track runs on. The pan/tilt/pull budget must be planned when the shot is built.
- BUILD-TIME RECIPE (for the camera planner, INFERRED from the measured mix): per video aim for about 4 push : 1.5 pull : 2 pan : 1.5 tilt of the shot-level moves. Give every 3rd-4th shot a pull reveal (close on the lead, back to the group or the place), give any falling, poured or hanging object a tilt that follows it to where it lands, track walks with a push or a hold more often than a lateral pan, and chain moves of about 0.6 s with half-second holds.
- Our auto-join detector splits a shot at a fast pull (D spike), so moves under ~10 f at the start of a shot are missed by moves.py on our renders. Read fast moves from the per-frame speeds, not from the move list.

## camrick v4 per-shot planner (Dec 10 05:35Z, alpiq3 c276577, sha f070ec2e)
- PLAN (per blend; SHOTS = that blend's shots): shots whose keyed prop (non-cast) drops >= 0.25 m get TILT-FOLLOW (aim follows the prop down). Pan-led shots (lateral > 1.5x along-view) keep a pan for about 18 % of shots (the strongest tracks), the rest become RAY moves (pull reveal / push alternate). Extra head-anchored PULL REVEALS on dolly-in shots until about 1 shot in 4 pulls. Everything else gets chain + holds + easing + tilt-in, as before.
- Tested on all 9 pilot shots (day/interior/night v4 blends). clipgate GATE=warn shows no new faults. Measured on 7 shots (before -> after, A/B): tilt 3 -> 12/14 %, pull 11/9 -> 12/16 %, roll 13 -> 5/9 %, pan 49/34 -> 41/26 %, push 25/41 -> 31/36 %. Tilt, pull and roll are now inside Rick's band; pan is still above it (walk tracks); push is a little low.
- LESSONS: the falling-prop scan must skip cast parts (hand cards drop too). Pulls only pass the guards when they start close ON a head and land on the base path. Reel handoff/2026-12-10_camera/camrick_v4_rick_before_after.mp4.
- v5 (alpiq3 bb06511, sha b9ffd539): LAT .3 / TLAT .4 defaults. S07 pans went from 58 % (before) / 31-63 % (v4) to 27-44 %, guards clean. Includes the Reykjavik thread's blend-name SHOTS wrapper. Queued for pilot v7.
- v6 (alpiq3, Dec 11): CRASH entry push. The first shot of each blend starts at 2x the distance and snaps in over 13 f (zoom about +100 %, matching Rick's push p90). Fallbacks are 1.6 and 1.35. Day S04 passes the guards; interior S09 is blocked by the wall behind the camera and falls back to chain+lat+tilt. Sheet handoff/2026-12-10_camera/crash_push_S04_v6.jpg.

## Re-grade of the family mix (Dec 11 00:25Z)
The family mix is defined on MOVING frames, so agreement should be scored there. Earlier it was scored on every frame where either measurer saw motion. Frames where BOTH measurers see the camera moving: family agreement 77.6 % (n 31,107). Moves faster than 1.25 px/f: 80.6 %. Fast moves: 84.0 %. The push 39-47 / pull 15-17 / pan 16-21 / tilt 13-18 / roll 3-11 % mix is upgraded from [uncertain] to GUIDANCE (78-84 %). The main confusions are pan vs push and push vs tilt; zoom combined with a vertical shift is the classic 2D ambiguity.

## Depth parallax, third measurer (2026-12-11, gap AY.6)
paraA.py (ORB) and paraC.py (DIS) in cam2/. Window class agreement A-B 58.5 %, C-B 59.9 %, C-A 60.2 % (all three 45.7 %) on 10 videos: [uncertain]. A and C: pan ~60 %, truck ~21 %, far-faster ~13 %, orbit ~6-7 %; B 89 % pan. Pilot v4 is the same as Rick within noise (C pan 59 %). Rotation-vs-dolly claim downgraded; no depth-move pass.

## v7 PUNCH (2026-12-11, gap AY.7)
Speed gap is the big push: Rick push zoom p90 +101-139 %, ours +45-56 %. camrick v7 6eca71d: mid-shot snap push-in (-45 % distance, <=14 f) on every 2nd plain shot. S07 preview +85 % (A) in 14 f, fast frames 3 -> 18 %.

## v7 pilot mix (2026-12-11, gap AY.8)
Pilot with v7 (A/B): push 38/48, pull 8/17, pan 29/16, tilt 13/14, roll 11/6. B is inside Rick's band on every family; A still reads pans high on S04 (a walk track). Shake/jitter: no gap (the numbers were measurer artifacts).

## Pilot v6 PC render (2026-12-11, gap AY.9)
camrick v4 in the real render: moving and tilt now Rick-like; pans 39/25 %, pulls 8/9 %, roll 12/11 %, push zoom p90 +50/+29 % still off; moves 14-15 f at 15-17 per 10 s (Rick 18-19 f, 10-11). v8 MOVESCALE 1.6 is queued and will be confirmed on the v7 render.

## Noise-free bench (2026-12-11, gap AY.10)
synthproj.py (blender, projects set vertices through cam_S) + synthfit.py (similarity fit -> measure.py format). This measures the camera only. Pilot v8.1: push 31, pull 10, pan 39, tilt 19, roll 1 (Rick ~45/15/17/16/<=8). Remaining pans = shot design.

## v9 (2026-12-11, gap AY.11)
Pop fix before camkick windows; planner counts whips toward the pan budget. Bench pans 39 -> 33 % (Rick ~17); what's left is the whips.

## v10 + lens/dolly (2026-12-11, gap AY.12)
Punch now lands on more shots (bench push zoom p90 69 %). Rick push lens-vs-dolly test cannot separate the two (our dollies read lens-like) = uncertain; keep dolly.

## Third measurer + newest-five targets (2026-12-14, gap AY.15)
Codex T091 independent measurer. Newest-five bands (3 measurers): push 29-38, pull 11-18, pan 23-33, tilt 12-20, roll 6-12 %; push p90 ~+100-145 %. Pan excess mostly closed against this target; push size and pulls are the gaps.

## AY.17 (Dec 14 23:35Z): v8 render, crash length, lensblock, Codex T100
v8 render mix matches newest five on B; push zoom p90 +44/+34 vs +100 is the gap (13 f crash hidden in the cut trim). camrick v14 (dccf83f): CRASHL 30, PUNCHL 22, lensblock compares the blocking object (S04 crash3.0 started inside W_ware1_blk; base was excused because a J3b wipe blocks it too). S04 preview crash1.6 push p90 +70 % (A). Codex T100: newest-five big pushes (>= +60 %) ~3 per video, mid-shot, 11-51 f; shot-start p90 +67 %; whips ~0 in #21-25.

## AY.18: Codex T101 guard fixes -> camrick v15 (9705bcd): per-frame scene evaluation in check/lensblock, LOS every 6 f, post-blend re-check. S04 crash2.0, S11 ray-push+big.

## AY.19: held-out #34/#35 A/B: push 40/44 pull 14/12 pan 19/21 tilt 15/20 roll 12/3, push p90 +83/+79, 13.3/11.4 moves/10 s. Targets now push 30-44, pan 19-30, push p90 +80-145.

## AY.20: Rick 4-5x pushes = DIVES into the named thing; camrick v16 (9217fc2) DIVE + HMAX .66 + SIZE floor .22 W + CENTER (framecheck pair; lead slot .35/.65); framecheck v2 (lead+far figure).
