# Cape Cod round 3: verify slice 3, TEXT AND SAFE AREAS

**Video:** /root/cc/out/cc_r3_2k.mp4. ffprobe gives h264 1440x2560, 30/1, 1817 frames.
**Verifier:** independent text agent, round 3.

All inputs were opened read-only. I opened the frozen blend /home/user/mvp-media/render-test/cc1/cc.blend in Blender and never saved it. Its sha256 is 178332ce… before and after. My scratch files are in /tmp/claude-verify-text-r3/. This report is the only file I wrote outside that folder.

**Note on the spec file:** the master guide on the mount now hashes to c24c366a…, not the 37670bcf… named in COMMON_r3.md. Its last line is a be.1 / v1.9 note. The caption sections I used are unchanged in substance: d, l.4, x.7 and the v1.7 addendum (rule 314).

## Method (evidence produced)

**Caption list**
- cc_r3_2k.mp4.post.json has 162 cards and font_px 102. The texts and start frames are the same as round 2.
- 23 cards now end earlier, because post_cc.py r3 adds `DWMAX=17` (a card leaves at most 17 f after it starts).
- I imported a copy of post_cc.py with `-B` and rebuilt its CAPS. They equal post.json exactly.

**Full-frame streaming pass**
- I decoded all 1817 frames at 2K, one frame in RAM at a time.
- Each frame was scored against Montserrat Black 102 px fill and outline templates for the expected card and the 2 cards on each side. In a gap, the nearest card was used.
- Per frame I recorded fill purity, outline purity, fill p2, outline p98, and the frame luma mean/std outside the caption band.

**Geometry**
- Card geometry comes from the templates, which match the video at 1.000 on every captioned frame.
- I cross-checked it by measuring white fill directly in the video on f170, 256, 836, 1046, 1182 and 1314.

**Lag**
- I rebuilt the cards from vo_trim.wav.words.json (+0.1 s) with the builder's own fixwords/chunks code.
- Lag = card start frame − word onset frame.

**Face probe, every frame, on the frozen blend**
- For each shot, CHR_ collections other than the shot's own were excluded.
- I used the capprobe face-disc definition and scored it against two boxes: the builder capboxes.py box (+18 px margin) and the actually drawn box (7 px stroke plus +4/+5 shadow).
- I logged every on-screen face disc for the safe-area check.

**Other tools**
- rick-spec/captions.py was run on the master.
- I measured the poster frame from pixel columns at f1790, f1800 and f1816. The posterquad.json timestamp predates the r3 render, so I did not rely on it.

**Frames viewed**
- All 7 r3 contact sheets.
- 2K frames or crops: 0, 24, 94-112 (every frame), 116, 124, 224, 250, 270, 560, 571, 573, 580, 920-940 (every 2nd), 930, 1000, 1250, 1260, 1280, 1300, 1416, 1422, 1428, 1443, 1470, 1490, 1720, 1740, 1752, 1758, 1764, 1782, 1790, 1800 and 1816.
- f6 samples: 426, 432, 438 and 972-1008.

## Table

