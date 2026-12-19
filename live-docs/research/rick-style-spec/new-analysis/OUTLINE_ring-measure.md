# Head outline (72-scan ring) and dissolve lengths (automatic re-fit)

Date 2026-11-19. Reference use only. Videos 21_e9NoHjAXYIY, 22_i4hYq1oSXTg, 23_TRUkQ1wbV2E, 24_aD73kaL_PtY, 25_R-mWVMM-LAs (1080x1920, 30 fps, frame n 1-based).

Tools (new, copied to `_tools/`): `outline_ring.py` (ring measurement), `outline_ring_run.py` (per-video driver), `blendfit_auto.py` (motion-compensated blend fit). `strict_design.py` was not changed.
Per video, in each record folder: `outline_ring.json`, `joins_blendfit_auto.csv`, and `ring_evidence/`. That folder holds debug images `NN_sK_fF.jpg` (clean scans green, rejected scans red, fill contour cyan), the blend strips `blend_*.jpg` and the full w series `joins_blendfit_auto_series.json`.

---

## 1. Head outline width, automatic 72-scan ring

### Method (frozen before the final run)
- **Only human input:** the rough head box. For every shot I used the box and frame of the head that the strict pass measured, from `strict_evidence/headsNN.json` in each record. All five records were complete when I reached them, so I chose no heads myself.
- **Fill:** the light, skin-coloured blob, found by the same principle as `strict_design.head_measure`, re-implemented in the new tool. I took its convex hull and placed 72 scans at polar angles 0, 5, ..., 355 deg around the fill centroid. Each scan runs along the outward normal from 6 px inside to 40 px outside, with bilinear luma sampling.
- **A scan is clean only if all of these hold. There are no manual exclusions.**
  - fill luma, then a dark run below mid = (fill luma + darkest luma of the run)/2, then at least 4 px back above mid;
  - the run starts at most 3 px from the fill edge;
  - the scan stays inside the frame and outside the caption band (rows 62-80 % H);
  - contrast is at least 50;
  - the darkest luma is at most 0.55 x the fill luma;
  - the run core is ink-dark (median at most Ld + 0.35(mid - Ld)) and has no light bump;
  - the run has one colour (no 3 or more samples more than 35 RGB from the run median).
- **Criteria added during the sanity test,** all automatic:
  - the scan point must lie on the real fill edge, within 2 px of the contour. This rejects hull bridges over eyebrows, hair notches and mouths.
  - no corners of the fill (turning angle over 35 deg).
  - no chin/neck sector (normal within 40 deg of straight down). The chin line merges with collars, beards and necks; 22 shot 11 measured the dark collar at 27.5 px before this rule.
  - I tried a "far side looks like head fill" rule and switched it off. It also rejected light walls, sky and headbands, and lost 4 of 15 heads in #22.
- **Output:**
  - n clean scans, widths, median, IQR, P10 and P90;
  - lit and shaded medians, split by the sign of the fill's own fitted luma-gradient plane;
  - outer width = fill width + 2 x median;
  - ratio = median / fill width.
- **Status:**
  - "unreadable" if fewer than 8 of 72 scans are clean.
  - Determinism: 3 jittered boxes (all sides out 8 px; all in 8 px; shifted +8). If any median moves by more than 1 px, the head is "unstable".
  - If the recorded frame is not ok, the same head is tracked (NCC template match) to the frames at 25 % and 75 % of the shot and measured there.

### Sanity test (debug images I inspected)
I looked at these debug images:
- 22 s1, s2, s3, s6, s7, s10, s11, s13, s16
- 24 s1, s4
- 21 s1, s9
- 23 s5, s15
- 25 s8

Plain-outline scans are green on 22 s3 (left), 22 s7, 22 s16, 21 s1 (right), 24 s4 and 23 s5. The added rules removed eyebrow notches (22 s3), chin/collar runs (22 s11, 22 s3 beard) and orange hair (22 s3 right).

