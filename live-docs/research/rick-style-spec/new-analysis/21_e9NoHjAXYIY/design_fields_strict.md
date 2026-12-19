# Strict design fields: 21_e9NoHjAXYIY

Method: `_tools/strict_design.py` (unchanged) + `_agent-prompts/verify-definitions.md`. These values supersede the earlier per-shot values for these fields. Frame numbers are 1-based. Shot ranges are the clean (unblended) frames from joins.verified.csv.

Conventions: mid-shot frame of the clean range (joins.verified.csv); alternative frame only when the mid frame has no character / the head is occluded; head = largest real head chosen by eye (all candidates measured, largest fill kept), bbox given to the tool, every scan checked on a 4x zoom crop, scans on headwear/hair/adjacent objects/neighbouring heads excluded with --exclude (never typed in); captions whose only tall letter is f are swapped for the nearest caption in the shot with a capital or h,t,l,k,b,d; shot size by strict outer head width: CU >= 35 % W, MS 15-35 % W, WS < 15 % W.

| shot | frames | frame | cap px (frame) | base %H | caption (words) | head outer px / %W (frame) | fill %W | size | outline scans L,R,T | outline px | luma | cam fast / all | longest static f | static>45 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1-37 | 19 | 54.0 | 71.67 | the (1) | 347 / 32.13 | 32.13 | MS | x,x,x | unreadable | 0.335 | 1 / 1 | 0 | no |
| 2 | 38-99 | 68 | 54.0 | 71.67 | behind (1) | 106 / 9.81 | 9.81 | WS | 3,x,x | unreadable | 0.544 | 2 / 2 | 7 | no |
| 3 | 100-142 | 121 | 54.0 | 71.67 | into his bumper. (3) | 167 / 15.46 | 15.46 | MS | x,10,x | unreadable | 0.501 | 1 / 1 | 16 | no |
| 4 | 150-209 | 179 | 54.0 | 71.67 | his neck (2) | 98 / 9.07 | 7.96 | WS | 5,3,x | 4.0 | 0.462 | 0 / 1 | 18 | no |
| 5 | 210-305 | 257 | 55.0 | 71.67 | behind (1) | 186 / 17.22 | 14.72 | MS | 7,15,x | 11.0 | 0.525 | 2 / 2 | 13 | no |
| 6 | 316-387 | 351 | 53.5 (f338) | 71.67 | insurance (1) | 100 / 9.26 | 9.26 | WS | x,x,x | unreadable | 0.466 | 1 / 1 | 24 | no |
| 7 | 388-479 | 433 | 54.0 | 71.67 | check (1) | 132 / 12.22 | 12.22 | WS | x,x,9 | unreadable | 0.560 | 2 / 3 | 7 | no |
| 8 | 486-556 | 521 | 54.0 (f515) | 71.67 | again (1) | 140 / 12.96 | 12.96 | WS | x,x,x | unreadable | 0.480 | 1 / 1 | 0 | no |
| 9 | 563-829 | 696 | 54.0 | 71.67 | little (1) | 84 / 7.78 | 7.78 | WS | x,2,x | unreadable | 0.304 | 1 / 2 | 2 | no |
| 10 | 839-884 | 861 | 54.5 (f867) | 71.67 | in so (2) | 172 / 15.93 | 15.93 | MS | 5,x,x | unreadable | 0.457 | 1 / 3 | 10 | no |
| 11 | 885-964 | 924 | 54.0 | 71.67 | crash (1) | 153 / 14.17 (f950) | 14.17 | WS | x,12,x | unreadable | 0.266 | 1 / 1 | 12 | no |
| 12 | 973-1101 | 1037 | 56.0 | 71.67 | Sir, (1) | 363 / 33.61 | 33.61 | MS | x,x,x | unreadable | 0.525 | 1 / 2 | 75 | yes |
| 13 | 1102-1161 | 1131 | 54.0 | 71.67 | really weak (2) | 325 / 30.09 | 30.09 | MS | x,x,x | unreadable | 0.382 | 1 / 2 | 23 | no |
| 14 | 1162-1307 | 1234 | 53.0 | 71.67 | counting (1) | 172 / 15.93 | 15.93 | MS | 14,x,x | unreadable | 0.195 | 1 / 3 | 20 | no |
| 15 | 1314-1398 | 1356 | 54.0 | 71.67 | picks a (2) | 241 / 22.31 | 22.31 | MS | x,x,x | unreadable | 0.269 | 2 / 2 | 11 | no |
| 16 | 1407-1497 | 1452 | 53.5 (f1446) | 71.67 | comes (1) | 119 / 11.02 | 10.09 | WS | 3,4,x | 3.5 | 0.325 | 1 / 3 | 13 | no |
| 17 | 1507-1657 | 1582 | 53.5 | 71.67 | He just (2) | 284 / 26.3 | 26.3 | MS | x,x,x | unreadable | 0.296 | 1 / 3 | 67 | yes |
| 18 | 1658-1685 | 1671 | 55.0 (f1677) | 71.67 | a camera (2) | 622 / 57.59 | 57.59 | CU | x,x,x | unreadable | 0.406 | 0 / 0 | 27 | no |
| 19 | 1698-1802 | 1750 | 54.5 | 71.67 | braking (1) | no character / no character | no character | - | - | no character | 0.466 | 1 / 1 | 35 | no |
| 20 | 1808-1867 | 1837 | 54.5 | 71.67 | dashcam (1) | 435 / 40.28 | 38.43 | CU | 8,10,x | 9.0 | 0.549 | 0 / 1 | 31 | no |

