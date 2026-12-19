# Cape Cod round 4: verify slice 3, TEXT AND SAFE AREAS

**Video:** /root/cc/out/cc_r4_2k.mp4. ffprobe: 1440x2560, 30/1, 1817 frames.
**Verifier:** independent text agent, round 4. All inputs were opened read-only. The frozen blend /root/cc/out/cc4b.blend (sha256 e3bd09e0…, as named in COMMON_r4) was opened in Blender background mode and never saved. My scratch files are in /tmp/claude-verify-text-r4/. This report is the only file I wrote outside that folder.

**Spec note:** the master guide on the mount now hashes to 4c68f196… (v1.20; last line be.12). COMMON names 37670bcf… (v1.7, which the v1.8 addendum confirms is preserved byte for byte above it). The caption sections used (d, l.4, x.7, v1.7 rule 314) are unchanged.

**Note on contact sheets:** /root/cc/out/sheet_*.jpg are old round-1 sheets (dated Nov 22 13:16) and show a different S01 (tourists). I used the round-4 sheets in /root/cc/out/r4/sheet_0..6.jpg and 2K frames from the r4 master only.

## Method

- **Caption list.** post.json has 162 cards, font_px 102. A `-B` import of the r4 post_cc.py (copy in my scratch) rebuilds CAPS and equals post.json exactly. The r4 change is NUMX=30 (cards containing a digit may stay up to 30 f; others still DWMAX 17 f).
- **Full-frame streaming pass** (fpass.py; one 2K frame in RAM at a time, all 1817 frames): each frame is scored against Montserrat Black 102 px fill/outline templates for the expected card and the 2 cards either side; fill p2, outline p98, luma mean/std outside the caption band.
- **Geometry** from templates, cross-checked in the video on f160, 256, 836, 1046, 1314.
- **Lag:** cards rebuilt from vo_trim.wav.words.json (+0.1 s) with the builder's fixwords/chunk rules; lag = card start frame minus word onset frame.
- **Face probe, every frame, on cc4b.blend** (faceprobe.py): per shot, other CHR_ collections excluded, capprobe face-disc definition, scored against the builder capboxes.py box (+18 px) and the actually drawn box (7 px stroke + 4/5 px shadow + blur). 2949 face-disc records over 36 characters. Positions agree with the render (e.g. S09_carry at x 0.07, y 69 % H at f1000, matching the 2K frame).
- **rick-spec/captions.py** run on the master.
- **Frames viewed:** all 7 r4 sheets; 2K frames or crops 0, 24, 104, 108, 112, 116, 222, 246, 540, 560, 575, 660-750 (every 12th), 790-800, 816-858 (every 6th), 960-1002, 1260, 1300, 1422, 1440, 1452, 1470, 1482, 1530, 1560, 1590, 1620, 1680, 1698, 1716, 1740, 1764, 1782, 1790, 1800, 1809, 1816.

## Table

