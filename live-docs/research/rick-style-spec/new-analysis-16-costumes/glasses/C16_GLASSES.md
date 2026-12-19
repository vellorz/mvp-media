# C16 glasses (costume thread, Dec 7 2026 ~21:45Z)
Code: mvp-media claude/project-thread-3xxwx9 costumes16/glasses/glasses16.py (GLASSES16=1, apply(cast) wraps cast.head), sheet_glasses16.py; costumes16/hats/hats_props.py (sunglasses_on_crown, sheriff_shades). Sheet: c16_glasses_v1.jpg.

## Rick (by eye, one reader, 9 faces: #06 55.8/62.5 cateye + greyglasses, #12 47.8 rect, #13 6.2/49.5 round (front + 3/4), #23 25.8 small23 round, #24 27 sheriff; plus G152 n=51)
| type | lens (HW) | stroke (HW) | colour | bridge |
|---|---|---|---|---|
| round (#23, #06, #13) | 0.21-0.23 circle | 0.018-0.020 | dark grey (110) / brown-black | thinner straight bar, upper third |
| rect (#12) | 0.26 x 0.20, corner r 0.04 | 0.024 | grey (105,98,100) | same width, upper quarter, 0.076 long |
| cat-eye (#06) | 0.275 x 0.19, straight top rising to an outer wing, round bottom | 0.023-0.029 | dark red-brown (85,45,50) | lenses almost touch |
- Lens CLEAR: inside = face colour within 1-3 L (#12 255,249,248 vs 254,248,238 outside; #06 252,241,237). No glint on clear lenses. (G152's "lightly grey-tinted" is not supported.)
- Lens centred ON each eye; the lid line crosses the upper third, the dot sits inside. Lens centres +-0.13..0.165 HW.
- Brows sit ABOVE the frame, never hidden (#12, #23, #13).
- 3/4 / side look: the pair slides with the face group and rolls with the head; a TEMPLE ARM runs from the far lens' outer edge back to the head outline, rising ~12 deg (#13 49.5). Fronts show no arm.
- Sunglasses (#24 27 s sheriff): gold aviators with opaque amber lenses and 2 thin diagonal white glints, resting rolled ~20 deg on the hat crown front, one temple arm along the band. On the face that frame the sheriff wears plain round glasses.

## Ours before
Fixed head positions (cast.eyes(glasses=) rings; rick_outfits 'glasses' rings/polys): whistle, side_eye and surprise put the eyes outside or on the frame (G51); a c['glasses'] character loses its traced Rick face (head(): _tr=None); strokes ~0.012-0.015 HW; no slide or arm on 3/4; cat-eye = flat trapezoids. hats_brims.sheriff shades = two level gold tori, small, no arm, no glint.

## GLASSES16
- Eyes from the same traced face head() draws (cast._classify, 3/4 traces mirrored), else the drawn-eye defaults; placed with TD (turn slide), PT pad and head_tilt.
- RIGID pair: both lenses on one line through the eyes' mean height, roll clamped to +-6 deg; eyes closer than 0.27 HW (wink/squint traces) are re-spaced to +-0.135 HW. Lenses shrink, never overlap.
- Types round / rect / cat (measured) and half (browline) / sun (dark lens + 1 glint) INFERRED. Spec: c['glasses16'] = {type, col}; else c['glasses'] (round) or the rick_outfits glasses (polys -> cat, rect -> rect).
- Temple arm from the L2/R2 turn on (|TD| >= 0.075 HW); L1/R1 and base turns show none.
- Glasses chars now keep their traced Rick faces.

## Open
- Brows can touch the frame top on angry faces (trace brows sit low); Rick keeps a gap. Not moved (brows belong to the face trace).
- whistle trace's left eye is itself odd (G51), glasses are fine on it.
- archivist has no deadpan / R2 faces in cast.json, so rect at 3/4 is untested on a card.
- sheriff_shades lens glints are periodic material stripes (Rick: 2 per lens); arm hides behind the crown at front view.
- Not yet tried in a Blender scene with the card stack (ARM16/VIEW16); the kit only changes the head texture.

## v2 (Dec 7 21:55Z, owner pins on c16_glasses_v1: whistle rows "needs to be better", archivist "missing the line between the squares", fishwife R2 "hair slide off")
- The frame is fixed to the HEAD: spacing and level come from the neutral (deadpan) eye frame of the same view, and the pair follows the expression only as one unit (mean x clamp 0.06 HW, mean y -0.04..+0.06 HW). Lop-sided traces (whistle) no longer tilt or shrink it.
- Lens centre 0.015 HW BELOW the eye centre, so the lid line sits in the upper third and the brows stay clear above (was 0.02 above).
- The bridge always shows: rect/round lenses shrink to leave >= 0.055 HW (cat 0.02).
- Temple arm: Rick #13 49.5 re-check: a short bar from the lens on the side the face slid TOWARD, to that head edge (was drawn across the head).
- Hair at 3/4: new kit costumes16/hair/hair16.py (HAIR16=1). The cap stays on the skull (no slide); small pieces drift TD//6. Sheet glasses/c16_glasses_v2.jpg

## v3 (2026-12-07): Rick's frames retraced exactly, eyes fitted into the lenses

Owner: "Still not good, the lens of the glasses dont properly cover the eyes like Rick has them do. Be better" / "Retrace Rick's design for these exactly." / "and make sure our eyes fall in place".

Sheet: `c16_glasses_v3.jpg` (Rick crop + zoom inset Rick vs ours, BEFORE/AFTER for 9 views each, HAIR16=1).

Traces: `costumes16/glasses/rick_glasses_traces.json`, built by `build_rick_glasses_traces.py`, polygons in head-width (HW) units, origin at the midpoint of the two lens openings.
- cat06 (fishwife): hand-traced outer/inner lens from c_cat06 (HW 330), mirrored, Chaikin-smoothed; colour [78,39,42]; eye width .59 of opening, lid at .20 from top.
- rect12 (archivist): HW 337; lens 63x45 px outer, stroke 9.5 px, centre spacing 108 px, small corner radii; colour [110,103,106]; eye width .57, iris flush with the top.
- round13 (teen): HW 147; spacing 39.5, outer r 16, inner r 10.75; colour [47,40,44]; eye dot width .46, centred at .56.
- grey06 (grandma): HW ~213 (inferred from lens size); spacing 58, outer r 24.5, inner r 15; colour [62,47,49]; eye width .80, lid at ~.42.

Eye fitting (`glasses16.py`, apply_v3, default GLASSES16_V=3): the frame is fixed to the head and placed from the neutral (deadpan) eye line. For every expression and for R2/L2, eye polys are found by the classifier and scaled/moved to Rick's in-lens size and position, clamped inside the opening; brows are lifted above the frame top. Temple arm drawn on turned views.

Remaining faults: our eye design (dot + lid) is not Rick's big dark iris, so the lenses look emptier than his (faces thread). Rick's rect is drawn rolled with his head; ours is level. Archivist has no deadpan/angry/whistle/side_eye faces, so neutral/determined/nervous/skeptical are shown; nervous keeps its double worry brows and the grin touches the lens bottom. Sheet label strip is partly covered by a black line on rows 2-4 (layout only).

## v4 (Dec 7 22:15Z, owner 21:57Z "the lens of the glasses dont properly cover the eyes like Rick has them do", "make sure our eyes fall in place")
- Rick draws the eye UNDER the frame: the lid runs rim to rim and the iris hangs big below it (#06 grey/cat, #12 rect). Our eyes were scaled to 0.46-0.80 of the opening and then shrunk to fit inside, so they read as small dots in empty lenses.
- v4 (glasses16.fit_eyes, EYE4): uniform scale of the largest eye shape to Rick's width fraction of the opening (round13 .86 centre .55, grey06 .98 top .34, rect12 .88 top .18, cat06 .95 top .24), height capped at .92 of the opening, then each eye polygon is CLIPPED to the lens opening (convex hull, Sutherland-Hodgman). The frame drawn on top gives the clean edge. The expression's own shapes are kept: lids, rings, arcs.
- Sheet glasses/c16_glasses_v4.jpg (no black label bars; tiles padded).
- Open: teen #13 in Rick shows open grey pupils, ours keep the expression lids; the archivist nervous grin enters the lens (face trace); the frame rolls with head_tilt via draw_v3 rotate, but no archivist face tilts the head, so Rick's tilted #12 frame is not reproduced.

## v5 (2026-12-07 22:18Z): frame roll + teen open pupils
- Archivist (rect12): Rick #12 t47.8 frame rests rolled with the head. Lens grey-pixel centroids sit 103.5 px apart and the right lens is 12.1 px higher, so the roll is 6.7 deg. glasses16.py ROLL5={'rect12':6.7}, overridable per character with c['glasses16']['roll']. The frame, in-lens eyes and lifted brows all rotate together about (head centre x, eye line).
- Teen (round13): Rick #13 neutral shows open round grey pupils (d ~0.38 of the lens opening, no lid) and not our deadpan lidded eye. OPEN5 swaps only the neutral/deadpan face for a grey (84,79,85) disc. Other faces keep their traced eyes.
- Sheet: c16_glasses_v5_kids.jpg