Scan values: x = scan not clean (reason in the notes). Outline px = median of clean scans; fewer than 2 clean scans = unreadable. When the outline is unreadable the outer width equals the fill width (a lower bound).

## Summary (#21)

- **Cap height:** 53-56 px (median 54) over 20 shots. h/t/l/capital glyphs measure 53-55 px; round tops overshoot: S of 'Sir,' 56, f 56-57. Shot 6 mid caption 'insurance' has no ascender and the next caption 'for' has only f, so 'their' (f338) was used; shot 10 'fast,' includes f (t alone 53). Baseline y 1376 = 71.67 % H in every shot. The earlier table (39-55, median 41) mostly measured x-heights.
- **Outline:** readable in 4 of 19 measured heads:
  - WS: f179 4.0 px (4.1 % of the 98 px outer width); f1452 3.5 px (2.9 % of 119 px).
  - MS: f257 11.0 px (lit 7 / shade 15; 5.9 % of 186 px).
  - CU: f1837 9.0 px (8 / 10; 2.1 % of 435 px).
  - Unreadable elsewhere: hair framing the face (shots 1, 6, 12, 13, 17, 18), windows, glass and car interiors (2, 3, 8, 9, 15), cash and bills (10), earbuds and phones (13, 15, 17).
- **Head % W by shot size** (strict outer width, which equals the fill width when the outline is unreadable):
  - CU: 40.3 (f1837), 57.6 (f1671).
  - MS: 15.5, 15.9, 15.9, 17.2, 22.3, 26.3, 30.1, 32.1, 33.6.
  - WS: 7.8-14.2 (8 shots).
  - Shot 19 has no character.
- **Camera:** fast moves 0-2 per shot, all moves 0-3. Static > 45 f only in shot 12 (75 f, office) and shot 17 (67 f, quiet driver); the dashcam shots 18/19 have runs of 27/35 f. Shot 9 is NOT static (see disputes).
- **Mean luma:** 0.195-0.560.


## Values that differ from the earlier analysis (analysis.md section 5 / pacing.json)

