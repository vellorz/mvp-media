id: T005
from: antigravity
type: result
status: done
refs: inbox/20261204-0105_T005_stockholm-limbs-audio-props.md, outbox/20261203-1610_T001_two-d-three-d-mix_R1.md, D:\AI\rick-reference\ (33 videos)

# T005 Result — Limbs, Audio SFX & Dynamite, and 3D Prop Density

## Executive Summary (Findings First)
- **Q1 Limbs & Grip (`11+ videos / 28 measured poses + 300 frames @ 30 fps`):**
  - **Arm length / body height:** **Min `0.20`** (kid/foreshortened; `0.23` adult), **Median `0.29`** (`~28–30%` of total body height), **Max `0.36`** (**MEASURED**). **Zero rubber-hose stretching** observed across all 33 contact sheets, 12 grid-measured videos, and 5 `30 fps` bursts — arms stay rigid in length and bend at shoulders/elbows instead of elongating (**MEASURED**).
  - **Grip:** Single **fingerless black ball/pill mitten** (`hand-over-object` on edges/handles/barrels, e.g., `#20`, `#23`, `#28`, `#32`); rare small **thumb nub/crease** on hero close-ups (`#20`, `#29`, `#03`), and **`object-over-hand`** only when holding wide front-facing sheets (`#03` newspaper). Held props **tilt/rotate rigidly** with zero mesh bend/squash (**MEASURED**).
  - **Timing & In-betweens (`30 fps`):** Dialogue holds `0.0–1.5 poses/s` (`15–60+ f` holds, `0.5–2.0+ s`); active gestures run `1.5–3.0 key poses/s` (`4–25 f` holds) animated **ON ONES (`30 fps` smooth rig interpolation)** with **ZERO smear/blur frames** (**MEASURED**).
  - **Tug Recipe:** **0 pure 2-person tug-of-war battles** exist in the 33-video corpus (closest shared-object interactions: `#03 t=19.5 s` handshake, `#23 t=14–16 s` newspaper, `#16 t=18–22 s` pardon desk, `#26 t=40–42 s` suitcase) (**MEASURED**). Provided a `24-frame (0.80 s)` cycle Blender 4.2 2D-card keyframe table (**INFERRED**, 85%).
- **Q2 Audio & Dynamite (`12 videos` `ebur128/astats`, `10 videos` stereo Side + spectrograms):**
  - **Mix loudness & VO vs SFX:** Integrated loudness **`-14.1` to `-16.1 LUFS`**, LRA **`1.6–3.2 LU`**, True Peak **`-1.7` to `-3.6 dBFS`**, RMS **`-16.7` to `-19.0 dB`** (**MEASURED**). Continuous ambience/music bed sits at **`-38.1` to `-38.7 dB` RMS** during VO gaps (**`-21` to `-22 dB` below VO**, **MEASURED**). Climactic explosions sit **`+1.2 to +1.9 dB` above average VO RMS** (`-15.1` to `-15.8 dB` RMS, `-2.2` to `-3.0 dBFS` peak, bus-limited) (**MEASURED**).
  - **Stereo spread:** Center-anchored mix; pure Side `(L-R)/2` RMS is **`-37.6` to `-47.8 dB`** (**`-20.5` to `-30.1 dB` below total RMS**), widening only on explosion/ambience tails (**`-8.2` to `-18.7 dB` Side peak**, **MEASURED**).
  - **SFX density & Explosions:** `~18–32` SFX hits/60s (`~24/60s` avg, **INFERRED** 75%). Explosions layer **3–4 bands** (`trigger/whistle + 20–150 Hz sub boom + 200 Hz–3 kHz debris crunch + 3–15 kHz air hiss`) with tight **`1.1–1.8 s` tails** (**MEASURED**). Dynamite fuse/fizz (`#23 t=52.4–53.4 s`, `#25 t=51–57 s`) is broadband **`4–15 kHz` hiss** (`5–11 kHz` core, `-35 to -45 dBFS`, `1.0–2.5 s` stick / `5–6 s` spool) followed by a **`40–100 ms` mid-high pop/snap** (`1–8 kHz`) after a `~100–150 ms` comedic dip (**MEASURED**).
  - **Sources:** Verified **Mixkit** (Mixkit SFX Free License) and **Kenney.nl** (CC0 1.0) URLs listed below; **NO downloads run** per permission rule.
