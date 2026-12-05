# RICK_ARM_ROOT_FACIAL_HAIR_MEASURE

Source: Antigravity T010 (mvp-bridge outbox/20261205-0815_T010_arm-root-facial-hair_R1.md), copied unchanged 2026-12-05; not re-measured by me. Note: Antigravity's first headless run failed (a command was auto-denied); the poller's second run succeeded.

# T010 Result — Arm Root Placement & Angled Facial Hair (`MEASURED`)

Method: Native `1080x1920 @ 30fps` frames and `2x/3x` `flags=neighbor` crops with `5/10/25/50px` `ffmpeg` `drawgrid` under `work/t010_*`. Angles `±3°`, fractions `±0.02`. Sign for Q2/Q3 X offsets: `-` = viewer-left of centre line, `+` = viewer-right.

## 1. Arm Root vs Body Orientation (`20` chars, `15` videos; `33` visible / `7` occluded arms) (`MEASURED`)

Format `near ; far` (or `L ; R` for `front`/`back`). `occ` = far arm hidden behind torso.

| # | Vid @ tc | Body | Head | Arms | Root Location (`near ; far`) | Torso Crossing (`near ; far`) | Action |
|---:|---|---|---|---|---|---|---|
| 1 | `01 @ 4.0s` | `front` | `front` | `L ; R` | `shoulder edge ; shoulder edge` | `off the side ; off the side` | `idle` |
| 2 | `02 @ 0.0s` | `3/4 left` | `3/4 left` | `near ; far` | `chest centre ; shoulder edge` | `draws over torso ; behind torso` | `carry` |
| 3 | `02 @ 16.0s` | `front` | `front` | `L ; R` | `shoulder edge ; shoulder edge` | `off the side ; off the side` | `talk` |
| 4 | `02 @ 49.0s` | `3/4 left` | `3/4 left` | `near ; far` | `mid-torso front ; shoulder edge` | `draws over torso ; off the side` | `walk` |
| 5 | `03 @ 20.0s` | `3/4 right` | `3/4 right` | `near ; far` | `chest centre ; UNKNOWN (occ)` | `draws over torso ; behind torso` | `point` |
| 6 | `04 @ 10.0s` | `3/4 right` | `3/4 right` | `near ; far` | `chest centre ; UNKNOWN (occ)` | `draws over torso ; behind torso` | `talk` |
| 7 | `05 @ 6.0s` | `3/4 right` | `3/4 right` | `near ; far` | `shoulder edge ; UNKNOWN (occ)` | `draws over torso ; behind torso` | `talk` |
| 8 | `05 @ 36.8s` | `3/4 right` | `3/4 right` | `near ; far` | `mid-torso front ; shoulder edge` | `draws over torso ; off the side` | `carry` |
| 9 | `06 @ 45.2s` | `3/4 right` | `3/4 right` | `near ; far` | `chest centre ; UNKNOWN (occ)` | `draws over torso ; behind torso` | `walk` |
| 10 | `07 @ 32.0s` L | `3/4 right` | `3/4 right` | `near ; far` | `shoulder edge ; shoulder edge` | `off the side ; off the side` | `idle` |
| 11 | `07 @ 32.0s` R | `3/4 left` | `3/4 left` | `near ; far` | `shoulder edge ; shoulder edge` | `off the side ; off the side` | `idle` |
| 12 | `09 @ 8.0s` R | `front` | `front` | `L ; R` | `shoulder edge ; shoulder edge` | `off the side ; off the side` | `idle` |
| 13 | `16 @ 14.0s` R | `3/4 left` | `3/4 left` | `near ; far` | `chest centre ; shoulder edge` | `draws over torso ; off the side` | `talk` |
| 14 | `16 @ 28.0s` R | `side` | `side` | `near ; far` | `chest centre ; UNKNOWN (occ)` | `draws over torso ; behind torso` | `carry` |
| 15 | `19 @ 22.0s` L | `3/4 right` | `3/4 right` | `near ; far` | `shoulder edge ; UNKNOWN (occ)` | `draws over torso ; behind torso` | `idle` |
| 16 | `19 @ 32.0s` | `back` | `back` | `L ; R` | `shoulder edge ; shoulder edge` | `off the side ; off the side` | `idle` |
| 17 | `25 @ 12.0s` R | `3/4 left` | `3/4 left` | `near ; far` | `mid-torso front ; shoulder edge` | `draws over torso ; behind torso` | `carry` |
| 18 | `28 @ 30.0s` #2 | `back` | `back` | `L ; R` | `shoulder edge ; shoulder edge` | `off the side ; off the side` | `idle` |
| 19 | `29 @ 15.6s` | `3/4 left` | `3/4 left` | `near ; far` | `neck base ; shoulder edge` | `draws over torso ; behind torso` | `point` |
| 20 | `33 @ 4.0s` | `side` | `side` | `near ; far` | `mid-torso front ; UNKNOWN (occ)` | `draws over torso ; behind torso` | `walk` |

