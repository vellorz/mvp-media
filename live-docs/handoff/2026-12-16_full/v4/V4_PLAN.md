# Reykjavik v4: owner review notes (Dec 16 20:42Z) -> fixes -> PC render
Lead: thread "Get Rick-style video ready for Thursday". Base = v3 blends (5kt6vs pack_7r):
rvk7r_day_v3 (S02-S12 day: S02 S06 S07 S08 S11 S17), rvk7r_interior_v3 (S03 S09 S10 S15 S16 S19 S21 S23 S24), rvk7n_nightx_v3 (S20 S25 S26 S27).
(Check shot->blend in handoff/2026-12-16_full/render/ASSIGN.md before applying.)

## Note -> shot (frame = s*30) -> owner thread
| t | note | shot / frames | owner |
|---|------|---------------|-------|
| 2 s, 53 s, all | arms come out of rectangular slots (arm-root ink rectangle on torso sides) | GLOBAL (cards/arm tubes) | faces "Fix arm sockets, kid outlines and face glitches" |
| 37, 53 s | kid outlines too thick vs body | S17 S25 + all kids | faces |
| 37, 43 s | faces glitch (right kid, left man) | S17 ~1110, S20 ~1290 | faces |
| 36 s | woman's top half glitches | S17 ~1080 | faces + motion |
| 46 s | bottom outline of body glitches | S21 ~1380 | faces |
| 13 s | crate levitating by the man's ship | S07 ~390 (FISKU crate bottom right) | sets |
| 46 s | lighting too bright, not Rick | S21 desk/lamp (and check all interiors) | sets |
| 18 s | pulling motion not cohesive | S08/S09 ~540 | motion "Capture Rick's character motion exactly" |
| 21 s | paper pulled from press pops into existence | S10 ~630 | motion (+ sets for prop) |
| 32 s | kids' body movement not Rick | S15 ~960 | motion |
| 38, 53 s | hands/arms go through books | S17 ~1140, S25 ~1590 | motion |
| loudness | too loud / too quiet spots | mix | music: DONE mix_full_v2d.wav (BA.8) |
| 56 s | ends on the man, not the poster payoff | S27 1714-1786 | lead: DONE s27end.py (poster whole + reader) |

## Drop-in contract (every thread)
1. Deliver a Blender pass script runnable headless on the v3 blend: `blender -b X.blend -P script.py` (env vars documented in its header), idempotent, saves nothing unless told (lead saves).
2. Say WHICH shots/blends it touches and the order relative to existing passes (default: run after everything, before gates).
3. Proof: low-res stills of the fault frames before/after + gate results (clipgate, headseat, faceclear on touched shots).
4. Push to 5kt6vs (or your branch + sha) and drop a note in handoff/2026-12-16_full/v4/DROPINS.md.
DEADLINE for drop-ins: 00:30Z (6:30 PM CT). PC render starts as soon as they're applied; late fixes go into a second pass on only those shots.

## Render
PC (on tonight, owner's word) renders; cloud workers take overflow ranges. Output 1080x1920 parts -> render_v4/; assemble with mix_full_v2d + captions567 -> final/reykjavik_full_v4_*.
