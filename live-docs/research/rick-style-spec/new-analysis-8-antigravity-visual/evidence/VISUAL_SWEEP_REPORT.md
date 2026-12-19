# Visual Sweep Report (`01–19` & `21–25`, `N = 24`)

*Methodology & Reliability Grades:* Measured across all `24` openable `.mp4` shorts (`01–19`, `21–25`; `20` skipped, transcript-only). Independent raw-MP4 2nd-pass checks (`verify_and_aggregate.py`) re-decoded `18` frames across all `5` batches (`126/126 = 100.0%` match across res/fps, `luma_mean`, `p2`, `p98`, `sat_mean`, `vig_ratio`, caption `y1`) plus `15` timing/motion spot checks (`12/15 = 80.0%`; `138/141 = 97.87%` overall). Thus, verified pixel/caption specs carry **`RULE`**; cross-video visual/motion ranges carry **`GUIDANCE`**; `1080p` ink px, `.ttf` font name, and shader internals stay **`UNCERTAIN`**.

## 1. 15-Line Visual DNA (`>= 80%` of Corpus)
1. **Format `[RULE]`:** `1080x1920` (`9:16`), `30.0 fps`, median `61.65 s` (`IQR 58.37–64.83 s`) `[MEASURED: 24/24, ffprobe]`.
2. **2D-on-3D hybrid `[GUIDANCE]`:** Outlined `2D` character cutouts inside physically lit `3D` dioramas `[MEASURED: 24/24]`.
3. **Zero film grain `[RULE]`:** Crisp anti-aliased CGI/vector frames and smooth multi-stop gradients `[MEASURED: 24/24]`.
4. **Caption lock `[RULE]`:** Centered `#ffffff` rounded/geometric sans, `54–55 px` (`2.81–2.86% H`) cap, baseline `y = 1376–1389 px` (`71.67–72.34% H`), `5 px` (`4–8 px`) `#000000` stroke + drop shadow `[MEASURED: 24/24]`.
5. **Word pops `[RULE]`:** `1–3` words (`1` modal), hard swaps `0` to `-2 f` vs VO (`01–19` `.json3`) `[MEASURED: 24/24]`.
6. **Plum character ink `[GUIDANCE]`:** Warm plum/navy contours (`#1c0803`–`#3b2e41`), `1.8–2.8x` thicker shaded-side `[MEASURED: 22/24]`.
7. **Limb silhouette `[RULE]`:** Zero fingers (round mittens), noodle limbs, round/oval cream heads (`#f9f4f1`–`#fffefc`) `[MEASURED: 24/24]`.
8. **`1s` rig motion `[GUIDANCE]`:** Smooth `30 fps` bone curves paired with `1–3 f` eye/mouth snaps `[MEASURED: 21/24]`.
9. **Eye-line zone `[GUIDANCE]`:** Faces held in `y = 25–58% H`, above `66–73% H` captions `[MEASURED: 21/24]`.
10. **Temperature contrast `[GUIDANCE]`:** Alternates cool cobalt/slate nights against warm tungsten/fire interiors `[MEASURED: 24/24]`.
11. **Clip-safe peaks `[RULE]`:** `p98` median `0.914` (`0.846–0.987`) keeps skin bright in dark beats `[MEASURED: 24/24]`.
12. **Edge vignette `[GUIDANCE]`:** `vig_ratio` med `0.715`, crunches to `0.14–0.38` on lamps/flashlights `[MEASURED: 24/24]`.
13. **Zero HUD `[GUIDANCE]`:** No social banners/overlays; data sits inside diegetic world props `[MEASURED: 21/24]`.
14. **3-plane staging `[GUIDANCE]`:** Blurred FG frame prop -> hero corridor -> vista/skybox `[MEASURED: 23/24]`.
15. **Multi-set pacing `[GUIDANCE]`:** `4–8` dressed sets/lighting turns per short, shifting `1.6–3.5 s` `[MEASURED: 24/24]`.

## 2. Consolidated Visual Taxonomy (`A–R`: `N=24`, `01–19` vs `21–25`)

