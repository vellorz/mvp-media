# Verification 21_e9NoHjAXYIY

Sampled shots (seed 20261119+20): 1, 9. Frame n = time (n-1)/30 s.

Definitions: outline width = consecutive px with luma below midpoint of head-fill luma and darkest outline luma, median of 3 scans on full-res frame. Camera move = continuous camera motion above a slow drift; reported as fast eased moves and all moves incl. drifts. Tempo agrees if >=2 of 3 estimates (beat_track, tempo hop256, hop512) are within 2 %.

Summary: counted 52, agree 48 (92.3 %); A [22, 26], B [17, 17], C [9, 9]

| part | shot | field | recorded | remeasured | tol | agree | note |
|---|---|---|---|---|---|---|---|
| A | 1 | end boundary first frame (join 1) | 38 | 37 | +/-2 f | yes | rea-video tiles j1_1/j1_2: t=1.167 interior seat, t=1.200 (frame 37) exterior; /root/work/zoom/verify/j1_2.jpg |
| A | 1 | end boundary blend length f | 0 | 0 | +/-2 f | yes |  |
| A | 1 | end boundary type | hard cut | hard cut | match | yes |  |
| A | 1 | duration f | 37 | 36 | +/-3 f | yes | frames 1-36 vs 1-37 |
| A | 1 | caption cap height px (ascender of h/t, no capital in "the") | 43 | 53 | +/-4 px | NO | Glyph scan on full-res frame 18 and 19 (white>235): h 53 px (y1324-1376), t 53 px, e (x-height) 41 px. Analyst 43 matches neither ascender nor x-height by the same method; likely mask/threshold clipped. Mine believed (see md). |
| A | 1 | caption baseline %H | 71.7 | 71.7 | +/-0.6 | yes | bottom of white fill y=1376/1920 |
| A | 1 | caption words | 1 | 1 | exact | yes |  |
| A | 1 | caption text | the | the | exact | yes |  |
| A | 1 | largest head width %W | 33 | 36.7 | +/-3 pts | NO | Mine = outer silhouette incl. outline (x~92..488, 396 px). Fill-only (inside outline) is ~33 %, i.e. the gap is a definition difference (analyst "white blob"). Counted as disagree under the stated tolerance. |
| A | 1 | head outline width px | 12 | 26 | +/-3 px | NO | Median of 3 scans, luma<120 (midpoint of fill ~230 and darkest ~0): right cheek y=540/580/620 = 22/26/28 px horizontal (slanted edge, slight overcount); chin scans 25-30 px. Analyst value was "by eye" (~12 px). |
| A | 1 | mean luma 0-1 | 0.33 | 0.335 | +/-0.03 | yes | BT.709 on full-res frame 18 |
| A | 1 | camera moves count | None | fast eased 3 (f8-10 kick, f22-24 kick, f33-36 whip); all incl. drifts 5 | +/-1 | n/c | analysis.md gives no count for shot 1 (only "fast push + roll ... ends in sweep f35-44"); not recorded, not counted |
| A | 1 | camera static >45 f | no (2 still frames) | no | match | yes | shot is only 36 f long; continuous LK/RANSAC motion every frame |
| A | 9 | start boundary first blended frame (join 8) | 557 | 556 | +/-2 f | yes | strip j8_3: 18.501 (f556) first faint red overlay, clean by f561 (18.668); /root/work/zoom/verify/j8_3.jpg, j8_4.jpg |
| A | 9 | start blend length f | 6 | 5 | +/-2 f | yes |  |
| A | 9 | start type | dissolve (mood/time) | dissolve with bottom-up red-car wipe-like growth | blended vs hard | yes | both blended |
| A | 9 | end boundary first blended frame (join 9) | 830 | 828 | +/-2 f | yes | strip j9_2/j9_3/j9_4: ghost of character at 27.567 (f828), clean ~27.901 (f838); /root/work/zoom/verify/j9_3.jpg |
| A | 9 | end blend length f | 9 | 10 | +/-2 f | yes |  |
| A | 9 | end type | dissolve | dissolve | blended vs hard | yes |  |
| A | 9 | duration f (join midpoints) | 274.5 | 274.5 | +/-3 f | yes | mine: 557.5 to 832.0; analyst 559.0 to 833.5 |
| A | 9 | caption cap height px (ascender of l) | 53 | 54 | +/-4 px | yes | "little", y1322-1376 |
| A | 9 | caption baseline %H | 71.7 | 71.7 | +/-0.6 | yes |  |
| A | 9 | caption words | 1 | 1 | exact | yes |  |
| A | 9 | caption text | little | little | exact | yes |  |
| A | 9 | largest head width %W | 8 | 8.0 | +/-3 pts | yes | teal-car driver, outer ~86 px |
| A | 9 | head outline width px | None | 3 | +/-3 px | n/c | analyst: "outline too small to read" -> not recorded, not counted |
| A | 9 | mean luma 0-1 | 0.31 | 0.305 | +/-0.03 | yes |  |
| A | 9 | camera moves count | None | fast eased 2 (f590-598 kick ~8 px/f @540w; f628-700 tracking sweep 18-20 px/f easing to a 12-13 px/f cruise to the end); all incl. drifts 4 | +/-1 | n/c | analysis.md gives no count for shot 9 ("tracks backwards ahead of the car for 9.15 s"); not recorded |
| A | 9 | camera static >45 f | yes (191 still frames, cam<0.12 px/f) | no w.r.t. the scene: LK+RANSAC background flow 2-20 px/f at 540 w every frame (min ~1.5 px/f in slow stretches); yes only relative to the car pair, which stays at the same screen position | match | NO | Definition conflict: analyst camera model locks on the cars that travel with the camera; background parallax is continuous. I believe "not static" for a camera-motion metric; the analyst measure is a camera-relative-to-subject metric. |
| B | None | shots n | 20 | 20 | exact | yes |  |
| B | None | ASL s | 3.112 | 3.112 | 0.02 | yes |  |
| B | None | median s | 2.683 | 2.683 | 0.02 | yes |  |
| B | None | min s | 1.133 | 1.133 | 0.02 | yes |  |
| B | None | max s | 9.15 | 9.15 | 0.02 | yes |  |
| B | None | P10 s | 1.518 | 1.518 | 0.02 | yes |  |
| B | None | P90 s | 4.989 | 4.988 | 0.02 | yes |  |
| B | None | shots per min | 19.28 | 19.28 | 0.02 | yes |  |
| B | None | share <1 s | 0.0 | 0.0 | 0.02 | yes |  |
| B | None | share <2 s | 0.2 | 0.2 | 0.02 | yes |  |
| B | None | share >4 s | 0.2 | 0.2 | 0.02 | yes |  |
| B | None | joins per 10 s | 3.05 | 3.05 | 0.02 | yes |  |
| B | None | joins len_f<=3 | 8 | 8 | exact (recorded as fast_or_hard) | yes |  |
| B | None | joins len_f>3 | 11 | 11 | exact (recorded as dissolves) | yes |  |
| B | None | median len of joins >3 f | 8.0 | 8.0 | 0.02 (recorded dissolve_len_median_f) | yes |  |
| B | None | words per s | 3.83 | 3.834 | 0.02 | yes |  |
| B | None | s from last word start to end | 0.873 | 0.873 | 0.02 | yes |  |
| C | None | mix integrated LUFS | -14.1 | -14.1 | 0.5 | yes | ffmpeg ebur128=peak=true |
| C | None | mix LRA LU | 2.2 | 2.2 | 0.5 | yes |  |
| C | None | mix true peak dBTP | -1.9 | -1.9 | 0.5 | yes |  |
| C | None | vocals integrated LUFS | -14.21 | -14.2 | 0.5 | yes |  |
| C | None | music integrated LUFS | -32.18 | -32.1 | 0.5 | yes |  |
| C | None | VO minus music dB (integrated) | 17.97 | 17.9 | 1.0 | yes |  |
| C | None | tempo BPM | 99.4 | beat_track 99.38; feature.tempo hop256 99.38; hop512 99.38 | 2 % (2 of 3 estimates) | yes | all three give the same value (same onset envelope family, not independent) |
| C | None | key | E minor | E minor (r=0.783, chroma_stft + Krumhansl-Schmuckler; next C major 0.51) | exact | yes |  |
| C | None | music 3 s window range dB | 7.75 | 8.63 | 3.0 (different method) | yes | mine: 3 s RMS windows, 1 s hop on music.wav, max-min |

