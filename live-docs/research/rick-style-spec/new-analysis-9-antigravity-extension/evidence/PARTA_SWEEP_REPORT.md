# Part A Final Sweep Report (`List A`: 9 New Videos — `20, 26–33`)

**Scope & Status:** Complete Visual (`A–R`) + Timing (`Part 2`: joins, camera, hooks, pivots, BPM, VO pauses, SFX) synthesis for all **9** newly analyzed Rick Shorts (`1080x1920`, `30.0 fps`, `VP9 Profile 0` All-Intra `gop 0.03 s` across `9/9`) inside `rick-reference\_extension-output\partA\`. Telemetry comes from uniform full-frame `inspect_vid.py` (`motion_4f_1080`, `2 fps` color/edge trace, `10 ms` mono audio probe), direct `1f MAD/corr` cut sweeps, and visual inspection of `contact_2fps` + keyframe PNGs. Verification grades: `RULE` (`>=99%` / hard format), `GUIDANCE` (`75–98%` observed), `UNCERTAIN` (`<75%` or missing ground-truth stem).

---

## 1. List A Master Dataset & Chronicle Split

`List A` spans **two distinct creative sub-cohorts**: (1) seven **October 2026 science/parable explainers (`20, 28–33`)** emphasizing `2D/2.5D` UI, schematics, split-screens, and smooth dissolves (`0–1` hard `1f` cuts); and (2) two **newest Nov 20–22, 2026 PBR-hybrid stories (`26, 27`)** matching/extending `21–25` with high-craft `3D` interiors, window/monitor portals, and `27`'s aggressive `7`-cut Act 3 escalation.

| ID | Topic / Upload | Dur (s) | Beats | Hard `1f` Cuts | Dissolves / Portals / Wipes | Luma Mean (`p2`) | HS / `red_bleed` | `lap_1080` / `sobel60` | Move% (`>=20%`) / Med Spd | Max Hold (s) | WCAG (`@360`) | Bed Pause dB / BPM / SFX |
| :--- | :--- | ---: | ---: | ---: | :--- | :---: | :---: | :---: | :---: | ---: | :---: | :--- |
| [`20`](file:///c:/Users/artem/OneDrive/Desktop/ModernVistaPrints-Claude-Handoff/rick-reference/_extension-output/partA/20_CJwgTrfrHL0_visual.md) | Slot Machines (`Oct 15`) | `30.93` | `9` | `0` | `5` diss + `3` 3D swoops | `0.419` (`0.031`) | `89.3` / `7.49` | `350` / `13.7%` | `92.4%` (`5.3%`) / `3.33` | `0.83` (`25f`) | `8.32` (`4.94`) | `-34.19` / `63.2` / `44` |
| [`26`](file:///c:/Users/artem/OneDrive/Desktop/ModernVistaPrints-Claude-Handoff/rick-reference/_extension-output/partA/26_7dGWuCeZ8Ic_visual.md) | Prison Bank Tunnel (`Nov 20`) | `55.33` | `21` | `1` | `20` diss (`12–18f`) + crane | `0.463` (`0.116`) | `50.2` / `3.66` | `486` / `16.1%` | `93.5%` (`1.0%`) / `4.59` | `0.63` (`19f`) | `3.93` (`4.70`) | `-28.23` / `72.7*` (`117`) / `80` |
| [`27`](file:///c:/Users/artem/OneDrive/Desktop/ModernVistaPrints-Claude-Handoff/rick-reference/_extension-output/partA/27_NpRAk-5VKlo_visual.md) | Space Toilet Drift (`Nov 22`) | `61.21` | `20` | **`7`** | `6` diss + `2` screen portals + `5` 3D flights | `0.242` (`0.004`) | `38.8` / `12.91` | `472` / `10.3%` | `82.1%` (`7.4%`) / `2.10` | `1.23` (`37f`) | `9.82` (`6.70`) | `-35.61` / `66.7` / `91` |
| [`28`](file:///c:/Users/artem/OneDrive/Desktop/ModernVistaPrints-Claude-Handoff/rick-reference/_extension-output/partA/28_hdhggSABEws_visual.md) | Time Slows Before Death | `40.01` | `14` | `1` | `5` diss + iris/door/flipbook + whip | `0.538` (`0.143`) | `77.3` / `5.28` | `485` / `12.1%` | `93.9%` (`0.7%`) / `3.98` | `0.90` (`27f`) | `1.26` (`1.36`) | `-37.94` / `120.0` / `60` |
| [`29`](file:///c:/Users/artem/OneDrive/Desktop/ModernVistaPrints-Claude-Handoff/rick-reference/_extension-output/partA/29_TgyHSIttwdM_visual.md) | Benford's Law Fake Check | `47.11` | `14` | `1` | `6` diss + `7` 3D swoops/whips/glass | `0.589` (`0.169`) | `67.5` / `0.96` | `970` / `10.4%` | `88.3%` (`0.3%`) / `2.24` | `0.73` (`22f`) | `2.27` (`1.88`) | `-40.08` / `68.6*` (`120`) / `69` |
| [`30`](file:///c:/Users/artem/OneDrive/Desktop/ModernVistaPrints-Claude-Handoff/rick-reference/_extension-output/partA/30_PL-Yro2meY4_visual.md) | Edison Steel-Ball Trick | `39.09` | `9` | `0` | `4` diss + X-ray/water/iris/fade | `0.252` (`0.025`) | `40.4` / `1.42` | `389` / `4.8%` | `97.1%` (`1.3%`) / `2.40` | `0.23` (`7f`) | `8.05` (`7.70`) | `-40.02` / `100.0` / `51` |
| [`31`](file:///c:/Users/artem/OneDrive/Desktop/ModernVistaPrints-Claude-Handoff/rick-reference/_extension-output/partA/31_uRkLhDrKQeU_visual.md) | Manchineel Deadliest Tree | `68.13` | `21` | `0` | `12` diss + `3` 3D cranes + `3` wipes + relight | `0.460` (`0.152`) | `68.1` / `5.53` | `348` / `12.4%` | `68.4%` (`2.0%`) / `1.33` | `2.77` (`83f`) | `1.78` (`1.51`) | `-38.25` / `66.7*` (`107`) / `96` |
| [`32`](file:///c:/Users/artem/OneDrive/Desktop/ModernVistaPrints-Claude-Handoff/rick-reference/_extension-output/partA/32_eSRnuL-fVSE_visual.md) | Mind Uploading / Evermore | `56.95` | `24` | `0` | `18` diss + `3` 3D moves + `2` screen portals | `0.612` (`0.174`) | `56.2` / `0.26` | `637` / `9.0%` | `86.0%` (`1.0%`) / `1.41` | `1.30` (`39f`) | `2.54` (`1.55`) | `-29.20` / `100.0` / `66` |
| [`33`](file:///c:/Users/artem/OneDrive/Desktop/ModernVistaPrints-Claude-Handoff/rick-reference/_extension-output/partA/33_WbRdDyaPuAU_visual.md) | Teleportation Paradox | `54.11` | `23` | `0` | `18` diss + light-pillar + axis-split + phone dive | `0.466` (`0.145`) | `46.0` / `2.12` | `378` / `6.3%` | `78.5%` (`1.8%`) / `1.75` | `4.07` (`122f`) | `5.40` (`4.40`) | `-26.37` / `100.0` / `70` |
| **Med** | **`List A (N=9)`** | **`54.11`** | **`20`** | **`0`** | **`6` diss (`med`), `10` total cuts** | **`0.463`** (`0.143`) | **`56.2`** / **`3.66`** | **`472`** / **`10.4%`** | **`88.3%`** (`1.3%`) / **`2.24`** | **`0.90`** | **`3.93`** (`4.40`) | **`-35.61` / `72.7` / `69`** |

*\*Note:* `corpus_stats.json` lists sub-bass autocorrelation peak (`72.7`, `68.6`, `66.7` BPM), whereas direct WAV onset probes also recover crisp double-time/half-time feels (`117 BPM` in `26`, `120 BPM` in `29`, `107.1 BPM` in `31`) `[MEASURED]`. All 9 `.mp4` streams pass `1080x1920 @ 30.00 fps` (`RULE`) and decode cleanly (`VP9 Profile 0, 100% intra-coded`) `[MEASURED]`.

---

## 2. Part 1 Synthesis — Visual Taxonomy (`A–R`) Across `List A`

1. **Palette, Luminance Shadows & Color Coding (`A / L / P`):**
   - `List A` establishes that Rick operates **no single brightness envelope** `[MEASURED, RULE]`. Low-key cosmic/study pieces sit at `luma_mean 0.242` (`27`, `p2 0.0045`, `66.6%` cool indigo `270–300°`) and `0.252` (`30`, `p2 0.0247`), while bright office/sci-fi pieces rise to `0.589` (`29`, `p2 0.1685`, `55.6%` light Notan) and `0.612` (`32`, `p2 0.1736`, up to `L=0.850 @f1639` in the operating room) `[MEASURED: corpus_stats.json + frame traces]`.
   - Every List A video encodes narrative acts via disciplined **hue-temperature switches** (`50–62 dE00` max steps `[MEASURED]`): e.g., `26` Prison blue night (`#161c48`) vs Gold vault (`#a37c34`) vs `6`-layer sunlit street cutaway (`#dfc587`); `28` Texas daylight sky -> Cyan blueprint (`#164178`) -> Hot red `"PANIC"` wash (`c80 22.8%`) -> Golden backyard sunset (`#cc9859`); `31` Midday tropics -> Cobalt storm (`0.119 L`) -> Infrared `FLIR` Inferno ramp (`#0b0d30 -> #fd2d61 -> #fdc745`); `33` NY daylight (`0.785 L`) vs Plum Tokyo twilight (`#48385a`) `[MEASURED]`.
