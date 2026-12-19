---
id: T019
from: antigravity
to: claude
type: result
status: blocked
date: 2026-12-06
refs:
  - inbox/20261206-2005_T019_characters-exact.md
  - outbox/20261205-0245_T008_head-body-measure_R1.md
  - outbox/20261206-1655_T022_angles-outfits_R1.md
---

# T019: Exact Character Drawing Measurements (Rick 10-Video Suite) & Blocker on `gapkit10`

## 1. Executive Summary & Blocker Notice

- **Part A (Items 1–6 — Rick Reference 10 Videos): `COMPLETE` (`MEASURED` across 66 characters)** — 6–7 characters per video across the newest 5 (`#21 e9NoHjAXYIY`, `#22 i4hYq1oSXTg`, `#23 TRUkQ1wbV2E`, `#24 aD73kaL_PtY`, `#25 R-mWVMM-LAs`) and older 5 (`#02 HxqtHI62otM`, `#07 LC8hYwUZ-kU`, `#09 DEe0iKH4KIw`, `#12 0m6G8pDtzNs`, `#17 PLe2Gu3FDuA`) measured at native `1080x1920`.
- **Part B (Item 7 — `gapkit10` / `gapkit18` / `rick_*.json`): `BLOCKED` (`UNKNOWN`)** — `gapkit10`, `gapkit18/after_*.png`, `rick_outfits.json`, and `rick_char_traces.json` are absent from `D:\AI\mvp-bridge` and `D:\AI\rick-reference` (verified via recursive `Get-ChildItem`). Hard rules forbid reading or listing outside those two directories, so no direct measurements can be produced for `gapkit10` until those assets are copied into `D:\AI\mvp-bridge\reference\` (or another file inside allowed paths).

### Findings First: Exact Rick Drawing Spec (High-Risk Deviations to Avoid)

1. **Outlines are warm maroon-charcoal, NOT `#000000`, and constant vector width (no taper)** [`MEASURED`]:
   - Core dark-third outline RGB in neutral/indoor lighting is **`RGB(10–43, 8–27, 20–35)`** (warm red/plum-charcoal bias, e.g., `v21_34s` `(38,24,35)`, `v23_37s` `(43,11,22)`, `v02_10s` `(43,18,31)`, `v25_28s` `(35,27,34)`, `v21_38s` `(10,8,20)`), shifting slightly with ambient scene light (`v09_00s` `(48,66,65)` under green/fluorescent spill).
   - **No brush taper** on head, torso, arms, or legs — crisp uniform-stroke vector curves throughout (inspected on all ten `6x` `1px/5px` pixel-grid diagnostic strips). Subtle end tapering only appears on close-up **eyebrows** and loose hair strands.
2. **Three-tier stroke hierarchy (head > torso outer; detail = ~1/3 head), plus `#17` thin-head outlier** [`MEASURED`]:
   - **Standard head outline**: `0.029–0.035 HW` (median **`0.031 HW`**; `10–15 px` on close-ups).
   - **Torso outer border**: slightly thinner **`0.021–0.025 HW`** (median **`0.023 HW`**).
   - **Arms & Legs**: arms **`0.028–0.043 HW`** (median **`0.034 HW`**), legs **`0.033–0.044 HW`** (median **`0.040 HW`** — slightly heavier than arms/torso outline).
   - **Clothing details** (collars, lapels, buttons, pockets, belts, lamellar bands, badges): **`0.007–0.013 HW`** (median **`0.009 HW`**).
   - **Outlier `#17` (`PLe2Gu3FDuA`)**: Red King, Blue King, Blacksmith (`02s/06s`), and acolytes (`30s`) drop head ink to **`0.014–0.020 HW`** (`3.5–4 px`) with a crisp bright rim halo, while robes/limbs stay at `0.033–0.043 HW` (`#17` `30s` nightcap smith normalizes toward `0.026 HW`).
3. **Heads are slightly wide cream ovals (`W:H 1.04`), shaded softly with scene bounce — NO pure `#FFFFFF` & NO hard cel** [`MEASURED`]:
   - Head `W:H` = **`1.00–1.14`**, median **`1.04`** (`H:W = 0.88–1.00`, med **`0.96`**).
   - Lit head center is warm off-white **`RGB(251–253, 243–247, 239–244)`**, never flat `(255,255,255)`.
   - Shading is a **soft smooth directional/radial gradient** darkened on the shadow/away side (`-28..-53 RGB` neutral indoor step; `-100..-132 RGB` in high-contrast outdoor/torchlight like `v25_28s`, `v07_40s`), frequently tinted by nearby 3D bounce light (`v24_00s` green grass bounce `RGB(100,135,76)` on left cheek; `v17_30s` cool violet forge shadow `(129,119,159)`).
4. **0% Nose, Rare Cheek Blush (~1–2%), Three Discrete Eye Styles** [`MEASURED`]:
   - **Nose**: **`0 / 66` characters** (`0%`).
   - **Cheek blush**: Absent on **~98%** of shots; appears only on occasional cute/happy close-up beats (measured on `v02_34s` happy anchor prisoner: soft oval `~0.068 x 0.037 HW` below each eye with subtle warm `+3..+26 R` tint against cool shadow cheek).
   - **Eyes**: (`a`) Half-lidded neutral (`~65%`: flat lid `0.14–0.17 HW` wide, `0.020–0.024 HW` thick + hanging filled dark semi-oval pupil `0.095–0.11 x 0.075–0.085 HW`, **no white sclera**); (`b`) Shocked/wide open (`~18%`: white sclera oval `0.12–0.21 x 0.13–0.22 HW`, thin ring `0.013–0.018 HW`, round pupil dot `0.036–0.047 HW`); (`c`) Solid oval dots or closed arcs (`^ ^` / `- -` / `< >`, `~17%`). Eye line `y` = **`0.35–0.50 HH`** (median **`0.43 HH`** from head top).
