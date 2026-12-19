# Owner's-eye pass, round 2: nb_r2_2k.mp4 (rule 378)

An independent reviewer wrote this pass and did not build the video. The evidence comes from:
- the 22 contact sheets in /root/nb/out/r2/eye/;
- 2K frames pulled with ffmpeg into /tmp/claude-eye2/ (f30, 160, 250, 300, 340, 380, 400, 430, 450, 470, 490, 760, 870, 985, 1000, 1020, 1040, 1055, 1100, 1130, 1160, 1170, 1230, 1245, 1260, 1300, 1330, 1370, 1380, 1395, 1460, 1560, 1600, 1650, 1680, 1790, 1830, 1860, 1866, 1890), with crops of every hand, held prop, foot contact, sign and edge;
- a camera-motion probe on nb_r2_small.mp4 (phase correlation for every frame, with ORB re-checks at each spike), in /tmp/claude-verify-eye2/cam.py and chk.py.

Times are given as seconds and frame (30 fps).

Q1 nothing passes through anything · Q2 planted feet rest on a surface · Q3 travellers take steps · Q4 held objects can be named at a glance · Q5 tools held and used correctly · Q6 structures planted, square and uncut · Q7 camera smooth · Q8 one steady shadow per character

## Camera probe (Q7)
Smooth in every shot. The jerk spikes in the macros were checked with ORB:
- S02 f155: real motion is a steady (-1, -1.4) px per frame at 360 px width. The phase-correlation spike was an artefact.
- S05 f548: a steady (-11, -3) px per frame.
- S11 f1180: a steady (7, -19) px per frame. This is a fast but even pan.
- S06 f711 and S15 f1563: one-frame blips that line up with the digit swap (2 to 7, blot to 7). They are not camera pops. Frames 709-712 and 1561-1565 were viewed side by side.

The longest still run is 8 frames (S18). S04B (f423-476) is almost static (mean 0.04 px per frame), which is still smooth. S17 slows from 2.1 to 0 px per frame at f1729, so the crane stops without a full ease (minor).

## Per-shot table