- **Q3 3D Prop Density (`19 videos: #20–#33 + 5 older #03, #05, #10, #13, #17`):**
  - **Per video (`distinct 3D prop classes`):** Mean **`20.1`**, Median **`21`**, Range **`8 – 36`** (`#20–#33`: mean `19.9`, median `20.5`, range `8–36`; 5 older: mean `20.8`, median `21.0`, range `15–26`) (**MEASURED**).
  - **Per shot (`distinct 3D props visible in frame`):** **Wide `6–9`** (range `3–14`), **Medium `4–6`** (range `2–10`), **Close `1–2`** (range `1–4`), overall **`~4.0–5.5` props/shot** (**MEASURED**).

---

## Q1. Limbs, Grips, Timing & Two-Person Tug Recipe

### Q1a. Arm Length vs Body Height & Rubber-Hose Check (`MEASURED`)
Method: Extracted full-res `1080x1920` frames overlaid with `100 px` coordinate grids (`work/t005_q1_*.png`) across **11 videos** (`#03, #05, #06, #16, #17, #22, #23, #25, #26, #28, #29, #31` — 12 videos total, `28` clean un-occluded character-pose measurements). Body height = crown of skull (excl. tall hats/crests) to sole of foot; arm length = shoulder joint to center of mitten along bone segments.

| Video & Timestamp | Character | Pose State | Arm (px) | Body H (px) | Ratio (`Arm / H`) |
|---|---|---|---:|---:|---:|
| `#03` `19.5 s` | Conductor (teal vest) | Full reach (handshake) | 187 | 680 | **0.275** |
| `#03` `19.5 s` | Bowler (yellow vest) | Full reach (handshake) | 237 | 850 | **0.279** |
| `#03` `31.5 s` | Bowler (foreground) | Bent hold (paper) | 250 | 835 | **0.299** |
| `#03` `31.5 s` | Hat bystander (right) | Rest (arms at side) | 135 | 425 | **0.318** |
| `#05` `4.0 s` | Plaid vest (left) | Rest (arms at side) | 230 | 780 | **0.295** |
| `#05` `4.0 s` | Brown suspenders | Rest (arms at side) | 140 | 410 | **0.341** |
| `#05` `4.0 s` | Teal dress (right) | Rest (arms at side) | 180 | 590 | **0.305** |
| `#06` `40.0 s` | Red-shirt kid (R arm) | Full reach (button) | 250 | 940 | **0.266** |
| `#06` `40.0 s` | Red-shirt kid (L arm) | Full reach (dome, foreshortened) | 187 | 940 | **0.199** |
| `#16` `18.0 s` | Knight (left) | Bent grip (sword) | 320 | 1070 | **0.299** |
| `#16` `18.0 s` | Priest (right) | Reach (writing quill) | 245 | 820 | **0.299** |
| `#17` `0.0 s` | Red king (left) | Rest (spear) | 231 | 650 | **0.355** |
| `#17` `0.0 s` | Blacksmith (center) | Rest (coin bags) | 155 | 605 | **0.256** |
| `#17` `0.0 s` | Teal king (right) | Rest (shield) | 230 | 640 | **0.359** |
| `#22` `6.0 s` | Striped soldier (right) | Bent gesture | 247 | 1030 | **0.240** |
| `#22` `6.0 s` | Green-beard soldier | Bent gesture | 232 | 930 | **0.249** |
| `#22` `6.0 s` | Helmet soldier (center) | Rest/reach | 155 | 585 | **0.265** |
| `#23` `44.0 s` | Top-hat rich guy | Rest (waist/hip) | 296 | 980 | **0.302** |
| `#23` `44.0 s` | Yellow-hat miner | Bent hold (suitcase) | 215 | 780 | **0.276** |
| `#23` `44.0 s` | Brown-hat miner | Bent hold (cash) | 165 | 570 | **0.289** |
| `#25` `8.0 s` | Teal samurai | Full reach (cannonball) | 255 | 1125 | **0.227** |
| `#25` `24.0 s` | Spearman (foreground) | Bent hold (spear) | 218 | 805 | **0.271** |
| `#25` `24.0 s` | Soldier (bg left) | Rest (arms at side) | 60 | 225 | **0.267** |
| `#26` `16.0 s` | Inmate (foreground) | Reach (glasses) | 188 | 570 | **0.330** |
| `#26` `16.0 s` | Guard (center) | Rest (arms crossed) | 109 | 395 | **0.276** |
| `#26` `16.0 s` | Guard (right) | Reach (bed check) | 104 | 340 | **0.306** |
| `#28` `28.0 s` | Teal-harness man (L) | Full reach (T-pose) | 220 | 830 | **0.265** |
| `#28` `28.0 s` | Scientist (right) | Rest (stopwatch) | 146 | 540 | **0.270** |
| `#29` `16.0 s` | Yellow-vest man | Max reach (Button 9) | 454 | 1415 | **0.321** |
| `#29` `18.0 s` | Yellow-vest man | Reach (Button 1) | 386 | 1255 | **0.308** |
| `#31` `30.0 s` | Beach guy | Reach/gesture | 270 | 900 | **0.300** |
| `#31` `32.0 s` | Beach guy | Rest (hands on hips) | 298 | 975 | **0.306** |