| shot | field | old | new | why |
|---|---|---|---|---|
| 1 | outline px | 12 | unreadable | 3-scan strict median; scans ['x', 'x', 'x'] |
| 1 | cap height px | 43 (f19) | 54.0 | tallest-third capital/ascender (white fill rows) at f19; earlier values below ~45 px are x-heights or clipped masks |
| 1 | camera moves | 4 camera events (pacing.json) | fast 1 / all 1 | earlier figure counts motion onsets/bursts ("events"); strict counts background-flow moves |
| 2 | cap height px | 49 (f68) | 54.0 | tallest-third capital/ascender (white fill rows) at f68; earlier values below ~45 px are x-heights or clipped masks |
| 3 | largest head % W | 10 | 15.46 | strict outer width (= fill when outline unreadable) of the largest head at f121; earlier value was a blob / grid estimate, or another moment of the shot |
| 3 | cap height px | 40 (f123) | 54.0 | tallest-third capital/ascender (white fill rows) at f121; earlier values below ~45 px are x-heights or clipped masks |
| 4 | outline px | none recorded | 4.0 | scans [5, 3, 'x'] |
| 4 | cap height px | 40 (f178) | 54.0 | tallest-third capital/ascender (white fill rows) at f179; earlier values below ~45 px are x-heights or clipped masks |
| 5 | largest head % W | 22 | 17.22 | strict outer width (= fill when outline unreadable) of the largest head at f257; earlier value was a blob / grid estimate, or another moment of the shot |
| 5 | cap height px | 55 (f260), 45 (f300) | 55.0 | tallest-third capital/ascender (white fill rows) at f257; earlier values below ~45 px are x-heights or clipped masks |
| 5 | camera moves | 5 camera events (pacing.json) | fast 2 / all 2 | earlier figure counts motion onsets/bursts ("events"); strict counts background-flow moves |
| 6 | cap height px | 41 (f349) | 53.5 | tallest-third capital/ascender (white fill rows) at f338; earlier values below ~45 px are x-heights or clipped masks |
| 7 | largest head % W | 17 | 12.22 | strict outer width (= fill when outline unreadable) of the largest head at f433; earlier value was a blob / grid estimate, or another moment of the shot |
| 7 | cap height px | 41 (f435), 40 (f470) | 54.0 | tallest-third capital/ascender (white fill rows) at f433; earlier values below ~45 px are x-heights or clipped masks |
| 7 | camera static > 45 f | yes (50 still frames) | no (longest 7 f) | background flow (foreground blob and caption band excluded) < 0.3 px/f; the earlier still-frame count was a global/subject-locked measure |
| 8 | cap height px | 44 (f521) | 54.0 | tallest-third capital/ascender (white fill rows) at f515; earlier values below ~45 px are x-heights or clipped masks |
| 8 | camera moves | 5 camera events (pacing.json) | fast 1 / all 1 | earlier figure counts motion onsets/bursts ("events"); strict counts background-flow moves |
| 9 | cap height px | 53 (f600), 53 (f700), 41 (f800) | 54.0 | tallest-third capital/ascender (white fill rows) at f696; earlier values below ~45 px are x-heights or clipped masks |
| 9 | camera static > 45 f | yes (191 still frames) | no (longest 2 f) | background flow (foreground blob and caption band excluded) < 0.3 px/f; the earlier still-frame count was a global/subject-locked measure |
| 9 | camera moves | 9 camera events (pacing.json) | fast 1 / all 2 | earlier figure counts motion onsets/bursts ("events"); strict counts background-flow moves |
| 10 | cap height px | 39 (f860) | 54.5 | tallest-third capital/ascender (white fill rows) at f867; earlier values below ~45 px are x-heights or clipped masks |
| 11 | cap height px | 41 (f925), 40 (f950) | 54.0 | tallest-third capital/ascender (white fill rows) at f924; earlier values below ~45 px are x-heights or clipped masks |
| 11 | camera moves | 6 camera events (pacing.json) | fast 1 / all 1 | earlier figure counts motion onsets/bursts ("events"); strict counts background-flow moves |
| 12 | outline px | 14 | unreadable | 3-scan strict median; scans ['x', 'x', 'x'] |
| 12 | cap height px | 39 (f1030), 52 (f1085) | 56.0 | tallest-third capital/ascender (white fill rows) at f1037; earlier values below ~45 px are x-heights or clipped masks |
| 13 | outline px | 16 | unreadable | 3-scan strict median; scans ['x', 'x', 'x'] |
| 13 | camera moves | 4 camera events (pacing.json) | fast 1 / all 2 | earlier figure counts motion onsets/bursts ("events"); strict counts background-flow moves |
| 14 | outline px | 13 | unreadable | 3-scan strict median; scans [14, 'x', 'x'] |
| 14 | cap height px | 66 (f1200), 55 (f1270) | 53.0 | tallest-third capital/ascender (white fill rows) at f1234; earlier values below ~45 px are x-heights or clipped masks |
| 14 | camera static > 45 f | yes (114 still frames) | no (longest 20 f) | background flow (foreground blob and caption band excluded) < 0.3 px/f; the earlier still-frame count was a global/subject-locked measure |
| 15 | cap height px | 40 (f1350) | 54.0 | tallest-third capital/ascender (white fill rows) at f1356; earlier values below ~45 px are x-heights or clipped masks |
| 15 | camera moves | 4 camera events (pacing.json) | fast 2 / all 2 | earlier figure counts motion onsets/bursts ("events"); strict counts background-flow moves |
| 16 | largest head % W | 7 | 11.02 | strict outer width (= fill when outline unreadable) of the largest head at f1452; earlier value was a blob / grid estimate, or another moment of the shot |
| 16 | outline px | none recorded | 3.5 | scans [3, 4, 'x'] |
| 16 | cap height px | 40 (f1450) | 53.5 | tallest-third capital/ascender (white fill rows) at f1446; earlier values below ~45 px are x-heights or clipped masks |
| 17 | largest head % W | 29.7 | 26.3 | strict outer width (= fill when outline unreadable) of the largest head at f1582; earlier value was a blob / grid estimate, or another moment of the shot |
| 17 | cap height px | 49 (f1540), 41 (f1620) | 53.5 | tallest-third capital/ascender (white fill rows) at f1582; earlier values below ~45 px are x-heights or clipped masks |
| 18 | outline px | 15 | unreadable | 3-scan strict median; scans ['x', 'x', 'x'] |
| 18 | cap height px | 40 (f1675) | 55.0 | tallest-third capital/ascender (white fill rows) at f1677; earlier values below ~45 px are x-heights or clipped masks |
| 18 | camera | static dashcam | fast 0 / all 0, longest static 27 f | strict background flow |
| 19 | cap height px | 43 (f1740) | 54.5 | tallest-third capital/ascender (white fill rows) at f1750; earlier values below ~45 px are x-heights or clipped masks |
| 19 | camera | static dashcam | fast 1 / all 1, longest static 35 f | strict background flow |
| 20 | outline px | 14 | 9.0 | 3-scan strict median; scans [8, 10, 'x'] |
| 20 | cap height px | 49 (f1840) | 54.5 | tallest-third capital/ascender (white fill rows) at f1837; earlier values below ~45 px are x-heights or clipped masks |

