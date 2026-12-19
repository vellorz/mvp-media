# Cape Cod round 1: verify slice 3, TEXT AND SAFE AREAS

Video: /root/cc/out/cc_r1_2k.mp4 (1440x2560, 30 fps, 1817 frames). Verifier: independent text agent. Inputs were opened read-only, and this file is the only one written outside the scratch area.

## Method (evidence produced)
- **Full-frame pass.** Every one of the 1817 frames was decoded at 2K. For each frame:
  - The caption pixels were detected as white fill (min channel > 232) next to a black outline, in the band 1600-1960 px.
  - The frame was template-matched against the expected caption from post.json and against its 2 neighbours on each side. The templates are fill and outline masks drawn with Montserrat Black at 102 px.
  - Fill purity and outline purity were recorded, along with frame luma.
- **Rick tool.** rick-spec/captions.py was run on the master. It samples every 10th frame and scales to 1080x1920.
- **Text and lag.** Caption text was rebuilt from vo_trim.wav.words.json through the builder's fixwords/chunks, without editing /root/cc/src. It was compared token by token with the script.md VO line. Lag = caption start frame minus (word start + 0.1 s) x 30.
- **Audible-onset check.** I measured the VO energy onset of the 26 words that follow a pause of at least 0.15 s.
- **Face positions.** My own Blender probe ran on the frozen blend (read-only, never saved) on **every** frame (not every 2nd). It uses the same face-disc definition as capprobe, scored against the **measured** caption boxes. The poster quad (bridge/posterquad.json) was scored against the measured caption top.
- **Visual checks.**
  - All 8 contact sheets (every 6th frame).
  - 2K crops of frames 0, 24, 96, 104, 107-109, 114, 230, 250, 268, 520, 575, 788, 950, 1000, 1260, 1320, 1420, 1450, 1470, 1610, 1770, 1794 and 1810.

## Table