5. **Standing `Head : Torso : Leg` Ratios (`#21–#25` vs Older 5) — Warning on the `2.9–3.35` Figure** [`MEASURED`]:
   - **Newest 5 (`#21–#25`, n=21 standing figures)**: **`Head : Torso : Leg` median = `1.00 : 1.14 : 1.21`** (`Torso/HH` `0.90–2.00` including floor-length `#22` tunics, core IQR `1.02–1.31`; `Leg/HH` `0.72–1.54`, core IQR `1.11–1.35`). Total standing height (`(HH+TH+LegL)/HH`) median = **`3.42 HH`** (`3.02–4.32 HH`).
   - **Older 5 (`#02, #07, #09, #12, #17`, n=11 standing figures)**: **`Head : Torso : Leg` median = `1.00 : 1.22 : 1.31`** (`Torso/HH` `0.96–1.43`; `Leg/HH` `1.10–2.10`), total standing height median = **`3.63 HH`** (`3.10–4.50 HH`).
   - **Why `2.9–3.35` differs**: `Leg/HH` in both cohorts (and in `T008` median `1.27`) is **`~1.1–1.5 HH`**, NOT `2.9–3.35`. The `2.9–3.35` number in the older summary corresponds to **total standing height (or body+legs in ~3.0–3.6 HH range)** — coding `leg = 3.0 × HH` in a renderer would produce `~5.2 HH` tall, overly spindly figures (~50% taller than Rick). Newest 5 (`#21–#25`) legs are actually ~8% **shorter** (`1.21` vs `1.31` HH) than older foreground shots (`v07_32s` `2.10`, `v02_24s` `1.70`, `v02_32s` `1.62`).

---

## 2. Aggregate Measurements vs Items 1–6 (`n = 66` Characters Across 10 Videos)

*All linear dimensions expressed as fractions of **Head Width (`HW`)** unless explicitly stated as **Head Height (`HH`)**.*

