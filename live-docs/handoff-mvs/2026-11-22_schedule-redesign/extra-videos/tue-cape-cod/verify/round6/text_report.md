# Cape Cod round 6: verify slice 3, TEXT AND SAFE AREAS

**Video:** /root/cc/out/cc_r6_2k.mp4. ffprobe with counted frames: 1440x2560, 30/1, 1817 frames, 60.567 s.
**Verifier:** independent text agent, round 6. All inputs were opened read-only. I copied the two frozen blends to my scratch folder and opened only the copies, in Blender background mode, and never saved them:
- /root/cc/out/cc5.blend, copy sha256 87640cb4…
- /root/cc/pkg/cc6b/cc.blend, copy sha256 5634b3e6…

Scratch files are in /tmp/claude-verify-text-r6/. This report is the only file I wrote outside that folder.

**Spec read:**
- **Master guide.** The guide on the mount hashes to 96e9ec66…, which is the same file as versions/rick-master-guide_v1.32. COMMON names v1.7 (37670bcf…). The archived v1.7 has the same typography lines (d: "cap height 53-55 px @1920 → 72 px @2560", "Baseline … 71.7 % H").
- **Caption sections used:** d (typography, l.94-117), l.4 (l.474-486), x.7 (l.901-904) and rule 314 (l.1239).
- **Frame logs:** 10_GM9UKnZ6JFw_f0001-0360 (cap 54-55 px @1080w, baseline 71.6 % H, outline 4-5 px, shadow about +3/+3-4 px, sync −1 to +3 f, captions stay on top through the dissolve) and 14_VS1Z_Q-Klt8_f0385-0768 (captions on top at full opacity, change on word boundaries inside dissolves).
- **RENDER_SPEC_v1.4 §F:** "On the word or 0 to 1 f before, never later than +2 f". v1.5 has no caption section.

## Method (all re-measured for round 6)

- **Caption list.** cc_r6_2k.mp4.post.json `captions` and `font_px` (102) are identical to round 5. Only `grade` changed. I imported a copy of the current /root/cc/src/post_cc.py with `-B`, and its CAPS equals post.json. Against round 5, post_cc.py changed only the skin-mask thresholds and the crimson pull; the caption code is unchanged.
- **Streaming pass over all 1817 2K frames** (one frame in RAM at a time). Each frame was scored against Montserrat Black 102 px templates (fill and 7 px outline) for the expected card and the 2 cards on each side. For each frame I also recorded:
  - fill p2 and outline p98;
  - the measured text box;
  - luma mean and std outside the band.
- **Template geometry** for all 162 cards. In-video measurements on f160, 170, 256, 836, 1046, 1182, 1314, 1530 and 1600.
- **Independent lag.** I aligned the caption tokens to the raw ASR words in vo_trim.wav.words.json with difflib; the six non-matching blocks are the script corrections. Lag = card start frame − (word start + 0.1 s)·30.
- **Every-frame face-disc probe**, each shot on its own blend:
  - S05, S08, S09, S10 and S17 on the cc6b copy;
  - the other 14 shots on the cc5 copy.

  The probe uses capprobe's disc definition. It tests each disc against the builder capbox (+18 px) and against the box actually drawn (stroke, shadow and blur). Result: 3047 face-disc records over 35 characters.
- **Poster clearance:** column profiles on 2K frames 1793, 1800, 1806 and 1809.
- **rick-spec/captions.py** run on the master.
- **Frames viewed:**
  - all 7 r6 contact sheets (every 6th frame);
  - 2K frames or crops of f0, 24, 30, 102, 108, 112, 116, 222, 246, 264, 428, 432, 436, 450, 462, 474, 486, 498, 510, 540, 560, 575, 966, 972, 978, 984, 990, 996, 1002, 1008, 1416, 1428, 1440, 1470, 1746, 1758, 1776, 1793, 1806 and 1809.

## Table

