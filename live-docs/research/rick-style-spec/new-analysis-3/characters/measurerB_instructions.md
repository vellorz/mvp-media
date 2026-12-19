# Measurer B instructions: character build and line (v4, characters track)

You are a blind second measurer. You get ONLY gridded crop images. Do not open any video, JSON with measured values, logs, guide or earlier reports. Do not guess a value that you cannot see; write null and say why.

## Input
- Pack: `/root/work/scratch_characters/crops/` (private; never copy anywhere public).
- `pack_index.json` lists every crop pair: `item_key`, `frame`, `body_crop` (whole character), `head_crop` (head close-up). Read only the fields `item_key`, `frame`, `body_crop`, `head_crop`, `body.zoom`, `head.zoom`.
- The character to measure is the one directly under the small RED TRIANGLE (the triangle sits on or just above its head). Ignore every other character.
- Grid: lines and labels are in FULL-RESOLUTION frame pixels (frame 1080 x 1920). Body crops: thin lines every 50 px (or 10 px for small characters), labels every 100 px (or 50). Head crops: thin lines every 10 px, labels every 50 px. The red ruler bar in the bottom margin shows the labelled step. Read every position as a full-resolution x or y by interpolating between grid lines; report numbers in full-res px (decimals allowed).

## Definitions (same for every measurer)
- HEAD FILL = the flat light area of the head INSIDE the dark outline (no outline, no hat, no hair). Eyes and mouth inside it count as fill.
- H = width of the head fill at its widest row (left fill edge to right fill edge).
- head fill top = first row of visible fill (under a hat or hair if any); head fill bottom = chin edge of the fill.
- head_aspect = (fill bottom - fill top) / H.
- TORSO = the coloured body shape below the head (fill only, outline excluded). torso bottom = lowest row of the torso fill (hem or crotch). torso width = widest horizontal extent of the torso fill, arms excluded.
- torso_h = torso bottom - head fill bottom.
- SOLE = lowest dark ink pixel of the feet/shoes. leg length = sole - torso bottom. total height = sole - head fill top.
- If the sole is hidden (frame bottom, caption text, object, another character) write null for sole, leg and total.
- OUTLINE width: thickness of the dark ink line around the head, measured perpendicular to the edge from the fill edge to the outer edge of the dark ink. Measure on the LEFT half and on the RIGHT half of the head (not on the chin, not where hair or a hat touches the line); give the typical (median) width of each half. Measure the dark ink only: the thin light glow (halo) next to the line is NOT ink. Use the head crop (10 px grid).
- ARM thickness = width of the dark arm stroke across its middle, perpendicular to the stroke. LEG thickness likewise at mid-leg. If the arms are inside sleeves (coloured, not dark strokes) write the sleeve width and set arm_note "sleeve".
- HAND = widest extent of the hand shape (fill, outline excluded). FOOT = widest horizontal extent of the dark foot/shoe.
- EYES: eye height = vertical size of one eye's dark shape (mean of both); eye spacing = horizontal distance between the two eye centres. eye_shape: "round" (height/width 0.77 to 1.3), "tall oval" (> 1.3), "wide oval" (< 0.77, also closed lines and arcs), "ring" (glasses or ring eyes with a light centre).
- arm_class / leg_class (one of): "rigid card" (straight, no bend), "jointed 2-segment" (two straight pieces meeting at a clear angle), "curved noodle" (one continuously curved line), "hidden" (inside costume or not visible).
- fully_visible: true only if the whole character from head to soles is visible and unoccluded in this frame.

## Output
Write ONE JSON file `/root/work/scratch_characters/measurerB_characters.json`:
```json
{"measurer": "B (blind, crops only)", "items": [
 {"item_key": "...", "frame": 0,
  "fill_left_x": 0, "fill_right_x": 0, "fill_top_y": 0, "fill_bottom_y": 0,
  "torso_bottom_y": null, "torso_left_x": null, "torso_right_x": null,
  "sole_y": null,
  "outline_left_px": null, "outline_right_px": null,
  "arm_thick_px": null, "leg_thick_px": null, "hand_w_px": null, "foot_w_px": null,
  "eye_h_px": null, "eye_w_px": null, "eye_left_cx": null, "eye_right_cx": null, "eye_shape": null,
  "arm_class": null, "leg_class": null, "fully_visible": false,
  "head_color_hex": null, "torso_color_hex": null, "outline_color_hex": null,
  "note": "what was hidden / uncertain"}
]}
```
One entry per crop pair (190 pairs). Coordinates are full-res px. Do not compute ratios; the orchestrator computes them with the same formulas for every measurer. Work through the crops in pack order; for each, look at the head crop first (fill edges, outline, eyes), then the body crop (torso, limbs, sole).
