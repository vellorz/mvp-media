# BLENDER 2D-CARD-ON-3D LIMB IMPLEMENTATION RECIPES (`LM20` + `LM24`)

> **Hardware/Rig Context:** Tailored directly for MVP's Blender cutout character architecture (`flat head/torso/leg/arm cards on pivots, SIMPLE_DEFORM BEND modifiers, pivot scale stretch, Y-depth card layering per Rules 354b/367a/438/440, 30 fps render`). Distilled from **`99` per-video rebuild recipes (`3 x 33`)** across `#01–#33`.

---

## 1. Core Rig Upgrade Architecture (Closing `Rule 438(e)` Gap)

### 1.1 Card Layer Depth Stack (`Rule 354b` Safe Zero-Clip Order)
Keep strict `+Y` toward camera offset separation (`>=1.5 mm` between cards, `visible_shadow = False` on alpha cards, `Proxy_Shadow_Mesh` convex silhouette for sun shadows per `Rule 410/429`):
- `Leg_L`: `Y = +0.0 mm` | `Leg_R`: `Y = -1.5 mm` | `Torso_Card`: `Y = -3.0 mm`
- `Arm_Back (resting/far)`: `Y = -4.5 mm` | `Arm_Front (gesturing)`: `Y = -7.5 mm`
- `Held_Prop`: `Y = -9.0 mm` (for in-front hold) OR sandwiched at `-6.0 mm` behind front mitten when gripped!
- `Head_Base`: `Y = -11.0 mm` | `Eyes / Brows / Mouth / Sweat FX`: `Y = -12.5 mm` | `FRONT_POSE_ARM` (chin/clap): `Y = -15.0 mm`

### 1.2 Continuous Noodle Limb Setup (`SIMPLE_DEFORM BEND` + Pivot Stretch)
Replace static straight bone planks (`Rule 253` fault) with high-subdivision slender sleeve cards (`width = 13.5 px @ 1080` = `~6.5% H` per `Rule 438a`, vertical subdivisions `>= 16` loops):
1. **Origin & Pivot:** Set card origin at **Shoulder_Socket** (`Torso` side outline `-0.02 m` inside shoulder circle). Never expose rectangular corner cuts (`add half-circle rounded cap at socket & mitten tip`).
2. **`SIMPLE_DEFORM` Stack (`BEND` Axis = `Y` or `X` facing camera):**
   - Link `Angle` to custom Rig Bone/Property `bend_deg` (`-65°` inward curl to `+65°` outward flare; neutral rest `>= ±12°` so **`sagitta >= 6%` of arm length ALWAYS holds**, never `0°` straight stick!).
   - For subtle **S-curves (`#17, #19, #28`)**, stack a second `SIMPLE_DEFORM (BEND)` constrained to lower vertex group (`Elbow_to_Wrist` weight gradient) driven at `+1..+3 f` delayed offset (`distal forearm lag!`).
3. **Dynamic Length Scale (`Scale Z` on Arm Root):** Animate `0.95 -> 1.15` along fast swing apexes (`#17 f1164–66`, `#15`, `#22`), clamping back to `1.00` on holds (`Rule 430` comic gag overrides up to `1.8x` allowed on falls/shocks `#28`).

---

## 2. Ten Reusable Production Recipes (`LM20` Library)

