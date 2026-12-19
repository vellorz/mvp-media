# Frame log — 24_aD73kaL_PtY "The Instinct That Makes You Crash" (10,076,969 views) — frames 1441-1783 (END OF VIDEO)

- Video: 1080x1920, 30 fps, 1783 frames (ffprobe nb_read_frames 1783; video stream 59.433 s, audio stream 59.490 s). Frame n = (n-1)/30 s. Range 1441-1783 = 48.000-59.400 s (343 f, 11.43 s).
- Method: all 343 frames viewed on sheets sheet_f1441-1464 … sheet_f1777-1783 (15 sheets) plus context sheet_f1417-1440. Singles re-opened via montages (/root/work/zoom/24_m1.jpg: f1587-1597 and f1741-1746; 24_loop.jpg: f1, f2, f1783). Full-res PNGs (ffmpeg -ss / select=eq(n,1782) for the last frame) at f1, 1460, 1500, 1530, 1560, 1600, 1680, 1720, 1748, 1770, 1783; PIL crops/zooms, getpixel hex, row profiles.
- Tools: frame-difference + luma/sat script over f1436-1783 at 540 px (caption band 66-76 % H excluded) → /root/work/zoom/diff24.txt; `rea-video tiles` 58.0-59.43 s @0.1 s (/root/work/zoom/24_aD73kaL_PtY_tiles_1741_*.jpg) and 52.8-53.3 s @1 f (…_tiles_1585_*.jpg); words file; auto join csv; audio RMS 57.5-59.49 s (100 ms windows, ffmpeg → numpy) only for the ending question.
- Previous range log (f1081-1440) calls the shot running into this range "S5"; here it is S1.

## Shot table
| shot | frames | tc start-end (s, frame starts) | dur | content | camera | in / out |
|---|---|---|---|---|---|---|
| S1 (cont.) | (1370)-1473; in range 1441-1473 | 48.000-49.067 | 33 f in range (104 f total, 3.467 s) | night rain, behind/above the sheriff cruiser, lone tree on horizon with rotating "lighthouse" beam | slow follow (crane already settled at ~1405) | in: hard 1369/1370 (prev. range) / out: hard 1473/1474 |
| S2 | 1474-1552 | 49.100-51.700 | 79 f / 2.633 s | driver POV through windshield, rain; big tree right of road with neon marquee "DON'T HIT THIS TREE" arrow sign; sign lights up | forward travel (in-shot dolly), sign ×≈2 | in: hard / out: hard 1552/1553 |
| S3 | 1553-1638 | 51.733-54.567 | 86 f / 2.867 s | sheriff MCU through the windshield, wiper pass, crash push into face, eyes turn to "sign" hypno eyes, world goes dark | slow push → crash push 1571-1590 → near-hold | in: hard / out: hard 1638/1639 |
| S4 | 1639-1744 | 54.600-58.100 | 106 f / 3.533 s (incl. 3 wipe frames) | driver POV, dark mitten hands on the wheel; wheel turns toward the sign; wiper passes | forward drift, yaw right ≈1696-1712 | in: hard / out: wiper wipe 1742-1744 |
| S5 | 1745-1754 | 58.133-58.433 | 10 f / 0.333 s | same POV after the wipe: no tree, only a stump; sign bulbs dead, sign tilted; cool white headlight | crash push (accelerating) | in: wiper wipe / out: hard 1754/1755 |
| S6 (final) | 1755-1783 | 58.467-59.400 (ends 59.433) | 29 f / 0.967 s | side view: cruiser drives right→left into the stump, bounces, hubcap rolls away, settles; "stump." | LOCKED | in: hard / out: end of video |

Joins with first blended/changed frame in range: 5 — hard 1474, hard 1553, hard 1639, FG wiper wipe 1742-1744 (3 f), hard 1755. 0 dissolves. Rate 5 / 11.43 s = 4.4 per 10 s. Shots: 6 touching range, 5 complete.

Boundary evidence (frame diff, mean abs RGB 0-255, caption band excluded): 1474 = 37.9 (neighbours 3.9/3.9); 1553 = 74.1 (neighbours ≤ 12.5, crash push in S3); 1639 = 34.5; 1755 = 44.2 (next 2.7). Wiper wipe: diffs 6.3, 7.9, 8.1, 8.9, 7.1 at 1741-1745 (no spike — the change is hidden behind the moving blade), visually confirmed on 24_m1.jpg and tiles 58.0-58.2 s.