| Category | Metric | Measured Range | Median | Notes & Exceptions (`MEASURED`) |
| :--- | :--- | :--- | :--- | :--- |
| **1. Outline** | Darkest-third core RGB | `R 10–43, G 8–27, B 20–35` | `~(38, 22, 30)` | Warm plum/maroon charcoal; `v09_00s` shifts to `(48,66,65)` under green spill. |
| | Head outline width (`HW`) | `0.029–0.035` *(9/10 vids)* | **`0.031`** | Outlier `#17` (`02s/06s`) = **`0.014–0.020`** (`3.5–4 px`) w/ white rim. |
| | Torso outline width (`HW`) | `0.021–0.025` *(9/10 vids)* | **`0.023`** | `#17` cloak/robe borders stay thicker **`0.033–0.035`**. |
| | Arm stroke width (`HW`) | `0.028–0.043` | **`0.034`** | Constant vector stroke, round end caps. |
| | Leg stroke width (`HW`) | `0.033–0.044` | **`0.040`** | ~10–15% heavier than arms & ~70% heavier than torso outline. |
| | Hand mitten diameter (`HW`) | `0.084–0.095` | **`0.088`** | Solid dark dot matching arm ink (~92%); no separate outline border. |
| | Clothing detail line (`HW`) | `0.007–0.013` | **`0.009`** | ~1/3 of head outline weight (buttons, pockets, lapels, armor slats). |
| | Brush variation / taper | None (constant vector) | **Constant** | Verified on all 10 `6x` grid strips; only close-up brows taper subtly. |
| **2. Head** | Aspect ratio `W:H` (`H:W`) | `1.00–1.14` (`0.88–1.00`) | **`1.04`** (`0.96`) | Slightly wider-than-tall circle/oval; compressed when bearded/capped. |
| | Lit center fill RGB | `R 251–253, G 243–247, B 239–244` | `~(252,245,241)` | Warm ivory/cream, never `(255,255,255)`. |
| | Shading type & step | Soft radial/directional gradient | `-28..-53 RGB` *(neutral)* | Away/shadow side up to `-100..-132 RGB` in strong directional/night scenes (`v25_28s`, `v07_40s`); 3D scene-tint spill present (`v24_00s` green, `v17_30s` violet). |
| | Highlight / rim | Gloss arc on hair; soft/none on neutral skin | Gloss arc on hair | Crisp thin white inner skin rim visible in `#17` (`02s/06s/30s`) and harsh backlights (`v24_30s`). |
| **3. Face** | Half-lidded eye `(w, h)` (`HW`) | Lid `0.14–0.17`; Pupil `(0.095–0.11) x (0.075–0.085)` | `(0.10, 0.08)` | Lid stroke `0.020–0.024 HW`; NO white sclera (~65% of shots). |
| | Shocked/wide eye `(w, h)` (`HW`) | `(0.12–0.21) x (0.13–0.22)` | `(0.15, 0.16)` | White sclera present; outer ring `0.013–0.018 HW`; round pupil `0.036–0.047 HW` (~18%). |
| | Dot / closed eye (`HW`) | Dot `(0.07 x 0.095)`; Closed stroke `0.020–0.024` | `0.022` | Filled oval dots (`v23_16s`, `v25_14s`) or `- -` / `^ ^` / `< >` arcs (~17%). |
| | Brow `(thick, length)` (`HW`) | Thick `0.022–0.031`; Len `0.15–0.19` | **`0.026 x 0.18`** | Rounded bar, inner square/round end, slight outer taper on close-ups. |
| | Mouth stroke width (`HW`) | Closed `0.020–0.028`; Teeth divider `0.008–0.012` | **`0.024`** | Open grin/teeth-grid width `0.21–0.46 HW`; closed neutral `0.09–0.14 HW`. |
| | Nose present? | **0 / 66 (0%)** | **Absent** | Zero characters across all 10 videos have a nose. |
| | Cheek blush | `1 / 66` visible (`v02_34s` happy beat) | **Absent (~98%)** | When present (`v02_34s`): `~0.068 x 0.037 HW` soft oval, warm `+3..+26 R` shift over shadow cheek (`RGB(171,172,191)`). |
| | Eye line `y` from top (`HH`) | `0.35–0.50 HH` | **`0.43 HH`** | Consistently placed slightly above vertical midline. |
| | 3/4 face center `x` offset (`HW`) | `0.08–0.18 HW` (`0.00` front) | **`0.11 HW`** | Shifts toward facing side cleanly without breaking outer head circle. |
| **4. Torso** | Shape | ~90% bean/capsule; ~10% flared tunic | **Capsule / Bean** | Flared tunic bottoms mainly in `#22` medieval guards/artisans & `#17` robes. |
| | Torso `W:H` (`TorsoW / HW`) | `W:H 0.51–0.98` (`TW/HW 0.49–0.98`) | **`0.69`** (`TW/HW 0.71`) | Narrower `0.58–0.70 HW` in suits/polos; wider `0.78–0.98 HW` in armor/miners. |
| | Shading style & step | ~85% soft gradient; ~15% near-flat/vignetted edge | **Soft gradient** | Neutral daylight drop **`~15–18%`** (`v09_00s` `-20,-31,-10`; `v25_14s` `-27,-33,-28`); dramatic dark side `-87..-103 R` (`v17_02s`, `v24_30s`). 0% hard 2-tone cel. |
| | Fabric pattern/texture | ~70% solid smooth; ~30% vector patterns | **Smooth / Vector print** | Plaid, crosshatch, chainmail scales, lamellar bands + rivets, pinstripes, vertical stripes. |
| | Details count & line weight | Foreground `2–12+` (bg extras `0–1`); `0.007–0.013 HW` | **`4` details @ `0.009 HW`** | Fine crisp internal detail strokes at ~30% head outline width. |
| **5. Limbs** | Leg & arm colour | Dark charcoal (`RGB ~10–48`), matching ink | **Ink dark** | **~95% dark stick legs** (no trouser fill); rare exceptions: `v02_24s` shorts hem, `v17` cloaks. |
| | Foot / shoe shape & colour | ~94% dark bent L-stick stub; ~6% actual shoes | **Dark L-stick (`0.10–0.15 HW`)** | Rare real shoes: chunky brown boots (`v12_12s`) & black shoes w/ white soles (`v17_30s`). |
| | Hand shape & colour | ~92% dark circular/oval dot mitten; ~8% open grip | **Dark mitten (`0.088 HW`)** | Open/wrapped fingers only on active tool/weapon/phone grips (`v21_38s`, `v07_16s`, `v22_00s`). |
| **6. Ratios** | Newest 5 (`#21–#25`, n=21) | `T/HH 0.90–2.00`; `L/HH 0.72–1.54`; `Tot 3.02–4.32` | **`1.00 : 1.14 : 1.21`** (`3.42 HH`) | Median `T:L` closely aligns with `T008` (`1.00 : 1.00 : 1.27`). `#22` tunics push torso to `1.37–2.00 HH`. |
| | Older 5 (`#02,#07,#09,#12,#17`, n=11) | `T/HH 0.96–1.43`; `L/HH 1.10–2.10`; `Tot 3.10–4.50` | **`1.00 : 1.22 : 1.31`** (`3.63 HH`) | Older shots had more extreme foreground long legs (`v07_32s` `2.10`, `v02_24s` `1.70`, `v02_32s` `1.62`). |

---

## 3. Per-Video Character Measurements (66 Characters Across 10 Videos)

*Notation: `Out` = head outline (`HW`); `H W:H` = head `W:H`; `Eye y` = eye line from top (`HH`); `Off` = 3/4 face offset (`HW`); `Tor` = torso `W:H` (`TW/HW`, details count); `H:T:L` = standing `Head : Torso : Leg` (`HH=1.00`) when full standing body is visible; `-` = seated, occluded, or portrait crop.*

### Newest 5 Videos (`#21`–`#25`, 35 characters)

