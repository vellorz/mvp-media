# Frame log: #12 0m6G8pDtzNs "The Job Nobody Wants in Japan" (18,827,231 views), frames 1453-1815

- Range: f1453-f1815 (48.40-60.47 s), 363 frames, which runs to the last frame of the video. **All 363 frames viewed**: on the every-frame sheets, and through fast motion on full-res single-frame montages.
- Sheets opened, in order: sheet_f1417-1440 (context before), f1441-1464, f1465-1488, f1489-1512, f1513-1536, f1537-1560, f1561-1584, f1585-1608, f1609-1632, f1633-1656, f1657-1680, f1681-1704, f1705-1728, f1729-1752, f1753-1776, f1777-1800, f1801-1815. There is no sheet after f1815 because the video ends there. Total: 17 sheets.
- Single-frame montages at 1080 (scratch /root/work/zoom/s12/):
  - f1453-1468 and f1458-1465 (employee)
  - f1543-1574 (boss entry)
  - f1584-1623 and legs f1588-1619, f1594-1609 (walk)
  - f1656-1671, f1686-1693, f1708-1715, f1659-1662 (panel and whisker glitch)
  - f1687-1691, f1709-1713, f1724-1729 (switch-off, cat, chair)
  - f1714-1745 and f1739-1754 (walk, sit, face swaps)
  - f1776-1815 window (several crops)
  - Measurement frames: f1461 and f1600.
- Strip: `rea-video tiles` 49.40-50.00 s → /root/work/zoom/12_0m6G8pDtzNs_tiles_1483_1..3.jpg (dissolve).
- Tools:
  - PIL/numpy row and column scans for widths and hex values.
  - Mean-RGB blend fit for the dissolve.
  - Consecutive-frame grey diff (135x240) to find cuts.
  - camA.csv, segmented by the definitions §5 / v3.1 ease templates.
  - cv2.phaseCorrelate for parallax.
  - Laplacian/Canny on 100x100 grid patches.
- rea-video VIDEO.md: **/root/work/out/12_0m6G8pDtzNs/ does not exist**, so there are no rea shot boundaries to agree or disagree with.

## Shot table
| shot | first f | last f | dur | in | out | note |
|---|---|---|---|---|---|---|
| A | 1428 (join 1427, before range) | 1489 (join midpoint; last clean frame 1484) | 62 f / 2.07 s (in range: 1453-1489, 37 f) | dissolve (auto 1427 len 2, not mine) | match dissolve 1485-1494 | day corridor; push to the Career Development Room door, door shuts, pull-out |
| B | 1490 (first clean frame 1495) | 1815 (end of video) | 326 f / 10.87 s | match dissolve 1485-1494 | end of video | night corridor; one continuous take with 7 linked camera moves |

Shot convention: a dissolve is split at its 50 % weight frame (1489/1490). There are no hard cuts in the range. The largest consecutive-frame diffs are:
- 21.4 at f1487 (the dissolve);
- 18.9 at f1560 (boss passing close in FG);
- 19.7 at f1623 (panel door swings open).

All three were checked by eye as continuous.

## Joins
| first blend f | last blend f | len | type | bridge | auto |
|---|---|---|---|---|---|
| 1485 | 1494 | 10 f | match dissolve (day → night, same set, same continuing camera move; a folding chair appears only in the night render) | the door at the same screen spot; the camera pull-out runs smoothly through the join (camA speed 3.06 → 2.92 → 2.68 at f1485-1489) | yes (auto 1486, len 14): **confirmed as a join, length corrected to 10 f** |

How the blend was measured: mean R of the top 600 px rows, day reference f1483 = 199.0, night reference f1497 = 79.5. Weights by frame:

| f | 1484 | 1485 | 1486 | 1487 | 1488 | 1489 | 1490 | 1491 | 1492 | 1493 | 1494 | 1495 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| weight | .02 | .06 | .12 | .22 | .33 | .46 | .58 | .70 | .81 | .90 | .96 | .99 |

