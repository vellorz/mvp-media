# Strict design fields: 23_TRUkQ1wbV2E

Method: `_tools/strict_design.py` (unchanged) + `_agent-prompts/verify-definitions.md`. These values supersede the earlier per-shot values for these fields. Frame numbers are 1-based. Shot ranges are the clean (unblended) frames from joins.verified.csv.

Conventions: mid-shot frame of the clean range (joins.verified.csv); alternative frame only when the mid frame has no character / the head is occluded; head = largest real head chosen by eye (all candidates measured, largest fill kept), bbox given to the tool, every scan checked on a 4x zoom crop, scans on headwear/hair/adjacent objects/neighbouring heads excluded with --exclude (never typed in); captions whose only tall letter is f are swapped for the nearest caption in the shot with a capital or h,t,l,k,b,d; shot size by strict outer head width: CU >= 35 % W, MS 15-35 % W, WS < 15 % W.

| shot | frames | frame | cap px (frame) | base %H | caption (words) | head outer px / %W (frame) | fill %W | size | outline scans L,R,T | outline px | luma | cam fast / all | longest static f | static>45 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1-60 | 30 | 53.5 | 71.67 | with (1) | no character / no character | no character | - | - | no character | 0.177 | 2 / 4 | 1 | no |
| 2 | 61-276 | 168 | 54.0 | 71.67 | vanish (1) | 278 / 25.74 | 23.52 | MS | 7,15,x | 11.0 | 0.345 | 5 / 6 | 31 | no |
| 3 | 277-321 | 299 | 54.0 | 71.67 | called (1) | 357 / 33.06 | 33.06 | MS | x,x,x | unreadable | 0.281 | 1 / 2 | 21 | no |
| 4 | 322-483 | 402 | 54.0 | 71.67 | rock. (1) | 243 / 22.5 | 20.37 | MS | 15,5,x | 10.0 | 0.514 | 2 / 3 | 2 | no |
| 5 | 484-566 | 525 | 54.5 | 71.67 | bucks (1) | 404 / 37.41 | 37.41 | CU | 12,x,x | unreadable | 0.357 | 1 / 3 | 11 | no |
| 6 | 574-644 | 609 | 54.0 | 71.67 | rolls (1) | 123 / 11.39 | 10.19 | WS | 3,8,x | 5.5 | 0.511 | 3 / 4 | 0 | no |
| 7 | 645-736 | 690 | 55.0 | 71.67 | beam. (1) | 213 / 19.72 | 19.72 | MS | x,x,2 | unreadable | 0.478 | 2 / 3 | 4 | no |
| 8 | 737-824 | 780 | 54.0 | 71.67 | He (1) | 349 / 32.31 | 32.31 | MS | x,x,x | unreadable | 0.422 | 2 / 4 | 0 | no |
| 9 | 825-866 | 845 | 53.0 (f839) | 71.67 | a pan (2) | 317 / 29.35 | 29.35 | MS | x,x,x | unreadable | 0.364 | 1 / 2 | 0 | no |
| 10 | 867-930 | 898 | 53.0 | 71.67 | spin to (2) | no character / no character | no character | - | - | no character | 0.403 | 1 / 2 | 0 | no |
| 11 | 931-1004 | 967 | 55.5 (f973) | 71.67 | every (1) | no character / no character | no character | - | - | no character | 0.137 | 1 / 1 | 1 | no |
| 12 | 1010-1037 | 1023 | 54.0 | 71.67 | shot (1) | no character / no character | no character | - | - | no character | 0.376 | 1 / 2 | 7 | no |
| 13 | 1044-1070 | 1057 | 54.0 | 71.67 | into the wall, (3) | 396 / 36.67 | 34.17 | CU | 14,9,x | 11.5 | 0.395 | 0 / 1 | 0 | no |
| 14 | 1071-1295 | 1183 | 54.0 | 71.67 | wall? (1) | 399 / 36.94 | 34.17 | CU | 9,19,x | 14.0 | 0.456 | 2 / 5 | 26 | no |
| 15 | 1296-1360 | 1328 | 54.0 (f1334) | 71.67 | up. (1) | 313 / 28.98 | 28.98 | MS | x,x,x | unreadable | 0.345 | 0 / 1 | 5 | no |
| 16 | 1361-1387 | 1374 | 53.5 | 71.67 | the money, (2) | 218 / 20.19 | 20.19 | MS | x,x,x | unreadable | 0.479 | 1 / 1 | 0 | no |
| 17 | 1388-1536 | 1462 | 55.5 | 71.67 | of his (2) | 537 / 49.72 | 49.72 | CU | x,x,x | unreadable | 0.375 | 4 / 8 | 6 | no |
| 18 | 1537-1555 | 1546 | 53.5 | 71.67 | he just (2) | no character / no character | no character | - | - | no character | 0.216 | 1 / 1 | 0 | no |
| 19 | 1556-1613 | 1584 | 54.0 | 71.67 | the tunnel (2) | no character / no character | no character | - | - | no character | 0.210 | 1 / 1 | 1 | no |
| 20 | 1614-1640 | 1627 | 54.0 | 71.67 | and runs. (2) | 267 / 24.72 | 24.72 | MS | x,x,x | unreadable | 0.204 | 0 / 1 | 0 | no |
| 21 | 1641-1642 | 1641 | 54.0 | 71.67 | and runs. (2) | no character / no character | no character | - | - | no character | 0.176 | too short / too short | too short | too short |
| 22 | 1643-1671 | 1657 | 54.0 | 71.67 | the dust (2) | 173 / 16.02 | 16.02 | MS | x,5,x | unreadable | 0.508 | 1 / 1 | 0 | no |
| 23 | 1672-1832 | 1752 | 54.0 (f1746) | 71.67 | as your (2) | 444 / 41.11 | 41.11 | CU | x,x,x | unreadable | 0.426 | 3 / 6 | 9 | no |

