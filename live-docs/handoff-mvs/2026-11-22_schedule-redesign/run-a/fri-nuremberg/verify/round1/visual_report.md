# Visual style verifier, Nuremberg r1 (slice 1 of 5): nb_r1_2k.mp4 against the Rick references

Verifier: independent visual slice. Inputs were opened read-only. Scratch work is in /tmp/claude-verify-visual/ (metrics.py run on all 1906 frames, edge.py on 24 stills, 22 full 2K frames, head ring and skin probes, and facecount_nb.py run read-only on /root/nb/pack/nb.blend).

**What I looked at**
- **Rick reference frames:** 16 frames from each of #10 (f30, 150, 260, 400, 480, 562, 606, 700, 771, 900, 1081, 1200, 1300, 1440, 1600, 1750) and #14 (f20, 120, 185, 300, 385, 500, 600, 720, 806, 889, 1000, 1200, 1420, 1561, 1700, 1900).
- **Our frames:** all 318 f6 frames on the 7 contact sheets (every shot), plus 22 full 2K frames: f100, 250, 300, 400, 460, 700, 770, 800, 850, 900, 1000, 1140, 1200, 1290, 1360, 1390, 1450, 1500, 1572, 1630, 1660, 1700, 1785, 1830.

**Spec used.** I used guide v1.34, the rulebook idjjf0 and the scorecard. Where the scorecard and the clone rules disagree, the clone rules win, and the row says so.

## Scored items

