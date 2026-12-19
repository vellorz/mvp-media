# Strict design fields: 24_aD73kaL_PtY

Method: `_tools/strict_design.py` + `_agent-prompts/verify-definitions.md`. These values supersede the earlier per-shot values for these fields. Frame numbers are 1-based. Shot ranges are the clean (unblended) frames from joins.verified.csv.

Conventions: mid-shot frame of the clean range (joins.verified.csv); head = largest real head chosen by eye, bbox given to the tool, every scan checked on a 4x zoom crop, scans on headwear/hair/adjacent objects excluded (never typed in); shot size by strict outer head width: CU >= 35 % W, MS 15-35 % W, WS < 15 % W.

| shot | frames | frame | cap px (frame) | base %H | caption (words) | head outer px / %W | fill %W | outline scans L,R,T | outline px | luma | cam fast / all | longest static f | static>45 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1-283 | 142 | 54.0 | 71.67 | the road (2) | 139 / 12.87 | 11.57 | 3,9,x | 6.0 | 0.497 | 4 / 7 | 47 | yes |
| 2 | 287-361 | 324 | 54.0 | 71.67 | hits it (2) | no character / no character | no character | - | no character | 0.441 | 1 / 1 | 8 | no |
| 3 | 370-516 | 443 | 54.5 | 71.67 | nobody (1) | 133 / 12.31 | 12.31 | x,x,8 | unreadable | 0.467 | 4 / 7 | 6 | no |
| 4 | 523-657 | 590 | 55.0 | 71.67 | and (1) | 229 / 21.2 | 18.89 | 4,17,x | 10.5 | 0.471 | 2 / 4 | 4 | no |
| 5 | 664-687 | 675 | 54.0 | 71.67 | the (1) | 293 / 27.13 | 27.13 | x,x,x | unreadable | 0.435 | 0 / 0 | 17 | no |
| 6 | 688-732 | 710 | 54.0 | 71.67 | what's (1) | no character / no character | no character | - | no character | 0.579 | 1 / 2 | 16 | no |
| 7 | 733-815 | 774 | 54.0 | 71.67 | an hour (2) | 382 / 35.37 | 35.37 | x,x,x | unreadable | 0.486 | 2 / 5 | 0 | no |
| 8 | 816-860 | 838 | 54.0 | 71.67 | right (1) | unreadable / unreadable (f838) | unreadable | - | unreadable | 0.455 | 2 / 3 | 3 | no |
| 9 | 861-938 | 899 | 55.0 (f906) | 71.67 | furious, (1) | 308 / 28.52 | 28.52 | 6,x,x | unreadable | 0.411 | 3 / 3 | 3 | no |
| 10 | 939-1069 | 1004 | 54.0 (f1000) | 71.67 | guy (1) | unreadable / unreadable (f1004) | unreadable | - | unreadable | 0.645 | 3 / 4 | 5 | no |
| 11 | 1070-1122 | 1096 | 54.0 (f1085) | 71.67 | cruiser's (1) | 167 / 15.46 | 15.46 | 11,x,x | unreadable | 0.456 | 0 / 2 | 12 | no |
| 12 | 1123-1206 | 1164 | 54.0 | 71.67 | his (1) | 39 / 3.61 | 3.61 | x,x,x | unreadable | 0.534 | 1 / 1 | 1 | no |
| 13 | 1207-1300 | 1253 | 53.0 | 71.67 | into the stump. (3) | no character / no character | no character | - | no character | 0.537 | 2 / 5 | 18 | no |
| 14 | 1308-1369 | 1338 | 53.0 | 71.67 | target (1) | no character / no character | no character | - | no character | 0.269 | 1 / 2 | 2 | no |
| 15 | 1370-1473 | 1421 | 53.0 | 71.67 | tree (1) | no character / no character | no character | - | no character | 0.293 | 2 / 4 | 0 | no |
| 16 | 1474-1552 | 1513 | 54.0 | 71.67 | flashing (1) | no character / no character | no character | - | no character | 0.268 | 3 / 5 | 0 | no |
| 17 | 1553-1638 | 1595 | 54.0 | 71.67 | lock (1) | 575 / 53.24 | 53.24 | x,x,x | unreadable | 0.173 | 1 / 2 | 28 | no |
| 18 | 1639-1741 | 1690 | 54.0 | 71.67 | slowly (1) | no character / no character | no character | - | no character | 0.199 | 1 / 3 | 1 | no |
| 19 | 1745-1754 | 1749 | 53.0 | 71.67 | it's (1) | no character / no character | no character | - | no character | 0.226 | 1 / 1 | 2 | no |
| 20 | 1755-1783 | 1769 | 54.0 | 71.67 | stump. (1) | no character / no character | no character | - | no character | 0.223 | 1 / 1 | 8 | no |

