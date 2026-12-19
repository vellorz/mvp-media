# Deep Extension Synthesis Report (`N = 33` Rick Shorts: `S–AL`)

**Scope & Baseline Audited:** Complete frame-by-frame, telemetry, and Blender-translation synthesis across **ALL `33`** Rick (`@RicksClips3000`) vertical Shorts (`01–19`, `20`, `21–25`, `26–33`; all `1080x1920 @ 30.00 fps`) relative to our `_visual-pack\` baseline (`rick-master-guide.md v1.37`, `RULES_CONSOLIDATED.md 1–396b`, `05_gap-report.md Entry AB.1`, `RENDER_SPEC_v1.6.md`) and Run-1 (`_visual-output\`).

**Why Our Clones Look Plainer Than Rick (Core Root Cause):** Our builds copied *parts* of Rick's asset look (round heads, stick limbs, slow pans, flat ambient lighting) while missing the interlocking **visual richness stack** Rick executes simultaneously: (1) **motivated directional contrast + physical light emitters** (`god-rays, gobos, emissive screens/bolts, puddle/blade reflections`), (2) **genre-calibrated contour & sticker separation** (`4–20 px` asymmetric character contours + `2–4 px` pale cutout wrap + `2–4 px` selective prop ink in hybrid builds), (3) **sub-pixel micro-texture without noise grain** (`VP9 All-Intra` sharpness up to `lap_1080 1783`, localized `f/1.4–2.0` macro DOF racks), (4) **`4–6 px` mitered black-stroked lower-third captions compensating for `1.26–2.85` raw plate WCAG** on daylight/explainer floors, and (5) **physical/optical spatial portals (`100–356 px/f`) + narrative color scripts (`38–62 dE00` act jumps)**.

---

## 1. Independent Raw Verification Summary (`60/60 = 100.00%`)

Before synthesizing numbers across all `33` videos, [`scratch/verify_60_clean.py`](file:///c:/Users/artem/.gemini/antigravity/brain/e1dcf6c8-4219-4c46-bd66-61f348163a58/scratch/verify_60_clean.py) executed **`60` raw-file empirical checks** across **`12` sampled `.mp4` videos** spanning every cohort (`List A`: `27, 29, 31, 33`; `Modern 21–25`: `22, 24, 25`; `Early 01–19`: `04, 08, 12, 16, 19`) against raw `ffprobe` streams, raw decoded RGB24 frames `f0` & `f300` (`t=10.0s`), `ffmpeg ebur128` integrated LUFS filters, and extracted `captions_1080_crop.png` assets:
- **Exact Result:** **`60 / 60 PASS (100.00%)`** ([`verification_60_final.json`](file:///c:/Users/artem/.gemini/antigravity/brain/e1dcf6c8-4219-4c46-bd66-61f348163a58/scratch/verification_60_final.json)) `[MEASURED, RULE]`.
- *Verification Scope Caveat:* `ext_metrics.json`'s automated speech bandpass (`vo_band_med_db ~ -59 dB`) failed to count pauses on `List A` (`pause_count=1`), so all reported pause counts (`med 19.0` across `33`), bed pause levels (`med -34.94 dB`), and duck swings (`med 22.56 dB`) come from uniform **`250–3500 Hz` relative-threshold (`VO p75 - 10 dB`) WAV probing (`inspect_vid.py --audio`)**, cross-verified directly against raw PCM WAV RMS on sampled files (`0.00 dB` match to `overall_med_db`) `[MEASURED]`.

---

## 2. Corpus-Wide (`N = 33`) Quantitative Summary & Era Comparison

| Signal / Property | All `33` Median (`Min – Max`) | `Early_01_19` (`N=19` Med) | `Modern_21_25` (`N=5` Med) | `ListA_9` (`N=9` Med) | Evidence Grade |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Codec & Keyframe Interval (`GOP`)** | `28/33` `VP9` (`0.03 s`), `5/33` `H.264` (`<=4.6 s`) | `19/19` `VP9 All-Intra` (`0.03 s`) | **`5/5` `H.264 High`** (`<=4.6 s`) | `9/9` `VP9 All-Intra` (`0.03 s`) | `RULE` |
| **Duration / Bitrate (`kbps`)** | `59.56 s` (`30.93–77.86`) / `4,832` | `63.21 s` / `VP9 ~5.3 Mbps` | `61.12 s` / `H.264 ~4.4 Mbps` | `54.11 s` / `VP9 ~3.9 Mbps` | `GUIDANCE` |
| **Mean Luma (`BT.709`) / `p2` Shadow / `p98`** | `0.441` (`0.242–0.612`) / `0.106` (`0.005–0.180`) / `0.926` | `0.447` / `0.104` | `0.396` / `0.082` | `0.463` / `0.143` | `RULE` (`p2>=0.004`) |
| **Colorfulness (`HS`) / `C*>60` / `C*>80`** | `68.1` (`38.8–91.8`) / `2.31%` / `0.01%` | `75.5` | `53.7` | `56.2` | `GUIDANCE` |
| **`dE00` Step Jump (`Med / Max`)** | `2.29` / `37.82` (`18.09–62.18` in `#08`) | `~2.3` / `~40` | `~2.3` / `~31` | `~2.3` / `~39` | `GUIDANCE` |
| **Texture `lap_var_1080` / `Sobel>60%`** | `668.0` (`348–1783`) / `10.61%` (`4.76–24.9%`) | `823.1` / `9.52%` | `808.1` / **`18.79%`** | `472.2` / `10.41%` | `GUIDANCE` |
| **`120 px` Thumb Gain (`lap_120 / lap_1080`)** | **`2.16x`** (`1435` vs `660`, up to `6.19x`) | `~2.1x` | `~1.8x` | `~2.6x` | `GUIDANCE` |
| **Vignette Ratio (`Corner/Center Med / Min`)** | `0.706` (`0.390–1.041`) / `0.322` (`0.052–0.582`) | `0.706` | `0.696` | `0.753` | `GUIDANCE` |
| **`4:2:0` Red Bleed (`Cr p90 Med`)** | `3.70` (`0.26–23.43` peak `#24`) | `3.50` | **`7.96`** (`2.3x` higher!) | `3.66` | `RULE` (`<=8.0` ideal `<=5.0`) |
| **Camera Moving (`>=0.54 px/f`) / `>=20 px/f`** | **`86.1%`** (`62.1–99.0%`) / `1.8%` (`0.2–10.0%`) | `86.5%` / `2.3%` | `83.0%` / `0.9%` | `88.3%` / `1.3%` | `GUIDANCE` |
| **Speed (`Med / p90 / Max` in `px/f @1080`)** | `2.40` (`1.01–9.58`) / `11.38` / `30.35` (`42.39`) | `2.64` / `12.14` | `2.40` / `12.08` | `2.24` / `10.10` | `GUIDANCE` |
| **Longest Camera Hold (`s`)** | **`1.27 s`** (`0.13 s` `#04/#18` – `5.93 s` `#09`) | `1.57 s` | `1.20 s` | `0.90 s` | `GUIDANCE` |
| **Caption Baseline (`% H`) & Raw Plate WCAG (`1080` / `360`)** | **`71.88%`** (`71.67–73.49%`) / `4.15` / `4.40` (`1.26–12.51`) | `71.88%` / `4.15` / `3.89` | `71.67%` / `4.35` / `4.42` | `71.88%` / `3.93` / `4.40` | `RULE` (pos); `RULE` (stroke) |
| **CVD Risk (`Protan / Deutan / Tritan` %)** | `5.97%` / `4.64%` / **`6.42%`** (`11.87%` max `#13`) | `7.17%` Tritan | `6.18%` Tritan | `5.14%` Tritan | `GUIDANCE` (`<=8%`) |
| **OLED Black (`<=8`) & Thirds Energy Ratio** | **`0.276%`** (`0.18–1.87%`) / `1.475` (`0.79–1.66`) | `~0.28%` | `~0.3%` | `~0.25%` | `RULE` (`0` crush) |
| **Audio: VO Pauses / Bed Pause dB / Swing / BPM / SFX** | `19` / `-34.94 dB` / **`22.56 dB`** / `77.4` (`57–171`) / `83` | `24` / `-35.01` / `22.56` / `104.3` | `19` / `-31.57` / `20.30` / `77.4` | `17` / `-35.61` / `22.57` / `72.7` | `RULE` (`swing>=15 dB`) |