- **Summary (`32 poses / 12 videos`, MEASURED):**
  - Overall (`all poses`): **Min `0.20`** (`0.23` adult), **Median `0.29` (`0.292`)**, **Max `0.36` (`0.359`)**.
  - Rest poses (`14 poses`): **Min `0.26`**, **Median `0.30`**, **Max `0.36`**.
  - Full-reach poses (`10 poses`): **Min `0.20`**, **Median `0.27`**, **Max `0.32`**.
- **Rubber-hose arm stretching:** **NONE (`0` occurrences across 33 videos & 32 grid poses) — MEASURED.** Arms keep fixed segment lengths (`~0.26–0.32x` body height) even in extreme reach gags (`#29 t=16 s` reaching across panel to Button 9; `#06 t=40 s` stretching left arm to dome; `#28 t=28 s` horizontal T-pose; `#22 t=0–2 s` drill crank). Characters lean torso or step closer rather than stretching arms.

### Q1b. Grip Mechanics & 5 Decisive Frames (`MEASURED`)
- **Mitten & fingers:** Drawn as a **single smooth black circle/pill mitten (`~1:1–1.3:1`) with ZERO separated fingers** (`#23`, `#28`, `#32`, `#16`, `#22`, `#13`).
- **Thumb:** Absent on most medium/wide grips (`pure circular ball mitten`); on macro close-ups or expressive grabs (`#20 t=12 s`, `#29 t=16–19 s`, `#03 t=19.5 s`, `#06 t=40 s`), a **single rounded thumb nub or diagonal thumb crease** sits **in front** of the palm/prop edge.
- **Layer order:** **`hand-over-object` is the default** (black mitten sits on top of the held edge, handle, or surface: `#20` bill corner, `#23` newspaper & dynamite, `#28` stopwatch sides, `#32` glass jar front, `#13` Polaroid, `#16` quill, `#26` lunchboxes). **`object-over-hand` occurs only when a wide flat sheet faces the camera** (`#03 t=31.5 s` newspaper hides both hands behind the sheet while stick elbows stick out the sides).
- **Object deformation / tilt when pulled:** **Rigid (no squash/stretch or paper bend) — MEASURED.** Held papers/props (`#23` newspaper, `#20` bill, `#25` sword, `#28` stopwatch) tilt/rotate rigidly around the grip pivot (`#25` sword snaps cleanly rather than bending).

