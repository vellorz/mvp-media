# Cape Cod round 2: verify slice 3, TEXT AND SAFE AREAS

**Video:** /root/cc/out/cc_r2_2k.mp4. ffprobe gives h264 1440x2560, 30/1, 1817 frames.
**Verifier:** independent text agent, round 2.

All inputs were opened read-only. The frozen blend was opened in Blender and never saved; its sha256 is still 929bca37… Scratch files are in /tmp/claude-verify-text-r2/. This report is the only file written outside that folder.

## Method (evidence produced)

**Full-frame streaming pass**
- All 1817 frames were decoded at 2K, one frame in RAM at a time (ffmpeg pipe).
- For each frame I drew Montserrat Black 102 px templates for the fill and the outline, at the post_cc.py position.
- Each frame was scored against the expected caption from post.json and against the 2 captions on each side of it. For every frame I recorded fill purity (min channel > 232), outline purity (max channel < 45), fill p2, outline p98, and frame luma mean/std outside the caption band.

**Geometry**
- Fill bounding boxes come from the templates. They match the video exactly: fill and outline scores were 1.000 on every frame.
- I cross-checked them on 2K frames f170, 256, 836, 1046, 1182 and 1314 by measuring white fill directly in the video.

**Rick tool:** rick-spec/captions.py was run on the master.

**Text and lag**
- I rebuilt the cards from vo_trim.wav.words.json using the builder's own fixwords/chunks code, from a copy run with -B so no pycache was written.
- Lag = card start frame − (word start + 0.1 s) × 30.
- Caption tokens were compared with vo_text.txt / script.md.

**Face probe (every frame, not every 2nd)**
- It ran on the frozen blend, read-only.
- For each shot, the CHR_ collections were excluded except the shot's own, and that collection's children were re-enabled, as pcrender.py does.
- I used the capprobe face-disc definition, scored against two boxes:
  - the builder capboxes.py box;
  - the actual drawn box, including the 7 px stroke and the +4/+5 px shadow.
- I also logged every on-screen face disc for the safe-area check.

**Poster:** /root/cc/bridge/posterquad.json, plus a pixel column through f1816.

**Visual checks**
- All 8 contact sheets.
- 2K frames or crops: 0, 24, 36, 96, 99, 101, 104, 107-114, 120, 123, 224, 250, 270, 560, 580, 786, 788, 790, 950, 990, 1000, 1010, 1254, 1260, 1300, 1416, 1420, 1440, 1470, 1500, 1752, 1758, 1764, 1782, 1790, 1794, 1800 and 1816.

**Note:** the caption list in cc_r2_2k.mp4.post.json is identical to round 1's (162 cards; Python equality True), and font_px is 102. Only the picture changed under the captions.

## Table