### Counts: Orientation x Root Location (`n = 33` visible arms; `7` occluded far) (`MEASURED`)
| Body Orientation | Shoulder Edge (`near/far`) | Chest Centre | Mid-Torso Front | Neck Base | Hip | Occ (`far`) |
|---|---:|---:|---:|---:|---:|---:|
| `front` (`3` chars) | `6` (`3/3`) | `0` | `0` | `0` | `0` | `0` |
| `back` (`2` chars) | `4` (`2/2`) | `0` | `0` | `0` | `0` | `0` |
| `3/4 left` (`6` chars) | `7` (`1/6`) | `2` (`2/0`) | `2` (`2/0`) | `1` (`1/0`) | `0` | `0` |
| `3/4 right` (`7` chars) | `5` (`3/2`) | `3` (`3/0`) | `1` (`1/0`) | `0` | `0` | `5` |
| `side` (`2` chars) | `0` | `1` (`1/0`) | `1` (`1/0`) | `0` | `0` | `2` |
| **Total (`33` visible)** | **`22`** (`9/13`) | **`6`** | **`4`** | **`1`** | **`0`** | **`7`** |

Rule (`MEASURED`): `front`/`back` (`10/10` arms) and `3/4` `idle` (`5/5` visible arms) pin roots to `shoulder edge`. On `3/4`/`side` active poses (`walk`, `point`, `carry`, active `talk`; `12` chars), the `far` arm stays at `shoulder edge` (`5/5` visible, `7` occluded behind torso) while the `near` arm root shifts onto the torso (`11/12`: `6` chest centre, `4` mid-torso front, `1` neck base on high reach) and `draws over torso` (`12/12`). Exceptions: `05 @ 6.0s` (active `talk` keeps root at `shoulder edge` while forearm crosses torso) and `19 @ 22.0s` (`idle` keeps root at `shoulder edge` with hands clasped over waist).

## 2. Walk / Turn Arm Root Tracking @ `0.2s` over `1.6s` (`MEASURED`)

Cell format: `cR / cL | front` where `cR` = char's right arm (viewer-left in front pose), `cL` = char's left arm (viewer-right in front pose), as fraction of torso width (`TW`) from torso centre line (`-` left, `+` right); `occ` = occluded behind torso; `front` = which arm line is drawn in front of torso.
Clips: `02` (`48.4–50.0s`, prisoner pacing/turning), `06` (`44.8–46.4s`, Gary walking toward), `29` (`15.0–16.6s`, turning `front/3/4-L -> 3/4-L` to reach buttons).

| t (s) | `02 @ 48.4s+` (`TW≈95–105px`) | `06 @ 44.8s+` (`TW≈65–75px`) | `29 @ 15.0s+` (`TW≈175–315px`) |
|---:|---|---|---|
| `0.0` | `-0.48 / +0.48 \| none` (`front`) | `occ / -0.12 \| cL (near)` (`3/4R`) | `-0.47 / +0.47 \| cL (near)` (`3/4L`) |
| `0.2` | `-0.48 / +0.48 \| none` (`front`) | `occ / -0.19 \| cL (near)` (`3/4R`) | `-0.47 / +0.47 \| cL (near)` (`3/4L`) |
| `0.4` | `-0.48 / +0.26 \| cL (near)` (`3/4L`) | `occ / -0.24 \| cL (near)` (`3/4R`) | `-0.48 / +0.19 \| cL (near)` (`3/4L` reach) |
| `0.6` | `-0.48 / +0.08 \| cL (near)` (`3/4L`) | `occ / -0.19 \| cL (near)` (`3/4R`) | `-0.49 / +0.15 \| cL (near)` (`3/4L` reach) |
| `0.8` | `-0.48 / 0.00 \| cL (near)` (`3/4L`) | `occ / -0.14 \| cL (near)` (`3/4R`) | `-0.49 / +0.06 \| cL (near)` (`3/4L` reach) |
| `1.0` | `-0.48 / +0.47 \| none` (`front`) | `occ / -0.14 \| cL (near)` (`3/4R`) | `-0.49 / +0.04 \| cL (near)` (`3/4L` reach) |
| `1.2` | `occ / -0.27 \| cL (near)` (`back`) | `occ / -0.21 \| cL (near)` (`3/4R`) | `-0.49 / +0.03 \| cL (near)` (`3/4L` reach) |
| `1.4` | `-0.48 / +0.48 \| none` (`front`) | `occ / -0.23 \| cL (near)` (`3/4R`) | `-0.49 / +0.02 \| cL (near)` (`3/4L` reach) |
| `1.6` | `-0.48 / +0.48 \| none` (`sit`) | `occ / -0.27 \| cL (near)` (`3/4R`) | `-0.49 / +0.04 \| cL (near)` (`3/4L` reach) |