---
## S1 — night chase from behind, tree "lighthouse" (in range 1441-1473; continues from 1370)
**0 Timing.** In range 1441 (48.000) - 1473 (49.067), 33 f / 1.10 s. Whole shot 1370-1473 = 104 f / 3.467 s. In: hard 1369/1370 (previous log). Out: hard cut 1473/1474 (diff 37.9), no blend; cut frame f1474 = word "especially" 49.10 s → 0 f offset. Bridge: none (tree ahead → same tree from inside the car, different angle; tree not at same screen spot: x 50 %/y 32 % → x ≈ 70 %/y 20 %).
**1 Typography.** Captions "out" (cont.), "like a", "lighthouse.", "Especially". "lighthouse." x-height and position as all captions (see caption section). Transcript has "lighthouse," + "especially" lowercase; captions show "lighthouse." and "Especially" (sentence break invented by captioner). In-world text: licence plate/tailgate unreadable.
**2 Color.** f1460 quantized palette: #4c5364 26 %, #3e4352 22 %, #545b6a 20 %, #353744 20 %, #797b83 8 % (beam band), #504351 5 % (tail-light wash). Range stats (diff24): luma 0.300-0.330 (mean 0.305), p2 0.174, p98 0.562, sat 0.235. Cool blue-grey, low contrast, one warm-white emitter (beam) + red tail-light accent (complementary). Gradients: sky dark top → hazy horizon; red radial glow on wet road under the car. Black level lifted (p2 0.17), highlights clipped low (p98 0.56 < guide 0.84).
**3 Composition.** One-point perspective, road lines converge on the tree at x 50 %, y ≈ 36 % H (sheet f1441-1464); car centred at x 50 %, y ≈ 72 % H, car width ≈ 12-14 % W; caption sits directly on the car roof (y 71.7 %). Sky top 33 %; symmetry about the vertical axis; leading lines = 4 road lines + fence; negative space in sky; FG red reflections bottom 20 %.
**4 Illustration/character.** No humans. Car = CG model, no outline. Tree silhouette 3D, ≈ 6 % W. PRIORITY A (set): clouds are flat dark painted shapes with soft, blotchy edges (f1441-1473 upper 30 %), road wet sheen = soft painted streaks, red tail-light reflection = airbrushed blobs (#504351 region, bottom 25 %); fence posts thin straight CG; no ink lines anywhere (row checks f1460: no dark line pixels along road edges, transitions 3-6 px soft). Shading = 3D lighting + fog, not painted. Geometry perfect/straight (road lines straight rulers). PRIORITY B: n/a (no character body on screen).
**5 Lighting/camera.** Key = car headlights forward (cone), tail lights red rim; tree beam = horizontal warm-white band at horizon (steady 1441-1472), next sweep toward camera begins 1473 (road brightening near vanishing point, diff 3.9, luma 0.318→0.330 1472-1473). Heavy fog/haze, rain streaks. Camera: slow follow at car speed (car size constant ±1 %); perspective ~35 mm feel, high three-quarter rear view. DOF none visible.
**6 Motion.** Rain on ones; beam band breathing. Car steady. No easing events in range.
**7 Tracking.** Camera follows the car (car fixed in frame); graphics none.
**8 Cuts.** Out: hard cut on the word onset "especially" (0 f).
**9 Overlays.** Captions only.
**10 Audio.** VO "out like a lighthouse, especially" (48.00-49.10 s). Music/SFX [uncertain: picture only].
**11 Visual-change log (in range).** prop/FX: 1473 beam sweep begins (1). text pops: 1443 "like a", 1450 "lighthouse.", 1470 "Especially" (3). camera 0 new, character 0, face 0. Longest run with only caption changes: 1441-1472 = 32 f (camera following, beam steady).

## S2 — POV: tree + neon "DON'T HIT THIS TREE" sign lights up (1474-1552)
**0 Timing.** 1474 (49.100) - 1552 (51.700); 79 f, 2.633 s. In: hard (diff 37.9) on "especially" 0 f. Out: hard 1552/1553 (diff 74.1) — cut 1 f after "So" (51.70 s = f1552). No bridge object (sign → sheriff face).
**1 Typography.** Captions: "Especially" (cont.), "with a", "giant", "flashing", "arrow", "pointing", "at it.", "So". All placed over the steering wheel hub/gauges (y 71.7 % = gauge level) — dark busy background, legibility by stroke only. In-world: marquee sign "DON'T / HIT / THIS / TREE": western wood-type / slab display, all caps, 4 lines, centred, "DON'T HIT" red, "THIS TREE" dark brown on cream panel, dark outline ≈ 3-4 px around letters (crop 24_s2.png from f1530), condensed heavy weight, tight leading (~1.0); sign letters ≈ 18-25 px cap height @1080 at f1530 (readable only as shape). On screen 1474-1552 = 79 f (whole shot). Car gauges have tiny numerals (unreadable).
**2 Color.** f1500 palette: #17161a 24 %, #282528 19 %, #686b77 18 %, #414244 14 %, #1e1e22 13 %, #a8a19a 12 %. f1530: #17161b, #535051, #322b2b, #211f24, #7f7877, #c2b19c. Samples f1530: bark #765a47 / #6c503d / #906745 (warm-lit), sign cream #ffd9a9, sign red glow #ffa37e, fog #525d74, wet road #9f9fab. Stats: luma 0.253-0.317 (mean 0.284), p2 0.082, p98 0.791, sat 0.186. Lower half nearly black interior (dash #17161a), upper half grey-blue fog; warm orange-red neon accent grows to the brightest element (red-pixel count in sign box 48 → 7182 px @540 from f1474 to f1552). Harmony: complementary orange neon vs blue-grey night.
**3 Composition.** Hard horizontal split: windshield world top 50 %, dark dashboard bottom 50 % (dash top edge y ≈ 50-53 % H). Focal point = sign at x ≈ 60-75 %, y ≈ 30 % (f1474) → x ≈ 75 %, y ≈ 25 % (f1552), right third. Road lines lead from bottom-left into the sign. Mirror top-right (FG frame element), A-pillar left edge. Steering wheel centred lower half (circle 70 % W). Props counted ≈ 10 (tree, sign, road lines, grass verge, fence, mirror, wheel, gauges ×2, vents, hazard-stripe trim lower right). Headroom n/a.
**4 Illustration/character.** No character visible (POV; hands not in frame in S2; the dark tubes at wheel 9/3 o'clock in S2 frames are the wheel's dark spokes/hands [uncertain]). PRIORITY A: tree = semi-real 3D foliage (leaf cards with photographic-like leaves, 24_s2.png) — the least "drawn" asset in the range; bark has painted vertical light/dark stripes (#906745 vs #6c503d, stripe width ≈ 8-14 px) that read hand-painted; branches straight-ish CG. Sign = 3D object with painted cartoon lettering (outlined letters) — the drawn element. Dashboard = clean CG with real-looking gauges, soft speculars on wheel rim; no ink line on any set edge (dash edge transition #17161b→#7f7877 over ≈ 4 px soft). Shading from 3D lighting (neon glow spills warm onto dash 1497+), no painted shadow. Geometry perfect CG. Specular: wet windshield, wheel rim highlight.
**5 Lighting/camera.** Key: neon sign (warm orange, ignites f1497) + fog-scattered headlight; interior unlit except gauge glow and reflected neon. A sweeping "lighthouse" beam crosses the sky upper-left 1477-1494 (bright diagonal band, gone by 1495) — continuity with S1. Haze heavy; no DOF blur on the sign. Camera: continuous forward travel (sign grows ≈ ×2 in 79 f, linear), slight vertical bob [uncertain ±1 %], no roll; ~28-35 mm feel. Dashboard brightness steps (mean @540 rows 600-700: 48 → 43 at 1489, 44, 47 at 1508, 44 at 1521, 48 at 1529, 44 at 1540, 42 at 1549) = pulsing glow from the "flashing" sign on ≈ 8-13 f half-period [uncertain: could be render noise].
**6 Motion.** Wiper sweep 1535-1548 (up 1535-1541 = 7 f, down 1542-1548 = 7 f), ease-in-out, one cycle. Sign ignition: red count 155 (1496) → 229 (1497) → 419 → 528 → 670 → 845 (1501), i.e. 5 f ramp, then grows with the push. Rain on ones.
**7 Tracking.** POV camera locked to car; none for graphics.
**8 Cuts.** In/out hard.
**9 Overlays.** Captions only; sign is in-world (no graphic arrow overlay — the "giant flashing arrow" of the VO is the in-world neon arrow).
**10 Audio.** VO "especially with a giant flashing arrow pointing at it, so" (49.10-51.70). Sign lights on f1497 = 2 f after "giant" (49.80 s = f1495). Wiper SFX implied [uncertain: picture only].
**11 Visual-change log.** camera: 1474 travel start (1). character 0. face 0. prop/FX: 1477 sky beam sweep, 1497 sign ignites, 1508 dash glow pulse [uncertain], 1535 wiper up, 1542 wiper down (5). text pops: 1489, 1495, 1508, 1521, 1529, 1540, 1549 (7). Longest run with nothing but caption (+ constant travel): 1498-1534 = 37 f.

## S3 — sheriff through the windshield, crash push, hypno "sign" eyes, world goes dark (1553-1638)
**0 Timing.** 1553 (51.733) - 1638 (54.567); 86 f, 2.867 s. In: hard (diff 74.1). Out: hard 1638/1639 (diff 34.5) exactly on "And" (54.60 s = f1639, 0 f). Takes: 3a 1553-1570 slow push; 3b 1571-1590 crash push (head ≈ 31 % W → ≈ 55 % W, visual from sheets f1553/f1590); 3c 1590-1638 near-hold (diff 0.7-1.1 = rain only) with in-shot light ramp 1588-1597.
**1 Typography.** Captions "So" (cont.), "every", "driver's", "eyes", "lock", "onto it", "and", "won't", "let go.", "And" — placed over the cruiser's hood/dash line (f1553-1590) then over the sheriff's dark torso (1597-1638). Caption metrics measured on f1600 "onto it": white glyph rows y 1322-1376, x-height 1337-1375 = 39 px, ascender/cap ≈ 54 px, baseline y 1376 = 71.7 % H, width 241 px = 22 % W (x 419-660, centre 539.5 = 50 %). Font: heavy rounded-geometric sans (single-storey a? n/a; "t" with slanted cut top) — Arial-Black/Montserrat-Black class (zoom 24_cap1600.png), white fill, black outer stroke ≈ 5-6 px + soft dark shadow down-right. In-world: green tree air freshener reading "TIMBER" (joke prop: tree + "timber!"), 24_fresh.png from f1560, on screen 1553-1638 (left edge, partly cropped after 1590), ~10 px cap height. Sunglasses on hat.
**2 Color.** f1560 palette: #2a2a35 25 %, #4c3228 17 %, #cfa77c 16 %, #735644 15 %, #382f2d 15 %, #e5c390 12 %. f1600: #241c17 21 %, #110e10 18 %, #141213 18 %, #191414 17 %, #3b291c 17 %, #ba9067 9 %. Face f1560 row y 930: lit side #fed0a4 → shadow side #d6ae98 (gradient across the head = scene lighting on the 2D head). Hat #8f6826 (f1600). Stats pre-dim 1553-1587: luma 0.286-0.377 (mean 0.357), p2 0.112, p98 0.849, sat 0.357; dim 1597-1638: luma 0.166-0.177, p2 0.046 (crushed vs guide ≥ 0.05), p98 0.850, sat 0.309. Warm orange interior/face vs blue-violet night sky top (#2a2a35) — complementary; in 3c everything but the self-lit face drops to near-black (spotlight isolation).
**3 Composition.** Centre-axis: head at x 50 %, y ≈ 42 % (f1560) → y ≈ 40 % (f1600); windshield frame + roof light bar form a frame-in-frame (top 10 %: red/blue light bar); air freshener left third as joke detail; hood fills bottom 30 % (warm cream #cfa77c gradient). In 3c negative space = black surround, face is the only bright area (vignette-like isolation, corners ≈ #110e10). Headroom: hat top ≈ 22 % H (f1600).
**4 Illustration/character.** Sheriff: flat 2D round head (white/cream), brown 2D cowboy hat with dark outline, gold aviator sunglasses resting on the hat brim, thick brown handlebar moustache, dot eyes with angled flat brows (stern). Head width ≈ 31 % W at f1560 (row profile y 930: edge x 386 → ≈ 694 = 308 px ≈ 29 %; sheet estimate 31 %), ≈ 55 % W at f1590-1638 (sheet estimate; threshold measure unreliable in the dark ramp). Outline on head: thin dark-brown edge #442513-#4f301e ≈ 3-4 px @1080 (f1560 y 930, x 384-388) — thinner than guide's 6-10 px for MS. Face shaded by scene light (20 % value drop left→right). PRIORITY B: body = brown shirt torso, bean/rounded shoulder mass ≈ 1.3× head width, sloped rounded shoulders, gold badge/collar hint; arms/hands not visible; one body pose for 86 f (no pose change); body takes the dark ramp. Expression changes: 1553-1586 stern squint; 1587 small dot eyes (startle) — swap hidden while the wiper crosses the face (wiper over face 1585-1587); 1588 large O-eyes with dark rings (on "lock" f1588, 0 f); 1589 + blush ovals; 1590 hypno eyes = the sign's red arc-with-arrow pattern drawn inside each eye ring (red #f5…/orange arcs) — prop reflected in the eyes; 1619-1620 lids start to droop; 1622-1627 half-lidded (hypnotised blink, centred on "let" 54.10 s = f1624); 1628 lids rising; 1629 fully open again. PRIORITY A: cruiser cab = CG (clean metal, straight frame bars), seats/grille flat; hat and face are the only "drawn" parts; rain streaks CG; no ink lines on the car set (windshield frame edge soft 3-5 px transition).
**5 Lighting/camera.** Key: warm orange from front-low (the neon sign) on the face and hood; fill blue from the sky; rim none. 1588-1597: environment light ramps down (luma 0.282 → 0.177, p2 0.113 → 0.049 in 9 f) while the face keeps its brightness (p98 0.88 stays) — the face becomes self-lit, world drops away. Bloom on face edge in 3c. Camera: push-in 1553-1590 with ease-in (diffs 5-12.8 rising to 1588), settle 1590 (ease-out 1589-1596, diffs 9.0 → 2.2); near-hold 1597-1638. Lens ~50 mm feel, slight high angle.
**6 Motion.** Wiper outside the glass sweeps across the sheriff 1574-1590 (left→right 1574-1580, back 1584-1590). Face swaps hard, no in-betweens; lid droop uses 3 states over 10 f. No head bob. On ones.
**7 Tracking.** None (camera pushes on the face; no tracked graphics).
**8 Cuts.** In hard on "So" phrase; out hard on "And".
**9 Overlays.** Captions only.
**10 Audio.** VO "every driver's eyes lock onto it and won't let go. And" (51.80-54.60). Hits: O-eyes on "lock" (f1588, 0 f); dark ramp 1588-1597 runs under "lock … onto it"; droop on "let" (f1624, lids 1620-1628).
**11 Visual-change log.** camera: 1553 push start, 1571 push accelerates (crash push), 1590 settle (3). character pose 0. face: 1587, 1588, 1589, 1590, 1620, 1622, 1628, 1629 (8). prop/FX: 1574 wiper across, 1584 wiper back, 1588 environment dark ramp (3). text pops: 1555, 1567, 1578, 1585, 1596, 1609, 1613, 1622, 1638 (9). Longest run with nothing but caption: 1597-1618 = 22 f (camera near-locked).

## S4 — POV: hands on the wheel turn toward the sign (1639-1744)
**0 Timing.** 1639 (54.600) - 1741 (58.000) clean + wipe frames 1742-1744 (→ 58.100); 106 f incl. wipe, 3.533 s. In: hard on "And" (0 f). Out: foreground wiper wipe 1742-1744 (first blended 1742, 3 f, last clean old frame 1741, first clean new frame 1745); wipe centred on "when" (58.10 s = f1744, 0 f). Takes: 4a 1639-1692 drift; 4b 1693-1716 yaw right with wheel turn; 4c 1717-1741 hold aim on sign.
**1 Typography.** Captions "And" (cont.), "while", "they", "stare", "their", "hands", "slowly", "turn", "the wheel", "toward", "it,", "even", "when" — all over the steering wheel hub between the gauges (f1720 crop 24_s4.png: caption centred under the gauges). "the wheel" = 2-word caption, width ≈ 35 % W. In-world: sign (same as S2, 116 f incl. S5), gauge numerals (20-120 speedometer, 0-7 tach, "D" gear display readable at 1080 in f1720).
**2 Color.** f1680 palette: #141316 22 %, #4a474c 21 %, #231e21 20 %, #353234 14 %, #19181b 13 %, #897869 10 %. f1720: #141316, #36312e, #4f4945, #251f21, #1a181c, #9b8469. Hand #382825-#2c242d (f1720 x 72-100, y 1300). Stats 1639-1741: luma 0.204-0.221 (mean 0.211), p2 0.077, p98 0.683, sat 0.179. Darker and warmer-brown than S2 (dash now lit orange-brown by the neon, upper fog grey-violet).
**3 Composition.** Same split as S2 (world top 45 %, dash bottom 55 %), wheel centred; two dark round hands at 9 and 3 o'clock (x ≈ 5 % and 92 %, y ≈ 64 % H); sign at x ≈ 78 % (1680) → ≈ 45 % (1711) as the car yaws — the sign is pulled to the centre exactly while "turn the wheel toward it" plays; the tree trunk + sign become the centre axis in 4c. Gauges = two circles at the visual centre.
**4 Illustration/character.** PRIORITY B: only hands visible — dark purple-brown round mitten blobs (#2c242d/#382825), diameter ≈ 110-130 px @1080 [estimate from 540 crop], no fingers, no outline visible; arms = dark straight tubes entering from the lower frame corners ≈ 60-70 px thick [uncertain: very dark]; no elbows in frame. Hands rotate rigidly with the wheel rim (no wrist bend): 1693-1712 wheel turns ≈ 30-35° clockwise [estimate from spoke angle on sheets], 1714-1717 returns to ≈ level. 2 poses in 106 f. PRIORITY A: dashboard CG with soft brown-orange glow gradients (#4f4945 → #141316), stitched leather wheel rim with specular highlight, no ink lines; tree foliage semi-real; road lines straight. Nothing painted except the sign lettering.
**5 Lighting/camera.** Key: neon sign orange (right) + headlight fog; dash lit warm from the windshield. Camera: forward drift (sign grows slowly) 1639-1692; yaw right ≈1696-1712 (sign travels ≈ 33 % W left in ≈16 f, ease-in-out); 1713-1741 slow approach, aim held. No roll. Diffs median 3.0.
**6 Motion.** Wiper cycle 1654-1668 (up 1654-1660, down 1661-1668, 7+8 f). Wheel turn eased. Rain on ones. Gauge needles static until 1745.
**7 Tracking.** None. (The camera yaw is motivated by the wheel; nothing tracked.)
**8 Cuts.** In hard; out = wiper wipe (NEW use, see joins).
**9 Overlays.** Captions only.
**10 Audio.** VO "And while they stare, their hands slowly turn the wheel toward it, even when" (54.60-58.10); "[music]" token in words file at 57.64 s. Wheel visibly off-level from f1693 (sheet f1681-1704; f1687-1692 level) = 6 f before "turn" (56.60 s = f1699); camera yaw follows from ≈1696; sign centred by f1711 just after "the wheel" (f1708).
**11 Visual-change log.** camera: 1639 drift, 1696 yaw start, 1712 yaw settle (3). character (hands): 1693 hands turn wheel, 1714 wheel back (2). face 0. prop/FX: 1654 wiper up, 1661 wiper down, 1741 wiper starts the wipe (3). text pops: 1641, 1648, 1652, 1666, 1671, 1680, 1699, 1707, 1717, 1728, 1733, 1742 (12). Longest run with nothing but caption: 1717-1740 = 24 f.

## S5 — POV reveal: it's just a stump; crash push (1745-1754)
**0 Timing.** 1745 (58.133) - 1754 (58.433); 10 f, 0.333 s. In: wiper wipe (3 f). Out: hard 1754/1755 (diff 44.2), 2 f after "just" (58.40 s = f1753). Bridge across the wipe: the sign sits at the same screen spot (x ≈ 45-50 %, y ≈ 25-30 % H) before and after; the wiper blade is the wipe edge.
**1 Typography.** Captions "when" (cont.), "it's", "just a". Sign lettering now readable large (f1748 crop 24_s4b.png: "DON'T HIT" red slab/western caps with dark outline, "THIS TREE" brown on cream), cap height ≈ 40-60 px @1080 at f1748, letters slightly irregular/hand-lettered.
**2 Color.** f1748 palette: #161519 25 %, #393946 20 %, #515363 16 %, #262328 15 %, #1c1b1f 12 %, #9a968a 12 %. Stats: luma 0.234-0.244, p2 0.081, p98 0.747, sat 0.202. Palette flip across the wipe: warm orange neon world → cool white-blue headlight world, sign bulbs now unlit white, grass lit acid green by the headlight (warm → cool = "illusion → reality").
**3 Composition.** Sign + stump centred (x 45-50 %), sign grows from ≈ 22 % W (tile 58.1 s) to ≈ 53 % W (tile 58.4 s) — fills the windshield; stump at bottom of sign, fence posts as horizon rhythm; the tree is gone (BG = empty field + sky with flat painted cloud shapes).
**4 Illustration/character.** Hands same as S4. PRIORITY A: stump = 3D cylinder with painted vertical bark strokes (24_s4b.png, grey-brown, stroke spacing ≈ 10-15 px), sign = 3D with flat red paint, white bulbs; sky clouds = flat painted dark shapes (cartoon silhouettes). The cleanest "drawn" read of any set in this range is here: flat colour sign + painted cloud silhouettes.
**5 Lighting/camera.** Key: cool white headlights from camera (sign front flat-lit), BG dark. Camera: crash push, accelerating (diffs 5.5 → 14.4 across 1746-1754), no roll; the push is what the auto detector fitted as a 16 f "blend" at 1754.
**6 Motion.** Speedometer/tach needles swing up from f1747 (sheet: needles near vertical) — "they speed up / hit". Rain on ones.
**7 Tracking.** None.
**10 Audio.** VO "it's just a" (58.20-58.60).
**11 Visual-change log.** camera: 1745 crash push (1). character 0. face 0. prop/FX: 1745 dead sign/stump state (from the wipe), 1747 gauge needles jump (2). text: 1747, 1751 (2). Longest static: 0 f (continuous push).

## S6 — FINAL: side view crash into the stump (1755-1783)
**0 Timing.** 1755 (58.467) - 1783 (59.400), 29 f, 0.967 s; last frame displayed until 59.433 s (video stream end); audio stream runs to 59.490 s. In: hard cut (diff 44.2). Out: end of file (no fade, no black frame: f1783 luma 0.208, identical to f1776-1782, diffs 1.0-1.5).
**1 Typography.** Captions "just a" (1751-1760, spans the cut), "stump." 1761-1783 (23 f, to the last frame; word 58.70 s = f1762, offset −1 f). "stump." sits on the car's front door (white period lands on the white car body). In-world: "SHERIFF" on the car's green door band (gold-on-green, serif caps), "DON'T HIT THIS TREE" sign (tilted), unit number on rear door (tiny).
**2 Color.** f1770 palette: #383c4a 23 %, #1c1f2c 21 %, #3f4251 21 %, #212732 16 %, #323038 10 %, #6d696f 8 %; f1783 near identical (#373c4a, #1c1f2c, #3e4251, #212732, #333038, #716c73). Samples f1770: sky dark #1b1e2b, cloud body #363b4a, road #414657, stump #493f34, car green band #202f31, taillight glow #ad3f56, sign bulb red-pink #a72231, grass #252a24. Stats: luma 0.203-0.212, p2 0.115, p98 0.406 (lowest highlights in the video segment; guide wants ≥ 0.84), sat 0.291. Blue-violet night with red accents (sign, taillight) and one cool-white headlight beam.
**3 Composition.** Orthographic-feeling side profile (long lens): ground line at y ≈ 78 % H, road band 80-90 %, dark grass FG strip bottom 8 %; sky with two huge painted cloud masses fills the top 70 % (negative space); action band y 55-80 %: sign at left (x 2-12 % W, ≈ 10 % W, ≈ 17 % H), stump x ≈ 15 %, car x 18-98 % (≈ 80 % W long, crops right edge). Hubcap rolls into the gap under the sign. Caption over the car. Balance: heavy left (sign red) vs heavy right (car mass) with the stump at the hinge.
**4 Illustration/character.** Car = CG with livery (white body, green band, gold "SHERIFF"), no outline. Sheriff only as a hat/brown shape in the side window (head not readable; no face change visible) [uncertain]. PRIORITY A: clouds = flat painted, soft-edged cartoon shapes, two values only (#363b4a body on #1b1e2b sky) — painted backdrop card; road = flat grey with straight white lines and a soft wet highlight blob under the headlight; grass = 3D blades (CG); stump = painted bark strokes; sign = flat red paint + white bulbs; no ink lines on any set edge (cloud edge transition #1b1e2b→#363b4a ≈ 6-10 px soft). Geometry perfect (straight road). PRIORITY B: n/a (no body visible).
**5 Lighting/camera.** Camera LOCKED for all 29 f (road line and cloud positions unchanged 1755-1783; frame diffs 1.0-4.6, rain + car only). Long-lens profile, eye level with the car. Key: cool moon/sky ambient; car headlight cone points up-left at the sign after the impact (1764-1783) with a volumetric beam; red taillight bloom right edge; steam/smoke puff rising from the front 1771-1783 (white, soft). No DOF, no vignette measured (corners ≈ sky value).
**6 Motion.** Car enters already moving right→left (f1755 front at x ≈ 60 %), hits stump 1759 (debris/glass spray 1759-1768), hubcap pops off 1761 and rolls left 1761-1773 (lands flat 1773-1774), car pitches: rear lifts 1762-1770, settles 1771-1774 (bounce, ease-out), smoke rises 1771-1783. Final 8 f (1776-1783) = settled hold with rain/smoke only.
**7 Tracking.** None.
**8 Cuts.** In hard 2 f after "just"; ends on a held settled frame.
**9 Overlays.** Captions only. NO end card, logo, subscribe, CTA, title or black.
**10 Audio.** VO "a stump." ("a" 58.60, "stump." 58.70 s). RMS (100 ms windows): VO level −17…−21 dBFS 58.6-59.0 s, drops to −26.1 at 59.10, −33.5 at 59.20, −44.1 at 59.30 → "stump" ends ≈ 59.1 s; the last 0.3 s is near-silent (music bed not audible at that level) [uncertain: rough measure; separate audio tool is authoritative]. Impact thud implied at f1759 [uncertain: picture only].
**11 Visual-change log.** camera 0 (locked). character (car): 1755 car drives in, 1759 impact, 1762 rear lifts, 1771 settles (4). face 0. prop/FX: 1759 debris spray, 1761 hubcap pops/rolls, 1764 headlight beam onto sign, 1771 steam puff, 1773 hubcap falls flat (5). text: 1761 "stump." (1). Longest run with nothing but caption: 1776-1783 = 8 f (rain + smoke drift only).

## VOCABULARY.md terms not covered above (per shot)
- T (captions, all shots): typeface heavy rounded/geometric sans (Arial Black / Montserrat Black class), weight 900, normal width, roman, sentence case as captioned, cap/ascender ≈ 54 px @1920 (2.8 % H), x-height 39 px (f1600), tracking ≈ 0 % (default sidebearings, does not animate), kerning default, leading n/a (one line), word space ≈ 25-28 px ("onto it" f1600), baseline 1376 (71.7 % H), no baseline shift, centred, line length 1-2 words (4-60 % W), rag/orphans/widows n/a, ligatures/glyph variants none, stroke black ≈ 5-6 px outside, fill #FFFFFF, no gradient/glow/bevel/extrusion/text-on-path/warp/mask, drop shadow soft dark down-right, emphasis method none. S1-S6 same. In-world sign (S2, S4-S6): wood-type/western slab caps, red + dark brown on cream, dark outline ≈ 3-4 px, irregular hand-lettered baseline, centred stack of 4 lines, leading ≈ 1.0, no animation of the letters (the bulbs animate: ignition f1497, dead after the wipe f1745). "SHERIFF" livery serif caps gold on green (S6). "TIMBER" air freshener (S3).
- LM: hard swap on 1 frame, entrance/exit 0 f, no easing/overshoot/stagger, hold 3-23 f, sync −4…+1 f (median −1), safe area x 50 % / y 71.7 %, reading time ≈ 0.33 s per caption (VO-led). Same all shots.
- C: dominant/secondary/accent (f1530 S2): dark interior ≈ 56 %, fog grey ≈ 33 %, neon accent ≈ 12 %; S3: warm hood/face ≈ 43 %, dark cab ≈ 45 %, sky violet ≈ 25 % (overlap by quantizer); S6: sky/cloud blue-violet ≈ 90 %, red accent < 5 %. Temperature: S1 cool → S2 cool+warm neon → S3 warm → S4 warm-dark → S5 cool (reality) → S6 cool. Tint: blue-violet night. Vibrance low (sat 0.18-0.36). Gradients: hood cream vertical (S3), neon radial glow (S2/S4), sky top-dark vertical (S1/S6). Highlight roll-off soft (bloom on neon and face). Contrast: S6 low (p98−p2 = 0.29), S3 high (0.80).
- S: shape language: round (head, hands, wheel, gauges, sign arc, clouds) vs boxy (car, dash); character line: head 3-4 px dark brown, hat outline ≈ 4-6 px [estimate], hands none; set lines none; stroke taper none; corner radius: hands fully round, car body small radii; silhouette readability: sheriff head reads as white disc on dark (S3c ideal), hands weak (dark on dark); texture: CG smooth, painted bark strokes, rain streaks; no paper/grain/halftone/hatching/stipple.
- CL: aspect 9:16; no grid; margins: captions ≥ 150 px from sides (widest "lighthouse." ≈ 40 % W); thirds: sign on right third (S2/S4a), centred (S4c/S5), left edge (S6); repetition: fence posts, road lines, marquee bulbs; rhythm: wiper sweeps every 2-4 s; white space: S6 sky 70 %; overlap: wiper over face (S3), caption over car (S1, S6); bleed: car crops right edge (S6), wheel crops bottom (S2/S4); look-room: n/a (frontal); head-room S3 ≈ 22 % H to hat top.
- DL: key/fill: S2/S4 warm neon key right + cool fog fill; S3 warm low-front key + cool sky fill; S6 cool ambient + headlight cone; falloff soft; shadow shapes soft (no hard cast shadows in range); contact shadow: car on road S6 (soft dark under wheels); AO: dash/wheel crevices; specular: wheel rim, windshield, car paint; bloom: neon, taillights, face (S3c); vignette: S3c effectively (black surround), none elsewhere; DOF none; haze heavy (S1, S2, S4); parallax: S2/S4 tree vs fog slight; film grain none.
- CM: positions: rear-high follow (S1), driver eye POV (S2, S4, S5), outside windshield frontal MCU (S3), side profile eye-level (S6); lens feel ~35 mm (S1), ~28-35 mm (POV), ~50 mm (S3), long/tele flat (S6); moves: travel (S2), push + crash push (S3), drift + yaw (S4), crash push (S5), locked (S6); roll none; zoom none; speed ramp: S3 push ease-in to 1588, S5 accelerating push into the cut; punch-in: S3 1571-1590, S5 1745-1754.
- MD: keyframe spacing: wiper 7-8 f per stroke, sign ignition 5 f, light ramp 9 f, car bounce 1762-1774 (12 f), hubcap roll 13 f; easing: ease-in-out on wipers/yaw, ease-in on pushes, ease-out on car settle; anticipation none; follow-through: hubcap roll, car pitch; overshoot: car rear lift then settle; squash/stretch none; secondary motion: rain, steam, debris; smear/motion blur none visible; holds: final 8 f; loop: wipers; stagger: none; mask reveal: wiper wipe 3 f; match cut: sign position across wipe; morph/dissolve/whip: none.
- CH: head:body n/a (body cropped); face round, eyes dot (stern: dots + angled flat brows) / O-rings / hypno rings; eye spacing ≈ 1 eye-width (dots) / touching rings (O-eyes); brow flat angled; mouth hidden under handlebar moustache (no viseme, not lip-synced); face-swap cadence: 34 f hold, then 4 swaps in 4 f, then 30 f hold, 10 f droop; blink: 1 slow droop (10 f, not a 1-3 f blink); costume blocks: brown hat + gold aviators + brown shirt; prop scale: air freshener ≈ ¼ head height.
- IA: 3D CG car + dashboard, semi-real 3D tree, 2D drawn head/hat on cards, flat painted cloud shapes (backdrop cards), in-world sign as hero prop, "TIMBER" freshener, gauges; no maps/icons/logos/documents/posters.
- AV: cuts on word onsets (0 f "especially", 0 f "And", +1 "So", +2 "just"); wipe on "when"; sign ignition +2 f after "giant"; O-eyes on "lock" 0 f; impact −1…−3 f before "stump"; silence: ≈ 0.3 s near-silent tail after "stump" [uncertain].
- EXTRA: (a) objects planted for a later transition (wipers ×3 → wipe); (b) a story reveal delivered by a transition, not by a cut or a camera move; (c) set-state swap hidden behind a FG object (tree → stump) — a reusable "magic swap" device (compare prev. range's instant model swap f1105).

---
## THE ENDING (exact)
- Last word: "stump." starts 58.70 s = f1762. Last frame f1783 starts 59.400 s; video ends 59.433 s; audio ends 59.490 s. **Last-word start → last frame = 21 f (0.70 s); → end of stream 0.733 s** (guide rule 19: ≤ 1.2 s ✔). VO energy ends ≈ 59.1 s (RMS), so ≈ 0.3 s of near-silent tail.
- Payoff image on the last word: the car hits the stump at f1759-1761 (debris 1759, hubcap 1761) = 1-3 f before "stump" (f1762); caption "stump." pops f1761. The reveal itself (tree → stump) happens 18 f earlier via the wiper wipe on "when" (f1742-1744), so the joke is seen (stump), then said ("just a stump"), then physically paid off (crash).
- Final image (f1783): locked side profile at night in rain — cruiser nose-up on the stump, hubcap lying on the road left of it, headlight beam lighting the tilted, dead "DON'T HIT THIS TREE" sign, steam rising, red taillight glow; caption "stump." on the car. Held settled for the last 8 f (1776-1783).
- End card / logo / CTA / fade / black: none. The caption stays on to the very last frame.
- Loop relation to frame 1: f1 = bright day (luma 0.543, p98 0.878, sky #b7b7c3, grass #3e582e), the planter character in a teal shirt and cap holding a seed/nut over a dirt hole beside the same kind of fenced straight road, caption "If you" (first word "If" 0.00 s). Last frame = night (luma 0.225, p98 0.703 full-frame), stump + sign at the roadside, caption "stump.". **Not a seamless visual loop** (no shared composition, palette, or camera; hard day/night jump). It is a **narrative/semantic loop**: last word "…just a stump." → first line "If you plant a tree beside an empty road, cars will steer right into it." — on replay the hook re-reads as the answer (plant → tree → stump → plant). Both ends share the roadside set (fence, straight road, verge) and the hole/stump at the same narrative spot. Caption on frame 1 and on the last frame (no caption-free frame at either end).

## Caption event list (range 1441-1783)
Offset = caption-on frame − word frame (word frame = round(t·30)+1); negative = early.
| # | on | off | text | dwell f | VO word t (s) | word frame | offset |
|---|---|---|---|---|---|---|---|
| 1 | 1439* | 1442 | out | 4 | 48.00 | 1441 | −2 |
| 2 | 1443 | 1449 | like a | 7 | 48.10 | 1444 | −1 |
| 3 | 1450 | 1469 | lighthouse. | 20 | 48.30 | 1450 | 0 |
| 4 | 1470 | 1488 | Especially | 19 | 49.10 | 1474 | −4 (spans cut 1474) |
| 5 | 1489 | 1494 | with a | 6 | 49.60 | 1489 | 0 |
| 6 | 1495 | 1507 | giant | 13 | 49.80 | 1495 | 0 |
| 7 | 1508 | 1520 | flashing | 13 | 50.30 | 1510 | −2 |
| 8 | 1521 | 1528 | arrow | 8 | 50.70 | 1522 | −1 |
| 9 | 1529 | 1539 | pointing | 11 | 51.00 | 1531 | −2 |
| 10 | 1540 | 1548 | at it. | 9 | 51.30 | 1540 | 0 |
| 11 | 1549 | 1554 | So | 6 | 51.70 | 1552 | −3 (spans cut 1553) |
| 12 | 1555 | 1566 | every | 12 | 51.80 | 1555 | 0 |
| 13 | 1567 | 1577 | driver's | 11 | 52.20 | 1567 | 0 |
| 14 | 1578 | 1584 | eyes | 7 | 52.70 | 1582 | −4 |
| 15 | 1585 | 1595 | lock | 11 | 52.90 | 1588 | −3 |
| 16 | 1596 | 1608 | onto it | 13 | 53.20 | 1597 | −1 |
| 17 | 1609 | 1612 | and | 4 | 53.60 | 1609 | 0 |
| 18 | 1613 | 1621 | won't | 9 | 53.80 | 1615 | −2 |
| 19 | 1622 | 1637 | let go. | 16 | 54.10 | 1624 | −2 |
| 20 | 1638 | 1640 | And | 3 | 54.60 | 1639 | −1 (spans cut 1639) |
| 21 | 1641 | 1647 | while | 7 | 54.70 | 1642 | −1 |
| 22 | 1648 | 1651 | they | 4 | 54.90 | 1648 | 0 |
| 23 | 1652 | 1665 | stare | 14 | 55.00 | 1651 | +1 |
| 24 | 1666 | 1670 | their | 5 | 55.60 | 1669 | −3 |
| 25 | 1671 | 1679 | hands | 9 | 55.70 | 1672 | −1 |
| 26 | 1680 | 1698 | slowly | 19 | 56.10 | 1684 | −4 |
| 27 | 1699 | 1706 | turn | 8 | 56.60 | 1699 | 0 |
| 28 | 1707 | 1716 | the wheel | 10 | 56.90 | 1708 | −1 |
| 29 | 1717 | 1727 | toward | 11 | 57.20 | 1717 | 0 |
| 30 | 1728 | 1732 | it, | 5 | 57.60 | 1729 | −1 |
| 31 | 1733 | 1741 | even | 9 | 57.80 | 1735 | −2 |
| 32 | 1742 | 1746 | when | 5 | 58.10 | 1744 | −2 |
| 33 | 1747 | 1750 | it's | 4 | 58.20 | 1747 | 0 |
| 34 | 1751 | 1760 | just a | 10 | 58.40 | 1753 | −2 (spans cut 1755) |
| 35 | 1761 | 1783 | stump. | 23 (to last frame) | 58.70 | 1762 | −1 |
*on frame from context sheet f1417-1440. 35 events touch the range, 34 start in it; 34 in 11.43 s = 3.0 captions/s. Dwell 3-23 f, mean ≈ 9.7 f; offsets −4…+1, median −1. Multi-word captions: 7 ("like a", "with a", "at it.", "onto it", "let go.", "the wheel", "just a"). Hard swaps, no gaps, all one line, centred x 50 %, baseline y 1376 (71.7 % H, f1600). Captions span all 4 hard cuts in range (#4, #11, #20, #34) — never cleared at a cut. Caption text differs from the TTS words file: "lighthouse," → "lighthouse.", "especially" → "Especially".

## Visual-change log — totals (range 1441-1783, 343 f)
| class | S1 (33 f in range) | S2 (79) | S3 (86) | S4 (106) | S5 (10) | S6 (29) | total |
|---|---|---|---|---|---|---|---|
| camera-move start/change | 0 | 1 | 3 | 3 | 1 | 0 | 8 |
| character move/pose | 0 | 0 | 0 | 2 (hands) | 0 | 4 (car) | 6 |
| face swap | 0 | 0 | 8 | 0 | 0 | 0 | 8 |
| prop/FX | 1 | 5 | 3 | 3 | 2 | 5 | 19 |
| text pop | 3 | 7 | 9 | 12 | 2 | 1 | 34 |
| longest nothing-but-caption run | 32 f | 37 f | 22 f | 24 f | 0 | 8 f | |
Non-caption events: 41 in 343 f = 3.6 /s (mean gap ≈ 8.4 f). Plus 5 joins. Longest run with nothing but caption (camera still travelling): 37 f (S2 1498-1534); with a locked/near-locked camera: 22 f (S3 1597-1618).

## rea-video agreement
/root/work/out/24_aD73kaL_PtY/VIDEO.md appeared near the end of this work (first two checks: only shots/ and stems/). Read VIDEO.md, video/timeline.md, video/shots/15-19.md (breakdown.json not read). rea-video verdict for the whole file "live action 60 % + 3D 40 %" with "No VLM ran" — wrong for this range (every frame is CG + 2D cards).
| rea-video shot | its frames | boundaries | class call | evidence |
|---|---|---|---|---|
| #15 45.633-49.1 | f1370-1473 | AGREE (in 1370, out = hard cut 1473/1474) | cg_3d 56 % AGREE; its camera label "medium close-up, gimbal/handheld" DISAGREE — high rear follow wide, smooth | diff 1474 = 37.9; sheets f1441-1473 |
| #16 49.1-51.733 | f1474-1552 | AGREE (both hard cuts) | live_action 39 % / real_material true DISAGREE — CG dashboard, leaf-card tree, flat neon sign, CG rain; no photographed material | crop 24_s2.png (f1530) |
| #17 51.733-54.6 | f1553-1638 | AGREE; also agree the 1588-1597 darkening is not a cut (no split there) | cg_3d 60 % AGREE (plus 2D drawn head/hat cards); its OCR "TIMBER" matches the air freshener | 24_fresh.png |
| #18 54.6-58.467 | f1639-1754 | START AGREE; END AGREE with the hard cut 1754/1755; but it MISSES the wiper wipe 1742-1744 (58.033-58.1 s) that splits my S4/S5 (tree → stump) | cg_3d 42 % AGREE | 24_m1.jpg f1741-1746; tiles 58.0-58.2 s |
| #19 58.467-59.433 | f1755-1783 | AGREE (to end of file) | cg_3d 61 % AGREE; camera "moving (gimbal/handheld)" DISAGREE — locked (road/cloud fixed, diffs 1.0-4.6 from rain/car only); overlay "static_graphic" DISAGREE — only the caption + in-world "SHERIFF" livery | diff24.txt 1755-1783; tiles 58.5-59.4 s |
`rea-video tiles` used for the ending (58.0-59.43 s) and the light-ramp/face-swap stretch (52.8-53.3 s, 1-frame steps).

## Auto join candidates (/root/work/joins/24_aD73kaL_PtY.auto.csv) in range
| start_frame,len_f | verdict | evidence |
|---|---|---|
| 1472,4 | CONFIRMED as a join but it is a HARD cut 1473/1474 (not a 4 f blend) | diff 1474 = 37.9, 1475 = 3.9; f1473 is clean old shot (beam brightening only) |
| 1552,2 | CONFIRMED hard cut 1552/1553 | diff 74.1 |
| 1590,10 | REJECTED as a join — in-shot lighting ramp (environment dims, face self-lit) 1588-1597, same camera/character/geometry | luma 0.282→0.177, p98 constant 0.87; windshield frame still faintly visible f1597 (24_m1.jpg) |
| 1638,2 | CONFIRMED hard cut 1638/1639 | diff 34.5 |
| 1754,16 | CONFIRMED as a join but it is a HARD cut 1754/1755; the "16 f blend" is the accelerating crash push 1745-1754 | diff 1755 = 44.2, next 2.7; 1745-1754 diffs 5.5-14.4 rising |
| MISSED | ADDED: foreground wiper wipe 1742-1744 (3 f), tree/lit-sign → stump/dead-sign | no diff spike (6.3-8.9); 24_m1.jpg f1742-1745 show new image on the swept side of the blade |

## Counts summary
- Shots touching range 6 (S1 partial); complete 5: 2.633 s, 2.867 s, 3.533 s, 0.333 s, 0.967 s.
- Joins in range 5: hard 4 (1474, 1553, 1639, 1755), FG wiper wipe 1 (1742, 3 f). Dissolves 0. 4.4 joins / 10 s.
- Cuts on word onsets: 1474 = "especially" 0 f; 1639 = "And" 0 f; 1553 = "So" +1 f; wipe 1742-1744 on "when" (f1744); 1755 = "just" +2 f.
- Face swaps 8 (all in S3, 8 in 86 f = 2.8/s; burst of 4 swaps in 4 f 1587-1590).
- Captions 35 (3.0/s), median offset −1 f, dwell 3-23 f.
- Grade: luma 0.17-0.38 (all night), p2 0.046-0.174, p98 0.41-0.85, sat 0.18-0.36.
- Ending: last word start → last frame 21 f (0.70 s); no end card; final 29 f shot with locked camera, final 8 f settled hold.

## NEW vs master guide
1. **Wiper as a foreground-wipe transition that carries the story reveal** (f1742-1744, 3 f): behind the sweeping blade the lit tree + glowing sign become a bare stump + dead, tilted sign, palette flips warm→cool; sign kept at the same screen spot (bridge). The wiper is planted three times before (S2 1535-1548, S3 1574-1590, S4 1654-1668, every ≈ 2-4 s) so the fourth pass is invisible as an edit. Guide lists FG wipe only for "busy comic montage" (#16).
2. **Face swap hidden under a passing wiper** (f1585-1587 → swap f1587), then 3 more swaps on consecutive frames 1588-1590 (dot eyes → O-eyes on "lock" 0 f → blush → hypno eyes).
3. **Prop-in-the-eyes hypno face**: the sign's red arc+arrow drawn inside the eye rings (f1590-1638) — expression not in the guide's set.
4. **In-shot "world goes dark" light ramp** (f1588-1597, 9 f): environment luma 0.28→0.18, p2 0.11→0.05, face highlights constant (p98 0.87) → isolation spotlight on the hypnotised character; auto detector reads it as a 10 f dissolve. Not in guide.
5. **Zero dissolves again** (4 hard + 1 wipe in 11.4 s; previous range 3 hard + 1 push-through). Guide rule 4 (~85 % dissolves) does not describe this video's second half.
6. **Final shot has a LOCKED camera** for 29 f (0.97 s) with an orthographic-feeling side profile — the camera "stops" for the payoff (allowed by the 1.5 s limit but contrary to "camera never stops" spirit); final 8 f are a settled hold.
7. **Reveal → say → hit ordering at the end**: seen (stump via wipe, f1745) 17 f before "stump" is said, and the crash lands 1-3 f before the word. Guide says "payoff image on the last word" — here the image both precedes (reveal) and lands on (impact) the last word.
8. **Narrative loop, not visual loop**: last word "stump." → first line "If you plant a tree…"; f1 day/planting vs f1783 night/stump, same roadside set. Guide rule 19 says nothing about loops.
9. **In-world signage as the VO's object**: the VO's "giant flashing arrow" is the in-world neon marquee, ignited 2 f after "giant" (f1497 vs f1495); no overlay arrow (agrees with guide rule 16, adds a timing number).
10. **Joke micro-prop**: tree air freshener "TIMBER" hanging in the cruiser (f1553-1638) — pun detail for rewatchers.
11. Captions placed over the steering wheel/gauges in all POV shots (S2, S4, S5 = 195 f) — busy dark background; rule "lower 30 % calm for the caption" broken again; and caption text is not verbatim to the TTS words ("lighthouse," → "lighthouse.", "especially" → "Especially").
12. **Grade far below guide**: every shot luma ≤ 0.38 (guide 0.33-0.56 min only met in S3 pre-dim), final shot p98 0.41 (guide ≥ 0.84), S3 dim p2 0.046 (< 0.05).
13. Character outline thinner than guide: sheriff head edge ≈ 3-4 px @1080 at ≈ 29-31 % W head (guide 6-10 px in MS); 2D face takes a 3D-light gradient (#fed0a4 → #d6ae98).
14. Hands in POV = dark featureless round mittens (≈ 110-130 px) rotating rigidly with the wheel — no bent wrists/fingers (a "stiff" limb treatment Rick accepts when the hand is a silhouette in shadow).
15. Set "drawn" cues in this range are again limited to: flat painted cloud silhouettes (S1, S5, S6), painted bark strokes on the stump/tree (S2, S5), outlined hand-lettered sign typography. Tree foliage is near-photoreal leaf cards (S2-S4). No ink outlines on any set edge in 343 frames.

## Open [uncertain] items
- Whether dashboard brightness steps in S2 (≈ 8-13 f) are the sign "flashing" or render noise.
- Arms in S4: thickness and whether they are tubes or just dark shadow; hand diameter is an estimate from 540 px frames.
- Exact wheel angle (≈ 30-35°) and its start frame (1693 ± 2); yaw start 1696 ± 3.
- Sheriff head width at 1590-1638 (≈ 55 % W) is a sheet estimate; threshold measure failed in the dark ramp.
- Sheriff visible in the S6 side window? only a hat-coloured shape; no face read.
- Audio statements (VO end ≈ 59.1 s, near-silent tail, impact SFX) are rough or picture-only.
- rea-video class calls are VLM-less pixel statistics; my disagreements (#16 live action, camera labels) rest on visual inspection.
