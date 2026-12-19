# Outline width v2.3, measurer B: real items (71)

Tool: outline_frozen23.py, sha256 97755d58d8e0c77e259ca9828c0afec384f841ebe5ed1824460cce3f9da47923 (v2.3 scan rule; fill segmentation and centre search unchanged from the v2.2 robust version). Frozen before the known2 score; no change after. Caption band y 1190-1536.

Status: {'numeric': 67, 'too small': 2, 'unreadable': 2}

## Do the mode scans now span the ink body edge to edge?

Partly. I viewed 8x zooms of in-mode scans (magenta = inner crossing, yellow = outer) for 30 items: 0,3,6,10,12,15,17,20,23,25,35,37,39,41,43,47,52,53,59,62,63,64,65,70 (real/zoom/z23a-d.jpg) plus the per-item debug images in debug_real23/.
- Spanning the ink line edge to edge (fill edge to background): 6, 10, 15, 17, 20, 25, 35, 37, 39, 43, 47, 53, 63, 65, 70. In 10, 15, 20, 39, 65, 70 the line really is thin (2-4 px, small or distant figures).
- NOT the ink line: 0, 23, 41, 59, 64 (ink merged with dark hair / hat / collar of similar luma, so the run and the far plateau lie beyond the hair: values 18-27 px); 3, 52, 62, 12R (scans on facial features or a line crossing the face).
- So v2.3 fixed the halo-core problem (values are no longer ~2.25 everywhere) but in these real frames the lower side arcs are often bordered by dark hair, beards, collars or hats whose luma is within 12 levels of the ink, and the lowest mode then has no bare-ink cluster. I did not change any value.

## Per-item flags

- idx 0 (21_e9NoHjAXYIY shot 1, numeric 25.25): WRONG: mode scans span ink + dark brown hair merged (26.75 px on right side); true ink visibly far thinner
- idx 2 (21_e9NoHjAXYIY shot 3, numeric 8.0): fill mask leaked into the windscreen (fill_w 425 wrong, ratio wrong); 13 mode scans
- idx 3 (21_e9NoHjAXYIY shot 4, numeric 2.75): WRONG: fill mask is only part of the face (fw 85); scans sit on eye and mouth lines
- idx 7 (21_e9NoHjAXYIY shot 8, numeric 2.25): fill leaked into glare (fill_w wrong); head behind glass; 13 mode scans
- idx 12 (21_e9NoHjAXYIY shot 13, numeric 10.75): right-side mode scan sits on a dark feature (sunglasses arm/eyebrow) reaching the fill edge; left side spans ink + dark band (10) [uncertain]
- idx 14 (21_e9NoHjAXYIY shot 15, numeric 14.75): 13 mode of 51 kept; widths spread 2.8-60 [uncertain]
- idx 19 (22_i4hYq1oSXTg shot 1, too small None): too small (43 px)
- idx 23 (22_i4hYq1oSXTg shot 5, numeric 17.75): WRONG: left mode scans span ink + dark hair (18.5)
- idx 29 (22_i4hYq1oSXTg shot 11, unreadable None): unreadable: lower arcs under caption
- idx 34 (22_i4hYq1oSXTg shot 19, numeric 15.75): only 14 kept (caption band covers lower arcs); 15.75 = ink + hair? [uncertain]
- idx 41 (23_TRUkQ1wbV2E shot 8, numeric 24.0): WRONG: mode scans span ink + dark hair/hat shadow on both sides (23.5-24.75)
- idx 52 (24_aD73kaL_PtY shot 3, numeric 1.75): WRONG: scan sits on a thin dark line crossing the face (1.75)
- idx 54 (24_aD73kaL_PtY shot 5, unreadable None): unreadable under v2.3 (caption band, 21 kept, no qualifying mode)
- idx 58 (24_aD73kaL_PtY shot 12, too small None): too small (46 px)
- idx 59 (24_aD73kaL_PtY shot 17, numeric 25.0): WRONG: mode scans span ink + dark hat/collar band (25)
- idx 62 (25_R-mWVMM-LAs shot 4, numeric 9.25): scans sit on the eye ring / mouth, not the head outline: fill mask edge follows features [uncertain]
- idx 64 (25_R-mWVMM-LAs shot 6, numeric 18.5): WRONG: mode scans span ink + dark collar/background (18-18.5)

## Known-answer set 2 caveat (score not known to me)

known_answers2.json: 99 numeric, 1 unreadable (item 56: ink ~39 on background ~50, within 12 levels everywhere: merged). Item 93 is a probable miss: its right side is ink merged with dark hair, where the only self-consistent level with a far plateau is the edge undershoot (a halo trap), giving a 3.75 cluster below the true ~9.25 left-side cluster. Item 1 (3.0) and 51 (12.25) rest on noisy dark backgrounds [uncertain]. If the known score fails, these real results are void.