| ID | PASS/FAIL | evidence |
|---|---|---|
| T1 caption box bottom 71.7 +-0.5 % H | PASS | Fill bottom on the 106 captions without descenders: median 1835 px = **71.68 %** H (range 1834-1835 px, 71.64-71.68 %). Including descenders the median is 71.68 % and the max is 72.42 %. captions.py: bottom 71.7 %. |
| T2 cap height 70-84 px @2560 | PASS | Measured fill height on flat-top capitals with no ascender ("New", "Nauset", "Wampanoag", "Encounter."): **70 px**. With an ascender: 82 px. The font's 'H' bbox is 72 px (font_px 102). captions.py box: 56 px @1920 (= 75 px @2560). |
| T3 centred 50 +-0.5 % | PASS | Centre x over the 162 captions: median 49.93 %, min 49.76 %, max 50.14 %. captions.py: 49.9 %. |
| T4 <= 3 words; median width <= 50 % W | PASS | Words per card: 123 one-word and 39 two-word, so the max is 2. Fill width median **21.1 % W** (captions.py 23.1 %). Max **55.6 % W** ("the Mayflower", f169-184; captions.py max 55.5 %), under Rick's widest ~62 %. |
| T5 lag <= +2 f; on screen >= 79 % | PASS (with a caveat) | **Swaps in the video:** 161 observed, exactly on the post.json frames (template score 1.000 fill and outline on all 1817 frames, 0 mismatches). **Lag against the ASR word start + 0.1 s, over 162 captions:** min -3.0, max **0.0**, mean -0.45, median -0.40 f. Distribution: 1 card at -3 f (f0 hook, caption forced to frame 0), 67 at -1 to -0.5, 77 at -0.5 to 0, 17 at exactly 0, **0 later than 0**. **On screen:** 1817 of 1817 frames = **100 %**, with no gaps. **Caveat:** on 26 post-pause words, the -20 dB audible onset sits a median 0.3 f before the ASR start (p90 2.4 f). Spot checks: "You" f121-123 onset 2 f before the ASR start, so the caption is ~+1.5 f after the audible onset; "in" 0.6 f; "near" 1 f. All are within +2. A few soft onsets read up to 7 f earlier at -20 dB (breath or consonant, not resolved). |
| T6 Montserrat Black white, outline, shadow, crisp above dissolves | PASS | All 1817 frames match the Montserrat Black template (fill and outline score 1.000). Outline is 7 px @1440 (= 5.25 px @1080; spec 4-6). Shadow is +4/+5 px @1440 (= +3.0/+3.75 @1080), black 59 %, blur 2. In all 14 dissolves (116-123 ... 1702-1712), fill p2 is >= 250 and outline p98 is <= 10. The caption stays at full opacity and is never blended. |
| T7 caption never covers a face or the poster | PASS (visual) | **Faces near the band:** the every-frame face probe finds face discs in the band 68-73 % H only at S01 f108 (tourB), S09 f785-790 (look) and S09 f990-1012 (carry). In the 2K crops f107-109 the tourist's red hat brim reaches the bottom of the "second stop." box, but the white face is about 150 px below it. At f788 the face is at x 76 %, clear of "hill"; at f1000 the face is at x 12 %, clear of "Hill.". **Poster:** the bottom of the poster quad is at most 65.8 % H on S19 f1759-1816; the caption top is 68.8 %, so the gap is at least 2.6 % H (67 px). The poster spans 24-76 % W. |
| Rule 288 [C] CAPPROBE 0 (no face disc touches a caption box) | **FAIL [C]** | My rerun reproduces the builder's hit. S01 f108, S01_tourB disc: centre (10.9 % W, 98.3 % H), radius 28 % H. It overlaps the measured "second stop." box by 36 px. The rule's letter requires 0. Visually it is the hat brim, not facial features (see T7). |
| S8 1-4 concrete numbers, digits in captions | PASS | The numbers in the captions are "in 1620" (f135-168), "121" (f1513-1548) and "a 94-year-old" (f1575-1605), all digits. "five weeks" (f595-615) is spelled out, as in script.md; guide x.7 allows spoken spelling. |
| R11 numbers not spelled out | PASS | 1620, 121 and 94 are digits. The ASR "A hundred and twenty-one" and "ninety-four-year-old" were merged into "121" and "94-year-old". |
| R09 captions not too big | PASS | captions.py box 56 px @1920, against the Dresden fault of 61-66. Cap 70 px @2560 = 52.5 px @1920. |
| R10 captions not too wide | PASS | Median 21.1-23.1 % W, against the Dresden fault of 52-55 %. 1-2 words, against 2-4. |
| Caption spelling = script.md | PASS | 201 caption tokens = 201 script tokens, with 0 mismatches once curly quotes are treated as quotes. Checked: Pilgrims' (f78), Nauset (f1044), 121, 94-year-old, gray (f1651), quote marks “Pick a (f701) ... beach!” (f751), “That's (f1686) ... the one.” (f1696). |
| v1.7 cap height / baseline | PASS | Baseline 1835 px = 71.68 % (guide 71.67 %). Cap 70-72 px (guide 72 px @2560). |
| v1.7 cards per word 0.77-0.85 | PASS | 162 cards / 208 spoken words = **0.779**. Per 201 script tokens: 0.806. |
| v1.7 dwell mean 0.32-0.35 s | **FAIL** | Mean **0.374 s** (median 0.317, PASS against 0.30-0.33). The comment in post_cc.py says "mean 0.36"; the record gives 0.374. |
| v1.7 dwell P90 0.53-0.57 s | **FAIL** | P90 **0.663 s**, P10 0.200 (Rick 0.10-0.13). Longest cards: "121" 1.20 s (f1513-1548), "in 1620" 1.13 s, "a 94-year-old" 1.03, "themselves." 1.00, "with arrows." 0.97, "second stop." 0.93. "121" and "in 1620" run over 0.9 s without a real pause. |
| Cards per second 2.7-3.1 (l.4 / x.7) | FAIL (marginal) | 162 cards / 60.57 s = **2.67/s**. |
| One word in >= 75 % of cards | PASS | 123/162 = 75.9 %. |
| Captions over black/empty frames | PASS | Frame luma min > 0.12 and std > 0.03 on all 1817 frames, so there are no black or empty frames under a caption. |
| Safe area: caption | PASS | The caption sits at 68.8-72.4 % H, inside the 12-80 % zone. |
| Safe area: key subject outside the bottom 20 % / top 12 % | **FAIL** | **Bottom 20 % zone:** <br>- S01 f0-30 (the hook): the "1620" carving sits at about 77-87 % H, and its "1" is hidden behind a post, so it reads "**620**" (f0, f12, f24). <br>- S01 f103-123: the tourist head passes through 78-100 % H. <br>- S09 f788-793: a head at 73-87 % H. <br>- S06 f510-583: the compact page sits at about 70-90 % H. <br>**Top 12 % zone:** <br>- S03 master face cut at the top edge, f247-278. <br>- S15 writer face cut at the top, f1436-1516. <br>- S05 small figure at the top, f428-439. |
| In-world text legibility / spelling | **FAIL** | See the list below. Route sign S01 and CORN HILL sign S09 are never readable (edge-on). The S03 chart reads upside down and cropped. |