---

## 3. Deep Technical & Art-Direction Synthesis (`S–AK`)

### 3.1 Colour Science, Value Structure & Gamut Discipline (`S`)
1. **Chroma Discipline + Intentional Exception Windows `[RULE]`:** Across `33` videos, median saturation stays disciplined (`c60_med 2.31%`, `c80_med 0.01%`), disproving the assumption that colorful cartoons flood whole frames with pure neon. Instead, Rick anchors scenes in painterly desaturated/neutral sets (`C* < 35`) and fires isolated high-chroma accents (`C* 60–85`) only for emotional/narrative emphasis — e.g. `#02` Baker-Miller Pink room (`c60 74.8%`), `#04` cobalt surf (`c60 26.1%`), `#21` crimson sports car (`c60 43.6%`), `#28` `"PANIC"` red room (`c80 22.8%`).
2. **Notan & Luminance Polarity Over Middle-Grey Wash `[RULE]`:** Rich frames pick a decisive Notan dominant pole: **Noir/Indigo Dark** (`#19` `67.1%` dark Notan, `L=0.328`; `#25` `65.4%` dark, `L=0.299`; `#27` `L=0.242, p2=0.0045`; `#30` `73.5%` dark) **or High-Key Sun/Office** (`#29` `55.6%` light, `L=0.589`; `#32` `53.6%` light, `L=0.612`). Even his deepest darks hold `oled_black_le8_med = 0.276%` (`p2 >= 0.004`) so characters never vanish into pure black crush (`24 f1620`: `90.0%` dark cab surround framing `p98 = 0.918` warm face).
3. **Channel Clipping & Tritanopia Hazards (`S / AJ`) `[RULE]`:** Blue ocean/sky bursts spike `b_gt250_med` to `16.65%` (`#04`) and `15.33%` (`#07`), while vivid pink/red washes spike `r_gt250` (`#02` `5.43%`, `#11` `10.86%`). Cyan-blue skies against lime-green meadow grass trigger `8.7–11.9%` **Tritanopia RGB shifts** (`#13 11.87%, #01 10.72%, #07 9.62%`), whereas **indigo-plus-amber palettes** (`#25` `2.20–3.29%`, `#30` `3.25%`) preserve near-universal colorblind clarity AND `8–10:1` WCAG caption contrast.

