# Frame log — 04_Mz72MuPgnGY "Why Sailors Carried Storm Oil" (16,853,441 views) — frames 1553-1937
Range: f1553-f1937 (t 51.73-64.53 s), 385 frames, video end included. **All 385 frames viewed** (every-frame sheets + single frames/strips through every join and fast event).
Definitions: definitions_v3_2026-11-20.md (v3 + amendments 3.1/3.2). Vocabulary: VOCABULARY.md. Analysis only; no footage copied or published.

**Sheets opened (in order):** sheet_f1489-1512 (context before; contains the incoming join of shot 1), f1513-1536, f1537-1560, f1561-1584, f1585-1608, f1609-1632, f1633-1656, f1657-1680, f1681-1704, f1705-1728, f1729-1752, f1753-1776, f1777-1800, f1801-1824, f1825-1848, f1849-1872, f1873-1896, f1897-1920, f1921-1937 (last sheet of the video; no sheet after exists).
**Single frames / strips opened:** frames-1080 f1600; rea-video tiles 1676-1687, 1784-1795, 1818-1829 (note: rea-video tile timestamps read 1 frame early vs the fNNNN files, e.g. caption "sets it" shows at tile 59.500 s = f1786 but in f1787 file; frame files used as truth); montages of f1580/1583/1590/1600/1610/1622; f1777/1786/1795/1800/1805/1810 deck; grid montages f1686-f1820 (15 frames), f1832-f1937 (16 frames); native-res crops f1795 (chef, sailor, captain), f1791-f1807 captain every 2 f, f1935 pirates (8x), f1909-f1920 pirate fall (every frame, 50-px grid), f1700-f1785 crew.
**Tools:** PIL getpixel hex sampling and px scans at 1080 W; OpenCV template tracking (chained NCC) for ship/ridge; multi-scale Canny-template match for ship scale; /root/work/tools/blendfit_auto.py fit_join (motion-compensated blend weight, 3-97 % rule) on all 4 joins; camA.csv summed per move; k-means palette (5 colours, caption band masked); frame-difference energy for on-ones/twos test; numpy quadratic fit for falls.
**rea-video VIDEO.md:** /root/work/out/04_Mz72MuPgnGY/ does not exist — no VIDEO.md/timeline.md to compare.
**Shot convention used here:** a shot starts at the first blended frame of its incoming dissolve and ends the frame before the next dissolve's first blended frame.

## Shot table
| # | first f | last f | dur f | dur s | content | in | out |
|---|---|---|---|---|---|---|---|
| S1 | 1497 (before range; not re-measured) | 1570 | 74 | 2.47 | top-down golden soup bowl, push-in (only f1553-1570 + blend in range) | dissolve from chef (auto 1497) | J1 dissolve 1571, 9 f |
| S2 | 1571 | 1677 | 107 | 3.57 | night storm, 3/4 rear view of "GRAVY BOAT" on glowing oil slick, breaking crest right | J1 | J2 dissolve 1678, 7 f |
| S3 | 1678 | 1785 | 108 | 3.60 | side view, giant swell behind; ship rides up the swell, camera pushes in | J2 | J3 match dissolve 1786, 7 f |
| S4 | 1786 | 1820 | 35 | 1.17 | ship set down, giant wave rises behind; tilt then fast pull-out | J3 | J4 match dissolve 1821, 11 f |
| S5 | 1821 | 1937 | 117 | 3.90 | wide: wave curls over pirate ship (left), our ship small in light (right); crash, explosion, pirates in water; video ends | J4 | end of video (no join) |

## Joins (blend fit, 3-97 % rule)
| join | first blend f | last | len f | type | bridge | auto list | weights |
|---|---|---|---|---|---|---|---|
| J1 | 1571 | 1579 | 9 | dissolve during push-in | golden oily soup → night sea with warm glowing oil slick (oil patch → oil slick concept + warm glow at mid-frame); push continues through the blend | auto 1571 len 8 **confirmed** (fit 9 f, flag ok) | .06 .09 .18 .30 .44 .59 .73 .85 .93 (.98 at 1580) |
| J2 | 1678 | 1684 | 7 | dissolve | ship → ship, not same spot (≈12 % W, 10 % H apart) [uncertain shape-match] | **missed by auto — added** (fit flag low only because the A-side reference is not clean: water/rain moving) | .04 .14 .32 .51 .70 .85 .94 (.98 at 1685) |
| J3 | 1786 | 1792 | 7 | match dissolve | ship hull at identical screen position (hull y ≈40-44 % H) while water under it changes | **added** (fit ok, monotonic) | .04 .17 .64 .82 .89 .94 .97 |
| J4 | 1821 | 1831 | 11 | match dissolve | giant wave silhouette + our ship at same spot (x 62-66 % W, y 62-64 % H), during a pull-out that crosses the join | **added** (fit low: plateau .705/.705 at 1826-1827 and motion drift before 1816) | .05 .09 .21 .41 .59 .71 .71 .78 .85 .91 .95 (.98 at 1832) |
Auto candidates in range: only 1571 (confirmed). Rejected: none. Added: 1678, 1786, 1821. Hard cuts: 0. Dissolve lengths 7-11 f (median 8). All 4 dissolves happen while the camera moves on at least one side.