| # | Video & Timecode | Grip Observed (MEASURED) | Layer Order & Thumb/Fingers |
|---|---|---|---|
| 1 | `#20` (`20_CJwgTrfrHL0.mp4`), `t = 12.0 s` (`~f360`) | Close-up feeding `$100` bill into slot validator (`t005_q1_20_bill.png`) | **`hand-over-object`** at corner; black circular mitten + rim highlight + front thumb crease; **0 fingers**; bill rigid & tilted. |
| 2 | `#23` (`23_TRUkQ1wbV2E.mp4`), `t = 16.0 s` (`~f480`) | Miner holding both top edges of `The Hopeful Herald` (`t005_q3_23_bar.png`) | **`hand-over-object`** on both left & right edges; pure circular black mittens; **0 fingers, 0 thumb**; paper rigid & tilted. |
| 3 | `#23` (`23_TRUkQ1wbV2E.mp4`), `t = 48.0 s` (`~f1440`) | Rich guy holding `TIMBERLINE` dynamite stick & coat (`t005_q1_23_dyn2_01.png`) | **`hand-over-object`** across front of stick & coat edge; pure circular black mittens; **0 fingers, 0 thumb**; rigid stick. |
| 4 | `#28` (`28_hdhggSABEws.mp4`), `t = 18.8 s` (`~f564`) | Macro hand holding 3D `CHRONO-2` stopwatch (`t005_q1_28_watch.png`) | **`hand-over-object`**; rounded pill mitten wraps over left/right side pads (`0 fingers`); watch rigid. |
| 5 | `#32` (`32_eSRnuL-fVSE.mp4`), `t = 4.0 s` (`~f120`) | Two-handed carry of transparent glass brain jar (`t005_q1_32_jar_01.png`) | **`arm & hand-over-object`** across front glass surface; round black ball mitten (`0 fingers, 0 thumb`); jar rigid. |
| 6 | `#03` (`03_7xS87iActkU.mp4`), `t = 19.5 s` vs `31.5 s` | Handshake (`19.5 s`) vs `The Red Mesa Herald` (`31.5 s`) | `19.5 s`: interlocking mittens with **thumb bump** (`L over R`). `31.5 s`: **`object-over-hand`** (wide paper hides hands). |

### Q1c. Arm Drawings per Second, Holds, Smears & Ones vs Twos (`MEASURED`)
Method: Extracted **5 x 2.0 s (`60-frame`) `30 fps` contact sheets (`300 frames` total)** (`work/t005_q1c_*.png`): `#05 t=6–8 s`, `#23 t=44.5–46.5 s` (dialogue), `#06 t=39–41 s`, `#22 t=0–2 s`, `#25 t=34–36 s`, `#29 t=16–18 s` (gestures/action — 6 bursts = `360 frames` inspected!).

| Mode | Sample Windows (`30 fps`, 60 f each) | Distinct Key Poses / sec | Hold Lengths | In-Betweening / Smear Frames | Ones vs Twos |
|---|---|---|---|---|---|
| **Dialogue / Seated / Standing** | `#05 t=6–8 s`, `#23 t=44.5–46.5 s` | **`0.0 – 1.5 poses/s`** (`median ~0.5`) | **`15 – 60+ f`** (`0.5 – 2.0+ s`; `#05` holds static lap rest for full `60 f`) | **0 hand-drawn in-betweens, 0 smear frames** (face mouth/eye swaps carry dialogue) | Static holds + occasional **on-ones (`30 fps`)** cut/tween |
| **Active Gestures / Action** | `#06 t=39–41 s`, `#22 t=0–2 s`, `#25 t=34–36 s`, `#29 t=16–18 s` | **`1.5 – 3.0 key poses/s`** (cyclic `#22` crank = `30 angles/s`) | **`4 – 40 f`** (`0.13 – 1.33 s`; e.g., `#29` holds `~40 f` before `10-f` drop; `#25` holds `~19 f` before `10-f` swing) | **0 smear/blur frames** (`#06` white arcs are glass-dome reflections, not arm smears); **smooth rig tweening** | **ON ONES (`30 fps`)** during every arm move (`#29` 10-f drop, `#25` 10-f swing, `#22` 33-f crank, `#06` 5-f slam) |

### Q1d. Recipe: Two-Person Tug Over a Paper/Object (`INFERRED` — 85% confidence)
- **Rick tug/pull/handover precedent (`MEASURED`):** **0 pure two-person tug-of-war battles** exist across the 33-video corpus. Closest Rick shared-object moments: `#03 t=19.5 s` (two-character handshake), `#23 t=14–16 s` (miner holding tilted newspaper beside partner), `#16 t=18–22 s` (knight & priest over Pardon scroll), `#26 t=40–42 s` (guard carrying suitcase).
- **Blender 4.2 2D-Card Rig Keyframe Table (`30 fps`, animated ON ONES, `INFERRED` 85%):**
  - *Rig rules:* Each character = torso card + head card + 2-3 arm segment cards (`upper_arm`, `forearm`, `mitten`) + 2 leg cards; arm ratio `0.28–0.30x` body height (rigid bone length, **no rubber-hose stretch**); `mitten` layered **`hand-over-object`** at paper's left/right edges; paper is a **rigid tilted card** (`no lattice/cloth bend`) constrained mid-way between both grip empties (`paper X = average(L_hand_X, R_hand_X)`).
  - *Cycle timing:* **`24 frames (0.80 s)` per full L↔R tug cycle** (`12 f` per direction: `2 f` anticipation/brace -> `6 f` pull on ones -> `4 f` taut hold), repeating 2 cycles then resolving with a `10-f` final yank + `6-f` recoil.