**Known limit, not fixed: hair, hat bands or collars drawn in the same near-black as the ink and ending on a light background pass every automatic test.**
- In the profiles, a thick ink line and a black hair band are the same: a 1-2 px darker edge, a plateau at luma 25-40 and a light far side. Their colours are the same within 10 RGB.
- The far-side rule also biases the selection. A plain outline against a mid-dark background (wood, interiors) is rejected. A hat band or hair against sky or a white brim is kept.
- Shots where I saw green scans on hair, hats or a neighbour:
  - 24 s1: right-hand hair crescent (shaded half 10 px vs lit half 4 px);
  - 25 s8: black hair top-left;
  - 23 s15: top hat band under the white brim;
  - 22 s6: upper-right hair, a minority of its scans;
  - 22 s10: right side is the general's outline merged with the neighbour's outline [uncertain];
  - 21 s9: upper-left dark car interior [uncertain].

### Status over all 95 shots
| status | n |
|---|---|
| ok (at least 8 clean and jitter-stable) | 34 |
| unstable | 4 (21 s5, 21 s10, 22 s2, 23 s4) |
| unreadable | 33 |
| no box in the record (strict: unreadable crowd/back of head) | 3 (22 s17, 24 s8, 24 s10) |
| no character | 21 |

Of the 71 heads that had a box, 38 had 8 or more clean scans. 34 of those were stable under the ±8 px box jitter: 4 failed the jitter test, so 34/38 = 89 % were stable. The tracked 25 %/75 % frames rescued 2 shots: 21 s17 (frame 1544) and 24 s9 (frame 919).

### Outline median by video and shot-size bucket (status ok; px at 1080 W)
Bucket by fill width: CU ≥ 35 % W, MS 15-35 %, WS < 15 %. Values are the median over shots of the per-head ring medians.

| video | CU px (ratio/fill) n | MS px (ratio/fill) n | WS px (ratio/fill) n |
|---|---|---|---|
| 21 | 11.5 (2.77 %) n=1 | 14.5 (6.48 %) n=3 | 4.0 (3.03 %) n=5 |
| 22 | – n=0 | 7.0 (2.57 %) n=8 | 4.0 (4.35 %) n=3 |
| 23 | 18.0 (4.46 %) n=1 | 11.5 (4.02 %) n=4 | 7.0 (6.36 %) n=1 |
| 24 | – n=0 | 7.5 (2.86 %) n=3 | 9.5 (7.60 %) n=1 |
| 25 | – n=0 | 10.5 (4.75 %) n=3 | 5.0 (3.29 %) n=1 |
| **all** | **14.8 (3.6 %) n=2** | **11.0 (4.75 %) n=21**, P25-P75 7-14.5 px | **5.0 (4.35 %) n=11**, P25-P75 3.5-6.3 px |

Per-shot MS ratios fall into two groups:
- **Thin:** 1.6-3.3 % of fill (22 s5/s6/s7/s14/s19, 24 s4/s9, 23 s13/s14, 25 s7; 4-12 px).
- **Thick:** 4.8-7.6 % (21 s1/s14/s17, 22 s3/s10/s16, 23 s15/s22, 24 s11, 25 s5/s8; 10.5-22.5 px).

Three of the thick ones are in the contaminated list above (25 s8, 23 s15, 22 s10). Without 24 s1, 25 s8 and 23 s15, the MS median is 10.5 px = 3.25 % (n=19) and the WS median is 4.5 px (n=10).

### Lit/shaded asymmetry
I compared the lit and shaded halves for 24 heads that have at least 3 clean scans in each half. The shaded half is thicker by more than 1 px in 15 heads, the lit half in 7, and 2 are within 1 px. The median of shaded minus lit is +2.5 px. The direction is mostly "thicker on the shaded side", but this is not a clean finding. Several of the largest differences come from the contaminated half: 24 s1 (shaded = hair), 22 s6 (lit = hair), 25 s13. **Statement: a weak tendency, not established [uncertain].**

### Comparison with the master guide v1.0 and the strict 3-scan values
- **Guide "6-10 px in MS = 2-2.5 % of head width":**
  - Pixels: the MS median of 11 px (10.5 px after removing the 3 seen-contaminated shots) is at or slightly above the top of 6-10. The thin group (4-12 px, 1.6-3.3 %) matches the guide's 2-2.5 % well.
  - Ratio: the overall MS ratio of 4.75 % is about twice the guide's. It is pulled up by the thick group, and part of the thick group is hair or hat contamination.
