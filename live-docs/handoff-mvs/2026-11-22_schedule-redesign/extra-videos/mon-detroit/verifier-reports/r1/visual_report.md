# Detroit round 1: visual style vs Rick (slice 1 of 6)

Video: /root/det/out/det_r1b_2k.mp4 (1440x2560, 1670 f). Verifier: independent, visual slice.

## What I looked at
- Spec: master guide v1.7 (top block of three core findings, sections c, e, m.1 to m.6, x.3, x.8 and the v1.7 addendum); RULES_CONSOLIDATED "Rick-clone revision" and rules 306-322; SCORECARD_ITEMS.md.
- Rick reference frames, viewed in place and copied nowhere. Only **2** reference video folders exist under frames/ (10_GM9UKnZ6JFw and 14_VS1Z_Q-Klt8). For the third source I used the new-analysis/priority-ab_sheets crops (#22, #23, #24). Frames seen:
  - #10: sheets f577-600 and f1201-1224 (48 frames).
  - #14: sheets f817-840 and f1585-1608 (48 frames).
  - priority-ab sheets B1 (#24 f585) and A6 (#22 f20, #23 f1250).
- Ours: all six contact sheets (279 frames, every 6th frame, all 21 shots). I also took 43 full-2K frames for measurement: 50 60 135 150 230 270 320 360 390 440 455 490 550 620 650 700 714 725 760 800 850 880 930 1000 1020 1050 1056 1100 1150 1200 1236 1242 1280 1300 1340 1344 1400 1440 1470 1500 1550 1600 1660.
- Tools I ran myself:
  - rick-spec/metrics.py on the 2K video, all 1670 frames.
  - render/qa/edge.py on 24 evenly spread f6 stills.
  - My own head-fill detector, ring and row outline scans, ink sampler, black-share scan and magenta scan.
  - Body measurement on gridded 2K crops.

## Scorecard

| ID | Result | Evidence |
|---|---|---|
| C1 | PASS | Every head I checked is a flat round near-white card with a drawn outline. No shaded figurine heads: f135, f650, f880, f1020, f1050, f1242, f1300, f1340, f1500 were cropped and viewed. Caveats are covered under 308 and C2: S17 outline is magenta, and in S12 (f1000) the old man's ear cards have no outline and the head outline is broken to 2-9 px. |
| C2 | FAIL (minor) | Outline px on 2K frames, shaded / lit side, as % of head fill width H: S02 f150 18-20 / 4-10 px (3.9 % / 0.8-2 %). S09 f620 28-31 / 12-14 (6.3 % / 2.8 %). S09 f650 CU 40-46 / 20-22 (6.3 % / 3.3 %). S11 f880 15-20 / 8-12 (5.5 % / 3.3 %). S12 f1020 18-24 / 2-5 (lit side broken). S01 f50 (wide) 18-20 / 11-14 (8.6 % / 5.5 %, too heavy for a wide head). The thin-to-light, thick-away rule holds on 5 of 6 (ratio 1.5-4x). The scorecard's 8-13 px MS holds on the lit side only for S09 and S11. Shaded sides of 15-31 px are thicker than the clone's 17-21 px @1440 in S09. |
| C3 / rule 309 [G] | FAIL (minor, guidance) | Medium-shot head fill width in % W. Inside 28-36 %: S02 31.5-33.8 (f135/150), S06 about 33 (f455, clipped), S09 32.1 (f620), S12 30.3 / 34.9 (f1000/1020), S18 33.3 (f1340). Outside: S03 14.4-16.6 (f230), S10 18.5-19.7 (f714), S11 20.1-21.3 (f800/880), S13 19.0-19.7 (f1050/1056), S16 17.0-17.4 (f1280), S19 15.9-23.4 (f1470/1500). That is 5 of 11 MS shots in range. CU: S09 f650 46 %, S17 f1300 48.5 %. Wide: S01/S20 15.7-16.0, S05 6-10.6, S07 9.5. |
| C7 | PASS | Cast is our own: 2026 family, boater-hat radio man, newsboy, 1930s diners, ticket man, helmeted players. None is a Rick design; compare Rick #10 f577 mustache man, #14 f817 monks. |
| L1 | PASS | metrics.py luma: video mean 0.451. Per frame 0.321-0.578. Per shot 0.384 (S03) to 0.564 (S21, just over 0.56). |
| L2 | PASS | Saturation mean 0.514. Per shot 0.376 (S21) to 0.609 (S12). |
| L3 | PASS | p2: 0 frames under 0.05, minimum 0.051 (S10). |
| L4 | PASS (note) | p98 mean 0.904. 80 of 1670 frames are under 0.84, minimum 0.686, in 13 runs: dissolves S18/S19 1453-1470 and S19/S20 1515-1521, plus S14 1096-1122 at about 0.83. |
| L5 | PASS | edge.py over 24 stills: mean 31.4 % (target 28 % or more). Lowest: f462 17.3, f1452 19.6, f924 21.9. |
| L6 | PASS | metrics.py edge mean 0.326, inside 0.20-0.35. Per shot S06 0.179 (low), and S14 0.508, S07 0.476, S19 0.465, S16 0.447 (high: busy stands and stair stripes). |
| L7 | PASS | The palette changes across joins: cool cream/blue 2026 living room (S01) -> warm brown studio (S02) -> green office (S03) -> saturated red/orange street (S04/S05) -> green and red 1934 dinner (S08) -> stadium day (S14/S16) -> warm payoff (S21). |
| L8 | PASS | Motivated lamp key with bloom: S10 f690-714 green lamp, S12 radio glow f1000. Contact shadows: f1500, f880, f1050. Vignette in interiors (post.json vig 0.55-0.71 in S02/S03/S08/S09). Foreground blur: S10 lamp f726-732. |
| L9 | FAIL (minor) | Foreground layer missing in many shots (see 311). Sparse sets: S07 f474-510 is one small player on an empty field in front of bare stands. S16 f1248-1260 is an empty field and goal post. S04 f294-348 is a truck on a bare street. Rick #14 f817-840 has 20+ props in a market gate. |
| P2 | PASS | 4 dynamic angle types: low look-up (S16 f1182-1236 scoreboard), high (S05 ball park, S19 f1458 stairs from above), prop macro (S10 calendar f738-780, S15 turkey, S06 newspaper), through-object (S10 f720-732 past a blurred lamp). No top-down and no orbit seen. |
| P3 [C] | FAIL (CRITICAL) | Frontal eye-level stage shots with characters in a row facing camera. S01 f0-104 and S20 f1524-1584: four family members side by side on a sofa, square to camera. S08 f522-588: five diners in a row behind a table, Last-Supper staging (f550). S16 f1266-1290: two players side by side on a bench, square to camera. S04 f294-348: three players in a row on the truck bed. Compare Rick #10 f577-600 (staggered depth, diagonal porch). |
| P4 | PASS | At least 8 sets: living room, studio, green office, street/truck, ball-park street, news wall, field, 1934 dining room, radio parlour, ticket booth, stadium stands, stairs, payoff room. At least 5 hero-prop CUs: newspaper S06, calendar S10, turkey S15, scoreboard S16, calendar S18, poster S21. |
| P5 | PASS | Facts are in-world props: calendar "29 Thanksgiving" (f744), "TIGERS WIN PENNANT" paper (f444), "SOLD OUT" sign (f1050), station map (f846-930), scoreboard 16-19 (f1224), GAME DAY / NO GAME calendars (f1344-1434). No arrows, date cards or graphic overlays. |
| R06 [C] | PASS | No shaded 3D figurine heads (see C1). |
| R07 [C] | FAIL (minor, see note) | 6 of 11 medium shots have heads under 28-30 % W (S03 14-17 %, S11 20-21 %, S13 19-20 %, S16 17 %, S19 16-23 %, S10 about 19 %). The underlying fields (C3, rule 309) are guidance, and guide m.4 says Rick's newest MS run at 15-30 %. So this is scored minor, not critical. |
| R19 [C] | PASS | p2 minimum 0.051, p98 mean 0.904 (see L3, L4). |
| R20 [C] | PASS | Edge 0.326 (metrics.py), 31.4 % (edge.py). |
| R21 [C] | FAIL (CRITICAL) | Same evidence as P3: S01, S20, S08, S16 and S04 are frontal rows. |
| R22 [C] | PASS | Motivated lamp light, bloom, contact shadows, interior vignettes, foreground blur (L8). Several day shots are flat-lit (S04, S07), but the item as written is not repeated. |
| Rule 308 [C] ink | FAIL (CRITICAL) | Darkest side-ring outline pixels per shot, median RGB and sat. **In range:** S01 (58,33,49) 0.42; S02 (59,34,50) 0.42; S09 (58,33,49) 0.42; S11 (58,33,49) 0.42; S12 (62-70,35,50) 0.43; S16 f1280 (59,33,48) 0.45; S19 (69-76,41-46,50-52) 0.42; S20 (58,33,49) 0.42. **Out of range:** S17 f1300 (135,51,81) sat 0.60, magenta, 3 % in range. S04 f320 (119,56,58) sat 0.52. S18 f1340 (82,35,56) sat 0.55, 44 % in range. S13 f1050 sat 0.61. S05 f360 sat 0.54. S10 f714 sat 0.53. S14 f1100 (54,25,19) brown. S07 f490 (45,24,31), B under 40. Magenta-pixel share per frame (OpenCV hue 155-179, sat > 0.5, value 0.38-0.8): S17 2.5-2.8 % on f1296-1308; S18 0.43-0.75 % on f1314-1386; every other shot 0.31 % or less. **inkfix artefacts:** at 2K the S17 outline and hat brim are a blotchy mix of plum (58,34,50) and magenta (140,49,84), with block-edged patches (f1300 crop). S18 f1340 shows the same mottling, with magenta specks (141,40,82) inside the plum line. S02 f135 has a speckled, ragged outline edge. S10 f714's black #3 jersey looks pixel-blocky. |
| Rule 309 [G] | FAIL (minor) | See C3: 5 of 11 MS shots in 28-36 %. |
| Rule 310 [G] | FAIL (minor) | Torso / legs / total in head-fill widths, 9 full-body frames. f360 S05: 1.04 / 1.33 / 3.37. f490 S07: 1.17 / **1.47-1.55** / **3.49-3.69**. f714 S10: 1.06 / **1.48** / 3.44. f880 S11: 1.06 / 1.32 / 3.24. f1020 S12: 1.12 / 1.15 / 3.10. f1050 S13: 1.18 / 1.20 / 3.33. f1242 S16: 1.15 / **1.49** / **3.58**. f1470 S19: 1.05 / 1.29 / 3.30. f1500 S19: 0.98 / 1.36 / 3.25. The 3 failures are all helmeted players under low field or door cameras. The earflaps hide part of the head fill, and even with H +8 % S07 and S16 sit at about 1.38-1.40 legs, at the limit. Medians: torso 1.06, legs 1.33, total 3.33. |
| Rule 311 [G] | FAIL (minor) | Shots over 60 f with no near object crossing a frame edge (checked on 2K f50, f230, f320, f390, f550, f1400, f1500, f1550 and the sheets): S01 (the coffee table touches no edge, the only edge object is a character), S04, S05, S08 (only characters at the edges), S18, S19, S20. S03's foreground is a character, which the rule excludes. Shots that have one: S02 (stand and pillar), S09 (mic on desk edge), S10 (lamp), S11 (desk edge), S16 (bench, bins), S21 (turkey table). |
| Rule 317 [C] | FAIL (CRITICAL by tag; marginal) | Near-black share: luma < 0.07 (Rec.709), thin lines removed, caption band excluded, on the 279 f6 samples. Maximum 3.05 % at f1344 (S18), 1 frame over 3 %. Without the thin-line removal: 3.4-3.8 % on f1320-1350. On 2K f1344: Rec.709 4.09 %, Rec.601 2.85 %. The builder's postprobe used Rec.601 and reported a 2.01 % maximum. The band is the deep-red skirting and floor strip at the bottom of S18 (RGB about (47,2,0), rows 2300-2560); it reads as a black strip. |

### Owner must-have (3): sets and bodies, measured in my slice

| Must-have | Result | Evidence |
|---|---|---|
| (3) Sets and bodies | FAIL (CRITICAL) | Torso median 1.06 H (target about 1.00; range 0.98-1.18). Legs median 1.33 (target 1.25-1.28; range 1.15-1.55). Total median 3.33 (target 3.2-3.35; range 3.10-3.69). Mitten hands, no fingers: PASS on every visible hand (f135, f490, f880, f1050, f1500). Arms are mostly near-straight sticks with a slight bend (f135 out-stretched, f714), not Rick's curved noodles; only raised arms curve (f1500, f1242). Ink is dark plum on 8 shots but magenta or crimson in S17, S04 and S18 (rule 308). Thin toward the light and about twice as thick away from it: holds on 5 of 6 measured heads. |
| (1) and (2) | not in my slice | From shots.json only: 21 shots, median 2.50 s, 33 % under 2 s, 24 % over 4 s. Dissolves are 5, 9, 8, 11, 13 and 11 f; the 13 f one is outside 5-12. Camera motion and audio are left to the shots and audio verifiers. |

### Content checks from the brief

| Check | Result | Evidence |
|---|---|---|
| Generic 1930s people | PASS | Boaters, bow ties, suits, newsboy cap, plain dinner-table cast (f135, f444, f550, f1020, f1050). |
| Leather-helmet players | PASS | Brown segmented leather helmets with ear flaps on every player (f490, f714, f1242, f1280). |
| No team logos | PASS | Only numbers on jerseys (7, 22, 3). The "LIONS" storefront letters (f336-348) and "BALL PARK" sign are plain text, not marks. |
| No modern uniforms (2026 family modern on purpose) | PASS | Players wear plain jerseys with leather helmets. Only the S01/S20 family is modern. |
| No likeness of a real person | PASS (note) | All characters are generic cards, and Richards is a generic boater-hat radio man. The black and orange #3 "Bears" player (f714-732, f1236-1242) echoes Bronko Nagurski's real number, but there is no likeness. |

## Other defects (frame numbers)
1. **inkfix artefacts.** Magenta and plum mottled outline and hat brim in S17 f1296-1312. Mottling continues into S18 f1314-1410. The wallpaper ornaments beside the head in f1300/f1340 also look pixel-mottled in plum. S04 f320 helmet heads carry a thin magenta double edge.
2. **S12 f1000.** The old man's ear cards have no outline, and the head outline is thin, brown and broken (2-9 px) against the light wall.
3. **S10 f714.** The black jersey of the #3 player is pixel-blocky, which looks like keying or compression of a near-black area.
4. **S18 f1400-1434.** The radio man is cut by the right frame edge, with half his head off-frame while the calendar fills the left (composition only; not a face-cover issue).
5. **S07 f474-510.** A tiny lone player on an empty field: the set is sparse and the legs stretched (1.5 H) under a low camera.
6. **S14 f1096-1122.** The stadium wide sits at p98 about 0.83 and reads slightly dull.

## Closeness to Rick: about 68 %
Biggest gaps (ours vs Rick):
1. **Staging.** Ours has frontal rows square to camera: S01 f0-104, S08 f522-588, S16 f1266-1290, S20 f1524-1584. Rick puts characters at staggered depth on diagonals: #10 f577-600 porch with the three figures layered front to back; #14 f817-840, where the figures are spread in depth across the market gate.
2. **Ink quality.** Ours has magenta or blotchy outlines after the post key: S17 f1296-1312, S18 f1314-1410, S04 f320. Rick keeps one even dark plum or brown line that holds on every head (#10 f577-600, #10 f1201-1224, #24 f585).
3. **Set density, foreground and body read under low cameras.** Ours: S07 f474-510 and S16 f1248-1260 are empty fields, with no foreground in S01, S04, S05, S08, S18, S19 and S20, and player legs at 1.48-1.55 H (f490, f714, f1242). Rick: #14 f817-840 has 20+ props, #10 f1201 a dense garden crowd, #10 f577 a foreground lantern and shovel, and long-legged bodies at a consistent 1.25-1.45 H (#24 f585).

## Count
- Scorecard and rule rows (C3 and rule 309 merged into one row): 27.
  - 17 PASS: C1, C7, L1, L2, L3, L4, L5, L6, L7, L8, P2, P4, P5, R06, R19, R20, R22.
  - 10 FAIL.
    - CRITICAL (4): P3, R21, 308, 317 (317 is marginal).
    - Minor (6): C2, C3/309, L9, R07, 310, 311.
- Owner must-have (3), sets and bodies: FAIL (CRITICAL).
- Content checks: 5 of 5 PASS.

**Totals: 22 PASS, 11 FAIL (5 CRITICAL, 6 minor).**