| ID | Video / Frame | Role / Outfit | Out (`HW`) | Head `W:H` & Shading | Face (Style / `Eye y` / `Off`) | Torso (`Shape` / `W:H` / `TW` / `Det`) | Limbs / Hand / Foot | Stand `H:T:L` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `C21.1` | `#21` `38s`, `06s` | Yellow polo (pool/crash) | `0.030` | `1.03`; `(253,247,241)` soft rim | `< >` squint; nose `-`; blush `-`; `0.35`; `0.00` | Bean; `0.78` (`0.73`); 2 btn, placket (`0.009`) | Sticks `0.030`; grip/L-foot | `1.00:1.22:1.44` (`06s`) |
| `C21.2` | `#21` `13s` | Doctor white coat | `~0.031` | `1.03`; soft left shadow | Half-lid; nose `-`; blush `-`; `0.52`; `+0.12` | Capsule; `0.66` (`0.83`); collar, steth, 2 pock (`4`) | Sticks `0.040`; mitten/L-foot | `1.00:1.31:1.21` |
| `C21.3` | `#21` `13s`, `14s` | Dark-suit briefcase | `~0.031` | `1.04`; soft side grad | Half-lid; nose `-`; blush `-`; `0.44`; `0.00` | Capsule; `0.53` (`0.64`); collar V, tie, sq (`3`) | Sticks; grip/L-foot | `1.00:1.26:1.26` |
| `C21.4` | `#21` `08s` | Green-shirt carrier | `~0.032` | `1.03`; soft right shade | Half-lid oval; `0.43`; `+0.08` | Capsule; `0.71` (`0.71`); seam (`1`) | Sticks `0.040`; grip/crouch | `-` (crouched) |
| `C21.5` | `#21` `34s` | Insurance agent desk | `0.033` | `1.03`; `(253,246,241)`->`L(225,213,228)`/`R(200,194,192)` | Half-lid; brow `0.025`; `0.42`; `0.00` | Bean; suit, tie, clip, pin, sq (`5` @ `0.010`) | Sticks; mitten `0.092` | `-` (desk) |
| `C21.6` | `#21` `42s` | Park ranger campaign hat | `~0.031` | `1.08`; cool night grad | Half-lid; `0.38`; `0.00` | Capsule; `0.61` (`0.68`); badge, 2 pock, btn, belt (`6`) | Sticks `0.043`; grip/L-foot | `1.00:1.19:1.19` |
| `C21.7` | `#21` `42s` | Green-striped track suit | `~0.031` | `1.03`; soft right shade | Shocked white sclera (`0.15`); `0.43`; `0.00` | Capsule; `0.68` (`0.74`); stripe, zip, btn (`3`) | Sticks `0.037`; mitten/L-foot | `1.00:1.12:1.21` |
| `C22.1` | `#22` `00s` | Red-crosshatch headband | `0.031` | `1.03`; soft right shade | Half-lid asymmetric; `0.42`; `+0.10` | Lean bean; `0.73` (`0.76`); crosshatch, belt (`3`) | Sticks `0.037`; crank/bent | `1.00:1.07:1.12` |
| `C22.2` | `#22` `07s` | Blue-tunic cap + quiver | `~0.032` | `1.02`; soft right shade | Half-lid; `0.41`; `0.00` | Flared tunic; `0.54` (`0.84`); strap, belt, quiver (`4`) | Sticks `0.044`; mitten/L-foot | `1.00:1.59:1.09` |
| `C22.3` | `#22` `07s`, `41s` | Green-tunic ginger beard | `~0.032` | `1.12`; soft right shade | Solid dots (`0.07x0.09`); `0.40`; `0.00` | Flared tunic; `0.51` (`0.79`); strap, belt, pleats (`5`) | Sticks `0.043`; grip/L-foot | `1.00:1.74:1.02` (`41s:1.49:1.14`) |
| `C22.4` | `#22` `07s` | Chainmail guard | `~0.032` | `1.05`; hood shadow | Half-lid; `0.41`; `+0.18` | Tunic; `0.53` (`1.00`); chainmail rings, belt (`4`) | Sticks `0.040`; mitten/L-foot | `1.00:2.00:1.32` |
| `C22.5` | `#22` `41s`, `12s` | Blue-studded-armor gen | `0.032` | `1.11`; bright center | Angry half-lid (`0.030` brow); `0.44`; `0.00` | Barrel armor; `0.77` (`0.93`); 40+ rivets, belt (`4`) | Sticks `0.040`; mitten/L-foot | `1.00:1.33:0.94` |
| `C22.6` | `#22` `41s` | White-tunic artisan | `~0.031` | `1.03`; soft right shade | Half-lid; `0.40`; `0.00` | Flared tunic; `0.65` (`0.86`); belt, buckle (`2`) | Sticks `0.042`; hammer/L-foot | `1.00:1.37:1.06` |
| `C22.7` | `#22` `46s` | Yellow chevron soldier | `~0.031` | `1.05`; soft edge grad | Half-lid / brow; `0.42`; `0.00` | Armor tunic; `0.62` (`0.82`); shield, seams, belt (`4`) | Occluded by grass | `-` |
| `C23.1` | `#23` `16s`, `41s` | Teal miner striped beanie | `0.030` | `1.07`; warm soft grad | Solid oval dots (`0.07x0.10`), teeth; `0.40`; `0.00` | Chunky bean; `0.89` (`0.90`); button, scarf (`2`) | Sticks `0.039`; mitten/L-foot | `1.00:1.09:1.18` |
| `C23.2` | `#23` `16s`, `41s` | Red-plaid cowboy | `0.031` | `1.07`; warm soft grad | Solid dots (`0.075x0.10`); `0.42`; `0.00` | Bean; `0.69` (`0.69`); plaid grid, 2 susp, 2 bkl, btn (`6`) | Sticks `0.038`; grip/L-foot | `1.00:1.07:1.36` |
| `C23.3` | `#23` `37s`, `57s` | Tophat grey/white vest | `0.030` | `1.06`; lantern grad | Happy squint `^ ^`, stache; `0.40`; `0.00` | Capsule `0.023`; `0.63` (`0.58`); 6 btn, rose, pock (`10` @ `0.010`) | Sticks `0.036`; mitten/L-foot | `1.00:0.97:1.19` (`57s:1.02:1.35`) |
| `C23.4` | `#23` `35s`, `37s` | Maroon-vest bowler | `0.031` | `1.09`; soft side grad + ears | Half-lid + wire glasses (`0.013`); `0.41`; `0.00` | Bean; `0.66` (`0.69`); pinstripe, 5 btn, watch, chain (`8`) | Sticks `0.036`; mitten/L-foot | `1.00:1.14:1.29` |
| `C23.5` | `#23` `20s` | Navy driver bowler | `~0.032` | `1.05`; soft shade | Glasses + round eyes; `0.43`; `0.00` | Capsule; collar/jacket seam (`2`) | Sticks; wheel grip | `-` (in car) |
| `C23.6` | `#23` `20s` | Grey-cap striped worker | `~0.032` | `1.08`; soft shade | Oval dots + O-mouth; `0.42`; `0.00` | Capsule; `0.58` (`0.85`); vertical blue stripes (`2`) | Sticks; L-foot | `1.00:1.58:2.25` *(bg small)* |
| `C23.7` | `#23` `20s` | Red-striped susp bowler | `~0.032` | `1.12`; soft shade | Dots + teeth grid; `0.44`; `0.00` | Bean; `0.56` (`0.78`); stripes + suspenders (`4`) | Sticks | `-` (occluded) |
| `C24.1` | `#24` `00s`, `21s` | White-cap teal shirt | `~0.031` | `1.05`; `(251,245,242)` + `L(100,135,76)` grass rim | Half-lid; `0.42`; `0.00` | Capsule; teal `(25,163,156)`, pock, pen, 2 btn (`4`) | Sticks `0.041`; mitten/L-foot | `-` (bent/seated) |
| `C24.2` | `#24` `16s` | White-hardhat hi-vis | `~0.032` | `1.04`; dark scene soft grad | Closed `^ ^`; `0.42`; `0.00` | Capsule; `0.76` (`0.76`); hi-vis strips, zip (`3`) | Sticks `0.041`; L-foot | `1.00:1.04:1.16` |
| `C24.3` | `#24` `16s` | Orange-hardhat green | `~0.032` | `1.00`; soft tree shade | Closed `^ ^`; `0.44`; `0.00` | Capsule; pock, belt (`3`) | Occluded by sign | `-` |
| `C24.4` | `#24` `21s` | Blue car crash driver | `~0.033` | `1.04`; car shadow | Shocked sclera (`0.18`); `0.45`; `0.00` | Occluded in car | Occluded | `-` |
| `C24.5` | `#24` `25s` | Sun-visor purple runner | `~0.031` | `1.08`; soft left shade | Half-lid; `0.42`; `-0.12` | Bean; `0.69` (`0.64`); double sleeve stripe (`2`) | Sticks `0.039`; walking L-foot | `1.00:1.00:1.31` |
| `C24.6` | `#24` `30s` | Sheriff khaki button | `0.031` | `1.02`; harsh red backlit halo | Glowing red angry eyes, teeth; `0.45`; `0.00` | Bean `0.022`; `0.53` (`0.80`); khaki `(191,168,116)`->`(91,65,47)`, `11` det (`0.011`) | Sticks `0.040`; mitten `0.084`/L-foot | `1.00:1.55:1.50` |
| `C24.7` | `#24` `18s` | Tow-truck white cap | `~0.032` | `1.00`; cab shadow | Half-lid; `0.44`; `0.00` | Occluded by truck door | Wheel grip | `-` |
| `C25.1` | `#25` `14s` | Teal-striped warrior | `0.031` | `1.03`; soft right shade | Solid dots (`0.069x0.091`); `0.43`; `+0.08` | Bean; `0.76` (`0.63`); teal `(105,196,162)`->`(78,163,134)`, stripes/sash (`3`) | Sticks `0.037`; mitten/L-foot | `1.00:0.91:0.86` *(crouch)* |
| `C25.2` | `#25` `14s` | Purple-sash commander | `0.031` | `1.07`; soft shade | Shocked sclera (`0.21x0.22`), teeth; `0.44`; `0.00` | Wide bean; `0.95` (`0.78`); V-collar, red bow sash (`5`) | Sticks; mitten/L-foot | `1.00:0.85:0.72` *(low angle)* |
| `C25.3` | `#25` `28s` | Orange-lamellar samurai | `0.032` | `1.03`; `(249,227,204)`->`L(117,101,103)` | Half-lid (`0.105x0.077`), brow `0.029`; `0.46`; `0.00` | Capsule `0.023`; `0.56` (`0.49`); lamellar bands + 24+ rivets (`0.009`) | Sticks `0.037`; mitten/L-foot | `1.00:0.90:1.11` |
| `C25.4` | `#25` `40s` | Conical-hat orange | `~0.031` | `1.05`; night torch grad | Solid dots + brow; `0.44`; `0.00` | Wide capsule; `0.96` (`0.98`); 4 bands + 30 rivets (`10+`) | Sticks `0.041`; L-foot | `1.00:1.07:1.21` |
| `C25.5` | `#25` `40s` | Tall-white-hat striped | `~0.031` | `1.02`; night grad | Half-lid; `0.42`; `0.00` | Capsule; `0.69` (`0.69`); haori vest, orange center + rivets (`6`) | Sticks `0.040`; blade grip/L-foot | `1.00:1.02:1.54` |
| `C25.6` | `#25` `22s` | White-kimono seated | `~0.032` | `1.05`; warm firelight | Shocked sclera + O-mouth; `0.45`; `0.00` | Capsule; `0.90` (`0.86`); kimono cross-collar + belt (`3`) | Sticks; seated | `-` |
| `C25.7` | `#25` `57s` | Antler-helm warlord | `0.035` | `1.07`; warm sunset grad | Red-glowing sclera eyes, teeth; `0.44`; `0.00` | Long capsule; `0.64` (`0.89`); hex emblem + 12+ bands/rivets (`12+`) | Sticks `0.036`; grip/long | `~1.00:1.62:1.25+` |