| ID | PASS/FAIL | evidence |
|---|---|---|
| T1 caption box bottom 71.7 ±0.5 % H | PASS | **Fill bottom over 106 cards without descenders:** median **71.72 %** (71.68-71.76). **Video:** "New" f256, "Nauset" f1046 and "Encounter." f1314 all end at row 1835 = 71.72 %. **With descenders:** max 72.50 %. **captions.py:** bottom 71.7 %. |
| T2 cap height 70-84 px @2560 | PASS | Fill height **72 px** (rows 1764-1835) at f256, f1046 and f1314. The font "H" bbox is 72 px. captions.py gives a box of 56 px @1920, which is 75 px @2560. |
| T3 centred 50 ±0.5 % | PASS | **162 cards:** centre median 49.97 %, min 49.79 %, max 50.17 %. **Video:** f256 50.10 %, f836 49.83 %, f1046 50.17 %. **captions.py:** 49.9 %. |
| T4 ≤3 words; median width ≤50 % W | PASS | 123 cards have 1 word and 39 have 2 (max 2). **Width:** median **21.3 % W**. **Max 55.6 % W** is "the Mayflower" (f169-185), measured 55.6 % in the video at f170, under Rick's widest of about 62 %. **captions.py:** median 25.6 %. Its max of 95.7 % is a merge with in-world white, and no drawn card is over 55.6 %. |
| T5 lag ≤ +2 f; on screen ≥79 % | PASS | **Swaps:** 0 frames in 1817 best-match a card other than the post.json one, and every gap frame has fill purity ≤ 0.010, so no stray caption. **Lag over 162 cards:** min −3.0 (the f0 hook), **max 0.0**, mean −0.45, median −0.40 f. **Lag histogram:** −3 f: 1 card; −1 to −0.5: 67; −0.5 to 0: 77; exactly 0: 17; **later than 0: 0**. **On screen:** 1664/1817 = **91.6 %** (round 2: 100 %), against ≥79 %. |
| T6 Montserrat Black white, outline, shadow, crisp above dissolves | PASS | **Every captioned frame:** fill score 1.000 and outline score 1.000. **Fill p2:** ≥ **250**. **Outline p98:** ≤ **14.9**. **Inside the 119 dissolve frames (90 captioned):** fill p2 ≥ 252, outline p98 ≤ 12. **Outline:** 7 px @1440 (f256), which is 5.25 px @1080 (spec 4-6). **Shadow:** offset +4/+5. Luma on the shadow side vs the opposite side: 111.6/205.3 (f250), 87.7/154.2 (f1300), 64.5/119.6 (f1470), 46.0/109.6 (f1800). |
| T7 [C] caption never covers a face or the poster | **FAIL [C]** (narrow) | **S01 (round-2 defect): largely fixed.** The tourist's face is now above the caption, and no eyes or mouth are under text (2K f96-104, all frames). At **f99**, "stop." sits under the chin: face skin ends at row 1760 and caption ink starts at row 1771. That leaves about 4 px between the head outline and the caption stroke. The gap is 18 px at f100, 28 px at f101 and 44 px at f102. **New: S09_look, f928-935 (8 frames).** A foreground Pilgrim head rises from the bottom edge. Its face disc **intersects the actual drawn caption box** ("it back" / "the next"), and the caption text lies across the hat over the top of that head (2K f930, f932). The eyes are at about 78-100 % H, below the text. **Other faces near the 68-73 % band:** S09_wamp f970-1012 and S09_carry f986-1012 are clear (f6 frames 972-1008). **Poster:** clear. At f1816 the poster art ends at about row 1684 (65.8 %), and the white frame/mat at about row 1736 (67.8 %). The "first." stroke starts at about row 1744, so the frame gap is about 5-10 px and the art gap about 60 px (f1790, f1800, f1816). |
| Rule 288 [C] CAPPROBE 0 | **FAIL [C]** | **Every-frame rerun, builder capboxes.py box:** **2 hits.** S01_tourB f98-100 (n 3, "second stop.") and **S09_look f928-935** (n 8, "it back"/"the next"). **Actual drawn box:** S01 f99 (n 1) and S09 f928-935 (n 8). Round 2 was S01 f97-104. S01 is improved, but the probe is not 0, and S09 is a new hit. |
| S8 1-4 concrete numbers, digits | PASS | "in 1620" f135-152, "121" f1513-1530, "a 94-year-old" f1575-1592. "five weeks" is spelled out as in script.md. |
| R11 [C] numbers not spelled out | PASS | 1620, 121 and 94 are digits. The ASR "A hundred and twenty-one" and "ninety-four-year-old" are merged into "121" and "94-year-old". |
| R09 [C] captions not too big | PASS | captions.py box 56 px @1920, against the fault of 61-66 px. Cap height 72 px @2560 (54 @1920). |
| R10 [C] captions not too wide | PASS | Median width 21.3 % (captions.py 25.6 %), against the fault of 52-55 %. Cards have 1-2 words. |
| Caption spelling = script.md | PASS | 201 caption tokens against the 201 tokens of the script.md / vo_text.txt VO: **0 mismatches** (curly quotes treated as quotes). Checked: Pilgrims' (f78), Nauset (f1044), 121 (f1513), 94-year-old (f1575), gray (f1651). Quote cards: “Pick a (f701), the beach!” (f751), “That's (f1686), the one.” (f1696). |
| v1.7 cap height / baseline | PASS | Baseline row 1835 = 71.72 % (guide 71.67 %). Cap height 72 px (guide 72 @2560). |
| v1.7 cards per word 0.77-0.85 | PASS | 162 / 208 spoken words = **0.779**. |
| v1.7 dwell mean 0.32-0.35 s | PASS | Mean **0.342 s** (round 2: 0.374). Median 0.317 s (target 0.30-0.33). |
| v1.7 dwell P90 0.53-0.57 s | PASS | P90 **0.567 s** (round 2: 0.663). P10 0.200 s. Max 0.567 s (cap of 17 f). |
| Cards per second 2.7-3.1 (v1.5 F / l.4) | **FAIL** (marginal) | 162 / 60.57 s = **2.67/s**. Not changed since round 1. |
| One word in ≥75 % of cards | PASS | 123/162 = 75.9 %. |
| l.4 / x.7 captions on screen 100 %, no gaps (extra row, guidance) | **FAIL** | This is new in round 3, caused by DWMAX. There are 22 gaps and 153 blank frames. **Gaps where the word is still being spoken:** <br>- **"121"** leaves at f1530, but "a hundred and twenty-one" runs to f1549, giving **19 f blank mid-number**. <br>- **"a 94-year-old"** leaves at f1592, with speech to f1607: **14 f blank**. <br>- **"in 1620"** leaves at f152, with speech to f165: **13 f blank**. <br>- "America's" 2 f, "most famous" 3 f, "second stop." 2 f, "sandbars" 2 f, "with arrows." 1.2 f. <br>**Dissolves with no caption:** the whole S06/S07 dissolve f576-583, plus f120-122, 276-277, 505-507, 1326-1330 and 1567-1574. Rick keeps cards until the next swap; the l.4 target is 100 %. |
| No caption over a black or empty frame | PASS | Over 1817 frames, excluding the caption band: luma min 0.306 (f254) and std min 0.112 (f580). Over captioned frames, std min 0.146. There is no black or empty frame. |
| Safe area: caption | PASS | The caption spans 68.4 % (top) to 72.5 % H, inside the 12-80 % zone. |
| Safe area: key subject outside bottom 20 % / top 12 % | **FAIL** | **Bottom 20 % zone:** <br>- S01 hook f0-30: the "1620" carving is at about 74-92 % H (2K f0), and at f24 it is cut by the bottom edge. <br>- **S09_look f927-946:** face centre in the bottom 20 % (probe). The face fills the lower frame, cut by the bottom edge (2K f924-940). <br>- S06 f554-583: the compact page is at about 70-90 % H. <br>- S18 f1740-1758: "1620" sits at about 88-100 % H and is cut by the bottom edge (2K f1752, f1758). <br>**Top 12 % zone:** S05_pilB f428-437 has its face centre at 0-8 % H. It is a small background figure whose head is cut by the top edge (f432). <br>The S01 tourist face is no longer in the band. |
| In-world text legibility / spelling | PASS (with notes) | Every required text is readable and correctly spelled; see the list below. **Notes:** <br>- S12 "F" of FIRST touches the left edge at f1250-1260. <br>- S15 journal left page cut at the left edge (f1470, f1490). <br>- S19 shop sign cut at both edges at f1782. <br>- Chart "ATLANTIC" is partly under the caption (f224-270). |
| Info: rule 327 (date markers) | info | "1620" shows on the S01 carving f0-30, ahead of "in 1620" at f135-152, so it does not change with the narration. It shows again on the S14 carving f1413-1443 ("rock?") and on S18 f1740-1758, where the bottom edge cuts it. The S16/S17 1741 rock carries no 1620 (sheet f1530-1710). Not scored. |
| Info: rule 326 (beards/hair) | info | Slim mustaches only (S03 master, S06 and S15 writers, S09 Pilgrim). No big beard or long-hair slab was seen on the sheets. Not scored. |

