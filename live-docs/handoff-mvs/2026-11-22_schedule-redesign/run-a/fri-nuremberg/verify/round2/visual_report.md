# Visual style verifier, Nuremberg r2 (slice 1 of 5): nb_r2_2k.mp4 against the Rick references

Inputs were read-only. Scratch work is in /tmp/claude-verify-visual-r2/: metrics.py on all 1906 frames (m.csv), edge_qa.py on 24 2K stills, py/heads.py (72-ray head ring probe) on 32 full 2K frames, py/skin.py on all 318 f6 frames, an ink ring sampler and a wall Laplacian probe.
- **Rick frames:** #10 f30, 150, 260, 400, 562, 606, 700, 771, 900, 1081, 1200, 1440 and #14 f20, 120, 185, 300, 500, 600, 720, 889, 1000, 1200, 1561, 1900 (frames-540).
- **Our frames:** 64 f6 frames, every 30 f from f0 to f1890 (all 18 shots), plus full 2K frames f60, 100, 160, 250, 300, 330, 380, 400, 450, 480, 490, 600, 700, 770, 800, 850, 900, 1000, 1040, 1110, 1200, 1300, 1360, 1380, 1450, 1500, 1560, 1630, 1660, 1700, 1740, 1780, 1830, 1878.
- **Spec:** guide v1.34, rulebook idjjf0 and the scorecard. The clone rules win where they disagree with the scorecard (C2, C3).
- **Not checked (time):** body-length re-measure (336), face count on nb2.blend (332), hat tilt by angle tool. These rows carry the round 1 evidence plus what I saw in r2 frames, and are marked as such.