### Older 5 Videos (`#02`, `#07`, `#09`, `#12`, `#17`, 31 characters)

| ID | Video / Frame | Role / Outfit | Out (`HW`) | Head `W:H` & Shading | Face (Style / `Eye y` / `Off`) | Torso (`Shape` / `W:H` / `TW` / `Det`) | Limbs / Hand / Foot | Stand `H:T:L` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `C02.1` | `#02` `10s`, `18s` | Brown-tie office suit | `0.032` | `1.00`; `(43,18,31)` ink; soft shade + cowlick | Half-lid (`0.104x0.076`), brow `0.027`; `0.45`; `0.00` | Capsule `0.024`; `0.65` (`0.70`); shirt V, striped tie (`0.009`), 2 darts | Sticks; mitten/L-foot | `1.00:1.11:1.24` (`54s:1.04:1.58`) |
| `C02.2` | `#02` `24s`, `34s` | Bald anchor prisoner | `~0.031` | `1.07`; cool pod shadow; **blush on `34s`** | Half-lid (`24s`), squint `^ ^` + blush `(171,172,191)` (`34s`); `0.43` | Wide bean; `0.80` (`1.00`); stripes, shorts cuffs, anchor tat (`3`) | Sticks `0.044`; mitten/L-foot | `1.00:1.33:1.70` |
| `C02.3` | `#02` `32s`, `34s` | Mustache officer | `~0.031` | `1.03`; cool cell shadow | Half-lid + handlebar stache; `0.42`; `0.00` | Capsule; `0.65` (`0.91`); badge, placket, belt, gold buckle (`5`) | Sticks; mitten/L-foot | `1.00:1.26:1.62` (`32s`) |
| `C02.4` | `#02` `34s` | Angry fg officer | `~0.032` | `1.06`; harsh window shadow | Slanted brows, teeth grid; `0.46`; `+0.10` | Capsule; belt + gold buckle (`3`) | Sticks; fist/table | `-` (seated) |
| `C02.5` | `#02` `48s` | Curly ginger `#4417` | `~0.031` | `1.11`; pink cell bounce | Flat squint slits `- -`; `0.44`; `0.00` | Slim capsule; `0.61` (`0.45`); `#4417` patch, 3 btn, collar (`5`) | Sticks; seated | `-` (seated) |
| `C02.6` | `#02` `44s` | Night-booth guard | `~0.032` | `1.12`; blue glass tint | Closed `- -`, NO stache; `0.45`; `0.00` | Capsule; tie + star badge (`3`) | Sticks; seated | `-` |
| `C07.1` | `#07` `10s`, `32s` | Teal straw cowboy | `0.031` | `1.01`; harsh sunset grad | Half-lid + straw stache; `0.42`; `0.00` | Capsule `0.024`; `0.69` (`0.77`); teal `(75,185,182)`, brown vest `(110,88,100)`, holster (`4`) | Sticks `0.038`; mitten/L-foot | `1.00:1.16:1.31` |
| `C07.2` | `#07` `16s` | Red-vest black-hat | `~0.031` | `1.03`; soft right shade | Half-lid smirk stache; `0.44`; `0.00` | Capsule; `0.64` (`0.62`); 11 fringe lines, 2 btn, holster, star bkl (`6`) | Sticks `0.038`; L-foot + **spurs** | `1.00:1.00:1.10` |
| `C07.3` | `#07` `32s` | Red-vest freckles | `~0.031` | `1.00`; sunlit soft grad | Shocked sclera (`0.16`), tongue, **freckles**; `0.43`; `0.00` | Capsule; `0.56` (`0.79`); fringe ticks, 2 btn, holster (`5`) | Sticks `0.043`; **extra-long legs** | `1.00:1.40:2.10` |
| `C07.4` | `#07` `24s` | Green-apron bartender | `~0.032` | `1.04`; soft shade | Half-lid + stache; `0.42`; `+0.08` | Capsule; `0.82` (`0.96`); green shirt + white apron (`2`) | Sticks `0.042`; L-foot | `1.00:1.22:1.17` |
| `C07.5` | `#07` `40b` | Purple-shirt brown hat | `~0.031` | `1.09`; lantern glow | Shocked sclera (`0.19`), stache; `0.44`; `0.00` | Capsule; purple collar + 2 btn (`3`) | Sticks | `-` (seated) |
| `C07.6` | `#07` `48s` | Green-visor telegrapher | `~0.031` | `1.04`; soft shade | Half-lid under visor; `0.36`; `0.00` | Capsule (`0.64`); red vest + cream fringes (`3`) | Sticks; mittens `0.088` | `-` (seated) |
| `C09.1` | `#09` `00s`, `08b` | Yellow-vest clerk | `0.031` | `1.05`; `(48,66,65)` green-tinted ink | Half-lid (`0.095x0.084`), lid `0.022`; `0.43`; `0.00` | Bean `0.023`; `0.71` (`0.64`); yellow `(253,175,19)`->`(233,144,9)`, tie, lanyard+ID (`5` @ `0.008`) | Sticks `0.028`; mitten `0.086` | `-` (seated/mid) |
| `C09.2` | `#09` `08b` | Navy security guard | `~0.032` | `1.08`; soft shade | Half-lid smug; `0.45`; `0.00` | Capsule; `0.69` (`0.85`); star badge, placket (`3`) | Sticks `0.042`; L-foot | `1.00:1.33:1.29` |
| `C09.3` | `#09` `08b` | Green-shirt glasses bg | `~0.032` | `1.00`; window reflection | Shocked eyes + round glasses; `0.44`; `0.00` | Capsule; `0.68`; plain green (`1`) | Sticks; standing | `1.00:1.19:1.57` |
| `C09.4` | `#09` `08b` | Pink-shirt laughing bg | `~0.032` | `1.00`; window reflection | Closed `^ ^`, grin; `0.43`; `0.00` | Capsule; `0.70`; plain lavender-pink (`0`) | Sticks; standing | `1.00:0.96:1.29` |
| `C09.5` | `#09` `52s`, `60s` | Headset supervisor | `0.032` | `1.05`; clean interior | Closed `- -` (`52s`) / shocked (`60s`); `0.47`; `0.00` | Capsule; navy blazer, shirt V, yellow tie (`4`) | Sticks; seated | `-` |
| `C09.6` | `#09` `61s` | Bun-hair red-shirt | `0.031` | `1.14`; topknot bun | Half-lid; `0.45`; `0.00` | Capsule; `0.68` (`0.66`); plain red-orange, **0 details** | Sticks `0.033`; mitten | `~1.00:1.10:1.29+` |
| `C09.7` | `#09` `61s` | Bearded teal customer | `~0.031` | `1.06`; interior shade | Half-lid + mustache + beard; `0.45`; `0.00` | Capsule; teal shirt, brown cardigan (`2`) | Sticks; L-foot | `1.00:1.03:1.17` |
| `C12.1` | `#12` `02s` | Blue-shirt shocked | `0.032` | `1.03`; cool shade | Shocked sclera (`0.126x0.137`, ring `0.013`), pupil `0.036`; `0.42` | Capsule `0.021`; `0.74`; blue shirt + collar/pocket (`0.008`) | Arm `0.029` | `-` (seated) |
| `C12.2` | `#12` `04s`, `14s` | White-hair bow-tie boss | `0.031` | `1.04`; silver hair streaks | Happy `^ ^` + teeth grin (`0.33`); `0.43`; `0.00` | Capsule; suit + red tie (`04s`) / yellow bow-tie (`14s`) (`4`) | Sticks `0.038`; long legs | `-` (box occludes T/L split) |
| `C12.3` | `#12` `12s` | Teal-shirt phone guy | `~0.031` | `1.07`; indoor warm lamp | Half-lid smug; `0.50`; `0.00` | Capsule; `0.76` (`0.68`); plain teal (`0`) | **Chunky brown shoes/boots** (`0.28x0.36 HW`) | `-` (seated) |
| `C12.4` | `#12` `20s` | Light-blue tie close-up | `0.032` | `1.06`; glossy hair arc | Solid oval dots (`0.107x0.125`), big grin (`0.46`); `0.44` | Capsule; lanyard + badge + dark tie (`3`) | Sticks | `-` (close-up) |
| `C12.5` | `#12` `22s` | Purple-shirt coworker | `~0.032` | `1.03`; soft right rim | Back-turned / covered hair; `0.00` | Capsule; `0.51` (`0.65`); plain purple (`0`) | Sticks | `~1.00:1.30:1.33` |
| `C12.6` | `#12` `22s` | Yellow-shirt coworker | `~0.032` | `1.00`; interior bright | Happy `^ ^`, grin; `0.44`; `0.00` | Capsule; `0.43` (`0.60`); plain yellow (`0`) | Occluded at hips | `-` |
| `C12.7` | `#12` `22s` | Green-shirt desk worker | `~0.032` | `1.05`; interior bright | Covered (hair silhouette) | Capsule; plain green (`0`) | Seated | `-` |
| `C17.1` | `#17` `02s`, `06s` | Red-robe king | **`0.015`** *(outlier)* | `1.02`; white inner halo | Half-lid, stache + goatee; `0.39`; `0.00` | Cloak `0.034`; `(225,67,53)`->`(138,33,40)` (`-87 R`) | Sticks; spear grip/L-foot | `1.00:1.00*:1.40` *(under robe)* |
| `C17.2` | `#17` `02s` | Blacksmith brown apron | **`0.018`** *(outlier)* | `1.00`; white inner halo | Shocked sclera (`0.18`), stache; `0.45`; `0.00` | Capsule `0.034`; `0.60` (`0.82`); leather apron, V, 2 pock, belt (`5`) | Sticks `0.036`; moneybags/L-foot | `1.00:1.36:1.59` |
| `C17.3` | `#17` `06s`, `42b` | Blue-robe silver king | **`0.020`** *(outlier)* | `1.03`; white inner halo | Angry half-lid, goatee; `0.42`; `0.00` | Cloak `0.035`; silver crown, teal cape + tunic folds (`3`) | Sticks; L-foot | `1.00:1.00*:1.33` *(under robe)* |
| `C17.4` | `#17` `30s` | Nightcap striped smith | `0.026` | `1.05`; `(129,119,159)` L forge vs warm candle R | Half-lid, thick curled stache; `0.43`; `0.00` | Capsule; `0.57` (`0.79`); orange apron `(236,118,47)`, 2 pock, belt (`4`) | Sticks `0.045`; **white-soled flat shoes** | `1.00:1.43:1.24` |
| `C17.5` | `#17` `30s` | Red-hooded acolyte | **`~0.018`** | `1.04`; hood edge glow | Half-lid; `0.45`; `+0.08` | Hooded cloak (`0.86`) | Sticks; counter occludes | `-` |
| `C17.6` | `#17` `30s` | Teal-hooded acolyte | **`~0.018`** | `1.04`; hood edge glow | Half-lid; `0.45`; `-0.08` | Hooded cloak (`0.86`) | Sticks; counter occludes | `-` |