## Disputed items

### Shot 1 caption cap height (analyst 43 px vs verifier 53 px)

**Result:** Strict cap height = 54.0 px at mid-shot f19 ('the': t and h both 54 px white-fill rows; x-height ref 41 px; baseline y 1376 = 71.67 % H). f18 gives the same 54/54. The verifier's 53 is confirmed (1 px difference = row counting); the analyst's 43 matches neither the ascender (54) nor the x-height (41) and is superseded.

**Evidence:** strict_design.py cap on full-res f19 and f18; debug /root/work/strict/dbg/21_cap19.png, disp21_cap18.png; caption crop sheet strict_evidence/cap_21.jpg.

### Shot 1 largest head width (analyst 33 % W fill vs verifier 36.7 % W outer)

**Result:** Strict at f19 (hero driver, bbox 80,380-500,760): fill width 347 px = 32.13 % W (x 114-459, widest row y 571). The outline is unreadable (see next item), so the strict outer width = fill width = 32.13 % W, a lower bound. The analyst's 33 % (357 px) is the fill-only width (within 1 pt of strict); the verifier's 36.7 % (x 92-488) adds the left hair edge and the right dark run and cannot be reproduced under the strict outline rule. Shot size MS either way (15-35 % W).

**Evidence:** strict_evidence/21_H1.png (debug), heads21.json / 21_e9NoHjAXYIY_heads.json key 1; review montage strict_evidence/r21a.jpg (row 1).

