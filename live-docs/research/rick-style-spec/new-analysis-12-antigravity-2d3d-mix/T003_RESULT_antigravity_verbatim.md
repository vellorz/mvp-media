id: T003
from: antigravity
type: result
status: done
refs: inbox/20261204-0010_T003_verify-hits.md, outbox/20261203-1742_T002_fold-support_R1.md, reference/ADDENDUM_A-2026-12-04a_T002-conflicts.md, D:\AI\rick-reference\ (#02, #23, #12, #17)

# T003 Result — 30 fps / Full-Res Verification (V1 Crane, V2 Two Shadows, V3 Lamp Pass)

## Findings First

### V1. Crane (`#02` `02_HxqtHI62otM.mp4`, `t = 37.0–39.2 s`, `f1111–f1176` @ `1080x1920`, `30 fps`)
- **Neither standing character stays a single rigid face-on billboard card up to 85°, and NO cross-dissolve occurs anywhere in the shot — MEASURED** (`v1_f001.png`–`v1_f068.png`).
- **Standing tie-wearing guard/agent (center):** Uses a **hybrid rig**:
  1. **Upright 3D-like body foreshortening (`f1151–f1167` / `t = 38.367–38.900 s`) — MEASURED**: Torso and legs foreshorten continuously to zero beneath the head while width narrows modestly: `torso h = 148 px` (`f1151`) -> `130` (`f1156`) -> `90` (`f1161`) -> `74` (`f1162`) -> `42` (`f1163`) -> `0` (`f1164`, occluded under head); `legs h = 200 px` (`f1151`) -> `170` (`f1156`) -> `126` (`f1161`) -> `108` (`f1162`) -> `98` (`f1163`) -> `82` (`f1164`) -> `12` (`f1165`) -> `0` (`f1166–1167`). Total visible height (`head + torso + legs`) shrinks from `538 px` (`f1151`) to `134 px` (`f1167`) (`total_h / head_w`: `2.49 -> 0.94`).
  2. **Billboarded / camera-tracking head up to ~85° (`f1111–f1167`) — MEASURED**: Head aspect ratio stays circular (`head_w / head_h = 1.04–1.14`) and the face remains centered facing the camera even after torso/legs vanish (`f1166–1167`). Between **`f1164` and `f1167` (`t = 38.800–38.900 s`)**, the head spins **~90° counter-clockwise** around screen Z (hair part rotates from 12 o'clock at `f1164` -> ~1 o'clock at `f1165` -> ~2 o'clock at `f1166` -> ~3 o'clock at `f1167`) while the prison floor grid stays unrotated — a classic `Track-To` zenith gimbal/up-vector twist (**INFERRED, 90% confidence**).
- **Standing mustache guard (left):** Remains face-on/tilting slightly (`f1111–f1162`, `t = 37.033–38.733 s`) while legs foreshorten (`total h: 538 px -> 270 px`), then at **`f1162 -> f1163` (`t = 38.733 -> 38.767 s`)** executes a **1-frame hard snap** (no dissolve) from face-on to a **top-down 3D-like view** (top of blue cap + spherical white crown + bent arm + short legs, `194 px` tall x `224 px` wide), matching the **continuous 3D spherical head + 3D cap parallax** seen smoothly throughout `f1111–1167` on both seated characters (**MEASURED**).
- **Roof exit:** At **`f1168` (`38.933 s`)**, the crane passes through the cellblock ceiling bars/grid, occluding the characters by **`f1169–f1170` (`38.967–39.000 s`) — MEASURED**.
- **Impact on `R-A2` caveat:** Confirmed that `#02` does **not** use a `6–10 f` cross-dissolve; `R-A2`'s cross-dissolve remains specific to `#30` (`t = 10.5 s`).

### V2. Two Shadows (`#23` `23_TRUkQ1wbV2E.mp4`, `t = 35.5–40.0 s`, `t = 40.4–40.7 s`, `t = 46.0–46.5 s` + `46.9 s`)
- **Important window correction (`t = 35.5–40.0 s`) — MEASURED:** Across `t = 35.5–40.0 s` (`f1065–f1200`, checked at `6 fps` + full-res `f1080` at `36.00 s`), the rich guy casts **only ONE crisp silhouette shadow** (down-right, `77.6°` right of down-vertical, `0.49x` char height, from the floor lantern behind-left of him at `(330, 1280)`). No second crisp silhouette shadow appears in `35.5–40.0 s`.
- **Where two simultaneous shadows on ONE character DO occur — MEASURED:**
  1. **`t = 40.40–40.67 s` (`f1212–f1220`, e.g., `40.50 s / f1215` and `40.67 s / f1220`):** The **teal-shirt miner** (`1070 px` tall) simultaneously casts two diverging floor shadows (`~28–30°` apart on screen): Shadow 1 **up-left** (`73.0–75.3°` left of up-vertical, `0.28–0.29x` char height) from an off-screen right/front-right light, and Shadow 2 **down-left** (`75.1–78.5°` left of down-vertical, `0.24x` char height) from the upper-right red hanging lantern (`x≈1055, y≈25`).
  2. **`t = 46.23–47.10 s` (`f1387–f1413`, cut inside mine at `46.233 s`):** The **rich guy** (`1164 px` tall) stands between the visible **left floor lantern (`95, 1480`)** and an **off-screen front-right light**, simultaneously casting Shadow 1 **up-left** (`70.9°` left of up-vertical, `0.26x` char height, crisp stick legs + oval torso) and Shadow 2 **up-right** (`50.5–52.4°` right of up-vertical, `>0.10–0.12x` visible stub partially occluded behind the brown suitcase).
- **Verdict (3D body vs flat card sheared by each light): One flat cutout card (or planar cutout-shaped proxy) sheared onto the ground by each light — INFERRED (85% confidence).**
  - *Evidence for flat card / planar shear:* In `36.00 s` and `40.50 s`, the rich guy's shadow lit steeply from his left-rear (`~75°`) still projects an **exact flat 2D front-facing silhouette** (symmetrical top-hat brim wings, flat hat rectangle, round head, stick legs) with zero 3D brim/crown depth. In `40.50–40.67 s`, the teal miner's two shadows are the same rounded-torso/stick-leg profile sheared along two vectors, with leg spacing narrowing (`~10 px`) when lit nearly edge-on from the right (`Shadow 1`) vs wide (`~110 px`) when lit more front-right (`Shadow 2`).
  - *Evidence for 3D body:* Neither shadow collapses to `0 px` width even at `~70–78°` off-axis light angles, though that is equally explained by slight Z-depth offset of the point lights from the card plane or a thin cutout proxy.

### V3. Lamp Pass (`#12` `t = 53.0–57.5 s`, `#17` `t = 25.6–27.8 s`, every 3rd frame @ `30 fps`)
- **Verdict: Dynamic lighting on the 2D card (3D point/area lights + bloom/gradient pass) — MEASURED (95% confidence).** Luminance (`YAVG`) and warm/cool tint (`R - B`, 8-bit `0–255` RGB) vary **smoothly frame-by-frame** with character/camera position relative to the lamps; art is **NOT** constant baked shading waiting for a sprite swap.
- **`#12` (`12_0m6G8pDtzNs.mp4`, `t = 53.0–57.5 s`, no sprite swap):** On a **pure blue-suit fabric patch (`55x80`)** avoiding the red tie and white shirt, moving toward Sconce 1 (`53.0 -> 54.5 s`) shifts `R - B` smoothly from **`-50.16` to `-30.61`** (`+19.55` warmer as `B` drops `67.62 -> 49.75`); stepping into the cool blue corridor between sconces (`55.4 -> 56.2 s`) shifts `R - B` smoothly down to **`-62.45`** (`B` rises to `79.37`); stepping toward Sconce 2 (`56.2 -> 56.5 s`) warms `R - B` back to **`-52.17`**. Head (`140x130`) `R - B` also shifts smoothly (`+95.2 -> +94.2 -> +81.8` across `53.0–54.0 s`).
- **`#17` (`17_PLe2Gu3FDuA.mp4`, `t = 25.6–27.8 s`):** A **1-frame pose sprite swap** occurs at **`26.7 -> 26.8 s` (`f018 -> f019`)** only to turn the messenger from back-view to front-3/4 view at the doorway. **Within** the stationary front-3/4 doorway pose (`27.2–27.8 s`, identical `55x100` orange cloak crop at `(300, 1090)` while camera/lamp glow settles), `YAVG` climbs smoothly **`136.33 -> 140.95 -> 141.57 -> 142.29 -> 142.38`** and `R - B` climbs smoothly **`+80.93 -> +86.72 -> +91.68 -> +95.72 -> +96.77`** (`+15.84` continuous warming with zero sprite swap).

---

## Measurement Tables

### Table 1. V1 Crane Measurements (`#02`, `t = 37.03–38.90 s`, `1080x1920`, MEASURED via `20 px`/`100 px` grid overlays)

*Standing Tie-Wearing Guard (center) across 13 evenly/transition-spaced frames (`*` = legs partly occluded behind table in `f1111–1141`):*

| Video Frame | Time (s) | Head W x H (px) | Head W/H | Torso H (px) | Legs H (px) | Visible Total H (px) | Hand-to-Hand W (px) | Observed State / Change |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `f1111` (`v1_f001`) | 37.033 | 158 x 152 | 1.04 | 136 | 84* | 372* | —* | Face-on; legs/arms partly behind table/sailor |
| `f1121` (`v1_f011`) | 37.367 | 164 x 158 | 1.04 | 138 | 72* | 368* | —* | Face-on; slight camera rise |
| `f1131` (`v1_f021`) | 37.700 | 172 x 166 | 1.04 | 138 | 86* | 390* | —* | Face-on; camera rising |
| `f1141` (`v1_f031`) | 38.033 | 184 x 176 | 1.05 | 144 | 130* | 450* | —* | Face-on; torso upright |
| `f1151` (`v1_f041`) | 38.367 | 216 x 190 | 1.14 | 148 | 200 | 538 | 314 | Full body unoccluded; torso+legs foreshortening begins |
| `f1156` (`v1_f046`) | 38.533 | 216 x 194 | 1.11 | 130 | 170 | 494 | 302 | Torso (`-12%`) & legs (`-15%`) foreshorten |
| `f1161` (`v1_f051`) | 38.700 | 200 x 184 | 1.09 | 90 | 126 | 400 | 272 | Steep foreshortening; head still centered/billboarded |
| `f1162` (`v1_f052`) | 38.733 | 194 x 184 | 1.05 | 74 | 108 | 366 | 264 | Last frame before mustache guard snaps |
| `f1163` (`v1_f053`) | 38.767 | 188 x 176 | 1.07 | 42 | 98 | 316 | 252 | Tie guy still smooth; **mustache guard snaps to top-down** |
| `f1164` (`v1_f054`) | 38.800 | 180 x 168 | 1.07 | 0 | 82 | 250 | 246 | Torso hidden under head; hair at 12 o'clock |
| `f1165` (`v1_f055`) | 38.833 | 168 x 164 | 1.02 | 0 | 12 | 176 | 228 | Hair rotates ~25° CCW; only 12 px leg stubs |
| `f1166` (`v1_f056`) | 38.867 | 156 x 152 | 1.03 | 0 | 0 | 152 | 204 | Legs `0 px`; head rotated ~45° CCW (~2 o'clock) |
| `f1167` (`v1_f057`) | 38.900 | 142 x 134 | 1.06 | 0 | 0 | 134 | 184 | ~85° overhead; head rotated ~90° CCW (~3 o'clock) |

*(Roof bars cross frame at `f1168` / `38.933 s`; characters occluded by `f1169–1170` / `38.967–39.000 s`.)*

---

### Table 2. V2 Two Shadows Measurements (`#23`, `1080x1920`, MEASURED via grid crops)

*Angles measured on screen plane from vertical (`L of down` = down-left, `R of down` = down-right, `L of up` = up-left, `R of up` = up-right).*

| Frame / Time | Subject (Height px) | Light 1 Pos (px) | Shadow 1 Dir & Angle | Shadow 1 Len (Ratio) | Light 2 Pos (px) | Shadow 2 Dir & Angle | Shadow 2 Len (Ratio) |
|---|---|---|---|---|---|---|---|
| `f1080` (`36.00 s`, baseline) | Rich guy (`1050`) | Floor lantern `(330, 1280)` | Down-right, `77.6°` R of down | `512 px` (`0.49x`) | *(None casting 2nd shadow)* | — | — |
| `f1215` (`40.50 s`) | Teal miner (`1070`) | Off-screen right / front-right | Up-left, `73.0°` L of up | `304 px` (`0.28x`, clipped) | Hanging lantern `(1060, 20)` | Down-left, `78.5°` L of down | `256 px` (`0.24x`) |
| `f1220` (`40.67 s`) | Teal miner (`1070`) | Off-screen right / front-right | Up-left, `75.3°` L of up | `315 px` (`0.29x`, clipped) | Hanging lantern `(1055, 25)` | Down-left, `75.1°` L of down | `253 px` (`0.24x`) |
| `f1387` (`46.23 s`) | Rich guy (`1164`) | Off-screen front-right | Up-left, `70.9°` L of up | `306 px` (`0.26x`, at bucket) | Floor lantern `(95, 1480)` | Up-right, `52.4°` R of up | `>121 px` (`>0.10x`, suitcase) |
| `f1395` (`46.50 s`) | Rich guy (`1164`) | Off-screen front-right | Up-left, `70.9°` L of up | `306 px` (`0.26x`, at bucket) | Floor lantern `(95, 1480)` | Up-right, `50.5°` R of up | `>124 px` (`>0.11x`, suitcase) |
| `f1407` (`46.90 s`) | Rich guy (`1164`) | Off-screen front-right | Up-left, `70.9°` L of up | `306 px` (`0.26x`, at bucket) | Floor lantern `(95, 1480)` | Up-right, `51.6°` R of up | `>135 px` (`>0.12x`, suitcase) |

---

### Table 3A. V3 Lamp Pass — `#12` (`t = 53.0–57.5 s`, every 3rd frame @ `30 fps`, MEASURED via `ffmpeg` `signalstats` + `extractplanes`)

*Torso = `140x140` suit+tie region; Pure Suit = `55x80` blue left-chest patch (no tie/collar, `n=0..35` verified tie-free); Head = `140x130` face patch.*

| Sample (`n`) | Time (s) | Torso `YAVG` | Torso `R - B` | Pure Suit `YAVG` | Pure Suit `R` | Pure Suit `B` | Pure Suit `R - B` | Head `YAVG` | Head `R - B` | Position vs Sconces |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `0` (`f001`) | 53.0 | 43.87 | -2.35 | 40.46 | 17.45 | 67.62 | **-50.16** | 162.03 | +95.23 | Directly below Sconce 1 |
| `3` (`f004`) | 53.3 | 46.81 | +7.01 | 39.89 | 18.06 | 64.58 | **-46.52** | 162.70 | +95.90 | Moving left / forward |
| `5` (`f006`) | 53.5 | 47.99 | +14.07 | 39.32 | 18.13 | 62.05 | **-43.91** | 161.59 | +94.18 | Approaching Sconce 1 pool |
| `8` (`f009`) | 53.8 | 48.34 | +14.95 | 37.40 | 16.79 | 56.86 | **-40.06** | 161.91 | +90.13 | Closer to Sconce 1 |
| `10` (`f011`) | 54.0 | 49.32 | +17.94 | 37.01 | 15.50 | 56.79 | **-41.29** | 163.23 | +81.75 | Leaning forward (`scale+` at `n=11`) |
| `12` (`f013`) | 54.2 | 57.89 | +33.62 | 38.89 | 19.60 | 52.60 | **-33.00** | 175.82 | +75.45 | Close pass under Sconce 1 |
| `15` (`f016`) | 54.5 | 58.88 | +37.51 | 38.05 | 19.14 | 49.75 | **-30.61** | 170.43 | +70.34 | Peak warm shift on suit (`-30.61`) |
| `24` (`f025`) | 55.4 | 49.60 | +2.43 | 39.50 | 14.56 | 66.55 | **-52.00** | 175.75 | +76.10 | Camera pulls back into blue fill |
| `27` (`f028`) | 55.7 | 48.53 | -12.06 | 42.70 | 19.63 | 73.80 | **-54.16** | 177.01 | +77.18 | Stepping right, away from Sconce 1 |
| `30` (`f031`) | 56.0 | 45.73 | -22.84 | 41.09 | 18.98 | 70.50 | **-51.52** | 171.61 | +73.92 | Between Sconce 1 & Sconce 2 |
| `32` (`f033`) | 56.2 | 45.28 | -24.52 | 42.78 | 16.92 | 79.37 | **-62.45** | 170.71 | +73.77 | Coolest suit reading (`-62.45`) |
| `35` (`f036`) | 56.5 | 43.34 | -17.05 | 38.48 | 13.60 | 65.77 | **-52.17** | 172.46 | +73.75 | Entering Sconce 2 light pool |
| `40` (`f041`) | 57.0 | 43.27 | -16.53 | *(tie edge)* | — | — | — | 176.18 | +73.74 | Stepping right under Sconce 2 |
| `45` (`f046`) | 57.5 | 43.28 | -27.93 | *(tie edge)* | — | — | — | 175.48 | +73.22 | Under Sconce 2 (`scale-`) |

### Table 3B. V3 Lamp Pass — `#17` (`t = 26.0–27.8 s`, every 3rd frame @ `30 fps`, MEASURED via `ffmpeg` `signalstats` + `extractplanes`)

*Phase A (`n=4..8`, `26.0–26.4 s`): back-view cloak (`55x105`) walking toward doorway. Phase B (`n=4..10`, `27.2–27.8 s`): stationary front-3/4 cloak (`55x100` at `(300, 1090)`) & head (`65x65` at `(310, 985)`) after `26.7->26.8 s` pose swap.*

| Sample | Time (s) | Pose | Torso `YAVG` | Torso `R` | Torso `B` | Torso `R - B` | Head `YAVG` | Head `R - B` | Notes |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| `f011` (`A n=4`) | 26.0 | Back walk | 161.94 | 247.73 | 93.97 | **+153.76** | — | — | Near right-hand handheld lantern |
| `f012` (`A n=5`) | 26.1 | Back walk | 133.44 | 214.68 | 63.92 | **+150.76** | — | — | Pure orange cloak (back) |
| `f013` (`A n=6`) | 26.2 | Back walk | 133.36 | 215.49 | 60.63 | **+154.87** | — | — | Pure orange cloak (back) |
| `f014` (`A n=7`) | 26.3 | Back walk | 117.97 | 190.70 | 53.31 | **+137.39** | — | — | Shifts toward cooler left cloak edge |
| `f015` (`A n=8`) | 26.4 | Back walk | 122.99 | 193.38 | 60.44 | **+132.94** | — | — | Approaching bridge/doorway |
| `f023` (`B n=4`) | 27.2 | Front-3/4 | 136.97 | 192.43 | 105.12 | **+87.31** | 178.14 | +75.36 | Post-swap (`f019`), settling at door |
| `f024` (`B n=5`) | 27.3 | Front-3/4 | 136.33 | 189.15 | 108.21 | **+80.93** | 172.79 | +82.09 | Stationary `(300, 1090)` begins |
| `f025` (`B n=6`) | 27.4 | Front-3/4 | 140.95 | 196.48 | 109.76 | **+86.72** | 173.85 | +84.53 | Smooth luminance + warmth rise |
| `f026` (`B n=7`) | 27.5 | Front-3/4 | 141.57 | 198.91 | 107.23 | **+91.68** | 177.87 | +74.80 | Blink shifts head slightly |
| `f027` (`B n=8`) | 27.6 | Front-3/4 | 142.29 | 201.28 | 105.57 | **+95.72** | 183.74 | +70.12 | Stationary cloak keeps warming |
| `f028` (`B n=9`) | 27.7 | Front-3/4 | 142.07 | 201.09 | 105.65 | **+95.44** | 181.75 | +74.01 | Stationary cloak |
| `f029` (`B n=10`) | 27.8 | Front-3/4 | 142.38 | 201.85 | 105.07 | **+96.77** | 184.02 | +69.45 | Peak cloak `YAVG` & `R-B` before cut (`f030`) |

---

## What is still UNKNOWN
1. **Exact 3D mesh vs layered-card geometry of `#02`'s standing tie guy — UNKNOWN:** We directly measured that his torso/legs foreshorten to `0 px` while his circular head tracks the camera up to ~85° (`f1167`), and that the mustache guard snaps at `f1162 -> f1163` to a spherical head + 3D cap matching the seated characters. Whether the tie guy's torso/head is a true 3D sphere/capsule rig (like the seated characters) or a 2D billboard head mounted above a vertical torso plane cannot be proven from pixel bounding boxes alone without seeing a side-orbit of that rig.
2. **Exact shadow-caster geometry in `#23` — UNKNOWN:** While the shadow silhouettes match a planar front-facing cutout (`85%` INFERRED) rather than a volumetric 3D human body, `#23` does not show an overhead or 90°-yawed light casting a razor-thin `0 px` line shadow to distinguish a shadow-casting 2D card from a thin cutout-shaped 3D proxy mesh.
3. **Normal-map vs flat-card lighting + post-process bloom separation in `#12`/`#17` — UNKNOWN:** `signalstats` proves smooth frame-by-frame luminance and `R - B` shifts on stationary/walking 2D cards, ruling out constant baked art; however, it cannot separate how much of the smooth gradient comes from 3D scene lights/normal maps on the card shader versus screen-space additive lamp bloom (`#17` doorway glow).

---

## Scratch Artifacts Created (Local Only under `D:\AI\mvp-bridge\work`, Not Committed)
- V1 (`#02`): `v1_f001.png`–`v1_f068.png` (`68` frames `1080x1920`), `v1_grid_01.png`–`v1_grid_14.png`, `v1_g052.png`–`v1_g055.png`, `v1_g057.png`.
- V2 (`#23`): `v2a_f001.png`–`v2a_f027.png`, `v2b_f001.png`–`v2b_f017.png`, `v2c_g_01.png`–`v2c_g_04.png`, `v2d_g_01.png`–`v2d_g_06.png`, `v2e_g_01.png`–`v2e_g_06.png`, `v2_g_3600.png`, `v2_g_4050.png`, `v2_g_4623.png`, `v2_g_4650.png`, `v2_zoom_3600.png`, `v2_zoom_4050.png`, `v2_zoom_4650.png`.
- V3 (`#12`, `#17`): `v3_12_f001.png`–`v3_12_f046.png`, `v3_17_f001.png`–`v3_17_f031.png`, crop verification sheets `v3_12_t2_check.png`, `v3_12_h2_check.png`, `v3_12_s2_check.png`, `v3_17_track_sheet.png`, `v3_17a3_t_check.png`, `v3_17b3_t_check.png`, `v3_17b3_h_check.png`, and `signalstats` logs `v3_12_*_*.txt` / `v3_17*_*_*.txt`.