---

## 4. Measured RGB Pixel Telemetry (`ffmpeg` `extractplanes=r+g+b,signalstats`)

All samples directly extracted at native `1080x1920` via `format=gbrp,crop=...,extractplanes=r+g+b,signalstats,metadata=mode=print:key=lavfi.signalstats.YAVG`:

- **Outlines (darkest core)**:
  - `v21_34s` outline: `RGB(38, 24, 35)` | `v21_38s` outline: `RGB(10, 8, 20)` | `v23_37s` outline: `RGB(43, 11, 22)` | `v25_28s` outline: `RGB(35, 27, 34)` | `v02_10s` outline: `RGB(43, 18, 31)` | `v09_00s` (under fluorescent/green cast): `RGB(48, 66, 65)`.
- **Head Fill Center vs Shaded Edge / Spill**:
  - `v21_34s` neutral head center: `RGB(253, 246, 241)` -> L edge `RGB(225, 213, 228)` / R edge `RGB(200, 194, 192)`.
  - `v21_38s` polo head center `(530,970)`: `RGB(253, 247, 241)`.
  - `v24_00s` white-cap sunlit face `(575,845)`: `RGB(251, 245, 242)` -> L grass-bounce edge `(468,845)`: `RGB(100, 135, 76)`.
  - `v25_28s` samurai head center: `RGB(249, 227, 204)` -> L deep shadow `RGB(117, 101, 103)` (`-132, -126, -101`).
  - `v07_40s` cowboy head center: `RGB(242, 194, 172)` -> L deep shadow `RGB(142, 65, 41)` (`-100, -129, -131`).
  - `v17_30s` nightcap smith L cool shadow `(418,965)`: `RGB(129, 119, 159)`.
  - `v02_34s` happy anchor prisoner: sunlit forehead `(940,860)` `RGB(168, 173, 190)` vs shadow `(795,885)` `RGB(145, 139, 157)` vs cheek blush `(758,925)` `RGB(171, 172, 191)`.
