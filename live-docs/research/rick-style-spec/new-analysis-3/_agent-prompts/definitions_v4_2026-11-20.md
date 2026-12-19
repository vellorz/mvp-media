# Measuring definitions v4 (written 2026-11-20 ~19:10 UTC, BEFORE any v4 measurement)

Owner direction 2026-11-20: a measured field that cannot reach 99 % between two independent measurers is written as GUIDANCE if it reaches 75 % or more (rate printed); under 75 % after three different methods it stays [uncertain] and the three results are shown to the owner. v3 definitions (new-analysis-2/_agent-prompts/definitions_v3_2026-11-20.md) stay in force. Every v4 result is reported under the v3 definition AND the v4 definition below, side by side. Tolerances are never changed after a result is seen; any amendment is appended at the bottom with reason and time. Hard samples are never dropped; "cannot measure" is a valid result and counts as disagreement unless both methods say it.
Agreement = fields in agreement / fields compared, per field and per category; n is printed. Status: rule-grade >= 99 % with n >= 20; guidance 75 to 98.9 %; uncertain < 75 %.

## 1. Motion timing (all action types)
Camera compensation: every point or region is measured RELATIVE to the camera (subtract the per-frame camera transform from camA.csv/camB.csv, or measure relative to the character's own torso/head). Known-answer test first on a synthetic clip with the same sharpening and compression as the references, with a known moving camera and known character pose changes.
Per logged action (the first-measurer list in merged.json is the item list): start_f (first frame where the part has left its rest position by more than 1 px at 1080 wide), end_f (first frame it is within 1 px of its final position), travel_f = end_f - start_f.
Agreement (two methods, or method vs first measurer, or method vs second measurer): found within +-3 f of the logged window; start_f within +-2 f; end_f within +-2 f; travel_f within +-2 f; motion class derived from measured travel_f only: snap 1 to 4 f, tween 5 to 21 f, slow 22 f or more, cycle if a repeat with the same period (+-1 f) is seen at least twice; overshoot present (part passes its final position by more than 2 % of its travel, then returns) yes/no; settle_f within +-1 f.
Action classes covered (every one logged): snap, tween, redraw, cycle, walk, turn, sit, stand, throw, fall, impact, gesture, face change, mouth shape, blink, secondary (hat, hair, cloth).
Walk fields: cadence_f (frames per step) within +-1 f or 10 %, stride in head widths within 15 %.

## 2. Camera move sizes
Per camera move of the v3 move list, measured in three layers where visible: foreground, character plane, background; robust similarity or homography fit per layer, per frame pair, accumulated per move. Two trackers with different principles (feature fit, dense flow fit; a third may break ties).
Agreement: scale ratio |ln(r1/r2)| <= 0.04 or within 20 % of the larger |ln r|; pan and tilt within 0.5 % of frame width or within 25 % of the larger; roll within 1 degree; layer ranking (which layer moves most) identical; peak speed frame within +-2 f; ease class by curve fit (linear, ease-in, ease-out, ease-in-out, snap) identical. Also screen-space speed profile: correlation >= 0.9 over the move.

## 3. Dissolve length and join placement
Three blend-fit methods (static-patch weight fit, whole-frame weight fit, a third of the agent's choice with a different principle). Length = frames with incoming weight between 3 and 97 %. Agreement: within +-2 f (v3 secondary) and within +-1 f (stricter), both printed. Consensus length = median of the three.
Placement: for every verified join, position in the sentence (frames from the nearest word start; first, middle or last third of the sentence), shot position (first third, middle, last third of the video), join type, length. Output a table and the rule it supports, with its own agreement (the same placement measured by two people/tools).

## 4. Audio
Bed swing: range = 95th minus 5th percentile of the 3 s bed level (robust) AND max minus min (v3); agree within 1.5 dB. Closest gap likewise. The cause of the old disagreement is written down.
Key: tonic and mode from two chroma methods that pass known answers with voice on top at the real level; agree if tonic and mode both match; relative-major confusions are listed, not hidden. Tempo: fine beat tracker and tempogram; agree within 3 % at the same beat level; octave-equivalent agreement (exactly 2x or 0.5x within 3 %) printed separately and NOT counted as agreement. Loop length in seconds (physical quantity) within 3 %.
SFX: onset times of non-voice events by two methods that pass known answers; an event agrees if times are within +-2 f; per video precision, recall and F between the methods; class only as impact / whoosh / pop / tone / other and only if a known-answer test passes.

## 5. Character proportions and line
Method A: pixel tools on full-body frames (head-fill segmentation, ring scans, skeleton/thickness transforms). Method B: a vision agent measuring gridded zoom crops. Items: head width H in px, torso height and width, leg length, total height, arm thickness, hand and foot size, eye size and spacing, outline width lit side and shaded side. Agreement: ratio to H within 10 % or 0.08 H (whichever is larger); outline within 1.5 px or 25 %; class fields (arm class, leg class) identical. Only frames where the part is fully visible and unoccluded count; each frame is chosen BEFORE measuring by a script from the shot list (largest visible character per shot, mid-shot frame).

## 6. Asset physics
Per logged asset: start_f and end_f within +-3 f; easing class by fitted curve (not by eye) identical; travel distance within 15 %; rotation rate within 15 %; bounce count identical; blur yes/no by a pixel edge-profile test identical; loop period within +-1 f; fall acceleration in screen heights per s^2 within 15 %.

## 7. Other [single] fields
Graphic style and grade per shot (luma, saturation, p2, p98, edge density by script), parallax, lip-sync, face-change rate, set detail (Laplacian patch variance), hero-prop outline: each gets a second method or a second measurer; same agreement accounting.

## 8. Blind check
After the guide is updated, a fresh agent reads only the new guide text and predicts the held-out shots in new-analysis-2/blind_check_heldout_shots.json plus 70 NEW shots drawn after this file is written (seed 2026112002); intervals of fixed width as in v1.3 section z; score printed in the guide.