### In-world text read (2K frames)

**S01 route sign**
- Reads "1. CAPE COD / 2. PLYMOUTH" (correct).
- Cut at the right edge at f108. Whole at f112 and f116. Dissolving out at f124 but still legible.

**S01 rock carving**
- "1620" is whole at f0 and cut by the bottom edge at f24.

**S03 chart (f224, 250, 270)**
- Reads "HUDSON RIVER", "CAPE COD" and "ATLANTIC", correctly spelled.
- ATLANTIC is partly under the caption.
- The red dashed course line is visible.

**S06 compact page (f560, 571, 573)**
- Reads "In the name of God, Amen. / We whose names are underwritten … do by these presents solemnly / and mutually, in the presence of God / and one of another, covenant and / combine ourselves together into / a civil body politic … / Cape Cod, the 11th of November", followed by squiggle signatures.
- Spelling is correct.
- The title is under "themselves." at f560 and readable in the gap from f571.

**S09 sign**
- Reads "CORN HILL" (correct), whole on f930, 972-1008 and 1000. Still legible in the dissolve at f1008.

**S12 sign**
- Reads "FIRST ENCOUNTER / BEACH" (correct).
- The F touches the left edge at f1250-1260. Whole at f1280-1320.

**S14 carving**
- "1620" is whole and unobstructed at f1416, f1422 and f1428. It is still visible in the dissolve at f1440.

