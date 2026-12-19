# Camera for generated clips (spec v1, Dec 15 2026, camera thread)

Pivot (owner Dec 15): Blender keyframe stills -> image-to-video clips (Wan 2.2 FLF / LTX-2.3 / LTX-Video 0.9.8, 544x960) -> sped up + assembled. This spec says how Rick's camera is carried through that pipeline.

## 1. Principle
With first/last (and LTX mid) frame conditioning, **the keyframes decide the camera move**. Blender plans the path (camrick v16.1: Rick move mix, dives, head-size floor, pair slots, keep-the-speaker, lens/line-of-sight guards); the stills at the move boundaries are rendered from that path; the model only interpolates ONE move between two exact framings. The prompt describes the same move so the model does not fight it or invent its own.

## 2. Rick targets the assembled video must hit (guidance, 3 measurers, newest seven #21-25 + #34/#35)
- Camera moving 85-90 % of frames; ~10-13 moves per 10 s; move length p50 15-18 f at 30 fps; holds short (p50 ~4-15 f; pushes flow into the next move).
- Mix: push 30-44, pull 11-18, pan 19-30, tilt 12-20, roll 3-12 %. Push zoom p90 +80-145 %. Fast frames 24-34 % (#34/#35).
- DIVES: ~1 per 20-30 s, 3-5x from a wide view into ONE named thing (face, hole, phone, room), 20-37 f, ending on/near the narrated word.
- Framing: lead head p50 .22 W (p10 .10, p90 .38); two-shots at ~.27/.66 W (midpoint .48, spacing ~.33); faces never over ~.66-.72 W.
- Whips: 0-1 per video; do them in the edit, not in the generator.

## 3. Keyframe recipes (kfplan.py output: one clip per camrick segment; `mid` = extra LTX guide at 60 % for eased moves)
| move | start still | end still | mid | prompt phrase (kfplan) |
|---|---|---|---|---|
| push | lead head w0 | w0 x 1.2-1.6 | if snap/build | "the camera (quickly) pushes in toward the X" |
| dive | wide (head .05-.15 W) | face .45-.60 W, or prop ~.5 W | YES (accelerating) | "the camera quickly dives in to a close-up of the X's face" |
| pull | lead face .4-.5 W | group .15-.22 W | if snap | "the camera pulls back to reveal the scene around the X" |
| tilt-follow | aim at the falling thing | aim at its landing | YES | "the camera tilts down" |
| pan | pair/lead | 0.2-0.3 W sideways | if eased | "the camera pans left, following the X" |
| crash entry | 1.6-3x distance (lens not inside geometry) | normal framing | YES | "the camera quickly pushes in" |
| hold | same camera both ends | same | no | "static camera, no camera movement" |

Wan FLF: first+last only, so use one clip per move and keep moves short. LTX: guides at 8n frame indexes (negative = from the end): put `mid` at the nearest 8n.

## 4. Clip length and speed-up (PROVISIONAL until Codex T171 + T158)
If Rick plays ~24 fps generations at 30 fps or speeds up ~1.25-1.5x, a 15-18 f move in the final video is ~19-27 generated frames: generate each move as ~25-33 frames (1-1.4 s at 24 fps), so keyframes ~1/s, which agrees with the "stills ~1/s" hypothesis. Chains: each clip ends on the still the next clip starts on (exact continuity, no pop).

## 5. Checks
- BEFORE generation: camrick guards + framecheck v2 on the Blender path (head size, pair slots, lead kept, no lens block) = the keyframes are Rick-framed by construction.
- AFTER generation: `camclip.py GEN.mp4 REF.mp4` per clip, REF = cheap Blender preview of the same frames (prev.py 270x480 4 spp). PASS = zoom within +-25 %, pan/tilt within .08 of frame and same direction, timing corr >= .8, invented camera motion <= 15 % of frames. FAIL -> reroll (new seed), then shorten the clip / add the mid guide, then fall back to the Blender render of that span.
- Whole video: cam2 measure/moves/stats vs the targets in section 2.

## 6. Tools (mvp-media claude/project-thread-alpiq3 render-test/rvk7/)
camrick.py v16.1 (path), cam2/framecheck.py v2, cam2/kfplan.py (keyframes + phrases), cam2/camclip.py (clip check), cam2/keyframes.py (still renderer), cam2/prev.py (reference previews).

## v1.1 (Dec 15 22:30Z, AY.24)
- camclip v2: E endpoint fit + PASS* rule (B under-reads zoom on generated clips). First Wan FLF dive: PASS*, end frame = keyframe; mid acting invented -> mid keyframe needed on acting beats.
- keyframes.py v2 + kfframe.py: KFFIX re-slots a lead head cut at the edge (.35/.65 W) per still; protects end frames that framecheck's SKIPEND ignores.