Scan values: x = scan not clean (reason in the notes). Outline px = median of clean scans; fewer than 2 clean scans = unreadable. When the outline is unreadable the outer width equals the fill width (a lower bound).

## Summary (#24)

- **Cap height:** 53-55 px (median 54). h/t/capital glyphs measure 53-54 px. b/d measure 55 px. 'f' measures 56-57 px because of its round top, so captions whose only ascender is 'f' were replaced by a neighbouring caption in the same shot. Baseline is y 1376 = 71.67 % H in every shot.
- **Outline:** readable in only 2 of the 9 measured heads.
  - WS f142: 6.0 px = 4.3 % of the outer width (139 px).
  - MS f590: 10.5 px = 4.6 % of 229 px.
  - The stroke width is NOT constant around a head. The lit side is 3-4 px and the shade side 9-17 px (f5 4/14, f142 3/9, f590 4/17). Any single-side figure (3.5 px or 8-9 px) is therefore a partial reading.
  - The other heads are unreadable: cheek lines against dark car interiors or trucks, hats and caps on top, hair.
- **Head % W by shot size** (strict outer width, mid-shot frames; CU >= 35, MS 15-35, WS < 15):
  - CU: 35.4 (f774, face cut by the window frame) and 53.2 (f1595).
  - MS: 15.5 (f1096), 21.2 (f590), 27.1 (f675), 28.5 (f899).
  - WS: 12.3 (f443), 12.9 (f142), 3.6 (f1164, partly occluded by the window pillar).
  - Shots 2, 6, 13-16 and 18-20 have no character at mid-shot. Shots 8 and 10 show a head from behind (unreadable).
- **Camera:** fast moves 0-4 per shot, all moves 0-7. Only shot 1 has a static run > 45 f (47 f, f185-231).
- **Mean luma:** 0.17-0.65 (Rec.709, full frame).


## Values that differ from the earlier analysis (shots_master.json / analysis.md)