**S15 journal (f1470, f1490)**
- Left page: "[Nov]emb. … we found / [c]orn in a basket / took it, meaning to / pay them again …". The left edge is cut.
- Right page: "Decemb. … arrows came / flying amongst us … / none hurt … / then to Plymouth …".
- Spelling is correct.

**S18**
- "1620" is cut by the bottom edge (f1752, f1758).

**S19**
- Sign "PRINTS & POSTERS" is whole at f1764 and edge-cut at f1782.
- The poster reads "CAPE COD" and "MASSACHUSETTS" (f1770, f1800). It is whole and clear of the caption.

## Round-2 FAILs: fixed in round 3?

| Round-2 FAIL | Round 3 |
|---|---|
| T7 [C] (S01 f97-104, face under "second stop.") | **S01 fixed in substance.** No facial features are under text; at f99 the chin is about 4 px clear. **Still FAIL** because of a new S09_look overlap at f928-935. |
| Rule 288 [C] CAPPROBE | **Not fixed.** 2 hits: S01 f98-100 (builder box, 18 px margin) and new S09 f928-935. |
| Dwell mean 0.374 s | **Fixed:** 0.342 s. |
| Dwell P90 0.663 s | **Fixed:** 0.567 s. |
| Cards/s 2.67 | **Not fixed** (same card list). |
| Safe area: key subject | **Not fixed.** The S01 carving, S06 page, S18 "1620" and S05 top are unchanged, and S09_look is now a full face in the bottom zone at f927-946. The S01 tourist band issue is gone. |

## Other defects in this slice
1. **The dwell cap blanks the caption mid-word.**
   - "121": 19 f blank while "a hundred and twenty-one" is still spoken (f1530-1549).
   - "a 94-year-old": 14 f blank (f1592-1606).
   - "in 1620": 13 f blank (f152-165).
   - The three key numbers lose their caption while still being spoken. The fix that passes dwell is more cards (split long spoken numbers), not removing the card.
2. **S09 f924-946.** A giant foreground Pilgrim head rises from the bottom edge, and the caption rides across its hat (f928-935). The face sits in the bottom UI zone.
3. **Captionless dissolves.** The S06→S07 dissolve f576-583 has no caption at all, against the Rick rule "caption on top at full opacity" at joins.
4. **Tight poster clearance.** The "first." stroke is about 5-10 px under the poster's white frame at f1800-1816. The art itself is clear by about 60 px.

## Final table

| ID | PASS/FAIL |
|---|---|
| T1 | PASS |
| T2 | PASS |
| T3 | PASS |
| T4 | PASS |
| T5 | PASS |
| T6 | PASS |
| T7 | **FAIL [C]** (S09_look f928-935 face disc under caption; S01 now clear by about 4 px at f99) |
| Rule 288 CAPPROBE | **FAIL [C]** (S01 f98-100, S09 f928-935) |
| S8 | PASS |
| R11 | PASS |
| R09 | PASS |
| R10 | PASS |
| Caption spelling | PASS |
| v1.7 cap/baseline | PASS |
| v1.7 cards/word 0.779 | PASS |
| v1.7 dwell mean 0.342 | PASS |
| v1.7 dwell P90 0.567 | PASS |
| Cards/s 2.67 | FAIL (marginal) |
| One word ≥75 % | PASS |
| On screen 100 % / no gaps (l.4) | FAIL (91.6 %; numbers blank mid-word) |
| No caption over black | PASS |
| Safe area: caption | PASS |
| Safe area: key subject | FAIL |
| In-world text | PASS (notes) |
| Info 326 / 327 | info (not scored) |

**Count: 24 scored rows, 19 PASS and 5 FAIL. 2 of the FAILs are [C]: T7 and rule 288. The dwell mean and P90 FAILs from round 2 are fixed; the gaps that caused the new l.4 FAIL come from the same dwell fix.**
