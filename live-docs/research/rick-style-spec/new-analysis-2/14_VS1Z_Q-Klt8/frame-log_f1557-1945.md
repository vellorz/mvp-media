# Frame log v3 — #14 14_VS1Z_Q-Klt8 "The Ancient Jar That Warned an Empire" (35,154,460 views) — frames 1557-1945

- Video: 1080x1920, 30 fps, 1945 f. Range f1557-1945 = 389 frames (t 51.87-64.80 s), runs to the last frame of the video.
- **All 389 frames viewed** on the every-frame sheets; fast passages re-opened as single frames / strips (below).
- Sheets opened, in order: sheet_f1513-1536 (context before), f1537-1560, f1561-1584, f1585-1608, f1609-1632, f1633-1656, f1657-1680, f1681-1704, f1705-1728, f1729-1752, f1753-1776, f1777-1800, f1801-1824, f1825-1848, f1849-1872, f1873-1896, f1897-1920, f1921-1944, f1945-1945 (no sheet after: end of video).
- Single frames / strips opened (all under /root/work/zoom/, prefix 14_f1557_): strip f1457-1466 (shot-1 start, context), f1844-1867 (jar->street dissolve + cut-away), crops f1845-1850 and f1854-1859 (dissolve ends), f1784-1795 (hidden-join check), spider crops f1597-1618 (full-res, two passes, 12 frames each), f1606 4x zoom (design sheet), rod strip f1638-1649, ball strip f1717-1733 (full-res crop with 50 px ticks), dragon-head track f1668-1744 (every 4th f, template-tracked), f1690 full-res dragon crop, ball-drop strip f1806-1841.
- Tools: camA.csv (Tool A camera track) re-segmented with definitions 5/v3.1 (threshold 0.05 % W/f, runs >= 4, gaps <= 2 bridged, four-template ease fit) — script 14_f1557_cam.py / cam2.py; blend-weight fit for dissolves (least squares x = (1-w)A + w B, caption band masked; 3-97 % rule) 14_f1557_blend.py; caption-band change detector (white-pixel XOR); PIL/numpy/scipy pixel sampling at 1080 W; cv2 phase correlation per horizontal band for parallax; quadratic fit for the fall.
- Not read: breakdown.json, the older every-frame log in ../frame-logs/.
- VIDEO.md (/root/work/out/14_VS1Z_Q-Klt8/VIDEO.md + video/timeline.md) now exists and was read for this range: shots #20 48.7-55.4 s (f1462-1663), #21 55.4-58.4 s (f1663-1753), #22 58.4-64.8 s (f1753-1945). **Agreement:** joins at ~f1663/1667 (it places the cut 4 f before my first blended frame f1667) and f1753 (inside my dissolve f1749-1754): agree. **Disagreement:** it misses the jar -> quake-street dissolve f1848-1857 (I count 4 shots, it counts 3), and it labels the shots "live action"/"AI video" — wrong: every frame is 3D CG + 2D painted cards + 2D FX.

## Shot table (shot = clean footage between joins; blended frames belong to the join)

| # | first f | last f | dur f / s | in range | join in | join out | content |
|---|---|---|---|---|---|---|---|
| S1 | 1466 | 1666 | 201 / 6.70 (110 f in range) | partial | dissolve 1458-1465 (context, seen on strip f1457-1466) | match dissolve 1667-1672, 6 f | brass pendulum chamber: top-down orbit, crane down, spider lands, rod kicks, whip tilt up the rod to a ceiling lamp |
| S2 | 1673 | 1748 | 76 / 2.53 | yes | 1667-1672 | dissolve 1749-1754, 6 f | close on one bronze dragon head on the grey jar; ball rolls out and falls into the toad's mouth; tilt down follows ball |
| S3 | 1755 | 1847 | 93 / 3.10 | yes | 1749-1754 | match dissolve 1848-1857, 10 f [+/-1, uncertain] | painted mountain with rockslide -> huge swoop down/back over the valley to the jar wide -> balls drop -> push-in, ground cracks |
| S4 | 1858 | 1945 | 88 / 2.93 | yes (ends video) | 1848-1857 | end of video | ruined street with glowing crack; earth cut-away rises from bottom (in-shot) to a stratified cross-section; slow settle, 12 f still end |

Joins in range: 3 (all dissolves). Mean shot length of complete shots S2-S4: 2.85 s.