| Cat | Metric / Property | All `24` (Med / Range) | Early `01–19` (`N=19`) | Newest `21–25` (`N=5`) | Grade & Source |
|---|---|---|---|---|---|
| **A** | Duration (`s`) | `61.65` (`34.4–77.8`) | `63.17` (`34.4–77.8`) | `61.07` (`59.1–66.8`) | `RULE [ffprobe]` |
| **A** | `sat_mean` | `0.462` (`0.287–0.655`) | `0.464` (`0.377–0.655`) | `0.419` (`0.287–0.552`) | `RULE [metrics]` |
| **B** | `luma_mean` | `0.433` (`0.298–0.544`) | `0.443` (`0.330–0.544`) | `0.394` (`0.298–0.433`) | `RULE [metrics]` |
| **B** | Min `1s` dark beat | `0.192` (`0.062–0.362`) | `0.203` (`0.062–0.362`) | `0.183` (`0.109–0.199`) | `RULE [metrics]` |
| **B** | `p2` median / min `1s` | `0.101` / `0.030` | `0.103` / `0.031` | `0.082` / `0.021` | `RULE [metrics]` |
| **B** | `p98` median | `0.914` (`0.846–0.987`) | `0.911` (`0.846–0.987`) | `0.916` (`0.882–0.931`) | `RULE [metrics]` |
| **C** | Sky/light gradients | `2–4` stop linear + radial | Same (`0` banding) | Same + deeper falloff | `GUIDANCE [shots]` |
| **D** | `lap_var` med (edge detail) | `786.2` (`325–1414`) | `837.0` (`456–1414`) | `595.7` (`325–843`) | `GUIDANCE [metrics]` |
| **D** | `sobel > 60` edge `%` | `9.82%` (`5.95–20.35%`) | `9.60%` (`5.95–17.94%`) | `15.51%` (`9.14–20.35%`) | `GUIDANCE [metrics]` |
| **E** | Set edge ink mode | 3 distinct tiers (below) | Heavy comic / Hybrid (`18/19`) | PBR `0 px` (`2–4 px` cracks/screens) | `GUIDANCE [24 visual]` |
| **E** | Char head ink (`px`) | `6–18 px` MS (`3–10%` W) | `6–25 px` (`#1c0803–3b2e41`) | `5–14 px` (`#150d12–382730`) | `UNCERTAIN [pixel scan]` |
| **F** | Head:torso:legs (`H`) | `1 : 0.8–1.3 : 1.1–1.8` | `2.9–3.7 H` total | **`3.7–4.1 H` taller legs** | `GUIDANCE [10,14,21-25]` |
| **G** | Directional shadows | Sun/wall cast + floor blobs | Cast in `01,02,05,06,07,13` | Cast in `21,23,24,25` | `GUIDANCE [shots]` |
| **H** | `vig_ratio` med / min | `0.715` / `0.237` | `0.716` / `0.248` | `0.630` / `0.162` | `RULE [metrics]` |
| **I–J** | Props & world-text | `15–35` props/wide | Print/badges/posters | Plaques/clocks/HUD (`21`) | `GUIDANCE [24 visual]` |
| **L** | Caption cap / `y1` base | `54–55 px` / `71.67–72.34%` | `53–55 px` / `71.67%` (`n=91`) | `53–54 px` / `71.67–72.34%` | `RULE [extra + shots]` |
| **M** | Stylized `2D` FX bursts | `1–4` sparing beats/vid | Speed lines, shock ticks (`02,07,14,18`) | Veins, shockwaves, bolts (`22,24,25`) | `GUIDANCE [24 visual]` |
| **N–P** | Shot cadence / grain | `1.6–3.5 s` / `0` grain | Same / `lap 837` crisp | Calmer cam + richer PBR | `GUIDANCE [metrics]` |
| **Q–R** | Defining style shift | Storybook cel -> PBR lit | Hand-inked storybooks | Cinematic rimmed PBR | `GUIDANCE [24 visual]` |

