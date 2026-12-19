# Assets track: derivation rules, fixed BEFORE any real-video measurement (2026-11-20 ~19:25 UTC)

Applies definitions v4 s6 and v3 s8 (tolerances are theirs, not changed here). This file only fixes HOW each field is derived
from a track, so that results cannot steer the method. Amendments are appended at the bottom with time and reason.

Frames: /root/work/<id>/f/ (540x960); all px values are reported at 1080 W (x2). Frame n = (n-1)/30 s. Item list = merged.json 'assets'
(first measurer), search window = blind_items_for_B.json window, clipped to the shot that contains the key frame
(shot list = joins.verified.csv; a dissolve belongs to both shots).

Seeding: one box per asset, placed by eye (assets agent) on a 4-panel seed sheet of the window (frames at 10/37/63/90 % of the window,
plus the camera-compensated change map of the window), at one key frame. Same box for both methods. The seed is the only shared input.

Method A (appearance tracking): Shi-Tomasi features inside the box, pyramidal LK f->f+1 (and backward from the key frame),
RANSAC similarity (estimateAffinePartial2D) -> object transform per frame pair; < 6 features: NCC template match of the box patch
(translation only). Camera = camA.csv transform (about frame centre). Relative motion per frame = object transform composed with the
inverse camera transform at the object centre: dp (px), dln s, dtheta (deg). Lost = NCC < 0.35 or box centre leaves the frame.
Method B (change-based): frame f-1 warped by camB.csv onto frame f, |diff| > 18 grey levels, opened 3x3; connected components
inside the search region (box dilated by 1x its size around the previous centroid); the component set nearest the previous centroid
is the object; centroid, area, orientation (second moments). Rotation by Fourier-Mellin (log-polar phase correlation of the
magnitude spectra of the patch around the centroid). B uses no code path of A except the shared field derivation below.

Per-frame motion m(f) = sqrt(|dp|^2 + (r dln s)^2 + (r dtheta_rad)^2), r = half the box diagonal (px). Corner displacement D(f,g) = max
displacement of the 4 box corners between the accumulated poses at f and g.
- start_f: rest pose = pose at the first tracked frame f0. start_f = first f with D(f, f0) > 2 px (1080 W) that is followed by
  continued motion (D grows over the next 2 frames). If m(f0+1) is already > 2 px (moving at the first frame), start_f = f0.
- end_f: final pose = pose at the last tracked frame fL. end_f = first f such that D(g, fL) <= 2 px for every g >= f.
  If the track is lost or the shot ends while moving, end_f = last tracked frame.
- Appearance-only items (total path < 4 px and |ln s| < 0.03 and |rot| < 3 deg over the span): start/end from the appearance
  residual a(f) = mean |patch(f) - patch(f-1)| inside the tracked box (A) / changed-pixel count (B): active when > 3x the median of the
  quietest 30 % of the window; start = first active frame, end = last active frame + 1.
- travel distance = |p(end) - p(start)| in px at 1080 W (camera-relative); path = sum m.
- easing: normalised cumulative path u(t) over [start_f, end_f], least-squares against linear, ease-in (u^2.2), ease-out (1-(1-u)^2.2),
  ease-in-out (cosine); smallest RMS wins. travel_f = end_f - start_f <= 4 -> "snap" (v4 s1). Appearance-only items -> "n/a".
- overshoot: projection q(t) of the corner-0 displacement on the start->end direction exceeds q(end) by > max(2 % of travel, 3 px)
  and then comes back; for scale-dominant items the same on ln s.
- bounce count: y(t) (down +), smoothed with a 3-frame median; count of down->up reversals followed by a rise >= max(4 px, 5 % of the
  drop) and a new descent or rest.
- rotation rate: mean |dtheta| over the active frames (deg/f), reported only if total |rotation| >= 15 deg; else null.
- loop period: autocorrelation of the camera-compensated box patch signal (16x16 grey vector) and of y(t)-detrended; first peak at
  lag 2..min(60, N/2) with normalised correlation >= 0.5 that repeats at 2x lag (+-1); else null.
- fall acceleration: if net downward travel >= 5 % of the frame height over >= 5 frames: y = y0 + v0 t + g t^2 / 2 fitted (t in s,
  y in frame heights); g reported when R^2 >= 0.98 and g > 0. Measurers' fall_samples are fitted by the same code.
- on twos: active frames with m(f) < 0.3 x median active m count as holds; on_twos if holds >= 35 % of active frames.
- motion blur: at the frame of peak screen speed, 1080 frame patch of the object; edge-width anisotropy = mean |grad| across the motion
  direction / mean |grad| along it, divided by the same ratio at the slowest tracked frame. Threshold fixed on the known-answer set
  (midpoint between the blur and no-blur clips) BEFORE real use, and printed.
- class (v3 closed list, derived, decision order): bounces >= 1 -> bounce; fall g passes -> fall; |total rot| >= 90 deg monotonic ->
  roll if travel >= arc/2 else rigid rotate; rot oscillates (>= 2 sign changes, amplitude >= 5 deg) -> swing; loop found -> float/bob if
  vertical translation dominates else loop cycle; |ln s| >= 0.3 dominates and travel_f <= 15 -> scale pop; appearance-only or
  >= 5 changed blobs (B) -> particle burst if travel_f <= 30 else stream/flow; else drive/ride if travel_f >= 30 and travel >= 20 % W
  else rigid translate.