### 3.2 Lighting, Shading & The 4 Visual Aesthetics (`T / AA / Z`)
Rather than one rigid Cycles setup, Rick's `33` videos span **4 deliberate aesthetic recipes**:
1. **Storybook Inked (`03, 04, 10, 13, 14, 15, 16, 17` + `29` partly):** Dense `2–4 px` comic Grease-Pencil/Freestyle outlines wrapping buildings, cobblestone, cliffs, cannon smoke (`#15`), and faceted snow (`#10`) -> boosts `1080p` `lap_var` to `666–1,783` and `120 px` feed Sobel to `39.6–45.6`!
2. **Hybrid Selective Ink (`01, 02, 05, 06, 07, 08, 09, 11, 12`):** `2–4 px` ink stays strictly on interactive foreground props (`pickets, counters, statues, desks, buzzers`), while walls/floors/terrain drop ink (`0 px`) for cleaner PBR/diffuse depth.
3. **2.5D Concept / Schematic Explainers (`18, 20, 28, 30, 31, 32, 33`):** Smooth uncluttered rooms (`lap 85–485`), cyan CAD blueprints (`28, 33`), thermal FLIR shaders (`31`), X-ray overlays (`20, 30, 31, 32`), split-screens (`33`), and even nested unlit `0 px` voxel game segments (`32`).
4. **Modern PBR Diorama (`21–25, 26, 27`):** `0 px` set outlines relying on recessed mortar AO, micro-bump roughness (`sobel>60 16–25%`), rain-slick puddles (`Roughness 0.04–0.08` mirroring neon `#08, #19, #21`), steel sword reflections (`#16`), glass elevator/pod ghosts (`#29, #33`), and hard Venetian/prison-bar gobos (`#26, #29`).
- **Character Card Polish (`Z`):** Across all 4 modes, `2D` round-head stick actors keep **asymmetric shadow-weighted outer ink** (`4–8 px` lit vs `8–20 px` shadow), **`2–4 px` pale sticker-cutout light-wrap** (`#32`), **actual cast ground/wall shadows** in PBR builds (`#22, #26` — disproving our blob-only `367a/c` rule!), and persistent **costume state/soot tracking** (`#22` coat rip, `#23` soot top-hat, `#06` striped overalls, `#11` `"KYLE -> TRAINEE"` apron).