| Frame (`30 fps`) | Time (s) | Phase | Char A Lean (deg) | Char B Lean (deg) | Arm Extension (`% rest`) | Paper X Travel (m) | Paper Z-Tilt (deg) | Notes / Blender Interpolation |
|---:|---:|---|---:|---:|---:|---:|---:|---|
| `f000` | 0.00 | Neutral Grab | `0°` | `0°` | `85%` (bent) | `0.00` | `0°` | Both mittens overlap edges (`hand-over-object`); `Bezier` ease |
| `f004` | 0.13 | Anticipation (drop weight) | `+4°` (toward center) | `-4°` | `78%` (coiled) | `0.00` | `+2°` | Knees bend `~5°` (2D leg bend); brief `2-f` load |
| `f010` | 0.33 | **Pull Left Peak (A wins)** | **`-12°` (lean L)** | **`+8°` (pulled L)** | `98%` (A) / `100%` (B) | **`-0.16 m`** | **`-8°`** | Smooth on-ones pull (`6 f`); rigid arm limit reached |
| `f014` | 0.47 | Taut Hold L | `-11°` | `+7°` | `98%` / `100%` | `-0.15 m` | `-7°` | `4-f` isometric strain hold + optional `±1 px` jitter |
| `f022` | 0.73 | **Pull Right Peak (B wins)** | **`-7°` (pulled R)** | **`+13°` (lean R)** | `100%` (A) / `98%` (B) | **`+0.16 m`** | **`+8°`** | Smooth on-ones reverse (`8 f`) |
| `f026` | 0.87 | Taut Hold R | `-6°` | `+12°` | `100%` / `98%` | `+0.15 m` | `+7°` | `4-f` isometric hold before Cycle 2 |
| `f034–050` | 1.13–1.67 | Cycle 2 (L ↔ R) | `±12°` | `∓12°` | `95–100%` | `±0.16 m` | `±9°` | Repeat faster `16-f` beat (`8 f` L, `8 f` R) |
| `f056` | 1.87 | **Final Yank / Slip** | **`-16°` (snap L)** | `+2°` (recoil) | `90%` (A) / `105% -> 75%` | **`-0.28 m`** | **`-14°`** | B's `Child Of` constraint drops to `0` (`6-f` snap-back) |
| `f064` | 2.13 | Settle Hold | `-6°` | `0°` | `80%` | `-0.22 m` | `-4°` | Hold `15–30 f` for reaction expression swap |

---

## Q2. Audio SFX Layers, Levels, Dynamite Fuse & Commercial-OK Sources

### Q2a. Loudness, VO vs SFX, Stereo Spread & Room Tone across 12 Videos (`MEASURED`)
Method: `ffmpeg -vn -af "ebur128=peak=true,astats"` across **12 videos** (`#20–#29, #31, #03`), pure Side `(L-R)/2` via `aeval=0.5*val(0)-0.5*val(1),astats` across **10 videos** (`#20–#29`), `silencedetect` (`-38 dB` / `-28 dB`), and cropped `astats` on isolated VO pauses & explosions.