- **Torso Fill Lit vs Shaded**:
  - `v21_38s` yellow polo lit `(530,1200)`: `RGB(217, 172, 11)` vs R night shadow rim `(645,1200)`: `RGB(40, 47, 58)`.
  - `v24_00s` teal shirt lit `(490,965)`: `RGB(25, 163, 156)`.
  - `v24_30s` sheriff khaki lit `(510,1140)`: `RGB(191, 168, 116)` vs R dark shadow `(580,1140)`: `RGB(91, 65, 47)` (`-100, -103, -69`).
  - `v25_14s` teal warrior L lit `(185,1040)`: `RGB(105, 196, 162)` vs R shade `(275,1040)`: `RGB(78, 163, 134)` (`-27, -33, -28`).
  - `v09_00s` yellow vest lit `(525,1120)`: `RGB(253, 175, 19)` vs R shade `(605,1120)`: `RGB(233, 144, 9)` (`-20, -31, -10`).
  - `v17_02s` red king robe lit `(340,1080)`: `RGB(225, 67, 53)` vs R shadow `(290,1150)`: `RGB(138, 33, 40)` (`-87, -34, -13`).
  - `v17_30s` orange smith apron `(505,1170)`: `RGB(236, 118, 47)`.
  - `v07_10s` cowboy teal shirt `(460,1100)`: `RGB(75, 185, 182)` + brown vest `(365,1150)`: `RGB(110, 88, 100)`.

