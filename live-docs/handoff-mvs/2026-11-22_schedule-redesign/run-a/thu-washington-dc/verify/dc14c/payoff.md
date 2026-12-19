# dc14c verifier: PAYOFF and POSTER (+ hook, black share, flicker)

Video: /root/dc/out/dc14c/dc14c_2k.mp4, sha256 2223b442...52ef1e (checked), 1440x2560, 2087 f, container duration 69.5667 s (video), audio 69.566 s.
Method: every frame decoded (360x640 area-scaled for whole-video scans; full 2K for 0-89 and 1960-2086). Poster: the projected quad (posterquad.json, corners bottom-left, bottom-right, top-right, top-left as post_dc.truepost uses them) was un-warped from each finished frame to 600x900 and compared with the shop file /mnt/.../posters/0443_washington-dc.png (4096x6144) resized to 600x900 (4 px inset). Luma = Rec.709 on 0-1. Scratch files: /tmp/claude-0/-home-user/877f8fa9-7000-5716-b5f5-ac1a726c6b02/scratchpad/ (crops.png, cmp2086.png, end1/end2.png, lampcorner.png, violet.png, postrows.json).

## Findings

- **Poster in the payoff scene.** S21 (1974-2086) is the dinner-room set: the table and family at 1974-1990, then the camera pans right along the wall and pushes in on the framed poster hanging on the wall (frames 2006-2086). It is an in-world object in the final scene. Nothing says "on your wall": the captions for 1984-2070 read "All because one woman would not stop writing." and there is no end card.
- **Whole poster.** The quad is fully inside the frame from **2032 to 2086** (55 f = 1.83 s). At 2086 the quad spans x 304-1138 and y 433-1687. The tan border and "U S A" at the bottom show whole at 2032, 2044, 2054 and 2086 (crops.png). Occlusion: the largest 15x22-block mean difference inside the quad is 12.2-17.2 RGB levels, which is no block-shaped intrusion. The caption ("writing.", box top about y 1760) sits below the quad bottom (1647-1687).
- **Not cropped or zoomed.** The full file is projected, with no crop-zoom. The final quad width is 831 px, 58 % of the frame width.
- **Colour against the shop file** (frames 2032-2086). Mean |RGB| difference is 7.6-9.3 levels, mean dE76 4.8-5.6 (p95 12-14). There is a uniform darkening bias of R -6.4, G -6.7, B -5.1 at 2086. The cause is the paste gain k=0.96 in truepost plus the S21 vignette laid on after the paste. Greyscale SSIM is 0.911-0.928 (rule 200 asks >= 0.90) and the correlation 0.990-0.993. Clipping at 250+ is 0.00 %. /root/dc/poster_2k.png matches the shop file (mean |RGB| 0.37).
- **Sharpness** (Laplacian variance). Against the shop file resampled to the projected size, the ratio is 0.99-1.35, which is full sharpness for the resolution. Against the full-res file it is 0.60-0.79, as expected from 4096 px shown at 831 px.
- **Camera landing.** The quad centre moves 1.1-1.7 % W/f until 2046, then 0.57 at 2050 and 0.057 at 2054, so the pan lands at 2054. It then eases a push until about 2078, with an 8 f still at the end (2079-2086). The payoff word "writing." has its caption at frame 2053. Its VO onset in the video is 68.46 s (ASR word time 68.36 plus the 0.102 s mix delay I measured by cross-correlating the mp4 audio with vo_trim.wav), which is frame 2054. Its energy onset is 68.54 s. So the camera lands on the payoff word.
- **End time.** The video ends at 69.567 s. That is 1.107 s after the ASR onset of "writing" in the video and 1.03 s after its energy onset, inside rule 178's 1.2 s. The literal 69.56 s figure in VO_PACE ignores the 0.1 s mix delay. The container is 0.007 s (0.2 f) past that literal number. The last frame starts at 69.533 s.
- **Ending brightness.** p98 is measured per frame at full res, over the whole frame. From 1974 to 2034 it is 0.893-0.949. It falls to 0.863 at 2040, 0.844 at 2046 and 0.840 at 2052, then 0.832-0.841 over the last second (2057-2086). **46 of the 57 payoff frames (2030-2086) are under 0.86, and 18 are under 0.84.** Outside the poster quad the minimum is 0.840. The post's own hifloor (target 0.88) is undone because the payoff blend (PAYP, from 2030) and the vignette come after it.
- **No black flash.** On the ending, mean luma stays 0.493-0.592, the largest frame-to-frame mean jump is 0.008, and near-black share peaks at 0.60 %. Across the whole video the lowest frame mean is 0.275 (frame 1300) and no frame has a mean under 0.1.
- **Poster brightness (rule 320 [G]).** Poster mean luma is 0.432 against 0.539 for the rest of the frame at 2086, and 0.426-0.434 against 0.519-0.540 over 2032-2086. The poster is darker than the room.
- **Lamp and frame.** The desk lamp's chimney sits in front of the poster frame's bottom-left corner (outer moulding and mat) at 2054-2086 (lampcorner.png). The printed poster and its border are not covered.
- **Hook (frames 0-89).** Sarah's face is on screen from frame 0, centred, at a readable size (start.png). Her caption "One" is on from f0. The first VO word starts at 0.10 s (word file 0.0 plus 0.102 s delay). There is one dissolve in the first 3 s (S01 to S02, 64-70). Near-black share is at most 0.30 % (flat areas 0.00 %), and there are no luma jumps.
- **Black share** (rule 317: <= 3 % under luma 0.07 outside ink and intended shadow), whole video. On raw pixels 98 frames exceed 3 %, with the maximum 9.97 % at 1288. After a 5 px opening at 360 width, which removes the ink lines, 69 frames exceed 3 %: one run, 1240-1308 (S11 tail, S12, S13 head), maximum 6.21 % at 1294. At 1294 the dark areas are the shadow under the desk front, the vignette corners (1596 of 14302 px) and the pigeonhole interiors (blkmask1294.png). It reads as a lamplit night room, not a flat band, but it is over the 3 % number. Every other shot is at or under 1 % flat (S18 1.00 %, S19 1.69 %).
- **Flicker** (non-cut frame-to-frame jumps in mean luma). There are no one-frame flashes (no A-B-A pattern over 0.01) and no MAD spikes. The two largest steps were checked by eye:
  - 1230 (-0.088): the S11 window switches from day to night in a single frame (j1230.png). It is an intended time-jump relight with the camera continuous. Rick does 1-frame relights (guide, #10 f369), so it is not a defect, but it is noted.
  - 1600-1606 (+0.047, -0.077, -0.058 in 2-frame steps): the envelope prop animates on twos as it rises (j1600.png). It is not a flicker.
- **Violet ink on the payoff (not my slice, but on screen in it).** The line ink in S21 measures dark violet, not plum. On the wainscot line at 2086 (x 900, y 1902-1908) it is RGB (51-55, 9-14, 64-79), a hue of about 277°. The median over all violet-hue pixels is (52, 12, 67) at 2086 and (39, 20, 49), about 279°, at 1990, where it includes the character outline. Plum #321c2a sits at about 322°. Violet-hue pixels (H 250-300°, S > 0.24) cover 0.64-1.82 % of each frame from 1990 to 2086 (violet.png). This contradicts the builder's "0 violet pixels except the S20 shirt". Likely cause: from 2030 the payoff blend in post_dc.py builds `q=apply(raw,PAYP)` from the raw frame without `vcap`, but the violet also shows at 1990-2025, so vcap does not fully cover S21.

## Owner must-haves (my measurements)
- **(1) Scene time.** VO: 237 words, last word ends 68.68 s, so 3.45 w/s from vo_trim.wav.words.json. Shots (dissolve midpoints): 21 shots, median 2.93 s, 19 % under 2 s, 24 % over 4 s. Dissolves: all 16 are 7 f. Camera moving (Farneback median flow > 0.05 % W/f, 360 px proxy): 97.2 % of frames, longest still run 10 f (412). All inside the bands.
- **(2) Music.** Integrated loudness -14.0 LUFS and LRA 2.7 LU (ebur128 on the mp4). I could not separate the bed from the VO: a least-squares fit of vo_trim into mix.wav gave alpha -0.18 with 98 % residual, so the mix VO is not a linear copy of vo_trim. The bed gap, std and payoff rise are **unverified here**.
- **(3) Ink.** It is violet in S21 (above). I did not re-run the bodies or arms.

## Other defects
1. p98 below the ending floor over 2040-2086, at 0.832 minimum (above).
2. The poster is darker than the room, 0.432 against 0.539 (rule 320 [G]).
3. The lamp chimney covers the poster frame's bottom-left corner at 2054-2086 (rule 63 spirit; the print is untouched).
4. Violet line ink in S21, 1990-2086 (hue about 277-279°).
5. Near-black share over 3 % at 1240-1308 (S11-S13), maximum 6.2 % flat and 10.0 % raw.
6. Note, not a defect: the shop poster shows the Lincoln Memorial statue from behind. It is the real shop file, so it is not a character likeness.

## Table

| ID | Result | Evidence |
|---|---|---|
| P1 Poster inside the payoff scene, no "on your wall" | PASS | Framed on the S21 dining-room wall (2006-2086); captions 1984-2070 = last line; no end card |
| P2 Whole poster, border + bottom text | PASS | Quad inside the frame 2032-2086 (x 304-1138, y 433-1687 at 2086); border and "U S A" visible (crops 2032/2044/2054/2086); block diff max 17.2 |
| P3 Not cropped or zoomed in | PASS | Full file projected; width 831 px = 58 % W at the end |
| P4 Colours true to the shop file | FAIL (minor) | SSIM 0.911-0.928, corr 0.990-0.993, 0 % clipped (rule 200 met); but uniform darkening R -6.4 / G -6.7 / B -5.1, mean dE76 4.8-5.6 (k=0.96 paste + vignette after paste) |
| P5 Sharpness | PASS | Laplacian variance ratio 0.99-1.35 against the file at the projected size; 0.60-0.79 against the full-res file (resolution limit) |
| P6 Held long enough to read | PASS | Whole 2032-2086 = 55 f (1.83 s); settled from 2054 = 33 f (1.1 s), >= 1.0 s (rule 78) |
| P7 Payoff line lands on the poster | PASS | Last line from 1984; poster whole from 2032; pan lands at 2054 (centre speed 0.057 % W/f) = "writing." onset (caption 2053, VO 68.46 s ≈ f2054) |
| P8 Ends by 69.56 s / <= 1.2 s after the payoff word | PASS | End 69.567 s; 1.107 s after the measured video onset of "writing" (68.46 s incl. 0.102 s mix delay); 0.2 f past the literal 69.56, which ignores the delay |
| P9 Ending p98 >= 0.86 | **FAIL (CRITICAL)** | p98 0.832-0.841 over 2057-2086; 46 of 57 frames in 2030-2086 under 0.86, 18 under 0.84 (rule 292's floor); outside the quad min 0.840 |
| P10 No black flash on the ending | PASS | Mean luma 0.493-0.592, max frame jump 0.008, near-black max 0.60 % |
| P11 Poster brightest at the end (rule 320 [G]) | FAIL (minor) | Poster 0.432 vs rest 0.539 at 2086 (0.426-0.434 vs 0.519-0.540 over 2032-2086) |
| P12 Poster frame unobstructed | FAIL (minor) | Lamp chimney in front of the frame's bottom-left corner at 2054-2086; print and border clear |
| H1 Hook frame (first 3 s) | PASS | Face from f0, caption from f0, first VO word at 0.10 s; one dissolve at 64-70; black <= 0.30 %, no jumps |
| B1 Black share, whole video (<= 3 %) | FAIL (minor) | 69 frames (1240-1308) over 3 % flat, max 6.21 % at 1294 (raw max 9.97 % at 1288); mostly desk shadow, vignette and pigeonholes in a lamplit night room; all other shots <= 1.7 % |
| F1 Flicker / non-cut luma jumps | PASS | No 1-frame flashes, no MAD spikes; 1230 = intended day-to-night relight (1 f); 1600-1606 = envelope animated on twos |
| OM1 Scene time | PASS | 3.45 w/s; median shot 2.93 s; 19 % < 2 s; 24 % > 4 s; dissolves 7 f; camera moving 97.2 % (flow proxy), longest still 10 f |
| OM2 Music bed | UNVERIFIED (not counted) | -14.0 LUFS, LRA 2.7 measured; bed-vs-VO gap, std and payoff rise not separable here (VO fit failed) |
| OM3 Sets and bodies: ink not violet | **FAIL (CRITICAL)** | S21 ink RGB (51-55, 9-14, 64-79), hue about 277° (plum #321c2a about 322°); violet-hue pixels 0.64-1.82 % per frame from 1990 to 2086; bodies and arms not re-measured in this slice |

**Count: 17 scored rows — 11 PASS, 6 FAIL (2 CRITICAL: P9 ending p98, OM3 violet ink; 4 minor: P4, P11, P12, B1). 1 row unverified (OM2).**