| Shot | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | Notes (timestamps) |
|---|---|---|---|---|---|---|---|---|---|
| S01 0-129 market | Y | Y | Y (nobody travels) | Y | Y | Y | Y | Y | The red mug is readable (1.0 s f30). No steam is visible now (minor). It is still a single sunny facade with no stalls and no dusk (minor). |
| S02 130-192 macro box | Y | n/a | n/a | n/a | n/a | Y | Y | n/a | The note is still wider than the round lid, and its left and right corners stick out past the rim (5.3 s f160), minor. |
| S03 193-331 vitrine | Y | Y | Y | Y | Y (minor) | Y | Y | Y | The magnifier is now held: the mitten grips a short handle and the lens hangs below it (8.33 s f250, 10.0 s f300). It is held in front of the display stand, below and beside the box, not over it, minor. The box sits clearly on a white display stand above the label "Spanschachtel Kindles-Marck". The vitrine is still only a yellow frame with no glass, minor. |
| S04A 332-422 | Y | Y | Y | Y (minor) | Y | Y | Y | Y | The archivist's arm crosses in front of partyA (red vest) to hold the box at his hip. She is nearer the camera, so the depth is correct (11.3 s f340, 13.3 s f400). The box is a cream cylinder with red and yellow dots and reads as a small round box or drum, minor. The balloons are inside the frame. |
| S04B 423-476 | Y | Y (feet out of frame) | n/a | Y (minor) | Y | Y | Y | Y | The archivist is off frame. Her arm enters from the left edge with the box (14.3 s f430), so a lone arm sits at the edge (minor). partyA's "pointing" arm goes down-left and does not point clearly at the box, minor. The two dark maroon rectangular bars on partyA's hair are still there (f430 crop), minor. |
| S04C 477-504 | Y | Y | n/a | Y | Y | Y | Y | Y | The box is in the archivist's mitten between the two characters (16.3 s f490). The arms cross with correct depth. |
| S05 505-667 macro note | Y | n/a | n/a | n/a | n/a | Y | Y | n/a | OK. The pan is smooth at about 11 px per frame at 360 px width. |
| S06 668-724 macro 2/7 | Y | n/a | n/a | n/a | n/a | Y | Y | n/a | OK |
| S07 725-814 banner | Y | Y | Y | Y (minor) | Y (minor) | Y | Y | Y | The pencil is still gripped at its sharpened tip and reads like a match at viewing size (25.3 s f760), minor. The banner still does not visibly sag (24.0-26.5 s), minor. |
| S08 815-934 photo corner | Y | Y | Y | Y | **N** (minor) | Y | Y | Y | The flash fires (28.5-29.0 s f855-f870) while the photographer's hand is out in the air and nobody touches the camera, minor. The camera body still sits behind his head. The green plant and white panel are still cut at the left edge (27.0 s), minor. No mouth line crosses the moustache at f870. |
| S09 935-1061 archive | Y | Y | Y | Y | Y | Y | Y | Y | The arm no longer enters the table. At f1000, f1040 and f1055 the hand ends about 200 px at 2K short of the table top. The hand itself is hidden under the caption (minor). The archivist holds no book here, and the book stack on the table is red while the book in S10 is dark, so the continuity slip remains (minor). |
| S10 1062-1157 graveyard | Y | Y | Y | Y | Y | Y | Y | Y | Both feet are on the snow with a contact shadow (37.7 s f1130). The book is held and reads as a book. The graveyard is still bare: low slabs, one lantern and a giant plain block behind the wall (minor). |
| S11 1158-1245 church book | Y | n/a | n/a | **N [C]** | n/a | Y | Y (fast pan, even) | n/a | The page is readable: "St. Johannis / Grab No. 54 / ...Sebastian Elbs / ...Elbs, geb. Kraus / ...Eleonora Elbs / getraut 1651" (38.7 s f1160, 39.0 s f1170, 41.0 s f1230). **It does not read as an open book.** The frames show one flat page with its corner against a wooden surface, and no spine, gutter, facing page or page curl in f1160-f1230. It reads as a loose sheet or card, not as the church book. The builder's exception needs the page to read as open and readable, and this frame meets only half of that. **Critical.** |
| S12 1246-1333 1628 market | Y | Y | Y | Y | Y | Y | Y | Y | **The sign now hangs.** Two short dark cords join the "1628 ?" board to the crossbar (42.0 s f1260, 44.3 s f1330). The outline is a lavender-filled, dashed figure: a round head with "?", a torso tube and two dashed legs (43.3 s f1300, f1330). It reads as a faceless ghost person. There is a small gap between the head and the torso and it has no arms, minor. The cobble ground seams and dark dash specks remain (f1260-f1330), minor. |
| S13 1334-1403 banner snaps | Y? (minor) | n/a (feet out of frame) | n/a | Y | Y | Y | Y | Y | The banner falls diagonally behind both heads (46.0 s f1380). At f1395 a horizontal olive rod runs across the falling banner, between the two heads and behind the candles, with no clear support. It may be the banner rod, but it reads as a stray bar (minor). No snapping string is visible, minor. The candles still read as "II", minor. The lamp still hangs in front of the clock (45.0 s), minor. |
| S14 1404-1519 eureka | Y | Y | Y | Y | Y | Y | Y | Y | At f1460 the eye is a half-closed lid drawn as an expression, not a bar across the lens. OK. |
| S15 1520-1587 macro 1678 | Y | n/a | n/a | n/a | n/a | Y | Y | n/a | A dark and yellow vitrine bar still enters the bottom-right corner (50.5-52.5 s, f1560), minor. |
| S16 1588-1675 1678 hand-off | Y | Y | Y | Y | Y | Y | Y | Y | **The sign now hangs.** Short cords join the "1678" board to the bar (53.3 s f1600, 55.0 s f1650). The hand-off reads (f1600 to f1650). The younger girl now has curly hair but is the same height and does not read as younger, minor. Vertical ground seams with mismatched texture show at f1650, and dark specks remain, minor. |
| S17 1676-1799 Christkind | Y | Y | Y | Y | Y | Y | Y (stop at f1729 without full ease, minor) | Y | At 56.0 s f1680 five crowd members are whole and their faces show. No one is cut at the left edge. The crowd leaving through the bottom during the crane is intended. The rail is continuous at f1790. The Christkind stands just behind the rail at the open door (f1790), acceptable but still door-framed (minor). |
| S18 1800-1905 prints stall | Y | Y | ? (minor) | **N** (minor) | Y | Y | Y | Y | **The black slab is gone.** The easel stands on cobbles and the stall planks show below the poster to the end (62.5 s, 63.0 s f1890). The poster is whole, with its border, in the scene. The candles are still 4 coloured sticks that read as crayons (61.0 s f1830), minor. partyA leaves mostly by camera push, with no clear steps in f1836-f1854, minor. A fragment of the arm and candles still sits alone at the bottom-left edge at f1860-f1866, minor. The "KUNSTDRUCK" sign is cut by the frame early and bulbs overlap it late ("KUNST" readable at f1890), minor. |