- The curve is S-shaped (ease-in-out), not the guide's linear core.
- ±1 f [uncertain], because the camera moves during the blend.
- No joins were missed: there is no other blended or ghosted frame on any sheet.

---
## Shot A (in range f1453-1489)
**0. Timing.** In range f1453-1489 (37 f). The whole shot runs 1428-1489 (62 f, 2.07 s). In: dissolve at 1427 (outside range; the f1417-1440 sheet shows ghosting at f1426-1430). Out: match dissolve 1485-1494, 10 f, bridge = door.

**1. Camera** (camA; speed = √(tx²+ty²+(50(s-1))²) in % W per frame)
| start | end | type | size | ease (steps at 10/50/90 %) | locked / moves | follows |
|---|---|---|---|---|---|---|
| ≤1430 (before range) → 1470 | | push-in | ×1.435 in range (f1453-1470); pan +1.6 % W | linear (1.20 / 1.11 / 0.68) | doorway frame grows; the employee's head stays upper-centre-left | employee, then the door |
| 1471-1473 | | door swings shut and fills frame | tracker spike 5.8 at f1471 = door, not camera [uncertain] | | | |
| 1474 | 1498 (runs on into shot B) | pull-out + pan | ×0.409 total, pan −23.9 % W (A part 1474-1489: ×0.52, −16.8 % W) | ease-in-out (1.23 / 3.00 / 1.05; peak at 0.46) | door slides left and shrinks; fire alarm and lamp enter right | none (reveal) |

- Holds: 0 frames. Moving frames: 37 of 37. The minimum speed in the shot is 0.52, never under the 0.05 threshold.
- Parallax: n/a (no 8 f pan with clean layers; the door and the far wall move together).
- Lens and look: about 28-35 mm feel, eye height. No DOF blur. No haze: the bright corridor is high-key.

**2. Characters.** Employee: see the design sheet below. The Purple and Yellow men from the previous shot appear only as frame-edge slivers in f1453-1458 and leave as the push continues. They were first seen before this range, so n/a.

**3. Actions** (employee)
| start | end | class | ant / trav / over / settle | type | parts | note |
|---|---|---|---|---|---|---|
| 1459 | 1461 | turn | 0 / 3 / 0 / 0 | snap | head and torso redrawn; legs rigid | from a 3/4 lean on the jamb to frontal upright (f1458 vs f1461 montage) |
| 1461 | 1466 | walk (step back into room) | 0 / 5 / 0 / 0 | tween | whole figure slides right; arm bent about 90° at the belly (f1461) | gone at 1466, behind the jamb or a 1 f pop-off [uncertain] |

- Holds: employee f1453-1458 (6 f). The body does not change; the brows change at 1455.
- Squash/stretch: none. Smear: none.

**4. Faces.**
- Employee: skeptical with one raised brow (1453); brows lower at 1455; neutral half-lid with small "o" mouth from 1461.
- Blinks: none. Lip-sync: none.

**5. Assets.** Room door swings shut f1466-1473: rigid rotate, 8 f, accelerating [uncertain], no overshoot or bounce, no blur.

**6. Graphic style.**
- Set: true 3D corridor and room.
  - White walls #f5f6f8 with a mint rail.
  - Blue tiled floor #417edb.
  - Green brick room wall #3cb393 with painted brick joints.
- Set-edge lines on the door frame: 3 px, #101e1f / #1b191c (f1461 row 930: x 784-786, 802-804, 854-856). These are thin dark lines on props, as the guide says.
- Grade at f1460: luma 0.75, p2 0.11, p98 0.99, saturation 0.05. This is brighter than the guide's 0.33-0.56 band.
- Lighting and effects: no vignette, no bloom.
- In-world lettering: a "CAREER DEVELOPMENT ROOM" sign (bold sans, red ROOM, green arrow, Japanese subline), a PUSH plate, and a wall clock.