## 3. Corpus Palette Atlas (`[MEASURED]` Hex Families)
- **Sunlit Exteriors & Plazas:** Warm parchment/limestone `#d2bda3`–`#e7d2b9`, meadow green `#68a163`–`#87b75d`, cerulean sky `#096dd6`–`#72a7d2` (`01, 03, 05, 06, 15, 16, 22, 24`).
- **Golden Hour / Dusk / Fireside:** Coral-peach `#f29c69`–`#efb675`, dusty amber `#984e31`–`#dfb671`, violet zenith `#2d1e40`–`#4e2d57` (`03, 10, 14, 15, 16, 21`).
- **Storm / Night / Mine Chiaroscuro:** Midnight indigo `#010c35`–`#0d1437`, cobalt `#091d73`–`#283e76`, slate charcoal `#151317`–`#2b3248`, cut strictly by fiery tungsten `#df8844`–`#f8d850` or cyan electric `#a8c9f8` (`04, 08, 10, 17, 19, 21, 22, 23, 25`).
- **Warm Interiors & Wood/Brick:** Oak bronze `#794e26`–`#895a44`, burgundy leather `#391e1d`–`#672f2b`, cream parchment `#e6deb2`–`#f2ead3` (`02, 09, 11, 12, 13, 19, 23`).
- **Horror / Alert / Body:** Desaturated medical coral `#9b5347`–`#c45860`, siren crimson `#c33830`–`#ee755e` (`sat 0.70`, `18`), toxic rage `#e02d42` / `#fe81ad` (`22, 24`).

## 4. Lighting & Shadow Recipes per Set Type `[GUIDANCE]`
- **Daylight Outdoor Sets (`~5500–5800K`):** High sun key (`45°` upper-L/R) casting **explicit hard directional ground & cliff shadows** (`01 f240`, `06 f1440`, `07 f480`, `21 f210`, `23 f660`, `25 f30`) + blue-sky bounce into shadow faces.
- **Nocturnal / Storm / Tunnel Interiors:** Dual-temperature split — deep cool ambient (`#091d73`–`#180e19`, `luma 0.12–0.28`, **`vig 0.14–0.38`**) pierced by a localized warm practical (desk lamp `09 f0`, lantern `04 f990`, furnace `17 f840`, candle `23 f240`, marquee `24 f1590`) casting `1–3 px` `#f8c70f`/`#ffe0b8` rim light on foreground silhouettes while keeping character skin `p98 >= 0.85`.
- **Stepped Light-as-a-Beat Relights:** Uncut in-shot exposure/LUT shifts across `16–33 f`: dawn ramp `10 f1554–1587` (`luma 0.23 -> 0.64`), dusk marquee relight `24 f445–465` (`0.55 -> 0.22`), lightning flash `04 f1181` & `24 f928` (`p98 0.99`).

## 5. Texture, Surface & Set-Ink Evolution `[GUIDANCE]`
Zero film grain everywhere; tactile surface contrast separates Rick from flat CG (`Sobel > 60` shifted **`9.6%` (`01–19`) -> `15.5%` (`21–25`)** while smooth-sky `lap_var` moved `837 -> 596`):
- **Tier 1 — Heavy Comic Ink Sets (`04, 09, 10, 11, 12, 13, 14, 15, 16`, `9/24`):** Explicit `2–7 px` dark ink lines traced onto 3D wood grain, brick seams, press machinery, house siding, leaves, and props (`14` hero arches up to `10–20 px`).
- **Tier 2 — Hybrid Selective Prop Ink (`01, 02, 03, 05, 06, 07, 08, 17, 18, 19`, `10/24`):** Clean `0 px` PBR walls/terrain contrasted with `2–4 px` ink on hero interactive props (mirrors, dials, gauges, blueprints, steel balls, crates).
- **Tier 3 — Newest `21–25` PBR Dioramas (`5/24`):** `0 px` outer world ink (`21, 24`, most of `23/25`), replacing comic set lines with PBR normal/bump maps (flannel plaid `23`, quilted tunic & riveted lamellar armor `22, 25`, gravel/bark/mortar recesses `3–6 px`), plus selective `2–3 px` ink only on flat folding screens/banners (`25 f360`).