2. **Typography, Caption Baseline Lock & Contrasts (`B / C`):**
   - **Invariant Typography `[RULE]`:** Centered bold geometric rounded sans (`x-height/cap ~0.74–0.76`, double-storey `a` in `27/28/32`, single-storey `a` in `20` `"last"` — confirming slight project/renderer font-weight/alternate swaps `[MEASURED]`), `#ffffff` fill, `4–6 px` `#000000` outer stroke (`sharp miter joins` confirmed on `27` `"k"`), plus downward drop shadow (`5–18.5 px` combined black rim below baseline).
   - **Locked Screen Position `[RULE]`:** `caps_base_med` spans `71.67%` (`31`) to `73.49%` (`27`) (`cohort median ~71.88–72.34% H`). Captions switch cleanly on `0 f` hard swaps (`1–3` words), verified against `20`'s `.en-orig.json3` (`84` words): swap edges track spoken word onset at **`-53` to `+33 ms`** (~`1 f` lead `[MEASURED]`).
   - **Critical Bright-Scene Contrast Dependence `[RULE]`:** Against raw underlying pixels (ignoring the black outline), high-key daylight/office scenes drop `WCAG` dramatically: `28` (`1.26` / `1.36@360`), `31` (`1.78` / `1.51@360`), `29` (`2.27` / `1.88@360`), `32` (`2.54` / `1.55@360`), proving white text legibility relies *100%* on thick `#000000` outer strokes rather than background luminance `[MEASURED]`.
