# Measuring definitions v3 (written 2026-11-20 01:00 UTC, BEFORE any v3 measurement)

Run: "Clone Rick's style from three more videos" (owner brief 2026-11-20 00:52 UTC). Videos: #03 7xS87iActkU (1955 f), #12 0m6G8pDtzNs (1815 f), #04 Mz72MuPgnGY (1937 f). All 1080x1920, 30 fps, frame n = time (n-1)/30 s.

Owner standard (unchanged from v2): a measured field becomes a rule only at >= 99 % agreement between two independent measurements; otherwise it is tagged [uncertain] and no rule is written. Definitions and tolerances are fixed here and not changed after results are seen (amendments are appended with time and reason). Definitions v2 (2026-11-19) stay in force for every field they cover (shot boundaries, dissolve length, pacing, loudness, captions, head fill width, outline, tempo, key). This file adds the fields that are new in v3.

H = head fill width of the character being measured, in px at 1080 px frame width, at the frame of the measure.

## 1. Action event (character motion)
- Item: one change of body pose by one character, identified by (video, shot, character label, action class). Action classes (closed list): walk, run, sneak, stumble, turn, push, pull, carry, hold, lift, drop, throw, catch, point, wave, sit, stand-up, fall, recoil, react (body), talk-gesture, emote (arms), nod/shake, jump, climb, ride, strike/hit, reach/grab, write/draw, other (named).
- start_f = first frame on which any limb or the torso differs visibly from the held pose before it. end_f = first frame of the next held pose (nothing of the body moves for at least 3 frames after it), or the last frame the character is visible.
- Phases, in frames (0 allowed): anticipation (motion against the main direction, or a wind-up, before the main travel), travel (main displacement), overshoot (past the final pose), settle (return from overshoot to the final pose). total = end_f - start_f.
- motion_type (closed list): "snap" (pose replaced in 1 to 3 f with at most one in-between), "tween" (a rigid part rotates or slides smoothly over 4+ f, the drawing of the part does not change), "cycle" (repeating loop of drawn poses), "redraw" (successive different drawings, frame by frame), "none".
- Tolerances for agreement: start_f and end_f within +/-1 f when total <= 10 f, within +/-2 f otherwise; each phase length within +/-1 f; class and motion_type identical.

## 2. Locomotion cycle
- step = from one foot contact to the next contact of the other foot. cadence_f = frames per step, averaged over all full steps seen (>= 2). poses_per_step = number of distinct leg drawings per step. stride = horizontal travel of the body per step relative to the ground plane, in H (after subtracting camera motion; if the character is locked in frame and the ground slides, measure the ground slide). bob = peak-to-peak vertical travel of the head top per step, in % of H. lean = torso angle from vertical in the travel direction, degrees.
- Tolerances: cadence_f +/-1 f; poses_per_step exact; stride +/-0.15 H; bob +/-3 % H; lean +/-5 degrees.

## 3. Limb construction and joint angles
- arm_class / leg_class (closed list): "rigid card" (one straight piece, no visible elbow or knee in any frame of the shot), "jointed 2-segment" (straight upper + straight lower piece meeting at an angle), "curved noodle" (one continuously curved line), "hidden" (inside costume).
- Joint angle = interior angle between the two segments at elbow or knee on the full-res frame, straight = 180. Tolerance +/-10 degrees.
- limb thickness = px across the limb mid-segment at 1080 W, and % of H. Tolerance +/-1.5 px.
- hand / foot size = widest extent in % of H. Tolerance +/-3 % H.

## 4. Body proportions (extends v1.1 m.2, same definitions)
- torso height = neck (bottom of head fill) to crotch or hem, in H. torso width = widest horizontal extent, in H. leg length = crotch or hem to sole, in H. total height = top of head (without hat) to sole, in H. Head aspect = head fill height / head fill width. Eye size = eye height in % of H; eye spacing = centre-to-centre in % of H; eye height position = eye centre above chin in % of head height.
- Tolerance: +/-0.08 H for lengths; +/-3 % for eye fields.