## Critical list (1)

1. **S11, 38.6-41.5 s (f1158-f1245; f1160, f1170, f1230):** the church-book macro is readable ("Grab No. 54", "getraut 1651") but does not read as an open book. There is no spine, gutter, facing page or curl, only a flat page corner on a wooden surface. The known exception requires "open and readable", so it fails. The fix is to frame the gutter and the facing page edge, or to curl the page, in the first 10-15 frames.

## Minor list
- S01: no steam visible, no stalls, no dusk.
- S02 f160: the note corners stick out past the lid.
- S03 f250-f300: the magnifier is held beside the stand, not over the box. The vitrine has no glass.
- S04A/C: the box reads as a dotted drum.
- S04B f430: a lone arm at the left edge holds the box. partyA's pointing is unclear. The hair bars remain.
- S07 f760: the pencil is held at its tip. The banner does not sag.
- S08 f855-f870: the flash fires with no one operating the camera. A plant and a panel are cut at the left edge.
- S09 f1040-f1055: the hand is under the caption. The book is red in S09 and dark in S10.
- S10: the graveyard is still bare.
- S12 f1300: the outline has a head-to-torso gap and no arms.
- S12/S16: ground seams and specks.
- S13 f1395: a stray horizontal rod. There is no snapping string, the candles read as "II", and the lamp is in front of the clock.
- S15 f1560: the corner bar.
- S16: the younger girl does not read as younger.
- S17 f1729: the crane stops abruptly. The Christkind is door-framed.
- S18: the candles read as crayons. The arm fragment is at the edge (f1860-f1866). The exit has no clear steps. The sign is partly cut.

## Round 1 criticals: before / after

| R1 item | Before (round 1) | After (round 2 evidence) | Status |
|---|---|---|---|
| C1 S03 magnifier sunk in plinth / through label, never held | Magnifier inside plinth top, f250, f300 | The magnifier is held by the mitten at the handle top, clear of the plinth and label (f250, f300 crops) | **FIXED** (minor: beside the box, not over it) |
| C2 S09 arm into table, hand inside table | Hand inside the table-top edge, f1040 | The arm ends about 200 px short of the table at 2K (f1000, f1040, f1055) | **FIXED** (hand hidden by caption, minor) |
| C3 S12/S16 signs float with no hangers | About 160 px gap, f1250, f1590, f1670 | Short cords from the bar to the board, gap closed (f1260, f1330, f1600, f1650) | **FIXED** |
| C4 S12 outline scattered dashes, not a figure | f1330 dash cloud plus "?" | A lavender-filled dashed head ("?"), torso and two legs (f1300, f1330) that reads as a ghost person | **FIXED** (no arms and a head gap, minor) |
| C5 S17 half body at left edge, covered face | f1680 striped man cut in half | f1680: five whole crowd members, faces visible, no left-edge cut | **FIXED** |
| C6 S18 black slab, poster floats | f1870-f1905 lower half black | The stall planks and the easel on cobbles show to the end (f1890, 63.0 s) | **FIXED** |

