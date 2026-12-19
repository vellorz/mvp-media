# Strict design fields: 22_i4hYq1oSXTg

Method: `_tools/strict_design.py` + `_agent-prompts/verify-definitions.md`. These values supersede the earlier per-shot values for these fields. Frame numbers are 1-based. Shot ranges are the clean (unblended) frames from joins.verified.csv.

Conventions: mid-shot frame of the clean range (joins.verified.csv); head = largest real head chosen by eye, bbox given to the tool, every scan checked on a 4x zoom crop, scans on headwear/hair/adjacent objects excluded (never typed in); shot size by strict outer head width: CU >= 35 % W, MS 15-35 % W, WS < 15 % W.

| shot | frames | frame | cap px (frame) | base %H | caption (words) | head outer px / %W | fill %W | outline scans L,R,T | outline px | luma | cam fast / all | longest static f | static>45 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1-139 | 70 | 55.0 | 71.67 | because (1) | 55 / 5.09 | 4.26 | 2,2,x | 2.0 | 0.445 | 2 / 5 | 9 | no |
| 2 | 149-173 | 161 | 54.0 (f169) | 71.67 | for his fort. (3) | 142 / 13.15 | 13.15 | x,13,x | unreadable | 0.513 | 0 / 1 | 0 | no |
| 3 | 187-235 | 211 | 55.0 | 71.67 | swords, (1) | 231 / 21.39 | 21.39 | 18,x,x | unreadable | 0.353 | 1 / 1 | 0 | no |
| 4 | 242-388 | 315 | 54.0 | 71.67 | Are we (2) | 311 / 28.8 | 28.8 | x,x,x | unreadable | 0.323 | 2 / 6 | 25 | no |
| 5 | 395-423 | 409 | 55.0 | 71.67 | weirder. (1) | 312 / 28.89 | 28.89 | x,x,5 | unreadable | 0.411 | 1 / 2 | 0 | no |
| 6 | 435-865 | 650 | 53.0 | 71.67 | the strings (2) | 298 / 27.59 | 25.28 | x,18,7 | 12.5 | 0.323 | 2 / 4 | 8 | no |
| 7 | 876-1099 | 987 | 54.0 | 71.67 | like a (2) | 199 / 18.43 | 16.76 | 13,x,5 | 9.0 | 0.236 | 3 / 7 | 6 | no |
| 8 | 1110-1170 | 1140 | 54.0 | 71.67 | slam (1) | 161 / 14.91 | 14.91 | x,3,x | unreadable | 0.394 | 0 / 1 | 27 | no |
| 9 | 1176-1209 | 1192 | 54.0 | 71.67 | charges. (1) | 129 / 11.94 | 11.94 | x,x,x | unreadable | 0.452 | 1 / 1 | 0 | no |
| 10 | 1219-1300 | 1259 | 54.0 | 71.67 | something, (1) | 198 / 18.33 | 18.33 | x,x,x | unreadable | 0.511 | 1 / 2 | 14 | no |
| 11 | 1307-1352 | 1329 | 54.5 | 71.67 | and closer (2) | 304 / 28.15 | 28.15 | x,x,x | unreadable | 0.486 | 0 / 1 | 4 | no |
| 12 | 1360-1404 | 1382 | 54.0 | 71.67 | shoulder, (1) | 87 / 8.06 | 8.06 | x,x,x | unreadable | 0.400 | 1 / 1 | 0 | no |
| 13 | 1411-1449 | 1430 | 53.5 | 71.67 | teeth. (1) | 235 / 21.76 | 21.76 | x,x,x | unreadable | 0.477 | 1 / 1 | 0 | no |
| 14 | 1457-1521 | 1489 | 54.0 | 71.67 | and (1) | 203 / 18.8 | 17.96 | x,5,4 | 4.5 | 0.560 | 0 / 0 | 33 | no |
| 15 | 1530-1756 | 1643 | 54.0 | 71.67 | each (1) | no character / no character | no character | - | no character | 0.627 | 3 / 5 | 1 | no |
| 16 | 1762-1810 | 1786 | 53.5 | 71.67 | rocket. (1) | 204 / 18.89 | 18.89 | 13,x,x | unreadable | 0.563 | 0 / 1 | 0 | no |
| 17 | 1815-1907 | 1861 | 54.0 (f1886) | 71.67 | flying (1) | unreadable / unreadable (f1861) | unreadable | - | unreadable | 0.573 | 1 / 2 | 1 | no |
| 18 | 1916-1960 | 1938 | 53.5 | 71.67 | that (1) | no character / no character | no character | - | no character | 0.515 | 1 / 2 | 1 | no |
| 19 | 1968-2005 | 1986 | 54.0 (f1968) | 71.67 | misses. (1) | 304 / 28.15 | 28.15 | x,x,7 | unreadable | 0.527 | 1 / 1 | 23 | no |

