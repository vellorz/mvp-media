# Stockholm rebuild plan (owner chose "Rebuild with drone camera + legs", Dec 3 2026 4:00 PM CT)
Owner notes (on Lyon, Dec 3 3:53 PM CT; applied to Stockholm):
- scenes too long and too still;
- a camera that tracks, like a drone flying INTO each scene, instead of cuts;
- quicker scenes and pivots;
- more people and props, not the same 3 people over and over;
- legs bowed out "( )" look horrible;
- free expressive limbs as in the new research (new-analysis-10 LIMB_REPORT + BLENDER_LIMB_RECIPES).

## What changes
1. CAMERA: one continuous drone flight per act instead of 17 cut shots.
   - Sets are at x 0/100/.../700. Each act joins its sets with a flight path through an opening: window, door, the map table or the sky.
   - Inside a set the camera tracks from beat to beat (character to character) with no cut.
   - Hard cuts/whips only where the VO jumps in time or place (max ~4 in 65 s).
   - Beats 2-3 s (about 25 beats). The camera moves on every frame and never holds still for more than 1 s outside a motivated freeze.
2. LEGS: neutral legs straight, or a slight S, never bowed outward. BL-09 knee bow only for 2 f on landings.
   - Check: leg-sagitta probe on every character (outward bow <= 3 % of leg length at rest).
3. LIMBS: on ones (rule 470).
   - Sublayer 1 noise (BL-01) on every character.
   - Phrase-chained gestures (BL-03) with +2 f distal lag.
   - One-arm asymmetry.
   - limbcheck_v2 checks 1-3 coded and run before style frames.
4. CAST: ~18 distinct people. Aunt and helper at most 3 beats each.
   - Crowds in the street, the hall and the club, with 2-6 f desync.
   - More props per set (rule 379 freedom on environments).
5. Keep: VO, music, captions, grade, ink/rim compositor (r32: closing 8, opening 0), card trim, the r31 prop fixes.

## Order
plan -> drone path tool + leg fix (shared with Lyon if they build it) -> beat sheet on the VO -> style frames + flight preview (low-res animatic) for owner OK -> PC render -> post -> checks -> fresh verifier -> Gate 2.
