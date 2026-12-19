# Owner's-eye pass, round 3: nb_r3_2k.mp4 (rule 378)

Independent reviewer; did not build the video. Evidence:
- all 22 contact sheets /root/nb/out/r3/eye/sheet_001-022.jpg (2 fps);
- 2K frames pulled with ffmpeg into /tmp/claude-eye3/: f30, 100, 340, 380, 400, 430, 450, 470, 490, 520, 600, 650, 740, 760, 790, 810, 840, 850, 855, 860, 865, 870, 875, 880, 900, 930, 1158, 1160, 1163, 1166, 1170, 1175, 1185, 1200, 1230, 1245, 1680, 1700, 1729, 1760, 1790, 1810, 1830, 1840, 1846, 1850, 1853, 1856, 1858, 1860, 1862, 1864, 1866, 1866-1876 (left-edge strip, every 2nd), 1870, 1878, 1890; crops of hands, held props, faces and edges;
- flash detector on nb_r3_small.mp4 for S08 (bright-pixel count at the lens) and a camera-motion probe on the small video (phase correlation every frame, ORB similarity fit re-check on S11 f1158-1200 and S17 f1734-1761): /tmp/claude-eye3/cam.py, orb.py.

Q1 nothing passes through anything · Q2 planted feet on a surface · Q3 travellers take steps · Q4 held objects named at a glance · Q5 tools held/used correctly · Q6 structures planted, square, uncut · Q7 camera smooth · Q8 one steady shadow per character. Times as s / frame (30 fps). Re-rendered shots marked (R3).

## Camera probe (Q7)
- Every shot smooth. Longest still runs: S18 f1879-1905 (27 f = 0.90 s, end hold, under 1 s), S14 21 f, S12 11 f.
- S11 (R3): ORB fit shows an even ease-in pan plus push (scale 1.0002 -> 1.017 per frame), translation 0.7 -> 24 px/f at 720 px width (peak f1181-1186), easing out to 4 px/f by f1200. The phase-correlation spikes there are texture artefacts. Fast but smooth.
- S17 (R3): ORB fit f1734-1761: push-in (scale 1.022 -> 1.008 per frame) easing out smoothly, translation 13 -> 5.5 px/f; the round 2 abrupt stop at f1729 is gone.
- S05 (R3): steady pan, 1 -> 4 px/f ease-in (f506-520), easing out 2 -> 0.6 px/f (f636-660).
- S04A/B/C (R3): slow drifts 0.11 / 0.10 / 0.27 px/f, no still run (S04B is no longer still).
- S06 f712 and S15 f1564: digit-swap blips, not camera pops (as round 2).

## Per-shot table