| shot | field | old | new | why |
|---|---|---|---|---|
| 1 | largest head % W | 19.4 | 12.87 | strict outer width of the largest head at mid-shot f142; earlier value was taken at another moment/definition (earlier note: planter MS f5 (log f0001); 5-11 % W in wides) |
| 1 | camera moves | 9 | fast 4 / all 7 | earlier "camera takes/beats" vs strict background-flow counts |
| 2 | camera moves | 4 | fast 1 / all 1 | earlier "camera takes/beats" vs strict background-flow counts |
| 3 | cap height px | 52-54 (video-wide) | 54.5 | tallest-third ascender/capital at f443 |
| 4 | cap height px | 52-54 (video-wide) | 55.0 | tallest-third ascender/capital at f590 |
| 5 | longest static run f | 1 | 17 | background speed < 0.3 px/f at 540 w |
| 6 | longest static run f | 9 | 16 | background speed < 0.3 px/f at 540 w |
| 7 | largest head % W | 53 | 35.37 | strict outer width of the largest head at mid-shot f774; earlier value was taken at another moment/definition (earlier note: sheriff 15 % W in wide f760 -> >=53 % W CU f790 (cropped); outline 20-24 px in CU; walker 18.5 % W) |
| 7 | outline px | 22 | unreadable | 3-scan strict median; scans ['x', 'x', 'x'] |
| 8 | largest head % W | 4 | unreadable | no measurable head at the strict frame |
| 9 | largest head % W | 35 | 28.52 | strict outer width of the largest head at mid-shot f899; earlier value was taken at another moment/definition (earlier note: sheriff full body f882, outline 6-7 px) |
| 9 | outline px | 6.5 | unreadable | 3-scan strict median; scans [6, 'x', 'x'] |
| 9 | cap height px | 52-54 (video-wide) | 55.0 | tallest-third ascender/capital at f906 |
| 10 | largest head % W | 24 | unreadable | no measurable head at the strict frame |
| 10 | outline px | 6 | unreadable | 3-scan strict median; scans [] |
| 10 | camera moves | 8 | fast 3 / all 4 | earlier "camera takes/beats" vs strict background-flow counts |
| 11 | outline px | 11.5 | unreadable | 3-scan strict median; scans [11, 'x', 'x'] |
| 12 | largest head % W | 24 | 3.61 | strict outer width of the largest head at mid-shot f1164; earlier value was taken at another moment/definition (earlier note: sheriff MCU through window T2a; outline 8-10 px [uncertain]) |
| 12 | outline px | 9 | unreadable | 3-scan strict median; scans ['x', 'x', 'x'] |
| 12 | camera moves | 3 | fast 1 / all 1 | earlier "camera takes/beats" vs strict background-flow counts |
| 12 | longest static run f | 20 | 1 | background speed < 0.3 px/f at 540 w |
| 13 | largest head % W | 67 | no character | no measurable head at the strict frame |
| 13 | outline px | 17.5 | no character | 3-scan strict median; scans [] |
| 13 | longest static run f | 12 | 18 | background speed < 0.3 px/f at 540 w |
| 14 | longest static run f | 18 | 2 | background speed < 0.3 px/f at 540 w |
| 15 | longest static run f | 35 | 0 | background speed < 0.3 px/f at 540 w |
| 16 | camera moves | 1 | fast 3 / all 5 | earlier "camera takes/beats" vs strict background-flow counts |
| 16 | longest static run f | 37 | 0 | background speed < 0.3 px/f at 540 w |
| 17 | largest head % W | 28.2 | 53.24 | strict outer width of the largest head at mid-shot f1595; earlier value was taken at another moment/definition (earlier note: sheriff 28.2 % W f1560 (own row scan x388-693) -> ~55 % W after crash push [sheet est.]; outline not separable from dark background) |
| 17 | longest static run f | 22 | 28 | background speed < 0.3 px/f at 540 w |
| 18 | longest static run f | 24 | 1 | background speed < 0.3 px/f at 540 w |

## Disputed items

### Shot 1 head outline px (analyst 7-9 px at f5 vs verifier ~3.5 px at f140/f5)

**Result:** Both were measuring one side of a VARIABLE-WIDTH stroke. Strict 3-scan values: f5 left 4, right 14, top 12 (top lies on the cap rim, excluded) -> median 9.0 px of two clean scans; mid-shot f142 left 3, right 9, top 8 (cap rim, excluded) -> median 6.0 px; f140 unreadable (a leaf covers the right side of the face; left 2 px only). The left (lit) side line is 2-4 px, the right (shade) side 9-14 px. The verifier's ~3.5 px is the thin side only; the analyst's 7-9 px matches the strict median at f5 (9) but not at mid-shot (6). Strict record: shot 1 outline 6.0 px (f142), with 9.0 px at f5 as a second sample.

