# Cape Cod round 4: visual style vs Rick (slice 1 of 5)

Video: /root/cc/out/cc_r4_2k.mp4 (1440x2560, 1817 frames, 19 shots). Independent verifier, 2026-11-23. Every number below was measured again on round 4; no verdict is carried over from round 3. Scratch files only in /tmp/claude-verify-visual-r4/.

## Inputs and method

**Spec read:** master guide (now sha256 4c68f196…, v1.20; v1.7 37670bcf… precedes the v1.8 addendum byte for byte): top blocks, c, e, m.1, m.2, m.4, m.6, x.3, x.8, v1.7 and v1.8 addenda incl. be.1-be.12. RULES_CONSOLIDATED (origin/claude/project-thread-idjjf0): rules 307-311, 317, 326, 329-336 incl. 333a/333b. SCORECARD_ITEMS. COMMON_r4.md incl. the rule-336 addendum. FINDINGS.md F16-F28.

**Rick frames (viewed in place, never copied):** #10 sheets f601-624 and f769-792 (48 frames), #14 sheets f193-216 and f817-840 (48 frames). 96 Rick frames.

**Our frames:** all 7 r4 contact sheets (303 f6 stills, every shot); 64 full 2K frames: 20, 60, 90, 110, 150, 180, 230, 265, 300, 345, 400, 450, 480, 495, 520, 545, 570, 600, 630, 660, 690, 720, 750, 790, 820, 860, 900, 930, 960, 990, 1014, 1026, 1030, 1044, 1050, 1062, 1080, 1110, 1135, 1160, 1190, 1230, 1270, 1300, 1350, 1380, 1405, 1420, 1430, 1460, 1490, 1530, 1550, 1590, 1620, 1650, 1680, 1700, 1720, 1740, 1755, 1780, 1800, 1812 (all 19 shots).

**Tools:** rick-spec/metrics.py over all 1817 frames; render/qa/edge.py (24 f6 stills, plus 2 other offsets and all 303); my head tool (light region filled for holes, circularity, 72 rays from the centroid; run of luma < 110 beyond the fill; lit = screen-right ±30°, shaded = screen-left 150-210°; ink = median of the darker half of ring pixels); 0.25 H rulers from the chin on 2K crops (H = head-fill WIDTH); Laplacian variance on 100x100 patches at 1080x1920 (ink, white, sky and caption band excluded); black scans on all 303 f6; skin = median of saturated fill pixels; facecount_cc.py run read-only on /root/cc/out/cc4b.blend (not saved).

## Scorecard