Scan values: x = scan not clean (reason in the notes). Outline px = median of clean scans; fewer than 2 clean scans = unreadable. When the outline is unreadable the outer width equals the fill width (a lower bound).

## Summary (#22)

- **Cap height:** 53-55 px (median 54).
  - h/t/A glyphs measure 53.5-54 px. b/d measure 55 px. 'f' (56-57 px) was avoided in shots 2 and 17.
  - Baseline is y 1376 = 71.67 % H in every shot.
  - In shot 19 the mid-shot caption 'misses.' has no ascender, so 'single' at f1968 was used.
- **Outline:** readable in 4 of the 16 measured heads.
  - WS f70: 2.0 px = 3.6 % of 55 px.
  - MS f650: 12.5 px = 4.2 %.
  - MS f987: 9.0 px = 4.5 %.
  - MS f1489: 4.5 px = 2.2 %.
  - Extra samples: f20 11.5 px (3.3 %) and f1990 8.5 px (2.6 %).
  - Clean single scans range from 3 to 18 px. Side lines are thicker than the top (headband) lines.
  - Most heads are unreadable because the cheek lines run into hair blocks, helmet cheek flaps, beards or neighbouring heads.
- **Head % W by shot size** (strict outer width at mid-shot):
  - CU: none at mid-shot frames. The earlier CU values (e.g. 50 % at f890) were taken at other frames.
  - MS: 18.3-28.9 % (n = 11; median ~21).
  - WS: 5.1-14.9 % (shots 1, 2, 8, 9, 12).
  - Shot 17 is crowd only (unreadable). Shots 15 and 18 have no character.
- **Camera:** fast moves 0-3 per shot, all moves 0-7. No shot has a static run > 45 f (longest 33 f, shot 14).
- **Mean luma:** 0.24-0.63.
- **Earlier head % values:** the earlier per-shot values were the largest head at any moment of the shot. The strict values are at the mid-shot frame, which explains most of the head % W differences listed below.


## Values that differ from the earlier analysis (shots_master.json / analysis.md)

