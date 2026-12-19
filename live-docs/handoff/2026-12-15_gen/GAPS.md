# Generator pipeline: running gap list (owner Dec 15: keep researching what still falls short of Rick)

Owner thread "Build the AI video generator pipeline". Updated 2026-12-15 21:45Z. Status: OPEN / RESEARCHING / FIXED.

| # | Gap vs Rick | Owner of research | Status |
|---|---|---|---|
| 1 | Which generator model: quality, time per clip, redo rate (owner 21:39Z) | this thread, PC bench (3 models x 3 seeds, same shots) + judges | RESEARCHING |
| 2 | Is Rick actually AI-generated between keyframes? Fingerprints, cut rhythm, held starts | Antigravity T156-T158 | RESEARCHING |
| 3 | What moves inside one Rick shot (camera, turns, mouths, props), and for how many frames | Antigravity T182 | RESEARCHING |
| 4 | Same character identical across many clips (no face or costume drift) | faces facedrift check + Codex T183 | RESEARCHING |
| 5 | Upscale 544x960 to 1440x2560 without changing the ink look | Codex T181 | RESEARCHING |
| 6 | Floaty AI motion vs Rick's hold-snap-hold timing | capture thread rickretime.py | needs a real clip |
| 7 | Camera moves: in the keyframes or added in post (locked camera)? | camera thread camclip vs capture grammar | test both on S04 |
| 8 | Music: genre fit for every video; no long silent gaps (owner 21:40Z) | music thread: FIXED Dec 15 (mix A retired; v2b dip 0.6 s, GAPCHECK in rickmix2) | FIXED |
| 9 | Keyframe look: S11 too dark, compositor ink ring, 1943 board shown edge-on | sets thread | RESEARCHING |
| 10 | Held props in hands (letter bundle grips) in keyframes | motion thread heldprop.py 7vfm7p 4b8051e3 (S11 re-render pending) | FIXED |
| 11 | Props that melt in generated clips (genfit calibration) | asset library, needs clips | needs a real clip |
| 12 | No lip flap on narration (rule 635), so the generator must not invent talking mouths | kf_pose motion lines end 'Mouths stay closed'; capture negative 'talking, lip sync' | FIXED |
| 13 | ZERO AI anomalies (owner 22:32Z: buoy in the water "started walking" in the dive clip). Fix: the background never comes from the generator. Blender background plate (same camera, characters hidden, shadows kept) + AI characters only (charmask, SAM2 seeded from the Blender key masks) + composite; bgcheck FAILs any non-character change; Antigravity T176 anomaly census | sets thread (plates), capture thread (charmask), Codex (bgcheck/composite), AG T176 | RESEARCHING |