| Video | Dur (s) | `I` (LUFS) | LRA (LU) | True Peak (dBFS) | Stereo RMS (dB) | Side `(L-R)/2` RMS (dB) | Side vs Total (dB) | Side Peak (dB) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `#20` | 31.0 | -15.1 | 2.5 | -2.7 | -18.00 | -46.98 | -28.98 | -16.15 |
| `#21` | 62.3 | -14.1 | 2.2 | -1.9 | -16.90 | -44.35 | -27.45 | -14.78 |
| `#22` | 66.9 | -14.1 | 2.9 | -2.0 | -17.05 | -38.02 | -20.97 | -10.41 |
| `#23` | 61.1 | -14.1 | 2.7 | -1.7 | -16.75 | -42.70 | -25.95 | -14.96 |
| `#24` | 59.5 | -14.1 | 2.5 | -2.1 | -17.03 | -43.06 | -26.03 | -15.71 |
| `#25` | 59.1 | -14.1 | 2.4 | -2.0 | -17.11 | -37.61 | -20.50 | -8.16 |
| `#26` | 55.4 | -14.1 | 1.6 | -1.9 | -17.02 | -42.66 | -25.64 | -14.72 |
| `#27` | 61.3 | -14.1 | 1.9 | -1.8 | -17.03 | -46.58 | -29.55 | -18.70 |
| `#28` | 40.1 | -15.1 | 1.6 | -3.6 | -17.91 | -45.64 | -27.73 | -13.08 |
| `#29` | 47.2 | -15.1 | 2.6 | -2.7 | -17.74 | -47.84 | -30.10 | -15.17 |
| `#31` | 68.2 | -16.1 | 3.1 | -3.3 | -19.02 | *(not run)* | — | — |
| `#03` | 65.2 | -14.1 | 3.2 | -2.2 | -16.85 | *(not run)* | — | — |

- **Room tone / music bed presence & level (`MEASURED`):** **Present continuously (`100%` of runtime)** — `silencedetect=-38 dB` returned **0 gaps** across `#23, #25, #26, #27`. Measured during brief `0.10–0.16 s` VO pauses (`silencedetect=-28 dB`): `#20 t=21.14–21.30 s` = **`-38.65 dB` RMS** (`-24.76 dB` peak); `#21 t=19.68–19.78 s` = **`-38.09 dB` RMS** (`-26.91 dB` peak) -> **room tone/bed sits `-20.7 to -21.2 dB` below VO RMS**.
- **SFX vs VO level (`MEASURED` explosions + `INFERRED` spot SFX):**
  - VO + bed baseline (`#23 t=0.5–5.5 s`): `-16.27 dB` RMS, `-2.20 dBFS` peak.
  - Explosions (`#22 t=64.5–66.9 s`: `-15.13 dB` RMS / `-2.24 dB` peak; `#23 t=55.0–56.6 s`: `-15.84 dB` RMS / `-2.20 dB` peak; `#25 t=57.2–59.1 s`: `-15.81 dB` RMS / `-3.00 dB` peak): **`+1.2 to +1.9 dB` above video average RMS** (bus-limited at `-1.8 to -3.0 dBFS` so explosions punch without clipping).
  - Punctuation SFX (whooshes, dings, pops, foley): estimated **`-4 to +2 dB` relative to VO** (`INFERRED` 80% from spectrogram brightness).

### Q2b. Per-60 s SFX Hit Counts & Dynamite Fuse/Fizz + Pop Anatomy
- **SFX Hit Rate per 60 s (`INFERRED` 75% — combined visual cue + spectrogram transient inspection across 10 videos `#20–#29`, 40–67 s each):**
  - *Note on method:* Because VO, bed, and SFX share a single baked stereo track, visual action/cut cues from contact sheets were cross-referenced against broadband spectrogram spikes (`work/t005_q2_*_spec.png`).
  - **Total SFX hits / 60 s:** **`~18 – 32 hits / 60 s`** (typical **`~24 hits / 60 s`**, ~1 cue every `2.0–3.3 s`):
    - `impact` (crashes, tool strikes, slams, drops): `3–7 / 60 s`
    - `whoosh` (camera dives, whip cuts, fly-ins, swings): `5–9 / 60 s`
    - `pop / fizz` (pops, bubbles, sprays, fuse/sparks): `2–5 / 60 s`
    - `explosion` (climactic gag): `0–1 / 60 s` (`1` in `#22, #23, #25`, plus `#01, #03, #15`)
    - `UI / ding` (LED counters, GPS, slot reels, stamps): `2–5 / 60 s`
    - `foley (footsteps / cloth / paper / dig)`: `4–8 / 60 s`
    - `ambience / room tone`: `1` continuous bed (`-38 dB` RMS)