| Shot | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | Notes (timestamps) |
|---|---|---|---|---|---|---|---|---|---|
| S01 0-129 (R3) | Y | Y | Y (nobody travels) | Y | Y | Y | Y | Y | Cheer at 3.5 s (f105): partyA's arms go up clear of townB. Still a daylight facade with no stalls and no dusk, no steam (0.0-4.0 s), minor. |
| S02 130-192 | Y | n/a | n/a | n/a | n/a | Y | Y | n/a | Note corners still overhang the round lid (4.5-6.0 s), minor. |
| S03 193-331 | Y | Y | Y | Y | Y (minor) | Y | Y | Y | Magnifier held by its handle beside the box, not over it (8.0-10.5 s); vitrine is a yellow frame with no glass, minor. |
| S04A 332-422 (R3) | Y | Y | Y | Y (minor) | Y | Y | Y | Y | Archivist's arm crosses in front of partyA's hip with the box (f340, f400), depth correct. Box reads as a dotted drum, minor. |
| S04B 423-476 (R3) | Y | n/a (feet out of frame) | n/a | Y (minor) | Y | Y | Y (now pushes in, 0.10 px/f) | Y | A lone arm still enters from the left edge holding the box (14.0-15.5 s, f430-f470), minor. Two maroon bars on partyA's hair remain (f430, also S18 f1830), minor. |
| S04C 477-504 (R3) | Y | Y | n/a | Y | Y | Y | Y | Y | Box in the archivist's mitten between them (f490). |
| S05 505-667 (R3) | Y | n/a | n/a | n/a | n/a | Y | Y | n/a | Note and smear clear (f520, f600). |
| S06 668-724 | Y | n/a | n/a | n/a | n/a | Y | Y | n/a | OK. |
| S07 725-814 (R3) | Y | Y | Y | Y (minor) | Y (minor) | Y | Y | Y | Green-vest man (partyC) face reads clean at 2K: eyes, brows, nose, mouth only, no stray strokes (f740, f760, f790, f810). Pencil (red eraser, white ferrule, yellow body) is gripped at the far end and still reads like a match at phone size (f760), minor. Banner hangs straight, no sag (24.0-26.5 s), minor. Lamp hangs in front of the clock (24.0 s), minor. |
| S08 815-934 (R3) | Y | Y | Y | Y | **N [C]** | Y | Y | Y | Flash fires f860-868 and f871-879 (flash detector). In f860, f865 and f875 both of the photographer's arms hang at his sides; the camera-side mitten is at waist height beside the tripod leg, about 450 px (2K) below the camera, and nothing touches the camera. The camera body still sits behind his head. The fix claimed in FINDINGS F8 ("camera-side hand on the camera through both flashes") is NOT in the video. Plant and white panel still cut at the left edge (27.0 s), minor. |
| S09 935-1061 | Y | Y | Y | Y | Y | Y | Y | Y | Book stack red here, dark book in S10, minor (unchanged). |
| S10 1062-1157 | Y | Y | Y | Y | Y | Y | Y | Y | Graveyard bare, giant block (35.5-38.0 s), minor. |
| S11 1158-1245 (R3) | Y | n/a | n/a | Y (minor) | n/a | Y | Y (fast, even) | n/a | Opens on the spread: blank facing page left, a 112-148 px dark spine/cover strip, the text page right, lectern bars below (f1158-f1176, 0.6 s). Page readable: "St. Johannis / Grab No. ... / Georg Sebastian Elbs / Eleonora Elbs, geb. Kraus / Susanna Eleonora Elbs / getraut 1651" (f1175-f1245). Reads as an open book. Residual, minor: both pages are flat (no curl, no gutter shadow; the facing page brightens TOWARD the gutter, 175 -> 228 grey), the facing page is plain untextured, and the spread is on screen for only ~0.6 s before the push removes it. |
| S12 1246-1333 | Y | Y | Y | Y | Y | Y | Y | Y | Sign hangs. Ghost outline: no arms, head gap (43.0-44.0 s), minor. Ground seams and specks, minor. |
| S13 1334-1403 | Y? (minor) | n/a | n/a | Y | Y | Y | Y | Y | Unchanged from round 2 (stray rod f1395, no snapping string, lamp before clock), minor. |
| S14 1404-1519 | Y | Y | Y | Y | Y | Y | Y | Y | OK. |
| S15 1520-1587 | Y | n/a | n/a | n/a | n/a | Y | Y | n/a | Yellow vitrine bar bottom-right (50.5-52.5 s), minor. |
| S16 1588-1675 | Y | Y | Y | Y | Y | Y | Y | Y | Hand-off reads; younger girl not younger, minor; ground seams, minor. |
| S17 1676-1799 (R3) | Y | Y | Y | Y | Y | Y | Y (push eases out, f1734-1761) | Y | 350 JAHRE / 1678-2028 banner clear (f1790). Crowd whole at f1680, leaves through the bottom as the camera rises (intended). Christkind behind the rail in the doorway (f1790), still door-framed, minor. |
| S18 1800-1905 (R3) | Y | Y | ? (minor) | Y (minor) | Y | Y | Y (0.9 s end hold) | Y | Candles now in the exit-side (left) hand with small flames (f1830 crop); they leave with her: at f1856-1858 the candles touch the left edge while her whole body is still in frame, and they are gone by f1860 while head and torso remain. Never alone at the edge. At phone size the 4 coloured sticks still read close to crayons, minor. A thin magenta arm sliver sits alone at the bottom-left edge for ~2 frames (f1874), minor. Exit is mostly camera push; feet barely change f1840-f1856, minor. Poster whole with border on the easel, stall planks below (f1878, f1890). "KUNSTDRU..." cut by the frame early, "KUNST" late, minor. |