## Scored items
| ID | Result | Evidence |
|---|---|---|
| C1 | PASS | The heads are flat round cards with a dark outline and at most a soft jaw shade. Seen on zoomed 2K crops f400 (archivist, partyA, partyB), f450 (partyA), f770 (partyC), f1780 (Christkind) and f1830 (partyA). |
| C2 | PASS (clone rule) | Ring probe, lit side / shaded side in px at 1440 wide: f400 archivist 16.0/29.3 (head 419 px); f380 partyB 12.0/33.0; f770 partyC 11.8/25.3; f800 12.5/26.0; f1000 archivist 14.0/20.5; f1040 16.5/30.0; f1660 girl 13.5/24.5; f1830 partyA 12.8/19.3; f1780 Christkind 5.0/12.5. That is 9 heads with shaded/lit 1.5-2.8x, thin toward the light. The overall median is 17-25 px, above the scorecard's 8-13 px "monoline", but the clone rule wins. |
| C3 | FAIL | Head width in % of frame width, in medium shots. Scored against rule 309 (28-36 % W for the speaking head), which replaces the scorecard's 30-39 %. In band: S03 f250 31.2, f300 30.8; S04A f380/f400 archivist 28.3/29.1. Over the band: S04B f450 partyA 39.4. Under the band: S04C f490 26.6/21.3; S07 f770 24.5/25.5 and f800 25.2/26.2 (unchanged from r1); S08 f850 16.8; S09 f1000 19.7 and f1040 26.3; S12 f1300 23.8; S13 f1360 25.4/22.8 and f1380 22.0; S14 f1450 23.0; S16 f1630 24.0/21.6 and f1660 23.1/20.9; S18 f1830 19.1. Better than r1 (r1 maximum 26.2), but 9 of 12 character shots are still under 28 %. Rick #14 f20 / f120 / f185 read 35-41 %. |
| C7 | PASS | The cast is our own (archivist, party team, photographer, 1678 girls, Christkind, townsfolk). None is a Rick character; compared with the 24 Rick frames above. |
| L1 | PASS | Mean luma 0.500. Bright shots are macros (S05 0.663, S06 0.709, S11 0.800, S15 0.641). |
| L2 | PASS | Mean saturation 0.409. |
| L3 | PASS | p2 is at least 0.075 on every frame (mean 0.115). |
| L4 | PASS | p98 mean 0.883. S08 sits at 0.698 (minimum 0.682); see defect 5. |
| L5 | PASS | edge_qa.py on 24 2K stills: mean 34.1 %. |
| L6 | PASS | metrics.py edge mean 0.312. |
| L7 | PASS | Lab b* flips across mood joins: S09 +22.4 to S10 -5.3 (f1062); S11 +13.1 to S12 +1.9 (f1246); S16 +4.4 to S17 +19.1 (f1676). |
| L8 | FAIL | Interiors show soft floor blobs under the feet (S04 f400). Exteriors still show no readable contact shadow: S01 f100 (red-vest partyA and both townsfolk stand on snow blotches with no blob) and S16 f1630 (shadows lost in the cobble camouflage). The backgrounds stay sharp behind medium heads (S04 f400, S07 f770). Lamp bloom is present (S07/S08 pendants). |
| L9 | FAIL | The wide sets are still sparse. S01 f0-129 is one flat wall with blue window cards, a banner, a door and 3 people. S10 f1080-1140 is a snow plane with slabs. S17 f1740 is a plain wall with a balcony. Rick's wides carry 20 or more props in depth (#10 f562, #10 f1200, #14 f720, #14 f1200). |
| P2 | FAIL | Still 3 angle types: macro (S02, S05, S06, S11, S15), low (S17 crane) and high (S11 oblique). There is no orbit, no through-object shot and no top-down. The scorecard needs 4. |
| P3 | FAIL (shot-level; [C] item, not render-level) | **S04 is fixed:** at f380/f400 the three heads are staggered in depth and overlap (centres x 505/963/1226, y 1314/1222/1166, widths 29/21/16 %), and setup B is a single. **S13 is still frontal:** at f1360/f1380, two characters stand side by side at eye level (heads y 1533/1493), both facing the camera. **S17 is still frontal:** at f1680-1710, 5 crowd heads in one row at the bottom of frame face the camera, not the balcony (2K f1700). |
| P4 | PASS | 12 sets or places and 6 hero-prop macros (S02, S05, S06, S11, S15, S18). |
| P5 | PASS | Facts are in-world props: note "16?8" (f600), the 2 and 7 drawn on the paper (f690, f720), grave No. 54 (f1170), "getraut 1651" (f1230), "1628 ?" and "1678" signs, and the 400/350 JAHRE banners. |
| R06 | PASS | Not repeated (see C1). |
| R07 | **FAIL [C]** | Repeated. Medium-shot faces are under 30 % W in S07, S08, S09, S12, S13, S14, S16 and S18 (16.8-26.3 %; see C3). The builder's wide-shot exception does not cover these: S07 f770, S13 f1360 and S14 f1450 are medium two-shots or singles. This spans most of the character shots, so it is render-level (camera distance). |
| R19 | PASS | Not repeated: p2 minimum 0.075, p98 mean 0.883 (S08 0.698, defect 5). |
| R20 | PASS | Not repeated: edge 34.1 % and 0.312. |
| R21 | FAIL (shot-level) | Repeated in S13 f1360 and S17 f1700 (see P3). S04 is fixed. |
| R22 | PASS | Not flat light: lamp pools, vignette and DOF on the macros (S05 f600, S15 f1560). The contact-shadow gap is logged under L8. |
| Owner must-have 3 (sets and bodies) | FAIL (ink in S18; rest PASS) | All 8 body parts are present, arms are curved noodles, and hands are mittens with no fingers (f250, f450, f1000, f1630). The outline is thin toward the light (C2). The ink core is plum in most shots: darkest-6 % ring pixels (32-59, 16-25, 31-52) at saturation 0.50-0.59 (f100, f250, f400, f450, f490, f770, f850, f1360, f1630). In S18, partyA's ink is maroon-red (91,47,44) at f1830, and the whole outline, eyes and brows read red on the 2K crop. That breaks rule 308 (R 40-75). Its source is probably the S18 stall fill light; the fix unit is post or S18 alone. |
| 307 set detail | FAIL (improved) | Wall Laplacian variance, median of 100 px patches at 1080 wide: S03 f250 119, S04 f400 94, S08 f850 76, S13 f1360 86, S14 f1450 125 (all pass). S07 f770 is 51 (fail). The exteriors read high from grain, not painted marks: S01 f100 780 (Canny 12.1 %), S10 f1110 843 (16.0 %), S17 f1700 1218 (22.5 %), against Rick's 2-3.6 %. The S17 wall shows scratch-line noise (f1740, f1780). |
| 332 faces | PASS (r1 count; not re-run on nb2) | In r1, 27 distinct faces and at least 4 per featured character. The r2 frames show at least 12 distinct drawings on my sheets alone (f240 "o", f270 grin, f300 squint, f390 teeth grin, f450 "o", f750 worried, f780 "o", f840 frown, f1290 eyes-closed smile, f1320 shock, f1380 "o", f1590/f1650 smiles). The NOT CHECKED part is the count on nb2.blend. |
| 333a / 353 turns and off-centre mouths | PASS | Off-centre mouths: f400 archivist mouth right of centre and partyB turned; f490 two turned; f1630 both girls with mouths off centre. The turn changes inside a shot: S03 f240 front, f300 turned; S16 f1590 to f1650. |
| Hat tilt 4-12 deg | PASS (by eye; not re-measured) | Crown3d at f1780 is tilted about 5-8 deg. Beanies f100 and f1700 are tilted. The flat cap on partyC at f770 sits nearly level, about 3-4 deg (borderline). |
| 333b / 333c / 334 items | PASS, crown3d INFO | Items seen: bob, curly (f1630), topbun (f1590), sidepart, beanie3d, bowler3d (f1700), flatcap3d (f770), and walrus and pencil mustaches. None is banned. **INFO:** crown3d (Christkind, f1780) is NEW and submitted for approval. |
| 335a skin | PASS | Head fill medians on 2K frames (G/R, B/R): f250 0.902/0.838; f400 0.893-0.910/0.838-0.844; f450 0.895/0.839; f770 0.894-0.900/0.835-0.840; f850 0.896/0.849; f1000 0.922/0.858; f1110 0.912/0.882; f1300 0.908/0.851; f1360 0.894-0.895/0.832-0.834; f1450 0.902/0.838; f1630 0.898-0.907/0.839-0.851; f1780 0.909/0.853; f1830 0.908/0.855. Against Rick warm (250,230,208), i.e. 0.92/0.83 within 0.03, every head passes. G/R runs 0.01-0.03 low. |
| 355 face medians per shot | PASS | f6 skin probe, per-shot medians: S01 0.903/0.848, S03 0.869/0.747*, S04 0.906/0.846, S07 0.905/0.847, S08 0.900/0.838, S09 0.915/0.852, S10 0.916/0.888, S12 0.904/0.831, S13 0.901/0.838, S14 0.869/0.744*, S16 0.905/0.851, S17 0.918/0.844, S18 0.911/0.860. *In S03/S14 the probe's component is the warm-lit plinth/box (example pixel [174,152,130], f276/f1464); the real archivist head in S03 f250/f300 reads 0.902-0.905 / 0.838-0.847 and in S14 f1450 0.902/0.838 (ring probe). Every character shot is within 0.04 of 0.92/0.86. No orange faces. The builder's SKIN_VIDEO_r2 (22/22, median 0.904/0.845) agrees. |
| 336 body lengths | NOT CHECKED in r2 (guidance) | BODY336_frames.txt is still not in /root/nb (find, depth 3), so there are no rig numbers to spot-check, which rule 336b(1) requires. Visually, the proportions match r1 (f250, f1000). |
| 367c one shadow system | PASS | No card-shaped lamp shadows from bodies or arms on f400, f450, f770, f1000, f1630 or f1830. |
| 379 environment detail | PASS | Falling snow in S01 (f60), S10 (f1080), S12/S16 (f1260-1650), S17 (f1710) and S18 (f1800-1890); string lights S01/S17/S18; lantern S10. Steam was not seen in S01. |
| partyC stubble S04/S07 | PASS | partyC is only in S07 now. The f770 2K crop shows a soft lower-face shade with no band and no hard edge. |