---
## S1 (f1497-1570; in range f1553-1570 + outgoing blend) — soup bowl, top-down
**0 Timing:** first f 1497 (auto join, outside range, not re-measured), last 1570; 74 f / 2.47 s; in = dissolve from chef close shot (seen on sheet f1489-1512: blend visible f1495-1501, bridge head/bowl circle); out = J1 dissolve 1571-1579 (9 f).
**1 Camera:** move 1553(-1579+): push-in, camA scale/frame 1.038 (f1553) → 1.043 (f1560, peak) → 1.034 (f1569) → 1.026 (f1573): near-linear with a soft ease-out tail into the blend; product over 1553-1570 = 2.02x; pan -0.14 %W, tilt -0.15 %W (centred, locked on the soup centre). Step sizes (speed %W/f): start 1.91, mid 2.14, end 1.62 → class linear (fit err 0.017). The push continues into the dissolve (speed 1.28 at 1573). Hold frames 0, moving 18 (in range). Parallax: n/a (top-down plane; rim and soup scale together). Lens: top-down, macro feel; DOF: soup surface sharp, bowl rim soft-ish [visual]. Haze n/a.
**2 Characters:** none in range.
**3 Actions:** none (no character). **4 Face:** n/a.
**5 Assets:** soup surface: concentric ripple rings + oil "bubbles" (circles) shimmer every frame (loop/shimmer; loop length not determined [uncertain]), green herb flecks; bowl static.
**6 Graphic style:** 3D bowl with thin dark toon rim line (~2 px at 540 sheet scale) on cream plate; soup = glossy yellow with bright specular bloom (luma 0.91, p2 0.76, p98 0.99, sat 0.55 at f1560 — far above the master band: a deliberately blown-out warm frame before the night). Palette f1560: #fedc46 36 %, #fff962 30 %, #fefec5 23 %, #fdf896 9 %. Background (before 1561): orange wood planks with dark plank lines. Lighting: soft overhead, bloom on soup. FX: none. Lettering: none.
**7 Captions:** see caption table ("smooth," carried in from 1548, "because" 1561).
**8 Picture events:** 1571 soup → storm (ambience change).
**9 Change log:** camera continuous push (1 move), 1 caption swap in range (1561), no other events.
Vocabulary (S1): T/LM captions as master d; C warm yellow monochrome; S thin rim line; CL centred circle; DL bloom, no vignette; CM top-down push-in; MD linear push into dissolve; CH n/a; IA 3D prop; AV dissolve on "because"(52.0 s = f1561) +10 f; EXTRA: blown-out warm frame (luma 0.91) as the "before" of a night palette flip.