| shot | field | old | new | why |
|---|---|---|---|---|
| 1 | largest head % W | 33 | 5.09 | strict outer width of the largest head at mid-shot f70; earlier value was taken at another moment/definition (earlier note: None) |
| 1 | outline px | 11-13 | 2.0 | 3-scan strict median; scans [2, 2, 'x'] |
| 1 | longest static run f | 2 | 9 | background speed < 0.3 px/f at 540 w |
| 1 | cap height px | 53-54 (video-wide) | 55.0 | tallest-third ascender/capital at f70 |
| 2 | largest head % W | 18 | 13.15 | strict outer width of the largest head at mid-shot f161; earlier value was taken at another moment/definition (earlier note: None) |
| 3 | largest head % W | 31 | 21.39 | strict outer width of the largest head at mid-shot f211; earlier value was taken at another moment/definition (earlier note: None) |
| 3 | cap height px | 53-54 (video-wide) | 55.0 | tallest-third ascender/capital at f211 |
| 4 | outline px | 6-10 | unreadable | 3-scan strict median; scans ['x', 'x', 'x'] |
| 4 | longest static run f | 3 | 25 | background speed < 0.3 px/f at 540 w |
| 5 | outline px | 10-14 | unreadable | 3-scan strict median; scans ['x', 'x', 5] |
| 5 | cap height px | 53-54 (video-wide) | 55.0 | tallest-third ascender/capital at f409 |
| 6 | largest head % W | 31.5 | 27.59 | strict outer width of the largest head at mid-shot f650; earlier value was taken at another moment/definition (earlier note: None) |
| 6 | camera moves | 10 | fast 2 / all 4 | earlier "camera takes/beats" vs strict background-flow counts |
| 7 | largest head % W | 50 | 18.43 | strict outer width of the largest head at mid-shot f987; earlier value was taken at another moment/definition (earlier note: None) |
| 7 | camera moves | 9 | fast 3 / all 7 | earlier "camera takes/beats" vs strict background-flow counts |
| 9 | largest head % W | 17 | 11.94 | strict outer width of the largest head at mid-shot f1192; earlier value was taken at another moment/definition (earlier note: None) |
| 10 | largest head % W | 34.7 | 18.33 | strict outer width of the largest head at mid-shot f1259; earlier value was taken at another moment/definition (earlier note: None) |
| 10 | outline px | 15-18 | unreadable | 3-scan strict median; scans ['x', 'x', 'x'] |
| 10 | camera moves | 4 | fast 1 / all 2 | earlier "camera takes/beats" vs strict background-flow counts |
| 10 | longest static run f | 6 | 14 | background speed < 0.3 px/f at 540 w |
| 11 | largest head % W | 33 | 28.15 | strict outer width of the largest head at mid-shot f1329; earlier value was taken at another moment/definition (earlier note: None) |
| 11 | longest static run f | 20 | 4 | background speed < 0.3 px/f at 540 w |
| 11 | cap height px | 53-54 (video-wide) | 54.5 | tallest-third ascender/capital at f1329 |
| 12 | largest head % W | 3.5 | 8.06 | strict outer width of the largest head at mid-shot f1382; earlier value was taken at another moment/definition (earlier note: None) |
| 13 | largest head % W | 28 | 21.76 | strict outer width of the largest head at mid-shot f1430; earlier value was taken at another moment/definition (earlier note: None) |
| 14 | outline px | None | 4.5 | earlier record had none; scans ['x', 5, 4] |
| 14 | longest static run f | 9 | 33 | background speed < 0.3 px/f at 540 w |
| 15 | camera moves | 11 | fast 3 / all 5 | earlier "camera takes/beats" vs strict background-flow counts |
| 16 | outline px | 10-12 | unreadable | 3-scan strict median; scans [13, 'x', 'x'] |
| 16 | longest static run f | 8 | 0 | background speed < 0.3 px/f at 540 w |
| 17 | largest head % W | 1.5 | unreadable | no measurable head at the strict frame |
| 17 | camera moves | 4 | fast 1 / all 2 | earlier "camera takes/beats" vs strict background-flow counts |
| 19 | outline px | 13-15 | unreadable | 3-scan strict median; scans ['x', 'x', 7] |

## Disputed items

### Shot 12 largest head width (analyst 3.5 % W vs verifier ~10 % W at f1382)

**Result:** The analyst value is the distant crowd and is wrong. Strict at f1382: largest head = front-row soldier at x 267-365 (five front-row heads measured: fill 87, 82, 79, 78, 77 px). Fill-only width 87 px = 8.1 % W. Outline unreadable (both cheek lines run into dark hair / helmet cheek flaps; top is the helmet), so the strict outer width is >= 8.1 % W; the tool's raw cheek runs (2 and 4 px) would give 95 px = 8.8 % W. The verifier's 104-111 px (9.6-10.3 %) includes the helmet; the strict definition measures the head silhouette, not headwear. Strict record: 8.1 % W fill (outer 8.1-8.8 % W).

**Evidence:** /root/work/strict/dbg/22_H12.png (debug), disp22_outline_zoom.png (last tiles), crop of the front row with x/y labels; run log in /root/work/strict/22_i4hYq1oSXTg_heads.json