## Round 1 minors: before / after

| R1 minor | After (round 2 evidence) | Status |
|---|---|---|
| S01 steam tiny, beside mug | No steam visible at f30 | CHANGED (still no readable steam) |
| S01 no stalls, no dusk | Same facade, daylight (sheets 1-2) | NOT FIXED |
| S02 note corners past lid | f160 corners still overhang | NOT FIXED |
| S03/S14 key box a sliver | The box sits clearly on a white display stand above the label (f250, 47.0 s) | FIXED |
| S03/S14 vitrine no glass | Yellow frame only | NOT FIXED |
| S04 partyB (red vest) hair/brow bars, dash mouth | Bars still on the hair at f430 | NOT FIXED |
| S04 box reads as cream disk | Dotted cylinder (f380, f430) | CHANGED |
| S04 balloons cut at edges | Balloons inside the frame (f340, f400) | FIXED |
| S07 pencil gripped at tip, matchstick | f760 same | NOT FIXED |
| S07 banner does not sag | 24.0-26.5 s straight | NOT FIXED |
| S08 tripod camera hidden | Body still behind the head (f870) | NOT FIXED |
| S08 flash with no operator | Hand in the air at f870 | NOT FIXED |
| S08 green blob / white panel at left edge | 27.0 s still cut | NOT FIXED |
| S08 mouth line over moustache | No line at f870 | FIXED |
| S09/S10 book colour red then dark blue | Red stack in S09, dark book in S10 | NOT FIXED |
| S09 book cut at left edge | The stack is now at the right, cut by the right edge from 34.0 s | CHANGED |
| S10 graveyard bare, giant block | f1100 same | NOT FIXED |
| S10 stray outline bottom-right f1070 | Not seen at f1100 or f1130 (f1070 not pulled) | NOT CHECKED, treat as open |
| S12/S16 ground seams and dash specks | f1260, f1650 seams and specks | NOT FIXED |
| S12/S16 stalls dark boxes at edges | Dark shapes still at the side edges (f1260, f1600) | NOT FIXED |
| S16 younger girl not younger | Curly hair, same height (f1600) | CHANGED (still not younger) |
| S13 no snapping string | None visible; a stray horizontal rod at f1395 | NOT FIXED |
| S13 candles read "!!" | Read "II" at f1395 | NOT FIXED |
| S13 lamp hides clock | 45.0 s same | NOT FIXED |
| S14 eyelid bar over lens f1460 | Expression lid, acceptable | FIXED |
| S15 yellow bar bottom-right | f1560 still there | NOT FIXED |
| S17 bowler man cut at right edge | Whole at 56.5 s | FIXED |
| S17 crowd sparse | 5-6 people | CHANGED |
| S17 rail misjoined f1790 | Continuous at f1790 | FIXED |
| S17 Christkind in doorway | At the rail, still framed by the door | CHANGED |
| S18 candles read as crayons | f1830 same | NOT FIXED |
| S18 arm and candles alone at edge f1865-f1869 | Fragment still at f1860-f1866 | NOT FIXED |
| S18 sign text cut "KLNSTDFU" | "KUNSTDRU" cut by the frame at 60.0 s; "KUNST" readable at f1890 | CHANGED |

## Owner questions
- **S11, does the church-book macro show the page open and readable?** Readable: YES ("Grab No. 54", "getraut 1651"). Open: NO. There is no spine, gutter or facing page, so it reads as a loose sheet. **FAIL [C].**
- **S12, is the "not born yet" outline readable as a person?** YES, as a faceless ghost figure (head with "?", torso, two legs), with minor flaws: no arms and a head gap.
- **S12/S16, do the signs hang from something?** YES. Short cords run from the crossbar to the board in f1260, f1330, f1600 and f1650.

## Count
Round 2 eye pass: **1 critical** (S11 open-book read). All 6 round 1 criticals are FIXED. Of the 33 round 1 minors: 6 fixed, 7 changed, 19 not fixed and 1 not checked. New minors: the S04B lone arm and unclear pointing, the S13 stray rod and the S17 abrupt crane stop.
