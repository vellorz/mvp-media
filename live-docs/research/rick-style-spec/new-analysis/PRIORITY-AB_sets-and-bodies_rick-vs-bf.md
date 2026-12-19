# PRIORITY A/B: sets and bodies, Rick vs Black Friday round 3 (measured)

Author: design-synthesis analyst. Date: 2026-11-19. Scope: the two gaps the owner flagged. **A** is that our sets read as clean computer 3D. **B** is that our bodies are stiff rectangles.

Reference use only. Rick's characters are described only by build attributes, as ratios and angles. Nothing here copies his designs.

## 0. Method, files, conventions

### Frames and scaling
- **Rick frames are 1-based.** fN means `/root/work/<vid>/f/NNNN.jpg`. Full-res extracts were made with `ffmpeg -ss (N-1)/30`.
- **BF frames are 0-based** (the shot ranges in the brief). They were extracted from `BlackFriday_Philadelphia_round3_2k.mp4` with `ffmpeg -ss N/30`, then scaled 1440x2560 to 1080x1920 (`scale=1080:1920:flags=area`).
- So both sides are compared at the **same 1080x1920 scale**. Every "px" below is at 1080 W / 1920 H.

### Frames measured
- **Rick: 31 frames** from all 7 videos.
  - #21: f260, f349, f435, f1030, f1200, f1620
  - #22: f20, f640, f960, f1240, f1290, f1990
  - #23: f100, f1120, f1250, f1420, f1820
  - #24: f5, f9, f21, f585, f760, f882, f1095, f1130
  - #25: f13, f225, f320, f560, f900
  - #10: f450, f600, f1200, f1350
  - #14: f10, f320, f800, f1280
- **BF: 22 frames**: f60, 200, 300, 390, 460, 490, 540, 600, 690, 810, 900, 960, 1000, 1070, 1090, 1140, 1170, 1300, 1440, 1500, 1650, 1720.
  - Exteriors: S01, S03, S04, S08, S09, S11, S15, S16.
  - Interiors: S05, S06, S12, S14.
  - Body types: tall (cop, shopper, exec81, mullet, perm, fangold), round (owner, oldcop, tourist, granny), short (thief, paperboy, fanblue, kid).

### Scripts
All scripts are in `/root/work/zoom/ab/`. Raw outputs are `measA.json`, `inkscan.json`, `trough.json`, `tfill.json` and `tables.md`. Contact sheets are `cs_*.jpg`, `ov.jpg` (patch boxes), `ec_*.jpg` (1:1 edge crops) and `inkmasks.jpg`.

- **`measA.py`** (per hand-placed set patch, mostly 256x256; boxes drawn in `ov.jpg`)
  - Rec.709 luma std, averaged over non-overlapping 8, 32 and 128 px blocks.
  - Laplacian variance (fine detail).
  - Canny(50,150) edge %, and stroke count = Canny components ≥ 10 px per 100x100 px.
  - Thin dark lines: blackhat 15 px > 40 and luma < 90. Reports %, median width from the distance-transform skeleton, and median colour.
  - Tone bands: histogram peaks in 64 bins with a > 1 % floor.
  - Gradient classes: flat (|g| < 0.5), ramp (0.5-4) and step (≥ 12 levels/px).
  - Specular blobs: luma > 200 and > local mean + 40, 3-2000 px.
  - Frame palette: k-means 8 on 135x240, hue count, sat, p2/p98.
- **`trough.py`**: samples 4000 Canny edge pixels inside a set-only box. Takes a ±12 px profile across each edge. Counts an "inked edge" when the centre minimum is > 30 levels below both sides and < 110. Reports the share of such edges and the median width.
- **`inkscan.py`**: line-like dark components (luma < 0.6 x closing-31 background), with skeleton length ≥ 4x width. Reports count per 100k px, width and colour.
- **Visual audit**: 1:1 300x300 crops at the most edge-dense spot of each set box (`ec_rick.jpg`, `ec_bf.jpg`). Classification is by eye; see A.1.
- **Bodies**:
  - `scan.py` (row/column dark-run scans) and `tfill.py` (Lab flood fill of the costume inside a box, holes filled, checked in `tfill.jpg`).
  - Cream head blob bbox for head width.
  - BF character geometry is read **exactly from the source** (`src/cast.py`, `src/lib.py`), then checked on renders.
  - Angles are from 3 points read off 25 px grids (`fg1.jpg`, `g1-g4.jpg`); ±8° [by eye].

### Comparison sheets
In `priority-ab_sheets/` (11 JPG, 125-410 KB each):

| sheet | content |
|---|---|
| A1 | masonry vs brick |
| A2 | siding vs storefront |
| A3 | bark and rock strokes vs office |
| A4 | Rick clean-CG sets vs BF inked sets |
| A5 | ground planes |
| A6 | full frames: sharpness and saturation |
| B1 | tow driver vs shopper |
| B2 | rich man vs owner |
| B3 | sheriff vs cop |
| B4 | line of action |
| B5 | pose timing strips |

Sheets A1-A5 are 1:1 at 1080x1920. B1-B3 are scaled so each head is 300 px wide.

---

## A. PRIORITY A: what makes Rick's sets read as drawn or painted, and what BF lacks

### A.0 Verdict in one paragraph
**"Ink lines on set edges" is mostly not what Rick does, and BF already does it.**
- In the 1:1 audit of 32 Rick set crops, dark contour lines on set geometry appear in **7/32**: #22 f20 and f640 (masonry), #14 f1280, f800, f320, #10 f1200 and f1350. In the five newest videos (#21-#25) that is **2/24**, both from #22.
- In BF, a dark hull outline sits on set object edges in **10/10** set crops. BF's lines are thicker: median trough width 4-8 px (BF) vs 2-6 px (Rick).
- What really separates the two is **fine-scale painted surface detail**. On wall and ground patches, Rick vs BF medians:

  | measure | Rick | BF | ratio |
  |---|---|---|---|
  | Laplacian variance | 142 | 11 | 13x |
  | Canny edge % | 3.6 | 1.3 | 2.7x |
  | strokes per 100x100 | 3.1 | 1.3 | p90 26 vs 3.4 |
  | 8 px luma std | 5.3 | 3.8 | p90 20 vs 7.5 |

- At 128 px both are the same (22.6 vs 21.0), and the number of tone bands is the same (5 vs 5).
- So BF has the large painted gradients but none of the small marks: mortar, bevel lips, siding dashes, bark dashes, cracks, grain, grass blades, asphalt grit.
- BF then blurs what little texture it has. Every BF camera uses DOF f/5.6 (`lib.cam`, `scene.py` line 15). Facades are one 1024 px card over an 8 m face, about 128 px/m (`scene.building`, `paint.facade`). Renders use 8 samples with OIDN.
- Set-to-head sharpness ratio (99th-pct gradient of the set patch / head region): **Rick median 0.35, BF 0.22**.
- BF set surfaces are also more saturated: patch sat **median 0.51 vs Rick 0.39**. Rick keeps walls and grounds greyer and lets the characters and props carry colour.

### A.1 Ink on set edges: counts (1:1 visual audit, `ec_rick.jpg`, `ec_bf.jpg`; crop centre = most Canny-dense 300x300 in the set box, which biases toward detailed areas)