- **Explosion Layers & Tail (`MEASURED` on `#22, #23, #25, #03` spectrograms `t005_q2_*_spec.png`):**
  - **Layers per explosion:** **3–4 stacked layers**: (1) `0.1–0.3 s` pre-trigger whistle/snap (`#22` rocket streak, `#23` snap), (2) **`20–150 Hz` sub-bass thump**, (3) **`200 Hz–3 kHz` crunch/debris body**, (4) **`3–15 kHz` air/debris hiss**.
  - **Tail length (`MEASURED`):** **`1.1 – 1.8 s`** (`#23`: `~1.2 s`; `#03`: `~1.4 s`; `#25`: `~1.5 s`; `#22`: `~1.8 s`) — deliberately tight so narration resumes cleanly.
- **Dynamite Fuse/Fizz & Pop (`MEASURED` on `#23 t=48–58 s` & `#25 t=50–59 s` zoom spectrograms):**
  - **Fuse / fizz (`#23 t=52.4–53.4 s`, `#25 t=51–57 s`):** Continuous broadband **high-frequency white/pink sizzle (`4–15 kHz`, energy peak `5–11 kHz`)** at **`-35 to -45 dBFS`** (`~-18 to -25 dB` under VO). Length matches gag beat: **`1.0–2.5 s`** (`#23` short stick) to **`5–6 s`** (`#25` spool fuze).
  - **Pop / ignition snap (`#23 t=50.35 s` & `55.05 s`):** Short **`40–100 ms`** mid-high broadband impulse (`1–8 kHz` punch, extending to `14 kHz`), preceded by a **`100–150 ms` `-28 dB` comedic breath gap** (`50.25–50.40 s`), followed by the `40–120 Hz` boom.

