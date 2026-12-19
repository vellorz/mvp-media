# Part A Comparison: `List A (9)` vs First Run (`01–19` & `21–25`)

**Purpose:** Align `List A` (`20, 26–33`, Oct–Nov 2026) squarely against our baseline cohorts in [`_visual-output\VISUAL_SWEEP_REPORT.md`](file:///c:/Users/artem/OneDrive/Desktop/ModernVistaPrints-Claude-Handoff/rick-reference/_visual-output/VISUAL_SWEEP_REPORT.md), [`_visual-output\TIMINGS_21-25_ADDENDUM.md`](file:///c:/Users/artem/OneDrive/Desktop/ModernVistaPrints-Claude-Handoff/rick-reference/_visual-output/TIMINGS_21-25_ADDENDUM.md), and [`_gemini-output\SYNTHESIS.md`](file:///c:/Users/artem/OneDrive/Desktop/ModernVistaPrints-Claude-Handoff/rick-reference/_gemini-output/SYNTHESIS.md), separating genuine evolutionary shifts in Rick's pipeline from cross-tool measurement method differences.

---

## 1. Measurement Method Alignment Note (Critical)

Before comparing pacing across runs, two tool definitions must stay separated `[MEASURED]`:
1. **`SYNTHESIS.md` (`01–19`) vs `inspect_vid.py` (`motion_4f_1080` across all `33`):** `SYNTHESIS.md` reported `fast_ge_20 = 17.0%`, `speed_p90 = 28.5 px/f`, `speed_med = 4.90 px/f`, `longest_hold = 1.43 s` using an earlier `4f` motion estimator. Using our **single uniform `inspect_vid.py` `motion_4f_1080` pipeline across all 33 `.mp4` files** yields exact apples-to-apples medians: `Early_01_19` (`fast 2.3%`, `p90 12.14`, `spd 2.64`, `hold 1.57 s`) vs `Modern_21_25` (`0.9%`, `12.08`, `2.40`, `1.20 s`) vs `ListA_9` (`1.3%`, `10.10`, `2.24`, `0.90 s`). `TIMINGS_21-25_ADDENDUM.md` already noted that `21–25` measured `1.7%` vs Rule `385`'s `12–25%` expectation!
2. **`ext_metrics.json` Audio Pauses (`pause_count=1` Bug):** `ext_metrics.json` logged `pause_count=1` on `9/9` List A videos (`vo_band_med -58..-60 dB`), whereas direct `250–3500 Hz` FFT probing (`inspect_vid.py --audio`) aligned `01–19` (`med 24`), `21–25` (`med 19`), and `ListA_9` (`med 17` pauses, `-35.61 dB` bed, `22.57 dB` swing) seamlessly `[MEASURED]`.

---

## 2. Three-Era Comparison Table (Uniform `corpus_stats.json` Telemetry + Manual Timeline Audits)

| Metric / Dimension | `Early_01_19` (`N=19` Medians) | `Modern_21_25` (`N=5` Medians) | `ListA_9` (`N=9` Medians) | Key Takeaway (`List A` Position) |
| :--- | :---: | :---: | :---: | :--- |
| **Delivery Codec & GOP** | **`VP9 Profile 0` (`19/19`)**, `0.03 s` All-Intra | **`H.264 High` (`5/5`)**, long-GOP `<=4.6 s` | **`VP9 Profile 0` (`9/9`)**, `0.03 s` All-Intra | **`List A` shares clean `VP9` intra frames with `01–19`** (`4:2:0` red bleed stays half of `21–25`) `[MEASURED]`. |
| **Duration (`s`)** | `63.21 s` | `61.12 s` | **`54.11 s`** (`30.93–68.13 s`) | `List A` runs slightly tighter (~`9 s` shorter than `01–19` median) `[MEASURED]`. |
| **Luma Mean / `p2` Black Floor** | `0.4466` / `0.1035` | `0.3958` / `0.0815` | **`0.4634` / `0.1430`** (`27` `0.0045` vs `32` `0.174`) | Oct explainers lift shadows (`p2 0.143–0.174`), while Nov 22 `#27` drops to `0.0045` cosmic black `[MEASURED]`. |
| **Colorfulness (`HS`) / Warm% / Cool%** | `75.52` | `53.69` | **`56.23`** (`55.7%` warm / `17.6%` cool) | `List A` & `21–25` dial back `01–19`'s hyper-saturated pastels (`75.5 -> 53.7–56.2`) `[MEASURED]`. |
| **Texture `lap_var_1080` / `sobel>60%`** | `823.1` / `9.52%` | `808.1` / **`18.79%`** | **`472.2`** / `10.41%` | **Huge genre/era split:** `List A` explainers favor cleaner graphic/smooth planes (`lap 348–486` except `29` `970`); `21–25` push PBR micro-bump (`sobel 18.79%`) `[MEASURED]`. |
| **`4:2:0` Red Chroma Bleed (`Cr p90`)** | `3.50` | **`7.96`** (up to `23.43`) | **`3.66`** (`0.26–12.91`) | `H.264` long-GOP in `21–25` more than doubles red chroma ringing vs `VP9` All-Intra `[MEASURED]`. |
| **Moving Share (`>=0.54 px/f`)** | `86.5%` | `83.0%` | **`88.3%`** (`68.4–97.1%`) | **`List A` matches or beats `01–19` & `21–25` active camera flow** (`<= 1 s` static holds except `31/33`) `[MEASURED]`. |
| **Fast Move (`>=20 px/f`) / `p90` Speed** | `2.3%` / `12.14` | `0.9%` / `12.08` | `1.3%` / `10.10` | Peak speed spikes occur mainly inside brief `10–30 f` portals (`27` `355.9 px/f`) rather than wide constant whip saturation `[MEASURED]`. |
| **Longest Static Hold (`s`)** | `1.57 s` (`5.93 s` max `#09`) | `1.20 s` (`3.00 s` max `#21`) | **`0.90 s`** (`0.23–4.07 s`) | `List A` holds shorter (`0.90 s` med) unless displaying active split-screen twins (`33` `4.07 s`) `[MEASURED]`. |
| **Hard `1f` Cuts per Video** | **`0–2`** (`6/191 = 3.1%` joins in `SYNTHESIS.md`) | **`7–11`** in `21,23,24,25` (`0` in `22`; `34.3%` joins) | **`0` (`5/9`), `1` (`3/9`), `7` (`#27` Nov 22)** | **Critical chronological discovery:** Oct explainers (`20, 28–33`) follow `01–19`'s pure-dissolve grammar (`0–1` cut), while **Nov 2026 `21, 23–25` AND `27` adopt `5–11` hard `1f` cuts!** `[MEASURED]`. |
| **Subtitle Baseline & Contrast (`WCAG`)** | `71.88%` (`4.15` / `3.89@360`) | `71.67%` (`4.35` / `4.42@360`) | `71.88–73.49%` (`3.93` / `4.40@360`) | Baseline locked invariant (`71.67–73.49% H`); `360 px` WCAG dips `<2.0` on high-key explainers (`28, 29, 31, 32`) `[MEASURED]`. |
| **Tritanopia RGB Shift (`%`)** | **`7.17%`** (`11.87%` max `#13`) | `6.18%` | **`5.14%`** (`3.25–8.71%`) | `List A` runs slightly more Tritan-safe than vivid `01–19` blues/greens `[MEASURED]`. |
| **Audio: Bed Pause dB / Swing / BPM / SFX** | `-35.01` / `22.56` / `104.3` / `83` | `-31.57` / `20.30` / `77.4` / `83` | `-35.61` / `22.57` / `72.7` / `69` | All 3 eras preserve **`20–23 dB` speech-to-bed swing** and dense SFX (`1.2–1.5/s`) `[MEASURED]`. |

---

## 3. Architectural Evolution Across Epochs (`01–19` -> `20, 28–33` -> `21–27`)

1. **Three Clear Aesthetic Signatures (Superseding the 1-Track Evolution View):**
   - **Storybook Inked (`10, 13, 14, 15, 16, 17` + `29` partly):** Dense `2–4 px` set outlines (`lap_1080 666–1783`), warm storybook color scripts, smooth dissolves, `VP9` delivery.
   - **2.5D Science/Concept Explainer (`18, 20, 28, 30, 31, 32, 33`):** Stylized low-noise vector/shader rooms (`lap 348–485`), nested screen/blueprint/X-ray/split-screen infographics (`0–1` hard cut), bright flat interiors (`p2 0.14–0.17`), expressive 2D gag overlays (flush, sweat, pixel game `32`).
   - **Modern PBR Diorama + Kinetic Cut Montage (`21–25, 26, 27`):** Zero-ink high-detail PBR sets (`sobel>60 16–23%`), real-time volumetric cones, puddle/glass speculars & rack-focus (`f/1.8`), **AND the late-Nov multi-cut Act 3 rhythm (`5–11` hard `1f` cuts in `21, 23–25, 27`)** fused with physical/screen portals (`356 px/f` in `27`) `[MEASURED]`.
2. **Consistency of Core Rig & Hook Rules:** Regardless of visual epoch, Rick **never changes four pillars**: (a) `0.0–3.0 s` 3-beat *in media res* hook (`9/9` `List A` + `24/24` first-run = **`33/33`**, `RULE`), (b) centered `#ffffff` bold rounded sans captions locked at `71.67–73.49% H` with `4–6 px` `#000` outer stroke (`33/33`, `RULE`), (c) asymmetric weighted dark outlines on `2D` round-head stick characters (`33/33`, `RULE`), and (d) zero post film grain (`33/33`, `RULE`) `[MEASURED]`.