## Critical list (1)
1. **S08, 28.7-29.3 s (f860-f879; f860, f865, f875):** the flash fires twice while nobody operates the camera; both mittens hang at waist height, camera body hidden behind his head. Rule 374 (tool held and used the way it works) and FINDINGS F8 lists this as a round 2 shot-level critical whose fix ("camera-side hand on the camera through both flashes") is not in the render. Fix: put the camera-side mitten on the camera body/shutter for f858-f880, or move the photographer beside the tripod so the hand on the camera shows.

## Minor list
S01 no stalls/dusk/steam · S02 note overhang · S03 magnifier beside box, no glass · S04 dotted-drum box, S04B lone arm at left edge (f430-470), partyA hair bars · S07 pencil reads as match, banner does not sag, lamp before clock · S08 plant/panel cut at left edge · S09/S10 book colour · S10 bare graveyard · S11 flat pages, no gutter shadow, spread only 0.6 s · S12 ghost no arms/head gap · S12/S16 seams and specks · S13 stray rod, no string, candles "II", lamp before clock · S15 corner bar · S16 girl not younger · S17 door-framed Christkind · S18 candles near crayons, arm sliver alone f1874, exit by push, sign cut.

## Round 2 eye-pass items: before / after

| Round 2 item | Before (round 2) | After (round 3 evidence) | Status |
|---|---|---|---|
| **C: S11 church book reads as a loose sheet** | One flat page corner on wood, no spine/gutter/facing page (f1160-f1230) | Opens on the spread: blank facing page, dark spine strip 112-148 px, text page, lectern below (f1158-f1176); text readable to "getraut 1651" (f1185-f1245) | **FIXED** (minor residue: flat pages, no curl or gutter shadow, spread ~0.6 s) |
| S01 no steam, no stalls, no dusk | f30 | Same (f30, f100) | NOT FIXED |
| S04A/C box reads as dotted drum | f380 | Same (f340, f400, f490) | NOT FIXED |
| S04B lone arm at left edge with box | f430 | Still (f430-f470) | NOT FIXED |
| S04B unclear pointing | f430 | partyA's arm still sweeps down-left, no clear point (f430) | NOT FIXED |
| S04B hair bars on partyA | f430 | Still (f430; also S18 f1830) | NOT FIXED |
| S04B camera still (round 2 shots report) | 53 f still | Drifts 0.10 px/f, no still run | FIXED |
| S07 pencil held at tip, matchstick | f760 | Held at the far end now; still reads as a match at phone size (f760) | CHANGED |
| S07 banner does not sag | 24.0-26.5 s | Straight (24.0-26.5 s) | NOT FIXED |
| S07 partyC face (check) | n/a | Clean at f740-f810 | PASS |
| **S08 flash with no hand on the camera** | f855-f870 hand in the air | Flashes f860-868, f871-879; both mittens at waist, none on camera (f860, f865, f875) | **NOT FIXED [C]** |
| S08 camera body behind head | f870 | Same (f860, f875) | NOT FIXED |
| S08 plant/panel cut at left edge | 27.0 s | Same | NOT FIXED |
| S17 crane stops without ease f1729 | 2.1 -> 0 px/f | Push eases out smoothly f1734-1761 | FIXED |
| S17 Christkind door-framed | f1790 | Same | NOT FIXED |
| S18 candles read as crayons | f1830 | Small flames added; still crayon-like at phone size (f1830) | CHANGED |
| S18 arm + candles alone at edge f1860-1866 | fragment alone | Candles leave with the body (f1856-1858 body in frame, gone by f1860); only a ~2-frame arm sliver at f1874 | FIXED (minor sliver) |
| S18 exit without clear steps | f1836-1854 | Same (f1840-f1856) | NOT FIXED |
| S18 KUNSTDRUCK sign cut | 60.0 s | Same | NOT FIXED |

## Count
Round 3 eye pass: **1 critical** (S08 flash with no hand on the camera, f860-f879; claimed fix absent). Round 2 critical S11 open book: FIXED. No new critical introduced in the 8 re-rendered shots; new minor: S18 arm sliver at f1874.