| ID | PASS/FAIL | evidence |
|---|---|---|
| T1 caption box bottom 71.7 ±0.5 % H | PASS | **Fill bottom, 106 cards without descenders:** median **71.72 %** (range 71.68-71.76). **Video check:** "New" f256, "Nauset" f1046 and "Encounter." f1314 all end at row 1835, which is 71.72 %. **With descenders:** max 72.50 %. **captions.py:** bottom 71.7 %. |
| T2 cap height 70-84 px @2560 | PASS | "New" f256, "Nauset" f1046 and "Encounter." f1314 each measure a fill height of **72 px** (rows 1764-1835). captions.py gives a box of 56 px @1920, which is 75 px @2560. |
| T3 centred 50 ±0.5 % | PASS | **Over 162 cards:** centre median 49.97 %, min 49.79 %, max 50.17 %. **Video:** f256 50.10 %, f836 49.83 %, f1182 49.90 %. **captions.py:** 49.9 %. |
| T4 ≤3 words; median width ≤50 % W | PASS | **Words per card:** 123 cards of 1 word, 39 of 2 words; max 2. **Width:** median **21.3 % W**; max **55.6 % W** ("the Mayflower", f169-184, measured in the video at f170). That max is under Rick's widest of about 62 %. **captions.py:** median 25.6 %. Its max of 89.2 % is a merge with in-world text: none of the 162 drawn cards is wider than 55.6 %. |
| T5 lag ≤ +2 f; on screen ≥79 % | PASS | **Swap frames:** every frame best-matches its post.json card, with 0 mismatches over 1817 frames, so each swap lands on the exact recorded frame. **Lag over 162 cards:** min −3.0 (the f0 hook, forced to frame 0), max **0.0**, mean −0.45, median −0.40 f. **Lag distribution:** 1 card at −3 f, 67 cards from −1 to −0.5 f, 77 from −0.5 to 0 f, 17 at exactly 0 f, **0 later than 0**. **On screen:** 1817/1817 frames = **100 %**, with no gaps (captions.py: 0.99 of sampled frames). |
| T6 Montserrat Black white, outline, shadow, crisp above dissolves | PASS | **Template match:** all 1817 frames match at fill 1.000 / outline 1.000. **Outline:** 7 px @1440 (f256, measured left of "N"), which is 5.25 px @1080 (spec 4-6). **Shadow:** offset +4/+5 px @1440 (about +3/+3.75 @1080). Luma on the shadow side vs the opposite side: 90.9 vs 183.8 (f250), 59.7 vs 105.7 (f1470), 42.7 vs 105.9 (f1800). **Over all frames, including the 14 dissolves:** fill p2 ≥ **250**, outline p98 ≤ **16**. The caption is never blended. |
| T7 [C] caption never covers a face or the poster | **FAIL [C]** | **The face is covered, and this is new in round 2.** S01_tourB walks across the frame right through "second stop." (f95-123). The every-frame probe puts the face disc centre at 71.9-73 % H, inside the caption box, on **f97-104 (8 frames)**. **2K frames:** at **f99** the caption runs across the tourist's eyes and mouth; at **f101** "second stop." sits across the lower face; at f104 the caption touches the right edge of the face; at f96 and f107 the face is beside the caption. In round 1 the hit was only a hat brim (f108); now the facial features are under the text. **Other faces near the 68-73 % band:** S09_look f784-790 (2K f786 and f790: the face is right of "one"/"hill", clear), S09_wamp f970-1012 and S09_carry f986-1012 (f990, f1000 and f1010 are clear). **Poster:** the bottom of the poster quad is at most 65.82 % H (f1815). The white frame/mat ends at row 1734 (67.7 %) at f1816. The caption outline starts at about row 1745 (68.2 %), so the gap to the frame is about 10 px and the gap to the poster art about 60 px. The poster is clear (f1790, 1794, 1800, 1816). |
| Rule 288 [C] CAPPROBE 0 | **FAIL [C]** | My every-frame rerun with the builder capboxes.py box definition gives **1 hit: S01_tourB, f97-104, n=8**, card "second stop.". The actual drawn box gives the same 8 frames. Round 1 was 1 frame (f108); round 2 is worse. |
| S8 1-4 concrete numbers, digits | PASS | Numbers in the captions: "in 1620" f135-168, "121" f1513-1548, "a 94-year-old" f1575-1605. "five weeks" f595-615 is spelled out as in script.md. |
| R11 [C] numbers not spelled out | PASS | 1620, 121 and 94 are digits. The ASR "A hundred and twenty-one" and "ninety-four-year-old" are merged into "121" and "94-year-old". |
| R09 [C] captions not too big | PASS | The captions.py box is 56 px @1920, against the Dresden fault of 61-66 px. Cap height is 72 px @2560 (= 54 @1920). |
| R10 [C] captions not too wide | PASS | Median width 21.3 % (captions.py 25.6 %), against the fault of 52-55 %. Cards are 1-2 words, against the fault of 2-4. |
| Caption spelling = script.md | PASS | 201 caption tokens against 201 script tokens: **0 mismatches** (curly quotes are treated as quotes). Checked tokens: Pilgrims' (f78), Nauset (f1044), 121 (f1513), 94-year-old (f1575), gray (f1651). The quote cards are “Pick a (f701), the beach!” (f751), “That's (f1686) and the one.” (f1696). |
| v1.7 cap height / baseline | PASS | Baseline row 1835 = 71.72 % (guide 71.67 %). Cap height 72 px (guide 72 @2560). |
| v1.7 cards per word 0.77-0.85 | PASS | 162 cards / 208 spoken words = **0.779**. |
| v1.7 dwell mean 0.32-0.35 s | **FAIL** | Mean **0.374 s**. The median is 0.317 s (PASS against 0.30-0.33). Not changed since round 1. |
| v1.7 dwell P90 0.53-0.57 s | **FAIL** | P90 **0.663 s**, P10 0.200 s. **Longest cards:** "121" 1.20 s, "in 1620" 1.13 s, "a 94-year-old" 1.03 s, "themselves." 1.00 s, "with arrows." 0.97 s, "second stop." 0.93 s. **Real pauses:** "121" and "a 94-year-old" have 0.00 s gap to the next word, and "in 1620" has 0.14 s. They run over 0.9 s with no real pause, which l.4 does not allow. Not changed since round 1. |
| Cards per second 2.7-3.1 (v1.5 F) | **FAIL** (marginal) | 162 / 60.57 s = **2.67/s** (2.66 swaps/s). Not changed since round 1. |
| One word in ≥75 % of cards | PASS | 123/162 = 75.9 %. |
| No caption over a black or empty frame | PASS | Over 1817 frames, excluding the caption band: luma min 0.331 (f514), std min 0.112 (f580). There is no black or empty frame. |
| Safe area: caption | PASS | The caption runs from 68.4 % (top) to 72.5 % H, inside the 12-80 % zone. |
| Safe area: key subject outside bottom 20 % / top 12 % | **FAIL** | **Bottom 20 % zone:** <br>- S01 hook f0-30: the "1620" carving sits at about 78-92 % H (2K f0, f24), and at f24-30 it is cut by the bottom edge. <br>- S01 f95-108: the tourist face crosses the band (see T7). <br>- S09_look f790-794: face centre at 81.6-100 % H (2K f790). <br>- S06 f510-583: the compact page sits at about 70-95 % H, and its first lines are under the caption (f560). <br>- S18 f1746-1758: "1620" is cut by the bottom edge (sheet f1752, f1758). <br>**Top 12 % zone:** <br>- S05_pilB f428-437: face centre at 0-8 % H. <br>- S15_writer: the face disc reaches 8 % H, with the hat at the top edge (f1476-1494), though the eyes are at about 19-21 %. <br>Round 1's S03 top-edge cut is fixed: the master's face centre is at 25-32 % H. |
| In-world text legibility / spelling | PASS (with notes) | Every in-world text required by the shot list is now readable and spelled correctly; see the list below. **Route sign:** whole from f112 to the dissolve at f120-127 (about 12 f). **Notes:** <br>- f1254-1260: the "F" of FIRST ENCOUNTER touches the left edge (whole from about f1278 to f1330). <br>- S15 journal: the left page is cut at the left edge at f1470 ("ovemb."). <br>- S06 compact: the first lines are under "themselves." at f560. |