Scan values: x = scan not clean (reason in the notes). Outline px = median of clean scans; fewer than 2 clean scans = unreadable. When the outline is unreadable the outer width equals the fill width (a lower bound).

## Summary (#23)

- **Cap height:** 53-55.5 px (median 54). Plain h/t/l/k/b/d and capitals measure 53-55. The 55.5 values (shot 11 'flake', shot 17 'of his') include an f at 57 px; the other ascender in those captions is 54. Baseline y 1376 = 71.67 % H in all 23 shots, including the 2-frame insert. Earlier per-frame values of 39-40 px were x-heights.
- **Outline:** readable in 5 of 16 measured heads:
  - WS: f609 5.5 px (3 / 8; 4.5 % of 123 px).
  - MS: f168 11.0 (7 / 15; 4.0 % of 278 px); f402 10.0 (15 / 5; 4.1 % of 243 px) [uncertain].
  - CU: f1057 11.5 (14 / 9; 2.9 % of 396 px); f1183 14.0 (9 / 19; 3.5 % of 399 px).
  - Unreadable elsewhere: hats on top, dark tunnel walls, grey hair tufts, the frame edge.
- **Head % W by shot size:**
  - CU: 36.7, 36.9, 37.4 (clipped by the frame edge), 41.1, 49.7.
  - MS: 16.0, 19.7, 20.2, 22.5, 24.7, 25.7, 29.0, 29.4, 32.3 (clipped by the frame edge), 33.1.
  - WS: 11.4.
  - No character in shots 1, 10, 11, 12, 18, 19, 21.
- **Camera:** fast moves 0-5 per shot, all moves 1-8. No shot has a static run > 45 f (longest 31 f in shot 2, 26 f in shot 14). Shot 21 (the 2-frame insert f1641-1642) is too short for camera fields.
- **Mean luma:** 0.137-0.514.


## Values that differ from the earlier analysis (analysis.md section 5 / pacing.json)