| ID | PASS/FAIL | evidence (frame numbers, numbers) |
|---|---|---|
| C1 [C] | PASS | Every head is a flat peach disc with a plum ring and drawn features; no shaded figurine heads (2K f60, f545, f690, f900, f1110, f1190, f1460, f1620, f1720). |
| C2 | FAIL (improved, near) | 15 clean heads, 2K lit/shaded px (1080 px): f600 10.5/17.5 (7.9/13.1); f630 11/19.5 (8.3/14.6); f690 9.2/16.5 (6.9/12.4); f1530 9/17 (6.8/12.8); f1550 9/17 (6.8/12.8); f1650 10/18 (7.5/13.5); f1620 12.5/22 (9.4/16.5); f480 12.5/23 (9.4/17.3); f545 14/24.5 (10.5/18.4); f60 14/26.5 (10.5/19.9); f1590 14/26 (10.5/19.5); f1680 15/27 (11.3/20.3); f1720 14.5/29 (10.9/21.8); f900 17.5/30 (13.1/22.5); f1700 17/32 (12.8/24.0). 13 rays valid per side on each.<br>**As % of head width:** lit 3.3-4.0 % (median 3.7), shaded 6.1-7.0 % (median 6.7); Rick x.3: 3.1-3.7 / 6.1. Ratio 1.7-1.9, thick side screen-left on all 15 (sun from the right).<br>**Against the clone px target 7-10 / 13-16 @1080 (±3):** lit in on 14/15 (f900 13.1); shaded over 19 on 6/15 (f60, f900, f1590, f1680, f1700, f1720) — the big medium heads. Round 3 was lit 4.0-4.6 % / shaded 6.6-7.4 %: better, still ~10 % heavy on the shaded side. |
| C3 | FAIL | Scored against **rule 309 (28-36 % W), the later rule** (RULES_CLONE_v2/x.3 same range; v1.7 guide m.4 says Rick's newest MS run 15-30 %, but 309 wins).<br>27 medium-shot heads (≥ 15 % W), % W: f60 28.5, f230 24.8, f265 28.0, f480 22.8, f495 22.3, f545 28.1, f600 18.1, f630 20.3, f660 16.0, f690 17.6, f720 17.4, f820 29.8, f900 30.8, f1110 22.2, f1135 25.2, f1160 28.4, f1190 31.7, f1230 32.6, f1460 33.8, f1530 17.5, f1550 17.2, f1590 26.0, f1620 22.8, f1650 18.5, f1680 27.4, f1700 32.4, f1720 30.5.<br>**11 of 27 in 28-36, median 25.2 %** (round 3: 10 of 31, 25.1 %). |
| C7 | PASS | Own generic cast: Pilgrims (capotain/fedora, white collars), sailors (red cap, sash), Nauset men (mantle), elder (tricorn, vest), townsfolk. No Rick characters (#10 red-coat mustache man, glasses man; #14 emperor/guards). |
| L1 | PASS | Mean luma 0.530 (min 0.346). S07 0.657, S09 0.650 (day, inside m.4's 0.65); lowest S06 0.398. |
| L2 | PASS | Mean sat 0.399. S06 0.688 and S15 0.614 top, S18 0.208 bottom. |
| L3 | PASS | Mean p2 0.118, min 0.078; 0 of 1817 frames under 0.05. |
| L4 | PASS (weak) | Mean p98 0.905, every shot mean ≥ 0.848. But 105 frames under 0.84: dissolves 209-211, 503-508, 579-582, 1245-1248, 1438-1442, 1511-1514, and **S04 273-352 (79 f, median 0.820, min 0.753)** — the sea shot runs dull for 2.6 s (round 3: 15 f). |
| L5 [C] | **FAIL (borderline)** | edge.py, 24 evenly spaced f6 stills (every 13th from f_000): **26.8 %** (lowest f_221 17.9, f_234 18.4, f_169 19.7). Other offsets 28.1 % and 28.6 %; all 303 stills 28.03 %. Round 3 measured 33.3 % on all 303. Dropped to the 28 % floor; the specified 24-still sample is under. |
| L6 | PASS | metrics.py edge 0.326 (round 3 0.361 FAIL). Shots over 0.35: S19 0.445, S14 0.434, S08 0.417, S16 0.387, S18 0.380, S17 0.361, S12 0.357. |
| L7 | PASS | Flips across joins: day S09 → lilac dusk S10 (f990 → f1020), dusk S12 → blue bay S13 (f1320 → f1350), day S14 → candle S15 (f1430 → f1460), day S18 → shop S19 (f1755 → f1780). |
| L8 | PASS (weak) | Right-hand key with shadows falling left (f600, f900, f1530, f1620), candle bloom (f1460-1500), bulb strip (f1780-1812), haze on S02 horizon. Almost no DOF: trees f1050-1140 and dunes f1590-1700 sharp behind characters, where Rick #10 f601-624 softens the lit town behind the porch. |
| L9 | FAIL | Wide sets still sparse: S10 f1014-1050 sand, ~8 tufts and a tree wall; S13 f1350-1405 hull, mast, sail, water; S17 f1590-1700 rock, pier, dune; S09 f790-860 basket, mat, distant ship. Each well under 20 props (Rick #14 f817-840 castle gate: banners, crest, stalls, barrels, chickens, townsfolk, 30+). No foreground layer: S01 f20-110, S13, S17, S18 f1720-1755, S19 f1780-1812. |
| P2 | PASS | High: S03 chart table f216-270, S15 desk f1446-1500. Low / water-level: S04 f342-384. Through-object: S08 mast/beam f720-762, S10 grass f1056-1068, S12 grass f1254-1314. |
| P3 [C] | PASS | Every shot checked on the sheets and 2K. **S06 502-583:** one signer behind a barrel, partial heads cut at the left edge (f520-570). **S08 654-765:** sailor foreground (17.6 % W) with Pilgrim behind (9.8 % W, f690), staggered. **S10 1005-1140:** three Nauset men now at clearly different depths: 2K f1014 head widths 44 / 58 / 74 px at x 316 / 676 / 1210, head tops y 1200 / 1196 / 1262 (round 3: 52/48/52 near-equal); from f1044 one man. **S17 1567-1712:** elder alone. S16 f1530-1566: three figures at 17.5 / 10.0 / ~13 % W, staggered. S13: two crew at different depths. No frontal row. |
| P4 | PASS | 15+ sets (rock beach, ship at sea, chart cabin, open sea, bow and anchor, deck, signing hold, dunes, deck rail, Corn Hill, Nauset shore, barricade, First Encounter sign, bay and shallop, journal desk, wharf rock, shop); hero props ≥ 5 (1620 stone, route sign, chart, anchor, compact page, CORN HILL sign, corn basket, journal, poster). |
| P5 | PASS | Facts as in-world props: 1620 carving (f0-30, f1416-1434, f1746-1758), CAPE COD / PLYMOUTH sign (f108-120), compact page (f510-570), CORN HILL (f918-1008), FIRST ENCOUNTER BEACH (f1254-1320), journal (f1446-1500). No arrows or overlays. |
| R06 [C] | PASS | No shaded figurine heads (C1). |
| R07 [C] | **FAIL** | 21 of 27 medium heads under 30 % W (16 under 28 %): f660 16.0, f1550 17.2, f720 17.4, f1530 17.5, f690 17.6, f600 18.1, f1650 18.5. Not fixed. |
| R19 [C] | PASS | p2 min 0.078 (no crush). p98 mean 0.905; S04 dips to 0.753-0.83 (L4), far above Salzburg 0.67. |
| R20 [C] | PASS | Not a Salzburg repeat (19.7 %): edge.py 26.8-28.6 %, metrics 0.326. See L5. |
| R21 [C] | PASS | No frontal eye-level row (P3); round-3 S10 row is fixed by depth stagger. |
| R22 [C] | PASS (weak) | Light changes per shot (dusk lilac S10-S12, candle S15, bulb strip S19, cast shadows); DOF weak (L8). |

## Extra rows: owner items and round-4 rules in this slice

| ID | PASS/FAIL | evidence |
|---|---|---|
| Must-have 3: sets and bodies [C] | **FAIL** | **Fixed:** noodle arms — curved, no straight rods (raised arm f60, pointing arm f1620, hanging arms bowed f900, f1110, f1590). Dark round mittens, no fingers, small foot nubs, outline asymmetry (C2), day ink plum.<br>**Still failing:** legs stretched over 1.3 H on low cameras (f60 1.47, f1110 1.50, f1530 1.38, rule 310's 1.40 broken on f60 and f1110; total ~3.55 H on f60), crimson interior ink (row below). See rule 336 row for all 12 rulers. |
| Rule 336 body lengths [C] (unit H = head-fill WIDTH, px given) | **FAIL** (per character; medians pass) | Rulers every 0.25 H from the chin (fill bottom), read ±0.05 H. Torso / visible legs:<br>f60 pilgrimA (H 410 px) 1.08 / **1.47**; f480 pilgrimC (H 328) 1.03 / 1.27; f600 (H 260) 0.98 / 1.17; f630 (H 292) 1.05 / 1.30; f820 pilgrimC (H 429) 1.02 / 1.00; f900 pilgrimA (H 443) 0.97 / 1.10; f1110 nauset (H 320) **1.08 / 1.50**; f1190 S11 musketman (H 457) 1.05 / 1.10; f1530 S16 (H 252) 0.95 / **1.38**; f1590 elder (H 375) 1.05 / **1.35**; f1620 elder (H 328) 0.97 / 1.20; f1740 pilgrimA (H 329) 0.95 / **1.35**.<br>**Video medians: torso 1.025 H (≥ 0.90 PASS), legs 1.285 H (≥ 1.15 PASS).** Per-character band (torso 0.72-1.05, legs 0.93-1.31): legs out on 5 of 12 (f60, f1110, f1530, f1590, f1740), torso just over on 2 (f60, f1110 1.08, within read error). Cause: low cameras on S01/S10/S16/S17/S18. |
| Rule 329 parts on frames | PASS | Head, torso, both arms, both mittens, both legs, feet visible on all 12 ruler frames; no missing limb seen in any sheet still. |
| Ink, rule 308 [C] | **FAIL** | **Day shots pass:** ring ink (43-45, 22-25, 44-48), sat 0.45-0.50 (f60, f600, f630, f690, f900, f1350-1405, f1530-1740); f480/f495 sat 0.55-0.56 marginal.<br>**Interiors and dusk still crimson:** S03 f230/f265 (96-100, 26, 39-40) sat 0.73-0.74; S06 f545/f570 (91-99, 30-31, 45-52) sat 0.66-0.70; S11 f1160-1230 (66-78, 20-23, 27-33) sat 0.65-0.72; S15 f1490 (90, 35, 48) sat 0.61. Not fixed. |
| Wampanoag / Nauset respect [C] | **FAIL** | **(1) Orange skin.** Nauset heads render saturated orange, the same colour as their tunics: 2K f1110 skin median **(232, 84, 14)**, f1080 (239, 87, 15), G/R 0.36, B/R 0.06 — while every Pilgrim head in the same light reads peach (f1190 S11 (254, 221, 180)). cast.json gives them tan textures (206,160,122 / 188,140,104 / 220,176,138); the S10 grade (satk 2.4) turns them orange-red. A "red/orange-skinned native" next to peach settlers is the caricature cliché the owner forbids. **(2) Headdress read.** A yellow grass tuft sits directly behind/on top of each Nauset head, so each man appears to wear a spiky feather/roach crest: 2K f1026, f1044, f1050 (both left and middle men), sheets f1014-1068. **(3) Face:** f1128-1140 the close man wears a sly angry smirk (determined/smug) under the orange skin.<br>What passes: no feathers/war paint drawn on the characters, plain mantle and strap, same build as Pilgrims (torso 1.08 vs 0.95-1.08); S09 940-1012 edge figure is a Pilgrim (peach, f960/f990); S11 1141-1252 only a Pilgrim with musket and arrows stuck in the barricade (f1160-1230), no Native threat pose. |
| Pilgrims generic, no logos, uniforms or likenesses | PASS | Generic hats, collars, buttons; sailors red caps and sashes; shop sign "PRINTS & POSTERS" (f1764-1782). No brand marks in 303 stills / 64 2K frames. |
| No black boxes or rectangles [C] | PASS | 0 of 303 f6 stills over 3 % luma < 0.07 (max 1.07 % at f1260); 0 full-width rows under 22/255. The S19 soffit band is now plum (43, 25, 50), luma ≈ 0.12: rows 263-~488 on 2K f1800 (≈ 9 % of H). Passes rule 317 but still reads as a dark bar on the final hold (see defects). |
| Set paint, rule 307 | **FAIL (borderline, 3 shots)** | Median Laplacian / share ≥ 75: S01 204/62 %, S02 262/89 %, S03 146/94 %, S04 653/81 %, S05 181/86 %, S06 152/96 %, S07 111/65 %, S08 115/81 %, **S09 f820 59/49 %, f900 65/49 %** (f960 113/58 %, f990 81/52 %), S10 468/100 %, **S11 f1160 71/49 %, f1190 69/47 %, f1230 75/50 %**, S12 342/89 %, S13 180/73 %, S14 110/65 %, **S15 f1490 67/48 %** (f1460 83/56 %), S16 133/58 %, S17 131/76 %, S18 112/56 %, S19 156/77 %. S11 regressed from 144 (round 3). Set-edge lines thin (2-4 px); cloud cards keep heavy blue-grey rings (f0-110, f1590-1755). |
| Rule 332 faces | PASS | facecount_cc on cc4b.blend: 25 distinct library faces (angry_squint, annoyed, blink, cool_shades, deadpan, determined, grin, happy, laugh, look_down, nervous, neutral, open_smile, proud, shock, side_eye, sigh, skeptical, smug, surprise, talkA-D, worried); per character 4-13 (pilgrimA 12, pilgrimC 13, elder 7, nausetA/B 5, nausetC 9). On screen I count ≥ 16 distinct faces, e.g. happy f60, grin f480, shock O f492, worried f504, smug f522, laugh f630, angry_squint f660/f1176, surprise f714, gritted f804, side_eye f900, nervous f918, determined f1080, worried f1110, deadpan f1464, skeptical f1584, surprise O f1692. |
| Rule 333a(a) turned faces, off-centre mouths | PASS | Feature offset from the fill centre (2K): mouth +6.7 % W f480, −8.9 % f545, −8.8 % f630, −5.4 % f1190, +6.9 % f1620, +9.6 % f820; eyes shifted the same side 2-15 % W on all 14 heads measured. cast.json turn 0.35-0.45 on all 15 characters with matching mouth_side. |
| Rule 333/333a hat tilt 4-12° | PASS | cast.json hat_tilt 5-9° (abs); crowns visibly tilted on 2K crops f60, f600, f900, f1190, f1620, f1740 (~5-8° by eye). |
| Rules 333a(b), 333b, 334: hats from the library, perspective hat3d [C] | **FAIL** | Hats are capotain, fedora, tricorn, sunhat drawn as flat 2D cards inside the video's own cast.py (lines 113-123); none is a library hat3d item and none is on the approved list (trucker, beanie3d; library HAT_PERIOD has only kepi3d). 333a(b) says "never a flat straight cap"; 334(a) says nothing is drawn one-off in the video folder. The elder's tricorn reads as a thin flat disc (f1620). A brown hair band shows under the brims (f60, f900, f1740; 333b "no hair may poke out of a hat"). |
| Hair / facial hair approved (333b/333c) | PASS | cast.json: goatee (pilgrimA), chevron (pilgrimB), whitebeard (pilgrimD), walrus (master), fullbeard (sailorA), curled (sailorB), pencil (townA), sidepart (pilgrimC), curly (townB) — all on the approved list; nothing banned. Base rig hairstyles short / bun / white remain on Nauset and elder (not library items; info). |
| Rule 335a skin on frames [C] | **FAIL** | Rick warm ≈ (250,230,208): G/R 0.92, B/R 0.83. Ours (median fill): f60 (254,214,162) 0.84/0.64; f230 (241,224,178) 0.93/0.74; f480 (217,186,150) 0.86/0.69; f545 (254,226,183) 0.89/0.72; f630 (253,223,173) 0.88/0.68; f690 (238,194,154) 0.82/0.65; f900 (251,214,157) 0.85/0.63; f1190 (254,221,180) 0.87/0.71; f1350 (253,224,195) 0.89/0.77; f1460 (236,194,148) 0.82/0.63; f1590 (253,206,145) 0.81/0.57; f1620 (254,205,145) 0.81/0.57; f1700 (253,222,162) 0.88/0.64. Pilgrim median G/R 0.86, B/R 0.65: warmer and more orange than Rick (B/R 0.18 low); R channel mean 252-254 on 10 of 13 shots (probe: "no head-fill channel mean over 252"). Nauset (232,84,14) G/R 0.36, B/R 0.06. Better than round 3 (white heads) but out of range. |
| Rule 326 (info only) | info | Big dark fullbeard on sailorA (f660-760) and long goatee wedge on pilgrimA (f30-90, f864-1008, f1710-1758); both approved under 333c. No women. Nauset dark bob under/behind the head (f1110). |

Must-haves 1 (scene time) and 2 (music bed) are scored by the shots and audio slices.

## Round-3 FAILs: status in round 4

| Round-3 FAIL | Round 4 |
|---|---|
| C2 outline | **Improved, not fixed.** Lit 3.3-4.0 % / shaded 6.1-7.0 % of H (was 4.0-4.6 / 6.6-7.4); shaded still over 19 px @1080 on 6 of 15 big heads. |
| C3 head size | **Not fixed.** 11 of 27 in 28-36, median 25.2 %. |
| L6 edge 0.361 | **Fixed.** 0.326. (But L5 fell to the floor: 26.8-28.6 %.) |
| L9 sparse sets | **Not fixed.** |
| P3 / R21 S10 row [C] | **Fixed.** Head widths 44/58/74 px at f1014. |
| R07 [C] | **Not fixed.** 21 of 27 under 30 %. |
| Must-have 3 [C] | **Partly.** Noodle arms fixed; legs stretch to 1.38-1.50 H on low cameras (f60, f1110, f1530); crimson interior ink. |
| Ink 308 [C] | **Not fixed** in interiors/dusk (S03, S06, S11, S15 sat 0.61-0.74). Day ink passes. |
| No black boxes [C] | **Fixed.** S19 band now plum, luma ≈ 0.12; 0 frames over 3 %. |

**New FAILs in round 4:** L5 (borderline), Nauset respect [C] (orange skin, grass-crest), rule 307 on S09/S11/S15 (borderline), hats not library hat3d [C], skin 335a [C], rule 336 per-character legs [C].

## Other defects in this slice

- **S10 grade turns Nauset skin and tunics one orange mass** (f1014-1140): the men read as orange silhouettes against the purple tree wall; no skin/clothing separation.
- **Grass tufts placed behind heads** read as head ornaments (f1026, f1044, f1050, f1062).
- **S19 plum soffit band**, rows 263-~488 at 2K f1800-1812, about 9 % of the frame over the final poster hold; reads as a dark bar on the sheet.
- **S04 273-352** p98 0.75-0.83 (dull sea shot, 2.6 s).
- **Local-contrast halos** remain around dark hats/heads against sky (f60, f1720, f1740 crops), milder than round 3.
- **Elder's tricorn** (S17 f1584-1700) reads as a flat thin plate with a highlight line, not a hat.
- **Heads still perfect circles** (circularity 0.86-0.88 on clean heads); no hair mass on hatted heads.
- **S13 sail** still a flat grey slab (f1332-1410).

## Closeness to Rick

**Overall: about 66 %** (round 3: 63 %). Gains: curved noodle arms, warm skin on Pilgrims, Rick-sized eyes and brows, 25 faces, turned heads with off-centre mouths, plum day ink, no black bands, edge density back in band. Losses: the Nauset rendering (orange skin, grass crests) is a new owner-level fault, and the surface detail of S11 dropped.

**Three biggest remaining visual gaps:**

1. **Character drawing: perfect-circle heads with flat card hats, no hair mass, and over-saturated skin.** Ours f60, f900, f1620 (flat hats, hair band under brim), f1110 (orange head). Rick #10 f601-624 (bean heads, black hair masses, big mustache, peach skin) and f769-792 (glasses man with hair cap), #14 f193-216 (3D-shaded helmets on the flat head).
2. **Sparse wide sets with no foreground and no DOF.** Ours f1050, f1380, f1650, f1780. Rick #14 f817-840 (castle gate: banners, crest, stalls, barrels, chickens, 30+ props) and #10 f601-624 (porch with lanterns, rail, shovel, softened lit town behind).
3. **Small medium-shot heads and crimson interior ink.** Ours f600 18.1 % W, f690 17.6 %, f1530 17.5 %; ink f545 (91,31,45), f1190 (66,22,31). Rick #10 f601-624 medium heads about 35-40 % W with dull plum ink in a lantern-lit night.

## Summary table

| ID | Result |
|---|---|
| C1 | PASS |
| C2 | FAIL |
| C3 | FAIL |
| C7 | PASS |
| L1 | PASS |
| L2 | PASS |
| L3 | PASS |
| L4 | PASS (weak) |
| L5 | FAIL [C] (borderline) |
| L6 | PASS |
| L7 | PASS |
| L8 | PASS (weak) |
| L9 | FAIL |
| P2 | PASS |
| P3 | PASS |
| P4 | PASS |
| P5 | PASS |
| R06 | PASS |
| R07 | FAIL [C] |
| R19 | PASS |
| R20 | PASS |
| R21 | PASS |
| R22 | PASS (weak) |
| Must-have 3 | FAIL [C] |
| Rule 336 bodies | FAIL [C] |
| Rule 329 parts | PASS |
| Ink 308 | FAIL [C] |
| Nauset respect | FAIL [C] |
| Generic / no logos | PASS |
| No black boxes | PASS |
| Paint 307 | FAIL (borderline) |
| Rule 332 faces | PASS |
| Rule 333a turned faces | PASS |
| Hat tilt | PASS |
| Hats library / hat3d (333a(b), 333b, 334) | FAIL [C] |
| Hair / facial hair approved | PASS |
| Skin 335a | FAIL [C] |
| Rule 326 | info |

**Count:** scorecard 23 rows: 18 PASS, 5 FAIL (2 critical: L5, R07). Extra rows 14 scored: 7 PASS, 7 FAIL (6 critical). Total 37 scored rows: **25 PASS, 12 FAIL, 8 critical.**