## 5. Camera move (automatic; two tools)
- Per frame pair the global similarity transform of the BACKGROUND is estimated (translation tx, ty in % of frame width per frame; scale s per frame; rotation). The caption band (65.5 to 74.5 % H) is masked.
- Tool A: sparse features (Shi-Tomasi) + pyramidal Lucas-Kanade + RANSAC estimateAffinePartial2D. Tool B: dense Farneback flow on a 270x480 frame + robust (median / Huber) fit of a 4-parameter similarity model. The tools share no code.
- speed_f = sqrt(tx^2 + ty^2 + (k*(s-1))^2), with k = 50 (a 1 % scale change per frame counts like a 0.5 % W pan). A frame is "camera moving" when speed_f >= 0.10 (% W per frame).
- move = a run of >= 4 moving frames (gaps of <= 2 still frames are bridged) inside one shot. Fields: start_f, end_f, length_f, type (push-in if total scale >= 1.03; pull-out if <= 0.97; pan if |sum tx| >= 2 % W and dominates; tilt likewise for ty; "compound" if two components pass; "drift" if none passes), total scale ratio, total pan % W, total tilt % W, peak position p = (frame of peak smoothed speed - start)/length, ease class: ease-in if p > 0.62, ease-out if p < 0.38, ease-in-out otherwise, "linear" if the coefficient of variation of speed over the middle 80 % is < 0.25.
- hold share of a shot = still frames / shot frames. Longest hold = longest run of still frames.
- Known-answer test (must pass before use): a synthetic clip made from a real still frame of each video with scripted pans, pushes and holds of known start, end, size and ease, re-encoded with x264 at the source's bitrate, with a moving foreground card on top. Pass = every scripted move found, start and end within +/-2 f, total scale within 1 %, total pan within 0.5 % W, ease class right, on at least 99 % of the scripted fields.
- Agreement between tools on the real videos, per shot: hold share within +/-0.05; number of moves equal; per matched move start/end within +/-2 f, type equal, total scale within 1.5 %, pan/tilt within 1 % W, ease class equal.

## 6. Parallax and depth layers
- In a pan or truck of >= 8 f, the frame is split into the foreground layer (flow cluster fastest in the pan direction) and the background layer (slowest). parallax ratio = median FG speed / median BG speed. Layers counted = number of distinct speed clusters (k chosen by gap statistic, 1 to 4). Tolerance: ratio within +/-15 %, layer count exact. Shots without such a move: n/a.

## 7. Timing structure (uses v2 definitions for shot boundaries)
- shot durations: all shots, from joins verified by eye on every-frame sheets. Distribution statistics as in guide l.1.
- join type (closed list): hard cut, hidden cut, dissolve, match dissolve, FG wipe, iris, push-through, whip, in-shot relight (not a join), other. Dissolve length by blendfit (3 to 97 % weight rule of v1.1 l.7).
- caption on/off: frames, by the caption-band change detector (pacing.py) and by the frame logs.

## 8. Asset physics (props, vehicles, animals, particles, cloth, smoke, water, crowds)
- Item: one moving non-character object in one shot. Fields: motion class (closed list: rigid translate, rigid rotate, fall, bounce, roll, swing, wobble/spring, scale pop, particle burst, stream/flow, loop cycle, cloth flap, crowd cycle, drive/ride, float/bob, shatter), start_f, end_f, frames from first motion to rest, easing (as section 5), overshoot yes/no and frames, bounce count, rotation in degrees per frame, squash/stretch yes/no with max axis ratio, motion blur yes/no, on ones or twos (distinct positions per 2 frames).
- Fall: y(t) track of the object centre (px at 1080 W, >= 5 frames) fitted with y = y0 + v0 t + 0.5 g t^2; g reported in screen heights per s^2 and R^2 of the fit. Accelerating = R^2 >= 0.98 and g > 0; "linear" if a straight line fits with R^2 >= 0.98 and the quadratic term is within 10 % of zero.
- Tolerances: start/end +/-1 f (<= 10 f) or +/-2 f; class exact; bounce count exact; rotation +/-15 %.

## 9. SFX events (two tools; nobody can listen)
- Stem: the non-vocal stem ("no_vocals" from the source separator = bed + SFX). Bed level L_bed(t) = median short-term level in a 2 s window. 
- SFX event = an onset whose 100 ms peak level exceeds L_bed by >= 6 dB and which is not on the bed's own loop grid (it does not repeat at the loop period P within +/-40 ms at >= 2 other loop passes).
- Tool A: spectral-flux onset detector (librosa) + level gate. Tool B: band-energy rise detector written separately (no librosa onset code), 4 bands, rise >= 6 dB in 50 ms.
- Fields per event: time (s and frame), peak over bed (dB = LU for a relative level), duration to -10 dB (ms), spectral centroid (Hz), class by measurement only: "low thud" (centroid < 400 Hz), "mid hit" (400 to 2000), "bright click/pop" (> 2000, duration < 120 ms), "noise sweep/whoosh" (duration >= 200 ms, flat spectrum, rising or falling centroid), "tonal" (clear pitch). Classes are measurements, not listening labels; listening labels stay [uncertain].
- offset_f = SFX frame minus the frame of the nearest logged picture event (from the frame logs) within +/-6 f; "unmatched" otherwise.
- Density = events per 10 s; minimum gap between events.
- Agreement between tools: event matched within +/-33 ms (1 f); peak over bed within +/-1.5 dB; class equal. Agreement rate = matched events / union of events.
- Known-answer test: 20 synthetic SFX of known time, level and class mixed under a real bed + narration of one earlier video at the measured levels. Pass = >= 99 % of fields.

## 10. Audio mix fields (v2 definitions and tools, unchanged)
mix LUFS, LRA, true peak, VO LUFS, non-vocal LUFS, VO minus bed mean / closest / farthest, bed level range (3 s windows), ducking depth, energy under 250 Hz, loop period. Tolerances as verified in v2 (0.3 LU; 0.5 dB; loop 0.5 %).