---
## S1 (f1466-1666; logged f1557-1666)

**0. Timing.** In range 1557-1666 = 110 f (3.67 s). Join in: dissolve ending f1465 (blend weights 0.06 at f1458 -> 0.91 at f1465). Join out: match dissolve, blended f1667-1672 (weights .099 .246 .438 .630 .802 .922; f1666 .013, f1673 .978), 6 f, linear core with soft shoulders. Bridge: the round wall/ceiling lamp at x 50 % W, y 49 % H (f1666) becomes the dragon's snout tip at x 52 %, y 47 % (f1673). The outgoing whip tilt decelerates into the dissolve (speed 8.8 % W/f at f1655 -> 0.28 at f1665 -> 0.02 at f1666): camera lands, then dissolve.

**1. Camera** (camA, % W per frame; ease by template fit, error in brackets):
| start_f | end_f | type | size | easing (3 step samples) | locked / moving |
|---|---|---|---|---|---|
| (<1550)-1569 | | orbit seen top-down = screen roll | rot -1.80 deg/f at f1550 -> -0.81 (f1557) -> -0.18 (f1563) -> 0.00 (f1569); -3.5 deg in range; scale x1.078 | ease-out (0.066) | pendulum shaft locked at frame centre, ring floor rotates around it |
| 1570 | 1571 | near-hold 2 f (0.01) | | | |
| 1572 | 1602 | crane down beside the pendulum (tilt) | tilt 21.4 % W, scale 1.093, rot -5.4 deg | ease-in-out (0.024); speed 0.08 / 1.46 / 0.23, peak 2.30 at f1592 | pendulum bob held centre-left, rods and floor rise past |
| 1603 | 1606 | near-hold (0.04-0.08) | | | spider has just landed (f1598) |
| 1607 | 1640 | orbit/truck around the pendulum (pan) | pan -14.7 % W, tilt 8.3, scale 1.033 | linear (0.067); 0.34 / 0.86 / 0.28, peak 1.09 at f1628 | **object-follow**: pendulum bob + spider held left-centre (lower band moves 25 px in 34 f), wall BG slides 163 px (phase correlation, top band) |
| 1641 | 1643 | near-hold 3 f (0.07/0.01/0.05) | | | rod crank kicks here |
| 1644 | 1665 | whip tilt up the rod to the ceiling lamp | tilt 73 % W, pan -42 % W, scale 1.75 (tracker inliers fall to 19-50: size [uncertain]) | ease-in-out (0.041); 0.21 / 8.79 / 0.28, peak 8.79 at f1655 | rod followed upward, then lamp centred and locked for the dissolve |
Hold frames (speed < 0.05) in range: 6 of 110 (hold share 0.055, longest 2 f). Parallax: the pendulum is tracked so FG ~ static; BG wall travel 163 px vs bob 25 px in f1607-1640 — inverted ratio caused by the follow, not a true FG:BG ratio: parallax_ratio n/a. Depth layers 3 (pendulum + rods FG, rail rings MG, tiled tower wall BG). Lens: wide (~24 mm feel), extreme top-down at start, then low angle looking up. DOF: mild softness on near rod sleeves (f1585-1590); haze: dust motes in god-ray cones.