### In-world text read (frame numbers)
- **S01 route sign (1. CAPE COD / 2. PLYMOUTH): NOT readable.** f104-123 show the post with the board edge-on, as a thin bar (2K crops f104, f108, f114; sheet f96-f120). The "second stop" beat has no readable sign.
- **S01 rock carving:** reads "620" at f0, f12 and f24 (the "1" is behind a post), and "1620" cut by the bottom edge at f24-30. It is in the bottom UI zone.
- **S03 chart (f216-270):**
  - "ATLANTIC" and "...DSON RIVER" / "...SON RIVER" are rotated about 180 deg to the camera, so they read upside down.
  - "HUDSON" is cropped at the frame edge in every sample (f230 "UDSON RIVER", f250 "DSON RIVER", f268 "SON RIVER").
  - The spelling is right where visible.
  - No mitten is seen running the course; a rolled ruler/divider lies on the chart.
- **S06 compact page (f575):** "In the name of God, Amen. / We whose names are underwritten / ... do by these presents solemnly / and mutually, in the presence of God / and one of another, covenant and / combine ourselves together into / a civil body politic ... / Cape Cod, the 11th of November", followed by squiggle signatures.
  - Spelling is correct; "one of another" is the original wording.
  - It is small and faint at 2K, and "signed" (f516-526) sits over the top of the page.
- **S09 CORN HILL sign: NOT readable.** f918-1012 (2K f950, f1000) show the post with the board edge-on.
- **S12 sign (f1254-1330):** "FIRST ENCOUNTER / BEACH" is spelled correctly. At f1254-1260 the "F" touches the left frame edge.
- **S14 carving (f1416-1443):** "1620" is readable (f1420). At f1416 a post partly covers it.
- **S15 journal (f1446-1510):** "Novemb. ... we found / corn in a basket ... / took it, meaning to / pay them again ... || Decemb. ... arrows came / flying amongst us ... / none hurt ... / then to Plymouth ...". Spelling is fine.
- **S19:**
  - The shop sign reads "PRINTS & POSTERS" (f1764-1782; cut to "RINTS & POSTERS" at the left edge at f1782).
  - The poster reads "CAPE COD" and "MASSACHUSETTS" (f1782-1816). It is whole and clear of the caption.

## Other defects in this slice
1. **S16-S17 (1741): the rock carries the carved "1620"** (f1530-1662, e.g. f1610, f1620, f1650). This is an anachronism: the date was cut into the rock long after 1741 (1880). In the today shots S01, S14 and S18 it is correct.
2. **Captions cover in-world text:**
   - "church" and "elder" (f1606-1622) sit over the 1620 carving.
   - "signed" (f516-526) sits over the compact page.
   - "got" (f1779-1786) sits on the shop window sill.

   None of these covers a face or the poster.
3. **Lag record.** The hook caption at f0 is 3 f before the word, outside the v1.4 "0 to 1 f before" build value, but inside the v1.0 range of -3 to +4. Every other card is 0-1 f early.
4. **Longest card.** "121" is held for 1.20 s (f1513-1548), which is long for the guide. That comes from the 5 spoken words being merged into one digit card.

## Count
24 rows: 18 PASS, 6 FAIL. 1 of the FAILs is [C]: rule 288 CAPPROBE (S01 f108).

The other 5 FAILs:
- dwell mean
- dwell P90
- cards per second
- safe area
- in-world text legibility (route sign, CORN HILL sign, chart)

The in-world legibility FAIL is not flagged [C] here. It contradicts the shot list's story beats (S01 and S09), and the owner should judge whether that makes the video unpostable.