### In-world text read (2K frames)

**S01 route sign**
- Reads "1. CAPE COD / 2. PLYMOUTH".
- **Readable in round 2:** cut at the right edge on f108-111, whole on f112-119 (2K f114, f120), and dissolving out over f120-127 while still legible at f123.
- Spelling is correct. Round 1 had it edge-on; this is **fixed**.

**S01 rock carving**
- Reads a full "1620" at f0 (round 1 read "620"; **fixed**).
- It is in the bottom UI zone, and at f24-30 it is cut by the bottom edge.

**S03 chart (f216-270)**
- Reads "HUDSON RIVER" (whole at f224 and f250; the H touches the left edge at f270), "ATLANTIC" and "CAPE COD" (CAPE COD is cut to "CAPE CO" at the right edge at f270).
- It is now upright to the camera (round 1 had it upside down; **fixed**). Spelling is correct.
- The red dashed course line is visible.

**S06 compact page (f560)**
- Reads "We whose names are underwritten … do by these presents solemnly / and mutually, in the presence of God / and one of another, covenant and / combine ourselves together into / a civil body politic … / Cape Cod, the 11th of November", followed by squiggle signatures.
- "In the name of God, Amen." is under the caption and is faintly visible during the dissolve at f580.
- Spelling is correct. The page is small, and it sits in the bottom zone.