Takeaway (`MEASURED`): In turns (`02`, `29`), the far arm stays pinned at `±0.47–0.49 TW` while the near arm root slides smoothly across the torso from `±0.47 TW` into `0.00–0.06 TW` (centre line / neck base) and draws in front; in a steady `3/4` walk toward camera (`06`), the near arm root stays locked inside the front torso (`-0.12 to -0.27 TW`) while the far arm remains occluded.

## 3. Facial Hair on Angled Faces (`8` faces, `5` videos) (`MEASURED`)

Offsets from head centre (`HW` = head width, `HH` = head height; `+` right / `-` left; for `07 @ 50.0s` tilted `-83°`, width/height axes rotate with head). `Tilt` = angle from horizontal (`+` CW, `-` CCW). `Gap` = mouth-top to mustache-bottom in `HH`.

| # | Vid @ tc | Pose / Roll | Mouth X (`HW`) | Mustache X (`HW`) | Mouth Tilt | Mustache Tilt | Gap (`HH`) | Notes |
|---:|---|---|---:|---:|---:|---:|---:|---|
| 1 | `04 @ 10.0s` | `3/4R`, `+2°` | `+0.05` | `+0.06` | `+8°` | `+4°` | `0.04` | Captain; `~` smirk under brush |
| 2 | `05 @ 6.0s` | `3/4R`, `0°` | `+0.07` | `+0.08` | `0°` | `0°` | `0.03` | Suit man; hollow arch mustache |
| 3 | `07 @ 32.0s` | `3/4L`, `0°` | `-0.21` (straw) | `-0.18` | `0°` | `0°` | `0.00` (occ) | Cowboy; straw exits mustache notch |
| 4 | `07 @ 48.0s` | `3/4R`, `-7°` | `+0.06` | `+0.04` | `-9°` | `-7°` | `0.03` | Red-vest; visor `-7°` |
| 5 | `07 @ 50.0s` | `3/4R`, `-83°` | `+0.07` | `+0.03` | `-77°` | `-85°` | `0.04` | Red-vest extreme sideways roll |
| 6 | `10 @ 20.0s` | `3/4R`, `+2°` | `+0.10` | `+0.10` | `-1°` | `-1°` | `0.05` | Red-jacket; teeth under brush |
| 7 | `10 @ 38.0s` | `3/4R`, `0°` | `+0.03` | `+0.03` | `0°` | `0°` | `0.00` | Coffin man; teeth touch mustache |
| 8 | `24 @ 26.0s` | `3/4L`, `+5°` | `-0.11` | `-0.08` | `+6°` | `+5°` | `0.02` | Sheriff; eyes `+5°` CW |

Result (`MEASURED`): **The mustache follows the face's angle (`8/8`), not the head centre line.** On turned `3/4` faces, mustache X tracks mouth X (`|ΔX| ≤ 0.04 HW`, shifting up to `-0.18 HW` / `+0.10 HW`); on tilted heads, mustache tilt rotates with the mouth (`-7°` vs `-9°`, `+5°` vs `+6°`, `-85°` vs `-77°`), keeping a fixed `0.00–0.05 HH` gap above mouth-top (`INFERRED` locked in the same face-plane group; corroborated by `25 @ 12.0s` goatee at `-10°` vs mouth `-16°`).