## 6. Character Rendering & Expression Stats `[GUIDANCE + UNCERTAIN]`
- **Construction:** `2D` circular/oval cream heads (`#f9f4f1`–`#fffefc`, tinted in blue night `16 f180` `#c8d6e8` or amber cab `24 f1620` `#fbd99f`), rounded bean torsos, curved tube limbs (`12–15 px`), zero-finger mittens. Newer `21–25` characters add **internal fabric weave/plaid/lamellar shading + cylinder volume gradients + `1–3 px` warm rims** (`22, 23, 25`) and taller legs (`3.7–4.1 H` vs `2.9–3.35 H` in `RULES 336`).
- **Asymmetric Outlines `[UNCERTAIN]`:** Warm plum-dark `#1c0803`–`#3b2e41` outlines scale with shot size (`4–7 px` wides, `6–14 px` MS, `12–25 px` CU; thicker on shaded side `1.5–2.8x`), contaminated near dark hair/collars in `1080p` ring scans.
- **Cadence:** Bone/torso motion runs on `1s` (`30 fps`), snapping poses cleanly in `1–3 f` around holds while facial eyes/brows/mouths swap hard in `1–2 f` bursts (`0.5–3.4 swaps/s`).

## 7. Caption & Diegetic Graphics Spec `[RULE]`
- **Locked Overlay Spec (`N=91` measured across `02–19` + `50` frames in `21–25`):** Heavy rounded/geometric sans, `#ffffff` fill, `1–3` words (mostly `1–2`), centered horizontally, **baseline `y = 1376–1389 px` (`71.67–72.34% H`)**, single-line cap height **`54–55 px` (`2.81–2.86% H`)** (`67–137 px` wrap box), **`5.0 px` (`4–8 px`) `#000000` outer stroke** + `+3–6 px` downward drop shadow, swaps locked `-2 to +1 f` to VO onsets (`01–19` `.json3` verified).
- **Diegetic Graphics Over HUD:** Plot data, timers, charts (`08` needle meter, `11` Polaroid bar stack, `16` vertical tariff tower, `17` CAD `"IMPOSSIBLE"` blueprint, `21` dashcam `REC 1080P`, `23` `"10 FT"` floor chalk) always live *inside* the 3D camera frame.

## 8. Top 10 Visual Retention Devices (Ranked by Expected Richness Impact) `[INFERRED from 24/24 Patterns]`
1. **Material-Shaded Characters + Fabric Patterns (`22, 23, 25`):** Plaid, quilted stitches, lamellar rivets & cylindrical shading break the "flat paper stick-figure" look.
2. **High-Contrast Chiaroscuro & Localized Practical Pools (`08, 17, 19, 21, 23–25`):** Dropping ambient to `0.14–0.28` with `vig 0.14–0.38` beams (spotlight, candle, flashlight) while keeping faces `>=0.85` creates instant cinematic depth.
3. **Selective Ink Hierarchy (`04, 09, 14–16, 22, 23`):** Keeping distant scenery `0 px` while inking `2–4 px` hero props/foreground frames guides the eye cleanly without noisy clutter.
4. **Hard Directional Ground/Wall Cast Shadows (`01, 02, 05, 07, 13, 23, 25`):** Grounds `2D` cutouts physically into `3D` floors/cliffs better than generic circular blobs.
5. **Diegetic Story Props Replacing UI Cards (`03, 08, 09, 11, 16, 17, 23`):** Newspapers, tariff towers, Polaroid bar graphs, and blueprint tears deliver comedy visually mid-motion.
6. **Uncut In-Shot Light-as-a-Beat Relights (`10 f1554, 24 f445/915`):** Sunset/storm dimming over `16–33 f` scores emotional turns without cutting away.
7. **Layered Mixed-Media `2D` Action Overlays (`04, 07, 15, 18, 22, 24, 25`):** Sparing `1–23 f` rage veins, magenta shockwave domes, cartoon clouds, and cyan bolts spike visual comedy at peaks.
8. **True Foreground Bokeh & Shallow Rack Focus (`01, 10, 14, 18, 21, 23`):** Soft-blurring a close rail/pill/jar frame edge immediately sells miniature `3D` diorama scale.
9. **Act-Coded Chromatic Polarity (`14, 18, 19, 21, 22, 25`):** Flipping cool cobalt night directly against saturated orange/crimson interior tells viewers *time/place shifted* inside `1` frame.
10. **Structural Cutaways & Physical Transitions (`14, 15, 17, 18, 25`):** Splitting spheres, subterranean fossil strata, barrel wipes, and paper-tear portals turn exposition into pure visual spectacle.