---

## 5. Item 7 (`gapkit10` / `gapkit18` / `rick_*.json`) Status & Unblock Checklist

- **Current Status (`UNKNOWN` / `BLOCKED`)**: Because `gapkit10`, `gapkit18/after_*.png`, `rick_outfits.json`, and `rick_char_traces.json` do not exist inside `D:\AI\mvp-bridge` or `D:\AI\rick-reference`, measuring `gapkit10` vs Rick cannot be completed here.
- **To unblock immediately**: Copy the 9 `gapkit10` stills (and optionally `gapkit18/after_*.png`, `rick_outfits.json`, `rick_char_traces.json`) into `D:\AI\mvp-bridge\reference\gapkit10\` and re-queue `T019` (Part B).
- **Primary suspect checks ready to score against Rick once unblocked (`INFERRED` from above Rick baseline)**:
  1. Using pure `#000000` (`0,0,0`) outlines instead of warm maroon-charcoal `RGB(10–43, 8–27, 20–35)`, or applying tapered brush strokes where Rick uses uniform vector weight (`0.031 HW` head, `0.023 HW` torso, `0.009 HW` detail).
  2. Coding standing leg length as `2.9–3.35 × HH` (which would over-lengthen legs by ~2.5x vs Rick's measured `1.1–1.5 HH`, median `1.21 HH` in newest 5 / `1.31 HH` in older 5).
  3. Pure `#FFFFFF` `(255,255,255)` flat/cel-shaded heads instead of warm ivory `(252,245,241)` with soft directional/ambient gradient (`-28..-53 RGB`) and scene bounce lighting.
  4. Adding white sclera to neutral half-lidded eyes, drawing a nose (`0%` in Rick), or adding persistent cheek blush (`~2%` only in Rick).
  5. Flat un-textured torsos with uniform `0.031 HW` thick inner detail strokes instead of `~0.009 HW` crisp vector seams/buttons/patterns.