**S09 CORN HILL sign**
- Reads "CORN HILL", readable and whole on about f930-1012 (2K f950, f990, f1000).
- Round 1 had it edge-on; this is **fixed**. Spelling is correct.

**S12 sign**
- Reads "FIRST ENCOUNTER / BEACH", correctly spelled.
- The "F" touches the left edge at f1254 and f1260, and the sign is whole from about f1278 to f1330 (2K f1300).

**S14 carving**
- Reads "1620" at f1416, f1420 and f1440. No post covers it at f1416 (round 1 had a post partly covering it).

**S15 journal (f1446-1510)**
- Left page: "[N]ovemb. … we found / corn in a basket … / took it, meaning to / pay them again …".
- Right page: "Decemb. … arrows came / flying amongst us … / none hurt … / then to Plymouth …".
- Spelling is correct. The left edge is cut at f1470.

**S16/S17 (1741)**
- The rock carries **no** "1620" (sheet f1518-1712, 2K f1610 and f1620). Round 1's anachronism is **fixed**.

**S19 payoff**
- The shop sign reads "PRINTS & POSTERS" (f1764-1776). It is cut to "RINTS & POSTERS" at f1782.
- The poster reads "CAPE COD" and "MASSACHUSETTS" (f1782-1816). It is whole and clear of the caption.

## Round-1 FAILs: fixed in round 2?

| Round-1 FAIL | Round 2 |
|---|---|
| Rule 288 [C] CAPPROBE (S01 f108) | **Not fixed; worse.** The hit is now 8 frames (f97-104), and the caption covers the tourist's eyes and mouth (f99, f101). |
| Dwell mean 0.374 s | Not fixed: the caption list is identical. |
| Dwell P90 0.663 s | Not fixed: the caption list is identical. |
| Cards per second 2.67 | Not fixed: the caption list is identical. |
| Safe area | Partly fixed. S03 is fixed. Still failing: the S01 carving in the bottom zone, the S06 page, S18 "1620" cut at the bottom, the S09 head, and the S05 top. |
| In-world legibility | **Fixed.** The route sign, CORN HILL and the chart are all now readable. |

## Other defects in this slice
1. **S01 f95-108.** S01 was extended to f127, and the tourist now walks across the frame through the caption band during "second stop." This is the T7 [C] failure, visible at 2K f99 and f101.
2. **Captions over in-world text.** "themselves." covers the first lines of the compact page (f554-583). "Wampanoag"/"the" sit over the basket area (f828-846), but no text is there.
3. **Poster clearance is tight.** The poster's white frame ends about 10 px above the caption outline on f1800-1816. The poster art itself is clear by about 60 px.
4. **Longest cards with no pause.** "121" (1.20 s) and "a 94-year-old" (1.03 s) run into the next word with no pause.

## Final table

| ID | PASS/FAIL |
|---|---|
| T1 | PASS |
| T2 | PASS |
| T3 | PASS |
| T4 | PASS |
| T5 | PASS |
| T6 | PASS |
| T7 | **FAIL [C]** (S01 f97-104, face under "second stop.") |
| Rule 288 CAPPROBE | **FAIL [C]** (8 frames) |
| S8 | PASS |
| R11 | PASS |
| R09 | PASS |
| R10 | PASS |
| Caption spelling | PASS |
| v1.7 cap/baseline | PASS |
| v1.7 cards/word 0.779 | PASS |
| v1.7 dwell mean 0.374 | FAIL |
| v1.7 dwell P90 0.663 | FAIL |
| Cards/s 2.67 | FAIL (marginal) |
| One word ≥75 % | PASS |
| No caption over black | PASS |
| Safe area: caption | PASS |
| Safe area: key subject | FAIL |
| In-world text | PASS (notes) |

**Count: 23 rows, 17 PASS and 6 FAIL. 2 of the FAILs are [C]: T7 and rule 288, both from the same S01 f97-104 defect.**
