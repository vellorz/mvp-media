# Owner's-eye pass: lyn2 (lyn2_small.mp4, 30 fps, 1890 f)
Fresh verifier. I watched every 2 fps sheet and stepped frame by frame through f0-69, f240-287, f160-206, f300-344, f715-783, f888-934, f975-1070, f1110-1253, f1355-1378 and f1735-1758. Frame number = timestamp x 30.

## Answers
| # | Question | Answer | Where (time / frame): what |
|---|---|---|---|
| 1 | Does anything pass through anything? | YES (fault) | 1.1-1.2 s f33-37: the descending camera passes through the bunting line (the rope and pennant sweep across the lens and vanish). 29.7-31.5 s f890-945: the mayor's stretched arm runs behind or through the right-hand character and off the right edge. 33.4-35.6 s f1001-1067: camera below or inside geometry; the lower ~60-74 % of the frame is black. 38.6-38.8 s f1158-1165: camera skims into a roof and plaster wall. 41-45.5 s f1225-1366: the mayor's card overlaps the man behind him, with legs interleaved. |
| 2 | Do all planted feet rest on a surface? | YES | No floating feet seen. Feet are cut off by frame edges at 25.0 s (f750) and 58.5-59.5 s (f1755-1785), but nothing floats. |
| 3 | Does every travelling character take steps? | YES | The mayor walks with steps at 15-17 s (f450-515); the rain runner at 24-25 s (f727-757). |
| 4 | Can each held object be named at a glance? | YES | Trumpet (f800-830), programme papers (f912+), quill and inkwell (f270). |
| 5 | Is each tool used the way it works? | YES | Trumpet is at the mouth, bell forward, water spray from the bell (f810). |
| 6 | Is every structure planted, square, uncut by supports? | YES (nit) | The Dutch-angle street at 21-24 s is a deliberate tilt. Hill shot f1166-1224: the white wall-top slabs and blocky skyline read as whitebox, not broken. |
| 7 | Is the camera smooth? | NO | 0.8-1.2 s f24-37: a very fast drop from aerial to ground through the bunting. 33.0-33.3 s f991-1000: dives into a black wedge (82 % near-black at f998). 33.37 s f1001: hard cut to an inverted look-up with a flat noon-blue sky band (the narration says December night). 38.4-38.8 s f1150-1165: whip over the roofs ends grazing a wall. |
| 8 | Is there one steady shadow per character? | NO | 24.2-24.8 s f727-745: a large detached blob shadow sits far lower-left of the two runners and does not match them. Elsewhere it is OK. |
| 9 | Is every hung object on a line anchored at both ends? | NO | 38.9-40.8 s f1166-1224: a giant pennant hangs from the top of the frame with no line or anchor visible. Bunting elsewhere runs to poles (f552-585). |
| 10 | Does any garment flicker at a pose change? | NO (good) | No flicker in the stepped ranges f195-255, f888-934 or f1355-1378. |
| 11 | Does every falling or thrown object have a source and a landing? | NO | 10.8 s f322-324: the falling SEPTEMBER calendar page vanishes in mid-air with no landing. 30.4 s f912: the programme papers pop in already on the ground, with no fall or drop. |
| 12 | Is every character at a desk wholly on its own side? | YES | The archbishop stands beside the desk, not at it (f260-299). |
| 13 | Is every handled or optical tool gripped by the handle, working end right? | YES | Trumpet mouthpiece at the lips, bell out; quill standing in the inkwell. |
| 14 | Does any stretch over 4 s feel like a slideshow? | YES (fault) | 47.7-51.8 s f1430-1553: one character on a static camera (4.1 s). 51.8-58.2 s f1554-1747: a static trio (6.4 s). 58.3-63 s: slow poster push only. kineticcheck output: `KINETIC move=35.3(LOW) burst=4.1(LOW) p90=3.6(LOW) maxhold_s=6.6(LOW) hook=197.9(PASS) maxgap_s=11.17(INFO) median=0.18 jumps=21` |

Black-frame scan: no frame has a mean luma under 41/255, so there are no fully black frames. Several frames are mostly black, though (see C1 and C2).

## Render-level CRITICAL faults (a viewer would see these as broken)
- **C1. 33.4-35.6 s (f1001-1067), sky-clears shot.** The camera is under or inside geometry. The lower 60-74 % of the frame is black (74 % of pixels below luma 20 at f1030), with mirrored building strips around a flat bright noon-blue band, in a "December night" beat. This runs 2.2 s.
- **C2. 33.0-33.3 s (f991-1000).** The camera dives into a dark wedge: f998 is 82 % near-black. The shot is unreadable and leads straight into C1.
- **C3. 38.6-38.8 s (f1155-1165).** The roof flyover ends with the camera grazing or entering a roof and wall: the frame fills with a smeared plaster wall, then cuts.
- **C4. 1.1-1.2 s (f33-37).** In the opening swoop, the camera passes through the bunting rope and pennant, which crosses the lens and vanishes.
- **C5. 10.8 s (f322-324).** The calendar page vanishes in mid-fall.
- **C6. 30.4 s (f912).** The programme papers pop into existence on the ground.
- **C7. 47.7-58.2 s (f1430-1747).** 10 s of near-static camera and pose: the slideshow feel fails Q14.

## Minor nits
- 29.7-31.5 s f890-945: the mayor's rubber arm runs behind the right character and off frame. It reads as an odd overlap more than an FX beat.
- 41-45.5 s f1225-1366: the crowd cards overlap. The rightmost face is cut by the right edge at 42.5-45 s (f1275-1350).
- 58.5-59.5 s f1755-1785: the blue-cap character's face is cut by the left edge.
- 45.5 s f1364-1366: a white blob (bollard or sphere) ghosts through the dissolve for 3 frames.
- 8.6-8.7 s f258-260: the "dissolve" is only about 2 frames, effectively a cut.
- 24.2-24.8 s: the rain streaks cover only part of the frame; the storm sky stays fairly bright.
- 6.0-6.3 s f180-190: the bowler man turns edge-on, showing a thin profile card with no arms.
- 25.3-26.4 s f760-791: the "fireworks soaked" shot is a static close-up of plain untextured rockets.
- 17.3-18.4 s f520-551: the flare shot has an untextured grey floor and a bare wall filling the left third.