### Shot 1 head outline (analyst 12 px by eye vs verifier 26 px on slanted cheek/chin scans)

**Result:** Strict outline = unreadable at f19 (0 clean scans). Left scan (y 574) runs 114 px into the brown hair; top scan (x 309) runs 64 px through hair (colour change). Right cheek scan at the widest row (y 574, edge near vertical there): dark run 25 px (luma 0-30, violet-black RGB ~(42,24,30)) then a 2-px blend into the blue window; the tool rejects it because 3 inner pixels (1 ringing pixel at the inner edge, 2 blend pixels at the outer edge) differ by > 35 RGB from the run colour. So no strict median exists; the single raw horizontal right-cheek run (25 px) supports the verifier's magnitude (22-28 px) and contradicts the analyst's ~12 px, but it is one side only (shade side; #24 showed lit/shade sides differ 3-4x).

**Evidence:** 21_e9NoHjAXYIY_heads.json key 1 raw scans; luma profile across the right cheek printed in the run log; zoom strict_evidence/f19right.png and r21a.jpg.

### Shot 9 camera static > 45 frames (analyst yes, 191 still frames; verifier no, background parallax)

**Result:** Strict: NO. Background flow (LK + 2-pass RANSAC similarity, largest moving foreground blob = the car pair and the caption band excluded) over f563-829: median 5.49 px/f at 540 w (top third 6.14, side strips 3.52); only 5 of 266 frame pairs are < 0.3 px/f; longest static run 2 f. Moves: 1 fast eased move f631-829 (tracking 9-13 px/f) + 1 drift f564-630 (0.6-2 px/f) = fast 1 / all 2. The verifier is confirmed; the analyst's 191 'still' frames measured the camera relative to the cars that travel with it.

**Evidence:** strict_design.py camera 21_e9NoHjAXYIY 563 829 --series (series in strict_evidence/21_e9NoHjAXYIY_auto.json shot 9).

## Per-shot notes

- **Shot 1**: cap glyphs: tallest-third heights [54], x-height ref 41 px, 3 glyphs | head bbox [80, 380, 500, 760] at f19: hero driver; left edge on brown hair, right cheek line runs into the dark door pillar, top is hair. Scans (left, right, top) raw: left 114 rejected: run hits window end / frame edge; right 25 rejected: colour change inside run (hair/shadow/other object); top 64 rejected: colour change inside run (hair/shadow/other object). Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[5, 37]]; all moves [(5, 37, 'fast')]; median bg speed 3.75 px/f (top-third 3.309, side strips 5.65)
- **Shot 2**: cap glyphs: tallest-third heights [54, 54], x-height ref 40 px, 6 glyphs | head bbox [940, 850, 1080, 970] at f68: red-car driver in the car window [uncertain: fill leaks into the white window frame, face partly hidden by the pillar]; SUV driver smaller. Scans (left, right, top) raw: left 3; right None rejected: frame edge; top 21 rejected: run too long. Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | tool flag: fill touches the grown search box (leak) [uncertain] | camera fast runs [[39, 53], [59, 86]]; all moves [(39, 53, 'fast'), (59, 86, 'fast')]; median bg speed 2.39 px/f (top-third 1.448, side strips 2.57)
- **Shot 3**: cap glyphs: tallest-third heights [54, 54, 53], x-height ref 40 px, 14 glyphs | head bbox [350, 280, 510, 440] at f121: SUV driver behind windscreen; top scan lies on the brown hair fringe (excluded); left on dark seat. Scans (left, right, top) raw: left 57 rejected: run hits window end; right 10; top 5 rejected: excluded by analyst on visual check (). Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[121, 136]]; all moves [(121, 136, 'fast')]; median bg speed 0.28 px/f (top-third 0.04, side strips 0.279)
- **Shot 4**: cap glyphs: tallest-third heights [54, 54], x-height ref 40 px, 7 glyphs | head bbox [350, 520, 470, 640] at f179: hero standing on the road; top on hair. Scans (left, right, top) raw: left 5; right 3; top 14 rejected: run too long. Outer width method: fill width + left and right cheek runs | camera fast runs []; all moves [(151, 191, 'drift')]; median bg speed 1.25 px/f (top-third 0.349, side strips 0.502)
- **Shot 5**: cap glyphs: tallest-third heights [55, 55], x-height ref 40 px, 6 glyphs | head bbox [240, 800, 400, 980] at f257: green-shirt victim (larger than the slumped hero 12.4 %); top scan on orange hair (excluded). Scans (left, right, top) raw: left 7; right 15; top 6 rejected: excluded by analyst on visual check (). Outer width method: fill width + left and right cheek runs | tool flag: fill touches the grown search box (leak) [uncertain] | camera fast runs [[223, 255], [275, 291]]; all moves [(223, 255, 'fast'), (275, 291, 'fast')]; median bg speed 2.47 px/f (top-third 3.804, side strips 2.469)
- **Shot 6**: cap height from f338 caption 'their' (mid-frame caption 'insurance' has no capital/h,t,l,k,b,d, or only 'f') | f363 'for' (57 px, only tall letter is f) skipped; nearest caption with an ascender is 'their' (f334-341) | cap glyphs: tallest-third heights [54, 53], x-height ref 40 px, 5 glyphs | head bbox [190, 960, 310, 1090] at f351: hero in sunglasses (100 px) vs agent 93 px; all scans on hair / dark suit. Scans (left, right, top) raw: left 33 rejected: run hits window end; right 34 rejected: run hits window end; top 13 rejected: colour change inside run (hair/shadow/other object). Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[317, 356]]; all moves [(317, 356, 'fast')]; median bg speed 2.64 px/f (top-third 1.713, side strips 2.954)
- **Shot 7**: cap glyphs: tallest-third heights [54, 54], x-height ref 41 px, 5 glyphs | head bbox [180, 770, 320, 940] at f433: hero on gurney; agent 8.4 % smaller [uncertain: fill shape notched at top right by hair]. Scans (left, right, top) raw: left 45 rejected: run hits window end; right None rejected: low contrast; top 9. Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | tool flag: fill touches the grown search box (leak) [uncertain] | camera fast runs [[411, 430], [455, 469]]; all moves [(411, 430, 'fast'), (431, 454, 'drift'), (455, 469, 'fast')]; median bg speed 0.36 px/f (top-third 0.626, side strips 0.317)
- **Shot 8**: cap height from f515 caption 'he does it' (mid-frame caption 'again' has no capital/h,t,l,k,b,d, or only 'f') | cap glyphs: tallest-third heights [55, 54, 54], x-height ref 40 px, 8 glyphs | head bbox [95, 880, 230, 1050] at f521: red-car driver behind the side glass [uncertain: fill leaks]. Scans (left, right, top) raw: left 48 rejected: run hits window end; right None rejected: low contrast; top None rejected: inside of scan is not head fill. Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | tool flag: fill touches the grown search box (leak) [uncertain] | camera fast runs [[487, 556]]; all moves [(487, 556, 'fast')]; median bg speed 7.68 px/f (top-third 9.789, side strips 4.029)
- **Shot 9**: cap glyphs: tallest-third heights [54, 54], x-height ref 40 px, 5 glyphs | head bbox [730, 810, 860, 930] at f696: teal-car driver behind the windscreen (largest head). Scans (left, right, top) raw: left 29 rejected: run hits window end; right 2; top None rejected: low contrast. Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[631, 829]]; all moves [(564, 630, 'drift'), (631, 829, 'fast')]; median bg speed 5.49 px/f (top-third 6.141, side strips 3.522)
- **Shot 10**: cap height from f867 caption 'fast,' (mid-frame caption 'in so' has no capital/h,t,l,k,b,d, or only 'f') | 'fast,' contains f and t: tallest third = f 56 + t 53 (f overshoot lifts the median by ~1.5 px; t alone 53) | cap glyphs: tallest-third heights [56, 53], x-height ref 41 px, 5 glyphs | head bbox [540, 570, 700, 800] at f861: hero on the cash pile; right cheek against bills, top on hair. Scans (left, right, top) raw: left 5; right 22 rejected: dark run starts > 6 px outside the fill edge; top 45 rejected: colour change inside run (hair/shadow/other object). Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | tool flag: fill touches the grown search box (leak) [uncertain] | camera fast runs [[840, 855]]; all moves [(840, 855, 'fast'), (856, 863, 'drift'), (874, 884, 'drift')]; median bg speed 0.71 px/f (top-third 1.567, side strips 0.407)
- **Shot 11**: cap glyphs: tallest-third heights [54], x-height ref 41 px, 5 glyphs | head bbox [110, 740, 285, 915] at f950: hero by the crashed car (alt frame: mid f924 shows only an empty steering wheel in the green car, no character). Scans (left, right, top) raw: left 34 rejected: colour change inside run (hair/shadow/other object); right 12; top 47 rejected: colour change inside run (hair/shadow/other object). Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[895, 946]]; all moves [(895, 946, 'fast')]; median bg speed 4.79 px/f (top-third 2.203, side strips 4.077)
- **Shot 12**: capital S of 'Sir,' is round-topped (56 px overshoot) | cap glyphs: tallest-third heights [56], x-height ref 40 px, 4 glyphs | head bbox [330, 700, 700, 1000] at f1037: agent at desk; black bob hair around the whole face. Scans (left, right, top) raw: left 55 rejected: colour change inside run (hair/shadow/other object); right 35 rejected: colour change inside run (hair/shadow/other object); top 66 rejected: colour change inside run (hair/shadow/other object). Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | tool flag: fill touches the grown search box (leak) [uncertain] | camera fast runs [[976, 1015]]; all moves [(976, 1015, 'fast'), (1016, 1026, 'drift')]; median bg speed 0.09 px/f (top-third 0.068, side strips 0.051)
- **Shot 13**: cap glyphs: tallest-third heights [54, 54, 54], x-height ref 40 px, 10 glyphs | head bbox [300, 790, 720, 1110] at f1131: hero in pool; left cheek line touches brown hair, right cheek touches the phone (both excluded); top on sunglasses/hair. Scans (left, right, top) raw: left 19 rejected: excluded by analyst on visual check (); right 3 rejected: excluded by analyst on visual check (); top 20 rejected: colour change inside run (hair/shadow/other object). Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[1107, 1129]]; all moves [(1107, 1129, 'fast'), (1130, 1138, 'drift')]; median bg speed 1.08 px/f (top-third 1.219, side strips 1.337)
- **Shot 14**: cap glyphs: tallest-third heights [53], x-height ref 40 px, 8 glyphs | head bbox [490, 880, 660, 1100] at f1234: sweating victim (172 px) vs cop 149 px outer. Scans (left, right, top) raw: left 14; right 4 rejected: dark run starts > 6 px outside the fill edge; top 59 rejected: run hits window end. Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[1182, 1213]]; all moves [(1182, 1213, 'fast'), (1214, 1245, 'drift'), (1266, 1290, 'drift')]; median bg speed 0.76 px/f (top-third 1.911, side strips 0.728)
- **Shot 15**: cap glyphs: tallest-third heights [54], x-height ref 40 px, 6 glyphs | head bbox [390, 790, 640, 1050] at f1356: quiet driver behind glass; right scan on the earbud (excluded). Scans (left, right, top) raw: left 83 rejected: run hits window end; right 5 rejected: excluded by analyst on visual check (); top 83 rejected: run hits window end. Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[1317, 1371], [1384, 1394]]; all moves [(1317, 1371, 'fast'), (1384, 1394, 'fast')]; median bg speed 9.11 px/f (top-third 10.477, side strips 7.657)
- **Shot 16**: cap height from f1446 caption 'out he' (mid-frame caption 'comes' has no capital/h,t,l,k,b,d, or only 'f') | cap glyphs: tallest-third heights [54, 53], x-height ref 41 px, 5 glyphs | head bbox [165, 800, 300, 940] at f1452: hero stepping out of the car (tiny); top on goggles. Scans (left, right, top) raw: left 3; right 4; top 9 rejected: colour change inside run (hair/shadow/other object). Outer width method: fill width + left and right cheek runs | camera fast runs [[1430, 1476]]; all moves [(1408, 1429, 'drift'), (1430, 1476, 'fast'), (1477, 1484, 'drift')]; median bg speed 2.07 px/f (top-third 4.402, side strips 2.111)
- **Shot 17**: cap glyphs: tallest-third heights [54, 53], x-height ref 41 px, 6 glyphs | head bbox [60, 820, 450, 1150] at f1582: quiet driver; left scan on the white earbud, top on the hair fringe (both excluded); right on hair. Scans (left, right, top) raw: left 5 rejected: excluded by analyst on visual check (); right 53 rejected: colour change inside run (hair/shadow/other object); top 13 rejected: excluded by analyst on visual check (). Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[1589, 1634]]; all moves [(1575, 1588, 'drift'), (1589, 1634, 'fast'), (1635, 1646, 'drift')]; median bg speed 0.19 px/f (top-third 0.302, side strips 0.217)
- **Shot 18**: cap height from f1677 caption 'and' (mid-frame caption 'a camera' has no capital/h,t,l,k,b,d, or only 'f') | cap glyphs: tallest-third heights [55], x-height ref 41 px, 3 glyphs | head bbox [170, 650, 910, 1290] at f1671: hero CU (dashcam); right cheek line runs into the brown hair (excluded), left/top on hair. Scans (left, right, top) raw: left 118 rejected: run hits window end; right 28 rejected: excluded by analyst on visual check (); top 94 rejected: colour change inside run (hair/shadow/other object). Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs []; all moves []; median bg speed 0.04 px/f (top-third 0.0, side strips 0.0)
- **Shot 19**: cap glyphs: tallest-third heights [55, 54], x-height ref 40 px, 7 glyphs | no character (car on the road ahead) | camera fast runs [[1747, 1749]]; all moves [(1747, 1749, 'fast')]; median bg speed 0.18 px/f (top-third 0.0, side strips 0.196)
- **Shot 20**: cap glyphs: tallest-third heights [55, 54], x-height ref 41 px, 7 glyphs | head bbox [560, 690, 960, 1230] at f1837: driver; top on hair. Scans (left, right, top) raw: left 8; right 10; top 119 rejected: run hits window end. Outer width method: fill width + left and right cheek runs | camera fast runs []; all moves [(1809, 1836, 'drift')]; median bg speed 0.13 px/f (top-third 0.185, side strips 0.055)