## Disagreements and evidence

1. Shot 1 caption cap height (43 vs 53 px). Evidence: glyph scan of /root/work/zoom/verify/21_e9NoHjAXYIY_18.png and _19.png: h and t columns 53 px tall (y1323-1376), e 41 px. The analyst figure 43 fits neither; same method gives 53-54 for "little" in shot 9 which the analyst also recorded as 53. I believe mine (the analyst mask probably clipped the ascender tops).
2. Shot 1 head width (33 vs 36.7 %W). Evidence: /root/work/zoom/verify/21_e9NoHjAXYIY_18.png, outer silhouette x~92-488. Fill-only is ~33 %, matching the analyst. Definition difference (silhouette incl. outline vs fill blob); neither is wrong, but the outer silhouette is what a viewer sees; the guide band (MS 30-39 %) holds either way.
3. Shot 1 outline width (12 vs 26 px). Evidence: luma scans on /root/work/zoom/verify/21_e9NoHjAXYIY_18.png right cheek rows 540/580/620: dark run (luma 0-31) 22/26/28 px; chin 25-30 px. Analyst "~12 px by eye" is not a scan. I believe mine (about 2x the analyst figure; outline is ~7 % of head width, ~26 px) though horizontal scans on a slanted edge overcount slightly (perpendicular ~22-24 px). Also affects analysis.md 5.4 outline-vs-head ratios for f19.
4. Shot 9 camera static >45 f (analyst yes via 191 still frames; mine no). Evidence: LK+RANSAC on f560-828 (min per-frame translation about 1.5 px at 540 w, 12-20 px/f during the tracking move); the analyst camera model locks on the cars that move with the camera. Definition conflict; for "is the picture ever still" the background parallax says no.

Not counted: camera-move counts for both shots (analysis.md records no count) and shot 9 outline (not readable per analyst).

Strips: /root/work/zoom/verify/j1_1.jpg j1_2.jpg (join 1), j8_3.jpg j8_4.jpg (join 8), j9_2.jpg j9_3.jpg j9_4.jpg (join 9). Scripts: /root/work/zoom/verify/b.py mk.py. Blend-fit weights for join 8 (my own projection on f552/f572): .05 .05 .16 .31 .51 .70 .82 .91 .93 (f556-564), join 9: .26 .31 .38 .45 .53 .61 .68 .75 .81 .85 .88 (f829-839).