**Evidence:** strict_design.py head on full-res frames; debug /root/work/strict/dbg/disp24_h5.png, /root/work/strict/dbg/24_H1.png (f142); 4x scan crops /root/work/strict/dbg/disp24_outline_zoom.png (copied to REC/strict_evidence/). f5 scan colours: right run is one violet-black colour (~#33272d) for 11-12 px, then 2 px brown, then grass.

### Shot 9 head outline px (analyst 6-7, verifier 6.5)

**Result:** Strict: unreadable at both f882 and mid-shot f899 (only 1 clean scan). f882: left 7 px clean; right cheek line runs into the dark tow-truck body (no rise within the window); top is the hat brim. f899: left 6 px clean; right 19 px touches the dark truck (excluded on the zoom crop); top 76 px is the hat brim (rejected, run too long). The single clean left-side values (6-7 px) agree with both earlier figures, but by the strict rule the field is 'unreadable'.

**Evidence:** /root/work/strict/dbg/disp24_h882.png, disp24_h899.png, disp24_outline_zoom.png

### Shot 1 camera move count (analyst 9 vs verifier 4)

**Result:** Strict background flow (LK + 2-pass RANSAC similarity, foreground blob and caption band excluded, 540 w): fast eased moves (> 2 px/f) = 4: f8-53, f96-120, f151-180, f234-258. All moves incl. drifts (> 0.3 px/f, >= 8 f) = 7: the 4 fast moves + drifts f54-95 (0.32-0.40 px/f), f121-150 (0.4-1.4 px/f), f259-283 (0.30-0.34 px/f). Longest static run 47 f (f185-231, 0.09-0.29 px/f; clouds move in-world but the ground does not), static > 45 f = yes. The verifier's 4 = fast moves; the analyst's 9 counted beats incl. drifts (strict all-moves count 7, within 2).

**Evidence:** strict_design.py camera 24_aD73kaL_PtY 1 283 --series (per-frame series in /root/work/strict/24_aD73kaL_PtY_auto.json via run_auto.py); f185-231 cloud motion checked on a 3-frame strip (diff image) - only clouds change.

## Per-shot notes

- **Shot 1**: planter; top scan lies on the cap rim (headwear), excluded. Scans (left, right, top) raw: left 3; right 9; top 8 rejected: excluded by analyst on visual check (). Outer width method: fill width + left and right cheek runs | camera fast runs [[8, 53], [96, 120], [151, 180], [234, 258]]; all moves [(8, 53, 'fast'), (54, 95, 'drift'), (96, 120, 'fast'), (121, 150, 'drift'), (151, 180, 'fast'), (234, 258, 'fast'), (259, 283, 'drift')]; median bg speed 0.97 px/f (top-third 1.80, side strips 0.565)
- **Shot 2**: camera fast runs [[288, 351]]; all moves [(288, 351, 'fast')]; median bg speed 11.21 px/f (top-third 14.03, side strips 11.297)
- **Shot 3**: hi-vis official (largest of two heads; worker on ladder ~smaller). Scans (left, right, top) raw: left 45 rejected: run hits window end; right 39 rejected: colour change inside run (hair/shadow/other object); top 8. Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[379, 430], [459, 477], [483, 495], [501, 503]]; all moves [(371, 378, 'drift'), (379, 430, 'fast'), (431, 439, 'drift'), (459, 477, 'fast'), (483, 495, 'fast'), (501, 503, 'fast'), (504, 515, 'drift')]; median bg speed 2.18 px/f (top-third 3.15, side strips 2.383)
- **Shot 4**: tow driver; top scan on cap rim, excluded. Scans (left, right, top) raw: left 4; right 17; top 16 rejected: excluded by analyst on visual check (colour change inside run (hair/shadow/other object)). Outer width method: fill width + left and right cheek runs | camera fast runs [[524, 550], [564, 608]]; all moves [(524, 550, 'fast'), (551, 563, 'drift'), (564, 608, 'fast'), (609, 657, 'drift')]; median bg speed 2.58 px/f (top-third 3.30, side strips 3.322)
- **Shot 5**: sheriff in car window; face edges against dark interior/hat. Scans (left, right, top) raw: left 101 rejected: run hits window end; right 101 rejected: run hits window end; top 51 rejected: colour change inside run (hair/shadow/other object). Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs []; all moves []; median bg speed 0.17 px/f (top-third 3.72, side strips 0.119)
- **Shot 6**: camera fast runs [[691, 708]]; all moves [(691, 708, 'fast'), (709, 716, 'drift')]; median bg speed 1.06 px/f (top-third 0.55, side strips 0.511)
- **Shot 7**: sheriff CU in car; right side of face in shadow/cut by window frame, fill width is the visible face [uncertain]. Scans (left, right, top) raw: left 119 rejected: run hits window end; right 119 rejected: run hits window end; top 32 rejected: colour change inside run (hair/shadow/other object). Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[756, 784], [795, 798]]; all moves [(734, 755, 'drift'), (756, 784, 'fast'), (785, 794, 'drift'), (795, 798, 'fast'), (799, 815, 'drift')]; median bg speed 1.39 px/f (top-third 2.64, side strips 1.306)
- **Shot 8**: sheriff seen from behind through the car window: hat only, no head fill visible; head unreadable | camera fast runs [[817, 829], [843, 860]]; all moves [(817, 829, 'fast'), (830, 842, 'drift'), (843, 860, 'fast')]; median bg speed 4.23 px/f (top-third 4.62, side strips 3.533)
- **Shot 9**: cap height from f906 caption 'grabs' (mid-frame caption 'furious,' has no capital/h,t,l,k,b,d, or only 'f') | sheriff; right cheek line touches the dark tow-truck body, excluded; top is the hat brim (tool rejects, run too long). Scans (left, right, top) raw: left 6; right 19 rejected: excluded by analyst on visual check (); top 76 rejected: run too long. Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[862, 884], [892, 923], [929, 932]]; all moves [(862, 884, 'fast'), (892, 923, 'fast'), (929, 932, 'fast')]; median bg speed 8.87 px/f (top-third 8.90, side strips 7.926)
- **Shot 10**: cap height from f1000 caption 'truck' (mid-frame caption 'guy' has no capital/h,t,l,k,b,d, or only 'f') | tow guy seen from behind (cap + hair), no face fill: head unreadable | camera fast runs [[940, 944], [951, 1037], [1046, 1061]]; all moves [(940, 944, 'fast'), (951, 1037, 'fast'), (1046, 1061, 'fast'), (1062, 1069, 'drift')]; median bg speed 4.34 px/f (top-third 12.67, side strips 3.898)
- **Shot 11**: cap height from f1085 caption 'his' (mid-frame caption 'cruiser's' has no capital/h,t,l,k,b,d, or only 'f') | mechanic; top scan on cap rim excluded; right cheek touches orange hair (tool rejects). Scans (left, right, top) raw: left 11; right 56 rejected: run hits window end; top 11 rejected: excluded by analyst on visual check (). Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs []; all moves [(1071, 1090, 'drift'), (1103, 1122, 'drift')]; median bg speed 0.57 px/f (top-third 1.27, side strips 0.9)
- **Shot 12**: sheriff through car window, partly occluded by the window pillar: fill width is the visible part only. Scans (left, right, top) raw: left 22 rejected: dark run starts > 6 px outside the fill edge; right 25 rejected: run too long; top 5 rejected: run too long. Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[1124, 1206]]; all moves [(1124, 1206, 'fast')]; median bg speed 3.58 px/f (top-third 5.73, side strips 9.15)
- **Shot 13**: camera fast runs [[1208, 1211], [1269, 1300]]; all moves [(1208, 1211, 'fast'), (1212, 1221, 'drift'), (1229, 1240, 'drift'), (1259, 1268, 'drift'), (1269, 1300, 'fast')]; median bg speed 1.11 px/f (top-third 4.74, side strips 1.146)
- **Shot 14**: camera fast runs [[1347, 1366]]; all moves [(1309, 1346, 'drift'), (1347, 1366, 'fast')]; median bg speed 1.10 px/f (top-third 1.88, side strips 0.936)
- **Shot 15**: camera fast runs [[1372, 1407], [1420, 1437]]; all moves [(1372, 1407, 'fast'), (1408, 1419, 'drift'), (1420, 1437, 'fast'), (1438, 1473, 'drift')]; median bg speed 1.73 px/f (top-third 1.74, side strips 4.635)
- **Shot 16**: camera fast runs [[1478, 1484], [1497, 1521], [1535, 1552]]; all moves [(1478, 1484, 'fast'), (1485, 1496, 'drift'), (1497, 1521, 'fast'), (1522, 1534, 'drift'), (1535, 1552, 'fast')]; median bg speed 2.03 px/f (top-third 1.85, side strips 2.266)
- **Shot 17**: sheriff lit by dashboard glow; outline merges with the dark cab. Scans (left, right, top) raw: left 119 rejected: run hits window end; right 119 rejected: run hits window end; top 119 rejected: run hits window end. Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[1569, 1588]]; all moves [(1555, 1568, 'drift'), (1569, 1588, 'fast')]; median bg speed 0.28 px/f (top-third 1.02, side strips 2.138)
- **Shot 18**: camera fast runs [[1694, 1718]]; all moves [(1640, 1693, 'drift'), (1694, 1718, 'fast'), (1719, 1741, 'drift')]; median bg speed 0.83 px/f (top-third 0.87, side strips 0.952)
- **Shot 19**: camera fast runs [[1746, 1754]]; all moves [(1746, 1754, 'fast')]; median bg speed 6.90 px/f (top-third 7.69, side strips 0.206)
- **Shot 20**: camera fast runs [[1756, 1763]]; all moves [(1756, 1763, 'fast')]; median bg speed 0.46 px/f (top-third 0.21, side strips 0.496)