Agreement: v4 s6 tolerances and v3 s8 tolerances, both printed; a field one side cannot give counts as a disagreement (v4) and is
listed one-sided as in motion_agree.py (v3 accounting).

## Amendment 1 (2026-11-20 ~19:35 UTC, before ANY measurement, known-answer or real): method B principle
Method B is changed from 'blob centroid of the difference image' to DENSE FLOW (still a different principle from A's sparse features):
Farneback flow on the search region (box + 1 box size margin) at 540x960, minus the camB.csv camera flow; object pixels = seed mask
(box at the key frame, then carried by B's own motion) with |relative flow| > 0.5 px (540) OR inside the shrunk box; dp = median relative flow
of object pixels, dln s and dtheta from a least-squares similarity fit of the relative flow of object pixels. Reason: a difference-image
centroid lags half a step and splits for objects that move less than their own size per frame; that is a known bias, not a measurement.
B's appearance channel (appearance-only items) = number of pixels with |frame f - camB-warped frame f-1| > 18 in the box.

## Amendment 2 (2026-11-20, during the known-answer runs, BEFORE any real-video result was looked at)
Known-answer run 1 (46 synthetic clips: 23 scenarios x static / moving camera; x264 4500k after gblur 0.7 + unsharp 0.8) failed
(A 80.3 %, B 59.8 % of v3 fields vs truth; files assets/known/known_score_run1.json). Changes, all driven by synthetic failures only:
- Truth is computed BY DEFINITION from the true sprite poses (asset_truth_def.py): e.g. a sine bob's cumulative path is 'linear'
  under the template fit, and a rotating box corner 'overshoots' by the corner-projection rule. Scenario labels kept for reference.
- A: LK seeded with the previous step's velocity (fast objects); rotation refined by rotated-template NCC search (-45..45 deg,
  free +-10 px translation) because LK under-reads spins (aperture problem); NCC fallback search centred on the prediction.
- B (method B1, dense Farneback flow) FAILED the known answers (drift at rest, background capture; start_f 30 %); replaced by B2:
  THREE-FRAME DIFFERENCE blob (object at f = differs from camera-warped f-1 AND f+1, nearest distinct neighbour within 2 frames for
  on-twos holds), centroid track, rotation from circular cross-correlation of gradient-direction histograms (a Fourier-Mellin
  variant was tried and fails on round outlines).
- Bounce count: raw y (a 3-frame median removed 1-frame contacts); a bounce = contact near the floor followed by a rebound <= 0.8 of
  the drop.
- Blur: edge anisotropy uses the 95th percentile of directional gradients (the object's edges) instead of the mean (texture).
  Threshold set from known run 2 blur ratios before real scoring.

## Amendment 3 (2026-11-20, after known run 2, BEFORE any real-video result was compared to anything)
Known run 2: A 84.0 % / B 82.7 % (v3 fields), 78.2 % / 77.2 % (v4). Failures: end_f late under a moving camera (slow drift of the
camera compensation keeps the 2 px position rule open), travel measured from the first moved frame, spurious small rotations.
- start_f / end_f: motion = a 4-frame local displacement D(i, i-4) above thr = max(3 px, 6 x noise), noise = median per-frame motion
  of the quietest 30 % of frames; start = first frame that actually moved (stepping forward over frames with motion <= max(2 x noise,
  0.5 px)), end = last frame that actually moved (stepping back likewise). A track moving at its first frame starts there.
- travel = |position at end - rest position before start|.
- rotation rate = |net rotation| / rotating frames, reported only when |net| >= 15 deg and |net| / sum|dtheta| >= 0.5 (one direction).
- fall g reported only when g >= 0.5 frame heights/s^2 and R^2 >= 0.98.
- blur threshold fixed at anisotropy ratio 1.85 from known run 3 (no-blur max 1.78; blur 1.93, 2.75; two blurred moving-camera
  clips read 0.33 / 0.49 and are missed: the blur test is NOT reliable under a moving camera).
Known run 3 (final tools, 46 clips): A 343/382 = 89.8 % (v3), 253/288 = 87.8 % (v4); B 318/380 = 83.7 % (v3), 230/285 = 80.7 % (v4).
No field reaches 99 % on known answers; per-field known accuracy is carried into the report and weak fields are flagged.

## Amendment M2 (POST-HOC), 2026-11-20T20:47:50Z
Added AFTER seeing the v3/v4 results, at the orchestrator's request. Status: guidance with stated windows only, never rule.
No earlier number, tolerance or derivation changed. Tool: _tools/asset_m2.py. Outputs: results.json key "M2" and guidance_M2.json.
1. **Tolerance curves:** start_f and end_f agreement at ±1, 2, 3, 4, 6, 8 and 12 f. Pairs: M1-M2, A-C, A-M1, A-M2, C-M1, C-M2, plus the core-window pairs. Denominator: all 414 items, with a missing value counted as a disagreement. Each pair reports the smallest tolerance that reaches 75 %.
2. **Core window:** the first to last frame whose 3-frame-mean track speed is at least 25 % of the track's peak speed. Speed is the same combined per-frame motion that derive() uses. C stores no log-scale, so the scale term is omitted for C. Appearance-mode C tracks keep the derive window.
3. **Easing:** whole-motion easing from derive, and core-window easing fitted with the same templates. The per-class mix counts only items where A and C agree.
4. **Per-class guidance:** fall g uses a RELAXED post-hoc threshold of R² ≥ 0.9 for all sources (the preregistered threshold is 0.98).
