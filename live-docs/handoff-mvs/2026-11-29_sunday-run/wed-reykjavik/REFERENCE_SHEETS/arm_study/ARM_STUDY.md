# Rick arm study: INCOMPLETE run (2026-12-05)

**Status: target not met.** The brief asked for at least 40 traced arm segments from at least 12 videos. This run produced
**4 verified segments from 4 videos** (02, 05, 14, 24): 63 traced frames that pass an eye check.
16 more windows were traced and **rejected** on eye check (videos 03, 04, 10, 13, 21, 22, 23, 25, 09, 02).
They are in the JSON marked `REJECTED`; do not use them.
Every number below rests on 1 to 4 segments. Read them as early signals, not as rules.
**Nothing here is strong enough to change ARM3 numerically, except where a line says so.**

## What went wrong (so the next run can avoid it)
- Automatic tracing (dark-ink mask, then skeleton, then shortest path from root to hand blob) works on clean, flat backgrounds when the arm stands clear of the torso: clips 05 f12-26 and 02 f300-334.
- It fails when:
  - the arm lies along the torso outline (hanging arms, akimbo): the path follows the outline (02 right arm, 03, 09);
  - the background is textured or dark (22, 25, and 10's pinstripes);
  - the hand blob is smaller than the outline weight (the opening step keeps the outline and loses the hand);
  - the camera pushes in during the move (09, 13).
- Init points read off scaled contact sheets were often 20-60 px off. That is enough to snap the root onto the torso outline.
- Recommended fix for a re-run: a click-assisted tracer. A person or agent clicks root and hand on every 3rd to 5th frame, and the tool fills the frames in between and snaps them to the skeleton. With that tool, 40 segments is about 2 hours of work. The scripts here already provide the snapping and the measuring. See "Files".

## Verified segments
| id | video, frames | class | what happens | HW (px) |
|---|---|---|---|---|
| 05a | 05 f12-26 | raised (holding a hammer up) | moving hold, hammer waggles | 355 |
| 02b | 02 f300-334 (f316-319 excluded) | raised and bent (holding a card beside the head) | small adjust, then hold; camera push-in | 557 |
| 24a | 24 f1112-1122 | in front (hand on the car) | settles into place | 175 |
| 14a | 14 f99, 105, 107, 109, 115, 117 | raised (pointing up and out) | re-pointing gestures | 278 |

## Measurements (HW = head width; all MEASURED unless marked)
1. **Arc length, rest length and stretch.**
   - Arc length root to wrist:
     - 05a: 0.57 HW (range 0.52-0.60)
     - 02b: 0.67 HW (range 0.63-0.69)
     - 24a: 0.74 HW (range 0.67-0.75)
     - 14a: 0.58 HW
   - Within one segment the arc length varies by ±8 % or less (05a, 24a, 02b).
   - No segment shows a large stretch. We have no reach in the verified set, so the 1.45 stretch cap cannot be confirmed or refuted.
2. **Arc / chord (how much of the length is spent bending).**
   - 05a (raised, near-straight C curve): 1.11 (1.10-1.13)
   - 14a: 1.18
   - 24a (hand in front): 1.32 (1.25-1.35)
   - 02b (folded up beside the head): 2.0 (1.65-2.1)
3. **Bow, as maximum perpendicular offset / chord.**
   - 05a: 0.21, bowed outward in 15 of 15 frames.
   - 02b: 0.72, outward in 31 of 31 frames.
   - 24a: 0.27, inward (toward the body) in 10 of 11 frames.
   - 14a: 0.23, outward in 3 of 6 frames.
   - Signal: raised and beside-the-head arms bow outward (2 of 2 segments). The one hand-in-front arm bows inward (1 segment). Hanging and hip classes: **no verified data**.
4. **Corner or kink.**
   - No hard corner in any verified frame. The line stays one smooth stroke.
   - The bend can be **tight**, though. The largest turn over a window of 0.06 HW along the line was:
     - 05a: 17° (an even, gentle curve)
     - 14a: 54°
     - 02b: 53°
     - 24a: 72°
   - So Rick has two shapes:
     - a soft, even C curve (05a);
     - a rounded "elbow" where most of the turning happens within about 10 % of the arm length (02b, 24a).
   - INFERRED: a single quadratic span (ARM3's 3-point NURBS, order 3) cannot make the second shape, because it spreads curvature over the whole span. See R2.
5. **Line thickness: about twice the briefed value.**
   - Measured ink thickness was 0.061, 0.061, 0.069 and 0.075 HW (4 of 4 segments). That is 6-7.5 % of head width, not the 3.5 % in the brief.
   - The ink threshold (V < 100) can widen the line by about 1 px a side. That is under 0.006 HW at these sizes, so the gap is real.
   - No squash or stretch of thickness within a segment: the spread was 0.003 HW or less in 05a, 02b and 24a.
6. **Root.**
   - The root does not slide: its standard deviation relative to the head centre is 0.015 HW or less in all 4 segments.
   - Root offsets from the head centre:
     - torso-side roots: (+0.45, +0.46) in 05a, (-0.31, +0.52) in 02b, (-0.21, +0.39) in 24a;
     - collar (neck-centre) root: (+0.31, +0.83) in 14a.
   - These are reference points for the rig, not a rule (4 segments).
7. **Drawing rate (on ones or twos).**
   - 05a is redrawn almost every frame (2 repeats in 15 frames). The moving hold keeps drifting at 0.007-0.02 HW per frame.
   - 02b's hold is static: 16 of 31 frames are identical to the frame before. This happens after the settle, even though the camera keeps pushing in.
   - So holds can drift (05a) or freeze (02b): 1 segment each. The current rule "holds always drift" is **not confirmed**. It may depend on the prop or the energy of the moment.
8. **Peak hand speed.**
   - 05a: 0.034 HW per frame
   - 02b: 0.034
   - 24a: 0.036
   - 14a: 0.053 (sampled every 2-4 frames)
9. **Not measured in this run (no verified data):**
   - the timing curve, so no update to `_EASE3`;
   - move duration against distance;
   - overshoot;
   - lag of the bend behind the hand;
   - hand path, arc against straight;
   - the hanging, hip/belly and overhead classes.
   The earlier eye-read values (70 % of travel in the first 40 % of the move, 6-14 frame moves, overshoot on about 1 in 6 moves) stay **unconfirmed**. An older label set (new-analysis-2, 144 labelled arm actions in 7 videos) reports arm moves as 60 snaps (median 2 frames) and 72 tweens (median 7 frames), with overshoot in 15 %. Those labels are third-party data, not re-measured here.

## Recommendations for ARM3 (`/root/cc/src/lib.py`; NOT edited)
- **R1 Thickness (4 of 4 segments agree, moderate confidence).** `lib.py` line 779 sets `ARM2_R=0.035*HEADW/2`, a 3.5 %-of-head-width stroke. Rick measures 6.1-7.5 % (median about 6.5 %). Proposed: `ARM2_R=0.065*HEADW/2`. Check one render against `sheets/overlay_05a.jpg` before you commit it.
- **R2 Allow a tight rounded elbow (2 of 4 segments; mechanism INFERRED).**
  - Give the arm curve 4 control points (order 4) instead of 3, or keep 3 points and raise the NURBS weight of the bend point (about 2-3) when the arc/chord ratio is above 1.25. Either change concentrates the turn near the bend point, as in 02b and 24a, without ever making a corner.
  - Keep the current even curve for near-straight arms (ratio up to about 1.15, as in 05a).
- **R3 Bow side (weak: 2 outward raised segments, 1 inward in-front segment).**
  - Keep "outward" for raised arms and arms beside the head.
  - For a hand placed in front of the torso (on an object), allow the bow to go inward/down, as in 24a.
  - Do not change the hanging or hip rules on this evidence. There is no data for them.
- **R4 Bow amount for raised arms (1 segment).**
  - 05a's held raised arm shows bow / chord of about 0.21 at arc/chord 1.11.
  - Our floor `h_ = max(h_, 0.08*L0)` gives a smaller bow at that length. Consider 0.10-0.12 × L0 for raised working arms.
  - Single segment, so treat this as a suggestion only.
- **R5 Holds (1 drifting segment, 1 frozen segment).** Leave the moving hold in, but make the amplitude per-key (0 to 0.02 HW per frame). Do not apply it to every hold.
- **R6 Root (4 of 4 segments).** Rick's roots stay fixed to the body during gestures. ARM3's `aroot` slide is not supported by these segments. Keep the slide small, or drop it, unless the body itself turns.
- **R7 No change to `_EASE3`, durations, overshoot or lag** until timing is measured on at least 10 clean moves.

## Files
In `/root/cc/armstudy/` (the handoff folder has copies of the report, the JSON and the sheets):
- `ARM_STUDY.md`: this report.
- `arm_traces.json`: every traced window. Per frame: head centre, head width, root, hand, wrist, 9 centreline points, arc length and thickness in px, plus a `verified` flag and a `metrics` block normalised to head width. Use only verified frames.
- `sheets/overlay_*.jpg`: the traced curve drawn over Rick's frames for each verified segment (crops for comparison; do not re-publish).
  - Colours: red line with green dots = the 9-point centreline; yellow circle = root; magenta circle = hand.
- Scripts:
  - `trace.py`: the tracer;
  - `analyze.py`: the measurements;
  - `ovbig.py`, `overlay.py`: the overlay sheets;
  - `fine.py`, `probe2.py`, `initsheet.py`: gridded crops used to pick the starting root and hand points;
  - `segments.json`: segment configs.