| ID | PASS/FAIL | evidence |
|---|---|---|
| T1 caption box bottom 71.7 ±0.5 % H | PASS | Template fill bottom over 106 cards without descenders: median **71.72 %** (71.68-71.76). Video: "New" f256, "Nauset" f1046, "Encounter." f1314, "in 1620" f160 all end at row 1835 = 71.72 %. Streaming pass median bottom row 1835. Descenders max 72.50 %. captions.py bottom 71.7 %. |
| T2 cap height 70-84 px @2560 | PASS | Fill height **72 px** (rows 1764-1835) at f256, f1046, f1314. captions.py box 56 px @1920 = 75 px @2560. |
| T3 centred 50 ±0.5 % | PASS | Templates: median 49.97 %, range 49.79-50.17 %. Video per-card median centre 49.24-50.69 % range over captioned frames is from in-world white merging; spot checks f256 50.10, f1046 50.17, f836 49.83, f1314 50.14, f160 50.0 %. captions.py 49.9 %. |
| T4 ≤3 words; median width ≤50 % W | PASS | 123 cards 1 word, 39 cards 2 words (max 2). Median width **21.3 % W** (templates), 21.2 % (video per card). **Max 55.6 % W** "the Mayflower" f169-185 (video 55.6 %), under Rick's widest ~62 %. captions.py median 23.4 %; its max 73.8 % is a merge with in-world white. |
| T5 lag ≤ +2 f; on screen ≥79 % | PASS | Swaps: 0 of 1817 frames best-match a card other than post.json's; gap frames fill purity ≤ 0.0023 (no stray caption). **Lag over 162 cards: min −3.0 (f0 hook), max 0.0, mean −0.45, median −0.40 f.** Histogram: −3 f: 1; −1 to −0.5: 67; −0.5 to 0: 77; exactly 0: 17; later than 0: **0**. On screen **1703/1817 = 93.7 %**. |
| T6 Montserrat Black white, outline, shadow, crisp above dissolves | PASS | Every captioned frame: fill score 1.000, outline score 1.000; fill p2 ≥ **250**, outline p98 ≤ **17**. 90 captioned dissolve frames (of 119): fill p2 ≥ 251, outline p98 ≤ 13.8, fill score 1.000. Outline 7 px @1440 (f256 row 1799) = 5.25 px @1080. Shadow side vs opposite side luma: 115/185 (f250), 81/148 (f1300), 62/122 (f1470), 42/106 (f1800). |
| T7 [C] caption never covers a face or the poster | PASS | Every-frame probe (all 1817 frames, not only every 6th): **0 face discs intersect the builder box or the drawn box.** Faces near the 68-73 % band: S08_sailA f689-703 and S09_carry f978-1012 only; both clear on 2K crops (sailor's head ends far above the text, beard/body behind "griped,"/"“Pick a" f684-702; S09_carry face at x 0-23 % W vs "called"/"Hill." at 42-62 % W, f984, f1002). S01 f108 (builder's old capprobe frame) now shows the route sign, no face. S09_look (round-3 hit f928-935) no longer near the band (face y 55-58 % at f786-800). **Poster:** white frame bottom row 1724 vs "first." stroke top 1746 at f1800 (22 px); at f1809 frame 1734 vs stroke 1746 (**12 px**, tight but clear); poster art ends higher. f1810-1816 no caption. |
| Rule 288 [C] CAPPROBE 0 | PASS | Every-frame rerun: 0 hits with builder box, 0 with drawn box. |
| S8 1-4 concrete numbers, digits | PASS | "in 1620" f135-165, "121" f1513-1543, "a 94-year-old" f1575-1605. "five weeks" spelled as in script.md. |
| R11 [C] numbers not spelled out | PASS | 1620, 121, 94 are digits (ASR "A hundred and twenty-one", "ninety-four-year-old" merged). |
| R09 [C] captions not too big | PASS | captions.py box 56 px @1920 (fault 61-66). Cap 72 px @2560. |
| R10 [C] captions not too wide | PASS | Median 21.3 % (captions.py 23.4 %) vs fault 52-55 %; 1-2 words. |
| Caption spelling = script.md | PASS | 201 caption tokens vs 201 tokens of the script.md VO paragraph: 0 mismatches; the only raw differences are curly vs straight quotes (“Pick, beach!”, “That's, one.”). Checked: Pilgrims' (f78), Nauset (f1044), 121 (f1513), 94-year-old (f1575), gray (f1651). |
| v1.7 cap height / baseline | PASS | Baseline row 1835 = 71.72 % (guide 71.67 %); cap 72 px (guide 72 @2560). |
| v1.7 cards per word 0.77-0.85 | PASS | 162/208 spoken words = **0.779**. |
| v1.7 dwell mean 0.32-0.35 s | **FAIL** (marginal) | Mean **0.3504 s** (r3 0.342), 0.4 ms over the rule-314 ceiling; caused by NUMX (3 number cards now 1.00 s each). Inside the l.4 target 0.32-0.36. Median 0.317 s. |
| v1.7 dwell P90 0.53-0.57 s | PASS | P90 **0.567 s**, P10 0.200 s. Max 1.00 s (the 3 number cards; l.4 "over 0.9 s only across a real pause": these span spoken numbers, not pauses). |
| Cards per second 2.7-3.1 | **FAIL** (marginal) | 162/60.57 s = **2.67/s**, unchanged since round 1. |
| One word in ≥75 % of cards | PASS | 123/162 = 75.9 %. |
| l.4 / x.7 captions on screen 100 %, no gaps (guidance) | **FAIL** | 93.7 % (r3 91.6 %); 22 gaps, 107 blank frames + 7 end frames. Still blank while the word is spoken: **"121" leaves f1543, speech to f1549 (6 f)**; "a 94-year-old" 1.8 f; "most famous" 3 f; "America's" 2.2 f; "second stop." 2 f; "sandbars" 2 f. Fixed: "in 1620" (0 f). Captionless dissolves unchanged: f120-122, 276-277, 505-507, **576-583 (whole S06/S07 dissolve)**, 1326-1330, 1567-1574. |
| No caption over a black or empty frame | PASS | All 1817 frames (outside band): luma min 0.325 (f511), std min 0.102 (f580, uncaptioned); captioned frames std min 0.125. |
| Safe area: caption | PASS | Caption spans 68.4 % (top) to 72.5 % H, inside 12-80 %. |
| Safe area: key subject outside bottom 20 % / top 12 % | **FAIL** | Probe: no face centre in the bottom 20 % anywhere (S09_look fixed). Remaining: **bottom zone** S01 hook "1620" carving ~74-95 % H, cut by bottom edge f24-30; S06 compact page ~66-92 % H (f540-575); S18 "1620" ~85-100 % H, cut by bottom edge f1746-1758. **Top zone** S05_pilB face centre 0-8 % H, f428-431 and f435-437 (small background figure, head cut by top edge, sheet f432-438); S19 "PRINTS & POSTERS" sign ~3-7 % H and cut both sides at f1782. |
| In-world text legibility / spelling | PASS (notes) | All required texts readable and correctly spelled (list below). Notes: S03 "ATLANTIC" partly under the caption (f222-264); S06 compact title under "deal to"/"themselves." at f540/f560, readable f575, low contrast (faint brown on cream); S09 CORN HILL cut at right edge f912-924; S01 route sign cut at right edge f102-108; S19 shop sign edge-cut f1782. |
| Info: rule 327 (date markers) | info | "1620" on S01 carving f0-30 (before "in 1620" f135); S14 carving f1413-1440; S18 f1746-1758 (cut by bottom). The S17 rock (f1584-1674) shows no carving. Not scored. |
| Info: rule 326 (beards/hair) | info | S08 sailor (sailA) has a big full black beard (f660-762); fullbeard is usable under 333c but 326 bans "big beards". Goatees on S03/S06/S15 writer and S09/S18 Pilgrim. Not scored. |

### In-world text read (2K frames)

- **S01 route sign:** "1. CAPE COD / 2. PLYMOUTH", correct. Cut at the right edge f102-108; whole f112-120.
- **S01 carving:** "1620", whole f0-18, cut by the bottom edge f24-30.
- **S03 chart (f222, f246):** "HUDSON RIVER", "CAPE COD", "ATLANTIC", correct; red dashed course with X; ATLANTIC partly under the caption.
- **S06 compact (f540, 560, 575):** "In the name of God, Amen. / We whose names are underwritten / … do by these presents solemnly / and mutually, in the presence of God / and one of another, covenant and / combine ourselves together into / a civil body politic / Cape Cod, the 11th of November", then squiggle signatures. Correct; faint.
- **S09 sign:** "CORN HILL", correct; whole f930-1002, legible in dissolve f1008.
- **S12 sign:** "FIRST ENCOUNTER / BEACH", correct; F at the left edge f1254-1260, whole f1266-1320.
- **S14 carving:** "1620", whole f1416-1434, visible in dissolve f1440.
- **S15 journal (f1452, 1470, 1482):** left "Novemb. … we found / corn in a basket … / took it, meaning to / pay them again …"; right "Decemb. … arrows came / flying amongst us … / none hurt … / then to Plymouth …". Correct.
- **S18:** "1620" cut by the bottom edge f1746-1758.
- **S19:** "PRINTS & POSTERS" whole f1764-1776; poster "CAPE COD" / "MASSACHUSETTS" whole and clear of the caption f1782-1816.

## Round-3 FAILs: fixed in round 4?

| Round-3 FAIL | Round 4 |
|---|---|
| T7 [C] (S09_look f928-935; S01 f99 4 px) | **Fixed.** 0 face discs touch any caption box on any frame; S01 has no face near the caption. |
| Rule 288 [C] CAPPROBE | **Fixed.** 0 hits, every frame, both box definitions. |
| Cards/s 2.67 | **Not fixed** (same card list). |
| On screen 100 % / numbers blank mid-word | **Partly fixed.** 93.7 %; "in 1620" fixed, "a 94-year-old" 14 → 1.8 f, "121" 19 → **6 f** still blank while spoken; S06/S07 dissolve still captionless. |
| Safe area: key subject | **Partly fixed.** S09_look face in the bottom zone is gone; S01 carving, S06 page, S18 "1620", S05 top figure remain. |
| (new) Dwell mean | Was PASS 0.342; now 0.3504, marginal FAIL from the NUMX change. |

## Other defects in this slice
1. "121" card leaves at f1543 while "a hundred and twenty-one" runs to f1549 (6 f blank).
2. S06→S07 dissolve f576-583 has no caption (Rick: caption on top through joins).
3. Poster clearance at f1809 is 12 px between the white frame and the "first." stroke (art clear by more).
4. Last 7 frames f1810-1816 have no caption (after "first." ends).
5. Round-1 contact sheets still sit at /root/cc/out/sheet_*.jpg and could mislead reviewers.

## Final table

| ID | PASS/FAIL |
|---|---|
| T1 | PASS |
| T2 | PASS |
| T3 | PASS |
| T4 | PASS |
| T5 | PASS |
| T6 | PASS |
| T7 [C] | PASS |
| Rule 288 CAPPROBE [C] | PASS |
| S8 | PASS |
| R11 | PASS |
| R09 | PASS |
| R10 | PASS |
| Caption spelling | PASS |
| v1.7 cap/baseline | PASS |
| v1.7 cards/word 0.779 | PASS |
| v1.7 dwell mean 0.3504 | FAIL (marginal) |
| v1.7 dwell P90 0.567 | PASS |
| Cards/s 2.67 | FAIL (marginal) |
| One word ≥75 % | PASS |
| On screen 100 % / no gaps (l.4) | FAIL (93.7 %; "121" 6 f blank) |
| No caption over black | PASS |
| Safe area: caption | PASS |
| Safe area: key subject | FAIL |
| In-world text | PASS (notes) |
| Info 326 / 327 | info (not scored) |

**Count: 24 scored rows, 20 PASS and 4 FAIL. 0 critical FAILs. Both round-3 [C] FAILs (T7, rule 288) are fixed.**