### Shot 18 out-blend near f1960-1969 (analyst start 1961 len 7 vs verifier start 1960 len 10)

**Result:** Motion-compensated per-frame fit I_t = (1-w)*Wa(A) + w*Wb(B), A = clean f1957, B = clean f1973, Wa/Wb = ECC affine warps onto frame t, on the bottom region (rows 80-100 % H: parapet -> wall; caption band excluded; reference residual on neighbour frames 8-10). w: 1959 -0.02, 1960 0.037, 1961 0.007, 1962 0.036, 1963 0.142, 1964 0.266, 1965 0.438, 1966 0.620, 1967 0.770, 1968 0.918, 1969 0.981, 1970 0.991. Frames 1960-1962 sit at the noise level of w (0.01-0.04) while the fit residual jumps from 9 to 27-28: this is a brightening haze inside shot 18, not a mix towards shot 19. The dissolve itself (0.03 < w < 0.97, monotonic) runs f1963-f1968 = 6 f. Counting the haze lead-in, the visible transition is f1960-f1968 = 9 f. The last blended frame is 1968 (w 0.981 at 1969), not 1969. Verdict: analyst 1961/7 is within +/-2 of the strict dissolve (1963/6); the verifier's start 1960 is right only if the haze is counted, and its end 1969 is 1 f late. A full-frame fit is unstable (explosion growth is non-linear) and was not used.

**Evidence:** /root/work/strict/blendfit_mc.py; outputs /root/work/strict/dbg/disp22_blend_bottom.txt (used) and disp22_blend_full.txt (rejected); frame strip f1956-1973 viewed (haze from 1960, character ghost from 1963).

### Synthesis claim: medium-shot head outlines 11-18 px (f20, f640, f1290, f1990) vs master guide 6-10 px

**Result:** Strict 3 scans (left, right, top): f20 = 14, x (hair sideburn block, colour change), 9 (light headband line) -> 11.5 px, head outer 348 px = 32.2 % W, ratio 3.3 %. f640 = x (hair, run to window end), x (hair, colour change), 8 -> unreadable. f1290 = x (hair block), x (red feather), 9 -> unreadable. f1990 = 10, x (17 px at the corner of the hairline notch, excluded on the zoom crop), 7 -> 8.5 px, outer 331 px = 30.6 % W, ratio 2.6 %. Clean single scans across the four frames: 7-14 px (sides 10-14, headband/top lines 7-9). The 11-18 px claim is too high: 15-18 px values came from places where the line merges with hair. Strict MS median is 8.5-11.5 px (readable frames), i.e. the upper end of the guide's 6-10 px band and up to ~1.5 px above it, at ~2.6-3.3 % of the outer head width (not 3.5-4.8 %).

**Evidence:** /root/work/strict/dbg/disp22_h20.png, disp22_h640.png, disp22_h1290.png, disp22_h1990.png; 4x crops disp22_outline_zoom.png

## Per-shot notes

