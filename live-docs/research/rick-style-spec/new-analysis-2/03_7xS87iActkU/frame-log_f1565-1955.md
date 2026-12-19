# Frame log v3: #03 7xS87iActkU "Why Perfect Railroads Don't Work" (30,365,777 views), frames 1565-1955

- Video: 1080x1920, 30 fps, 1955 f. Range f1565-f1955 = 391 frames (t 52.13 s to 65.13 s, video end). Frame n = (n-1)/30 s.
- **All 391 frames viewed** (every frame on the every-frame contact sheets below, plus single-frame strips at 1080 source for every fast-motion stretch).
- Sheets opened, in order: sheet_f1537-1560 (context before), sheet_f1561-1584, f1585-1608, f1609-1632, f1633-1656, f1657-1680, f1681-1704, f1705-1728, f1729-1752, f1753-1776, f1777-1800, f1801-1824, f1825-1848, f1849-1872, f1873-1896, f1897-1920, f1921-1944, f1945-1955 (last sheet of the video; no sheet exists after it).
- Single-frame strips opened (made from frames-1080, in /root/work/zoom/): 03_s1626 (f1626-1641), 03_s1776 (f1776-1791), 03_s1883 (f1883-1898), 03_s1926 (f1926-1945), 03_s1933 (f1933-1938 at 360 px), 03_s1733 (f1733-1748), 03_fC1a (C1 face/body f1594-1625), 03_sp1 (spikes f1576-1599), 03_sp2 (spark trail f1612-1619), 03_c2walk (C2 f1638-1669). Full-res crops: 03_c1666, 03_c1666legs, 03_c1625, 03_c1955, 03_c1955h.
- Tools: python3 + OpenCV 4.14 / PIL. (a) own camera track `/root/work/zoom/03_cam_1560_1955.csv` (Shi-Tomasi + pyramidal LK + RANSAC estimateAffinePartial2D on 540x960 frames, caption band 65.5-74.5 % H masked; speed_f and move rule of definitions s.5); (b) dissolve weights by least-squares blend fit on whole frames and on clean sky / floor patches (3-97 % rule); (c) caption-band white-pixel change detector; (d) pixel scans (getpixel / row and column runs, L<80 = ink, L>215 = head fill) on frames-1080; (e) OpenCV k-means 5-colour palette, luma/p2/p98/sat, Laplacian variance on the fixed 3x3 patch grid; (f) quadratic fit for the fall-follow tilt.
- Not available: /root/work/03_7xS87iActkU/camA.csv (missing; replaced by my own track (a)); /root/work/out/03_7xS87iActkU/VIDEO.md (does not exist, so no shot-boundary comparison possible). breakdown.json not read.
- Narration words: transcripts/txt/03_7xS87iActkU.words.tsv. The word list ends at "onto" 64.56 s; the last caption "it." (f1944) has no word time [uncertain].

## Shot table (boundary = midpoint of the verified join; dissolve frames listed separately)

| shot | frames in range | dur | complete | content | join in | join out |
|---|---|---|---|---|---|---|
| S1 | (starts before range, auto join f1439) -1634 | in range f1565-1634 = 70 f / 2.33 s | no | dolly along pink-railed pier track; top-hat sunbather C1 under parasol; spikes pop, hat pops | before range | J1 dissolve f1630-1639 |
| S2 | 1635-1782 | 148 f / 4.93 s | yes | track worker C2 on gravel by rail; crane down to heating rail; swoop back out to C2 by the track | J1 | J2 dissolve f1777-1788 |
| S3 | 1783-1890 | 108 f / 3.60 s | yes | arch bridge over canyon at golden hour; orbit to head-on over track; train comes; rails snake; train derails | J2 | J3 dissolve f1887-1894 |
| S4 | 1891-1934 | 44 f / 1.47 s | yes | side view: train hangs off bridge and falls, camera tilts down following; explosion rises from bottom | J3 | J4 dissolve under fireball f1933-1936 [uncertain] |
| S5 | 1935-1955 | 21 f / 0.70 s (video ends) | no (video end) | fireball pull-out reveals C3 (bald, mustard coat) + C2 on a railed viewing deck, bowler hat blown off | J4 | video end |

Joins (closed list, definitions s.7):
| join | first blend f | last blend f | len f | type | bridge object | auto candidate |
|---|---|---|---|---|---|---|
| J1 | 1630 | 1639 | 10 | match dissolve | C1 round white head (x 0.53 W, y 0.36 H at f1629) -> C2 round white head at the same spot (f1640 head x 0.48 W, y 0.32 H), round->round | confirmed (auto 1628 / 12 f; mine 1630 / 10 f by sky-patch weight .055 at 1630, .949 at 1639; whole-frame fit 0.03 at 1629) |
| J2 | 1777 | 1788 | 12 | dissolve (with palette shift: blue noon -> golden hour) | none clear: rail line diagonal -> bridge arch diagonal at similar angle [uncertain] | confirmed (auto 1779 / 8 f; mine 1777-1788 by sky patch .047 -> .949) |
| J3 | 1887 | 1894 | 8 | dissolve | train at frame centre-top -> train on bridge at similar spot (x 0.5-0.75 W, y 0.30-0.37 H) | confirmed (auto 1888 / 8; mine 1887-1894 floor patch .069 -> .93) |
| J4 | 1933 | 1936 | ~4 | hidden cut (dissolve under a full-frame fireball) [uncertain] | fireball fills >90 % of frame f1931-1937 | ADDED (missed by auto). Evidence: f1933-1934 still show S4's golden bridge rail and smoke trail at top; f1935-1937 show a new straight bridge deck line descending (y 0.23->0.33 H) and spark shower; f1939+ a different viewpoint (railed deck, characters) |

No auto candidate in range was rejected. f1739/1740 (camera estimate jump: scale 0.878, ty 10 % W in one frame) was checked frame by frame: continuous swoop, not a join (estimate broken by C2 filling the frame).

---------------------------------------------------------------

## S1 (in range f1565-1634)

### 0. Shot timing
First frame in range 1565 (shot started before range, auto join f1439; [uncertain] true start). Last frame 1634 (midpoint of J1). Out: J1 match dissolve f1630-1639, 10 f, head->head.