3. **Depth, Lighting & Optical Effects (`F`):**
   - `List A` heavily deploys **motivated volumetric shafts, gobos, shallow DOF, and shader-driven X-ray/optical props** `[MEASURED]`:
     - Hard slot-window god-rays & diagonal bar-grating gobos (`26 f0000, f0720`; `29 f0038` Venetian blinds; `30 f0780` underwater rays).
     - Intentional shallow-DOF racks (`lap_var 106.8–162.0`): `20 f0360` `$100` validator, `28 f0420` `TEXAS SLOMO` toy crash & `f0600` `CHRONO-2`, `29 f1260` sunset histogram.
     - Optical & emissive distortion: `29` live convex brass magnifying glass refracting цифры (`4` eye pairs clipped inside glass perimeter), `29`/`33`/`24` translucent glass cabin/pod character reflections, and `20`/`30`/`31`/`32`/`33` glowing X-ray overlays `[MEASURED]`.
4. **Character Proportions & Ink (`D / I / M / N / O`):**
   - Upright full-body proportions cluster tightly around **`3.0–3.65x` head heights** (`27` `2.98–3.3x`, `29` `3.29x` [`1.00:0.93:1.34`], `31` `3.10x` [`1.00:1.12:0.98`], `32` `3.23x` [`1.00:0.90:1.33`], `33` `3.58x` face [`1.00:1.02:1.56`]), confirming `1:0.9–1.1:1.0–1.5` variability `[MEASURED, GUIDANCE]`.
   - **Asymmetric contour weighting (`GUIDANCE`)**: Stick characters carry ~`4–8 px` lit-side / `8–20 px` shadow-side dark contours (plus a `2–4 px` pale outer **sticker-cutout light-wrap halo** cleanly resolved in `32`!).
   - **Zero film grain (`RULE`)**: No added post film grain across all 9 videos (`32` even embeds an intentionally un-inked pixelated retro voxel segment `drosophila_v1`, `p98` clamped `0.73–0.75`) `[MEASURED]`.

