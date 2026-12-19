# Full Reykjavik video (owner Dec 16 01:26Z): posting-ready ~60 s, Blender route, ready for Thursday
Lead: thread "Get Rick-style video ready for Thursday" (5kt6vs). PC window: tonight until ~midnight CT, Wed ~1 PM to late night CT. Never overnight.

## Facts
- Base blend = rvk6p (tegld4 9ef26b5 render-test/rvk3/rvk6p.blend.part0-2, sha 9a1bce73) = rvk6s FULL video, all shots.
  PC copies after pilot patches: D:\AI\MVP-render\rvk7\rvk7_{day,interior,night}.blend (each holds ALL shots; mode = rickfinish look).
- Shot plan: tegld4 render-test/rvk3/rvk6/rvk6_shotplan.json (30 fps, words per shot). VO v2 narrator690: 5kt6vs render-test/rvk7/sound/vo_v2_narrator690.words.json (56.50 s, drop-in).
- v10 chain_rvk7n.bat (5kt6vs a4ef81c0) runs the whole pass stack on ALL shots of the 3 blends -> rvk7n_*.blend, but gates/renders only the pilot S04 S06 S07 S08 S11 (day), S09 S10 (interior), S12 (night). Running tonight, done ~11 PM CT.
- REST shots (to render tomorrow from the rvk7n_* blends): S02 0-128, S03 122-180, S15 891-1015, S16 1009-1073, S17 1067-1177, S19 1171-1267, S20 1261-1346, S21 1340-1454, S23 1448-1513, S24 1507-1561, S25 1555-1606, S26 1600-1672, S27 1666-1786 (~1100 frames, ~2 h render).

## What each thread delivers by 03:30Z (9:30 PM CT) for the REST shots
- Sets: blend/mode per rest shot (day / interior / night(N) exterior), any fix for night exteriors (S20 S21 S24-S26: interior MODE on rvk7n_night is wrong for them -> propose a 4th blend or a post-pass), stills of every rest shot.
- Camera: camrick/camkick/framecheck coverage for rest shots (KRANGE is 177-893 in v10), joins between pilot and rest shots, any per-shot fix.
- Motion/poses: walk/pose/prop passes on rest shots (S15 wrap tearing, S17 register/tower, S21 paper rolls, S24-S26 crowd + book wave, S27 fisherman read), ACTS strings for rest shots, clipgate shot lists.
- Faces: face cards/headpass/eyeline on rest shots, any missing kinds.
- Music/sound: full-length mix v2b over the whole VO (0-56.5 s) + SFX events for all shots (20-30/min), captions567 for the full VO.
- Capture: clipgate + limbread + idleprobe dry-run of the rest shots on a cloud copy; list blocking faults with frame numbers.
All drop-ins: scripts that run on rvk7n_*.blend AFTER the v10 stack (chain_rvk7r.bat, lead writes it), pushed to your branch, sha in your reply. Treat owner rules (604 Rick identical, 692 clipgate blocking, no paste-commands) as standing.