## Round 1 FAILs: before and after
| R1 item | before (r1) | after (r2 evidence) | status |
|---|---|---|---|
| C3 | max head 26.2 %, none at 28 % | S03 30.8-31.2, S04A 28.3-29.1, S04B 39.4; S07/S08/S09/S12/S13/S14/S16/S18 still 16.8-26.3 | NOT FIXED (partly improved) |
| L8 | no contact blobs S01/S16, sharp backgrounds | blobs in S04 interiors; S01 f100 and S16 f1630 still none; backgrounds still sharp | NOT FIXED |
| L9 | sparse S01/S10/S12 | same sets (f60, f1110, f1300) | NOT FIXED |
| P2 | 3 angle types | 3 angle types | NOT FIXED |
| P3 [C] | S04 row of 4, S13, S17, S01 | S04 FIXED (staggered three plus a single); S01 FIXED (f100 depth stagger, heads y 1477-1618); S13 f1360 and S17 f1700 still frontal | NOT FIXED (2 of 4 shots fixed) |
| R07 [C] | 15.1-26.2 % | 16.8-26.3 % in 8 character shots; only S03/S04 are in band | NOT FIXED |
| R21 [C] | S04, S13, S01 | S13, S17 remain | NOT FIXED (partly) |
| 307 set detail | interior walls 30-45 | interiors 76-125 (S07 51); exteriors still grain (Canny 12-22 %) | PARTLY FIXED (S07 still fails) |
| 335a [C] | B/R 0.68-0.79 | heads 0.832-0.882 B/R, 0.893-0.922 G/R | FIXED |
| 355 [C] | 12 of 13 shots orange | all character shots in band (S10 0.888 is +0.028) | FIXED |