**2. Character design — spider** (first seen f1598; measured f1606, crop x 215-415, y 610-770, 4x zoom file 14_f1557_spider1606.jpg)
- Flat 2D card, no outline (silhouette is the fill). Head: circle, fill width H = 47 px (4.4 % W); head aspect ~0.93; fill #4a2725.
- Eyes: two touching white ovals (#fff8f9), each ~19 px = 40 % H tall, centre spacing 18 px = 38 % H, sit in upper half of head; black dot pupils ~5 px (11 % H), thin dark rim; no brows, no nose, no mouth, no ears, no neck.
- Body (abdomen): oval below head, 66 px wide = 1.40 H, ~59 px tall = 1.26 H, fill #4c2625; widest in the middle, round bottom.
- Legs: 4 per side, fanned, **curved noodle** class, each ~9 px thick (19 % H), ~60 px long (1.3 H), rounded ends, separated by 1-2 px lighter strokes (#83685f-ish) instead of outline; fill #47261d. Span tip to tip 164 px = 3.5 H. No feet, no hands, no fingers.
- Total height 103 px = 2.2 H. Shading: flat single colour; no cel band, no rim, no AO; no cast shadow visible on the brass [uncertain]; does not take the warm scene tint (stays near-neutral dark brown); no DOF blur. Sits as a camera-facing card pinned to the pendulum surface; moves with the camera follow. White thread 1-2 px from above (visible f1598-1616).
- Costume cue: none (an animal prop-character).

**3. Action table**
| char | class | start_f | end_f | antic | travel | over | settle | type | parts | notes |
|---|---|---|---|---|---|---|---|---|---|---|
| spider | other: pop-in on thread | 1598 | 1598 | 0 | 0 | 0 | 0 | snap | whole card | absent f1597, landed and complete f1598 (no descent shown, no scale pop) |
| spider | other: idle leg wiggle | 1598 | 1614 | 0 | 17 | 0 | 0 | redraw | legs only; head, eyes, body rigid | leg drawings differ f1598 / 1600 / 1606 / 1612; template match 0.82-0.93 between frames; cadence [uncertain] |
| spider | other: yanked up and out | 1615 | 1617 | 0 | 3 | 0 | 0 | tween (accelerating) | whole card; legs splay downward at f1615 (secondary, 0-1 f lag) | centre y 654 (f1614) -> 601 -> 448 -> ~170 (f1617), gone f1618: steps 53, 153, ~280 px/f (ease-in) |
Joint angles / squash / smear: n/a (no joints), none, faint motion softness at f1617 [uncertain]. Holds: no body hold of 6+ f is clean (legs change every few frames) — none logged.

**4. Face log.** spider: one expression (wide round eyes), f1598-1617; no swap, no blink, no mouth; pupils may shift a few px [uncertain]. No lip-sync (narrator only).

**5. Asset physics**
- Rod crank at the rod foot: rigid rotate f1641-1644, kink from straight to ~30-35 deg in 3-4 f (~10 deg/f), snap, then holds bent f1644-1649; no overshoot, no blur (strip 14_f1557_rod.jpg).
- Pendulum "swing" (f1622-1640, VO "swung into a rod"): the camera follows the bob, so bob motion relative to the set cannot be separated from the camera [uncertain].
- Dust motes in the lamp beams: float, continuous, f1557-1666.
**6. Graphic style.** True 3D set: cylindrical tower chamber, tiled stone wall with dark joint lines 2-5 px #4a3c3c-#463838 (f1660 scans y 300/500/700), riveted rail rings, brass pendulum and rods with yellow sleeves. Glossy brass with painted-looking flat oval specular blobs (#fbea9a-ish). Lighting: warm wall lamps with strong bloom and volumetric god-ray cones; cool blue-violet shadows. Palette f1600 (k-means): #4b4145 41 %, #8b6d55 31 %, #d99c57 20 %, #f2cb87 6 %, #fdf6e7 1 %; luma 0.448, p2 0.103, p98 0.901, sat 0.364. Set patches (def. 11, f1611) Laplacian variance 3-3485, Canny 0-6.5 % (patches on flat wall read 3-14; on props 495-3485). Props ~12 (pendulum, 8 rods, crank, lamps, rails). No in-world lettering. FX: 3D volumetrics only. Vignette: none measured.
**7. Captions.** see global table (f1557-1665: "dragon," … "The rod").
**8. Picture events.** f1598 spider lands; f1615 yank up; f1641 crank kick; f1647-1665 whip tilt (peak f1655).
**9. Visual-change log.** camera start/change: 1572, 1607, 1644 (+ roll ends 1569); character pose: 1598, ~1600-1612 leg redraws, 1615; prop/FX: 1641; text: 9 swaps. Longest caption-only run: 0 (camera never still > 3 f).
**Vocabulary (one line each).** T/LM: see captions. C: warm brass vs blue-violet stone, complementary. S: 3D forms, set ink lines 2-5 px in surface dark colour; spider flat, no outline. CL: centred pendulum axis, radial symmetry top-down. DL: bloom + god rays, specular blobs. CM: orbit -> crane -> follow-orbit -> whip tilt (4 beats in one take). MD: snap pop-in, accelerating exit. CH: spider H 47 px. IA: 3D CG set + 2D card animal. AV: whip tilt lands on "rod" (VO "rod," 55.24 s = f1658; tilt peak f1655, -3 f).

---
## S2 (f1673-1748)
**0. Timing.** 76 f / 2.53 s. In: match dissolve 1667-1672 (lamp -> snout). Out: dissolve f1749-1754, 6 f (weights .080 .249 .413 .613 .801 .913; f1755 .983), clean-fit residual 5-10 (good fit: incoming mountain card static, outgoing nearly static). Bridge: grey jar column centre -> grey-violet mountain peak centre (weak) [uncertain].
**1. Camera.** f1673-1687 drift/slow pull-out (scale 0.978, linear, 0.09-0.18 % W/f). f1688-1746 tilt down + pull-out: tilt -53.4 % W, scale 0.601, ease-in-out (0.063), speed 0.24 / 1.70 / 0.05, peak 1.74 at f1713; follows the ball from the dragon mouth to the toad's mouth (ball held ~x 50 %, drifting down screen as it falls faster than the tilt). Hold frames 2 of 76 (0.026), longest 2. Parallax (tilt, f1690-1740, phase correlation): top band (dragon/jar) 223 px vs bottom band (toad FG, grass) 585 px vertical -> FG:BG ~2.6 [uncertain: different depths, rough]. Depth layers 4: blurred toad FG, jar + dragon MG, distant toads, painted sunset valley BG (soft). Lens ~35 mm; camera at dragon height looking slightly down.
**2. Characters.** none new (dragons and toads are statues/props).
**3. Actions / holds.** none (no character).
**4. Faces.** none.
**5. Assets.** Bronze ball (diameter ~115 px = 10.7 % W): f1717-1718 visible inside the mouth, f1719-1722 rolls out over the lower lip (screen y 688 -> 708, slow), free fall f1722-1730, lands in toad mouth f1731, sinks/settles f1731-1734, 0 bounces, no squash, no blur, on ones. Fall samples (frame, screen y px @1080): (1721,697) (1722,708) (1723,737) (1724,775) (1725,824) (1726,890) (1727,962) (1728,1049) (1729,1159) (1730,1275). Quadratic fit: screen g = 11,645 px/s^2 = 6.07 H/s^2 (R^2 0.9998); corrected for the camera tilt (camA ty) g = 11,175 px/s^2 = **5.82 screen H/s^2 (R^2 0.9999)**; linear fit R^2 0.94-0.96 -> accelerating. Dragon jaw: open in every visible frame from f1667; the "snapped open" action is not shown [picture]. Bokeh/sparkle dots drift in the sunlit air.
**6. Graphic style.** 3D bronze dragon heads with scale texture and a **dark toon outline 5-7 px** (#371307-#3f1904, scans at f1690 y 400/600), glossy highlights; grey jar #987163 smooth; toads matte purple-grey; BG painted sunset valley with sun bloom, soft (DOF). Palette f1700: #987163 61 %, #503c25 13 %, #d49d66 13 %, #a26c2c 6 %, #fbe2b7 5 %; luma 0.494, p2 0.122, p98 0.919, sat 0.366.
**7-9.** Captions "the" … "dropped." (see table). Picture events: f1719 roll-out, f1731 landing. Changes: camera 1688; prop 1719, 1722, 1731. Longest caption-only run: 0.
**Vocabulary.** C warm gold on mauve, sunset backlight; S toon outline on 3D props; CL dragon upper third, toad bottom centre, ball path as vertical leading line; DL backlit sun bloom, DOF on BG and FG; CM follow-tilt; MD accelerating fall, no bounce; IA 3D CG; AV ball lands f1731 on "dropped." (VO 57.56 s = f1728, +3 f).

---
## S3 (f1755-1847)
**0. Timing.** 93 f / 3.10 s. In: dissolve 1749-1754. Out: match dissolve f1848-1857 (10 f; first blended f1848: rubble and houses faint over the jar base; last f1857: jar dome faint; f1858 clean) — both shots moving and dusty, so the blend fit is poor (residual 22-30) and the ends are by eye on crops f1845-1850 / f1854-1859: [+/-1 f, uncertain]. Bridge: crack lines across the grass at bottom centre (f1841-1847) -> glowing zig-zag crack in the cobbles at the same screen area.
No hidden join f1777-1811: strip f1784-1795 shows one continuous move (camA inliers stay 52-600).
**1. Camera.**
| start_f | end_f | type | size | easing | notes |
|---|---|---|---|---|---|
| 1755 | 1775 | drift / slow pull-out | scale 0.962 | linear (0.095), 0.10-0.12 | mountain card static, rockslide starts f1769 |
| 1776 | 1811 | crane down + pull back + truck: mountain -> valley -> jar wide | pan -157 % W, tilt -127 % W, scale 0.197 (tracker, parallax-contaminated: [uncertain]) | speed 0.22 (f1776) / 9.45 (f1794) / 0.02 (f1811), peak **12.44 % W/f at f1788**: rises in 12 f, decays in 23 f -> asymmetric ease-in-out (template fit picks ease-out, err 0.121) | jar enters from right f1791; arrives f1810 on "All" (VO 60.28 s = f1809) |
| 1812 | 1813 | hold 2 f | | | |
| 1814 | 1832 | push-in + tilt | scale 1.76, tilt -21 % W | ease-in-out (0.018), 0.39 / 2.89 / 0.51, peak 3.09 at f1825 | on "eight"; balls fall during it |
| 1833 | 1847 | push-in + tilt continuing into the dissolve | scale 1.076, tilt -10.3 % W | speeding up 0.37 -> 1.03 (ease-in) | outgoing move ease-in into the join (guide b rule 1 confirmed) |
Hold frames 4 of 93 (0.043). Parallax in the swoop (phase correlation, f1780-1800): sky/mountain band ~1,210 px, field band ~1,300 px, near band ~1,740 px -> near:far ~1.4 [uncertain: motions exceed the band, correlation may wrap]. Depth layers 4+ (far mountains card, painted valley/village/castle, jar + dragons + toads, blurred FG grass/flowers/props). Lens: wide.
**2-4.** No characters.
**5. Assets.** Rockslide dust cloud on the peak: particle burst f1769-1790 (exits frame), grows ease-out, painted soft puffs with a white top, small rocks visible f1779-1786. First ball (centre-left dragon) drops f1809 -> lands ~f1817 [+/-2]. Further balls from several dragons, staggered, f1825-1836 (several in the air at once) [count uncertain]. Ground: dust puffs at the toad bases from f1838, dark crack lines snake across the grass f1841-1847 (blurred FG).
**6. Graphic style.** Mountain = flat painted card: lavender #a47d8c face, peach sky #f8b184, thin yellow rim line on ridges, painted stroke texture; f1765 luma 0.688, **p2 0.513** (no darks at all), p98 0.832, sat 0.398; Laplacian on the card 0-119 (very flat). Valley: patchwork fields, lollipop trees with dark outlines, white village, castle; f1801 palette #947753 30 %, #585138 29 %, #dba375 18 %, #f6c597 15 %, #fef4ce 5 %; luma 0.55, p2 0.192, p98 0.975, sat 0.419; set patches Laplacian 73-10,051 (busy). Sun bloom + lens flare on the left dragon f1822-1850. Props in wide: jar, 8 dragons, 8 toads, tree, swing ropes, crate, basket, lantern, banners, hay rolls (~25).
**7-9.** Captions "One" … "biggest". Events f1769, f1778 (swoop), f1809/1817, f1826-1836, f1838. Changes: camera 1776, 1814, 1833; FX 1769, 1809, 1825, 1838, 1841.
**Vocabulary.** C sunset peach/lavender -> green/gold valley (palette shift inside the take); S painted card with rim line; CL centre jar symmetric; DL heavy haze on far layer, sun bloom; CM 37 f swoop, push-in on the count word; MD staggered drops; IA painted cards + 3D jar; AV swoop arrives on "All", push peaks on "eight".

---
## S4 (f1858-1945, end)
**0. Timing.** 88 f / 2.93 s, ends the video. In: match dissolve 1848-1857. Out: end of video; f1945 = 64.80 s, last word "them." at 64.56 s (f1938): video ends **0.24 s** after the last word starts.
**In-shot cut-away (not a join):** f1858-1865 the cobbles are replaced from the bottom edge by an earth cross-section panel whose straight top edge rises from ~100 % H (f1857) to ~45 % H (f1865) while the houses and sky stay put (camA tilt only 0.75-0.9 % W/f): a section "wipe" inside the shot; the crack continues from the street into the strata (bridge). Edge steps per frame are irregular (13, 5, 14, 8, 3.5, 2.5, 7, 2 % H) [uncertain, read from strip]. Same event the guide lists as in-shot move transition f1857-1866.
**1. Camera.** f1858-1933 tilt + slow pull-out: tilt -34.9 % W, scale 0.80, ease-out (0.022), speed 0.81 / 0.45 / 0.05, peak 0.95 at f1867. **f1934-1945 still (12 f)**, hold share 0.205 (18 still frames), longest hold 18 f counting the sub-threshold tail f1928-1945 [by definition: still = < 0.05]. Depth layers 3 (sky + smoke, town strip, cross-section). Parallax: n/a (no pan).
**2-4.** No characters.
**5. Assets.** Cut-away panel rigid translate f1858-1865 (ease-out [uncertain]). Glowing fault crack: zig-zag white-orange core with bloom, shimmering loop through f1945 (frame diff in the crack box 0.1-1.2 per frame with the camera still) — loop length not resolvable in 12 still frames [uncertain]. Dust/smoke columns rise slowly over the town (top-band diff 0.15-0.46/f). Small debris pieces fall from the town edge [uncertain].
**6. Graphic style.** Illustrated cross-section, flat painted bands with drawn pebble stipple and thin dark crack lines: peach #e6a190, red #c2665c, teal, violet #705176, deep plum #461b4c; buried purple magma pool, a red buried creature/fossil shape, a well shaft, cellar arches; half-timbered houses with dark outlines and rubble. f1910 palette #e6a190 33 %, #461b4c 23 %, #c2665c 15 %, #705176 15 %, #fcdbb8 12 %; luma 0.522, p2 0.131, p98 0.955, sat 0.431. Patches Laplacian 1 (sky) to 8,495 (strata stipple), Canny up to 24 %. FX: 2D glow line with bloom; pink haze over the top.
**7-9.** Captions "earthquake" (on 1851, spans the join) … "them.". Events f1858 reveal; crack glow; end f1945. Changes: camera 1858 (settles 1933); FX 1858-1865. Longest run with only the caption changing: none — even the still end f1934-1945 has crack shimmer and smoke.
**Vocabulary.** C hot pink/plum/orange (warning, saturated payoff); S flat bands + stipple; CL horizontal layered bands, crack as vertical axis at x ~45 %; DL glow/bloom on crack, haze; CM tilt down into the ground, settle; MD reveal wipe; IA diagram-like cutaway, facts as picture; AV reveal on "the Empire", end on "them.".

---
## Captions (all events in range; hard swaps, no pop/scale/fade; screen-locked across joins)
| on | off | text | dwell f | VO word s | offset f |
|---|---|---|---|---|---|
| 1557 | 1571 | dragon, | 15 | 51.84 | +1 |
| 1572 | 1589 | the slightest | 18 | 52.40 | -1 |
| 1590 | 1601 | nudge | 12 | 52.96 | 0 |
| 1602 | 1609 | and the | 8 | 53.44 | -2 |
| 1610 | 1622 | pendulum | 13 | 53.60 | +1 |
| 1623 | 1633 | swung | 11 | 54.08 | 0 |
| 1634 | 1640 | into | 7 | 54.44 | 0 |
| 1641 | 1654 | a rod. | 14 | 54.64 | +1 |
| 1655 | 1665 | The rod | 11 | 55.12 | 0 |
| 1666 | 1677 | snapped | 12 | 55.52 | -1 |
| 1678 | 1680 | the | 3 | 55.88 | +1 |
| 1681 | 1692 | dragons | 12 | 55.96 | +1 |
| 1693 | 1700 | jaw | 8 | 56.40 | 0 |
| 1701 | 1710 | open | 10 | 56.64 | +1 |
| 1711 | 1719 | and the | 9 | 57.08 | -2 |
| 1720 | 1728 | ball | 9 | 57.28 | +1 |
| 1729 | 1744 | dropped. | 16 | 57.56 | +1 |
| 1745 | 1755 | One | 11 | 58.20 | -2 |
| 1756 | 1763 | ball | 8 | 58.48 | +1 |
| 1764 | 1769 | meant | 6 | 58.76 | 0 |
| 1770 | 1782 | a nudge | 13 | 58.96 | 0 |
| 1783 | 1787 | from | 5 | 59.40 | 0 |
| 1788 | 1794 | far | 7 | 59.56 | 0 |
| 1795 | 1807 | away. | 13 | 59.80 | 0 |
| 1808 | 1817 | All | 10 | 60.28 | -1 |
| 1818 | 1827 | eight | 10 | 60.68 | -3 |
| 1828 | 1833 | meant | 6 | 60.92 | -1 |
| 1834 | 1836 | the | 3 | 61.12 | -1 |
| 1837 | 1850 | biggest | 14 | 61.24 | -1 |
| 1851 | 1863 | earthquake | 13 | 61.68 | 0 |
| 1864 | 1881 | the Empire | 18 | 62.12 | -1 |
| 1882 | 1886 | had | 5 | 62.68 | +1 |
| 1887 | 1896 | ever | 10 | 62.92 | -2 |
| 1897 | 1908 | seen | 12 | 63.20 | 0 |
| 1909 | 1913 | was | 5 | 63.56 | +1 |
| 1914 | 1924 | right | 11 | 63.84 | -2 |
| 1925 | 1937 | underneath | 13 | 64.12 | 0 |
| 1938 | 1945 | them. | 8 (to end) | 64.56 | 0 |
38 events; on-frames read from the sheets, 29 of the 37 swaps also flagged by the caption-band detector (the other 8 are swaps between words of similar width; confirmed on the sheets). Dwell mean 10.3 f, median 11, range 3-18. Offset (caption on minus VO word frame, positive = late) mean -0.24 f, range -3…+1. No gaps between captions. 1-2 words each; caption text "dragons" for spoken "dragon's" (apostrophe dropped). Measures (1080 W): "ball" f1760 ascender top y 1323, baseline y 1376 = **71.7 % H**, ascender height 54 px; white #FFFFFF fill, black stroke ~5 px with shadow offset to the lower right (dark bbox +5 px left, +8 px right); centred at x 50.0 % ("dropped." 30.3 % W wide; "underneath" 39.4 %). In-world text: none in range.

## Counts summary
Frames viewed 389/389. Shots touched 4 (3 complete). Joins 3 (dissolve 6 f, dissolve 6 f, match dissolve 10 f); auto 1663 rejected, auto 1668 confirmed (as 1667, len 6 not 8), auto 1746 confirmed (as 1749, len 6 not 16), 1848 added. Camera moves 11 (by beat). Characters 1 (spider). Actions 3. Holds 0. Face swaps 0, blinks 0, lip-sync 0. Assets 10. Caption events 38. Picture-sound events 14. Visual-change classes: camera start/change 13 (1569 end, 1572, 1607, 1644, 1688, 1776, 1814, 1833, 1858, settle 1933 + the 3 dissolves), character pose 3 (+ leg redraws), face 0, prop/FX 13 (1598 thread, 1641, 1719, 1722, 1731, 1769, 1809, 1817, 1825, 1838, 1841, 1858, crack glow), text 38. Camera-still frames in range: 30 of 389 (7.7 %).

## NEW vs master guide (with evidence)
1. **Shot 3 is a single 93 f take with a 37 f swoop (f1776-1811) whose peak speed is 12.4 % W/f** and which ends exactly on the next count word "All" (f1809) — then a second push (f1814-1832) peaks on "eight" (f1825 vs VO f1822). Guide b "takes, not cuts" confirmed; peak speeds of this size are not in the guide.
2. **Whip tilt inside a take**: f1644-1665, peak 8.8 % W/f at f1655 (3 f before "rod"), ease-in-out, lands still 1 f before the dissolve. Guide "Never: whip pans as a default" — here it is one eased whip used as a bridge into a dissolve, not a whip transition.
3. **Spider = 2D flat creature with NO outline** (f1598-1617): silhouette fill #4a2725, white oval eyes 40 % H, curved-noodle legs. Guide c says characters have a 6-10 px dark outline; this small creature has none.
4. **3D props here carry a dark toon outline 5-7 px** (#371307 on bronze dragon, f1690) — matches guide c "6 px toon outline (#14 f1561-1945)" (confirmed, measured 5-7 px).
5. **Ball fall physics**: accelerating, g = 5.8 screen heights/s^2 (camera-corrected, R^2 0.9999), no bounce, no squash, lands and sinks over 3 f (f1731-1734). Not in the guide.
6. **Entrances/exits of creatures are snaps and accelerations, not tweens with anticipation**: spider pop-in 1 f (f1598), exit 3 f accelerating 53/153/~280 px/f (f1615-1617). Guide c "anticipation 3 f -> travel 8 f -> settle 1 f" does not apply to this exit.
7. **Painted mountain card with p2 = 0.513** (f1765): no darks at all in that shot; guide e/m.4 lists p2 0.05-0.19. A hazy flat card is allowed far outside the lifted-black band.
8. **In-shot section wipe** f1858-1865: the ground plane is replaced from the bottom edge by a cut-away cross-section with a straight top edge while sky and town stay — a "reveal wipe" that the closed join list has no name for (logged as in-shot, not a join).
9. **Ending**: video ends 0.24 s after the last word starts (f1938 -> f1945), the final 12 f have a still camera but FX keep moving (guide a19 ≤ 1.2 s confirmed; guide a7 "no static hold > 1.5 s" confirmed).
10. Dissolve lengths here 6, 6, 10 f (guide 4-14 f, #14 median 7: confirmed). Bridges: lamp -> snout (round->round, position within 2 % W) and crack -> crack (line->line) — 2 of 3 matched.
11. Caption timing: mean offset -0.24 f, range -3…+1, dwell mean 10.3 f — inside guide d (−3…+4 f; mean 9.4-12.4 f). Baseline 71.7 % H confirmed.
12. VIDEO.md disagreement: it misses the f1848-1857 dissolve and calls the footage live action.

## CLONE SPEC (most codable parameters from this range)
1. dissolve_len = 6 f (2 of 3), 10 f for a dusty/hazy match dissolve; weights .10 .25 .44 .63 .80 .92 (f1667-1672).
2. bridge_position_error <= 2 % W (lamp x 50 / y 49 -> snout x 52 / y 47, f1666/f1673).
3. outgoing move into a dissolve: either decelerate to < 0.05 % W/f 1 f before the first blend (f1666) or accelerate into it (0.37 -> 1.03 % W/f, f1833-1847).
4. swoop_peak_speed = 12.4 % W/f, rise 12 f / fall 23 f, total 36 f, arrival on the count word ±1 f (f1776-1811, "All" f1809).
5. whip_tilt: 22 f, peak 8.8 % W/f at mid (f1655), ease-in-out, lands 3 f before the noun ("rod").
6. push-in on a count word: 19 f, scale 1.76, ease-in-out, peak 3 f after the word (f1814-1832, "eight").
7. camera hold share per shot = 0.03-0.06 (S1-S3), 0.21 in the final shot; final still = 12 f.
8. falling object: g = 5.8 screen H/s^2, roll-out 3-4 f before the drop, 0 bounces, settle 3 f (f1719-1734).
9. creature card: no outline, head H = 4.4 % W, eyes 40 % H white ovals 38 % H apart, 8 curved-noodle legs 19 % H thick, total 2.2 H (f1606).
10. creature exit: 3 f accelerating yank (1:3:5 step ratio), gone on 4th frame (f1615-1618).
11. 3D prop toon outline = 5-7 px #371307-ish on bronze (f1690); set joint lines 2-5 px in the surface's own dark (#4a3c3c, f1660).
12. far painted card grade: luma 0.69, p2 0.51, p98 0.83 (f1765); wide valley luma 0.55, p98 0.975 (f1801).
13. captions: 1-2 words, dwell 10.3 f mean (3-18), on at VO -0.24 f mean, baseline 71.7 % H, ascender 54 px.
14. end: last word start -> last frame = 7 f (0.24 s), FX keep moving through the final still.
15. section-wipe reveal: straight edge rises 55 % H in 8 f from the bottom while the horizon stays (f1858-1865) [uncertain step profile].

## Open [uncertain] items
- Exact first/last blended frame of the f1848-1857 dissolve (±1 f) — both shots move through dust.
- Camera sizes for the whip tilt (f1644-1665) and the swoop (f1776-1811): tracker inliers drop to 19-60 and strong parallax; types are sure, sizes are not.
- Parallax ratios (S2 2.6, S3 ~1.4) are rough band correlations, not definition-6 clusters.
- Spider leg-wiggle cadence; spider shadow; pupil shifts.
- Pendulum motion relative to the set during "swung".
- Count and timing of the second wave of ball drops (f1825-1836); first ball landing f1817 ±2.
- Crack-glow loop length (only 12 still frames).
- Section-wipe edge profile per frame.