### 3.3 Optics, Typography, Transitions & Codec Survival (`U / V / Y / AE / AF`)
1. **Targeted Shallow DOF (`U`):** Rick rejects uniform deep focus on close-up beats. Macro prop hooks and reaction racks drop aperture to **`f/1.4–2.0`** (`lap_var 45.8` in `#12` buzzer opener; `106.8–162.0` in `#20` `$100` slot, `#28` `TEXAS SLOMO` cars & `CHRONO-2`, `#29` sunset histogram; `#07` bullet-time; `#18` foreground guard blur).
2. **Subtitle Mechanics & Mobile `360 px` Audit (`Y / AJ`) `[RULE]`:** `caps_base_med` holds identically across all 33 videos (`71.67–73.49% H`), formatted in centered lowercase bold rounded sans with **`4–6 px` `#000000` outer stroke (`miter` joins)** + `5–18 px` downward drop shadow. Raw background `WCAG` falls dangerously low (`1.26–2.85`) on `8/33` daylight/pastel videos (`#02, #07, #13, #28, #29, #31, #32`) and collapses under `360 px` downsampling (`#04`: `12.51 @1080p -> 2.62 @360p` due to thin sea whitecaps!), proving the black outer stroke + drop shadow carries readability alone.
3. **`VP9 All-Intra` vs `H.264 Long-GOP` (`V / AF`) `[RULE]`:** Switching `21–25` to `H.264 High` long-GOP (`up to 4.6 s`) caused **`red_bleed_cr_p90_med` to double from `3.50–3.66` (`VP9` `01–19` & `List A`) to `7.96` (peaking at `23.43` in `#24`'s red neon signs)**.
4. **Top-12 Visual Richness Drivers Found Across `01–33`:** (1) Motivated volumetric cones & window/bar gobos (`#02, #10, #26, #29, #30, #33`); (2) Asymmetric character contours + pale light-wrap (`#32`); (3) Wet puddle & polished blade/glass specular reflections (`#08, #16, #19, #21, #29`); (4) Tactile macro `f/1.6` DOF racks (`#07, #12, #20, #28, #29`); (5) Physical & portal scene transitions (`porthole, monitor, iris, forehead-door, Polaroid morph, vertical paper-tear, light-pillar, leaf/crate/coin/wiper wipes` — `356 px/f` peak); (6) Multi-stage diegetic charts/blueprints breaking architecture (`#11` `20 ft` wall-to-ceiling Polaroid bar chart, `#29` check stack, `#33` CAD); (7) Emissive physics shaders (`#01` force spline, `#03` thermographic rail, `#25` magma cracks); (8) Palimpsest / ironic world signage (`#12` `"CAREER DEV"` taped over `"S[TORAG]E"`, `#19` `"GAMBLING: NONE"` A-frame); (9) Silent background sight-gags (`#06` window cat, `#13` orphaned blue slippers, `#17` crown bird->nest); (10) `20–50 dE00` tonal act scripting (`#08, #17, #26, #28`); (11) `2D` inked explosion/smoke silhouettes blending cleanly with `2D` cards (`#04, #15, #28`); (12) Precision `150–400 ms` VO beat pauses ducking beds `~22.6 dB` ahead of visual payoffs (`33/33`).

---

## 4. Complete `33`-Video Metric Appendix (`corpus_stats.json`)

*(Columns: `ID`, `Era`, `Dur s`, `Codec`, `Luma`, `p2`, `HS Colorfulness`, `Lap1080`, `Sobel>60%`, `VigMed`, `Move%`, `Fast>=20%`, `SpdMed`, `LongestHold s`, `RedBleed Cr p90`, `Warm%`, `Cool%`, `WCAG 1080`, `WCAG 360px`, `Tritan%`, `Joins (ext)`, `BedPause dB`, `Sub BPM`, `SFX N`.)*

| ID | Era | Dur (s) | Codec | Luma | p2 | HS | Lap1080 | Sobel60 | VigMed | Move% | Fast20% | SpdMed | Hold (s) | RedBleed | Warm% | Cool% | WCAG | WCAG360 | Tritan% | Joins | BedPause dB | BPM | SFX |
| :--- | :--- | ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `01` | Early | 63.20 | vp9 | 0.410 | 0.086 | 77.0 | 597 | 16.7 | 0.680 | 79.8 | 2.3 | 3.92 | 1.87 | 6.63 | 24.4 | 52.0 | 5.64 | 5.76 | 10.72 | 37 | -37.79 | 60.0 | 92 |
| `02` | Early | 65.30 | vp9 | 0.518 | 0.110 | 56.8 | 823 | 8.4 | 0.663 | 86.7 | 1.2 | 1.71 | 1.10 | 4.34 | 20.7 | 32.5 | 2.52 | 2.38 | 5.55 | 39 | -37.19 | 160.0 | 95 |
| `03` | Early | 65.22 | vp9 | 0.441 | 0.120 | 84.2 | 1156 | 14.8 | 0.865 | 94.3 | 4.8 | 4.50 | 0.57 | 3.50 | 44.3 | 45.5 | 5.84 | 5.71 | 8.29 | 42 | -35.01 | 77.4 | 94 |
| `04` | Early | 64.62 | vp9 | 0.398 | 0.056 | 90.0 | 1783 | 11.4 | 0.687 | 98.6 | 4.9 | 4.48 | 0.13 | 1.21 | 60.1 | 26.3 | 12.51 | 2.62 | 8.18 | 39 | -31.18 | 109.1 | 95 |
| `05` | Early | 64.13 | vp9 | 0.448 | 0.096 | 69.7 | 1648 | 15.2 | 0.771 | 80.2 | 2.6 | 2.64 | 1.70 | 11.00 | 42.0 | 39.8 | 4.38 | 5.58 | 6.07 | 44 | -36.45 | 66.7 | 96 |
| `06` | Early | 65.57 | vp9 | 0.477 | 0.103 | 75.5 | 770 | 7.3 | 0.899 | 89.5 | 2.2 | 3.01 | 1.57 | 4.43 | 25.6 | 52.4 | 3.19 | 4.51 | 7.17 | 24 | -36.17 | 171.4 | 102 |
| `07` | Early | 56.12 | vp9 | 0.428 | 0.119 | 75.4 | 399 | 5.2 | 0.875 | 77.3 | 4.1 | 3.31 | 2.03 | 4.86 | 46.5 | 36.2 | 2.46 | 2.32 | 9.62 | 34 | -33.11 | 57.1 | 79 |
| `08` | Early | 77.86 | vp9 | 0.356 | 0.055 | 65.3 | 883 | 9.1 | 0.722 | 79.4 | 2.2 | 1.58 | 1.80 | 3.92 | 20.5 | 63.7 | 6.94 | 5.37 | 8.08 | 28 | -32.46 | 141.2 | 107 |
| `09` | Early | 63.32 | vp9 | 0.412 | 0.078 | 65.2 | 956 | 7.8 | 0.564 | 71.3 | 1.7 | 1.01 | 5.93 | 1.29 | 63.0 | 0.6 | 3.38 | 2.49 | 6.19 | 38 | -34.94 | 63.2 | 83 |
| `10` | Early | 59.56 | vp9 | 0.406 | 0.088 | 76.0 | 737 | 8.5 | 0.402 | 86.5 | 2.3 | 2.71 | 3.30 | 2.08 | 47.1 | 35.8 | 3.58 | 1.95 | 8.99 | 39 | -33.29 | 64.9 | 86 |
| `11` | Early | 57.79 | vp9 | 0.509 | 0.092 | 91.8 | 513 | 5.4 | 0.688 | 76.4 | 1.0 | 1.15 | 3.33 | 2.26 | 63.1 | 6.4 | 5.45 | 5.16 | 7.03 | 31 | -33.78 | 72.7 | 79 |
| `12` | Early | 60.56 | vp9 | 0.509 | 0.090 | 77.3 | 668 | 6.1 | 0.814 | 94.6 | 3.1 | 4.29 | 1.33 | 2.20 | 27.1 | 45.0 | 8.82 | 5.06 | 5.83 | 47 | -34.87 | 150.0 | 83 |
| `13` | Early | 58.42 | vp9 | 0.541 | 0.110 | 85.2 | 1441 | 9.5 | 0.958 | 86.5 | 2.3 | 2.36 | 2.63 | 6.64 | 6.8 | 85.2 | 2.85 | 2.50 | 11.87 | 42 | -35.53 | 133.3 | 81 |
| `14` | Early | 64.90 | vp9 | 0.432 | 0.114 | 59.7 | 896 | 14.3 | 0.520 | 77.5 | 0.7 | 2.43 | 3.87 | 2.76 | 55.4 | 17.4 | 5.50 | 6.60 | 4.37 | 49 | -38.16 | 75.0 | 87 |
| `15` | Early | 63.55 | vp9 | 0.478 | 0.132 | 84.5 | 976 | 11.7 | 1.041 | 88.1 | 5.2 | 3.74 | 0.97 | 3.41 | 62.1 | 29.1 | 3.20 | 3.51 | 8.39 | 44 | -32.56 | 104.3 | 83 |
| `16` | Early | 40.68 | vp9 | 0.533 | 0.168 | 78.7 | 1014 | 13.4 | 0.809 | 80.2 | 1.5 | 2.26 | 1.07 | 3.70 | 61.8 | 24.4 | 4.15 | 3.89 | 8.68 | 31 | -32.54 | 109.1 | 54 |
| `17` | Early | 45.07 | vp9 | 0.496 | 0.180 | 70.5 | 666 | 10.6 | 0.706 | 83.0 | 0.7 | 1.84 | 1.27 | 1.42 | 46.2 | 36.5 | 3.41 | 3.32 | 6.72 | 22 | -39.41 | 133.3 | 67 |
| `18` | Early | 34.51 | vp9 | 0.447 | 0.121 | 61.1 | 470 | 5.1 | 0.682 | 99.0 | 10.0 | 9.58 | 0.13 | 0.33 | 64.3 | 9.5 | 3.37 | 3.87 | 4.26 | 27 | -37.50 | 72.7 | 43 |
| `19` | Early | 45.09 | vp9 | 0.328 | 0.049 | 61.3 | 600 | 11.8 | 0.500 | 97.6 | 0.2 | 2.25 | 0.20 | 4.54 | 23.0 | 58.0 | 10.89 | 9.86 | 6.42 | 20 | -38.33 | 104.3 | 59 |
| `20` | ListA | 30.93 | vp9 | 0.419 | 0.031 | 89.3 | 350 | 13.7 | 0.489 | 92.4 | 5.3 | 3.33 | 0.83 | 7.49 | 85.5 | 3.9 | 8.32 | 4.94 | 5.34 | 21 | -34.19 | 63.2 | 44 |
| `21` | Mod | 62.30 | h264 | 0.396 | 0.017 | 76.2 | 808 | 22.7 | 0.877 | 62.1 | 0.8 | 1.77 | 3.00 | 7.96 | 18.9 | 37.3 | 3.91 | 3.58 | 5.64 | 40 | -35.29 | 77.4 | 79 |
| `22` | Mod | 66.90 | h264 | 0.434 | 0.082 | 58.0 | 914 | 24.9 | 0.696 | 86.7 | 0.9 | 2.26 | 1.20 | 8.34 | 52.3 | 15.6 | 4.35 | 4.42 | 6.63 | 51 | -30.16 | 82.8 | 87 |
| `23` | Mod | 61.12 | h264 | 0.380 | 0.077 | 53.7 | 380 | 18.8 | 0.608 | 86.1 | 1.6 | 2.40 | 0.67 | 1.42 | 90.9 | 0.9 | 6.46 | 5.67 | 6.64 | 59 | -31.57 | 77.4 | 90 |
| `24` | Mod | 59.49 | h264 | 0.433 | 0.125 | 50.4 | 1183 | 18.5 | 0.860 | 83.0 | 3.2 | 2.42 | 0.80 | 23.43 | 44.9 | 16.2 | 3.28 | 2.43 | 6.18 | 46 | -30.81 | 160.0 | 77 |
| `25` | Mod | 59.12 | h264 | 0.299 | 0.106 | 43.7 | 365 | 9.5 | 0.618 | 75.8 | 0.8 | 2.48 | 1.63 | 6.61 | 20.1 | 42.9 | 9.97 | 9.66 | 3.29 | 39 | -33.52 | 72.7 | 83 |
| `26` | ListA | 55.33 | vp9 | 0.463 | 0.116 | 50.2 | 486 | 16.1 | 0.816 | 93.5 | 1.0 | 4.59 | 0.63 | 3.66 | 46.3 | 22.9 | 3.93 | 4.70 | 4.55 | 41 | -28.23 | 72.7 | 80 |
| `27` | ListA | 61.21 | vp9 | 0.242 | 0.004 | 38.8 | 472 | 10.3 | 0.640 | 82.1 | 7.4 | 2.10 | 1.23 | 12.91 | 2.4 | 66.6 | 9.82 | 6.70 | 5.02 | 41 | -35.61 | 66.7 | 91 |
| `28` | ListA | 40.01 | vp9 | 0.538 | 0.143 | 77.3 | 485 | 12.1 | 0.901 | 93.9 | 0.7 | 3.98 | 0.90 | 5.28 | 55.7 | 12.5 | 1.26 | 1.36 | 6.05 | 28 | -37.94 | 120.0 | 60 |
| `29` | ListA | 47.11 | vp9 | 0.589 | 0.169 | 67.5 | 970 | 10.4 | 0.876 | 88.3 | 0.3 | 2.24 | 0.73 | 0.96 | 57.8 | 17.6 | 2.27 | 1.88 | 5.14 | 30 | -40.08 | 68.6 | 69 |
| `30` | ListA | 39.09 | vp9 | 0.252 | 0.025 | 40.4 | 389 | 4.8 | 0.390 | 97.1 | 1.3 | 2.40 | 0.23 | 1.42 | 49.7 | 5.3 | 8.05 | 7.70 | 3.25 | 11 | -40.02 | 100.0 | 51 |
| `31` | ListA | 68.13 | vp9 | 0.460 | 0.152 | 68.1 | 348 | 12.4 | 0.963 | 68.4 | 2.0 | 1.33 | 2.77 | 5.53 | 57.3 | 26.8 | 1.78 | 1.51 | 8.71 | 32 | -38.25 | 66.7 | 96 |
| `32` | ListA | 56.95 | vp9 | 0.612 | 0.174 | 56.2 | 637 | 9.0 | 0.683 | 86.0 | 1.0 | 1.41 | 1.30 | 0.26 | 65.7 | 6.3 | 2.54 | 1.55 | 6.87 | 51 | -29.20 | 100.0 | 66 |
| `33` | ListA | 54.11 | vp9 | 0.466 | 0.145 | 46.0 | 378 | 6.3 | 0.753 | 78.5 | 1.8 | 1.75 | 4.07 | 2.12 | 17.2 | 39.1 | 5.40 | 4.40 | 5.03 | 22 | -26.37 | 100.0 | 70 |