| ID | Result | Evidence |
|---|---|---|
| C1 | PASS | The heads are flat, drawn and round, with a dark outline. Zoomed 2K crops f400 (partyC), f770 (partyC, partyB) and f1785 (Christkind) show flat fill, at most one soft jaw shade, and no figurine shading. This matches Rick #10 f606/f771 and #14 f20/f120. |
| C2 | PASS (clone rule) | Ring probe, 72 rays, on 2K medium heads. Lit-side and shaded-side outline in px at 1440 wide, with head fill width: f400 partyC 8.0/14.0 (w218); f460 7.5/14.5 (w224); f770 archivist 12.0/25.5 (w352); f800 12.5/26.0 (w363); f1630 13.0/18.5 (w257); f1660 12.5/18.5 (w251); f1785 Christkind 8.25/16.5 (w247); f460 archivist 12.5/21.5 (w257). That is 8 heads, all with shaded/lit 1.4-2.1x. Lit side is 3.3-5.1 % of head width (Rick 3.1-3.7 %); shaded side is 6.4-7.2 % (Rick 6.1 %). The median over all rays is about 17 px, which is above the scorecard's 8-13 px "monoline" band. Clone rule v2 (thin toward the light, about 2x away from it) wins over the scorecard, so this is a PASS. |
| C3 | FAIL | Head fill width in medium shots, scored against scorecard C3 30-39 % W and rule 309 28-36 % W. S03 f250 24.0 %, f300 22.8 %. S04 f400 15.1 / 15.3 / 17.2 / 20.5 %. S07 f770 24.4 / 25.5 %, f800 25.2 / 26.2 %. S08 f850 17.7 / 18.1 %. S09 f1000 18.3 %. S10 f1140 24.2 %. S12 f1290 17.9 %. S13 f1360 20.5 / 22.0 %. S14 f1450 22.9 %. S16 f1630 17.8 / 18.3 %. S17 f1785 17.2 %. S18 f1830 19.1 %. The largest head in the video is 26.2 %, so none reaches 28 %. Rick #14 f20 35.0 %, f120 36.7 %, f185 41.3 % (same probe). |
| C7 | PASS | cast.json has 13 own designs (archivist with cardigan and glasses, party team, photographer, 1678 girls, Christkind, townsfolk, vendors). None copies a Rick character (Rick's emperor, nightcap man, bell woman); checked against the 32 Rick frames above. |
| L1 | PASS | Mean luma 0.504 over 1906 frames (metrics.py). Shots above 0.56 are all macro inserts: S05 0.677, S06 0.707, S10 0.584, S11 0.778, S15 0.639. Guide x.8 allows bright inserts. |
| L2 | PASS | Mean saturation 0.411. Shots under 0.37: S02, S05, S06, S10, S11, S12, S15, S16 (0.278-0.358). |
| L3 | PASS | p2 is at least 0.075 on every frame (mean 0.116). |
| L4 | PASS | p98 mean 0.882. Shot exceptions: S08 mean 0.696 (min 0.671), S09 0.788. See defect 4. |
| L5 | PASS | edge.py on 24 stills spread over f42-f1890: mean 31.5 % (range 19.7-53.2). |
| L6 | PASS | metrics.py edge mean 0.309 (median 0.291). |
| L7 | PASS | Lab b* flips across mood joins: S09 to S10 (+20.4 to -10.9, f1062), S11 to S12 (+25.4 to +4.0, f1246), S16 to S17 (+2.8 to +18.8, f1676). |
| L8 | FAIL | Contact shadows are weak or absent under characters on the cobbles: S01 f100 and S16 f1630 (zoomed; no blob reads under the feet). On character shots the background is often sharp: background/head Laplacian ratio f400 0.72 (Rick set/head about 0.35). Lamp bloom is present (S04/S07/S08 pendants), and there is DOF on macros (S05, S11). |
| L9 | FAIL | The wide sets are sparse. S01 f0-129 is one flat wall with blue window cards, a banner, a door and 3 people: fewer than 10 props. S10 f1062-1157 is an empty snow plane with 6 slabs and lanterns. S12/S16 are cut-out house fronts with a gap of sky. Rick wides carry 20 or more props (#10 f562 porch street, #10 f1200 garden queue, #14 f720 banquet). No foreground layer is visible in S01, S10 or S12. |
| P2 | FAIL | I count only 3 angle types: macro (S02, S05, S06, S11, S15), low (S07 up to the banner, S17 crane up to the balcony) and high (S02, S11 oblique). There is no orbit, no through-object shot and no true top-down. The scorecard needs 4 or more. |
| P3 | **FAIL [C]** | S04 f332-504: four characters in one row, all facing the camera at eye level. At f400 their heads sit at y 1277-1338 (spread of 61 px of 2560) and x 263 / 565 / 863 / 1099. S13 f1338-1398: two characters side by side, frontal. S17 f1680-1704: the crowd stands at the bottom of frame facing the camera. S01 f0-126 is also a frontal row of 3. Rick stages overlapping three-quarter groups (#10 f606, #14 f720). |
| P4 | PASS | 12 sets or places: market at dusk, workroom macro, vitrine, party office, photo corner, archive, graveyard, church book, imagined 1628 market, 1678 market, balcony facade, prints stall. Hero-prop close-ups: S02, S05, S06, S11, S15, S18 (6). |
| P5 | PASS | Facts appear as in-world props: note "16?8" (S05), church book "getraut 1651" (S11), grave No. 54 (S10), signs "1628 ?" and "1678" (S12/S16), banners 400/350 JAHRE. The tried-on 2 and 7 (f700, f1572) are drawn on the paper plane in its perspective, not as screen overlays. |
| R06 | PASS | Not repeated. Same evidence as C1: no shaded figurine heads, and every head is outlined. |
| R07 | **FAIL [C]** | Repeated. Faces in medium shots are under 30 % W in every shot measured (15.1-26.2 %; see C3). |
| R19 | PASS | Not repeated. p2 min 0.075 (Salzburg 0.004). p98 video mean 0.882 (Salzburg 0.67, Dresden 0.77). S08 alone reads 0.671-0.70 (defect 4). |
| R20 | PASS | Not repeated. Edge 31.5 % (edge.py) and 0.309 (metrics.py), against Salzburg's 0.197. |
| R21 | **FAIL [C]** | Repeated. Frontal eye-level stage shots with characters in a row: S04 f400, S13 f1344, S01 f60 (see P3). |
| R22 | PASS | Not flat even light. Interiors have lamp pools and vignettes (S04 floor light pool f400, pendant lamps f770/f850). DOF on macros. Background/head sharpness ratio f1000 0.30 and f850 0.16, close to Rick's about 0.35. The weak contact shadows are logged under L8. |
| Owner must-have 3 (sets and bodies) | PASS | Every character has all 8 parts: head, torso, 2 noodle arms, 2 dark round mittens, 2 legs and feet; no fingers (f250, f850, f1000, f400). Arms are curved (f250 left arm, f1000 both). Ink is dull plum, darkest-2 % ring median about (30-48, 16-26, 30-46), not black (bias to R and B over G). The outline is thin toward the light (C2). Body lengths are under rule 336. |
| 307 / set painted detail | FAIL | Laplacian variance on 100x100 patches at 1080x1920, top region (walls) median: S03 f250 45, S04 f400 32, S07 f770 32, S08 f850 30, S09 f1000 36, S13 f1360 38. All are under 75; Rick is 75-142. Exterior walls read high (S01 f100 575, S17 f1700 1474), but from grain noise: Canny share 22.8 % and 33.4 %, where Rick is 2-3.6 %. That is sandpaper, not painted marks. The set-edge lines are thin and in dark surface colour (pass). |
| 332 faces | PASS | facecount on nb.blend (render-visible face textures): 68 drawings, 27 distinct expressions (14 or more needed). Per character: archivist 25, partyA 21, partyB 16, partyC 10, giver1678 8, christkind 5, photog 4, recip1678 4, vendor 4, townA 7, townB 6, townC 4. Every featured character has 4 or more. S04/S07 nb1b faces were not counted, so these numbers are a floor. |
| 333a / 353 turns and off-centre mouths | PASS | At f400, mouth offset from the head centre: archivist +12 %, partyA -17 %, partyB -20 %, partyC about 0, so 3 of 4 are turned. At f770, 1 of 2 is turned. The blend shows angle drawings @F/@L1/@L2/@R1/@R2 (archivist 5 angles). In S03 the archivist goes from turned (f294-306) to front (f318), which is an angle change inside a shot longer than 2 s. |
| Hat tilt 4-12 deg | PASS | Brim angles measured on 2K crops: vendor bowler3d about 5 deg (f1700), photog flatcap3d about 8.5 deg (f850), Christkind crown3d about 9.5 deg (f1785), townA beanie3d about 5.7 deg (f100). |
| 333b / 333c / 334 items | PASS | Hair: bob, ponytail, topbun, short (D1), sidepart, curly, topknot. Facial hair: pencil, walrus, chevron, droop, stubble (D3). Hats: flatcap3d, beanie3d, bowler3d. None is banned (no sideburns, afro, big beard or hair slab). No two featured characters share a combination. INFO: crown3d (Christkind) is NEW and submitted for approval; it renders tilted with gems (f1785). |
| 335a skin | **FAIL [C]** | Forehead medians on 2K graded frames (G/R, B/R): f400 0.882-0.911 / 0.736-0.763; f770 0.842-0.864 / 0.714-0.728; f850 0.869/0.765; f1000 0.909/0.749; f1140 0.925/0.917; f1290 0.885/0.714; f1360 0.848/0.713; f1450 0.885/0.794; f1630 0.893/0.722; f1785 0.882/0.783; f1830 0.815/0.681; f100 0.866/0.732; f1700 0.821/0.717. Rick warm is about (250,230,208), i.e. 0.92/0.83, within 0.03. B/R misses on every head; G/R misses on most. |
| 355 face medians per shot | **FAIL [C]** | Inner-disc face medians per shot on graded frames (G/R / B/R): S01 0.820/0.713, S03 0.863/0.796, S04 0.869/0.727, S07 0.826/0.695, S08 0.838/0.750, S09 0.856/0.703, S10 0.926/0.926, S12 0.885/0.714 (2K f1290), S13 0.831/0.702, S14 0.891/0.803, S16 0.893/0.722 (2K f1630), S17 0.856/0.739, S18 0.813/0.683. The target is 0.92/0.86 within 0.04. B/R fails in all 13 character shots: 12 too orange, and S10 too blue (+0.066). S07, S18 and S01 sit at the Detroit "peach-orange" 0.81/0.68 that the rule was written against. Raw versus graded: S07 partyC forehead raw 0.864/0.768, graded 0.864/0.728 (B/R -0.040, at the limit); lower face raw 0.820/0.719, graded 0.787/0.633 (-0.086, over). S04 f400 raw 0.852/0.754, graded 0.882/0.736. The raw clips are already outside the band. |
| 336 body lengths (addendum) | PASS (guidance only) | Measured by eye on 2K gridded crops. H is head fill plus outline (about +25 px). Archivist f250: torso 0.96 H, legs 1.34 H (above the 1.31 band; low camera). f850: torso 0.88 H, legs 1.20 H. f1000: torso 0.91 H, legs 1.16 H. Medians: torso 0.91 (floor 0.90) and legs 1.20 (floor 1.15). Only one character and 3 frames were counted (fewer than 6, so guidance under 336b(5)). BODY336_frames.txt, which rule 336b requires from the builder, was not found in /root/nb or the handoff folder, so I could not spot-check the rig numbers. The cast sheet reads torso 0.97-1.06 and legs 1.23 (gate/CASTCHECK.txt). |
| 367c one shadow system | PASS | Zoomed 2K frames f100, f400, f850, f1140 and f1630 show no card-shaped lamp shadows from bodies, arms or heads; the only shadows are under characters and from set pieces (balcony on wall, f1700). |
| 379 environment detail | PASS | Falling snow in S01, S10, S12, S16, S17 and S18 (sheets f0-126, f1062-1157, f1248-1332, f1590-1674); string lights S01/S18; lanterns S10. Steam is promised by script line 41 for S01 but I could not see it in f0-129. |
| partyC stubble S04/S07 | PASS | f400 and f770 zoom: the lower face carries a soft jaw shade with no stubble band and no hard edge. This matches FINDINGS F6. |

## Other defects (frame numbers)
1. **Grade looks crunchy and over-sharpened.** Halos along outlines and a grainy "HDR" texture show on walls and faces (f400, f770, f1450 zooms). Rick's renders are smooth (#10 f606, #14 f120). The exterior wall grain gives Canny shares of 22.8 % (S01 f100) and 33.4 % (S17 f1700), against Rick's 2-3.6 %.
2. **The cobble snow reads as camouflage blotches.** S01 f0-129 and S16/S12 f1248-1674 show white blobs on cobbles. S16 f1630 also shows a straight vertical texture seam left of the green-dress girl.
3. **The photographer's walrus mustache reads as a grey mouth block** (f850 zoom), not a mustache.
4. **S08 is dull:** p98 0.671-0.70 (f815-934), the only shot near Salzburg's 0.67.
5. **Ink drifts slightly out of the rule 308 numeric band.** The darkest-2 % ring median is (30-65, 16-26, 23-46) at saturation 0.51-0.65 on 17 of 19 heads: a little too dark and saturated. It is still plum, not black. f400 partyA (65,23,24) and f1785 (56,26,23) lean maroon-red.
6. **The archivist's legs read long on the low S03 camera** (f250, 1.34 H; rule 310 limit 1.40, so a minor issue).
7. **The S12 "not born yet" dashed outline is faint** (f1290-1330). This was a known minor.

## Closeness to Rick: about 58 %
The characters are close, at about 75 %: flat round heads, plum ink, an asymmetric outline that matches Rick's percentages, noodle arms, mittens, feet, a varied library of faces and tilted hats. The sets are about 40 % (sparse, flat, grainy), and framing and grade are about 55 %.

**Three biggest visual gaps**
1. **Sparse, flat sets.** Ours: S01 f60 (one wall with blue window cards), S10 f1110 (empty snow plane), S12 f1290 (house cut-outs with a gap of sky). Rick: #10 f562 (porch street in depth), #10 f1200 (garden with 20+ props), #14 f720 (dense banquet hall).
2. **Frontal rows with small heads.** Ours: S04 f400 (4 in a row, heads 15-20 % W), S13 f1344, S01 f60. Rick: #10 f606 (overlapping three-quarter group), #14 f20 / f120 / f185 (heads 35-41 % W).
3. **Orange skin under a crunchy grade.** Ours: f770 (G/R 0.84, B/R 0.71), f1830 (0.815/0.681), f1700 (0.821/0.717). Rick: #14 f20 / f185 and #10 f771, near-white heads (G/R 0.99-1.02, B/R 1.02-1.03) on smooth renders.

## Final table
| ID | Result |
|---|---|
| C1 | PASS |
| C2 | PASS |
| C3 | FAIL |
| C7 | PASS |
| L1 | PASS |
| L2 | PASS |
| L3 | PASS |
| L4 | PASS |
| L5 | PASS |
| L6 | PASS |
| L7 | PASS |
| L8 | FAIL |
| L9 | FAIL |
| P2 | FAIL |
| P3 | FAIL [C] |
| P4 | PASS |
| P5 | PASS |
| R06 | PASS |
| R07 | FAIL [C] |
| R19 | PASS |
| R20 | PASS |
| R21 | FAIL [C] |
| R22 | PASS |
| Owner must-have 3 | PASS |
| 307 set detail | FAIL |
| 332 | PASS |
| 333a/353 | PASS |
| Hat tilt | PASS |
| 333b/333c/334 | PASS (crown3d NEW, info) |
| 335a | FAIL [C] |
| 355 | FAIL [C] |
| 336 | PASS (guidance) |
| 367c | PASS |
| 379 | PASS |
| partyC stubble | PASS |

**Count: 35 rows, 25 PASS, 10 FAIL, of which 5 are critical (P3, R07, R21, 335a, 355).**