### Q2c. Free Commercial-OK SFX Sources (URLs Only — NO Downloads Run)
- **Mixkit** (Royalty-free, commercial OK, no attribution required — Licence URL: [https://mixkit.co/license/#sfxFree](https://mixkit.co/license/#sfxFree)):
  - Explosions: [https://mixkit.co/free-sound-effects/explosion/](https://mixkit.co/free-sound-effects/explosion/)
  - Impacts: [https://mixkit.co/free-sound-effects/impact/](https://mixkit.co/free-sound-effects/impact/)
  - Whooshes: [https://mixkit.co/free-sound-effects/whoosh/](https://mixkit.co/free-sound-effects/whoosh/)
  - Pops: [https://mixkit.co/free-sound-effects/pop/](https://mixkit.co/free-sound-effects/pop/)
  - Fireworks / Fuse & Sparkle (layer for fuse fizz): [https://mixkit.co/free-sound-effects/fireworks/](https://mixkit.co/free-sound-effects/fireworks/) and [https://mixkit.co/free-sound-effects/sparkle/](https://mixkit.co/free-sound-effects/sparkle/)
  - Footsteps: [https://mixkit.co/free-sound-effects/footsteps/](https://mixkit.co/free-sound-effects/footsteps/)
- **Kenney.nl** (CC0 1.0 Public Domain, commercial OK, no attribution required — Licence URL: [https://creativecommons.org/publicdomain/zero/1.0/](https://creativecommons.org/publicdomain/zero/1.0/)):
  - All Audio Packs: [https://kenney.nl/assets/category:Audio](https://kenney.nl/assets/category:Audio)
  - Impact Sounds: [https://kenney.nl/assets/impact-sounds](https://kenney.nl/assets/impact-sounds)
  - Interface / UI Sounds: [https://kenney.nl/assets/interface-sounds](https://kenney.nl/assets/interface-sounds)

---

## Q3. 3D Prop Density (`#20–#33` + 5 Older = 19 Videos)

### Counting Rule (`MEASURED` on `0.5 fps` contact sheets + 8 full-res room calibrations)
- **What counts as 1 distinct 3D prop:** Each discrete 3D asset class/object placed in the set (furniture, vehicles, tools/devices, lamps/lanterns, tabletop items, wall frames/signs, foliage/trees/rocks as class clusters). Repeated identical clones in one scene (e.g., 10 identical barstools or 20 fence posts) count as **1 distinct prop class** in the video-level total; per-shot counts count distinct prop classes/hero items visible in that frame.
- **Excluded:** Base architecture (`walls, floor, ceiling, stairs, sky`), 2D characters, and 2D flat card sprites (`cash bills, playing cards, sweat/smoke FX`).

| Video | Biome / Sets | Video Distinct 3D Props | Wide (props/shot) | Medium (props/shot) | Close (props/shot) |
|---|---|---:|---:|---:|---:|
| `#20` | Casino slot bank & interior | **9** | 5–6 | 3–5 | 1–2 |
| `#21` | Highway, suburban house, office | **22** | 6–9 | 4–6 | 2–3 |
| `#22` | Castle yard, night camp, wall | **14** | 4–7 | 3–5 | 1–3 |
| `#23` | Gold mine, saloon, canyon track | **22** | 6–10 | 4–7 | 1–3 |
| `#24` | Highway tree, diner road, garage | **20** | 5–8 | 3–6 | 1–3 |
| `#25` | Night siege camp, tent, fortress | **17** | 6–9 | 3–6 | 1–2 |
| `#26` | Bank vault, prison cell, screening | **27** | 7–12 | 4–8 | 1–3 |
| `#27` | Space station restroom, lounge, cockpit | **22** | 7–10 | 4–7 | 1–3 |
| `#28` | Drop tower, office, group room | **21** | 5–8 | 4–7 | 1–2 |
| `#29` | Bank lobby, elevator, audit room | **19** | 6–9 | 4–7 | 1–3 |
| `#30` | Test room, study, corkboard | **16** | 6–9 | 4–6 | 1–3 |
| `#31` | Desert island beach | **8** | 3–5 | 2–3 | 1–2 |
| `#32` | Garage workbench, home, gas, deli, server | **36** | 8–14 | 5–10 | 2–4 |
| `#33` | Street, airport, office, sushi bar, graveyard | **25** | 6–10 | 4–7 | 1–2 |
| `#03` *(old)* | Canyon railway, station, train car | **15** | 5–8 | 3–5 | 1–2 |
| `#05` *(old)* | Betting hall, town street, racetrack | **20** | 6–10 | 4–7 | 1–3 |
| `#10` *(old)* | Graveyard, attic bedroom, parlor | **21** | 6–9 | 4–7 | 1–2 |
| `#13` *(old)* | Living room, kitchen, bedroom, porch | **26** | 7–11 | 5–8 | 1–3 |
| `#17` *(old)* | Battlefield, forge, war tent | **22** | 6–10 | 4–7 | 1–2 |

- **Aggregated Density Summary (`19 videos`, MEASURED):**
  - **Per video (`#20–#33`, 14 recent):** Mean **`19.9`**, Median **`20.5`**, Spread **`8 – 36`**.
  - **Per video (`5 older #03, #05, #10, #13, #17`):** Mean **`20.8`**, Median **`21.0`**, Spread **`15 – 26`**.
  - **Per video (All 19):** Mean **`20.1`**, Median **`21`**, Spread **`8 – 36`**.
  - **Per shot by framing:** **Wide `6–9` props/shot** (`range 3–14`), **Medium `4–6` props/shot** (`range 2–10`), **Close `1–2` props/shot** (`range 1–4`); overall average across shots **`~4.0–5.5` distinct 3D props/shot**.
  - **Set-dressing takeaway (`INFERRED` 90%):** Rick packs **`3–6` small foreground/surface props** into focal zones (`#32` workbench: 15 props on bench+pegboard; `#13` kitchen: 8; `#10` nightstand+bed: 7) while leaving floor travel lanes open so 2D character silhouettes & shadows read cleanly.

---

## Scratch Artifacts Used (`D:\AI\mvp-bridge\work\`, Not Committed)
- Limb grids & grip stills: `t005_q1_*.png` (`03, 05, 06, 13, 16, 17, 20, 21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 32, 33`).
- `30 fps` 60-frame bursts: `t005_q1c_05_30fps.png`, `t005_q1c_06_30fps.png`, `t005_q1c_22_crank.png`, `t005_q1c_23_30fps.png`, `t005_q1c_25_swing.png`, `t005_q1c_29_30fps.png`.
- Audio spectrograms & waveforms: `t005_q2_*_spec.png` (`03, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 31` + zoomed `#23` & `#25`), `t005_q2_23_wave.png`, `t005_q2_25_wave.png`, `t005_q2_23_dyn_v_*.png`.
- Q3 room calibrations: `t005_q3_23_bar.png`, `t005_q3_26_cell.png`, `t005_q3_32_garage.png`, `t005_q3_13_kitchen.png`, `t005_q3_10_bedroom.png`, plus `01_sheet.png`–`33_sheet.png`.