| shot | field | old | new | why |
|---|---|---|---|---|
| 2 | largest head % W | 20 | 25.74 | strict outer width (= fill when outline unreadable) of the largest head at f168; earlier value was a blob / grid estimate, or another moment of the shot |
| 2 | outline px | none recorded | 11.0 | scans [7, 15, 'x'] |
| 2 | cap height px | 39 (f100), 53 (f200) | 54.0 | tallest-third capital/ascender (white fill rows) at f168; earlier values below ~45 px are x-heights or clipped masks |
| 3 | largest head % W | 29 | 33.06 | strict outer width (= fill when outline unreadable) of the largest head at f299; earlier value was a blob / grid estimate, or another moment of the shot |
| 3 | cap height px | 40 (f300) | 54.0 | tallest-third capital/ascender (white fill rows) at f299; earlier values below ~45 px are x-heights or clipped masks |
| 4 | outline px | none recorded | 10.0 | scans [15, 5, 'x'] |
| 4 | cap height px | 40 (f360), 39 (f440) | 54.0 | tallest-third capital/ascender (white fill rows) at f402; earlier values below ~45 px are x-heights or clipped masks |
| 4 | camera moves | 5 camera events (pacing.json) | fast 2 / all 3 | earlier figure counts motion onsets/bursts ("events"); strict counts background-flow moves |
| 5 | cap height px | 40 (f520) | 54.5 | tallest-third capital/ascender (white fill rows) at f525; earlier values below ~45 px are x-heights or clipped masks |
| 6 | largest head % W | 22.6 | 11.39 | strict outer width (= fill when outline unreadable) of the largest head at f609; earlier value was a blob / grid estimate, or another moment of the shot |
| 6 | outline px | none recorded | 5.5 | scans [3, 8, 'x'] |
| 7 | cap height px | 40 (f690) | 55.0 | tallest-third capital/ascender (white fill rows) at f690; earlier values below ~45 px are x-heights or clipped masks |
| 7 | camera moves | 6 camera events (pacing.json) | fast 2 / all 3 | earlier figure counts motion onsets/bursts ("events"); strict counts background-flow moves |
| 8 | largest head % W | 21 | 32.31 | strict outer width (= fill when outline unreadable) of the largest head at f780; earlier value was a blob / grid estimate, or another moment of the shot |
| 8 | cap height px | 40 (f770) | 54.0 | tallest-third capital/ascender (white fill rows) at f780; earlier values below ~45 px are x-heights or clipped masks |
| 9 | cap height px | 40 (f845) | 53.0 | tallest-third capital/ascender (white fill rows) at f839; earlier values below ~45 px are x-heights or clipped masks |
| 10 | cap height px | 40 (f900) | 53.0 | tallest-third capital/ascender (white fill rows) at f898; earlier values below ~45 px are x-heights or clipped masks |
| 11 | cap height px | 40 (f970) | 55.5 | tallest-third capital/ascender (white fill rows) at f973; earlier values below ~45 px are x-heights or clipped masks |
| 11 | camera moves | 3 camera events (pacing.json) | fast 1 / all 1 | earlier figure counts motion onsets/bursts ("events"); strict counts background-flow moves |
| 13 | largest head % W | 33.1 | 36.67 | strict outer width (= fill when outline unreadable) of the largest head at f1057; earlier value was a blob / grid estimate, or another moment of the shot |
| 13 | outline px | none recorded | 11.5 | scans [14, 9, 'x'] |
| 13 | cap height px | 51 (f1056) | 54.0 | tallest-third capital/ascender (white fill rows) at f1057; earlier values below ~45 px are x-heights or clipped masks |
| 14 | outline px | none recorded | 14.0 | scans [9, 19, 'x'] |
| 14 | cap height px | 40 (f1250) | 54.0 | tallest-third capital/ascender (white fill rows) at f1183; earlier values below ~45 px are x-heights or clipped masks |
| 14 | camera moves | 7 camera events (pacing.json) | fast 2 / all 5 | earlier figure counts motion onsets/bursts ("events"); strict counts background-flow moves |
| 15 | largest head % W | none recorded | 28.98 | earlier record gave no head value for this shot |
| 15 | cap height px | 39 (f1330) | 54.0 | tallest-third capital/ascender (white fill rows) at f1334; earlier values below ~45 px are x-heights or clipped masks |
| 16 | cap height px | 40 (f1375) | 53.5 | tallest-third capital/ascender (white fill rows) at f1374; earlier values below ~45 px are x-heights or clipped masks |
| 17 | largest head % W | 19.4 | 49.72 | strict outer width (= fill when outline unreadable) of the largest head at f1462; earlier value was a blob / grid estimate, or another moment of the shot |
| 17 | cap height px | 53 (f1420), 48 (f1470) | 55.5 | tallest-third capital/ascender (white fill rows) at f1462; earlier values below ~45 px are x-heights or clipped masks |
| 17 | camera moves | 11 camera events (pacing.json) | fast 4 / all 8 | earlier figure counts motion onsets/bursts ("events"); strict counts background-flow moves |
| 19 | cap height px | 51 (f1585) | 54.0 | tallest-third capital/ascender (white fill rows) at f1584; earlier values below ~45 px are x-heights or clipped masks |
| 19 | camera moves | 4 camera events (pacing.json) | fast 1 / all 1 | earlier figure counts motion onsets/bursts ("events"); strict counts background-flow moves |
| 20 | largest head % W | none recorded | 24.72 | earlier record gave no head value for this shot |
| 20 | cap height px | 39 (f1627) | 54.0 | tallest-third capital/ascender (white fill rows) at f1627; earlier values below ~45 px are x-heights or clipped masks |
| 21 | cap height px | 39 (f1642) | 54.0 | tallest-third capital/ascender (white fill rows) at f1641; earlier values below ~45 px are x-heights or clipped masks |
| 23 | largest head % W | 30.7 | 41.11 | strict outer width (= fill when outline unreadable) of the largest head at f1752; earlier value was a blob / grid estimate, or another moment of the shot |
| 23 | cap height px | 39 (f1700), 53 (f1780), 52 (f1820) | 54.0 | tallest-third capital/ascender (white fill rows) at f1746; earlier values below ~45 px are x-heights or clipped masks |
| 23 | camera moves | 10 camera events (pacing.json) | fast 3 / all 6 | earlier figure counts motion onsets/bursts ("events"); strict counts background-flow moves |