- **Shot 1**: wide: only two small soldiers on the wall walk (largest of the two); very small head [uncertain]. Scans (left, right, top) raw: left 2; right 2; top 12 rejected: run too long. Outer width method: fill width + left and right cheek runs | camera fast runs [[29, 44], [61, 106]]; all moves [(2, 28, 'drift'), (29, 44, 'fast'), (61, 106, 'fast'), (107, 118, 'drift'), (124, 138, 'drift')]; median bg speed 1.27 px/f (top-third 1.39, side strips 0.984)
- **Shot 2**: cap height from f169 caption 'And' (mid-frame caption 'for his fort.' has no capital/h,t,l,k,b,d, or only 'f') | samurai (largest of samurai / front soldier 139 px fill); left cheek line touches brown hair, excluded; top is the helmet (tool rejects). Scans (left, right, top) raw: left 3 rejected: excluded by analyst on visual check (); right 13; top 15 rejected: colour change inside run (hair/shadow/other object). Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs []; all moves [(150, 173, 'drift')]; median bg speed 0.57 px/f (top-third 0.41, side strips 1.019)
- **Shot 3**: bearded man with cap (largest of three); right cheek touches orange hair/beard, excluded; top is the cap (tool rejects). Scans (left, right, top) raw: left 18; right 6 rejected: excluded by analyst on visual check (); top 74 rejected: colour change inside run (hair/shadow/other object). Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[188, 235]]; all moves [(188, 235, 'fast')]; median bg speed 11.08 px/f (top-third 6.29, side strips 11.665)
- **Shot 4**: helmeted general; left cheek outline merges with dark hair, top is the helmet rim, both excluded. Scans (left, right, top) raw: left 22 rejected: excluded by analyst on visual check (); right 106 rejected: run hits window end; top 20 rejected: excluded by analyst on visual check (). Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[258, 292], [367, 388]]; all moves [(243, 257, 'drift'), (258, 292, 'fast'), (293, 311, 'drift'), (337, 344, 'drift'), (359, 366, 'drift'), (367, 388, 'fast')]; median bg speed 1.45 px/f (top-third 0.86, side strips 1.415)
- **Shot 5**: headband man (fill 312 vs helmet man 265); lower face hidden by the machine, fill may follow the machine edge [uncertain]; left scan at the machine junction excluded. Scans (left, right, top) raw: left 1 rejected: excluded by analyst on visual check (); right 108 rejected: run hits window end; top 5. Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[405, 423]]; all moves [(396, 404, 'drift'), (405, 423, 'fast')]; median bg speed 2.42 px/f (top-third 0.59, side strips 2.105)
- **Shot 6**: headband man; left cheek on hair (tool rejects); top = light headband line (kept). Scans (left, right, top) raw: left 93 rejected: run hits window end; right 18; top 7. Outer width method: derived fill+2*outline | camera fast runs [[455, 728], [737, 865]]; all moves [(444, 454, 'drift'), (455, 728, 'fast'), (729, 736, 'drift'), (737, 865, 'fast')]; median bg speed 6.43 px/f (top-third 6.30, side strips 5.231)
- **Shot 7**: man at the cart; right cheek touches hair/collar, excluded; top = light headband/cap line (kept). Scans (left, right, top) raw: left 13; right 6 rejected: excluded by analyst on visual check (); top 5. Outer width method: derived fill+2*outline | camera fast runs [[877, 887], [900, 979], [1009, 1034]]; all moves [(877, 887, 'fast'), (888, 899, 'drift'), (900, 979, 'fast'), (980, 1008, 'drift'), (1009, 1034, 'fast'), (1035, 1060, 'drift'), (1067, 1089, 'drift')]; median bg speed 2.26 px/f (top-third 3.21, side strips 2.163)
- **Shot 8**: man lying on the cart; top line touches dark hair, excluded. Scans (left, right, top) raw: left 55 rejected: run hits window end; right 3; top 10 rejected: excluded by analyst on visual check (). Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs []; all moves [(1138, 1145, 'drift')]; median bg speed 0.16 px/f (top-third 0.30, side strips 0.145)
- **Shot 9**: samurai (fill 129 vs front soldier 120); top scan hits the open mouth (fill is the lower face), excluded. Scans (left, right, top) raw: left 43 rejected: run hits window end; right 43 rejected: run hits window end; top 4 rejected: excluded by analyst on visual check (). Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[1177, 1209]]; all moves [(1177, 1209, 'fast')]; median bg speed 8.69 px/f (top-third 6.15, side strips 4.864)
- **Shot 10**: helmeted general (fill 198 vs headband man 168); left merges with dark hair, top is the helmet rim. Scans (left, right, top) raw: left 15 rejected: excluded by analyst on visual check (); right 24 rejected: colour change inside run (hair/shadow/other object); top 4 rejected: excluded by analyst on visual check (). Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[1275, 1292]]; all moves [(1267, 1274, 'drift'), (1275, 1292, 'fast')]; median bg speed 0.24 px/f (top-third 0.42, side strips 0.317)
- **Shot 11**: front soldier CU; caption 'and closer' sits over the upper face (top scan hits a caption glyph); left merges with the dark tunic. Scans (left, right, top) raw: left 35 rejected: excluded by analyst on visual check (); right 38 rejected: colour change inside run (hair/shadow/other object); top 11 rejected: excluded by analyst on visual check (). Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs []; all moves [(1308, 1351, 'drift')]; median bg speed 1.03 px/f (top-third 0.91, side strips 1.06)
- **Shot 12**: front-row soldier x~267-365 (largest of 5 front heads measured: 87/82/79/78/77 px fill); both cheeks touch dark hair/helmet flaps. Scans (left, right, top) raw: left 2 rejected: excluded by analyst on visual check (); right 4 rejected: excluded by analyst on visual check (); top 12 rejected: run too long. Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[1361, 1404]]; all moves [(1361, 1404, 'fast')]; median bg speed 7.01 px/f (top-third 9.53, side strips 7.26)
- **Shot 13**: helmeted soldier CU (fill 235 vs neighbour 207); both cheek lines touch helmet cheek flaps; top is the helmet. Scans (left, right, top) raw: left 6 rejected: excluded by analyst on visual check (); right 3 rejected: excluded by analyst on visual check (); top 21 rejected: colour change inside run (hair/shadow/other object). Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[1416, 1449]]; all moves [(1416, 1449, 'fast')]; median bg speed 3.23 px/f (top-third 1.06, side strips 3.337)
- **Shot 14**: helmeted general (fill 194 vs headband man 188); left on hair (tool rejects); top = thin line under the light helmet (kept). Scans (left, right, top) raw: left 65 rejected: run hits window end; right 5; top 4. Outer width method: derived fill+2*outline | camera fast runs []; all moves []; median bg speed 0.22 px/f (top-third 0.67, side strips 0.276)
- **Shot 15**: camera fast runs [[1542, 1631], [1657, 1693], [1700, 1756]]; all moves [(1531, 1541, 'drift'), (1542, 1631, 'fast'), (1632, 1656, 'drift'), (1657, 1693, 'fast'), (1700, 1756, 'fast')]; median bg speed 3.88 px/f (top-third 7.74, side strips 4.526)
- **Shot 16**: helmeted general (fill 204 vs headband man 203 at frame edge); top is the dark helmet rim; right on hair (tool rejects). Scans (left, right, top) raw: left 13; right 25 rejected: colour change inside run (hair/shadow/other object); top 16 rejected: excluded by analyst on visual check (). Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs []; all moves [(1763, 1810, 'drift')]; median bg speed 1.09 px/f (top-third 0.63, side strips 0.97)
- **Shot 17**: cap height from f1886 caption 'which' (mid-frame caption 'flying' has no capital/h,t,l,k,b,d, or only 'f') | army crowd only, heads ~30-40 px; tool cannot segment single crowd heads reliably (fill leaks): unreadable | camera fast runs [[1823, 1895]]; all moves [(1823, 1895, 'fast'), (1896, 1907, 'drift')]; median bg speed 7.24 px/f (top-third 2.30, side strips 5.665)
- **Shot 18**: camera fast runs [[1932, 1960]]; all moves [(1917, 1931, 'drift'), (1932, 1960, 'fast')]; median bg speed 6.71 px/f (top-third 7.63, side strips 5.068)
- **Shot 19**: cap height from f1968 caption 'single' (mid-frame caption 'misses.' has no capital/h,t,l,k,b,d, or only 'f') | headband man; right scan sits at the corner of the hair notch, excluded; left on hair (tool rejects). Scans (left, right, top) raw: left 104 rejected: run hits window end; right 17 rejected: excluded by analyst on visual check (); top 7. Outer width method: fill only (outline unreadable) | outer width = fill width (lower bound; outline unreadable) | camera fast runs [[1969, 1981]]; all moves [(1969, 1981, 'fast')]; median bg speed 0.09 px/f (top-third 5.59, side strips 4.315)