- **Guide "14-22 px in CU":** n=2 (11.5 and 18 px). The heads are consistent with the lower half of the range, but n is too small to confirm it.
- **Guide "3-4 px in wides":** the WS median is 5 px (4.5 px without 24 s1), with P25-P75 3.5-6.3 px. Close; the ring reads about 1 px thicker.
- **Strict 3-scan values,** where both are numeric (12 heads):
  - Within 2 px: 7 heads (21 s4, s16; 22 s1, s14; 23 s6, s14; and 23 s13 at -2.5).
  - Over 2 px: 5 heads.
    - 22 s6: ring 7 vs strict 12.5. The strict right scan, 18 px, sits where the ring debug image shows hair [uncertain].
    - 22 s7: 4 vs 9. The strict left scan, 13 px, sits on the dark band left of the face, probably hair [uncertain].
    - 24 s4: 5 vs 10.5. The strict right scan was 17 px.
    - 24 s1: 9.5 vs 6. The ring includes the hair crescent the verifier disputed.
    - 21 s20: 11.5 vs 9.
  - In at least 2 of the 5 large differences (22 s6, s7), a single strict scan probably landed on hair [uncertain]. With 72 scans and a median, a single hair scan no longer moves the value, which was the aim. In 24 s1 the ring itself is contaminated by the hair crescent.
  - The ring turns 22 strict "unreadable" heads into numbers. 34 strict-unreadable heads stay unreadable (32) or unstable (2). Of the 15 strict numeric heads, 12 are ok, 2 unstable (21 s5, 23 s4) and 1 unreadable (23 s2).

### What can and cannot be said
- **Can:**
  - The automatic ring is reproducible. It takes no manual exclusions, and 34 of 38 heads that reached 8 clean scans pass the ±8 px box-jitter test (median change ≤ 1 px), so two agents with roughly the same box get the same number.
  - Outline width grows with head size in absolute px: WS about 5, MS about 10-11, CU about 12-18.
  - Typical plain outlines in MS are about 2-3.5 % of the fill width.
  - The "3-17 px around one head" spread that earlier agents saw is real in the ring data: IQRs of 3-12 px within single heads. Most of the large values come from hair, hat or collar bands, not from the ink stroke changing.
- **Cannot:**
  - A clean, contamination-free single outline width per bucket. The automatic tests cannot separate near-black hair or hat bands from a thick ink line, so the thick group (5-7.6 % of fill) is partly not outline.
  - Confirm the CU range (n=2).
  - Claim a lit/shaded rule.
  - Read 33 of 71 boxed heads automatically: they stay unreadable under these criteria (4 more are unstable).
- **For the spec, the safest wording:** "plain ink outline about 2-3.5 % of head fill width (MS 6-11 px, WS 3-6 px, CU ~12-18 px, n small); hair and headwear are drawn as near-black masses touching the outline and visually read as a thicker outline on that side" [uncertain on the CU number].

---

## 2. Dissolve lengths, automatic re-fit

### Method
- **Which joins:** every join whose type contains "dissolve" with len_f > 3. That is 21: 10, 22: 18, 23: 3, 24: 3, 25: 4. Wipes and push-throughs are not included.
- **Reference frames:** A = recorded start - 3 and B = recorded end + 3. The window is A-6 to B+6, clipped at the neighbouring joins.
- **Motion:** ECC homography on gray 270x480 frames with the caption band masked. The A->t warps are chained outward from A and the B->t warps from B. The warps are applied to the 540x960 colour frames.
- **Weight:** w per frame by least squares on the central 60 % region minus the caption band, robust (drop the worst 20 % of pixels, 5 iterations).
- **Dissolve:** the run of 0.03 < w < 0.97 that overlaps the record.
- **Low confidence when any of these holds:**
  - the run is not monotonic;
  - the median residual is more than 0.5 x the median contrast;
  - the run touches the window edge;
  - A or B is clipped;
  - another run reaching 0.1-0.9 is in the window;
  - the 3 frames before A (or after B) have |w| (or |w-1|) > 0.05, so the reference frame is not clean.

