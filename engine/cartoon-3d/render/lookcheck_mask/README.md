# lookcheck_mask: mask-assisted rows 7 / 10 / 19 / 28 (London, Dec 1 2026)

Base: mvp-media `claude/project-thread-a76lkz` a8b9bb2 `engine/cartoon-3d/render/lookcheck/` (Lyon's enclosing-outline row 7 fix).
Files here are that copy plus the patch (`*.diff` against a8b9bb2). Pass bands are unchanged. All new measures are
INFERRED (Claude), not checked on Rick's frames.

## Why
On London round 18 the box-based rows read the wrong pixels:
- row 28 leg width read the burned-in caption crossing the legs (S01 "9.5 px" was the word "commando");
- row 19 skin read the warm stall wall behind the S18 vendor's head (G/R 0.82, B/R 0.71; the face itself is 0.925 / 0.855);
- row 7 contour read a 1-2 px sliver outside the key band, or mortar/caption strokes;
- row 10 falloff took the background as the torso's "dominant colour" when the torso box was loose.

## What changed
1. `limb_width(..., excl=caption boxes)`: caption boxes on screen at the still frame (shot list `captions`, start..end+30) are
   blanked before the leg runs are read. Works without masks.
2. Optional per-scene mask: shot list scene `mask_npy` (int16 index map, any size, resized nearest) and per character
   `mask_id` = 20+3k (k = cast order). Values: 20+3k limbs/other, 21+3k torso (`_body`, `_btop*`), 22+3k head (`_head`, `_d_*`,
   hair, hat). With a mask:
   - row 7 `contour_mask`: per row through head/torso, from the silhouette's outermost pixel on each side count contiguous ink
     (luma < 0.2) inward + outward; median of rows (arm rows skipped);
   - row 10: dominant colour and columns from torso-card pixels only;
   - row 19: skin pixels limited to head-card pixels;
   - row 28: leg runs limited to limb cards (+3 px ring); if fewer than 400 character pixels lie below the torso box, the legs
     are hidden (counter / foreground / frame edge) and the line PASSes as "not measurable", like legs leaving the frame.
3. `maskbox.py` (Blender, cloud): renders the mask per still (IndexOB, 1 spp, alpha-thresholded so card cut-outs count),
   writes `mask_npy`, `mask_id` and tight char / torso / head boxes. It must mirror the still renderer's setup exactly
   (collection excludes, frame_set THEN shot_setup) or poses differ. Env: SL_IN, SL_OUT, MK_DIR, MK_PCT (75 = 1080 wide).

## Before / after (London round 18 stills, seed pair, same shot list and mask boxes)
| row | a8b9bb2 | this | lines PASS/FAIL |
|---|---|---|---|
| 7 contour | FAIL | FAIL | 18/21 -> 19/20 |
| 10 falloff | FAIL | FAIL | 21/21 -> 24/18 |
| 19 skin | FAIL | PASS | 18/1 -> 19/0 |
| 28 legs | FAIL | FAIL | 5/7 -> 7/5 |
Total 11/28 -> 12/28. The remaining FAILs are real (London's lines, falloff and legs are still off), not measurer misses.
Known limit: row 7 ranges are absolute px @1080 while card lines scale with distance, so wide shots read thin.

## Dec 1 update (London round 19): two contour-measurer misses
- An arm lying along the torso edge (S01 cmdo: 16 px arm card + 1 px of torso at the silhouette's extreme) was read as a
  17 px lit outline. Rows where an arm/leg pixel lies within 6 px of the head/torso extreme are now arm rows and skipped.
- Dark foliage behind a lit edge was counted as outline. Ink is now dark (luma < 0.2) AND not green-dominant
  (G <= max(R, B) + 6); our plum ink and Rick's near-black ink both pass.
Round 19 pass-1 stills: row 7 character lines 3/21 -> 8/21 PASS (S01 cmdo 19.5 -> 5.0 px lit). Bands unchanged.
The remaining wide readings (S05/S06 offA, S07 offB, S08 kidB/visM, S16 visM) are dark garments that render at ink level:
real, fixed in the render, not in the measurer.
- Row 28: character pixels inside the shot's blurred foreground band (fg_box) no longer count as visible legs (S07 offB:
  311 px above the band, the rest is under the defocused books), so a close-up whose legs sit behind the occluder PASSes
  as "not measurable", like legs behind a counter.