### 1. Camera and tracking
| start_f | end_f | type | size | easing | evidence |
|---|---|---|---|---|---|
| <1565 | 1625 | truck-in / dolly forward along the track, compound with pan left and tilt up (camera drifts from low over the sleepers to C1 at eye level) | similarity scale product 1565-1630 = 3.65; tx sum -46 % W, ty sum +21.6 % W (parallax-dominated, near sleepers weigh most) [uncertain size] | ease-out: speed_f 1.85 (f1566), 2.33 (f1600, scale peak 1.044/f at f1600), 0.83 (f1615), 0.07 (f1627) | own track rows 1565-1630 |
| 1626 | 1634 | near-hold (speed < 0.10) | scale 1.001/f | - | track |
Moving 61 of 65 clean frames (1565-1629); still 4 (1626-1629). Not a tracking shot: the camera arrives on C1 and parks him at x 0.5 W, y 0.35 H (f1612). Locked: horizon line stays at y 0.30-0.35 H; moving: sleepers stream down-left.
Parallax (f1565-1575, LK median flow per band, px/f at 1080): near track band (y 0.81-0.99 H) 38.6, mid band (y 0.44-0.58 H) 15.0, upper band (y 0.23-0.31 H, includes lamp posts) 22.8. FG:mid ratio about 2.6 [uncertain]. Depth layers 3 (track/sleepers, pier deck + parasol + C1, mesas + sky).
Lens: wide (about 24 mm feel), camera height first at sleeper level (about 0.5 m), rising to seated-eye level by f1600. DOF: all sharp; slight haze on far mesas. Bloom on 1-frame spark f1596.

### 2. Characters
C1 first seen before range (visible small from f1555). Design sheet below.

### 3. Action table (C1)
| char | class | start_f | end_f | antic | travel | over | settle | type | parts / notes |
|---|---|---|---|---|---|---|---|---|---|
| C1 | hold (seated in deck chair) | 1565 | 1618 | - | - | - | - | none | body unchanged 54 f; face changes at 1599, 1601, 1614, 1616, 1618 |
| C1 | react (body) + emote arms: startle, both arms fly up | 1619 | 1621 | 0 | 2 | 0 | 0 | snap | upper arm + forearm (curved noodle arms, raised in a U, dark ball mittens at head height); torso, legs rigid; elbow about 120-140 deg at f1625 [uncertain, visual]; no squash, no smear. Lag: hat leaves the head 1 f before the arms move (hat tilts f1618, arms f1619-1621) |
| C1 | hold (arms up, shocked) | 1621 | 1639 (dissolved) | - | - | - | - | none | body unchanged 19 f, face O-eyes + O mouth fixed |

### 4. Face log (C1)
| frame | expression |
|---|---|
| <=1565-1598 | smug grin (narrow eyes, toothy grin) (far, f1585-1597 readable) |
| 1599 | relaxed squint smile |
| 1601 | ^^ closed-eye content smile (holds to 1613) |
| 1614 | ^^ smile + sweat drop |
| 1616 | ^^ eyes + open toothy nervous grin + sweat drop |
| 1618 | one-eye-open wince/grimace (hat starts to lift) |
| 1619 | flat half-lid "= =" eyes + small open mouth (dazed) |
| 1620 | wide O-eyes (ring + dot pupil) + round open mouth + sweat drop (shock), held to dissolve |
Blinks: none. Lip-sync: none. Swaps: 6 in 22 f (f1599-1620) = 8.2 swaps/s in the burst; then 19 f hold.

### 5. Asset physics
| object | class | start_f | end_f | easing | overshoot | bounces | rot | s/s | blur | ones/twos | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rail spikes (about 8-10 seen) | particle burst (rigid spikes ejected from sleepers) | 1579 | 1598 | linear flights | no | 0 | fast tumble about 20-40 deg/f [uncertain] | no | no | ones | each spike visible 2-5 f, flies up/out toward camera; the biggest passes the lens f1597-1598 (FG pass) |
| 1-frame spark flash on rail | particle (glow sprite) | 1596 | 1596 | snap | no | 0 | - | - | glow | ones | yellow-white bloom ball 25 px @540 |
| spark trail ricochet | particle streak (flat dotted 2D trail, zig-zag) | 1616 | 1617 | linear | no | 1 ricochet | - | - | no | ones | spike hits the deck by the chair -> causes the hat pop |
| C1 top hat | rigid translate + rotate (pop-off) | 1618 | 1630 (exits frame right) | linear in x | no | 0 | about 6-8 deg/f clockwise [uncertain, visual] | no | no | ones | centre (x,y px @1080): 1620 (614,661), 1621 (646,647), 1623 (719,636), 1625 (816,614), 1626 (868,607), 1627 (916,594), 1628 (962,582), 1629 (1002,557 clipped). x speed 46-52 px/f constant, still rising 7-25 px/f when it leaves: no fall seen |
| rails | wobble (rails flex "pushing against each other") | 1579 | 1600 | - | - | - | - | - | - | - | slight kinks/sway; spikes pop at the kinks [uncertain amplitude] |
| parasol, table, drink | static | | | | | | | | | | |

