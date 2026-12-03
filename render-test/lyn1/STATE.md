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