**7. Captions.**
| text | frames | VO frame | offset |
|---|---|---|---|
| "tell you" | 1446-1454 | | |
| "where" | 1455-1459 | 1455.4 | 0 |
| "he" | 1460-1462 | 1459.0 | +1 |
| "went." | 1463-1473 | 1462.6 | 0 |
| "You" | 1474-1476 | 1474.6 | 0 |
| "see," | 1477-1486 | 1477.0 | 0 |

All are hard swaps.

**8. Picture events.** [picture only]: door starts to swing at 1466; door shut at 1473; ambience change at 1485.

**9. Change log (A).**
- Camera: continuous.
- Character pose: 1459, 1461, 1466 (exit).
- Face: 1455, 1461.
- Prop: door 1466-1473.
- Text: 5 swaps.
- Longest run with only the caption changing: none, because the camera never stops.

Vocabulary, shot A:
- **T and LM**: standard captions, hard swap.
- **C**: high-key white/blue/mint.
- **S**: monoline characters, 3 px set lines.
- **CL**: door centred, character upper-left.
- **DL**: flat even daylight, no DOF.
- **CM**: push, then pull-out.
- **MD**: snap turn, slide exit.
- **CH**: see the sheet.
- **IA**: 3D set with painted brick.
- **AV**: the door shuts on "went."

---
## Shot B f1490-1815 (one continuous take, 10.87 s)
**0. Timing.** f1490-1815, 326 f, 10.87 s. In: match dissolve 1485-1494. Out: end of video. The last VO word ("forever.") starts at 59.80 s, f1795; the video ends 0.67 s later.

**1. Camera.** Moves from camA. Every move is linked to the next, and there are 0 still frames: the minimum speed is 0.081 at f1808, still above the 0.05 threshold.

| # | start | end | type | scale | pan % W | tilt % W | ease (fit) | steps 10/50/90 % | locked / follows |
|---|---|---|---|---|---|---|---|---|---|
| B1 | 1490 | 1498 | tail of the pull-out (from 1474) | ×0.787 | −7.1 | 0.0 | ease-out | 2.50 / 1.55 / 0.66 | door shrinks; lamp pool enters |
| B2 | 1499 | 1545 | push-in + pan + tilt | **×5.38** | −29.2 | −16.5 | ease-in-out (peak 0.41) | 1.41 / 3.00 / 0.61 | lands on the FIRE alarm with the "LABOR LAW" padlock, centred, on "impossible" (caption 1535; the move slows 1536-1545). A face peeks through the door window 1500-1520. |
| B3 | 1546 | 1599 | pull-out + pan + tilt | ×0.21 [uncertain: boss crosses the FG 1559-1575 and the tracker is contaminated] | −16.7 | +15.8 | ease-in-out (0.43) | 0.71 / 2.75 / 0.59 | from a close-up on the boss's face to his full figure under the lamp |
| B4 | 1600 | 1644 | tracking push-in | ×1.547 | −18.7 | +0.6 | ease-out (peak 0.02) | 1.15 / 0.71 / 0.26 | holds the boss left of centre (head centre about 25-30 % W) while he walks to the electrical panel |
| B5 | 1645 | 1698 | pull-out + pan | ×0.507 | −22.4 | −6.2 | ease-out | 0.61 / 1.02 / 0.20 | reveals the desk, lucky cat and SAFETY FIRST board; boss locked left |
| B6 | 1699 | 1744 | truck (tracking) with slight push | ×1.229 | **+58.8** | −4.0 | ease-in-out (peak 0.71) | 0.21 / 1.97 / 1.25 | follows the boss walking left to the folding chair; he stays about 30-45 % W |
| B7 | 1745 | 1815 | push-in + pan + tilt | **×3.66** | +34.9 | +39.9 | ease-in-out (front-loaded, peak 0.23) | 1.14 / 1.98 / 0.08 | from the seated, shocked boss (who leaves frame right about 1782) into the door window showing the employee at his desk; still drifting at the last frame (0.25 at f1815) |

