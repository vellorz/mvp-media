# lookcheck: the mandated Antigravity look check (rules 426, 432-437; STYLE_ENFORCEMENT_MATRIX rows 1-27)

First coded Nov 30 2026 by the Lyon builder thread, for London, Stockholm, Amsterdam, Lyon and every later build.
Every line is BLOCKING (432, 434, 436). Owner line printed at the top of LOOKCHECK.md:
`STYLE: N of 27 rows PASS, FAIL list: ...`. Zero FAIL and zero PENDING to hand off.

## Files
- `lookcheck.py` the check + style-frame sheet generator (our frame beside 2 Rick frames per row, PASS/FAIL, value).
- `lookcore.py` the frame measurers (tone/vignette = new-analysis-8 tone.py maths; lap1080 = spotcheck/lap1080.py maths).
- `rick_index.py` builds the Rick reference index (videos 01-25, one frame per 2 s, metrics + 360x640 jpgs).
  The index is on the project mount only (Rick frames never go in the public repo):
  `handoff/2026-11-29_sunday-run/shared-rig/lookcheck/rick_index/`.
- `calibrate.py` fits Claude's measurers to Antigravity's per-video Rick table (EXT_REPORT.md) and writes `CALIBRATION.json`.
- `shotlist_template.json` every field the check reads, with comments in `_doc`.

## Run
```
pip install opencv-python-headless pillow numpy
# style frames, BEFORE any render (owner order Nov 30): one PNG per scene from the real build
python3 lookcheck.py shotlist.json --stage stills --out REFERENCE_SHEETS/lookcheck_stills --verifier ver.json --probes probes.json
# Gate 2, on the small preview or master
python3 /path/kineticcheck.py video.mp4 --json > kin.json
python3 lookcheck.py shotlist.json --stage gate2 --video video.mp4 --kinetic-json kin.json --verifier ver.json --probes probes.json --out verify/lookcheck
```
Outputs: `LOOKCHECK.md`, `LOOKCHECK.json`, `STYLE_FRAMES.md`, `sheet/row_01..27.jpg`, `sheet/STYLE_SHEET.jpg` (all rows, one page).
Exit code 0 only when every row, shot-list line and pacing line passes.

## Status words
PASS; FAIL (blocks); PENDING (verifier answer or probe result missing: blocks too); NA-STAGE (needs the moving
video, stills stage only: relight curve, GOP, red bleed, kinetic; re-run at gate2).

## What the shot list must carry (missing data FAILS, it is never skipped)
Per scene: id, start, end (frames), beat (day/lit/dark/storm/noir/tunnel), vignette (daylight/pool/iris/open),
exterior, sky ([y0,y1] fraction of frame height or null when no sky is in frame), shot (wide/medium/close/ots),
speaking, head_boxes (box, speaking, focal, skin_ref), char_boxes (box, torso, key_side, hero, costume_texture, shading),
fg_bokeh + fg_box + focus_box, macro, busy_or_dark + pale_rim, visible_light_source + shadow ('directional'), organic,
still (stills stage). Video level: genre, tier, looks {410,411,412,429,430,433: 'used' or 'not needed: reason'},
relights, fx_cards (border_px), gags, reflective_surface {name, roughness, scene}, roughness_range, captions
(box, stroke_px, scrim), acts (easter_eggs), prop_state, origin_props, opener_transient_f, hook, transitions
(type cut/dissolve/whip/portal/dive, at, len, peak), holds (start, end, reason), edit_mode, new_archetype, number_beats.
Boxes are [x0, y0, x1, y1] fractions of the frame; dump them from the blend (camera projection of the rig cards)
rather than guessing.

`--probes` json: shadowcheck_outdoor, shadowcheck_indoor (PASS/FAIL text from shadowcheck.py / dshadowcheck.py),
upright_H (BODY336), pause_detector (PASS/FAIL text).
`--verifier` json: {"9": {"verdict": "PASS", "frame": 412, "reason": "...", "scene": "S04", "crop": [x0,y0,x1,y1]}, ...}
for rows 9, 11, 12, 13, 14, 17, 18, 20, 22, 28, answered by a verifier who did not build the video.

## Measurer tiers and calibration (CALIBRATION.json)
Printed next to each number: [M2] two measurers, [M1] Antigravity alone, [INF] inferred band, [CAL] Claude's measurer
fitted to Antigravity's per-video Rick values. Agreement with Antigravity on Rick 01-25 (24 videos):
see `fit` in CALIBRATION.json (lap1080, luma, vignette within a few %; Sobel threshold, colour-blind threshold,
red-bleed definition and 120 px ratio fitted; rank correlations printed). Where Claude's measurer and Antigravity's
disagree the band is still blocking (436) and the miss is explained in FINDINGS, never ignored.
Rows 4, 26, 27 (owner's named graphic terms: gradients, palette, grain) use INFERRED bands; their Rick pass rates
are in `fit.rick_values` and are written back through the doc loop.

## Texture goes in the sets, not the grade (coordinator note Nov 30)
Row 8 (lap1080) and row 27 (grain) are passed by modelling texture (wood grain, mortar, cobbles, fabric weave,
bump) and ink in the sets, never by sharpening or noise in the post grade.

## example_london_r2/
A test run on London r2 (small preview) with a TEST shot list whose boxes and beat types were guessed, run before two fixes
(first-failing-scene on the sheet; 2K-master guard). Its ink / shading / skin / beat lines are not a real verdict on London;
the real run uses London's own shot list. Real London r2 2K lap1080 = 223 (gate 600).

- Row 28 (rule 438, Nov 30): limb freedom. Shot list `limbs` {noodle, mitten_hands, smear}; measured leg tube width 12-15 px @1080 on hero characters in medium/close/OTS scenes (median dark run below the torso box, INF measurer); verifier answer for row 28 (curvature, no elbow corner, names the stretch/smear gag frame). Owner line is now N of 28.

## Change Dec 1 2026 (Lyon builder): row 7 contour measurer reads the figure, not the wall
`lookcore.contour_width(a, box, torso=None, full=None)`. Before, each half box took its LARGEST ink component, which in street
shots was often the brick-mortar net, the cobble joints or the caption stroke. With `torso` and `full` (the shot list's `torso`
and whole `box`, which lookcheck now passes), the figure is the ink component on the full box whose outline ENCLOSES the torso
centre. Each half's width is then read from that component's ridge inside the half only. If no component encloses the torso, the old
rule is used. The pass band (lit 4-8 / shadow 8-20 px @1080) is unchanged: this corrects what gets measured, not the threshold.
Needs an accurate `torso` box in the shot list (card-derived torso boxes can sit beside the body; Lyon derives it from a
per-character mask render, see sun-lyon refine_boxes_lyn.py).
Re-scored for comparison: Lyon r12 (old card boxes) gives 1/33 PASS with both measurers. On the r13 test grade the new measurer
corrects the mortar misreads (S04 carter right half 0.9 -> 4.7 px, S06 tw 0.0 -> 4.7, S07 mc 2.8 -> 4.7) and leaves the rest equal.
Known limit: dark garments (grey < 90/255) are ink to `ink_mask`, so the outline and the garment fuse and the ridge reads the
garment width. Keep garments mid-tone where the contour must measure, or treat those lines as INF.