---
## S2 (f1571-1677) — night storm, ship on glowing oil slick
**0 Timing:** 1571-1677, 107 f, 3.57 s. In J1 dissolve 1571-1579 (9 f), bridge oil-patch→slick. Out J2 dissolve 1678-1684 (7 f).
**1 Camera:**
| start_f | end_f | type | size | easing (steps) | locked / moving | follows |
|---|---|---|---|---|---|---|
| ≤1577 (inside blend; tracker unreliable during blend) | 1622 | compound pan+tilt: frame content moves down-left | far ridge template (f1600, x650-1000 y470-580) moves from (905,306) at f1580 to (635,602) at f1622: Δx −270 px (−25 %W), Δy +296 px (+27 %W = 15 % H). camA: pan −25.5 %W, tilt +20.2 %W, scale 0.85; ship stern width 460 → 433 px (≈0.94x) | ease-out: ridge step 18 px/f (f1583-86), 10.6 px/f (1598-1601), 3 px/f (1610-13), 1.4 px/f (1616-19); camA peak position p=0.19 | ship and ridge move almost together (ship stern (415,708)→(173,924): Δ −242,+216) | loosely holds the ship in upper-left third |
| 1623 | 1677 | drift | ridge x 637→701 (+64 px ≈ +5.9 %W) over 1625-1676; camA reads pan −0.4 %W (disagreement: camA follows the animated water) [uncertain] | linear (≈1.5 px/f) | ship stern (173-182, 886-924) ±20 px | none |
Holds: none ≥ 6 f (camA still frames 12, longest still run 3 f). Hold share 0.12. Parallax: ship vs far ridge over 1580-1613: ship 0.87 of ridge travel; the near swell keeps a nearly constant screen height while the ridge drops 15 % H — consistent with a crane-down or with the swell rising on its own; cannot separate → parallax ratio n/a [uncertain]. Depth layers 3 (near swell / ship + slick / painted far ridge + sky). Lens ~35 mm feel, camera low over the water, slightly behind and above stern. DOF: everything near-sharp; far ridge softened by haze/rain. Haze: far ridge lower contrast (visual).
**2 Characters:** none visible (deck figures not resolvable at this scale).
**3 Actions:** none. Holds: n/a. **4 Face:** n/a.
**5 Assets:**
- Ship "GRAVY BOAT": float/bob. Relative to the ridge the stern rises 106 px (rel y 402 → 322 at 1622 → 296 at 1676), slow, no visible cycle; small x sway ±30 px. Rigid 3D, on ones.
- Breaking crest (right, x≈950-1080, y≈850-1000 @1080): appears at frame edge 1600 (camera brings it in), white flat foam blobs ride the crest 1604-1630, collapses 1633-1637 (5 f: foam gone at 1634, lump flattens by 1638). Frame-difference energy in the crest box peaks 32.9 at f1609 and decays to 4.7 by 1639 (ease-out). No overshoot.
- Rain: thin white diagonal streaks + long near-horizontal wind streaks (flat 2D lines, 1-3 px), whole shot, every frame (on ones). Pink glowing droplets (#c9aaee glow) bob in the slick (≈5 visible), vertical bob a few px.
- Oil slick: warm glow streak #d2a7a1 behind/under hull, static relative to ship.
**6 Graphic style:** set = true 3D animated sea (toon-shaded: flat mid-blue with painted pale highlight blobs, no specular), far ridge = painted wave band card with light-blue rim line; sky flat gradient #303bb7. Set-edge lines: none on water; ship has dark toon outline ≈3 px (#0d001e at hull bottom, f1600 col 400 y944-946). Ship: hull #4e124e (shadow side), white stripe #7864bd (tinted), windows #fffbd7 glowing, sails dark in silhouette #13075b. Palette f1630: #2743c8 42 %, #4458d9 25 %, #272da1 19 %, #27135c 8 %, #979edf 5 %. Grade f1630: luma 0.29, p2 0.080, p98 0.63, sat 0.75 (dark-story band of m.4, saturation above 0.66). Key light: cool moon top-left; warm emitter = slick + windows (one warm emitter rule holds). No vignette measured. In-world lettering: "GRAVY BOAT" serif caps on stern board, ≈95 px wide. FX: flat 2D rain/wind lines, flat foam blobs.
**7 Captions:** your breath … it. (table).
**8 Picture events:** 1571 ambience change to storm; 1600-1630 crest rising; 1633 crest collapse.
**9 Change log:** camera start 1 (≤1577), camera change 1 (1623 → drift), prop/FX 2 (crest 1600, collapse 1633), text 14 swaps (1583 … 1674). Longest run with no camera change and no event except caption/rain/water: 1638-1677 (40 f).
Vocabulary S2: C night complementary blue vs warm slick; S toon outline on 3D ship, none on water; CL ship in upper-left third, slick leading line to lower-left; DL moon key, warm emitter, haze; CM eased diagonal move then drift; MD ease-out arrival 1622 ≈ "can't crash" (f1621) on the word; CH n/a; IA in-world lettering "GRAVY BOAT"; AV crest collapse 1633 not on a word (between "can't crash" and "if"); EXTRA: glowing droplets.

---
## S3 (f1678-1785) — side view, ship rides up the swell
**0 Timing:** 1678-1785, 108 f, 3.60 s. In J2 (7 f). Out J3 match dissolve 1786-1792 (7 f).
**1 Camera:**
| start_f | end_f | type | size | easing | follows |
|---|---|---|---|---|---|
| 1685 | 1745 | compound push-in + frame content rising | ship scale (Canny template f1730, multi-scale) 0.78 (f1686) → 1.10 (f1745) = 1.41x; ship box centre y 972 → 766; camA (water): scale 1.10, tilt −17.9 %W, pan +6.7 %W | linear (camA speed 0.42/0.19/0.31 at start, ≈0.5 mid) | ship, held at x ≈ 40-45 % W |
| 1746 | 1785 | compound push-in + content rising (ship rides up the swell) | ship scale 1.10 → 1.40 (1.27x); centre y 766 → 432; camA scale 1.29, tilt −23.4 %W | ease-in-out: camA speed 0.52 (1746) → 1.08 peak (f1763-1764) → 0.11 (1785) | ship |
Whole shot ship grows 40 % W → 90 % W (hull length, grid montage) = 1.79x; hull bottom 59 % H → 40 % H. The camera keeps the ship in the upper-middle while the swell rises under it; whether this is a tilt down or the ship being lifted toward a rising camera cannot be separated [uncertain]. Hold frames 0. Parallax: n/a (no clean static BG feature; sea and swell animate). Depth layers 3 (near chop / ship + swell / giant background wave + sky). Lens ~35-50 mm feel, low camera at water level. Haze on the background wave (lower contrast).
Ship pitch (hull bottom line, ±3°, from 0.22x grid montage): f1730 ≈3°, f1745 ≈5°, f1755 ≈15°, f1765 ≈18° bow-up, f1775 ≈13°, f1785 ≈6°; level by 1793 (S4). Peak pitch at 1765 just after "lifts" (VO 58.56 s = f1757.8).
**2 Characters:** crew first visible 1747 (chef + yellow-hat sailor at mid-deck, heads 12-20 px) — design sheets measured in S4 (larger).
**3 Actions:** chef + sailor hold the tilted pot pouring oil, 1747-1785+ (hold, ride rigidly with ship). No limb change resolvable at ≤20 px heads [uncertain].
**4 Face:** not resolvable in S3.
**5 Assets:** swell (light-blue glowing hump, #8da1f0-ish highlight) rises under the ship 1745-1785 (drive/ride, ease-in-out with the camera); ship pitches ≈0.6°/f up to 1765 then back; oil stream (2 px yellow line) from pot from ≈1760; background giant wave (outlined, white dash highlights) static-ish; rain on ones.
**6 Graphic style:** palette f1730: #2d3fc3 39 %, #18239e 24 %, #3e62de 18 %, #171373 14 %, #8da1f0 2 %; grade luma 0.25, p2 0.078, p98 0.55, sat 0.78. Sky with soft dark vignette blob top-right (darker radial patch, visual). Background wave is a flat-shaded outlined shape with white dash strokes (2D graphic water in a 3D set). Sails show a painted emblem (bowl/gravy cup with steam lines) — in-world logo. Ship outline ≈3 px.
**7 Captions:** So … the ship / and (table).
**8 Picture events:** 1678 join; 1746 ship starts riding up (creak/whoosh); 1763 peak camera speed.
**9 Change log:** camera start 1 (1685), camera change 1 (1746 accelerate), prop/FX: swell rise 1745, stream start ≈1760; text 15 swaps. Longest run with no camera change/event: 1686-1744 (59 f; camera drifting linearly the whole time).
Vocabulary S3: CM tracking push on the ship; MD ease-in-out camera peak 4-6 f after "lifts"; DL vignette patch top-right; IA sail emblem; AV peak motion between "lifts" and "the ship".

---
## S4 (f1786-1820) — ship set down, wave rises behind, fast pull-out
**0 Timing:** 1786-1820, 35 f, 1.17 s (shortest shot in range). In J3 match dissolve 1786-1792 (bridge = ship hull at same screen spot). Out J4 match dissolve 1821-1831.
**1 Camera:**
| start_f | end_f | type | size | easing | follows |
|---|---|---|---|---|---|
| 1793 (moving already in blend) | 1806 | tilt (content moves down) | ship scale constant 0.98; ship centre y 842 → 1070 (+228 px = 12 % H); camA tilt +21.9 %W, scale 0.975 | linear (camA 1.1-1.8 %W/f) | ship ("sets it down"; ship descends in frame on "down" f1799) |
| 1807 | 1851 (crosses J4) | pull-out | ship scale 0.98 (1810) → 0.86 (1814) → 0.78 (1817) → 0.68 (1820) → 0.56 (1830); camA 1807-1820: 0.663, pan +17.4 %W, tilt +22.4 %W; after the join camA 1836-1851 0.834 → total ≈0.53 | ease-in into the join (camA speed 1.2 → 3.66 at 1817 → 4.05 at 1821 → 4.34 at 1824) then ease-out in S5 (3.2 at 1832 → 0.12 at 1851) | ship drifts right/down in frame (x 540 → 676) as the wave fills the frame |
Hold frames 0. Parallax n/a (move is a scale move). Depth layers 3 (near chop / ship / giant wave + light beams). DOF: near water soft.
**2 Characters (design sheets):**
- **crew_chef** (measure f1795, crop x520-640 y780-880): H = 24-25 px (row 795 fill x540-564), outline 1-2 px (#2b366e / #070b4a, 4-8 % H); head round, top hidden by chef hat (white, band line #2d3743 at y781); head visible height 24 px (783-806) → aspect ≈1.0 [uncertain]; eyes: half-lid lines with dot pupils, spacing ≈7 px (29 % H); brows: none distinct; nose none; mouth small dot; neck none; torso white chef jacket, visible 13 px (0.52 H, lower part hidden by bulwark), width ≈16 px (0.66 H); arms/legs hidden; palette head #fffcff, torso #fff7ff, outline #070b4a. Shading flat, takes cool scene tint (#eef8ff left edge). Card faces camera, rigid with ship. Costume cue: chef hat.
- **crew_sailor_yellow** (f1795 x582-618 y800): H ≈24 px, yellow oilskin coat #efe548 with dark toggle buttons (#c7ac2b / #1f0100), round O-eyes (glasses-like rings), inverted-V mouth (worried); hat yellow sou'wester; outline #000032 ≈1.5 px. Holds the black pot with the chef.
- **crew_captain** (f1799, crops f1791-1807 every 2 f): H ≈20 px; navy peaked cap with light-blue crown; face: angry brows, open shouting mouth; torso navy #1b2f50 with gold bands #fbdcae (+ red band), bean-shaped, ≈1.2 H wide x 1.15 H tall [approx ±0.15 H]; legs two thin straight dark lines ≈0.6 H, no knee seen (rigid); feet n/a; arms hidden. Shading flat.
Body construction matches master c/m.2 only partly: the captain torso is a short round bean, but legs (0.6 H) are shorter than m.2's 0.9-1.5 H at this scale [uncertain, n=1, 20 px head].
**3 Actions:** crew_captain hold 1786-1808 (body unchanged; mouth open held; legs straight 180°). Chef + sailor pour hold 1786-1806 (pot tilted, oil stream continuous). No snaps resolvable.
**4 Face log:** captain shouting face held f1791-1807 (no swap at 2-f sampling); no blinks seen; no lip-sync (narrator only).
**5 Assets:** giant wave behind: arc appears behind ship at 1797, rises to fill the top of frame by 1806 (rigid translate up, ease-in), outlined with white dash highlight strokes (flat 2D graphic language, strokes ≈8-12 px), light beams (god rays) from top-left; white foam line on near swell from 1808; oil stream to 1806.
**6 Graphic style:** palette f1800: #2d4ac9 30 %, #6b76e3 27 %, #1c1f8a 18 %, #cfcefa 13 %, #615097 10 %; luma 0.40, p2 0.089, p98 0.97, sat 0.61 (brighter: god rays). Volumetric god rays (soft white diagonal beams) — new in this shot, carry into S5. Deck colours: teal planks, red-brown hull.
**7 Captions:** sets it / down / and 50 (table).
**8 Picture events:** 1786 ship set down (thud/water); 1797 wave rises (rumble); 1808-1824 fast pull-out (whoosh).
**9 Change log:** camera start 1 (≤1793), camera change 1 (1807 pull-out), FX 2 (wave rise 1797, foam 1808), text 3 swaps.
Vocabulary S4: CM tilt → speed-ramped pull-out into a match dissolve; DL god rays; MD ease-in into the join; CH crew heads 20-25 px (≈2 % W).

---
## S5 (f1821-1937) — wide: wave curls over the pirate ship, crash, explosion
**0 Timing:** 1821-1937, 117 f, 3.90 s, ends at the last frame of the video (no out-join, no end card). In J4 (11 f).
**1 Camera:** pull-out continues 1821-1851 (ease-out: camA speed 3.23 at 1832, 0.94 at 1841, 0.24 at 1849, 0.12 at 1851; our ship template scale 1.00 at 1840 → 0.78 at 1850). Then **fixed-camera hold 1852-1937 (86 f, 2.87 s)** by eye: our ship centre (957,1326) at 1852 → (954,1342) at 1910 (only ship bob), ship scale 0.98-1.02; sky beam template stable (150,300) ±10 px except FX occlusion. camA reads 0.04-0.30 %W/f and a 1.076 scale over 1852-1937 from the animated water/smoke → tool disagreement, recorded [uncertain]. Hold share by eye 0.73 (86/117). Depth layers 4: near chop / pirate ship + wave + explosion / our small ship in a light pool / painted sky + beams. Lens: wide, low camera at water level. Haze: our far ship in a bright bloom pool.
**2 Characters:**
- **pirate_captain** (f1935, crop x610-710 y1490-1560 at 8x): H = 42 px (row 1525: outline x632 #000067 and x675 #000033, fill 633-674); outline ≈1-1.5 px (≈3 % H); head round, top hidden by dark bicorne with large white crescent plume; eyes = two O rings with dot pupils, each ≈9 px (22 % H), centre spacing ≈9.4 px (23 % H), at mid-head; brows short slanted; mouth wavy line with moustache; sweat drop left of forehead; body hidden in a white foam ring (flat, outlined). Fill shading: lavender shade band #9fa8ff→#b8b6f5 on the left 8 px, white #fffdff centre, warm cream #f2e8c4 on the right (warm bounce from the explosion) = 3-tone cel shading on the head (NEW vs flat white heads).
- **pirates_other_x3**: blue polka-dot bandana, black/yellow hair, parrot on hat; H ≈26-34 px [approx]; same O-eyes; during the fall (1911-1919) visible bodies: short orange/brown cylinder torso ≈1 H, limbs single dark lines ≈2 px (curved noodle), no hands/fingers resolvable.
**3 Actions:**
| char | class | start | end | ant | travel | os | settle | type | notes |
|---|---|---|---|---|---|---|---|---|---|
| pirate_parrot | fall | 1911 | 1917 | 0 | 6 | 0 | 0 | tween (rigid card + rotation) | rotates ≈90° head-first over 6 f (≈15°/f), limbs splayed, enters splash 1917-1918 |
| pirates_other_x3 | fall | 1911 | 1919 | 0 | 8 | 0 | 0 | tween | staggered starts 1-3 f; splashes 1918-1920 |
| all 4 | other (pop up in foam ring) | 1928 | 1937 | 0 | 2-3 | 0 | 0 | snap/tween | heads appear as crowns shrink; small bob |
Holds: pirate_captain 1930-1937 (8 f, face unchanged).
**4 Face log:** 1930 pirate faces shocked O-eyes (captain + sweat drop); no swaps within 1930-1937; no lip-sync.
**5 Assets (asset physics):**
| object | class | start | end | easing | notes |
|---|---|---|---|---|---|
| wave lip (foam band) | stream/flow | ≈1852 | 1892 | ease-in | lip forms at the wave's left top ≈1855 and curls down over the pirate ship; frame-diff energy rises to 15.7 by 1889 |
| wave crash on pirate ship | impact | 1891 | 1896 | snap | wave body collapses in 5 f |
| white splash cloud (flat, outlined) | particle burst | 1893 | 1912 | ease-out | grows from the hull line up to ≈35 % H tall |
| spiky yellow burst lines | scale pop | 1900 | 1904 | snap | 0 → max in ≈2 f, gone after 4 f; no overshoot seen |
| toon fireball (orange #c4636a-family cel bands, yellow core, dark purple smoke caps) | scale pop + boil | 1902 | 1937 | ease-out | grows 1902-1910, then boils in place to the end; explosion-box frame diff 36.1 peak at f1900, decays to ≈11 by 1922 |
| smoke column (lavender-white #bcb9f3 outlined blobs) | particle burst | 1897 | 1937 | ease-out | rises to ≈25 % H from the top by 1925, slows |
| pirate (parrot) fall | fall | 1911 | 1917 | accelerating | samples (f, y px @1080): (1911,1240) (1912,1260) (1913,1298) (1914,1340) (1915,1380) (1916,1455); quadratic fit g = 9,096 px/s² = **4.74 screen heights/s²**, R² 0.996 (linear R² 0.967) → accelerating; rotation ≈15°/f |
| splash crowns (flat white zigzag, outlined) | scale pop | 1918 | 1929 | ease-out | 4 crowns staggered 1918-1920, shrink and give way to foam rings 1928-1931 |
| debris planks | fall | 1911 | 1922 | ease-in | small dark pieces, rotating |
| rain | particle | whole | | | on ones |
On ones or twos: frame-difference energy never alternates (no near-zero every second frame) in the explosion or splash boxes → on ones, but continuous rain masks a twos test [uncertain].
**6 Graphic style:** palette f1930: #101691 36 %, #3346cc 29 %, #5b77e8 15 %, #bcb9f3 14 %, #c4636a 4 %; f1870: #111793 31 %, #3555da 30 %, #2735ba 28 %; grade f1870 luma 0.27 p2 0.094 p98 0.69 sat 0.78; f1930 luma 0.33 p98 0.79 sat 0.70. Strong dark radial patch in the sky top-right (vignette-like). God rays top-left (two diagonal beams). Our ship sits in a bloom pool (brightest area). Pirate ship: dark red sails, near-silhouette. FX are flat 2D cel shapes with dark outlines on a 3D sea (explosion, smoke, splash, crowns, burst lines) — matches m.5. No in-world lettering.
**7 Captions:** behind … deck. ("deck." on 1925-1937, last caption runs to the final frame).
**8 Picture events:** 1855 lip starts curling; 1891 crash (big impact); 1900 explosion; 1911 pirates thrown; 1918-1920 four splashes; 1937 video end with no tail (final caption still on).
**9 Change log:** camera: 1 ease-out end (1851) then hold; FX/prop events 8 (lip 1855, crash 1891, splash 1893, smoke 1897, burst 1900, fireball 1902, throw 1911, crowns 1918, heads 1928); character events 3; text 9 swaps. Longest stretch with no camera move and no discrete event: 1852-1890 (39 f; only wave lip, water and rain animate).
Vocabulary S5: C night blue with a single orange accent (explosion) 4 %; DL god rays, bloom pool, sky vignette; CM fixed wide hold for the payoff; MD snap FX pops, ease-out smoke; CH tiny cast (H 26-42 px = 2.4-3.9 % W) with O-eye shock faces; IA flat 2D FX over 3D; AV crash 1891 lands 3.6 f after the VO word "straight" (62.88 s = f1887.4; caption on 1886) and burst 1900 on "onto" (VO f1900.6).

---
## Captions (all events in range; hard swaps, single line, white with black outline as master d; no pop/scale/slide seen on any swap)
offset = caption on frame − VO word frame (word frame = t·30+1); + = caption after the word.
| on | off | text | dwell f | VO word s | word f | offset f |
|---|---|---|---|---|---|---|
| 1548 | 1560 | smooth, | 13 | 51.52 | 1546.6 | 1.4 |
| 1561 | 1568 | because | 8 | 52.0 | 1561.0 | 0.0 |
| 1569 | 1582 | your breath | 14 | 52.24 | 1568.2 | 0.8 |
| 1583 | 1589 | can't | 7 | 52.72 | 1582.6 | 0.4 |
| 1590 | 1598 | grab | 9 | 52.96 | 1589.8 | 0.2 |
| 1599 | 1603 | them | 5 | 53.24 | 1598.2 | 0.8 |
| 1604 | 1610 | and a | 7 | 53.48 | 1605.4 | -1.4 |
| 1611 | 1620 | wave | 10 | 53.64 | 1610.2 | 0.8 |
| 1621 | 1642 | can't crash | 22 | 54.0 | 1621.0 | 0.0 |
| 1643 | 1646 | if | 4 | 54.72 | 1642.6 | 0.4 |
| 1647 | 1656 | the wind | 10 | 54.84 | 1646.2 | 0.8 |
| 1657 | 1664 | can't | 8 | 55.24 | 1658.2 | -1.2 |
| 1665 | 1673 | grab | 9 | 55.44 | 1664.2 | 0.8 |
| 1674 | 1678 | it. | 5 | 55.72 | 1672.6 | 1.4 |
| 1679 | 1682 | So | 4 | 55.92 | 1678.6 | 0.4 |
| 1683 | 1685 | when | 3 | 56.04 | 1682.2 | 0.8 |
| 1686 | 1688 | the | 3 | 56.16 | 1685.8 | 0.2 |
| 1689 | 1697 | wave | 9 | 56.24 | 1688.2 | 0.8 |
| 1698 | 1708 | reaches | 11 | 56.6 | 1699.0 | -1.0 |
| 1709 | 1724 | their oily | 16 | 56.92 | 1708.6 | 0.4 |
| 1725 | 1732 | patch | 8 | 57.44 | 1724.2 | 0.8 |
| 1733 | 1746 | of sea, | 14 | 57.72 | 1732.6 | 0.4 |
| 1747 | 1756 | it just | 10 | 58.24 | 1748.2 | -1.2 |
| 1757 | 1767 | lifts | 11 | 58.56 | 1757.8 | -0.8 |
| 1768 | 1781 | the ship | 14 | 58.88 | 1767.4 | 0.6 |
| 1782 | 1786 | and | 5 | 59.36 | 1781.8 | 0.2 |
| 1787 | 1798 | sets it | 12 | 59.56 | 1787.8 | -0.8 |
| 1799 | 1809 | down | 11 | 59.92 | 1798.6 | 0.4 |
| 1810 | 1822 | and 50 | 13 | 60.36 | 1811.8 | -1.8 |
| 1823 | 1830 | yards | 8 | 60.72 | 1822.6 | 0.4 |
| 1831 | 1845 | behind | 15 | 61.0 | 1831.0 | 0.0 |
| 1846 | 1849 | it | 4 | 61.48 | 1845.4 | 0.6 |
| 1850 | 1862 | curls | 13 | 61.64 | 1850.2 | -0.2 |
| 1863 | 1872 | over | 10 | 62.04 | 1862.2 | 0.8 |
| 1873 | 1876 | and | 4 | 62.4 | 1873.0 | 0.0 |
| 1877 | 1885 | drops | 9 | 62.52 | 1876.6 | 0.4 |
| 1886 | 1900 | straight | 15 | 62.88 | 1887.4 | -1.4 |
| 1901 | 1908 | onto | 8 | 63.32 | 1900.6 | 0.4 |
| 1909 | 1911 | the | 3 | 63.56 | 1907.8 | 1.2 |
| 1912 | 1924 | pirates | 13 | 63.68 | 1911.4 | 0.6 |
| 1925 | 1937 | deck. | 13 | n/a (word missing from words.tsv) [uncertain] | n/a | n/a |
Caption statistics (events starting inside the range, n = 40; "smooth," carried in from f1548): dwell mean 9.3 f, median 9 f, min 3 f ("when", "the"), max 22 f ("can't crash"); 1-2 words each; no gaps between captions; captions sit on top of every dissolve at full opacity (J1-J4). On-time vs VO word (n = 39 with a word time): median **+0.4 f** (range −1.8 to +1.4 f). "deck." (1925-1937): the word is missing from words.tsv (transcript ends at "pirates'" 63.68 s) → offset [uncertain].

---
## Counts summary (range f1553-1937)
- Shots touching range 5 (4 complete; S1 started before the range). Joins in range 4 (all dissolves: 2 plain, 2 match; 0 hard cuts); dissolve length 7, 7, 9, 11 f.
- Camera moves 8 rows (incl. 1 hold row). Characters 5 labels (3 crew, pirate captain, 3 other pirates as one label). Action rows 5; hold rows 3; face entries 5; lip-sync runs 0. Asset rows 15. Caption events 41 (40 start in range). Picture/sound events 13.
- Visual-change classes (whole range): camera start/change 9, character pose events 3 (fall x2 group, pop-up), face swaps 0 resolvable, prop/FX events ≈14, text swaps 40.
- Shot durations: S2 3.57 s, S3 3.60 s, S4 1.17 s, S5 3.90 s → 1 of 4 complete shots under 2 s. Joins per 10 s in range: 4 / 12.8 s = 3.1.

## NEW or DIFFERENT vs the master guide
1. **Caption timing ≈ on the word, not before it.** Median +0.4 f after the VO word start (−1.8…+1.4, n = 39); master d says 0-3 f before. (Word times from words.tsv; alignment error of that file not known [uncertain].)
2. **Night storm saturation above the band.** sat 0.70-0.78 in S2/S3/S5 (f1630 0.75, f1730 0.78, f1870 0.78) vs master e 0.37-0.66; luma 0.25-0.33 with p98 0.55-0.79 fits the m.4 dark-scene rule (no visible face there, so the "face keeps p98 ≥ 0.85" rule is untested).
3. **Pre-flip blowout.** The last warm frame before the night flip is near white: f1560 luma 0.91, p2 0.76 (far over the band) → J1 flips to luma 0.29 in 9 f. The palette-per-beat rule (a15) holds, with a much larger jump than documented.
4. **Speed-ramped pull-out that spans the dissolve on both sides** (S4→S5): camA speed 1.2 → 4.3 %W/f peaking at f1824 inside J4, then ease-out to 0.12 by f1851; total scale ≈0.53. Master b describes ease-in before a join and ease-out after; here it is one continuous move through the blend.
5. **Match dissolve that holds a 3D hero object still while the world changes under it** (J3, ship hull at identical position, 7 f) — a variant of the bridge-object rule (a6) where the object does not change.
6. **Tiny cast in story wides.** Head fill 20-42 px (1.9-3.9 % W) in S4/S5; master a10 says 8-23 % W in wides, and m.4 lists 19 heads "under 15 %" without a floor. Faces are still readable (O-eyes, sweat drop) at 42 px.
7. **Cel-banded head fill** on the pirate captain (lavender shade band left, warm cream rim right, f1935 row 1525) — heads take a 3-tone scene light, not only a flat tint.
8. **Fall gravity measured:** thrown pirate g = 4.74 screen heights/s² (R² 0.996), rigid card rotating ≈15°/f, no squash/stretch.
9. **Flat 2D FX set confirmed and extended:** outlined smoke-blob column, cel fireball with dark smoke caps, 4-f spiky burst, zigzag splash crowns turning into foam rings, white dash highlight strokes on 3D waves, rain + horizontal wind streaks, glowing droplets (m.5 lists FX but not these shapes).
10. **Ending:** the video ends on the explosion wide hold with the caption "deck." still on screen; the payoff shot (S5) is 3.90 s and starts on "behind" (master l.1 says payoff shots 1.6-2.4 s in 4 of 5 videos).
11. **rea-video tiles are 1 frame early** relative to the fNNNN files (caption "sets it" at tile 59.500 s vs file f1787) — a process note.

## CLONE SPEC (most codable parameters from this range)
1. dissolve_len = 7-11 f (n=4, median 8), curve ≈ .05 .15 .3 .5 .7 .85 .94 (J2) — blendfit, J1-J4.
2. dissolve_during_motion = 4/4 joins have camera motion on at least one side — camA + by eye.
3. bridge_object = same screen spot ±3 % for a hero 3D object or silhouette in 2/4 joins (J3 ship, J4 wave + ship).
4. push_in_through_join: scale 1.038-1.043 per frame (≈2.0x over 18 f), linear, carried into a 9-f dissolve — S1 camA f1553-1573.
5. eased_arrival: diagonal pan/tilt −25 %W / +27 %W, ease-out, settling 1 f after the word "can't crash" (f1621 → stop f1622) — ridge track S2.
6. tracking_push_on_hero: hero grows 40 → 90 % W (1.79x) over 100 f, ease-in-out peak 4-6 f after the action word "lifts" — S3.
7. ramped_pull_out_across_join: total ≈0.53x, peak 4.3 %W/f inside the dissolve, ease-out over 20 f after — S4/S5.
8. payoff_hold = fixed wide 86 f (2.87 s) while FX play — S5 f1852-1937.
9. caption_on_offset = +0.4 f median (−1.8…+1.4) vs VO word; dwell median 9 f (3-22) — table.
10. night_grade: luma 0.25-0.33, p2 0.08-0.09, p98 0.55-0.79, sat 0.70-0.78; palette #2743c8 / #4458d9 / #272da1 / #27135c + one warm accent — f1630, f1730, f1870.
11. warm_to_night_flip: luma 0.91 → 0.29 across a 9-f dissolve — f1560 vs f1630.
12. ship_toon_outline = ≈3 px #0d001e on a 3D prop ≈460 px wide — f1600.
13. wide_cast_head = 20-42 px (1.9-3.9 % W), outline 1-1.5 px, O-eyes 22 % H at 23 % H spacing — f1795, f1935.
14. fall_gravity = 4.7 screen heights/s², rotation ≈15°/f, no squash — f1911-1916.
15. fx_pop_timing: burst 0 → max in ≈2 f, gone in 4 f; fireball grows 8 f, then boils; smoke rises with ease-out; splash crowns staggered 1 f apart — S5.
16. crest_collapse = 5 f (f1633-1637) — S2.

## Open [uncertain] items
- S1 start (auto 1497; blend seen ≈1495-1501 on the context sheet) not re-measured.
- S2 move start inside J1 (≤1577); S2 drift: ridge +5.9 %W vs camA −0.4 %W (tools disagree).
- S3: tilt vs crane vs ship lift cannot be separated; pitch angles ±3° from a 0.22x montage.
- S5: camA 1.076 scale over 1852-1937 vs ship template stable 0.98-1.02 → treated as a hold by eye.
- Parallax ratios: no clean static BG/FG feature pair in any pan (water and swell animate) → n/a.
- Crew bodies, limbs, arms: hidden or below 25 px heads; leg length 0.6 H (captain, n=1) and torso values ±0.15 H.
- Ones or twos for FX: rain masks the test.
- "deck." VO time missing from words.tsv.
- J2 bridge: called "ship → ship" with a 12 % W offset; not a strict shape match.
- SFX: per-event fields are [uncertain] by definitions v3.2; picture events above are for the audio team only.
