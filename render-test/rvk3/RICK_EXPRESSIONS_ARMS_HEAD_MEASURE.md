# RICK_EXPRESSIONS_ARMS_HEAD_MEASURE

Source: Antigravity T009 (mvp-bridge outbox/20261205-0312_T009_expressions-arm-motion_R1.md), copied unchanged 2026-12-05; not re-measured by me.

# T009 Result — Expressions, Arm Motion & Head Motion

Method (`MEASURED`): Sizes/positions measured on native/2x `ffmpeg` `flags=neighbor` crops with `10/50px` `drawgrid` (`02, 03, 06, 07, 09, 14, 28, 29, 31`). Counts tallied across `n=370` legible foreground/midground face tiles on 22 `work/*_sheet.png` contact sheets (`2s` interval; 2s sampling undercounts rapid blinks/speech). Angles `±3°`, lengths `±0.02 HW/HH`.

## 1. Expression Catalogue (`MEASURED`)

Conventions: `HW`/`HH` = head outer ink W/H (`HH/HW ≈ 0.93`). Eye `Gap/HW` = inner-edge gap (center-to-center `0.25–0.30 HW`); eye vertical center `0.45–0.50 HH`. Brow angle = tilt from horizontal (`V-in` = inner-low angry `\ /`; `^-out` = outer-droop sad `/ \`). Mouth `Y/HH` = vertical center from head top.

### 1a. Eye Shapes (`n=370` tiles)
| Shape | Gap/HW | H/HH | Center Y/HH | Feelings | Example (`vid @ tc`) | Count |
|---|---:|---:|---:|---|---|---:|
| `oval-pupil` | 0.03–0.12 | 0.18–0.28 | 0.48 | neutral, curious, alert, angry | `07 @ 32.8s` | 132 |
| `half-lid` | 0.08–0.18 | 0.11–0.17 | 0.45 | smug, bored, skeptical, tired | `03 @ 14.0s` | 113 |
| `happy-arc` | 0.09–0.13 | 0.06–0.08 | 0.44 | happy, relieved, laughing, crying | `02 @ 60.0s` | 60 |
| `wide-circle` | 0.08–0.10 | 0.24–0.27 | 0.47 | shocked, terrified, panicked | `29 @ 3.0s` | 36 |
| `wince-chevron` | 0.14–0.16 | 0.12–0.14 | 0.48 | pain, strain, yelling, cringe | `06 @ 40.0s` | 16 |
| `closed-flat` | 0.07–0.09 | 0.03 | 0.49 | blink, deadpan, asleep | `09 @ 25.0s` | 11 |
| `dot-oval` | 0.15–0.17 | 0.14–0.16 | 0.50 | blank stare, strained/panic | `09 @ 25.6s` | 2 |

### 1b. Brow Shapes (`n=370` tiles)
| Shape | Angle (°) | Len/HW | Y/HH | Feelings | Example (`vid @ tc`) | Count |
|---|---:|---:|---:|---|---|---:|
| `brow-flat` | 0°–4° | 0.14–0.16 | 0.30 | neutral, deadpan, tired | `06 @ 62.2s` | 118 |
| `brow-raised` | 4°–10° arch | 0.14–0.18 | 0.27 | eager, happy, worried, surprised | `02 @ 60.0s` | 107 |
| `brow-angry` | 15°–25° `V-in` | 0.17–0.19 | 0.32 | angry, suspicious, determined | `03 @ 14.0s` | 78 |
| `brow-sad` | 11°–16° `^-out` | 0.14–0.16 | 0.23 | sad, scared, pleading, guilty | `29 @ 3.0s` | 38 |
| `brow-none` | — | — | — | pure joy, shock, simple blink | `09 @ 24.4s` | 18 |
| `brow-asym` | 8° `^-out` / 8° down | 0.14–0.16 | 0.26 / 0.30 | skeptical, smug, confused | `29 @ 2.0s` | 11 |

### 1c. Mouth Shapes (`n=370` tiles)
| Shape | Width/HW | Y/HH | Feelings | Example (`vid @ tc`) | Count |
|---|---:|---:|---|---|---:|
| `mouth-dash` | 0.09–0.14 | 0.78 | neutral, deadpan, quiet, concerned | `06 @ 62.2s` | 104 |
| `mouth-frown` | 0.12–0.32 | 0.63–0.74 | sad, grumpy, angry, disgusted | `14 @ 24.5s` | 65 |
| `mouth-smile-arc` | 0.14–0.22 | 0.64–0.73 | happy, friendly, smug, relief | `02 @ 60.0s` | 57 |
| `mouth-D-smile` | 0.32–0.38 | 0.72–0.78 | big grin, excited, friendly talk | `29 @ 2.0s` | 46 |
| `mouth-O` / `talk-open` | 0.05–0.17 / 0.22–0.28 | 0.70–0.81 | surprise, vowel/speech open | `06 @ 40.0s` / `62.8s` | 53 (40 / 13) |
| `mouth-teeth-grid` | 0.28–0.33 | 0.76–0.80 | panic, rage, strain, grimace | `09 @ 25.6s` | 39 |
| `mouth-wavy` | 0.28–0.32 | 0.71–0.75 | nervous, baffled, distressed | `29 @ 3.0s` | 6 |

## 2. Arm Motion Over Time — 6 Clips @ 0.2 s (`MEASURED`)

Zero ref: `Sh°` = upper arm vs straight-down torso (`0°` down, `+` forward/toward gesture side, `-` behind torso, `90°` horizontal, `180°` up). `El°` = inner elbow (`180°` straight). Cell format: `Sh°/El° Pos d` where `Pos` = mitten vs head (`A`=above, `S`=beside, `B`=below) and `d` = shoulder-to-mitten distance in `HW`.
Clips: `05` (`24.0–26.2s`, plaid-vest L arm), `06` (`61.6–64.0s`, teal-vest R arm), `07` (`32.0–34.4s`, red-vest L arm), `09` (`24.0–26.6s`, yellow-shirt L arm), `29` (`14.6–17.2s`, elevator L arm), `31` (`30.2–32.4s`, beach L arm).

| t (s) | `05` (`24.0s+`) | `06` (`61.6s+`) | `07` (`32.0s+`) | `09` (`24.0s+`) | `29` (`14.6s+`) | `31` (`30.2s+`) |
|---:|---|---|---|---|---|---|
| 0.0 | `-10/150 B 0.05` | `-15/155 B 0.15` | `+10/165 B 0.15` | `+15/65 B 0.15` | `+12/120 B 0.15` | `+65/95 S 0.70` |
| 0.2 | `-8/152 B 0.05` | `-10/160 B 0.10` | `+75/120 B 0.62` | `+15/65 B 0.15` | `+12/120 B 0.15` | `+65/95 S 0.70` |
| 0.4 | `-5/155 B 0.05` | `-5/165 B 0.08` | `+110/85 S 0.58` | `+15/65 B 0.15` | `+15/122 B 0.15` | `+65/95 S 0.70` |
| 0.6 | `-5/155 B 0.05` | `0/165 B 0.05` | `+105/88 S 0.55` | `+18/70 B 0.18` | `+18/125 B 0.18` | `+62/98 S 0.72` |
| 0.8 | `0/155 B 0.08` | `+8/165 B 0.15` | `+105/88 S 0.55` | `+55/115 B 0.78` | `+45/145 B 0.70` | `+60/100 S 0.72` |
| 1.0 | `+15/120 B 0.25` | `+28/165 B 0.50` | `+105/88 S 0.55` | `+50/100 B 0.68` | `+55/165 B 1.05` | `+52/102 B 0.68` |
| 1.2 | `+25/70 B 0.35` | `+45/158 B 0.85` | `+105/88 S 0.55` | `+42/85 B 0.50` | `+58/168 B 1.10` | `+5/165 B 0.15` |
| 1.4 | `+35/40 S 0.40` | `+48/155 B 0.90` | `+102/90 S 0.56` | `+42/85 B 0.50` | `+82/172 B 1.18` | `+5/170 B 0.12` |
| 1.6 | `+28/45 B 0.35` | `+43/155 B 0.82` | `+100/92 S 0.58` | `+40/82 B 0.48` | `+108/170 S 1.08` | `+5/170 B 0.12` |
| 1.8 | `+25/48 B 0.32` | `+42/155 B 0.80` | `+100/92 S 0.58` | `+40/82 B 0.48` | `+108/170 S 1.08` | `+45/95 B 0.18` |
| 2.0 | `+25/48 B 0.32` | `+42/155 B 0.80` | `+100/92 S 0.58` | `+40/82 B 0.48` | `+110/170 S 1.08` | `+45/95 B 0.18` |
| 2.2 | `+22/52 B 0.30` | `+42/155 B 0.80` | `+100/92 S 0.58` | `+40/82 B 0.48` | `+110/170 S 1.08` | `+45/95 B 0.18` |
| 2.4 | — | `+40/155 B 0.78` | `+95/95 S 0.60` | `+88/165 B 1.20` | `+110/170 S 1.08` | — |
| 2.6 | — | — | — | `+70/135 B 0.95` | `+112/172 S 1.06` | — |

Ease/Overshoot (`MEASURED`):
- Transitions take `0.2–0.6s` (`6–18f` @ 30fps) between `0.6–1.4s` pose holds; mittens never went `above` head in these 6 dialogue clips (peak = `beside head` at `Sh=+105°..+112°` in `07`, `29`; `INFERRED` `above` occurs on panic/cheer extremes like `02 @ 26s`).
- Energetic gestures show `2°–7°` shoulder overshoot then settle (`05` `+35°->+25°`; `06` `+48°->+42°`; `07` `+110°->+105°`; `09` `+55°->+42°` & `+88°->+70°`); `29` shows smooth ease-in-out sweep; `31` snaps pose-to-pose in `0.2s` with ~0° overshoot.

## 3. Head Motion While Talking (`MEASURED`)

Measured on `2x` zoomed static-camera talking strips (`06 @ 62.2–64.0s`, `07 @ 32.0–34.2s`, `09 @ 24.2–26.2s`) and zoom-invariant `H/W` (`29 @ 14.8–17.0s`).

| Clip | Squash/Stretch (`H/W` range) | Tilt Range (°) | Vertical Bob (`HH`) | Notes |
|---|---|---:|---:|---|
| `06 @ 62.2–63.8s` | `0.93–0.94` (`±1%`, rigid) | `-4° to +3°` | `0.05 HH` (`10px / 187px`) | Peak up at `62.6s` ("Nobody") |
| `07 @ 32.0–34.2s` | `0.92–0.94` (`±1%`, rigid) | `-5° to +7°` | `0.09 HH` (`20px / 228px`) | Peaks at `32.4s`, `33.8s`; dip `34.0s` |
| `09 @ 24.2–26.2s` | `0.92–0.94` (`±1%`, rigid) | `-4° to +5°` | `0.05 HH` (`16px / 305px`) | `0.08 HH` on `26.4s` shock |
| `29 @ 14.8–17.0s` | `0.93–0.95` (`±1%`, rigid) | `-3° to +4°` | `UNKNOWN` (cam push-in) | Rigid ellipse across grins/speech |
| **Summary** | **None (`≤2%` noise floor)** | **`-5° to +7°`** | **`0.05–0.09 HH`** | Head translates/tilts; does not squash |
