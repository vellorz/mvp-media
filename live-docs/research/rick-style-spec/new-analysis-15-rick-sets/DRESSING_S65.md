# DRESSING S65: Rick set dressing vs ours (by eye)
Inputs: 40 Rick frames (#21-#25, 8 per clip) vs our 22 stills. Counts are estimates by eye; treat them as ±2.

## Medians (Rick / ours)
| metric | Rick | ours |
|---|---|---|
| (a) nameable props, no characters | 11 | 5 |
| (b) props in the NEAR layer | 3 | 1 |
| (c) frames with an edge-cut near object | 80% (median 2) | 30% (median 0) |
| (d) small details under 3% of width | 8 | 2 |
| (e) calm empty area as share of frame | ~20% | ~40% |
Empty area type. Rick: day sky ~55% of the cases, calm floor ~30%, night sky ~15%, almost never a bare wall. Ours: bare floor or ground ~45%, sky ~40%, plain wall ~15%.

## The 5 biggest differences
1. **Prop count is about 2x.** Rick has 6-15+ props; ours have 2-8 (worst: garage_a4, mineportal_p9, minereverse_f5).
2. **The near layer is missing in ours.** Rick frames a shot through a car hood, desk, counter, crate, rug or grass that is cut by the frame edge. Ours do this only in fort, house, tree, cockpit, townT2 and rampart.
3. **Small clutter.** Rick adds bottles, nails, signs, leaves, debris, lanterns, coins and calendars. Ours have large clean surfaces with nothing on them.
4. **Back walls.** Rick covers about 60-80% of interior back walls with shelves, frames, lamps and posters. Ours (office, bookshop, garage) leave large plain spans.
5. **What "empty" means.** Rick's calm areas are one deliberate area (sky, or one floor plane under the action). Ours are dead floors or ground in the middle of the frame.

## Dressing rules
- R1 interiors: at least 10 props. Exteriors: at least 7.
- R2 at least 1 near-layer object in 80% of shots, and at least 2 edge-cut objects in wide and medium shots, cut on the bottom or a side edge.
- R3 at least 5 small-detail items (under 3% of frame width) per frame, clustered near the action, not spread evenly.
- R4 interior back wall at least 60% covered. No plain span wider than about 25% of the frame.
- R5 calm area of at most about 25% of the frame, and only one kind: sky, or the floor plane under the action. Break up any ground plane with debris, decals or puddles.
- R6 practicals (lamps, lanterns, screens) in at least 40% of frames, also counted as props.
- R7 a mid layer with 3-6 props, and the far layer is never empty (skyline, trees, shelves).
- R8 dress each still in this order: near-cut object, back wall or skyline, mid props, small clutter. Then check against R1-R5.