| class | Rick #21-#25 (24 crops) | Rick #10/#14 (8 crops) | BF (10 crops) |
|---|---|---|---|
| (1) dark contour line on set object edges or block joints | **2** (#22 f20, f640 masonry) | **5** (#14 f1280 stone, f800 throne trim, f320 tracery; #10 f1200 fence and flowers, f1350 porch rail) [f800/f320 may be painted pattern: uncertain] | **10** (f300, 540, 690, 810 [crop mostly a head: uncertain], 900, 960, 1000, 1140, 1500, 1650) |
| (2) drawn marks inside surfaces, no silhouette ink | **6** (#21 f435, f1200 siding dashes; #23 f100 crack decal, f1120 rock hairlines, f1820 painted rock strokes; #24 f882 bark dashes) | 0 | 0 |
| (3) clean CG: no lines, lit edges only | **16** (#21 f260, 349, 1030, 1620; #22 f960, 1240; #23 f1250, 1420; #24 f5, 585, 760, 1095, 1130; #25 f225, 320, 560) | 3 (#10 f450, f600; #14 f10) | 0 |

Supporting numbers:
- **Dark-trough share of set edges** (trough.py).
  - Rick: median 36 % (1.5 % #22 f1240 to 85 % #22 f20). Trough width median 4 px (2-6).
  - BF: median 31 % (4.8-86 %). Trough width median **7 px (4-8)**.
  - The share alone does not separate them: grass, shutters and plank gaps also make troughs. The width does: BF lines are about 2x wider and sit on silhouettes, not inside surfaces.
- **inkscan** line pieces (per 100k px, width, colour):
  - Rick #21 f435: 13.4, 2.0 px, #5a5a63
  - Rick #24 f882: 23.7, 4 px, #684d38
  - Rick #24 f1095: 0.5
  - BF f300: 3.3, 5.2 px
  - BF f1650: 7.1, 4 px
- **Rick ink colour is never black on sets.**
  - #22 masonry #352d22 / #34382f.
  - Bark #463a27 / #684d38.
  - Siding #5a5a63.
  - #23 rock crack about 7 % darker than the wall (#8e5d32 on #986737, per 23/analysis.md 5.4).
  - BF hull emission is (0.02, 0.016, 0.014) linear, about #261f1c sRGB (`lib.ink`); measured #1f-#42 dark browns.

So the owner's word "inked" needs care. In Rick, "drawn" means **marks painted inside the surface**, usually mid-dark and 2-4 px, while the geometry edges stay soft. The exception is masonry and old-style #10/#14 props, where joints get 3-6 px dark lines.

### A.2 The cue list: how often Rick has it, and whether BF has it
n = 31 Rick frames (18 with set patches measured) and 22 BF frames (12 with set patches).

| cue | Rick: how often | Rick evidence (video f) | BF has it? | BF evidence |
|---|---|---|---|---|
| Fine painted surface marks (std8 ≥ 5 or Lap var ≥ 100) | **ALWAYS** on at least one hero surface per frame. Lap var ≥ 100 in 20/35 patches, std8 ≥ 5 in 21/35 | #22 f20 masonry 719; #21 f435 siding 368; #24 f882 bark 685; #23 f1120 rock 332; #14 f800 wall 775; #10 f600 siding 554 | **NO**: Lap var ≥ 100 in 4/22 patches, and those are DOF-free ground (f960 street 112, f1650 facade 166, f810 walk 201, f900 facade 148) | f960 brick 9.5; f300 wall 10.4; f690 desk 3.9; f1650 sidewalk 2.2 |
| Mortar / joint lines on masonry, dark 3-7 px, with a 2-3 px lit bevel lip | SOMETIMES: 3 videos (#22 f20, f640; #14 f1280; #22 L1-L3 logs) | 22_20 blackhat width 3.8 px #352d22; bevel lip luma 188-211 (22/analysis g.A2) | **NO**: paint.facade bricks are 46x18 px rectangles with 1 px gaps of the wall wash colour, not dark; lost under DOF | f960, f1000 brick patch blackhat 0 % |
| Hairline dash texture on siding / boards (2-3 px, 20-40 px long, irregular) | OFTEN in suburban sets (#21 f435, f1200; #10 f600 lit grooves) | 21_435 line pieces 13.4 per 100k px, w 2 px | NO | f300, f390 facades flat |
| Short dark strokes on bark / rock / wood (4-5 px x 15-25 px) and crack decals | OFTEN (#24 f290, f372, f882, f1748; #23 f100, f1020, f1120, f1820; #24 road cracks f1129-1270) | 24_882 bark 22.6 strokes per 100sq; 23_1120 rock 37.1 | NO: `paint.strokes()` exists (alpha 60, width 2) but at render scale it is invisible: f690 desk 0.15 strokes per 100sq | f690, f1140 |
| Ground with high-frequency grit / blades | ALWAYS where ground is in frame (grass, asphalt, gravel, sand) | 21_260 road std8 27.7, edge 36.8 %; 21_435 grass edge 31.6 %; 24_585 asphalt 768 | NO: sidewalks are flat tiles | f1650 walk std8 0.76; f300 4.4 |
| Large painted gradient across a lit wall (std128) | ALWAYS, and BF has it too | Rick median std128 22.6 | **YES** (median 21.0) | f960 28.9, f1650 53.8 |
| Posterised tone bands on surfaces | NOT a Rick cue: bands 5 (2-11) | — | same, 5 (3-7) | — |
| Soft lit shading, flat (gradient < 0.5) area | Rick 35 % flat, 40 % ramp, 5.8 % step | — | BF 49 % flat, 37 % ramp, 3.5 % step: more dead-flat area | — |
| Specular / gloss highlights | OFTEN on cars, metal, glass, wet roads, sun glints in grass (spec blobs p90 68 per patch; #21 cars f68, f123, f600; #23 shotgun, pan) | 21_435 grass 90, 22_20 grass 130, 21_1030 window 152 | RARE (p90 8). Materials are roughness 0.8-0.9, specular 0.2-0.3; cards specular 0 (`lib.surf/flat/card_mat`) | — |
| Contact shadows / AO | ALWAYS (soft cast shadows of figures and props; AO in corners, #24 f1095 ceiling joists; #21 f260) | per-video analyses | YES: Cycles + `shadowblob` card under each character | f300, f490 visible blobs |
| Ink hull on set object silhouettes | RARE in new videos (A.1) | — | **YES, everywhere**, 4-8 px | A4 sheet |
| Backdrop type | 3D sets with parallax + painted sky gradients / cloud cards (21_260 sky std8 0.39, flat); flat painted horizon cards (22 f1750 terraces, 24 wheat plane) | — | YES: painted skyline cards (f1500 skyline edge 0 %, std8 2.4), painted skies | similar, not a gap |
| DOF on sets in medium shots | SOMETIMES; MS walls stay readable: set/head sharpness 0.21-0.91, median 0.35 | 22_20 0.64-0.68; 10_600 0.68; 14_1280 0.42-0.91; 23_1250 floor 0.06 | ALWAYS strong (f/5.6 on every camera): median 0.22 | f960/f1000 brick 0.13; f1140 desk 0.14 |
| Palette: set surfaces | grey-ish surfaces, patch sat median 0.39 (p10 0.13), colour carried by costumes and props; frame sat median 0.42 (0.20-0.63); hues 3 (2-5) | — | surfaces saturated, patch sat 0.51 (p90 0.75; red brick 0.81-0.83); frame sat 0.505, hues 4 | — |
| p2 / p98 luma | p2 median 0.099 (0.002-0.154), p98 0.94 (0.72-1.00) | — | p2 0.077 (0.043-0.111), p98 0.95 | not a gap |
| In-world lettering and decals | OFTEN: 7/31 frames (#21 f349 PAID, f1030 days-since sign; #23 f1250 calendar, f1820 chalk "10 FT"; #24 f585 tow board, f760 YOUR SPEED, f882 DON'T HIT) | — | YES: 7/22 (prices f300/f390, roster f540, NOV 1961 f690, BIG FRIDAY f900, BALTIMORE NEWS f1070, newspaper f1500) | parity, not a gap |
| Frame-level Canny edge % | median 6.9 (2.8-12.4) | — | median 1.9 (1.2-5.4) | the clearest single number for "drawn busy-ness" |

### A.3 Root causes inside the BF pipeline (from `src/`, read only)
1. **Texture density.**
   - Facades are a single `paint.facade` image, 1024x1536, fitted over an 8x12 m card: `card_mat` on `building()` front, about 128 px/m.
   - Side walls use `surf(...,gen=True)`: one image stretched over the whole box.
   - In an MS the camera sees about 2-4 m across 1080 px (270-540 px/m), so the paint is magnified 2-4x. Marks under about 3 texels become mush.
   - Rick-like marks need **≥ 512 px/m on anything within 6 m of camera** [derived].
2. **DOF f/5.6 on every camera** (`scene.py` line 15: `cam(n,LENS[n],5.6)`) blurs the sets behind every medium shot (A6: f960 brick sharpness 0.13).
3. **Low samples + denoise** (`render_setup(100,8)`, OIDN) likely smooths fine albedo detail further. [uncertain: not isolated; test by rendering one frame at 64 spp with no denoise and comparing Lap var.]
4. **Paint marks too faint and too few.**
   - `strokes()` uses alpha 60, width 2.
   - Bricks are separated by 1 px of the wash colour, not a dark joint.
   - There is no bevel highlight and no crack or dash layer.
5. **Ink hulls on everything with > 4 vertices** (`lib.ink`). The width is `0.009 + 0.0062*sqrt(size)` m, giving the 4-8 px silhouettes measured. This is a cue Rick barely uses in #21-#25, and it is what reads as "cel-shaded CG".

---

## B. PRIORITY B: bodies

### B.1 Measured builds
H = outer head width (fill + outline). Rick torso fill by `tfill.py`; head by cream-blob bbox + scans. BF by source geometry (exact) + render check.

| character | head px (% W) | torso max width (x H) | torso width top / mid / bottom (fraction of max) | torso height (x H) | torso bbox fill | corner shape | legs visible length (x H) | limb thickness px (% H) | elbow / knee in pose | spine lean | hands | feet |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rick #24 f585 tow driver | 272 (25 %) | 0.62 fill / ~0.68 outer | 0.85 / 1.00 / 0.73 | 0.89 | **0.81** | rounded top, full round bottom | **~1.45** | legs 14-15 (5.3 %), arms 15 (5.5 %) | elbows ~165-175 (hanging), knees 180 | ~0 | dark balls ~25 px (9 %) [by eye] | small dark stubs |
| Rick #24 f5 planter | ~173 (16 %) | 0.73 fill | 0.85 / 1.00 / 0.80 | 1.02 | **0.86** | capsule | ~1.0 [uncertain] | 11-14 (6-8 %) | f9: knees ~110-140, torso tilt ~40° | 0 then 40° (f9) | dark dots | stubs |
| Rick #24 f1095 mechanic | ~168 (16 %) | 0.68 fill | 0.77 / 1.00 / 0.78 | 0.95 | **0.83** | rounded rect | — | 10-11 (per 24/analysis) | — | ~30° lean f1103-1109 (24/analysis) | — | — |
| Rick #23 f1120 rich man | 390 (36 %) | 0.53 fill / ~0.58 outer | 0.41* / 1.00 / 0.83 (*V collar) | 0.83 | **0.75** | bean, round bottom | ~1.2 | legs 19-25 (5-6.4 %) | **elbows 129° / 134°** (hands on hips), knees ~175 | slight contrapposto | dark mittens | short angled strokes |
| Rick #24 f882 sheriff | 359 (33 %) | ~0.80 outer (scan 288 px) | — | 0.92 | 0.60 [mask broken by pockets, uncertain] | rounded rect | ~0.7 (wide stance) | legs 23-26 (6.4-7.2 %) | elbow ~166°, **knees ~156° bowed** | 0 | balls 40-45 px (24/analysis) | small ovals |
| Rick #23 f1250 miner | 319 (30 %, 23/analysis) | 0.91 fill (arm overlaps) / 0.96 (23/analysis) | 0.83 / 0.92 / 0.97 | 0.79 | **0.74** | fat bean | ~1.0 [uncertain] | legs 20 (6.3 %) | — | 0 | — | — |
| Rick #22 f1240 soldier (white) | ~200-225 [uncertain] | ~1.05-1.2 | 0.94 / 1.00 / 0.35 | ~1.2-1.4 | **0.77** | tube, rounded hem | ~1 | 8-12 (22/analysis) | straight legs in reaction | 0 | — | — |
| Rick #22 f20 hero (crouch) | ~350 (32 %) | ~0.9-1.0 (22/analysis) | — | ~1.0 | — | pear | — | 12-16 | **elbows 90-110, knees 130-150** | **15-25° C-curve** | dark mitts | dark ovals |
| Rick #25 f225 hero | 295 fill (27 %) | 0.48 fill [stripe mask partial, uncertain] | 0.50 / 0.83 / 0.64 | ~1.0 | 0.69 [uncertain] | tube widening to hip | ~1.3 | 18-19 (6 %, 25/analysis) | straight | ~0 | mittens | — |
| **BF "tall"** (cop, shopper, exec81, mullet, perm, fangold) | MS 29.8-39 % (f540, f300) | **0.82** (hem) | **0.62 / 0.81 / 1.00**: narrow top, widest at hem | **1.31** (render f300: 546/416 = 1.31 ✓) | **0.81** | **trapezoid, sharp corners (radius 0)** | **0.33** source (render f300 ~0.16) | legs 34 mm coloured tube with a 6 mm centre line (5.8 %, no outline); forearm 18.6 mm black (**3.2 %**); sleeve 62 mm (10.6 %) | **elbow 180 always** (one rigid card), knee 180 always | **0° always** (billboard Z-locked; no root rotation in scene.py) | **cream ball with outline**, 64 mm (11 %) | dark shoe ovals 140x74 mm (0.24 H) |
| **BF "short"** (thief, paperboy, fanblue, kid) | — | 0.82 | 0.75 / 0.87 / 1.00 | 1.13 | 0.875 | trapezoid, sharp | 0.36 | same | same | 0° | same | same |
| **BF "round"** (owner, oldcop, tourist, granny) | 34 % (f810) | 0.92 | ellipse | 1.35 | 0.785 | ellipse | 0.26 | same | same | 0° | same | same |

Outline weights:
- **Rick head outline**: 7 px on a 359 px head (#24 f882, 2.0 %); 5-18 px (#24 f585); 10-24 px (#23 f1120, 2.6-6 %); 6-22 px varying (#25 f225, 25/analysis).
- **Rick body outline**: about equal to the head outline (24/analysis g.B8; 22/analysis g.B2).
- **BF head outline**: 19 px on an 800 px disc = **2.4 % H** (`cast.OUT`). Render: 9-12 px at 1440 W (visual_report C2).
- **BF body outline**: 19 px on the 800 mm body card = 19 mm = **3.2 % H**. Render f60 torso side 8-9 px at 1080 W (scan.py row 1000).

So **BF body outline is not thinner than the head outline**. The round-3 visual report's "bodies outlined as heavily as the head" is not the gap; the shape is.

Other build points (both sides):
- **Neck**: none in Rick (all frames) and none in BF (a skin plane hides the joint; `lib.char` neck).
- **Arm attachment**:
  - Rick: arms leave the torso side at 15-35 % of torso height, as lines from inside the outline (#24 f585, #23 f1120).
  - BF: pivot at the shoulder corner (`GEO` shx 0.17-0.21 m, shz 0.84-0.97 m). The sleeve card is a rounded rectangle 62 mm wide that reads as a stiff tube.
- **Shading on the body**:
  - Rick: flat fill with at most a soft painted highlight. Patterned fills are common: #22 quilt and plaid; #23 f1250 shirt gradient.
  - BF: soft left-to-right darkening gradient (alpha up to 70) plus 6 vertical fabric lines (`cast.body`).

### B.2 Body proportions summarised (in head widths H; total height includes the head)
- **Rick (new videos)**: head 0.75-0.85 H tall (heads are wider than tall, w:h 1.2-1.5).
  - Torso **0.8-1.0 H** tall and **0.55-0.8 H** wide (wider, 0.9-1.2, for "heavy" characters).
  - Legs **0.7-1.5 H**; total figure 2.4-3.2 H.
  - **Torso height < head width in 6/7 measured**; legs ≥ torso height in 4/6.
- **Rick (older #10, #14)**: long robes and coats to the ankle (#14 f800 emperor robe from y≈950 to ≥1900, about 2.9x the 330 px head; #10 f600 shovel man coat 1.2 H+). This is the build BF copied. #10 and #14 are older than #21-#25; the newest build is the short bean on long legs.
- **BF**: torso **1.13-1.35 H** tall, legs **0.26-0.36 H**; total about 2.5 H (f300 render: 1039/416).
  - **Same total height as Rick, but the torso/leg split is reversed.** Leg/torso ratio: BF 0.19-0.32 vs Rick #21-#25 0.76-1.65.

### B.3 Poses and timing
- **Rick snaps.**
  - #24 f7 stand to f9 bend (one in-between at f8); held f9-f19; snap upright f20 to f21 (1 f). Sheet B5, frames stepped one by one.
  - 24/analysis: snaps 1-4 f, holds 3-109 f.
  - 22/analysis: shot 6 about 10 poses, shot 7 6 poses averaging 37 f, snaps 1-6 f.
  - Bends are angular: elbows 90-134° when working or posing (#22 f640, #23 f1120); legs bow (knees ~156°, #24 f882) or crouch (110-150°, #22 f20, #24 f9).
  - Whole-bean tilts of 20-45° carry the line of action (#24 f9 ~40°, #24 f1103 ~30°, #22 f20 15-25°).
  - Standing reaction poses keep straight legs (#22 f1240, #25 f225, #24 f585).
- **BF drifts.**
  - Only the arm cards rotate, around the shoulder: S01 cop right-arm keys at f0, 14, 24, 46, 70, 90, 118, 136 (−95° to −165°); left-arm keys at f0, 30, 60, 96, 140 (`scene.py` 172-175).
  - Interpolation is Blender's default ease, so the arm is in continuous motion with no hold longer than 0 f between keys.
  - There are 17 `arm()` key groups in the whole film; the head bobs ±7° over 9 f (`lib.bob`).
  - Body tilt, knee bend and elbow bend are **impossible** in the rig (one body card, one arm card each).
  - Sheet B5: f0-117 shows the same body silhouette in all 14 samples.

---

## C. Build instructions for the Blender 2D-card-characters-in-3D-sets pipeline (ordered by expected visual impact)

Frequency tags: **ALWAYS** = all Rick frames checked; **OFTEN** = most videos; **SOMETIMES** = 1-3 videos. Numbers are at 1080x1920.

1. **Rebuild the body as a short bean on long stick legs** (ALWAYS in #21-#25).
   - Targets in head widths H:
     - torso height 0.8-1.0 H (not 1.13-1.35)
     - torso width 0.6-0.8 H (0.9-1.2 H for heavy characters)
     - visible legs 0.9-1.5 H (not 0.26-0.36)
     - leg/torso length ratio ≥ 0.9 (not 0.2-0.3)
     - total figure 2.4-3.2 H
   - Keep long coats only as a deliberate costume exception (old #10/#14 build).
   - Evidence: #24 f585, f5, f1095; #23 f1120, f1250; #24 f882; sheets B1-B3.
2. **Torso silhouette = rounded bean, widest at mid or hip, with a round bottom.**
   - Bbox fill 0.74-0.86 (Rick 0.74, 0.75, 0.77, 0.81, 0.83, 0.86).
   - Width at 10 % height ≥ 0.77 of max; at 90 % height 0.73-0.80 of max.
   - Corner radius ≥ 0.35 x torso width at the bottom, ≥ 0.2 x at the shoulders.
   - Never a trapezoid with sharp corners widest at the hem (BF 0.62/0.81/1.00, radius 0).
   - Evidence: tfill.json, sheet B1.
3. **Limbs = one dark monoline per segment, 5-7 % of H thick, no taper, with a real elbow and knee joint.**
   - Rig as two bones per limb, or as 2D curve cards with a mid control point.
   - Arm thickness = leg thickness; colour the outline colour (#20-#2d dark brown/plum), not costume colour.
   - Drop the 62 mm coloured sleeve tube and the 18.6 mm (3.2 %) forearm stick.
   - Evidence: #24 f585 14-15 px / 272 px head; #23 f1120 19-25 / 390; #24 f882 23-26 / 359.
4. **Every held working, talking or reacting pose bends something.**
   - Elbows 90-135° when the arm is in use (#23 f1120 129/134°; #22 f20 and f640 90-110°).
   - Hanging arms 155-175° with a slight bow (#24 f585, f882).
   - Knees 110-150° in effort poses (#22 f20, #24 f9), 150-160° bowed in power stances (#24 f882), straight only in neutral standing reactions.
   - Never 180° rigid arms raised as one straight card (BF S01, S09).
5. **Line of action by tilting the whole bean.**
   - Rotate the torso card (head follows) 15-25° for effort or confrontation, 30-45° for bend/reach/fall (#24 f9 ~40°, f1103 ~30°; #22 f20 15-25°).
   - At least one non-vertical pose per shot that has a character in action.
   - BF is 0° everywhere.
   - Needs a torso pivot at the hips, plus a billboard constraint that only yaws, so the card can still roll.
6. **Pose-to-pose timing.**
   - Hold each body pose 10-40 f (up to about 110 f in deadpan); change pose in 1-3 f (at most one in-between); 3-8 poses per 5 s of on-screen action.
   - Use constant or very short ease keys, not continuous Bezier drift between keys 10-28 f apart.
   - Evidence: #24 f7-9 and f20-21 (B5); 24/analysis g.B9; 22/analysis g.B7.
7. **Sets: add a fine-scale painted mark layer to every surface within about 6 m of camera; the wall must survive at the character's focus distance.**
   - Target set-patch Laplacian variance ≥ 100 (Rick median 142; BF 11).
   - 8 px luma std 5-20 (BF 3.8).
   - Canny(50,150) edge 3-15 % of a surface patch (BF 1.3).
   - Frame-level edge 4-12 % (BF median 1.9).
   - Mark types by material:
     - siding / boards: 2-3 px hairline dashes 20-40 px long, irregular spacing (#21 f435)
     - bark / timber: dark dashes 4-5 x 15-25 px over 3-tone grooves (#24 f882)
     - rock / plaster: 2-3 px wobbling crack lines, std of the straight-fit residual about 2.6 px, plus fleck stipple about 11 % coverage, median fleck 10 px² (#23 f100, f1120)
     - asphalt / gravel: grit noise std8 ≥ 7 plus 3-4 px crack decals (#24 f585, f1129-1270)
   - Lines are mid-dark, about 7-40 % darker than the surface, never pure black.
8. **Texture density and focus.**
   - Paint near-camera set textures at ≥ 512 px/m; no single 1024 px card over an 8 m facade (current about 128 px/m).
   - Drop the global DOF from f/5.6 to f/11-f/16 in MS/MCU so the wall behind the head keeps set/head sharpness ≥ 0.35 (Rick median 0.35; BF 0.22; #22 f20 0.64).
   - Keep strong DOF only for deliberate FG elements and far backgrounds.
   - Raise render samples to ≥ 32, or reduce denoise strength, if a test shows OIDN removing the marks [uncertain].
9. **Remove the ink hull from most set geometry.**
   - Rick #21-#25 shows set contour ink in 2/24 crops; BF 10/10.
   - Keep hulls only on: masonry joints (painted in the albedo, 3-7 px, #22 f20); small hero props and signs (6 px toon outline allowed per guide c); old-fairytale sets in the #10/#14 manner.
   - If kept, use ≤ 4 px and dark-colour-of-the-surface (e.g. #352d22 on stone), not #261f1c everywhere.
10. **Masonry recipe, when a set has stone or brick** (SOMETIMES: #22, #14; ALWAYS when masonry is in frame).
    - Dark joint 3-7 px (#352d22 class, 2-3 px in wides).
    - 2-3 px lit bevel lip (luma 188-211) on the top edge of each block.
    - Block size varies up to 1.7x.
    - In-block mottling: luma variation 150-190 in daylight.
    - Measured on #22 f20: std8 18.3, Lap var 719, blackhat width 3.8 px.
11. **Desaturate set surfaces and give colour to characters and props.**
    - Wall/ground patch saturation 0.15-0.50 (Rick median 0.39); avoid 0.75-0.83 red brick (BF f960, f1000).
    - Frame mean sat 0.37-0.55.
12. **Gloss where Rick has it.**
    - Cars, metal, glass, wet roads and hero props get real specular (roughness 0.2-0.4).
    - Sun glints in grass and asphalt: Rick p90 about 68 highlight blobs per 256² patch; BF p90 about 8.
    - Characters stay flat (no gloss).
13. **Hands and feet.**
    - Hands: dark mitten/ball in the limb colour, 7-13 % H (#24 f585 about 9 %; sheriff 40-45 px on 359), not a cream ball with outline.
    - Feet: small dark stubs or ovals ≤ 0.12 H, not 0.24 H shoes.
14. **Ground cover** (ALWAYS where ground is in frame).
    - Ground needs high-frequency detail: blade grass, grit asphalt, or seamed tiles with 9-12 px painted seams (#22 f1240).
    - Target std8 ≥ 3 and edge ≥ 1 % even on "clean" floors.
    - BF sidewalk f1650 std8 0.76 / edge 0.03 % is too clean.

What NOT to build (tested, not a Rick difference):
- posterised tone bands (5 vs 5)
- heavier body outline (BF body outline is already ≥ the head outline)
- flat painted backdrops (BF has them)
- more in-world lettering (parity 7/31 vs 7/22)
- p2/p98 changes

---

## D. Contradictions with existing documents
- **FIXPLAN_round4.md item 16** ("sets need ink linework") is contradicted. BF already has ink hulls on 10/10 set crops; Rick #21-#25 has set-edge ink in 2/24. The fix is painted surface marks plus less DOF (C7-C9).
- **visual_report.md "Closeness" gap 2** ("bean/tube bodies outlined as heavily as the head"): the outline weight already matches (body 3.2 % H vs head 2.4 % H in source; 8-9 px vs 9-12 px rendered). The real gaps are torso proportion, corner shape, leg length and joints (C1-C5).
- **visual_report gap 1** ("Rick: painted, inked sets") cites only #10/#14 frames. In those older videos set ink is common (5/8 crops); in the newest five it is rare (2/24). Our target should be the newest videos.
- **Master guide c**:
  - **Proportions** "head:body 1:2 in close/medium, 1:3 in wides". Measured totals are 2.4-3.2 head widths; the guide does not split torso vs legs. Add: torso 0.8-1.0 H, legs 0.9-1.5 H.
  - **Pose language** "anticipation 3 f → travel 8 f → settle 1 f". #24 f7-9 and f20-21 snap in 1-2 f with no visible anticipation (also 24/analysis g.B9).
  - **Outline** "Set lines thinner: 2-4 px". This is true only where lines exist. Most new sets have none, and texture marks are 2-5 px mid-dark, not ink.
- **Master guide e**:
  - **Texture** "smooth render, painted surfaces, hatching/stipple only on illustrated inserts". Rick does put stipple and fleck on set surfaces (#23 f100 fleck layer 11 % coverage; #24 bark strokes).
  - **Edge density** 0.21-0.34 uses a different method from mine (Canny 50/150 at 1080 W gives 0.028-0.124 on Rick frames). Do not compare across methods.
- **Master guide e, "Depth"** ("FG elements blurred 8-12 px @540") agrees. But BF blurs the MG/BG set behind medium shots far more than Rick (sharpness 0.22 vs 0.35).

## E. Open items [uncertain]
1. Set-ink audit crops were auto-placed at the most edge-dense spot of each set box. A full-frame audit of every shot of #21-#25 may find a few more inked props. Treat 2/24 as "rare", not "never".
2. #14 f800 and f320: dark lines on the throne trim and tracery may be painted pattern rather than contour ink.
3. Torso masks for #24 f882 (pockets), #25 f225 (stripes), #22 f1240 (head width unknown), #10 f600 and #14 f1280 (mask leaked) are partial. Their numbers are marked or excluded.
4. Elbow and knee angles are from 3 points read off 25 px grids (±8°). Leg lengths for #24 f5 and #23 f1250 are estimates.
5. Whether OIDN at 8 spp removes BF texture detail was not isolated. Test: one frame at 64 spp without denoise, then compare Laplacian variance.
6. BF render leg length (f300 about 0.16 H) is shorter than the source (0.33 H), probably from shoe overlap and camera angle; not resolved.
7. The 1440 to 1080 area downscale of BF slightly sharpens BF relative to its native render, so the BF fine-detail numbers are, if anything, flattering.

## F. Appendix: raw per-patch and per-frame tables (generated from measA.json, trough.json, inkscan.json)
| frame | patch (x,y,w,h @1080x1920) | mean Y | std8 / std32 / std128 | Lap var | Canny edge % | strokes /100x100 | thin-dark-line % (blackhat) / median w px / hex | tone bands | flat / ramp / step % | spec blobs | patch sat |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 21_435 | wall-siding (40,470,256,256) | 147.2 | 9.96 / 34.21 / 54.24 | 367.8 | 4.4 | 5.49 | 1.15 / 1.9 / #31494f | 10 | 42.5 / 40.2 / 9.9 | 11 | 0.345 |
| 21_435 | ground-grass (60,1600,256,256) | 95.6 | 33.07 / 38.56 / 39.55 | 3012.9 | 31.55 | 42.27 | 40.82 / 1.9 / #255108 | 13 | 0.7 / 11.9 / 61.6 | 90 | 0.712 |
| 21_435 | bg-sky (300,60,256,160) | 129.8 | 6.74 / 13.14 / 43.51 | 338.3 | 1.83 | 3.17 | 3.94 / 5.7 / #100c0e | 3 | 52.1 / 38.4 / 4.6 | 5 | 0.537 |
| 21_1030 | wall-wood (0,1500,180,256) | 102.1 | 6.35 / 13.64 / 28.27 | 152.6 | 3.61 | 6.08 | 0.37 / 1.9 / #3f612f | 6 | 28.2 / 48.6 / 4.6 | 9 | 0.518 |
| 21_1030 | desk-wood (380,1650,256,256) | 101.9 | 5.16 / 15.13 / 29.7 | 158.8 | 1.98 | 0.92 | 0.92 / 1.9 / #170000 | 6 | 42.3 / 49.5 / 4.4 | 19 | 0.726 |
| 21_1030 | bg-window (820,500,200,256) | 192.7 | 21.9 / 31.98 / 42.74 | 1602.7 | 14.49 | 23.83 | 3.38 / 1.9 / #414756 | 8 | 29.9 / 22.7 / 33.4 | 152 | 0.175 |
| 21_260 | ground-road (120,1580,256,256) | 127.2 | 27.7 / 29.49 / 30.14 | 2463.2 | 36.78 | 50.66 | 10.95 / 1.9 / #554e5c | 13 | 0.1 / 5.6 / 68.7 | 83 | 0.105 |
| 21_260 | car-body (840,1000,200,200) | 51.4 | 5.6 / 12.39 / 17.72 | 197.1 | 4.4 | 5.25 | 1.96 / 1.9 / #1d000a | 4 | 50.2 / 33.9 / 5.8 | 0 | 0.832 |
| 21_260 | bg-sky (300,100,256,200) | 119.1 | 0.39 / 0.99 / 3.75 | 0.4 | 0.0 | 0.0 | 0.0 / 0 / - | 2 | 84.4 / 15.6 / 0.0 | 0 | 0.911 |
| 21_1200 | wall-siding (120,150,256,200) | 53.0 | 19.32 / 35.09 / 39.93 | 1753.9 | 7.64 | 13.28 | 6.98 / 1.9 / #27181f | 8 | 31.1 / 35.6 / 16.9 | 45 | 0.393 |
| 21_1200 | ground-drive (500,1600,256,256) | 55.0 | 3.49 / 6.12 / 9.75 | 135.5 | 4.26 | 6.26 | 2.72 / 1.9 / #061b1a | 1 | 68.0 / 20.0 / 5.8 | 0 | 0.438 |
| 21_1200 | bg-sky (800,60,256,200) | 27.6 | 0.52 / 1.67 / 5.46 | 0.8 | 0.0 | 0.0 | 0.0 / 0 / - | 4 | 74.9 / 25.1 / 0.0 | 0 | 0.821 |
| 22_20 | wall-masonry (420,150,256,256) | 143.6 | 18.3 / 33.62 / 41.93 | 719.3 | 7.6 | 8.54 | 11.51 / 3.8 / #352d22 | 6 | 7.4 / 57.4 / 18.8 | 58 | 0.182 |
| 22_20 | ground-grass (780,1620,256,256) | 148.9 | 20.41 / 30.16 / 37.1 | 1603.1 | 15.69 | 28.38 | 9.05 / 1.9 / #2e4a00 | 8 | 8.3 / 40.5 / 28.1 | 130 | 0.63 |
| 22_20 | bg-sky (850,40,200,100) | 134.6 | 21.99 / 35.48 / None | 1033.8 | 12.3 | 11.5 | 10.92 / 1.9 / #37312d | 6 | 16.8 / 43.8 / 26.9 | 16 | 0.212 |
| 22_1240 | ground-tile (40,1620,256,256) | 140.8 | 3.08 / 7.69 / 13.32 | 39.7 | 1.06 | 1.53 | 1.6 / 4.6 / #68462c | 3 | 34.6 / 60.9 / 1.8 | 3 | 0.404 |
| 22_1240 | ground-tile2 (800,1620,256,256) | 129.9 | 2.48 / 6.39 / 11.37 | 17.5 | 0.55 | 0.61 | 1.2 / 10.1 / #58402f | 2 | 32.6 / 65.0 / 1.1 | 0 | 0.351 |
| 22_1240 | bg-hills (100,560,256,180) | 140.1 | 9.74 / 18.45 / 34.04 | 366.5 | 6.05 | 4.56 | 6.2 / 1.9 / #391721 | 10 | 28.0 / 48.8 / 12.1 | 10 | 0.534 |
| 22_640 | wall-masonry (20,100,256,256) | 68.3 | 5.2 / 11.57 / 16.12 | 61.4 | 3.32 | 2.44 | 6.49 / 3.8 / #14121a | 6 | 46.1 / 40.3 / 7.2 | 0 | 0.124 |
| 22_640 | ground-grass (40,1660,256,256) | 46.6 | 10.48 / 17.01 / 19.56 | 211.2 | 10.92 | 14.04 | 6.66 / 1.9 / #0f210b | 5 | 13.2 / 46.7 / 13.3 | 0 | 0.446 |
| 22_640 | bg-arch (600,500,200,200) | 143.7 | 13.2 / 33.6 / 49.6 | 797.6 | 4.69 | 6.25 | 7.51 / 1.9 / #2b1919 | 5 | 32.0 / 48.0 / 9.4 | 10 | 0.459 |
| 23_1120 | wall-rock (20,380,220,256) | 167.8 | 11.04 / 16.9 / 24.81 | 331.5 | 18.69 | 37.11 | 0.34 / 1.9 / #77491d | 11 | 2.3 / 39.8 / 15.9 | 20 | 0.358 |
| 23_1120 | ground-dirt (700,1640,256,256) | 128.9 | 6.2 / 14.06 / 22.51 | 46.9 | 3.96 | 7.63 | 1.62 / 1.9 / #704f35 | 3 | 19.5 / 59.0 / 5.2 | 0 | 0.393 |
| 23_1120 | wall-plank (880,700,200,256) | 72.4 | 6.2 / 14.16 / 24.85 | 108.4 | 2.86 | 1.95 | 5.85 / 7.6 / #150705 | 7 | 27.8 / 60.5 / 6.0 | 5 | 0.795 |
| 23_1250 | wall-plank (720,200,256,200) | 47.9 | 4.05 / 11.83 / 22.63 | 65.3 | 2.65 | 1.95 | 2.75 / 5.7 / #0d0000 | 6 | 49.1 / 41.3 / 4.4 | 0 | 0.785 |
| 23_1250 | ground-dirt (60,1660,256,256) | 79.2 | 2.12 / 3.83 / 7.66 | 8.7 | 0.14 | 0.61 | 0.0 / 0 / - | 3 | 27.3 / 69.6 / 0.1 | 0 | 0.483 |
| 24_882 | ground-road (800,1650,256,256) | 140.8 | 2.99 / 12.14 / 37.59 | 15.2 | 1.48 | 1.22 | 0.0 / 0 / - | 4 | 60.8 / 32.6 / 2.9 | 26 | 0.1 |
| 24_882 | tree-bark (820,40,256,256) | 83.8 | 16.11 / 24.81 / 30.51 | 685.0 | 12.81 | 22.58 | 17.36 / 3.8 / #463a27 | 10 | 7.3 / 40.1 / 23.4 | 1 | 0.32 |
| 24_1095 | wall-block (60,250,256,256) | 101.9 | 2.48 / 6.79 / 17.56 | 69.0 | 0.63 | 0.61 | 0.05 / 1.9 / #1d181a | 5 | 47.9 / 45.8 / 1.2 | 0 | 0.153 |
| 24_1095 | ground-floor (60,1650,256,256) | 106.2 | 0.27 / 0.68 / 2.18 | 0.3 | 0.0 | 0.0 | 0.0 / 0 / - | 2 | 88.1 / 11.9 / 0.0 | 0 | 0.19 |
| 24_585 | ground-road (220,1650,256,256) | 113.8 | 7.78 / 11.92 / 17.22 | 767.5 | 6.74 | 17.55 | 1.93 / 1.9 / #553f35 | 2 | 48.4 / 28.9 / 12.6 | 74 | 0.13 |
| 25_225 | wall-parapet (80,1650,256,256) | 69.0 | 3.33 / 6.62 / 10.99 | 70.7 | 1.52 | 1.98 | 0.69 / 1.9 / #2f211e | 4 | 31.9 / 62.1 / 2.6 | 0 | 0.155 |
| 25_225 | wall-stone (790,1150,256,256) | 83.6 | 5.27 / 12.61 / 19.56 | 80.8 | 3.14 | 3.81 | 2.65 / 1.9 / #474148 | 5 | 19.1 / 68.3 / 5.0 | 0 | 0.106 |
| 25_225 | bg-sky (100,150,256,256) | 55.0 | 0.66 / 2.17 / 7.23 | 1.4 | 0.04 | 0.15 | 0.0 / 0 / - | 3 | 66.7 / 33.2 / 0.0 | 0 | 0.424 |
| 25_320 | wall-tent (60,80,256,256) | 114.9 | 1.9 / 3.58 / 7.14 | 28.1 | 1.59 | 0.61 | 1.05 / 1.9 / #603b29 | 1 | 65.9 / 28.7 / 2.2 | 0 | 0.279 |
| 25_320 | ground-carpet (60,1660,256,256) | 60.3 | 8.1 / 17.33 / 25.7 | 188.3 | 4.14 | 4.12 | 4.23 / 1.9 / #6e2515 | 4 | 57.1 / 25.7 / 9.2 | 0 | 0.488 |
| 10_600 | wall-siding (20,250,180,256) | 158.0 | 8.41 / 20.82 / 33.15 | 554.4 | 4.81 | 2.6 | 2.3 / 1.9 / #603d38 | 8 | 44.9 / 38.0 / 8.2 | 6 | 0.322 |
| 10_600 | ground-porch (820,1650,256,256) | 93.7 | 4.18 / 9.67 / 16.83 | 141.9 | 2.35 | 0.61 | 5.3 / 13.4 / #281322 | 8 | 55.8 / 36.7 / 3.5 | 0 | 0.607 |
| 10_450 | wall-wood (40,500,256,256) | 47.9 | 3.1 / 7.68 / 14.8 | 44.0 | 2.4 | 0.92 | 0.0 / 1.9 / #270909 | 5 | 61.4 / 30.8 / 1.8 | 0 | 0.489 |
| 10_450 | ground-quilt (700,1650,256,256) | 50.4 | 2.03 / 5.76 / 16.97 | 50.5 | 1.28 | 0.46 | 0.07 / 1.9 / #19000a | 5 | 75.4 / 20.6 / 1.8 | 0 | 0.508 |
| 14_800 | wall-pattern (20,500,180,256) | 95.2 | 15.52 / 32.6 / 54.02 | 774.9 | 10.68 | 8.25 | 5.73 / 1.9 / #4a3925 | 9 | 24.3 / 43.9 / 18.3 | 20 | 0.463 |
| 14_800 | ground-carpet (100,1680,256,240) | 49.5 | 5.33 / 13.65 / 23.97 | 47.8 | 3.93 | 3.09 | 0.75 / 3.8 / #42251e | 4 | 59.1 / 27.2 / 6.8 | 0 | 0.548 |
| 14_1280 | wall-brick (40,1450,256,256) | 90.2 | 4.99 / 10.04 / 16.09 | 175.8 | 2.29 | 1.07 | 6.62 / 5.7 / #26184c | 2 | 70.2 / 22.0 / 4.9 | 0 | 0.449 |
| 14_1280 | wall-tower (40,700,200,256) | 139.9 | 21.49 / 32.15 / 40.34 | 2461.9 | 10.29 | 10.16 | 11.67 / 1.9 / #552a41 | 12 | 17.9 / 43.9 / 25.0 | 21 | 0.356 |
| 14_1280 | bg-sky (600,150,256,256) | 87.3 | 0.74 / 2.1 / 4.5 | 6.3 | 0.08 | 0.31 | 0.04 / 2.3 / #032672 | 2 | 80.3 / 18.0 / 0.2 | 0 | 0.863 |
| BF_300 | wall-paint (260,520,256,256) | 105.5 | 4.6 / 13.98 / 26.73 | 10.4 | 1.27 | 2.75 | 4.46 / 5.7 / #4f1f1a | 5 | 51.5 / 30.7 / 3.4 | 4 | 0.577 |
| BF_300 | ground-walk (60,1660,256,256) | 208.3 | 4.4 / 10.92 / 16.79 | 57.7 | 3.74 | 2.14 | 0.0 / 0 / - | 3 | 71.4 / 17.9 / 6.3 | 0 | 0.169 |
| BF_390 | wall-paint (600,800,256,256) | 88.0 | 3.13 / 9.92 / 20.15 | 5.8 | 1.38 | 3.66 | 0.0 / 0 / - | 5 | 55.9 / 34.8 / 2.5 | 1 | 0.52 |
| BF_390 | ground-walk (600,1660,256,256) | 209.8 | 3.77 / 8.73 / 13.88 | 31.8 | 2.78 | 1.37 | 0.0 / 0 / - | 2 | 71.5 / 18.9 / 5.4 | 0 | 0.173 |
| BF_540 | wall-green (300,10,256,150) | 65.0 | 5.18 / 12.89 / 16.14 | 7.8 | 1.55 | 1.3 | 0.0 / 0 / - | 5 | 44.1 / 36.6 / 1.7 | 0 | 0.506 |
| BF_540 | ground-floor (20,1680,256,240) | 54.2 | 3.82 / 9.04 / 13.55 | 42.4 | 3.25 | 1.63 | 1.81 / 1.9 / #182210 | 3 | 47.4 / 41.5 / 3.6 | 0 | 0.298 |
| BF_690 | wall-paper (30,320,256,256) | 81.4 | 6.87 / 15.52 / 24.13 | 33.1 | 2.64 | 3.51 | 1.47 / 1.9 / #3b4542 | 8 | 27.9 / 47.0 / 4.5 | 0 | 0.567 |
| BF_690 | desk-wood (350,1500,256,256) | 87.2 | 1.67 / 5.22 / 12.31 | 3.9 | 0.08 | 0.15 | 0.43 / 1.9 / #22120b | 4 | 62.4 / 34.1 / 0.1 | 0 | 0.755 |
| BF_1140 | wall-paper (30,200,256,256) | 48.5 | 3.54 / 8.61 / 19.48 | 10.9 | 0.81 | 1.22 | 0.0 / 0 / - | 6 | 43.5 / 43.6 / 1.1 | 0 | 0.685 |
| BF_1140 | desk-wood (100,1680,256,240) | 66.1 | 2.49 / 7.25 / 10.33 | 5.1 | 0.73 | 0.33 | 0.28 / 1.9 / #190801 | 4 | 51.1 / 42.2 / 0.1 | 0 | 0.752 |
| BF_960 | wall-brick (40,600,256,256) | 85.7 | 3.58 / 11.66 / 28.93 | 9.5 | 0.46 | 1.22 | 0.0 / 0 / - | 4 | 31.4 / 58.3 / 0.9 | 1 | 0.828 |
| BF_960 | ground-street (700,1600,256,200) | 111.9 | 7.53 / 29.55 / 69.32 | 111.7 | 1.84 | 1.17 | 1.36 / 8.2 / #210805 | 6 | 41.6 / 43.4 / 6.1 | 9 | 0.342 |
| BF_1000 | wall-brick (40,600,256,256) | 85.4 | 3.83 / 12.87 / 31.45 | 11.2 | 0.59 | 1.07 | 0.01 / 1.9 / #2b3342 | 5 | 33.0 / 55.2 / 0.9 | 2 | 0.812 |
| BF_1000 | bg-sky (700,80,256,256) | 177.5 | 0.55 / 0.75 / 1.54 | 3.1 | 0.0 | 0.0 | 0.0 / 0 / - | 1 | 74.3 / 25.7 / 0.0 | 0 | 0.299 |
| BF_1650 | wall-facade (30,150,256,256) | 99.4 | 10.21 / 28.29 / 53.82 | 165.9 | 3.94 | 2.59 | 1.33 / 1.9 / #262328 | 5 | 43.1 / 38.2 / 9.7 | 1 | 0.571 |
| BF_1650 | ground-walk (600,1660,256,256) | 84.4 | 0.76 / 2.5 / 6.53 | 2.2 | 0.03 | 0.15 | 0.0 / 0 / - | 2 | 78.7 / 19.8 / 0.0 | 0 | 0.693 |
| BF_1500 | wall-skyline (100,600,256,256) | 187.5 | 2.42 / 6.55 / 16.2 | 4.9 | 0.0 | 0.0 | 0.0 / 0 / - | 7 | 59.9 / 29.1 / 0.0 | 8 | 0.197 |
| BF_1500 | ground-walk (650,1650,256,256) | 88.7 | 4.35 / 11.71 / 23.38 | 28.9 | 2.23 | 2.75 | 4.59 / 7.6 / #132535 | 7 | 50.6 / 39.0 / 4.2 | 0 | 0.448 |
| BF_900 | wall-facade (250,250,256,256) | 132.3 | 10.98 / 26.23 / 39.73 | 147.8 | 6.99 | 5.65 | 4.49 / 1.9 / #7f3308 | 5 | 39.1 / 32.7 / 15.1 | 7 | 0.612 |
| BF_900 | ground-walk (640,1660,256,256) | 142.4 | 3.63 / 9.0 / 16.02 | 7.5 | 1.24 | 0.76 | 3.13 / 2.7 / #41546e | 5 | 67.7 / 17.9 / 3.6 | 0 | 0.281 |
| BF_810 | wall-facade (50,350,256,256) | 161.7 | 3.6 / 14.06 / 21.84 | 5.7 | 0.85 | 0.46 | 3.72 / 9.6 / #381310 | 3 | 60.7 / 29.1 / 3.9 | 0 | 0.371 |
| BF_810 | ground-walk (250,1680,256,240) | 113.5 | 6.06 / 15.76 / 33.23 | 201.2 | 3.04 | 2.77 | 4.16 / 1.9 / #1b1b30 | 7 | 28.4 / 56.4 / 5.0 | 0 | 0.139 |
| BF_60 | wall-bldg (20,900,200,256) | 86.9 | 4.03 / 13.02 / 30.87 | 45.1 | 1.21 | 2.73 | 0.0 / 1.9 / #4b4c54 | 3 | 35.8 / 54.6 / 2.5 | 8 | 0.447 |
| BF_60 | bg-sky (600,150,256,200) | 185.3 | 1.22 / 3.1 / 10.86 | 6.3 | 0.27 | 0.78 | 0.0 / 1.9 / #003d58 | 1 | 75.4 / 22.7 / 0.8 | 0 | 0.316 |

| frame | frame Canny edge % | dominant hues (12-bin, >8 % of sat px) | mean sat | p2 / p98 luma | darkest / lightest (135x240) | top-6 k-means palette (% of frame) | dark-trough share of set edges % / trough width px (trough.py) | line pieces per 100k px / median width / colour (inkscan.py) |
|---|---|---|---|---|---|---|---|---|
| 21_435 | 10.92 | 3 | 0.42 | 0.088 / 0.999 | #000001 / #ffffff | #467129(22) #f2f2f2(22) #c1bec3(16) #6389b2(11) #0d74d6(9) #172729(8) | 47.3 / 2.0 | 13.4 / 2.0 / #5a5a63 |
| 21_1030 | 8.71 | 5 | 0.4 | 0.087 / 0.975 | #000000 / #ffffff | #709f9c(17) #984922(17) #6ca5e3(15) #322631(15) #bbc0c3(12) #7a616c(11) | 41.9 / 3.0 | 6.7 / 3.4 / #4f4044 |
| 21_260 | 10.85 | 3 | 0.427 | 0.061 / 0.951 | #000000 / #ffffff | #9c9da6(28) #198be6(26) #717382(17) #ceddee(11) #211f2f(9) #74b4f0(5) | 36.9 / 4.0 | 15.5 / 2.6 / #40616c |
| 21_1200 | 6.28 | 2 | 0.481 | 0.002 / 0.831 | #000000 / #fffffb | #39375a(22) #5c5972(17) #353929(17) #0d0d15(17) #061058(14) #908f8c(7) | 26.8 / 3.0 | 2.9 / 5.8 / #231e2b |
| 22_20 | 12.36 | 2 | 0.368 | 0.116 / 0.916 | #040101 / #ffffff | #b2aa9b(24) #9fbe4a(19) #9a896e(18) #7a5a52(12) #749837(11) #2f3224(9) | 85.0 / 6.0 | 2.7 / 3.2 / #34382f |
| 22_1240 | 4.72 | 3 | 0.432 | 0.108 / 0.95 | #020001 / #ffffff | #a68469(28) #3272d2(15) #615f54(13) #d9b483(12) #5992e0(11) #332728(10) | 1.5 / 3.0 | 0.7 / 4.8 / #0f1016 |
| 22_640 | 11.88 | 4 | 0.408 | 0.094 / 0.927 | #000003 / #fffefe | #3f3e32(26) #212922(25) #575053(15) #695c28(11) #928040(11) #b49766(8) | 68.4 / 5.0 | 4.9 / 4.0 / #0e121a |
| 23_1120 | 8.82 | 2 | 0.518 | 0.101 / 0.971 | #000000 / #feffff | #643b24(22) #88542c(20) #b87c41(13) #341e17(12) #c79f72(11) #a2846d(10) | 20.6 / 4.0 | 3.5 / 2.0 / #5c3c1e |
| 23_1250 | 3.31 | 2 | 0.631 | 0.082 / 0.931 | #000000 / #ffffff | #64391c(29) #4c2916(23) #6d4c35(15) #8f5321(11) #291611(10) #f0e0cd(5) | 38.2 / 6.0 | 1.9 / 4.4 / #180903 |
| 24_882 | 6.92 | 3 | 0.263 | 0.133 / 0.967 | #020000 / #ffffff | #756a5f(21) #2e2b25(15) #91816b(15) #574a3b(13) #bfa486(12) #f2e4d8(11) | 39.2 / 6.0 | 23.7 / 4.0 / #684d38 |
| 24_1095 | 3.0 | 2 | 0.197 | 0.137 / 0.928 | #000000 / #ffffff | #726461(27) #8a756e(24) #302d2e(17) #f8e6d3(10) #594a42(9) #a59484(8) | 9.4 / 3.0 | 0.5 / 4.0 / #49403a |
| 24_585 | 10.69 | 3 | 0.31 | 0.134 / 0.968 | #030102 / #ffffff | #696352(26) #303326(25) #a48e7a(20) #c2bdba(7) #f6e8d6(7) #93a934(5) | 24.2 / 6.0 | - / - / - |
| 25_225 | 2.81 | 2 | 0.281 | 0.123 / 0.958 | #000001 / #ffffff | #272e43(30) #6d6062(22) #4f4345(19) #9c877e(9) #424f6a(8) #8e623b(6) | 22.9 / 3.0 | 1.8 / 2.0 / #322424 |
| 25_320 | 5.15 | 2 | 0.375 | 0.124 / 0.924 | #010000 / #fefefd | #8d726a(26) #732f2c(20) #5f515f(17) #372b32(14) #a85a37(10) #b19380(7) | 41.9 / 5.0 | 1.5 / 2.8 / #5c3322 |
| 10_600 | 7.72 | 3 | 0.451 | 0.154 / 0.85 | #000000 / #ffffff | #5e2f36(19) #495d87(16) #945a4a(15) #f4c199(13) #d89168(13) #7a7f90(12) | 62.4 / 3.0 | 9.7 / 2.0 / #323c3d |
| 10_450 | 3.01 | 5 | 0.497 | 0.062 / 0.879 | #000000 / #ffffff | #24162a(30) #472a3b(20) #ae573d(15) #77484d(13) #cf814d(10) #e4b99f(5) | 35.4 / 4.0 | 1.3 / 3.4 / #692f30 |
| 14_800 | 6.92 | 3 | 0.571 | 0.087 / 0.959 | #000101 / #fdffff | #441f16(27) #753f23(21) #28253d(17) #b05532(15) #6d6568(7) #d9904a(6) | 39.6 / 3.0 | 9.3 / 2.8 / #4d1f09 |
| 14_1280 | 5.34 | 3 | 0.549 | 0.097 / 0.715 | #010101 / #ffffff | #215acb(19) #564b80(19) #5a61a4(16) #203b76(14) #8e6c97(12) #6d7fce(9) | 74.3 / 4.0 | 1.5 / 4.0 / #222c65 |
| BF_300 | 2.65 | 5 | 0.529 | 0.077 / 0.953 | #0a0a0e / #fdfdfd | #588287(23) #e9dac5(21) #144446(13) #bba589(11) #d04f17(11) #0b5d84(8) | 53.2 / 8.0 | 3.3 / 5.2 / #392823 |
| BF_390 | 2.18 | 4 | 0.488 | 0.077 / 0.889 | #000000 / #fdfdfe | #627686(22) #e4d6c1(19) #2d3e4d(16) #1f3313(13) #c4a88b(11) #d27618(11) | 32.5 / 8.0 | - / - / - |
| BF_540 | 3.43 | 5 | 0.502 | 0.108 / 0.965 | #0e0101 / #fdfdfd | #3b6542(32) #2d3620(28) #687e5c(12) #025fe9(8) #a0600f(6) #e6f0df(5) | 34.4 / 7.0 | 4.1 / 4.2 / #1f230c |
| BF_690 | 1.6 | 2 | 0.613 | 0.078 / 0.953 | #000000 / #fdfdfe | #8a4d1f(18) #5e3a1b(18) #391809(16) #6e5b3a(12) #9c7045(12) #c68f5f(11) | 14.7 / 6.0 | 2.5 / 4.0 / #3e270f |
| BF_1140 | 1.48 | 2 | 0.603 | 0.078 / 0.87 | #050303 / #fdfdfd | #6a3b1a(30) #3d200e(22) #905f39(15) #534639(12) #a68c76(9) #e1ccc5(5) | 17.9 / 8.0 | 2.2 / 4.0 / #373603 |
| BF_960 | 1.43 | 4 | 0.502 | 0.06 / 0.953 | #020001 / #fdfdfe | #98b8d2(34) #c51e0c(14) #32181d(11) #5e595a(10) #06379d(9) #e1dbcd(9) | 13.3 / 4.0 | 1.1 / 4.0 / #2e110a |
| BF_1000 | 1.23 | 4 | 0.517 | 0.055 / 0.953 | #00020b / #fdfdfd | #97bad7(33) #ce280d(16) #32171b(11) #07369d(11) #5c5757(10) #d6a5a1(8) | 27.8 / 7.0 | 1.1 / 7.6 / #0b2351 |
| BF_1650 | 5.37 | 4 | 0.485 | 0.089 / 0.833 | #000000 / #fefefe | #2e5e95(26) #94a4bb(26) #c8a077(15) #9a624f(7) #0d5e54(7) #e82817(7) | 46.4 / 5.0 | 7.1 / 4.0 / #422e25 |
| BF_1500 | 2.09 | 3 | 0.359 | 0.043 / 0.891 | #020203 / #fefdfe | #4b637d(22) #dfc4db(21) #b3b5cf(18) #7c86b3(12) #580d03(10) #0e0f18(8) | 4.8 / 8.0 | 0.3 / 6.0 / #1f213c |
| BF_900 | 4.08 | 4 | 0.51 | 0.111 / 0.903 | #000000 / #fdfdfd | #7c90a9(23) #c0d2e8(19) #c5985e(13) #0046ea(11) #bb581f(10) #435c70(10) | 57.4 / 5.0 | 4.7 / 4.0 / #380a0a |
| BF_810 | 1.74 | 4 | 0.508 | 0.076 / 0.963 | #060706 / #fdfdfd | #b3aa9b(23) #d09f5d(18) #0f4fb0(16) #312c27(10) #8f5725(9) #79716b(9) | 86.4 / 8.0 | 1.6 / 9.2 / #1d1114 |
| BF_60 | 1.52 | 3 | 0.402 | 0.051 / 0.958 | #000000 / #fdfdfd | #9bc2e2(41) #112626(12) #574848(12) #c7c6c0(10) #01158e(9) #7a868e(6) | 17.4 / 5.0 | - / - / - |