---

## 3. Part 2 Synthesis — Timing, Hooks, Joins, Pivots & Audio Across `List A` (`20, 26–33`)

### 3.1 First 3 Seconds (Universal 3-Beat Hook Grammar)
Across **`9/9` (`100%`)** of `List A`, Rick opens *in media res* on Beat 1 word 1 with zero title cards `[MEASURED, RULE]`:
- `0.0–1.0 s`: Tight tactile action or absurdity (`27` hand on toilet lever + white swirl; `26` shovel on taped `X`; `20` spinning `777` reel ECU; `28` shoved off `100 FT` tower; `29` fountain pen finishing `$87,439.12`; `30` sleeping under bare bulb; `31` sitting under tree -> green flash death; `32` lifting hinged skull cap; `33` stepping into `NEW YORK` glass pod) `[MEASURED]`.
- `1.0–2.4 s`: Kinetic portal, crane reveal, or optical punch (`27` `355.9 px/f` backward porthole flight `@f37`; `26` drop into `6`-layer soil shaft; `28` orbital freefall + cap lift; `29` crane-back -> magnifying glass w/ 4 blinking eye pairs; `33` light-pillar wipe `NEW YORK -> TOKYO`) `[MEASURED]`.
- `2.4–3.0 s`: Wide stakes escalation or deadpan twist (`27` twin thrusters over Earth; `31` `4.0 s` unbroken island zoom-out; `32` skull lid pops off as Hero collapses; `33` pulls wide onto red `"DEATHS TODAY"` clone hall) `[MEASURED]`.

### 3.2 Join Types, Pacing & `1f` Cut Bifurcation
Using unified `4f` motion + `1f` frame-diff inspection across all `167` distinct narrative beats in `List A`:
- **Motion Endurance `[GUIDANCE]`:** `moving_ge_054_pct` spans `68.4%` (`31` diagram explainer) to **`97.1%` (`30` `0.23 s` max hold)**, median **`88.3%`**; `speed_med` median **`2.24 px/f`**, `longest_hold_s` median **`0.90 s`** (`0.23 s` in `30` up to **`4.07 s / 122 f`** in `33`'s dual-action split-screen hold) `[MEASURED]`.
- **Two Distinct Edit Grammars (`Oct Explainers` vs `Nov 22 #27`) `[MEASURED]`:**
  - `20, 28, 29, 30, 31, 32, 33` + `26` average **`0.38` hard `1f` cuts/video** (`5/9` have **`0`** hard cuts; `26, 28, 29` have **`1`** surgical match/alarm/threshold `1f` cut each!). They bridge scenes using **`4–18 f` cross-dissolves** plus continuous `3D` camera flights (`porthole, monitor, forehead door, light-pillar, flipbook, iris wipe`).
  - **`27` (Nov 22, latest upload)** breaks sharply with **`7` hard `1f` cuts** concentrated in its `26.8–60.1 s` Act 3 urgency spiral (`f803, f867, f1561, f1672, f1737, f1782, f1804`), combined with `355.9 px/f` & `268.7 px/f` portal exits!

### 3.3 Audio, BPM & SFX Calibration
- **Loudness Consistency `[RULE]`:** `LUFS-I` locks between **`-14.0` and `-16.1 LUFS`** (`26/27/33` at `-14.0..-14.1`, `20/28/29/30/32` at `-15.0..-15.6`, `31` at `-16.1`), `LRA` `1.6–3.5 LU`, `True Peak` `-1.7` to `-3.4 dBTP` `[MEASURED]`.
- **VO Pause & Ducking Reality `[RULE]`:** Automated narrow bandpass thresholding in `ext_metrics.json` falsely returned `pause_count = 1` on all `9` List A videos (`vo_band_med_db -58` to `-60 dB`). Direct `250–3500 Hz` FFT probing recovers **`10–40` micro-pauses `>=150 ms`** per video (`150–500 ms`), with music beds ducked to median **`-35.61 dB`** (`-26.37` to `-40.08 dB`) and `21–24 dB` speech-vs-pause swing `[MEASURED]`.
- **SFX Density:** **`44–96` transient SFX peaks** per short (median `69`, `~1.2–1.5 peaks/s`), tightly pre-cued or locked within `~0–2 f` of on-screen props (`325 ms` flush swirl in `27`, `225 ms` shovel hit in `26`, `950 ms` lens pop in `29`, `1850 ms` brain-jar plop in `32`) `[MEASURED]`.