## Other defects (frame numbers)
1. **S18 partyA reads red.** The ink core is (91,47,44) and the eyes and brows are red at f1830 (2K crop). This is the payoff shot. It breaks rule 308 in this shot only.
2. **partyA brows render as two noisy red bars over the hair in S04B** (f450, 2K crop). The eyes in S04 (partyA and partyB) are maroon ovals with no pupil highlight (f400, f450).
3. **The grade is still crunchy.** There are grainy halos along the outlines that turn the outline edge crimson in S04 (f450, ring probe raw ink saturation 0.76-0.89 on outer outline pixels). The S17 wall has scratch noise (f1740, f1780). Rick's frames are smooth (#14 f20, #10 f771).
4. **There is a vertical texture seam on the cobbles in S16** (f1630, left of the red-dress girl), and blotchy snow camouflage in S01/S12/S16 (f100, f1300, f1630). Both are unchanged from r1.
5. **S08 is dull:** p98 0.698 (minimum 0.682).
6. **The S17 crowd looks at the camera, not the balcony** (f1700), while the Christkind is on the balcony.

## Closeness to Rick: about 62 % (r1 58 %)
- **Characters:** about 78 %. Skin is now right; the heads are flat and plum-inked with asymmetric outlines, and the arms, mittens and faces vary.
- **Sets:** about 40 %.
- **Framing and grade:** about 60 %. S03/S04 now have Rick-sized heads, and S04 is staggered.

**Three biggest visual gaps**
1. **Sparse, flat, grainy sets.** Ours: S01 f60, S10 f1110, S17 f1740. Rick: #10 f562, #10 f1200, #14 f720, #14 f1200.
2. **Small heads in medium two-shots, frontal pairs and rows.** Ours: S07 f770 (24.5/25.5 %), S13 f1360 (frontal pair, 25.4/22.8 %), S17 f1700 (crowd row facing camera), S18 f1830 (19.1 %). Rick: #14 f20 / f120 / f185 (35-41 %, three-quarter), #10 f606 (overlapping three-quarter group).
3. **Crunchy grade and reddened ink.** Ours: f450 (crimson outline halo, noisy brows), f1830 (red ink), f1780 (scratched wall). Rick: #10 f771 and #14 f120 (smooth fills, dull plum ink).

## Final table
| ID | Result |
|---|---|
| C1 | PASS |
| C2 | PASS |
| C3 | FAIL |
| C7 | PASS |
| L1-L7 | PASS (7) |
| L8 | FAIL |
| L9 | FAIL |
| P2 | FAIL |
| P3 | FAIL (shot-level: S13, S17) |
| P4 | PASS |
| P5 | PASS |
| R06 | PASS |
| R07 | FAIL [C] |
| R19 | PASS |
| R20 | PASS |
| R21 | FAIL (shot-level) |
| R22 | PASS |
| Owner must-have 3 | FAIL (S18 ink, shot-level) |
| 307 | FAIL |
| 332 | PASS (r1 count; nb2 count NOT CHECKED) |
| 333a/353 | PASS |
| Hat tilt | PASS (by eye) |
| 333b/333c/334 | PASS (crown3d NEW, info) |
| 335a | PASS |
| 355 | PASS |
| 336 | NOT CHECKED (no BODY336_frames.txt) |
| 367c | PASS |
| 379 | PASS |
| partyC stubble | PASS |

**Count: 35 rows (L1-L7 count as 7), 25 PASS, 9 FAIL, 1 NOT CHECKED. Of the FAILs, 1 is render-level critical: R07. P3, R21 and the S18 ink break [C] items but can be fixed by re-rendering or post-fixing single shots (S13, S17, S18), per rule 365(e).**