Notes:
- Reversals between moves have no hold. Scale crosses 1.0 at f1499, f1546, f1600 (approximately; 1590-1599 is noisy), f1645 and f1693; tx changes sign at f1699 and f1745. A reversal takes 1-3 f at speeds of 0.09-0.13.
- Hold frames: 0. Moving frames: 326.
- Parallax: B6, f1704-1714, phase correlation. FG desk 85.8 px, BG lamp/wall 69.6 px, giving FG:BG = **1.23**. Speed ramps from 2.8 to 11.8 px/f over the 10 frames, which is ease-in.
  - 2 layers measured (wall/panel, desk/cat). A third layer, the chair and door in the FG, is visible but not measured [uncertain].
  - This is much weaker than the guide's "FG ≈ 2× BG".
- Lens: about 28 mm feel, eye height. No DOF blur on characters or set (heads and set equally sharp).
- Haze: none. Bloom: soft glow around the lamp and the warm window light.

**2. Characters.** Boss: first seen at f1543, design sheet below. The employee is seen again inside the door window, at f1500-1520 (tiny) and f1773-1815 (head about 9-10 % W at f1800). Same build as the employee in shot A, but tinted pink/warm by the room light, wearing round "O" eyes, with a sweat drop.

**3. Actions.**
| char | class | start | end | ant / trav / over / settle | type | parts | note |
|---|---|---|---|---|---|---|---|
| Boss | other (enters from the frame edge) | 1543 | 1552 | 0/10/0/0 | tween | whole body slides in from right, rigid | FG close-up, passes over the target object |
| Boss | reach/grab | 1553 | 1557 | 0/4/0/0 | snap | arm only: hanging (1553), hooked up to the padlock (1554), hand on lock (1555-56), hidden (1557) | curved noodle arm with a round mitten |
| Boss | walk | 1593 | 1607 | 0/15/0/0 | redraw (on ones) | legs bend at a soft knee, shape changes every frame; torso and head rigid | cadence about 6 f, step contacts about 1594/1600/1606 [uncertain, one leg readable]; no visible bob; body held in frame by the camera |
| Boss | reach/grab | 1608 | 1611 | 0/3/0/0 | snap | arm up to the handle | |
| Boss | pull | 1620 | 1624 | 0/3/0/1 | snap | arm swings out with the panel door | |
| Boss | reach/grab | 1662 | 1666 | 0/4/0/0 | snap | arm into the switches | |
| Boss | drop | 1715 | 1717 | 0/2/0/0 | snap | arm back to the side | |
| Boss | walk | 1717 | 1735 | 0/18/0/0 | redraw | legs | cadence about 6 f [uncertain]; feet slide [uncertain] |
| Boss | sit | 1735 | 1740 | 0/3/0/2 | snap | steps toward camera (head grows f1736-1737), seated at 1738 | |

- No squash/stretch, smear or motion blur on characters in the range.
- Holds (body unchanged for 6 f or more):

  | char | frames | length | what still changes |
  |---|---|---|---|
  | Boss | 1557-1592 | 36 f | the camera pulls out; face constant |
  | Boss | 1666-1714 | 49 f | arm on panel; nothing on the body changes; face constant |
  | Boss | 1740-1782 | 43 f, seated | the face swaps at 1744-1750 |
  | Employee in window | 1777-1815 | 39 f | nothing |

**4. Face log.**
- Boss "^^ closed-eye grin, gritted grid teeth, cheek blush" from 1553 to 1743. That is **191 f (6.4 s) with no face change** while he walks, opens the panel and sits.
- Then a swap cascade: 1744 flat-line eyes (1 f) → 1745 small O → 1746 wide O-eyes, gritted teeth → about 1750 raised worried brows added. The new face holds to 1782.
- Lucky cat: closed eyes → angry open eyes at 1712.
- Employee in window: O-eyes, teeth, sweat drop, held 1777-1815.
- Blinks: none. Lip-sync: none, because there are no quoted lines.