### Medians of dissolve length (frames)
| video | n | record median | auto median | auto median (flag ok only) | low-flag joins |
|---|---|---|---|---|---|
| 21 | 10 | 8.0 | 8.5 | 8.5 (n=8) | #7 (480, A not clean: diagonal wipe edge), #15 (1399, B not clean: exposure settling) |
| 22 | 18 | 7.0 | 7.0 | 7.0 (n=17) | #18 (1961, fireball: not monotonic) |
| 23 | 3 | 6.0 | 8.0 | 7.5 (n=2) | #11 (1005, B not clean) |
| 24 | 3 | 6.0 | 6.0 | 6.0 (n=3) | – |
| 25 | 4 | 6.5 | 7.0 | 7.0 (n=3) | #12 (1736, white-out flash before the dissolve) |

36 of 38 dissolves agree with the record within ±2 frames on both start and length. That includes 22 #9 (1210), which was disputed in verification2: auto 1210 len 8, record 1210 len 9, verifier 6. The fit there shows an eased S-curve: w = 0.05 at 1210, 0.09 at 1211, 0.18 at 1212, then up to 0.89 at 1216, 0.97 at 1217 and 0.99 at 1218. With the 0.03/0.97 thresholds the length is 8. The verifier's 6 counted only the visible middle. The motion-compensated fit removes the pollution at the ends; the remaining disagreement is the threshold on the eased tails, not the camera motion.

### Joins where auto and record differ by more than 2 frames
1. **22_i4hYq1oSXTg join #17**, smoke lattice:
   - Record: 1908 len 8 (1908-1915). Auto: 1907 len 11 (1907-1917). Residual 12.2, flag ok.
   - Strip: `22_i4hYq1oSXTg/ring_evidence/blend_22_join17_f1908.jpg`.
   - w series: 1906 0.02, **1907 0.06**, 1908 0.12, 1909 0.19, ..., 1915 0.83, **1916 0.90, 1917 0.97**, 1918 1.00.
   - My look at the strip: 1907 is hard to tell from 1906; 1916 still shows a faint blue sky in the upper half; 1917 is nearly B. Visible blend is about 1908-1916 (9 f).
   - Verdict: the record start is right. The true length under the strict 0.03-0.97 definition is the auto 11, because this dissolve is strongly eased and the tails are invisible to the eye. By eye it is 9. The record's 8 is one frame short of the visible blend [uncertain].
2. **23_TRUkQ1wbV2E join #11**, gold on blade to pebble wall:
   - Record: 1005 len 5 (1005-1009). Auto: 1004 len 8 (1004-1011). Residual 4.3, flag **low** (B not clean: w continues 1.05 to 1.08 after B = 1012, so the pebble wall keeps zooming or brightening).
   - Strip: `23_TRUkQ1wbV2E/ring_evidence/blend_23_join11_f1005.jpg`.
   - w series: **1004 0.05**, 1005 0.15, 1006 0.24, 1007 0.38, 1008 0.51, 1009 0.66, **1010 0.80, 1011 0.90**, 1012 1.00.
   - My look: 1004 is a barely darker 1003; the pebble texture is clearly there from 1005. The tunnel/lamp ghost is still faint at 1009 and 1010 and gone by 1011.
   - Verdict: the record start (1005) is right. The end is about 1010, so the length is about 6, between record (5) and auto (8). The auto length is inflated because B is not a clean end frame [uncertain].

The 4 other low-flag joins (21 #7, 21 #15, 22 #18, 25 #12) agree with the record within ±2 frames. Their flags are listed in the table for review.

### Statement
- The automatic, motion-compensated fit reproduces the record within the ±2 frame tolerance on 36 of 38 dissolves.
- The per-video median dissolve length moves by at most 1 frame for 21, 22, 24 and 25. Video 23, with only 3 dissolves, moves from 6 to 7.5-8 because of one join with an unclean end frame.
- Most dissolves are eased (S-shaped w), so a 0.03/0.97 threshold gives 1-2 frames more than a by-eye count. The spec should state the threshold together with the length.