| Recipe | Purpose & Target Mechanics | Exact Blender Node / F-Curve / Keyframe Recipe (`30 fps`) | Reference Clips |
|---|---|---|---|
| **BL-01 Always-Moving Noise Stack (`Sublayer 1`)** | Prevents dead mannequin holds; sustains `100% >1 px/f` (`1.5–3.0 px/f`) smoothly across idle/dialogue | Add **`NOISE` Graph Editor Modifier** (`Blend Type = ADD`) on: `Torso.rot_y` (`Scale=22, Strength=0.022 rad`), `Head.loc_z` (`Scale=16, Strength=0.008 m`), `Idle_Arm.rot_z` (`Scale=18, Strength=0.04 rad`), `Idle_Arm.bend` (`Scale=14, Strength=8°`), **phase-offset `Phase` seed per character** so crowds never lockstep! | `#01–#33` (`174/185` ROIs) |
| **BL-02 Motivated Deadpan Freeze Gate (`LM1-EXC`)** | Switches Sublayer-1 drift cleanly OFF during `"nobody moved"` / shock paralysis jokes | Animate `Influence` slider of ALL `NOISE` modifiers (`1.0 -> 0.0` across `2 f` ease-out into freeze span e.g. `14–22 f`, then `0.0 -> 1.0` across `3 f` ease-in upon exit). | `#01, #07, #17, #21, #33` |
| **BL-03 Co-Articulated Speech Gesture Spline** | Smooth `3–5 f` Bezier arm arc melting phrase-to-phrase without dropping to rest | Key `Arm_Root.rot_z` & `bend_deg` as `BEZIER (Ease-Out)` `3–5 f` spans triggered `-1..+2 f` of stressed word; drive lower `Forearm_Bend` curve duplicated shifted **`+2 f`** right on timeline for automatic distal wave lag! | `#04, #12, #17, #19, #29` |
| **BL-04 `2–3 f` Trailing Motion Smear Swap** | Captures Rick's high-velocity mallet/arm/bonk smears (`Rule 438(b)`) | On angular velocity `> 20°/f` (`2–3 f` apex), swap `Arm_Card` visibility OFF (`0 f` pop) and enable `Smear_Wedge_Sprite` (`3-blade translucent crescent + 2 px border`) aligned cleanly along velocity chord for `2–3 f`, snapping back on impact. | `#01, #06, #13, #16, #22` |
| **BL-05 Blink Mood-Bridge (`2–4 f`)** | Smoothly transforms shock/anger/smug faces without jarring mid-frame eye pops | Key `Eye_Texture = "Closed_Blink"` for `2–3 f` (`4 f` for slow suspicion squint); execute underlying `Eyes_Mood` + `Head_Tilt` swap on frame `2` (mid-blink closed), opening cleanly into target face on frame `3/4`. | `#15 f088, #17 f079, #19 f679` |
| **BL-06 Graded Stepped `180°` Head Turn (`3–5 f`)** | Smooth turnaround without ugly flat horizontal mirror squash | Sequence plane UV/Texture switches `1 f` per angle: `Back` -> `Back_3Q` -> `Edge_White_Peek` -> `Front_3Q` -> `Front` (`4 f` total e.g. `#19 f1085–89`), rotating `Torso` `0° -> ±8°` into turn direction (`0 f` lag!). | `#19 f1085–89, #13 f1512–14` |
| **BL-07 Baton-Relay Two-Actor Prop Handoff** | Prevents arm/card collision on counter swaps (`Rules 372, 440, 441`) | Use Blender `Child Of` constraint with animated `Influence` keys on `Prop_Card`: `Actor_A` slides `Prop` onto counter & pulls arm back (`4 f`), insert **`>= 2 f` hand clearance gap**, slide `Actor_B` arm outward gripping `Prop` (`Child Of B = 1.0`). | `#19 f1245–95, #17 f0080–85` |
| **BL-08 Pendulum Autonomous Prop Arm** | Gives idle listeners expressive continuous silhouette (`coin pouch`, `candle`, `fan`) | Clamp shoulder rotation at fixed comfortable angle while looping small `Sine` F-curve (`amp ±6–14°`, `period 18–26 f`) + `Damped_Prop` (`+2 f` phase lag) on wrist child empty (`#17` bag sway, `#16` paper fan, `#12` phone). | `#16 f855, #17 f1307–49` |
| **BL-09 `2 f` Landing Knee-Absorb & Hip Counter-Sway** | Eliminates stiff standing-stick plank jumps/dialogue (`LM14`) | Parent `Torso_Root` above planted `Feet_Anchor`; on drops/beats key `Torso.loc_z` dip `-0.025 m` over `2 f` while increasing `Leg_L / Leg_R` `SIMPLE_DEFORM BEND` symmetrically (`+18°` outward bow knee flex) and rebounding `3 f` to neutral. | `#15 f0305, #18, #28, #31` |
| **BL-10 `5 f` Mood Hue / Blush Ramp & Sweats** | Scripted anger/embarrassment/nervousness gags (`Rule 430` compliant) | Mix `Principled` face card shader with crimson/sage color via animated factor `0.0 -> 1.0` over `5 f` (`#16 f1005–10`, `#31` 5-step blush); emit inked cyan teardrop sprites downward (`-Y` local head coord) `+2 f` after shock widen (`#17 f0059–61`). | `#16, #17, #28, #31` |

---

## 3. Automated Pre-Render Motion & Temporal QA Suite (`LM24` Spec — `limbcheck_v2.py`)

Extend existing static `rigcheck` (`Rules 354b, 367a, 440`) with these **5 automated pre-render temporal checks** run directly on baked `30 fps` scene/preview frames before full 2K render:

1. **`ACTIVE_MOTION_FLOOR` (`[RULE]`):** For every ROI around visible foreground characters not flagged `MOTIVATED_FREEZE`, assert **`>= 95.0%` consecutive frame pairs satisfy `p95(pixel_delta) > 1.0 px @1080`**, with **`longest_frozen_streak <= 3 frames`**.
2. **`NOODLE_SAGITTA_GUARD` (`[RULE]`):** Assert every active & resting `Arm_Card` `SIMPLE_DEFORM` bend satisfies `|bend_deg| >= 10°` (`sagitta >= 6%` chord length, zero `0°` straight planks).
3. **`ANTI_TWINNING_ASYMMETRY` (`[GUIDANCE]`):** Compare `|Arm_L.rot_z + Arm_R.rot_z|` and `Arm_L_zone != Arm_R_zone`; flag scenes where both idle/talk arms mirror symmetrically `> 15 consecutive frames` outside flagged `SYMMETRY_GAG` shots (`panic/cheer`).
4. **`DISTAL_LAG_AUDIT` (`[GUIDANCE]`):** On fast arm sweeps (`> 15°` in `<= 5 f`), verify distal `Forearm_Bend` / `Prop_Rot` velocity peak lags shoulder onset by **`+1 to +3 f`** (`never identical flat plank rotation`).
5. **`HANDOFF_CLEARANCE_AND_BLINKS` (`[RULE]`):** Assert zero overlapping simultaneous hand bboxes (`gap >= 2 f`) on shared counter trades (`#19` baton-relay rule) AND confirm blink cadence sits inside **`12–60 f`** max gap between `2–4 f` closed-eye keys on featured characters.