**5. Asset physics.**
- Electrical-panel door: rigid rotate 1621-1624, about 3 f to open, 1 f settle, no bounce.
- Monitor glow and lucky-cat belly light (#green to dark olive) switch off in 1 frame at 1690: a hard state swap (the switch-off joke "they take away your work").
- Folding chair unfolds and settles, 1726-1730 [uncertain detail].
- Cat whisker lines streak across the boss's face at 1660-1662. These are long thin black/red lines on a top layer, probably a 2D layer-order glitch [observation].
- Wall clock in the window: the hands may move [uncertain].
- No falls, particles, cloth or crowds.

**6. Graphic style.**
- Same set as shot A, relit for night:
  - floor #060f84;
  - wall from deep blue #5f5f95 to a warm lamp pool #998c9e;
  - lamp shade #d3a691;
  - panel #877bbd.
- Lighting: warm key cone from the wall lamp falling on a cool blue ambient, a complementary blue/orange contrast. Soft bloom on the lamp; warm glow at the window.
- Grade:

  | f | luma | p2 | p98 | sat |
  |---|---|---|---|---|
  | 1520 | 0.44 | 0.047 | 0.74 | 0.40 |
  | 1600 | 0.36 | 0.040 | 0.75 | 0.54 |
  | 1700 | 0.31 | 0.040 | 0.86 | 0.72 |
  | 1800 | 0.36 | 0.076 | 0.64 | 0.53 |

- Surface detail: plain wall patches have Laplacian variance **0-1** and Canny 0 % (f1530 at 20/80 % W; f1650 at 80 % W; f1790 at 80 % W). There is no painted detail on the walls. Patches with props and lines read 500-5000.
- Set-edge lines: about 2-3 px dark lines on door and furniture.
- In-world lettering:
  - FIRE / PULL DOWN;
  - LABOR LAW 労働法 padlock;
  - ELECTRICAL PANEL 分電盤;
  - switch labels HOPE, A/C, LUNCH, WI-FI, WORK, FRIENDS;
  - SAFETY FIRST, QUIET!, and a lunch-order note;
  - CAREER DEVELOPMENT ROOM.

  These are the facts carried by props, as the guide says.
- FX: none apart from the light swaps. No vignette.
- About 12 props.

**7. Captions.** VO frame = 30·t + 1; offset = caption frame minus VO frame.

| text | frames | VO frame | offset |
|---|---|---|---|
| "Japanese" | 1487-1504 | 1489 | −2 |
| "law" | 1505-1512 | 1505.8 | −1 |
| "makes" | 1513-1520 | 1511.8 | +1 |
| "it" | 1521-1522 | 1519 | +2 |
| "almost" | 1523-1534 | 1523.8 | −1 |
| "impossible" | 1535-1556 | 1534.6 | 0 |
| "to fire" | 1557-1568 | 1556.2 | +1 |
| "someone," | 1569-1581 | 1568.2 | +1 |
| "but" | 1582-1585 | 1582.6 | −1 |
| "there's" | 1586-1591 | 1586.2 | 0 |
| "no law" | 1592-1607 | 1591 | +1 |
| "against" | 1608-1617 | 1606.6 | +1 |
| "making" | 1618-1625 | 1617.4 | +1 |
| "them" | 1626-1629 | 1625.8 | 0 |
| "miserable." | 1630-1649 | 1630.6 | 0 |
| "So" | 1650-1662 | 1651 | −1 |
| "they take" | 1663-1675 | 1661.8 | +1 |
| "away" | 1676-1681 | 1673.8 | +2 |
| "your work" | 1682-1696 | 1679.8 | +2 |
| "and" | 1697-1704 | 1697.8 | −1 |
| "your friends" | 1705-1724 | 1703.8 | +1 |
| "and" | 1725-1729 | 1726.6 | −2 |
| "just" | 1730-1737 | 1730.2 | 0 |
| "wait" | 1738-1748 | 1738.6 | −1 |
| "because" | 1749-1756 | 1748.2 | +1 |
| "nobody" | 1757-1772 | 1756.6 | 0 |
| "can do" | 1773-1782 | 1772.2 | +1 |
| "nothing" | 1783-1795 | 1781.8 | +1 |
| "forever." | 1796-1815 | 1795 | +1 |

- All are hard swaps with no pop, no gaps, 1-2 words.
- Dwell 2-22 f, median about 10 f. Offsets range −2 to +2 f.
- From 1783 on, the caption sits on top of the in-world door sign text: the camera brings the sign up under the caption band.

**8. Picture events for audio** [picture only]: 1543 boss whoosh-in; 1555 grab lock; 1559 fast pull-out; 1593 steps; 1621 panel door; 1666 switch; 1690 power-off; 1712 cat eyes; 1717 steps; 1727 chair; 1738 sit; 1745 shock.

**9. Change log (B).**
- Camera: 7 moves plus 6 reversals.
- Character pose: 10 action rows.
- Face: 6 swaps (boss 5, cat 1).
- Prop or FX: 5.
- Text: 29 swaps.
- Longest run with only the caption changing: none (the camera never stops).
- Longest run with no character or prop change: f1666-1689 (24 f) and f1691-1711 (21 f), filled by camera moves only.

Vocabulary, shot B:
- **C**: night blue #060f84 / #5f5f95 against a warm lamp #d3a691; one warm emitter, matching guide e.
- **DL**: motivated lamp key, bloom, no DOF.
- **CM**: a single 10.9 s take with 7 linked moves (×5.4 push, ×0.21 pull, 59 % W truck).
- **MD**: snaps of 2-4 f, walk on ones.
- **CL**: the boss held at about 25-45 % W, look-room to the right.
- **IA**: labelled props carry the joke.
- **AV**: the push lands on "impossible", and the power-off lands on "your work" (1690 vs caption 1682).
- **EXTRA**: the caption runs over in-world text at the end (1783-1815).

---
## Character design sheets
### Boss (first seen at f1543; measured at f1600, full-res, crop x100-800, y700-1920)
- **Head**: H = 366 px fill width (34 % W, medium shot); row 850, outline at x 240-253 and 620-631.
  - Shape: round, slightly wide; aspect about 0.90 (height from hair top y≈660 to chin y≈1006).
  - Fill #eeb687 under the warm lamp; #dfac97 on the shaded side. This is tinted by the scene, not cream white.
  - Blush #f1937a, a soft round spot.
- **Outline**: 12-14 px (3.3-3.8 % H), #250915 (dark plum, not black).
- **Hair**: grey cap #896b69 with lighter stripe strokes, drawn as a flat card over the top of the head.
- **Eyes**: ^^ arcs about 54 px wide (15 % H), ink height about 7 % H, centre spacing about 110 px (30 % H), at about 55 % of head height above the chin. The shock version is round O-eyes with dot pupils. Brows are short arcs. No nose.
- **Mouth**: a gritted grid of teeth about 100 x 60 px.
- **Ears and neck**: no ears; no neck (the head sits on the collar).
- **Torso**: navy suit bean #10183f / #0a1124 with lapel lines, a red tie #a9141a with lighter diagonal stripes, a white shirt V and a button.
  - Height: chin 1006 to hem about 1340 = 0.91 H.
  - Width: 0.68 H body only, 0.76 H with the arm (row 1300).
  - Shape: rounded bean, round bottom.
- **Arms**: curved noodle, about 22-25 px (≈6 % H), round dark mitten hands about 40 px (11 % H). No fingers.
- **Legs**: curved noodle lines, 20-22 px (5.7 % H; rows 1400-1700, x 473-519), dark navy #050827. Length from hem to sole about 565 px = 1.54 H. Small curled feet about 12 % H.
- **Total height**: about 1245 px = 3.4 H.
- **Shading**: flat colour blocks plus the scene's light gradient (warm top-left, cool lower). No cel band, rim or cast shadow seen.
- **In the set**: a flat 2D card facing the camera, taking the scene tint (warm pool, blue ambient). Not blurred.
- **Costume cue**: suit and red tie (the boss).

### Employee (first seen at f1453; measured at f1461, crop x300-1080, y400-1700)
- **Head**: H ≈ 300 px (28 % W) [uncertain ±15 px; the left edge touches the door jamb]. Aspect about 0.9.
  - Fill #fefdfb (pure white in daylight).
  - Black hair cap #605c5d with grey sheen strokes.
- **Outline**: 8 px on the lit side to 22 px on the shaded right side (x 749-770) [uncertain; the shaded side is thicker, as the guide's m.6 note says], about #1b191c.
- **Face**: grey oval eyes #867c7d with brows; small mouth. No nose.
- **Torso**: light-blue shirt bean #9cd0f7 with a navy striped tie #163085, a lanyard and an ID badge.
- **Arm**: curved noodle bent about 90° at the belly.
- **Legs**: about 20 px thick (row 1600, x 701-720).
- **Costume cue**: lanyard and ID badge (salaryman).
- **Inside the window** (f1777-1815): the same design, scene-tinted pink #e3a5a5-ish, with round glasses-like O-eyes and a sweat drop.

### Lucky cat (prop-character, f1663-1720)
Blue-tinted maneki-neko with a green belly light. Eyes swap closed → angry open at f1712; the belly goes dark at f1690.

---
## Counts summary
| item | count |
|---|---|
| Shots | 2 (A partial, B complete to the end of the video) |
| Joins in range | 1 (match dissolve, 10 f) |
| Camera moves | 9 rows in data (A: 2; B: 7, including the B1 tail of a move that crosses the join) |
| Characters with design sheets | 2 (plus the cat as a prop) |
| Actions | 11 |
| Holds | 5 |
| Face swaps | 9 |
| Lip-sync runs | 0 |
| Assets | 5 |
| Caption events | 35 (one starts at 1446, before range) |
| Picture/sound events | 15 |
| Still camera frames | **0 of 363** |

## NEW vs master guide
1. **The longest single take seen: 326 f / 10.9 s with 7 linked eased moves and 0 hold frames** (f1490-1815). The guide's b and l sections give shots of 1.5-8.5 s. Here the second half of the payoff is one take that reverses direction 6 times.
2. **Face held for 191 f (6.4 s)**: the boss's ^^ grin from f1553 to f1743, through a walk, two panel actions and a sit. The guide's a11 says a face change every 0.3-2 s. Then a 3-step swap cascade in 3 f (f1744-1746) for the shock.
3. **Dissolve curve is S-shaped (cosine-like)**, not the guide's linear core: weights .06 .12 .22 .33 .46 .58 .70 .81 .90 .96 over f1485-1494. It is also a same-set day → night relight dissolve **during** a continuous camera move, with a prop (the chair) present in only one render.
4. **Push-in of ×5.4 in 47 f** (f1499-1545) onto an in-world prop that carries the fact (the LABOR LAW padlock on the fire alarm), arriving on "impossible" (caption f1535).
5. **Parallax is weak: FG:BG 1.23** in a 59 % W truck (f1704-1714), against the guide's about 2×.
6. **Day corridor grade luma 0.75, saturation 0.05** (f1460) is far above the guide's 0.33-0.56 band. It is a clean, high-key white set.
7. **Plain wall patches have Laplacian variance 0-1** (night corridor). There is no painted surface detail on large walls; detail lives only in props and signs. This sits against the m.1 target of 75 or more.
8. **Captions are placed over in-world text** at the end (f1783-1815). A 1-3 f layer glitch (cat whiskers across the face, f1660-1662) also shipped.
9. **The boss's outline is a dark plum #250915**, and his head fill takes the warm scene tint (#eeb687): the head fill is not kept white or cream under coloured light.
10. **Legs are long (1.54 H), total height 3.4 H**, at the top of or above the m.2 ranges (legs 0.9-1.5 H, total 2.4-3.2 H).
11. **Walks are redrawn on ones** (leg curve changes every frame) with the camera tracking the walker. This is not a held cycle on twos.

## CLONE SPEC (most codable parameters from this range)
| # | name | value | evidence |
|---|---|---|---|
| 1 | take_length_max | a single take may run 326 f (10.9 s) when it chains 7 moves | f1490-1815 |
| 2 | camera_hold_frames | 0: the camera never drops under 0.08 % W per frame; reversals take 1-3 f at about 0.1 | camA 1490-1815 |
| 3 | move_ease | cosine ease-in-out for pushes and pulls; peak speed about 3.0 % W per frame | B2 steps 1.41 / 3.00 / 0.61 |
| 4 | prop_push_scale | ×5.4 over 47 f, landing 0-6 f after the key word | f1499-1545, "impossible" f1535 |
| 5 | reveal_pull_scale | ×0.21 over 54 f (close-up face → full figure) [uncertain] | f1546-1599 |
| 6 | tracking_truck | 59 % W over 46 f, subject held at 30-45 % W | f1699-1744 |
| 7 | parallax_ratio | 1.2 (FG desk vs back wall) | phase correlation f1704-1714 |
| 8 | relight_dissolve | 10 f, S-curve weights as above, camera move continues through it | f1485-1494 |
| 9 | head_fill_MS | 366 px = 34 % W; outline 12-14 px = 3.3-3.8 % H, colour #250915 | f1600 |
| 10 | body_proportions | torso 0.91 H, torso width 0.68-0.76 H, legs 1.54 H, total 3.4 H | f1600 |
| 11 | limb_thickness | legs 20-22 px (5.7 % H), arms about 22-25 px; mitten hands 11 % H; feet 12 % H | f1600 |
| 12 | eyes | ^^ arcs 15 % H wide, centre spacing 30 % H | f1600 |
| 13 | action_snap | reach, grab and drop in 2-4 f, no anticipation, no overshoot, 0-2 f settle | f1553-1557, 1608-1611, 1715-1717 |
| 14 | walk | redrawn on ones, cadence about 6 f [uncertain], camera-tracked | f1593-1607, 1717-1735 |
| 15 | face_hold | a gag face can hold for 6 s; shock cascade 3 swaps in 3 f | f1553-1743, 1744-1746 |
| 16 | caption_offset | −2 to +2 f against the VO word, dwell 2-22 f, hard swap | 29 events |
| 17 | night_grade | luma 0.31-0.44, p2 0.04, p98 0.64-0.86, saturation 0.40-0.72; one warm lamp pool on blue | f1520-1800 |
| 18 | ending | the push-in is still moving at the last frame; the video ends 0.67 s after the last word starts | f1795-1815 |

## Open [uncertain] items
- **Employee exit at f1466**: did he walk behind the jamb, or is it a 1 f pop?
- **Head and outline measures**: the employee's H (jamb contact) and the employee's outline thickness on the shaded side.
- **B3 pull-out size** (×0.21): the FG boss contaminates camA from f1559 to f1575.
- **Walk cadence about 6 f and poses per step**: only one leg is readable, in a dark area.
- **Prop motion**: the door's swing easing; the chair-unfold detail; whether the window clock's hands move.
- **Third parallax layer**: not measured.
- **Dissolve length**: ±1 f, because the camera is moving.
- **Bulb highlight on the boss's head (f1547-1552)**: a white dot where the alarm's red bulb sits, shrinking over the boss's head. It is either the bulb's bloom composited above the character or a specular highlight.
