# Lyon (posts Tue Dec 8 2026) - STATE
Updated 2026-12-03 15:10Z (owner rule Dec 2: open faults, round, next step, hashes; update after every style-frame round, verifier round, render and owner review).

## Doc hashes read for this build (research/rick-style-spec/RESUME.md, entry 2026-12-02 7:10 AM CT)
- Guide v1.53 sha256 7d8a812a339e5fa6fb123c4ea79a321db808e8362dc386eabad7f1f96a8305f7
- Gap report (entry AE) sha256 383adbcb0db38f8a3dd3976cef735c1fd6624c669796723e91ac7c179165c988
- RULES_CONSOLIDATED.md (through 448) sha256 eb4e219863d962fba137c167a7e5fc637f4b4bbc21227cb767e9e51542201b9e (mvp-media idjjf0 455227e)
- Task prompts AW: sunday 91e37b9a843eebf43540341abaf4c63963c7edd8ba68cc6db124857fb81d3fd7, thursday b092463ef361f2e0d4ecde2a51c8c8e47135097482cbd40907a5fdb67f238d6e

## State
- Style frames: round 16 FINAL 18/28 lookcheck (REFERENCE_SHEETS/style_frames_r16/). Owner approved render after last round (Dec 2 02:31Z) though short of 26/28.
- Render package lyn1: mvp-media claude/project-thread-a76lkz 3084396, render-test/lyn1/ (lyn.blend 6 parts, sha256 145a4a6e74f5c5db8d23e1c6dbb6e10a91324400617f52f6234eabbe9c61552c, 255743600 bytes; pctest with speed A/B, pcrender, pcmask, pcencode, speed_lyn, README).
- PC render DONE Dec 3 (1908 frames, no failures; ~8.7 s/frame). Encoded 43 clips (203.7 MB) committed on the PC as 127fb44 in D:\AI\MVP-render\lyn1_push2 (worktree of D:\AI\shared\mvp-media), NOT pushed: PC git uses the bridge-only token (403) and the PC tool needs the owner's OK to push (decision card in thread). Rebase onto origin before pushing (branch moved). GPU_FREE_lyn1.txt written ~11:54Z.
- Masks: PC was 13 s/frame, moved to cloud: all 1908 masks pushed in render-test/lyn1/masks (395934c).
- Cloud source: /root/cc/src (scene_lyn, cast, post_stills_lyn, mask_lyn, gen_fx_lyn, gags). Container is ephemeral: the repo pack is the durable copy.

## Open faults (known at render)
- Row 7 contour widths uneven; S08, S13 thin ink.
- Row 9 mc plaid sinks near-black at night (S15, S19).
- Row 10 S11 mc / S12 r1 crescents.
- Row 13 S19/S22 light pools: only one character's shadow; S04 shadow pale.
- Row 14 shadows-only probe FAIL S04/S05: shadow overlaps 0.10-0.20 (limit 0.10), S05 arch flicker at f264 dissolve edge.
- Row 18 S15 townswoman arms read straight (noodle sag not visible).
- Row 22 S17 window candle flame still small on screen (enlarged lyn1).
- Row 28 arch legs 16-19 px (body legs x1.00 in lyn1, unmeasured).
- Rows 6, 23 judged on the video only.
- Verifier extras: S14 trumpeter grip unclear; S15 arm into hip. Fixed in lyn1: S05b calendar nail, S15 programme sinking.
- Motion (rules 443-448): propcheck no MOVER/CAMJUMP/DWELL; S15 programme FLOAT fixed; S20 programme FLOAT is its mid-hop wind tumble (by design). flashcheck pending on the finished mp4.

## Still to do
1. PC: join, sha, pctest A/B (switch to speed settings only if every mean < 0.5/255), pcrender, pcmask, pcencode, push clips + masks.
2. Cloud post: per-frame grade (post_stills_lyn functions + masks, REUSE params), dissolves at 260/1366/1746, captions from vo_text, flashcheck.
3. Music: none for Lyon yet (rule 396b setting-matched instruments); mix with vo_final.wav.
4. Verifiers + eye pass + kineticcheck, then Gate 2 via run lead.

## Dec 3 2026 21:30Z: finished video lyn3, at Gate 2
- Final: sun-lyon/video_lyn3/lyon_lyn3_2k.mp4 (1440x2560, 63.0 s, crf 20, GOP 15) + lyon_lyn3_preview.mp4 (720). Cloud master /root/cc/final_lyn1/lyn3_2k.mp4.
- Fix rounds: lyn2 (489d330/05e7841: S01 parapet, S05 study wall, S18 house cameras), lyn3 (55e3c52/00c4af4: S16 night shot, S18 end height, S05b page fall, S15 programme drop). Post scripts + fixed masks a76lkz 04b2470 render-test/lyn2/post.
- Checks: flashcheck PASS; bed/SFX PASS (SFX worst -8.3 LU); lookcheck gate2 13/28 (rows 2,3,4,8,9,12,16,17,20,21,22,25,26; row 14 pending indoor probe); kinetic LOW (move 35 %, burst 5 %, longest hold 6.6 s: shot design).
- Open (RECHECK_lyn3.md): S16 f1001-1067 dark static street with a black foreground spike; f957-1000 sky reads day under "December night"; S18 f1156-1165 still close to roofs; S18 f1166-1224 static hill shot with pennants hanging from no visible line. Owner decides at Gate 2.