| ID | PASS/FAIL | evidence |
|---|---|---|
| T1 caption box bottom 71.7 ±0.5 % H | PASS | **Templates:** over the 106 cards with no descender, the fill bottom has a median of **71.72 %** (range 71.68-71.76). **In the video:** "New" f256, "Nauset" f1046, "Encounter." f1314 and "in 1620" f160 all end at row 1835 (71.72 %), and "121" f1530 ends at 1834. The streaming pass gives a median bottom row of 1835 over 1703 captioned frames. The lowest descender reaches 72.50 %. captions.py: bottom 71.7 %. |
| T2 cap height 70-84 px @2560 | PASS | Fill height **72 px** (rows 1764-1835) on "New" f256, "Nauset" f1046 and "Encounter." f1314; 73 px on "121" f1530. captions.py: box 56 px @1920, which is 75 px @2560. |
| T3 centred 50 ±0.5 % | PASS | **Templates:** median 49.97 %, range 49.79-50.17 %. **Video, per-card median:** 49.24-50.73 %, overall median 49.97 %. Spot checks: f256 50.10, f1046 50.17, f836 49.83, f1314 50.14, f1530 49.79, f160 50.00 %. Per-frame extremes of 48.5 and 51.5 % come from in-world white merging into the measurement. captions.py: 49.9 %. |
| T4 ≤3 words; median width ≤50 % W | PASS | 123 cards have 1 word and 39 have 2 (max 2 words). Median width **21.3 % W** (templates) and 21.2 % (per card in the video). **Max 55.6 % W**, "the Mayflower" f169-185, measured 55.6 % in the video at f170; this is under Rick's widest of about 62 %. Next widest: "a 94-year-old" 50.3 %, "most famous" 49.8 %. captions.py: median 23.4 %; its max of 75.4 % is a merge with in-world white, not a card. |
| T5 lag ≤ +2 f; on screen ≥79 % | PASS | **Every frame:** 0 of 1817 frames best-match a card other than the one post.json gives. Gap frames have fill purity ≤ 0.0025, so no stray caption appears. **Lag over all 162 cards:** min −3.0 f ("America's", f0), max **0.0 f**, mean −0.45 f, median −0.40 f. **Distribution:** −3 f: 1; −1 to −0.5 f: 67; −0.5 to 0 f: 73; exactly 0: 21; later than 0: **0**; later than +2: **0**. No spoken token begins after its card has left. **On screen:** **1703/1817 = 93.7 %**. |
| T6 Montserrat Black white, outline, shadow, crisp above dissolves | PASS | **Every captioned frame:** fill template score 1.000, outline score 1.000, fill p2 ≥ **250**, outline p98 ≤ **15**. **Dissolves:** 90 of the 119 dissolve frames carry a caption; on those, fill p2 ≥ 250.8, outline p98 ≤ 12 and fill score 1.000, so the captions stay on top at full opacity. **Outline:** 7 px @1440 (f256, row 1799, left of the N), which is 5.25 px @1080. **Shadow:** the f1809 crop shows the offset dark shadow at the bottom-right. |
| T7 [C] caption never covers a face or the poster | PASS (poster tight) | **Faces, every frame:** across all 1817 frames and both blends, **0 face discs** intersect the builder box or the drawn box. **Faces nearest the 68-73 % band:** <br>• S09_wamp f975-1012: disc bottom up to 67.8 % H, x 0.80 (now in frame; in round 5 it was off-frame). <br>• S09_carry f981-1012: 66.6 %, x 0.18-0.24. <br>• S19_b f1759-1762: off-frame (x 1.06). <br>• S17_elder: disc bottom up to 62.9 %. <br>• S08_sailA: 62.7 %. <br>**2K crops checked:** f966, 972, 978, 984, 990, 996, 1002 and 1008 show both S09 faces above and beside the caption ("it's", "still", "called", "Corn", "Hill."). Sheets f660-762: the sailor's beard ends above "“Pick a"/"soon,". Sheets f1584-1710: the caption sits on the elder's chest. Sheet f108: S01 shows the route sign and no face. **Poster:** at x 400-1040, the white mat ends at row 1704 (f1793), 1723 (f1800), 1732 (f1806) and 1733 (f1809). The frame's dark grey border runs to row 1709, 1731, 1740 and 1742 on those frames. The "first." outline starts at row 1744. Clearance to the border is **35, 13, 4 and 2 px**; to the mat it is 11 px at f1809. Nothing overlaps, but at f1806-1809 they almost touch. f1810-1816 have no caption. |
| Rule 288 [C] CAPPROBE 0 | PASS | Every-frame rerun on both blend copies: 0 hits with the builder box and 0 with the drawn box (3047 records). |
| S8 1-4 concrete numbers, digits | PASS | "in 1620" f135-165, "121" f1513-1543, "a 94-year-old" f1575-1605. "five weeks" is spelled out, as in script.md. |
| R11 [C] numbers not spelled out | PASS | 1620, 121 and 94 appear as digits. The ASR words "A hundred and twenty -one" and "ninety -four -year -old" were replaced. |
| R09 [C] captions not too big | PASS | captions.py box 56 px @1920 (the fault range is 61-66 px). Cap height 72 px @2560. |
| R10 [C] captions not too wide | PASS | Median width 21.3 % (captions.py 23.4 %), against a fault of 52-55 %; 1-2 words per card. |
| Caption spelling = script.md VO | PASS | The 201 caption tokens equal the 201 tokens of the script.md "> America's …" paragraph. The only differences are 4 tokens with curly quotes where the script has straight ones (“Pick, beach!”, “That's, one.”), which is typographic. Checked: Pilgrims' f78 (ASR "Pilgrim's"), touched (ASR "-touch"), Nauset f1044 (ASR "Nosset"), 121 f1513, 94-year-old f1575, gray f1651 (ASR "grey"). |
| v1.7 cap height / baseline | PASS | Baseline row 1835 = 71.72 % (guide 71.67-71.7 %). Cap height 72 px (guide 72 px @2560). |
| v1.7 cards per word 0.77-0.85 | PASS | 162/208 spoken ASR words = **0.779**; 162/201 script tokens = 0.806. |
| v1.7 dwell mean 0.32-0.35 s | **FAIL** (marginal) | Mean **0.3504 s**, 0.4 ms over the rule-314 ceiling. The cause is the 3 number cards at 1.00 s each. The value is inside the l.4 target of 0.32-0.36 s. Median 0.317 s. |
| v1.7 dwell P90 0.53-0.57 s | PASS | P90 **0.567 s**, P10 0.200 s, max 1.00 s (the 3 number cards). |
| Cards per second 2.7-3.1 (v1.4 §F) | **FAIL** (marginal) | 162/60.57 s = **2.675/s**. |
| One word in ≥75 % of cards | PASS | 123/162 = 75.9 %. |
| l.4 / x.7 captions on screen 100 %, no gaps (guidance) | **FAIL** | **93.7 %:** 22 gaps totalling 107 frames, plus the 7 end frames f1810-1816. Longest gaps: 571-584, 1170-1182, 112-123, 1566-1575. **Blank while the word is still spoken:** "121" leaves at f1543 while "-one" runs to about f1549. **Dissolves with no caption:** f120-122, 276-277, 505-507, **576-583 (the whole S06/S07 dissolve)**, 1326-1330 and 1567-1574. |
| No caption over a black or empty frame | PASS | Measured outside the band on all 1817 frames: luma min 0.325 (f511), std min 0.113 (f580, no caption). Captioned frames: luma min 0.325, std min 0.126. No black or flat frame carries a caption. |
| Safe area: caption | PASS | Text runs from 68.40 % H (tallest glyph top) to 72.50 % H (lowest descender), inside the 12-80 % zone. |
| Safe area: key subject outside bottom 20 % / top 12 % | **FAIL** | **Faces:** the probe finds no face centre in the bottom 20 % anywhere. In the top 12 %, S05_pil (f427-438) and S05_pilB (f428-437) are small Pilgrims on the forecastle, heads cut by the top edge in the 2K crops at f428, 432 and 436 (the re-rendered cc6b S05 still has this). **Bottom zone:** <br>• S01 "1620" carving at about 74-100 % H, cut by the bottom edge from f24 (f24, f30). <br>• S06 compact page at about 66-92 % H (f540-575). <br>• S18 "1620" at about 85-100 % H, cut by the bottom edge f1746-1758. <br>**Top zone:** the S19 "PRINTS & POSTERS" sign at about 3-7 % H, cut on both sides at f1782. |
| In-world text legibility / spelling | PASS (notes) | Every listed text is readable and correctly spelled (list below). **Notes:** <br>• S03: "ATLANTIC" sits partly under "River,"/"near what's" (f222-246), and "HUDSON RIVER" loses its H at the left edge at f246 and f264. <br>• S06: "themselves." covers the compact title at f560. The title is readable at f575, but faint brown on cream. <br>• S09: CORN HILL is cut at the right edge f912-924. <br>• S01: the route sign is cut at the right edge f102-108. <br>• S12: the F touches the left edge at f1254. |
| Info: rule 327 (date markers) | info | "1620" appears on the S01 carving f0-30 (before "in 1620" at f135), the S14 carving f1413-1440 and S18 f1746-1758 (cut by the bottom edge). The S17 rock shows no carving. Not scored. |
| Info: rule 326 (beards/hair) | info | The S08 sailor still has a big black full beard (sheet f660-762). The S01/S18 Pilgrim and the S09 Pilgrim have long brown goatees. Not scored. |

### In-world text read (2K frames)

- **S01 route sign:** "1. CAPE COD / 2. PLYMOUTH", correct. Cut at the right edge at f102 and f108; whole at f112 and f116.
- **S01 carving:** "1620", whole at f0-18 and cut by the bottom edge at f24-30.
- **S03 chart (f222, f246, f264):** "HUDSON RIVER", "CAPE COD" and "ATLANTIC", all correct. Also a compass rose and a red dashed course from Cape Cod to an X near the Hudson.
- **S06 compact (f540, f560, f575):** "In the name of God, Amen. / We whose names are underwritten / … do by these presents solemnly / and mutually, in the presence of God / and one of another, covenant and / combine ourselves together into / a civil body politic / Cape Cod, the 11th of November", followed by squiggle signatures. Correct, but low contrast.
- **S09 sign:** "CORN HILL", correct. Whole at f930-1002 and legible inside the dissolve at f1008.
- **S12 sign:** "FIRST ENCOUNTER / BEACH", correct. Whole at f1260-1320.
- **S14 carving:** "1620" at f1416 and f1428, and visible inside the dissolve at f1440.
- **S15 journal (f1470):** left page "[Nov]emb. … we found / corn in a basket … / took it, meaning to / pay them again …"; right page "Decemb. … arrows came / flying amongst us … / none hurt … / then to Plymouth …". Correct.
- **S18:** "1620", cut by the bottom edge at f1746-1758.
- **S19:** "PRINTS & POSTERS" at f1764-1782 (whole at f1776). The poster's "CAPE COD" and "MASSACHUSETTS" are whole and clear of the caption at f1788-1816.

## Round-5 FAILs: fixed in round 6?

| Round-5 FAIL | Round 6 |
|---|---|
| v1.7 dwell mean 0.3504 s | **Not fixed.** The caption list is identical to round 5, so the mean is still 0.3504 s. |
| Cards/s 2.67 | **Not fixed.** Still 2.675/s. |
| On screen 100 % / no gaps (l.4) | **Not fixed.** Still 93.7 %. "121" is still blank for about 6 f while spoken. The S06/S07 dissolve f576-583 still has no caption. |
| Safe area: key subject | **Not fixed.** The S01 carving, the S06 page, S18 "1620" and the S19 sign are still in the UI zones, because those shots were not re-rendered. The re-rendered cc6b S05 still has two small Pilgrims in the top 12 % at f427-438. |

No round-5 PASS has turned into a FAIL. One change: the round-5 defect "S09 Wampanoag face out of frame at the right edge (f963-1012)" is **fixed**. His face is now inside the frame at x about 0.80 W, above and beside the caption, at f966-1008.

## Other defects in this slice

1. "121" leaves at f1543 while "…twenty-one" is still spoken to about f1549.
2. The S06→S07 dissolve f576-583 has no caption. Rick keeps the caption on top through joins.
3. The poster frame's grey border is 2-4 px above the "first." outline at f1806-1809. They do not overlap, but on a phone they read as touching.
4. The last 7 frames, f1810-1816, have no caption.
5. /root/cc/bridge/posterquad.json is still the stale Nov 22 projection. I did not use it.

## Final table

| ID | PASS/FAIL |
|---|---|
| T1 | PASS |
| T2 | PASS |
| T3 | PASS |
| T4 (max 55.6 % W) | PASS |
| T5 (lag −3…0 f, 93.7 % on screen) | PASS |
| T6 | PASS |
| T7 [C] | PASS (poster 2 px at f1809) |
| Rule 288 CAPPROBE [C] | PASS |
| S8 | PASS |
| R11 [C] | PASS |
| R09 [C] | PASS |
| R10 [C] | PASS |
| Caption spelling | PASS |
| v1.7 cap/baseline | PASS |
| v1.7 cards/word 0.779 | PASS |
| v1.7 dwell mean 0.3504 | FAIL (marginal) |
| v1.7 dwell P90 0.567 | PASS |
| Cards/s 2.675 | FAIL (marginal) |
| One word ≥75 % | PASS |
| On screen 100 % / no gaps (l.4) | FAIL |
| No caption over black | PASS |
| Safe area: caption | PASS |
| Safe area: key subject | FAIL |
| In-world text | PASS (notes) |
| Info 326 / 327 | info |

**Count: 24 scored rows: 20 PASS, 4 FAIL, 0 critical FAILs.** All 4 FAILs are carried over from round 5 and none is fixed in round 6, because the caption list is unchanged and the shots that cause the safe-area FAIL were not re-framed. One round-5 non-scored defect is fixed: the S09 Wampanoag face is now in frame.