### 6. Graphic style
True 3D set: pier deck of wood planks (#774051 shade, #b17d91 lit), black sleepers with hard cast shadows, pink-red rails (#e0566e-ish, glossy highlight stripe), lamp posts, wire railing, far mesas as painted low-poly shapes, flat blue sky with soft cloud cards. Palette f1600 k-means: #5884d8 sky 29 %, #774051 deck 29 %, #271a32 sleeper shadow 19 %, #92b1e3 haze sky 11 %, #b17d91 lit plank 11 %. Grade f1600: luma 0.41, p2 0.07, p98 0.76, sat 0.51. Key: low warm sun from camera-right-back (long shadows toward camera-left), cool blue fill. Set-edge ink: none on the set; only C1 is inked. Surface detail: plank grain lines 2-3 px; Laplacian var grid (non-sky patches) 171-905. FX: flat dotted spark trail (2D) and glow sprite. Gloss on rails and hat. No vignette. In-world lettering: none.

### 7. Captions
See the global caption table (events 1565 "pushing" to 1628 "On").

### 8. Picture events for sound [picture only]
1579-1598 spikes popping out (metal pings, about 8-10); 1596 spark flash; 1616-1617 spike ricochet off deck; 1618 hat pops (pop/boing); 1619-1621 startle; continuous: camera rush along track (whoosh) until about 1615.

### 9. Visual-change log (S1 in range)
camera start: 0 (already moving) / camera change: 1 (ease-out to rest f1625); character pose: 1 (f1619-1621); face swaps: 6; prop/FX events: spikes 1579 (start), 1596 flash, 1616 trail, 1618 hat; text: 7 captions (1565, 1576, 1586, 1598, 1603, 1606, 1613, 1619, 1628 = 9 incl. last two). Longest run with only caption changing: none (camera moves to 1625; hold f1626-1629 has hat flight).

VOCABULARY (S1): T/LM = global caption system (below). C: complementary blue sky vs pink/red deck, black-yellow-red parasol accent. S: round 2D character ink 7-20 px vs un-inked 3D set. CL: centre vanishing-point leading lines (rails), C1 at upper third. DL: low sun, hard shadows, bloom on spark only, no vignette, no DOF blur. CM: wide-lens truck-in from rail level to subject, ease-out. MD: snap pose, hat secondary motion with -1 f lead. CH: C1. IA: true 3D props (parasol, deck chair, table, drink, spikes). AV: spikes on "pushing against each other" (f1579-1598 vs words 52.24-53.12 s = f1568-1595). EXTRA: causal gag chain spike -> spark -> hat pop -> startle in 5 f.

---------------------------------------------------------------

## S2 (f1635-1782; clean f1640-1776)

### 0. Shot timing
First 1635 (J1 mid), last 1782 (J2 mid): 148 f, 4.93 s. In: J1 match dissolve 1630-1639 (head->head). Out: J2 dissolve 1777-1788.

### 1. Camera and tracking
| # | start_f | end_f | type | size | easing (speed_f at 3 points) | locked / moving / follows |
|---|---|---|---|---|---|---|
| 1 | 1646 | 1665 | orbit with roll (camera circles right round C2 while he steps) | rotation sum about +12 deg, scale 0.98, pan +7.3 % W | ease-in-out: rot 0.15 (1646), 1.39 deg/f (1657), 0.14 (1663) | follows C2: head held at x 0.45-0.50 W, y 0.28-0.33 H; no lag visible |
| 2 | 1677 | 1717 | crane down + push-in + pan right: from C2's face down past his legs to rail level, ends on the glowing rail running to the vanishing point (in-shot move transition, no join) | scale 1.94, pan +65 % W, tilt -20.6 % W | ease-in-out: speed 0.57 (1680), 3.28 (1700, peak p = 0.56), 0.41 (1715) | C2 leaves frame top f1698-1712; rail becomes hero |
| hold | 1718 | 1732 | fixed-camera hold on the rail close-up (rail glowing, God rays) | - | speed < 0.03 | 15 f = 0.5 s, longest hold in range |
| 3 | 1733 | 1753 | swoop out: crane up + pull-out + pan, reveal C2 standing by the track, then settle | scale 0.339 (about 3x pull-out), tilt +54.6 % W | fast in, eased out: speed 0.6 (1736), 6.2 (1745, estimate unreliable while C2 fills frame), 1.86 (1750), 0.07 (1753) [ease class uncertain] | C2 ends at x 0.43 W, y 0.56 H (f1753); C2 crosses frame from right edge |
| 4 | 1758 | 1788 | slow push-in into the dissolve | scale 1.21 (1754-1786) | ease-in: scale/f 1.0026 (1759), 1.0062 (1766), 1.0095 (1771), ~1.008 plateau | C2 locked near centre |
Hold vs moving (clean 1640-1776): 104 moving, 33 still (holds 1640-1645, 1666-1676 broken by 2 single frames, 1718-1732, 1754-1757).
Parallax (move 4, f1758-1772): far wall/sky band 1.34 px/f, mid 0.79, near gravel 5.05 (push, radial) [n/a for the pan rule]. Depth layers 3: gravel + rail FG, C2 + track MG, canyon wall + sky BG. Lens: wide, about 24-28 mm; camera at C2 chest height looking slightly down (f1666), at rail level (f1720). DOF: rail close-up FG gravel slightly soft at frame bottom; BG wall soft but readable. Haze: light shafts (God rays) in sky 1705-1735; heat/steam wisps at left 1657-1735.

### 2. Characters
C2 first seen f1633 (dissolving in). Design sheet below.

### 3. Action table (C2)
| char | class | start_f | end_f | antic | travel | over | settle | type | parts / angles / notes |
|---|---|---|---|---|---|---|---|---|---|
| C2 | hold (casual lean: torso tilted, one leg crossed over, hand on hip/knee) | 1636 | 1645 | - | - | - | - | none | face swap at 1641; torso tilt about 13 deg vs upright (teal-mask axis f1640 vs f1666) [uncertain]; elbow about 90-110 deg (hand on knee) [visual, uncertain] |
| C2 | other (straighten to upright) | 1645 | 1646 | 0 | 1 | 0 | 0 | snap | whole-body redraw in 1 f: lean -> front-facing upright, arms hanging; no in-between |
| C2 | walk (short steps toward camera / in place while camera orbits) | 1646 | 1663 | 0 | 18 | 0 | 0 | cycle (snapped leg drawings) | lifted-foot drawings at 1646-1649, 1653-1656, 1657-1660, 1661-1663: cadence about 4 f per step [uncertain]; 1 leg drawing per step (snap, no passing pose); stride not measurable (camera orbit) [uncertain]; bob 0 % H (head steady); lean 0 deg; arms do not swing |
| C2 | hold (upright, arms hanging, mitten hands at hips) | 1664 | 1697 | - | - | - | - | none | 34 f; face changes 1671-1675, 1694, 1696; head exits frame top from 1698 (camera crane) |
| C2 | hold (standing by the track, seen during swoop and wide) | 1737 | 1788 | - | - | - | - | none | 52 f; face swaps 1745, 1746 |
Knee: legs straight in standing holds (180); in the lean pose one knee bent about 140 deg [visual, uncertain]. No squash/stretch, no smear, no secondary (cap fixed).

### 4. Face log (C2)
| frame | expression |
|---|---|
| 1636 (in dissolve) | smug smirk, one brow raised, half-lid eyes |
| 1641 | wide O-eyes (ring + dot pupil) + toothy manic grin |
| 1646-1647 | blink "— —" (eyes closed, grin kept), 1648 half-lid, 1649 O-eyes |
| 1653 | side-glance half-lid; 1654 closed; 1655 side-glance; 1656 O-eyes (blink 3 f) |
| 1671 | half-lid; 1672 closed; 1673 half-lid (blink 3 f) |
| 1674 | O-eyes + small closed smile |
| 1675 | O-eyes + tiny dot mouth (neutral surprise), holds to 1693 |
| 1694 | flat-lid "— —" deadpan (1694-1695) |
| 1696 | unimpressed side-eye, one brow raised (1696-1697), then face out of frame |
| 1737 | dot eyes + toothy grin (as he swings back into view) |
| 1745 | squint smile |
| 1746 | ^^ closed-eye content smile, holds to 1788 |
Blinks: 1646-1648 (2 f closed + 1 half), 1653-1655 (1 closed between half-lids), 1671-1673 (same): blink = half / closed / half, 3 f. Three blinks in 33 f (1641-1673), far more often than guide c (1 per 4-6 s). Lip-sync: none. Eye direction changes: 1653, 1655 (side), 1696 (side).

### 5. Asset physics
| object | class | start_f | end_f | notes |
|---|---|---|---|---|
| rail heat colour | in-shot relight (emissive colour ramp on the rail) | 1678 | 1735 | grey metal -> violet/purple in 1 f at f1677->1678 (hard switch), violet -> magenta -> yellow-white glow gradient sliding along the rail f1688-1700, full yellow-white emissive with bloom f1700-1735; returns to violet-yellow gradient by f1736-1753 |
| heat steam / haze wisps | stream/flow (translucent white smoke rising) | 1657 | 1735 | left side, looping slowly; loop length [uncertain] |
| sparkle glints on far rail joints | particle (tiny 4-point stars) | 1745 | 1760 | "rail touching rail": glints twinkle on the joints at the vanishing point |
| gravel | static | | | |

### 6. Graphic style
True 3D set: ballast gravel of rounded painted pebbles (each pebble a flat-shaded lump with 2-3 tones, outline-free), wooden sleepers with grain, rail with bolts and tie plates, low-poly faceted canyon wall in orange-red-violet bands (#ec9352, #bd4625, #612f39), telegraph poles, cacti, flat blue sky with cloud cards. Palette f1666: #aa8b83 24 %, #ec9352 22 %, #bd4625 19 %, #e3d2cd 18 %, #472e32 15 %; f1760: #658ed3 sky 28 %, #e4986b sand 19 %, #a96760 19 %, #cbb5b4 17 %, #542334 14 %. Grade f1666 luma 0.55, p2 0.15, p98 0.98, sat 0.48; f1725 luma 0.58, p98 1.00 (rail glow clips). Lighting: high sun from camera-left, warm; contact shadow under C2's feet (f1753-1776, soft dark ellipse); bloom on hot rail; volumetric God rays f1705-1735. In-world lettering: white chalk/stencil marks on a sleeper reading like "30L" (f1636-1690) and small stencil marks on sleepers f1744-1776 [text uncertain]. Set-edge ink: none. Laplacian var grid (non-sky) 158-5214 (wall facets and pebbles are very detailed). No vignette.

### 8. Picture events [picture only]
1646 snap to upright; 1646-1663 footsteps on gravel (about 4); 1678 rail flips to purple (heat onset); 1688-1735 rail glow sizzle; 1657-1735 steam hiss; 1733-1753 camera swoop (whoosh); 1745-1760 glint twinkles; 1777-1788 dissolve.

### 9. Visual-change log (S2)
camera start: 4 (1646, 1677, 1733, 1758); camera change: 4 ends; character pose: 2 (1646 snap, walk start) + walk cycle; face swaps: 19 (incl. 3 blinks counted as 1 each = 15 swaps + 3 blinks); prop/FX: 1678 rail purple, 1688 glow start, 1705 God rays, 1745 glints; text: 12 caption swaps (1650-1778). Longest run with nothing but caption changing: f1718-1732 (15 f; rail glow shimmer is tiny) and f1754-1757 (4 f).

VOCABULARY (S2): C: analogous warm orange/red set + teal costume complement (#36c2a8) + red bandana accent; hot rail violet->yellow emissive. S: C2 thick ink 22-30 px in MS. CL: C2 centred, rail diagonal leading line to vanishing point, caption below feet. DL: high warm sun, contact shadow, bloom, God rays, no vignette, slight DOF. CM: orbit, crane down to rail (macro feel), swoop out, slow push. MD: snaps, 3-f blinks, no squash. CH: C2. IA: chalk numbers on sleeper. AV: "remember." -> rail turns purple f1678 exactly on caption f1678; "finally close" on the rail close-up.

---------------------------------------------------------------

## S3 (f1783-1890; clean f1789-1886)

### 0. Timing
1783-1890, 108 f, 3.60 s. In: J2 dissolve 1777-1788. Out: J3 dissolve 1887-1894 (train -> train, same screen area).

### 1. Camera
| # | start_f | end_f | type | size | easing | notes |
|---|---|---|---|---|---|---|
| 1 | <=1787 | 1820 | push-in + orbit with roll (from a 3/4 side view of the arch bridge round to look down the track) | scale 3.23, pan +6.5, tilt +14 % W, roll -0.4 to -1.3 deg/f | ease-in: speed 1.39 (1790), 2.62 (1800), 1.95 (1815) [p about 0.6] | starts already moving in the dissolve |
| 2 | 1821 | 1852 | truck/pan left (orbit continues) onto the centre line of the track, train head-on | pan -30 % W, scale 1.23 | linear: tx -1.30 to -1.42 % W/f for f1823-1838 (CV < 0.1), slowing to -0.26 by 1852 | train held at x 0.50 W, y 0.30 H |
| 3 | 1853 | 1886 | drift (small tilt/pan, about 0.2 % W/f) | scale 1.007 | - | 1-frame jolt f1854 (scale 1.051, MAD spike 15) on "kicks" [uncertain: may be rail motion] |
Moving 94, still 4 (about 1860-1863). Parallax (f1821-1835 pan): near deck/track band 61 px/f, far canyon 11.4 px/f: FG:BG about 5.4 [uncertain]. Depth layers 3 (bridge deck + rails, train + lamps, banded canyon + mesas + sky). Lens: wide, high camera (about 10 m above deck at f1800), dropping to just above the rails (f1840). DOF: far mesas soft; haze strong toward horizon (golden haze #dccbc3).

### 3. Actions: no characters.

### 5. Asset physics
| object | class | start_f | end_f | notes |
|---|---|---|---|---|
| steam locomotive + tender | drive/ride toward camera | 1789 | 1876 | slow approach, headlamp bloom; screen growth about 1.01/f relative |
| smoke plume | stream/flow (volumetric, puffy brown) | 1789 | 1890 | continuous; bends sideways as train yaws |
| rails "kick sideways like a snake" | wobble/spring (S-bend) | 1853 | 1890 | straight f1853 -> S-curve pops in 1 f at 1854 (snap) -> keeps writhing f1855-1890 (wave travels toward camera) |
| sparks | particle burst (orange streak particles with motion blur) | 1855 | 1875 | from rails/wheels; fall and fade; 20+ particles |
| locomotive derails | rigid rotate (yaw) + translate | 1876 | 1890 | yaws about 90 deg in about 14 f (about 6.4 deg/f) [uncertain], ends broadside by f1887 |
| lamp posts (lit), railings | static | | | |

### 6. Style
True 3D steel arch bridge with truss detail; canyon painted in horizontal stripes of pink-red-violet with cast purple shadows (#d36248, #82505b, #472634), golden backlit sky (#dccbc3, #c3968c). Grade f1840 luma 0.53, p2 0.11, p98 0.90, sat 0.34; f1870 luma 0.52. Key light: low sun from behind (backlight), warm rim on bridge and rails (rails glow golden-orange), lamp-post bloom, headlamp bloom. Haze: strong aerial haze; Laplacian var grid 4-9089. No set ink, no vignette. FX: 3D streak sparks (not flat).

### 8. Picture events
1789-1886 train chuffing + smoke; 1854 rails kick (bang); 1855-1875 sparks (screech); 1876-1890 derail screech; continuous lamp hum n/a.

### 9. Change log
camera: 3 moves; prop/FX: 1854 rail snap, 1855 sparks start, 1876 derail start; text: 9 caption swaps (1783-1881). Longest caption-only run: none (camera and train always moving).

VOCABULARY (S3): C: golden-hour palette flip (pink/violet canyon + cream sky), J2 is the time-of-day change. CL: one-point perspective down the track, train at top-centre. DL: backlight, rim, bloom, haze. CM: orbit + linear truck. MD: S-bend snap then wobble. IA: true 3D vehicle with volumetric smoke. AV: "kicks" caption f1850, rail kick f1854 (word "kicks" 61.76 s = f1853.8): picture on the word +0 f.

---------------------------------------------------------------

## S4 (f1891-1934; clean f1895-1932)

### 0. Timing
1891-1934, 44 f, 1.47 s. In: J3 dissolve 1887-1894. Out: J4 hidden cut under fireball 1933-1936 [uncertain].

### 1. Camera
| start_f | end_f | type | size | easing | follows |
|---|---|---|---|---|---|
| 1895 | 1927 | tilt down following the falling train (object-follow), slight pan | tilt -70.9 % W, pan -6.5 % W, scale 1.003 | ease-in, gravity-like: ty per frame -0.25 (1895), -2.0 (1910), -3.84 (1927) % W; quadratic fit of the cumulative tilt R^2 = 0.99996 (linear R^2 = 0.939); g = 1.37 px/f^2 = 0.64 screen H/s^2 | locomotive front held at about y 0.55-0.60 H, x 0.13 W (left third); lag none visible |
| 1928 | 1934 | camera jolt + fireball fills frame | estimates invalid (inliers < 10) | - | - |
All frames moving (no hold). Parallax n/a (tilt). Layers 3: bridge + train, canyon wall (purple stripes), sky. Lens: tele-ish flat side view (about 50-85 mm feel) [uncertain]. Haze: very strong (sky cream-white, wall desaturated).

### 5. Asset physics
| object | class | start_f | end_f | notes |
|---|---|---|---|---|
| train (loco + cars) | fall (chain of cars swinging down off the bridge, each car rotating at its coupling) | 1897 | 1930 | loco nose drops below deck f1897-1903, chain hangs nearly vertical by f1915, cars bend like a snake; screen y of loco nearly constant because the camera follows; world fall from cumulative tilt (px @1080, offset 1080): (1895,1080) (1899,1097) (1903,1131) (1907,1189) (1911,1270) (1915,1371) (1919,1497) (1923,1643) (1927,1804): accelerating, R^2 0.99996 |
| smoke plume | stream (follows loco down) | 1895 | 1933 | |
| explosion | particle burst / volumetric fireball rising from frame bottom (acts as FG wipe) | 1928 | 1955 | white-hot core f1928-1932 (first frame shows hard horizontal edge at y 0.6 H, 1 f), fills frame 1931-1937, cools to orange-brown mushroom by 1945; spark shower f1936-1945 |

### 6. Style
Pale backlit palette: #e9ded7 29 %, #805269 22 %, #a67280 17 %, #efd4a6 15 %, #c6bac3 15 % (f1910). Grade luma 0.70, p2 0.33 (very lifted), p98 0.96, sat 0.22. Bridge rendered as golden silhouette with bloom on the deck edge.

### 8. Picture events
1897-1903 loco tips off the edge (creak/scrape); 1903-1927 falling (whistle-down); 1928 impact, explosion boom; 1931-1937 fireball roar.

### 9. Change log
camera 1 move + 1 jolt; prop/FX: 1897 tip-off, 1928 explosion; text: 1897, 1908, 1914, 1927, 1934. No caption-only runs.

VOCABULARY (S4): CM: object-follow tilt with gravity easing; MD: chain-swing fall; DL: heavy haze, bloom; AV: explosion f1928 on "rolls" caption (f1927) / word 64.24 s = f1928.2: on the word.

---------------------------------------------------------------

## S5 (f1935-1955, video end)

### 0. Timing
1935-1955, 21 f, 0.70 s; in: J4; out: video end (last frame 1955 = 65.13 s).

### 1. Camera
| start_f | end_f | type | size | easing | notes |
|---|---|---|---|---|---|
| 1937 | 1955 | pull-out + tilt (reveal): mushroom cloud above, two characters rise into frame from bottom-left | scale 0.394, pan +9.1, tilt -28.2 % W | ease-out: scale/f 0.878 (1937), 0.913 (1945), 0.988 (1950), 1.004 (1955) | characters end at x 0.08-0.45 W, y 0.40-0.50 H (heads) |
All moving. Layers 3: deck + characters FG, explosion + bridge MG, canyon + sky BG. DOF: FG characters sharp, explosion slightly soft.

### 2. Characters
C2 again (same as C2) and C3 first seen f1939-1943 (enters bottom-left). Design sheet below.

### 3. Actions
| char | class | start_f | end_f | type | notes |
|---|---|---|---|---|---|
| C2 | hold (standing, arms down, shocked) | 1940 | 1955 | none | 16 f |
| C3 | hold (standing, shocked) | 1943 | 1955 | none | 13 f; his bowler hat is blown off (asset) |

### 4. Faces
C2 f1940: O-eyes + small round open mouth (shock), held. C3 f1943: O-eyes + open round mouth + sweat drop, held. No blinks.

### 5. Asset physics
| object | class | start_f | end_f | notes |
|---|---|---|---|---|
| C3's black bowler hat | rigid translate + rotate (blown off, arcs right) | 1943 | 1955 | from upper-left, flips from on-edge (f1945) to brim-down (f1953) about 15 deg/f [uncertain] |
| mushroom cloud | stream/flow (billowing) | 1937 | 1955 | |
| sparks shower under cloud | particle | 1936 | 1945 | |

### 6. Style
Palette f1950: #6987e0 sky 28 %, #8e5353 smoke 23 %, #da9376 22 %, #e1d0d5 17 %, #482a37 7 %. Luma 0.55, p2 0.18, p98 0.93, sat 0.42. Viewing deck of wooden planks with yellow-gold railing (#c8a032-ish), true 3D. Ending: no end card; the shot runs 0.70 s after its first frame and caption "it." stays to the last frame (12 f).

### 8. Picture events
1937-1955 explosion rumble; 1943-1955 hat whoosh. VO end and video end: last word time unknown [uncertain].

VOCABULARY (S5): payoff image = the disaster seen by the characters; reaction-shot ending; no logo/CTA.

---------------------------------------------------------------

## Character design sheets

### C1 "top-hat sunbather" (first seen before range, f1555; measure frame f1625, crop x200-1080 y300-1700 at 1080)
- Head: near-circular oval, fill #fcf8f9-ish white; H = 287 px (widest white run, row y=820, x 459-745) = 26.6 % W; head aspect (outer, hair cap to chin) about 0.95 [uncertain].
- Outline: dark plum-brown, right side 19-20 px (row 840: 744-763) = 6.6-7 % H [uncertain: shaded side].
- Hair: black slicked cap of hair covering the top third of the head, one curl sprout on top (f1621-1625). Top hat (black #1f1f1f with gold band) sits on hair, pops off.
- Eyes: ring eyes (ring about 7 px) with dot pupil when shocked; about 23 % H wide; spacing about 29 % H (centres x 562/644 at f1625) [visual]. Brows: drawn only in smug/wince faces. Nose: none. Mouth shapes seen: smug toothy grin, closed smile, open toothy grin, small O, round open O. Sweat drop (light blue) on brow.
- Neck: none. Torso: black double-breasted coat (#2c2a35) with gold buttons (#fae2a6) and gold chain/aiguillette, red vest and gold collar pin; bean shape, about 0.8 H tall [uncertain, seated].
- Arms: curved noodle (class "curved noodle"), about 12-14 px (4-5 % H) [visual, uncertain], dark ball mitten hands about 40-50 px (14-17 % H) [uncertain].
- Legs: thin noodle lines (about 12 px), long, seated with knees bent (deck chair) [uncertain, overlapped by dark chair stripes].
- Shading: flat; the coat has a soft gradient; takes scene light; casts shadow on deck. Flat card that faces camera; sits inside a 3D deck chair.
- Costume cue: top hat + gold-braided coat (rich man / tycoon).

### C2 "track worker" (first f1633; measure frame f1666, crop x200-900 y0-1700; second measure f1955)
- Head: circle/slightly wide oval; outer ellipse fit rx 233, ry 223 (outer aspect 0.96); H = 421 px (outer 473 px at y 500 minus outline 22 + 30) = 39 % W; head fill #fcf8f9; brown hair (#a7764b) showing at both temples under the cap.
- Outline: #3a2933 (dark plum-brown), 22 px on the lit left side, 30 px on the shaded right (row 620: 313-335, 681-711) = 5.2-7.1 % H. Body outline similar (about 25 px). Eye rings 12 px.
- Cap: striped engineer's cap, blue #5166a5 / #3c5c95 with white stripes, peak brim, button on top.
- Eyes: ring + dot pupil (pupil 25 px), eye outer 106 x 107 px = 25.4 % H; spacing (centres 445.5 / 569.5) 124 px = 29.5 % H; eye centre 199 px above chin = about 50 % of head height. Brows: only in smug/unimpressed faces. Nose: none. Mouth: wide toothy grin 160 px = 38 % H (row 590 429-589); also small smile, dot, small o.
- Neck: none (head sits on torso, red polka-dot bandana #b7302d-ish at collar).
- Torso (f1666, high camera): teal vest #36c2a8 with dark suspenders + gold buckles, 2 white buttons, pocket; dark brown pants band #654c45. Height neck->crotch about 300 px = 0.71 H; width about 290 px = 0.69 H; bean, widest in the middle, round bottom.
- Torso (f1955 level wide, H = 185): height about 180 px = 0.97 H; width about 130 px = 0.70 H.
- Arms: class "curved noodle" (dark tube, slight bend, no visible elbow joint when hanging), thickness 24-26 px = 6 % H (row 900: 328-351, 655-680); hands = dark round mittens about 45-50 px = 11-12 % H (f1666 legs crop).
- Legs: solid dark tubes, class "curved noodle" (bent at knee in the lean pose, straight standing); f1666 thickness 25-33 px = 6-8 % H, visible length 180 px = 0.43 H (high-angle foreshortening); f1955 level wide: 10-12 px = 6 % H, length about 240 px = 1.30 H. Feet: small hooked ends about 0.1 H. Fingers: none.
- Total height (f1955): about 3.1 H (head top estimated under cap) [uncertain].
- Shading: flat fills; vest has a darker cel side; takes scene tint (warm in S2, pink in S5); contact shadow on gravel (f1753-1776). Flat card facing camera; turns only by redraw (lean pose drawn 3/4).
- Costume cue: striped engineer cap + suspenders + bandana.

### C3 "bald old man" (first f1943; measure f1955, crop x0-560 y1050-1500)
- Head: oval, outer about 212 x 205 px (aspect 0.97); H about 196 px = 18 % W; bald with a dark hair tuft on the left side; outline about 8 px (4 % H) [uncertain, small].
- Eyes: ring + dot pupil (shock), brows drawn up, sweat drop. Mouth: round open O.
- Torso: mustard double-breasted coat (#b0902e-ish) with gold braid, white shirt, black bow tie; height about 170 px = 0.87 H, width about 200 px = 1.0 H (heavy).
- Legs: thin dark lines about 10 px, length about 280 px = 1.43 H; total height about 3.3 H. Arms: curved noodle, dark mitten hand at hip.
- Costume cue: bowler hat (blown off) + mustard coat (official / boss).

---------------------------------------------------------------

## Caption events (all in range; hard swaps, white heavy rounded sans, black outline, no pop/scale/fade; confirmed by the caption-band change detector)

| on | off | text | dwell f | VO word time (s) -> frame | offset f (on - word) |
|---|---|---|---|---|---|
| 1565 | 1575 | pushing | 11 | 52.24 -> 1568.2 | -3 |
| 1576 | 1585 | against | 10 | 52.64 -> 1580.2 | -4 |
| 1586 | 1597 | each other | 12 | 52.88 -> 1587.4 | -1 |
| 1598 | 1602 | like | 5 | 53.28 -> 1599.4 | -1 |
| 1603 | 1605 | they | 3 | 53.52 -> 1606.6 | -4 |
| 1606 | 1612 | want to | 7 | 53.68 -> 1611.4 | -5 |
| 1613 | 1618 | get | 6 | 53.92 -> 1618.6 | -6 |
| 1619 | 1627 | out. | 9 | 54.00 -> 1621.0 | -2 |
| 1628 | 1633 | On | 6 | 54.40 -> 1633.0 | -5 |
| 1634 | 1649 | the hottest | 16 | 54.64 -> 1640.2 | -6 |
| 1650 | 1657 | day | 8 | 55.12 -> 1654.6 | -5 |
| 1658 | 1672 | anyone | 15 | 55.36 -> 1661.8 | -4 |
| 1673 | 1677 | can | 5 | 55.84 -> 1676.2 | -3 |
| 1678 | 1691 | remember. | 14 | 56.08 -> 1683.4 | -5 |
| 1692 | 1697 | His | 6 | 56.48 -> 1695.4 | -3 |
| 1698 | 1708 | gaps | 11 | 56.72 -> 1702.6 | -5 |
| 1709 | 1724 | finally | 16 | 57.20 -> 1717.0 | -8 |
| 1725 | 1739 | close. | 15 | 57.60 -> 1729.0 | -4 |
| 1740 | 1753 | Rail | 14 | 58.24 -> 1748.2 | -8 |
| 1754 | 1765 | touching | 12 | 58.64 -> 1760.2 | -6 |
| 1766 | 1777 | rail. | 12 | 58.96 -> 1769.8 | -4 |
| 1778 | 1782 | And | 5 | 59.36 -> 1781.8 | -4 |
| 1783 | 1792 | halfway | 10 | 59.52 -> 1786.6 | -4 |
| 1793 | 1802 | across | 10 | 59.92 -> 1798.6 | -6 |
| 1803 | 1805 | the | 3 | 60.16 -> 1805.8 | -3 |
| 1806 | 1818 | canyon, | 13 | 60.32 -> 1810.6 | -5 |
| 1819 | 1821 | the | 3 | 60.72 -> 1822.6 | -4 |
| 1822 | 1836 | perfect | 15 | 60.96 -> 1829.8 | -8 |
| 1837 | 1849 | railroad | 13 | 61.28 -> 1839.4 | -2 |
| 1850 | 1859 | kicks | 10 | 61.76 -> 1853.8 | -4 |
| 1860 | 1875 | sideways | 16 | 62.16 -> 1865.8 | -6 |
| 1876 | 1880 | like | 5 | 62.56 -> 1877.8 | -2 |
| 1881 | 1896 | a snake, | 16 | 62.80 -> 1885.0 | -4 |
| 1897 | 1907 | right | 11 | 63.36 -> 1901.8 | -5 |
| 1908 | 1913 | as a | 6 | 63.60 -> 1909.0 | -1 |
| 1914 | 1926 | train | 13 | 64.00 -> 1921.0 | -7 |
| 1927 | 1933 | rolls | 7 | 64.24 -> 1928.2 | -1 |
| 1934 | 1943 | onto | 10 | 64.56 -> 1937.8 | -4 |
| 1944 | 1955 | it. | 12 (to last frame) | not in words.tsv [uncertain] | n/a |
39 events in 391 f (13.0 s) = 3.0 captions/s; dwell median 10 f (range 3-16); 1-2 words each; no gaps; captions span joins (On / the hottest across J1, halfway across J2, a snake, across J3, onto across J4). Offset median -4 f (range -1 to -8): captions lead the aligned word time by 4 f in this range [uncertain: aligner bias not known]. Other text cards: none.

## Counts summary (range f1565-1955)
- Shots touching range: 5 (S1 partial, S2-S4 complete, S5 to video end). Complete shot durations: 4.93, 3.60, 1.47 s.
- Joins: 4 (3 dissolves 10, 12, 8 f; 1 hidden cut under fireball, about 4 f [uncertain]). Auto candidates in range: 3 confirmed, 0 rejected, 1 added (J4).
- Camera moves: 11 in the JSON (S1 1, S2 4, S3 3, S4 1 + 1 jolt, S5 1), plus 1 long fixed hold (15 f, f1718-1732).
- Characters: 3 (C1, C2, C3).
- Actions: 10 rows (C1 3, C2 6 including S5, C3 1; 7 of them are holds, also listed under holds).
- Assets: 16 rows.
- Caption events: 39.
- Face swaps: C1 6, C2 15 + 3 blinks, C3 1, C2 (S5) 1.
- Visual change classes (all range): camera start 10, camera change/stop 10, character pose 4 (1619, 1646, walk 1646-1663 counted 1, C3 entry), face swap 24 + 3 blinks, prop/FX 16, text 39. Longest run where only the caption changes: f1718-1732 (15 f, rail close-up hold).

## NEW vs master guide (with frame evidence)
1. Character ink is thick here: C2 medium shot outline 22-30 px at H 421 (5.2-7.1 % H), lit side thinner than shaded side by 8 px (f1666 rows 560/620). Clean ink, not hair (hair ends at y 560). Guide m.6 says 2-3.5 % on clean heads; this head sits in the "thick group" without contamination.
2. Blinks are frequent and 3-frame (half/closed/half): 3 blinks in 33 f (f1646, f1653, f1671). Guide c: 1-3 f, about 1 per 4-6 s.
3. Captions lead the aligned word by a median 4 f (range 1-8, n=38). Guide l/d: 0-3 f before.
4. Causal gag chain timed at 1-2 f per link: spike ricochet trail f1616-1617 -> hat tilts f1618 -> arms snap up f1619-1621 -> face shock f1620. The hat moves 1 f before the body.
5. Object-follow camera with gravity easing: tilt follows the falling train, cumulative tilt is quadratic (R^2 0.99996), g = 0.64 screen heights/s^2 (f1895-1927).
6. In-shot relight as story beat: rail colour flips grey -> violet in 1 frame (f1677->1678) on the caption "remember.", then a violet -> yellow-white emissive gradient (f1688-1700) with bloom and God rays: heat shown as colour, not as an overlay.
7. Hidden join under a full-frame FX element (fireball fills > 90 % of frame f1931-1937, join about 1933-1936) instead of a plain dissolve; the guide lists FG wipes only as camera-truck props.
8. Leg proportions depend on camera height: C2 legs 0.43 H in a high-angle medium (f1666) but 1.30 H in a level wide (f1955); C3 1.43 H. Check legs only on level wides.
9. The rail close-up hold f1718-1732 (15 f) and the swoop out to the wide f1733-1753 (scale x0.34 in 21 f) work as an in-shot move transition, matching guide b "in-shot move transition".
10. Head->head match dissolve with a size change: C1 head (H 287) -> C2 head (H 421) at the same screen spot (J1).
11. Hands: dark mittens confirmed (C2 11-12 % H; C1 larger, about 14-17 % H [uncertain]).

## CLONE SPEC (most codable parameters from this range)
1. dissolve_len_f = 10 / 12 / 8 (J1-J3, 3-97 % patch weights).
2. match_dissolve_bridge = round head -> round head at the same x,y within 5 % W/H (J1 f1630-1639).
3. hidden_cut_under_fx = full-frame fireball for 6-7 f (f1931-1937), join inside it about 4 f [uncertain].
4. caption_dwell_f median = 10 (3-16), captions/s = 3.0, words per caption 1-2, offset median -4 f vs aligned word.
5. head_fill_width_MS = 421 px (39 % W) for C2 f1666; outline 22-30 px (5.2-7.1 % H), colour #3a2933.
6. eye_size = 25 % H, eye_spacing = 29-30 % H, eye centre at 50 % of head height, ring line 12 px, pupil dot 25 px (C2 f1666); C1 matches (23 %, 29 %).
7. limb_thickness = 6 % H arms and legs (C2 f1666, f1955); mitten hands 11-12 % H.
8. leg_length_wide = 1.30-1.43 H, total height 3.1-3.3 H (f1955).
9. blink = 3 f (half, closed, half), about every 0.5-1 s in a talking-free hold (f1646, 1653, 1671).
10. pose_change = 1-frame snap, no in-between (lean -> upright f1645->1646; arms up f1619-1621 in 2 f).
11. reaction_lead = prop moves 1 f before the body reacts (hat f1618, arms f1619).
12. object_follow_tilt = quadratic ease-in, g about 0.64 screen H/s^2 (f1895-1927).
13. crane_to_detail = ease-in-out crane down + push x1.94 over 41 f (f1677-1717), then hold 15 f, then swoop out x0.34 in 21 f (f1733-1753).
14. orbit_with_roll = up to 1.4 deg/f roll, ease-in-out over 18 f while the character steps (f1646-1663).
15. linear_truck = -1.35 % W/f constant for 16 f (f1823-1838).
16. rail_heat_relight = grey -> #8a3ee0-ish violet in 1 f, then emissive yellow-white over 12 f, bloom on.
17. pull_out_reveal_end = scale 0.88/f easing to 1.00/f over 19 f, two shocked characters rising into the bottom third (f1937-1955), last caption held to the final frame.
18. grade per shot: luma 0.41-0.70, p2 0.07-0.33, p98 0.76-1.00, sat 0.22-0.51 (f1600-f1950).

## Open [uncertain] items
- True start of S1 (before range) and exact J4 frames (fireball hides it).
- C1 limb thickness, hand size, leg length (overlapped by the dark deck-chair stripes); head aspect of all three (C1, C2 tops hidden by hats).
- C2 walk cadence (about 4 f) and stride (camera orbit hides travel).
- Spike and hat rotation rates; derail yaw rate.
- Parallax ratios (2.6, 5.4) use band medians, not the gap-statistic clustering of definitions s.6.
- Caption offset sign depends on the word aligner; "it." has no word time.
- Elbow/knee angles are visual estimates; torso tilt 13 deg from a mask-axis difference.
- Swoop easing f1733-1753: camera estimate broken while C2 fills the frame (f1736-1744).
- Text of the sleeper chalk marks ("30L"?).