## Disputed items

### Shot 8 caption cap height (analyst 40 px vs verifier 53 px)

**Result:** Strict = 54.0 px at mid-shot f780 (caption 'He': capital H 54 px, x-height ref 42; baseline 71.67 % H). f770 (the analyst's frame) gives 53.5 (tallest third 54/53). Verifier's 53 confirmed within 1 px; the analyst's 40 is an x-height.

**Evidence:** strict_design.py cap f780 and f770; debug /root/work/strict/dbg/23_cap780.png, disp23_cap770.png; strict_evidence/cap_23.jpg.

### Shot 8 largest head width (analyst 21 % vs verifier 34.5 % outer, right edge clipped by frame)

**Result:** Strict at f780 (expert in bowler, bbox 680,690-1080,960): fill 349 px = 32.31 % W; the fill reaches the right frame edge (right scan 'frame edge'), so it is clipped and a lower bound. Outline unreadable (left cheek on the grey hair tuft, top on the hat), so outer = fill = 32.31 % W (lower bound). The verifier's fill 31.7 % agrees within 0.6 pt; his outer 34.5 % adds the left outline, which the strict rule cannot read. The analyst's 21 % (visual estimate after the auto blob picked a candle) is wrong. Shot size MS (upper end).

**Evidence:** strict_evidence/23_H8.png, 23_TRUkQ1wbV2E_heads.json key 8, r23b.jpg.

### Shot 17 caption cap height (analyst 48 px vs verifier 55 px)

**Result:** Strict tool value 55.5 px at mid-shot f1462 ('of his': tallest third = f 57 px + h 54 px). The h alone is 54 px; the 'f' overshoots by 3 px (round top), so the definition-conforming ascender height is 54. At f1466/f1470 ('suit.', the analyst's frame) the strict value is 53.0 (t). The analyst's 48 matches no glyph class and is superseded; the verifier's 55 is within 1 px of the h (54). Recorded value 55.5 (tool output, convention swaps only captions whose only tall letter is f) with the per-glyph note.

**Evidence:** strict_design.py cap f1462, f1466, f1470; debug /root/work/strict/dbg/disp23_cap1462.png, disp23_cap1466.png, disp23_cap1470.png.

### Shot 17 largest head width (analyst table 19.4 % vs verifier 54.1 % outer)

**Result:** Strict at mid-shot f1462 (rich man CU, bbox 320,760-860,1260): fill 537 px = 49.72 % W; outline unreadable (dark tunnel/coat on both cheeks, hat on top), so outer = fill = 49.72 % W (lower bound). The verifier's fill 49.5 % agrees within 0.3 pt; his 54.1 % outer includes the dark outline that the strict scan cannot separate from the dark background. The analyst's 19.4 % table value was a wrong blob (his own prose says ~54 %). Shot size CU.

**Evidence:** strict_evidence/23_H17.png, 23_TRUkQ1wbV2E_heads.json key 17, r23c.jpg row 4.

### Shot 17 camera moves (analyst 11 'events' vs verifier 4 moves)

**Result:** Strict (f1388-1536): fast eased moves 4 (f1415-1448 push-in 4.6 px/f, f1460-1472 2.9 px/f, f1483-1493 2.7 px/f, f1522-1535 pull-back 5.5 px/f); all moves 8 (the 4 fast + drifts f1389-1414, f1449-1459, f1473-1482, f1502-1514 at 0.7-1.0 px/f); longest static run 6 f; static > 45 no. Cross-checks agree per run (top third 2.7-5.6 px/f and side strips 2.3-4.5 px/f during the fast runs), and a 6-frame grid sheet (f1400-1528) shows the plank wall reframing, so the moves are camera, not only character motion. Neither earlier number is the strict count: the analyst's 11 are motion onsets/bursts (pacing.json events), the verifier's 4 (2 fast + 2 drifts) missed the f1460-1472 and f1522-1535 moves and two drifts.

**Evidence:** strict_design.py camera 23_TRUkQ1wbV2E 1388 1536 --series (series in strict_evidence/23_TRUkQ1wbV2E_auto.json shot 17); strict_evidence/23s17.jpg.

## Per-shot notes

- **Shot 1**: cap glyphs: tallest-third heights [54, 53], x-height ref 40 px, 4 glyphs | no character in focus (shotgun macro; a defocused head blob at the left edge only) | camera fast runs [[16, 33], [44, 60]]; all moves [(2, 15, 'drift'), (16, 33, 'fast'), (34, 43, 'drift'), (44, 60, 'fast')]; median bg speed 4.28 px/f (top-third 7.655, side strips 4.221)
- **Shot 2**: cap glyphs: tallest-third heights [54], x-height ref 40 px, 6 glyphs | head bbox [400, 770, 620, 1080] at f168: miner in beanie; top scan landed on an eye under the hair fringe (excluded). Scans (left, right, top) raw: left 7; right 15; top 29 rejected: excluded by analyst on visual check (). Outer width method: fill width + left and right cheek runs | tool flag: fill touches the grown search box (leak) [uncertain] | camera fast runs [[65, 89], [95, 103], [111, 134], [189, 202], [238, 241]]; all moves [(65, 89, 'fast'), (95, 103, 'fast'), (111, 134, 'fast'), (156, 164, 'drift'), (189, 202, 'fast'), (238, 241, 'fast')]; median bg speed 0.28 px/f (top-third 0.255, side strips 0.299)
- **Shot 3**: cap glyphs: tallest-third heights [54, 54], x-height ref 41 px, 6 glyphs | head bbox [340, 760, 680, 1050] at f299: hero; hat brim on top, dark tunnel on both sides. Scans (left, right, top) raw: left 119 rejected: run hits window end; right 68 rejected: colour change inside run (hair/shadow/other object); top 77 rejected: colour change inside run (hair/shadow/other object). Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[280, 292]]; all moves [(280, 292, 'fast'), (293, 300, 'drift')]; median bg speed 0.70 px/f (top-third 0.569, side strips 0.614)
- **Shot 4**: cap glyphs: tallest-third heights [54], x-height ref 41 px, 5 glyphs | head bbox [390, 760, 600, 990] at f402: hero; top scan on the hat brim (excluded); left run 15 px is the shade side [uncertain]. Scans (left, right, top) raw: left 15; right 5; top 6 rejected: excluded by analyst on visual check (). Outer width method: fill width + left and right cheek runs | tool flag: fill touches the grown search box (leak) [uncertain] | camera fast runs [[323, 396], [402, 445]]; all moves [(323, 396, 'fast'), (402, 445, 'fast'), (446, 483, 'drift')]; median bg speed 8.31 px/f (top-third 3.096, side strips 6.245)
- **Shot 5**: cap glyphs: tallest-third heights [55, 54], x-height ref 41 px, 5 glyphs | head bbox [600, 720, 1060, 1090] at f525: hero (front, largest; assayer at left is cut by the frame); the head silhouette reaches the right frame edge (right scan hits the frame edge), so the fill width is clipped (lower bound). Scans (left, right, top) raw: left 12; right 28 rejected: run hits window end / frame edge; top 119 rejected: run hits window end. Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[523, 540]]; all moves [(496, 510, 'drift'), (523, 540, 'fast'), (552, 566, 'drift')]; median bg speed 0.36 px/f (top-third 0.51, side strips 0.494)
- **Shot 6**: cap glyphs: tallest-third heights [54, 54], x-height ref 41 px, 5 glyphs | head bbox [240, 850, 360, 980] at f609: top-hat man in the car (largest of 4 small heads); top on the hat. Scans (left, right, top) raw: left 3; right 8; top 22 rejected: colour change inside run (hair/shadow/other object). Outer width method: fill width + left and right cheek runs | camera fast runs [[575, 606], [616, 630], [636, 644]]; all moves [(575, 606, 'fast'), (607, 615, 'drift'), (616, 630, 'fast'), (636, 644, 'fast')]; median bg speed 3.61 px/f (top-third 3.614, side strips 3.928)
- **Shot 7**: cap glyphs: tallest-third heights [55], x-height ref 41 px, 5 glyphs | head bbox [160, 740, 370, 990] at f690: top-hat man (19.7 %) vs hero 17.5 %. Scans (left, right, top) raw: left 73 rejected: run hits window end; right 72 rejected: run hits window end; top 2. Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[653, 673], [690, 733]]; all moves [(653, 673, 'fast'), (674, 689, 'drift'), (690, 733, 'fast')]; median bg speed 5.14 px/f (top-third 4.82, side strips 3.861)
- **Shot 8**: cap glyphs: tallest-third heights [54], x-height ref 42 px, 2 glyphs | head bbox [680, 690, 1080, 960] at f780: expert in bowler; face cut by the right frame edge (fill is a lower bound); left on grey hair tuft. Scans (left, right, top) raw: left 67 rejected: colour change inside run (hair/shadow/other object); right None rejected: frame edge; top 118 rejected: run hits window end. Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | tool flag: fill touches the grown search box (leak) [uncertain] | camera fast runs [[772, 787], [802, 824]]; all moves [(738, 771, 'drift'), (772, 787, 'fast'), (788, 801, 'drift'), (802, 824, 'fast')]; median bg speed 1.76 px/f (top-third 2.268, side strips 5.481)
- **Shot 9**: cap height from f839 caption 'it in' (mid-frame caption 'a pan' has no capital/h,t,l,k,b,d, or only 'f') | cap glyphs: tallest-third heights [53], x-height ref 40 px, 4 glyphs | head bbox [370, 720, 720, 990] at f845: expert; left cheek line touches the grey hair tuft (excluded); right/top on dark tunnel/hat. Scans (left, right, top) raw: left 7 rejected: excluded by analyst on visual check (); right 109 rejected: run hits window end; top 108 rejected: run hits window end. Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | tool flag: fill touches the grown search box (leak) [uncertain] | camera fast runs [[827, 854]]; all moves [(827, 854, 'fast'), (855, 866, 'drift')]; median bg speed 3.62 px/f (top-third 3.3, side strips 1.473)
- **Shot 10**: cap glyphs: tallest-third heights [53], x-height ref 40 px, 6 glyphs | no character (pan macro) | camera fast runs [[871, 910]]; all moves [(871, 910, 'fast'), (911, 930, 'drift')]; median bg speed 3.36 px/f (top-third 2.62, side strips 2.15)
- **Shot 11**: cap height from f973 caption 'flake' (mid-frame caption 'every' has no capital/h,t,l,k,b,d, or only 'f') | 'flake' contains f, l, k: tallest third = f 57 + l/k 54 (f overshoot lifts the median by 1.5 px; l/k alone 54) | cap glyphs: tallest-third heights [57, 54], x-height ref 42 px, 5 glyphs | no character (knife/flake macro) | camera fast runs [[935, 999]]; all moves [(935, 999, 'fast')]; median bg speed 7.93 px/f (top-third 4.526, side strips 8.17)
- **Shot 12**: cap glyphs: tallest-third heights [54, 54], x-height ref 42 px, 4 glyphs | no character (pebble macro) | camera fast runs [[1020, 1023]]; all moves [(1011, 1019, 'drift'), (1020, 1023, 'fast')]; median bg speed 0.50 px/f (top-third 0.568, side strips 0.349)
- **Shot 13**: cap glyphs: tallest-third heights [54, 54, 54, 53], x-height ref 40 px, 12 glyphs | head bbox [290, 740, 620, 1080] at f1057: expert in bowler (CU-size). Scans (left, right, top) raw: left 14; right 9; top 119 rejected: run hits window end. Outer width method: fill width + left and right cheek runs | camera fast runs []; all moves [(1045, 1070, 'drift')]; median bg speed 1.04 px/f (top-third 1.74, side strips 0.76)
- **Shot 14**: cap glyphs: tallest-third heights [54, 54], x-height ref 40 px, 5 glyphs | head bbox [400, 620, 800, 1070] at f1183: rich man in top hat. Scans (left, right, top) raw: left 9; right 19; top 61 rejected: run too long. Outer width method: fill width + left and right cheek runs | camera fast runs [[1101, 1112], [1200, 1237]]; all moves [(1075, 1100, 'drift'), (1101, 1112, 'fast'), (1144, 1174, 'drift'), (1200, 1237, 'fast'), (1244, 1291, 'drift')]; median bg speed 0.45 px/f (top-third 0.391, side strips 0.561)
- **Shot 15**: cap height from f1334 caption 'And' (mid-frame caption 'up.' has no capital/h,t,l,k,b,d, or only 'f') | cap glyphs: tallest-third heights [54], x-height ref 41 px, 3 glyphs | head bbox [60, 660, 370, 990] at f1328: rich man (largest); dark wall on the sides. Scans (left, right, top) raw: left 81 rejected: run hits window end / frame edge; right 68 rejected: colour change inside run (hair/shadow/other object); top None rejected: inside of scan is not head fill. Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs []; all moves [(1302, 1356, 'drift')]; median bg speed 0.57 px/f (top-third 0.603, side strips 0.331)
- **Shot 16**: cap glyphs: tallest-third heights [54, 53], x-height ref 41 px, 9 glyphs | head bbox [740, 870, 990, 1110] at f1374: miner in beanie (218 px) vs hero 208 px; top scan on the teeth (excluded). Scans (left, right, top) raw: left 75 rejected: run hits window end; right 75 rejected: run hits window end; top 6 rejected: excluded by analyst on visual check (). Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[1363, 1387]]; all moves [(1363, 1387, 'fast')]; median bg speed 4.68 px/f (top-third 4.503, side strips 4.27)
- **Shot 17**: 'of his' contains f and h: tallest third = f 57 + h 54 (h alone 54) | cap glyphs: tallest-third heights [57, 54], x-height ref 40 px, 5 glyphs | head bbox [320, 760, 860, 1260] at f1462: rich man CU; dark tunnel on both sides, hat on top. Scans (left, right, top) raw: left 119 rejected: run hits window end; right 119 rejected: run hits window end; top 98 rejected: colour change inside run (hair/shadow/other object). Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[1415, 1448], [1460, 1472], [1483, 1493], [1522, 1535]]; all moves [(1389, 1414, 'drift'), (1415, 1448, 'fast'), (1449, 1459, 'drift'), (1460, 1472, 'fast'), (1473, 1482, 'drift'), (1483, 1493, 'fast'), (1502, 1514, 'drift'), (1522, 1535, 'fast')]; median bg speed 1.94 px/f (top-third 1.373, side strips 1.772)
- **Shot 18**: cap glyphs: tallest-third heights [54, 53], x-height ref 41 px, 6 glyphs | no character (dynamite macro) | camera fast runs [[1538, 1555]]; all moves [(1538, 1555, 'fast')]; median bg speed 10.62 px/f (top-third 10.517, side strips 11.004)
- **Shot 19**: cap glyphs: tallest-third heights [54, 54, 53], x-height ref 41 px, 9 glyphs | no character (dynamite in cart) | camera fast runs [[1557, 1609]]; all moves [(1557, 1609, 'fast')]; median bg speed 10.53 px/f (top-third 25.706, side strips 11.655)
- **Shot 20**: cap glyphs: tallest-third heights [54], x-height ref 41 px, 8 glyphs | head bbox [340, 640, 580, 900] at f1627: rich man with monocle, hands on head [uncertain: fill row stops at the monocle side]. Scans (left, right, top) raw: left 92 rejected: run hits window end; right None rejected: low contrast; top 36 rejected: run too long. Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | tool flag: fill touches the grown search box (leak) [uncertain] | camera fast runs []; all moves [(1615, 1640, 'drift')]; median bg speed 0.99 px/f (top-third 1.289, side strips 1.119)
- **Shot 21**: cap glyphs: tallest-third heights [54], x-height ref 41 px, 8 glyphs | no character (empty tunnel; 2-frame insert) | shot is 2 frames long: camera fields too short to measure (1 frame pair) | 2-frame insert f1641-1642 (pacing shot 21; the request called it 'shot 20'): caption and luma measured on f1641, camera too short
- **Shot 22**: cap glyphs: tallest-third heights [55, 54, 53], x-height ref 40 px, 7 glyphs | head bbox [310, 970, 490, 1130] at f1657: rich man running out of the dust (small). Scans (left, right, top) raw: left 23 rejected: colour change inside run (hair/shadow/other object); right 5; top None rejected: inside of scan is not head fill. Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[1644, 1671]]; all moves [(1644, 1671, 'fast')]; median bg speed 11.03 px/f (top-third 11.265, side strips 10.064)
- **Shot 23**: cap height from f1746 caption 'thick' (mid-frame caption 'as your' has no capital/h,t,l,k,b,d, or only 'f') | cap glyphs: tallest-third heights [54, 54], x-height ref 40 px, 5 glyphs | head bbox [90, 650, 530, 1030] at f1752: rich man in front of gold vein. Scans (left, right, top) raw: left 119 rejected: run hits window end; right 119 rejected: run hits window end; top None rejected: inside of scan is not head fill. Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[1675, 1718], [1735, 1755], [1765, 1812]]; all moves [(1675, 1718, 'fast'), (1719, 1734, 'drift'), (1735, 1755, 'fast'), (1756, 1764, 'drift'), (1765, 1812, 'fast'), (1813, 1823, 'drift')]; median bg speed 2.82 px/f (top-third 2.477, side strips 3.725)
