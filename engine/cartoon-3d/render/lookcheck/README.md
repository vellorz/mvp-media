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
for rows 9, 11, 12, 13, 14, 17, 18, 20, 22, answered by a verifier who did not build the video.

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

## Measurer changes Nov 30 (Amsterdam's questions)
- Row 26: the Rick palette reference is now the Rick frame, among those in the scene's beat light band, whose palette is
  closest to ours (before: the one luma-nearest frame, the same for every setting). Pin a setting-matched frame with
  `palette_ref: [vid, t]` in the scene for a stricter test.
- Row 10: head flat and torso falloff now measure only the modal colour of the box (skin; the outer garment), so eyes,
  mouth, hair, ink and a second garment or pattern colour are not counted. Not yet calibrated on Rick heads (the Rick
  index has no head boxes): [INF].
- Row 1: a dark beat checks speaking heads, else focal heads, else every head. A dark scene with no face in frame passes
  when it declares `speaking: false` and `faces_in_frame: false`.
- Row 27: grain is separated from set texture. Stills: add `still_seed2` (same frame rendered with another Cycles seed)
  and the row measures seed-pair noise, where texture cancels. Gate 2: temporal frame-to-frame noise on static pixels.
  Without either it falls back to the old spatial residual and says so.
- Row 7 (London + Amsterdam, Nov 30): the old set-ink test (blackhat mask, hybrid cap 5 %) passed only 6.7 % of Rick's own frames and
  counted dark panes/doorways as ink. Now: thin dark lines only (mask minus a 5x5 opening) at 360 px, whole frame minus the caption
  band, PASS inside Rick's p5-p95 for the SAME ink tier (EG-05 tier list; bands in `thin_ink_rick.json`: heavy 0.44-6.84 %,
  hybrid 0.62-8.56 %, explainer 0.20-2.07 %, PBR 0.83-11.62 %). Rick passes 90 % by construction; the band is wide because the
  measure cannot separate set ink from cast ink on Rick (no boxes) and tiers overlap. Character contour now measures only the
  outer silhouette (ridge of strokes touching the figure's outside; synthetic 5/10/15 px outlines read 6.4/10.0/16.2 px); the
  4-8 / 8-20 px band is unchanged and not yet checked on Rick heads.