## 11. Graphic style fields (strict_design.py of v1.1 + patch statistics)
cap height, baseline, head fill width, mean luma, p2, p98, saturation, set surface detail (Laplacian variance on 100x100 px set patches at 1080x1920, patches chosen by the fixed grid rule: centres at 20/50/80 % W x 15/35/55 % H that contain no character and no caption, at the mid frame of every shot), Canny 50/150 edge share on the same patches, set-edge line width and colour (v1.1 m.1 method), haze (contrast of the far layer / contrast of the near layer), blur (set sharpness / head sharpness).
Tolerances: luma, p2, p98, sat +/-0.01; Laplacian variance +/-10 %; Canny share +/-0.3 points.

## 12. Agreement accounting
- Rate per category = fields in agreement / fields compared. Every miss is listed with its cause. Nothing is dropped to pass. A category under 99 % is [uncertain] as a whole unless a sub-field passes on its own with n >= 20.
- Blind check: a fresh agent that has not seen the three videos or their logs predicts, from the updated guide only, measurable properties of held-out shots (10 per video, chosen by a seeded random draw before the guide is updated); score = predictions inside the measured value's tolerance / predictions made.

## Amendment v3.1 to section 5 (2026-11-20 ~01:08 UTC; after the first known-answer run and BEFORE any real video was scored with the camera tools)
What happened: on 5 synthetic clips (30 scripted moves over real stills of #03, #12, #04, #14, #24, x264 at 4.5 Mbit/s, moving foreground card and caption) both tools found 30 of 30 moves with type and size right, but (a) the ease rule of section 5 called a cosine ease-in-out "linear" (the coefficient-of-variation test fires first), and (b) the eased end of a move read 3 to 7 frames short, because the slow tail of an ease moves less than the threshold per frame. Tracker noise on true holds: median 0.001, 95th percentile 0.02 % W per frame.
Changes:
- Moving threshold: speed_f >= 0.05 (was 0.10).
- Move start and end are defined as the first and last frame at or above the threshold ("visible motion"). The invisible tail of an ease (under 0.05 % W per frame) is by definition not part of the move; build notes must add 3 to 7 frames of ease tail when keying.
- Ease class = the best least-squares fit of the normalised cumulative-travel curve to four templates: linear, ease-in (u^2.2), ease-out (1-(1-u)^2.2), ease-in-out (cosine). The fit error is reported.
Result with these changes (known/cam/known_answer_result.json, copied to v3_evidence/cam_known/): tool A 180 of 180 fields, tool B 180 of 180 (found, start, end, type, size, ease; 30 moves each). PASS.
Limit, stated before use: the known answers have one rigid background. Real shots with strong parallax or a character filling the frame have no single "background"; the two tools may then disagree, and such moves are reported as disagreements, not dropped.

## Amendment v3.2 to section 9 (2026-11-20 ~01:13 UTC; known-answer runs only, BEFORE any real video was measured for SFX)
Known-answer set: our own Black Friday bed + our narration at a 16 dB gap, plus 20 synthetic effects per mix (5 each of low thud, bright click, noise sweep, mid hit; 8 to 16 dB over the bed; known time), 3 mixes = 60 events, 240 fields (found, time, level, class). Files: /root/work/known/sfx/k1..k3 (truth.json copied to v3_evidence/sfx_known/).
- Method 1 (section 9 as first written: librosa onset detector, and a 4-band rise detector): tool A 39 of 80, tool B 33 of 80 on mix 1, with 18 and 24 false events. FAIL. Causes: the bed's own drum hits pass a 6 dB gate; the centroid of bed + effect mis-classes low thuds; tool A lost 3 dB on clicks by resampling to 22 kHz.
- Method 2 (one shared definition, two separate codes): level of 100 ms windows against a median bed; event = run of windows at 6 dB or more over the bed; time = steepest 10 ms rise (sweeps: time of the peak window); class from the EXCESS spectrum (event minus median bed spectrum); bed-grid test on the level curve at multiples of the loop period, 2 repeats = bed. Tool A 210 of 240 (87.5 %), tool B 204 of 240 (85.0 %). FAIL.
- Method 3 (method 2 with the bed median over +/-2 s and a bed-grid test that needs repeats on at least 60 % of the loop passes): tool A 224 of 240 (93.3 %), tool B 223 of 240 (92.9 %), 4 to 10 false events per mix set. FAIL.
- Why it cannot pass on this set: an effect that starts within about 100 ms after a bed drum hit merges with it; an effect one loop period away from a bed accent is taken for the bed; slow sweeps have no sharp start.
Decision under the owner's rule (three methods failed): per-event SFX fields (time, level over bed, class, density, offset to picture) are [uncertain] and produce NO rules. Method 3 values are reported as guidance only, with the three results shown to the owner. The mix-level audio fields of section 10 are not affected (verified tools from v2).
