# Outline width, measurer B: real items (71)

Tool: outline_frozen.py, sha256 0d9ac527d2d26699a1fa31cd5b36420afced79bd0c970a5e36937d2dbffba52a.
It differs from the 100/100 known-answer tool (sha256 9cb7809e...) ONLY in fill segmentation (robustness for real skin, done and frozen before any real width was looked at): ink-barrier flood fill (tol 10, 3x3-min luma barrier), thin-protrusion cut, search for the head fill within 80 px of the hint (largest valid fill whose box holds the hint and whose centroid is within 0.35 fill widths). Re-run of the known set with the frozen tool: 95 identical, 5 changed by 0.12-0.25 px (items 4, 28, 69, 73, 85). No definition rule or threshold changed. No crash fixes were needed.
Frames: decoded index = frame-1 (1-based list). Caption band y 1190-1536.

Status counts: {'numeric': 68, 'too small': 2, 'unreadable': 1}

## MAIN FLAG (systematic, applies to 53 of 66 numeric items)

Visibly the heads' ink lines are about 5-12 px thick, yet 60 of 66 values are 1.25-2.75 px. Cause, measured from scan profiles (example item 17 / video 21 shot 18, raw luma along one scan at 0.5 px steps): fill 251 -> overshoot 253-255 -> drop to 2 over ~2 px -> PLATEAU at 21-27 for ~7 px -> rise to 55-110 (background). The video is sharpened: the ink next to the bright fill carries a dark undershoot core (luma 2-9) and the ink body itself sits at about 25-35. The v2.1 far-level rule takes the 'first plateau after the dark run' = the ink body (far - darkest = ~20-25 >= 12, so not 'merged'), so the outer half level (~15) is crossed inside the ink, and the width measured is the undershoot core, not the ink line. The mode scans therefore sit ON the ink line but cover only its inner ~2 px. Items affected (far level < 60 and darkest < 45 in the mode scans; diag_real.json): [0, 3, 4, 9, 10, 11, 12, 13, 14, 16, 17, 20, 21, 22, 23, 24, 25, 27, 28, 31, 32, 33, 34, 35, 36, 37, 38, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 52, 54, 55, 56, 57, 59, 60, 61, 62, 63, 64, 66, 67, 68, 69].

Items where the far level is a bright background (far > 60) are less affected but the dark run still extends beyond the outer crossing: see diag_real.json (dark_extent = distance until luma rises back above the inner half level; it often runs on into hair/background so it is NOT a width).
I did not change any value; by the definition as written these are the numbers. I think the definition is valid on the synthetic set but not on these sharpened frames [uncertain whether measurer A sees the same; any tool that follows v2.2 exactly should].

## Per-item flags (from the debug images in debug_real/, 24 viewed: 0,1,2,4,7,9,13,17,21,26,29,30,34,37,42,46,48,53,54,55,56,59,62,65,66,70)

- idx 1 (21_e9NoHjAXYIY shot 2): head behind tinted glass: darkest ~64, low contrast; ink seen through glass
- idx 2 (21_e9NoHjAXYIY shot 3): fill mask leaked through the windscreen/car interior (fill_w 425 is wrong, so ratio_pct is wrong); width scans few (44 kept)
- idx 7 (21_e9NoHjAXYIY shot 8): head behind car glass with strong glare; fill leaked into the glare (fill_w 314 too large); mode only 29 scans; ink seen through glass (darkest ~98)
- idx 9 (21_e9NoHjAXYIY shot 10): mode 49 of 171 kept; hair-coloured edge on left; value same as the others (2.25)
- idx 14 (21_e9NoHjAXYIY shot 15): dark hair covers right side; darkest ~25
- idx 18 (21_e9NoHjAXYIY shot 20): darkest ~56 in mode scans (lighter, dark-grey hair touching the side) [uncertain]
- idx 19 (22_i4hYq1oSXTg shot 1): too small: head about 43 px wide
- idx 26 (22_i4hYq1oSXTg shot 8): value 3.5; head tilted, left side scans sit on the hair/fringe line [uncertain]
- idx 29 (22_i4hYq1oSXTg shot 11): unreadable: lower side arcs under the caption (3 kept)
- idx 30 (22_i4hYq1oSXTg shot 12): crowd shot, beard below the face; fill 89 px
- idx 34 (22_i4hYq1oSXTg shot 19): lower side arcs mostly inside the caption band; only 14 kept scans (mode 14)
- idx 53 (24_aD73kaL_PtY shot 4): value 4.5 (higher than the rest) - right-side mode scans sit on ink next to a chair/arm drawn in ink (merged arm line) [uncertain]
- idx 54 (24_aD73kaL_PtY shot 5): lower arcs largely in caption band / car window; only 20 kept, mode 13; value 1.25
- idx 56 (24_aD73kaL_PtY shot 9): mode 42 of 166; red glow on the face and red background lines near the right edge
- idx 58 (24_aD73kaL_PtY shot 12): too small: head about 46 px wide inside a car
- idx 59 (24_aD73kaL_PtY shot 17): face lit by a strong glow; ink lighter (darkest ~41); value 1.5

Video 24 (idx 51-59) gives 1.25-1.75 px on 5 items: its ink near the fill is lighter (darkest 20-41).

Centre hint not on a fill pixel (fill found by the 80 px search / box rule, recorded in results.json seg): idx [2, 4, 5, 27, 30, 46, 48, 55, 59, 62, 66].
