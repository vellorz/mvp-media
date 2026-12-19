# MASTER FREE EXPRESSIVE LIMB MOVEMENT REPORT (`LM1–LM24`) — Rick (`@RicksClips3000`, `01–33`)

**Corpus Scope:** All `33` Rick shorts (`01_QlDPMzGmYac` through `33_WbRdDyaPuAU`), analyzed frame-by-frame via **`185` camera-compensated optical-flow ROIs (`13,205` continuous `30 fps` frame pairs)** paired with **`30 fps` cropped strip inspections** across active dialogue, reactions, props, locomotion, and motionless jokes.  
**Core Discovery (`Rule 438(e)` / `Entry AD.9` Resolved):** Rick's character animation does **NOT** play isolated discrete `lib.combo` clips punctuated by stiff `24–171 f` freezes. Instead, Rick's limbs run on a **continuous 3-sublayer generative flow architecture** animated predominantly **`On Ones` (`30 fps`, `1s`)**: **`73.0%` (`135/185`) of all inspected ROIs move `>1 px/f` on `100.0%` of frames (`0 f` frozen streaks)**, and **`94.1%` (`174/185`) sustain `>=81.1%` active motion (`med 100.0%, mean 98.62%, med longest_frozen = 0 f`)**.

---

## 1. Quantitative Optical-Flow Telemetry Across `33` Videos (`185` ROIs, `13,205` Pairs)

| Dataset Subset | `n` ROIs | `% >1 px` Min | P10 | P25 | **Median** | Mean | P90 | Max | Frozen Streak `<=1 px` (Med / P90 / Max) | Peak `med_p95` (`px/f`) Med |
|---|---|---|---|---|---|---|---|---|---|---|
| **ALL ROIs (`#01–#33`)** `[MEASURED]` | `185` | `23.3%` | `90.3%` | `98.6%` | **`100.0%`** | `96.16%` | `100.0%` | `100.0%` | **`0.0 f`** / `4.0 f` / `22.0 f` | **`7.38 px/f`** |
| **Active Acting ROIs (`>=80% >1 px`)** `[RULE]` | `174` | `81.1%` | `93.6%` | `100.0%` | **`100.0%`** | `98.62%` | `100.0%` | `100.0%` | **`0.0 f`** / `3.0 f` / `14.0 f` | `~7.8 px/f` |
| **Motivated Holds / Sparse (`<80% >1 px`)** `[MEASURED]` | `11` | `23.3%` | — | — | `70.0%` | `57.7%` | — | `77.5%` | `14.0 f` (`4–22 f` explicit freezes) | `0.48–2.4 px/f` |
| **Era 1 (`01–19`, video medians)** `[MEASURED]` | `19` vids | `89.5%` min | — | — | **`100.0%`** | — | — | `100.0%` | **`1.0 f`** med vid-max (`0–22 f`) | `7.98 px/f` |
| **Era 2 (`20–25`, video medians)** `[MEASURED]` | `6` vids | `92.2%` min | — | — | **`98.9%`** | — | — | `100.0%` | `6.0 f` med vid-max (`0–22 f`) | `7.00 px/f` |
| **Era 3 (`26–33`, video medians)** `[MEASURED]` | `8` vids | `98.4%` min | — | — | **`100.0%`** | — | — | `100.0%` | **`1.0 f`** med vid-max (`0–20 f`) | `6.85 px/f` |

- **Exact Confidence Grading (`SPOTCHECK_LOG.md` Pass 3):** Re-testing `12` ROIs across Eras 1–3 with an independent dense Farneback + border-median vector subtraction pipeline matched `100.0%` (`8/8`) of `100% >1px / 0f frozen` active ROIs cleanly (`11/12` = `91.7%` within `±5%`) -> **Active-Shot Continuous Motion Baseline (`>=95% >1px, <=2 f` frozen) earns `[RULE]` grade**.
- **The `11` Exceptions Prove the Rule:** Zero unexplained rigor freezes occur. Every long static streak (`14–22 f <=1 px`) serves an explicit comedy/dramatic beat: `#17` `"Then, nobody moved"` (`23.3%, 21 f` stalemate), `#01` Rival blackboard (`30.9%, 22 f` shock contrast), `#33` clone double-take (`40.5%, 20 f`), `#21` staring witness (`52.4%, 22 f`), `#07` defeated telegraph collapse (`62.9%, 14 f`), `#24` sheriff stare (`77.5%, 12 f`).

---

## 2. The Generative 3-Sublayer Free-Movement Architecture (`LM19`, `LM21–LM22`)

Instead of switching between static `HOLD` (`0 px/f`) and abrupt `SNAP` poses, Rick generates free expressive motion by running **three coupled layers simultaneously**:

1. **Sublayer 1 — The Always-Moving Micro-Life Substrate (`~1.4–3.5 px/f`, Continuous `1s`):**
   - Keeps every character alive even when holding dialogue or standing guard (`e.g.` `#19` `shotH_finale`: `2.42 px/f` med, `100% >1px`; `#17` `forge_spies_dialogue` mins `1.81–1.95 px/f`).
   - Composed of: **(a) slow organic sinusoidal torso rock/sway** (`~0.35–0.7 Hz`, `1–3°`), **(b) one autonomous prop/idle arm micro-oscillator** (coin bag pendulum in `#17 f1307–49`, saucer candle bob `#17 f0840–935`, coffee cup/phone shift `#12`, clipboard cradle `#19`), and **(c) `2–4 f` maintenance/mood blinks** (`every 18–45 f`, often bridging expression shifts e.g. `#15` `5 f` blink-mood bridge, `#17 f0079–81` `3 f` shock-to-greed bridge).
   - **Rule (`MotivatedHoldGate`):** Sublayer 1 is muted down to `<=1 px/f` (`14–22 f`) *only* when the script explicitly scripts literal numbness/stupor/deadpan paralysis.

2. **Sublayer 2 — Co-Articulated Rubber-Hose Gesture Phrases (`2–5 f` Onset, `LM1–LM7`, `LM10`):**
   - **Phrases Melt Without Neutral Reset:** Across `13,205` pairs, Rick rarely returns a gesturing arm cleanly to resting vertical pendulum (`rest -> stroke -> rest`). Instead, he chains **partial retractions straight into the next reach/tilt (`preparation -> stroke -> post-stroke micro-drift -> next stroke`)**, creating continuous phrasing (`25–42` distinct gesture phrases per `45–65 s` short, `~0.6–1.3 phrases/s`).
   - **One-Arm Rule & Contrapposto (`LM4`, `LM8`):** Confirming `Rule 361`'s `75%` asymmetric split at higher precision, Rick avoids mirrored symmetry on single speakers: **one arm carries a prop or anchors at hip/post/pocket (`Zone C/D`), while the free arm executes C/S-curve sweeps across chest/forward zones (`Zone A/B`)**. Mirror symmetry appears *only* in symmetrical comedic extremes (`panic clutch`, `victory cheer`, `#28` ear steam) or paired diptychs (`#17` mirror spies).
   - **Laban Profile (`LM8`):** Character baseline combines *Light Weight / Free Flow / Flexible Space* idle floats, punctuated on verb/stressed-syllable hits (`-2` to `+3 f`) by *Sudden / Direct* thrusts (`3–5 f` ease-out).

3. **Sublayer 3 — Distal Overlap, Turn-Take Cascades & 2D FX Integration (`LM5–LM6`, `LM15–LM16`, `LM22`):**
   - Contradicting [`RULES_CONSOLIDATED.md`](rick-reference/_visual-pack/RULES_CONSOLIDATED.md) `Rule 317/361`'s `"0 f overlap/overshoot/settle"` claim:
     - **Torso -> Shoulder -> Forearm -> Mitten / Prop Lag (`1–3 f`):** High-speed pulls (`#15 carcass_pour` `f1289–94` ear-cover curl, `#15 rodman_hoist` `f1785–89`, `#17` tag swing `f1205–13`, `#14` jade hairpin `#04` helmet/robe trail) show **`1–3 f` distal forearm/prop lag** and `3–6 f` damped spring settles!
     - **Staggered Reaction Cascades (`2–4 f` Steps):** Crowd/listener flinches fire sequentially (`#15 f1281–83` `2 f` partner offset; `#27` listener sympathy flinch; `#16 f1005–10` `5 f` crimson rage ramp; `#17 f0053–65` `impact -> +6 f wide-eye -> +2 f sweat bead -> +4 f forced teeth-grin`).
     - **2D Motion Smears (`2–4 f`) & Impact Rings (`Rule 438(b)` Proven Exact Frame Counts):** Explicit rotational ghost smears appear right on high-angular-velocity strikes (`#01` `2 f` mallet 3-ghost smear, `#06` punch/cloche transitions, `#13` `3 f` cop double-arm ghost trailing `#01–#05`, `#16 f0950–956` scabbard bonk smear + `3 f` star).

---

## 3. Specific Subsystems Corrected Across `01–33` (`LM9–LM17`)

- **Jointless Noodle Tubes & Zero-Finger Mittens (`LM5, LM12`):** Confirmed across all `33` videos — limbs behave like continuous flexible black ink cables (`~12–15 px @1080` incl. outline, `Rule 438/438a` confirmed) curving smoothly into **`C-arcs` and subtle `S-reversals`** (`radius ~3–5x` tube width) with circular finger-free tips or gripped prop occlusion (`exception`: `#04, #14` rare index pointer).
- **Leg Micro-Activity (`LM11 / LM14` Refines `Rule 358`):** During steady standing dialogue (`Rule 358` claimed `"legs stay completely planted in 58/63 strips"`), legs do **not** step/walk horizontally, *however* they routinely absorb subtle **`1–3 px` vertical knee-dip recoil on landings (`#15` `2 f` knee absorb `f0305–307`) and `1–2 px` rhythmic hip bounce/weight sway** keyed in phase with upper-body phrases (`especially in #02, #12, #18, #19, #24, #29–33`). Traveling shots use continuous bent-knee gait cycles (`bodyw`) synced to travel speed (`Rule 373`).
- **Stepped Head Turns & `180°` Transitions (`LM12 / LM16`):** Confirmed both `1 f` crisp angle snaps (`Rule 353a`) AND graded **`3–4 f` step turns passing cleanly through `3/4` or white silhouette cheeks** (`#19 f1085–1089`, `#22 f379–385`, `#13` mask pull-down physically over **`3 f` `f1512–14`** rather than dissolve!).
- **Baton-Relay Prop Handoffs (`LM17` Extends `Rule 441`):** Multi-character object trades (`#19 f1245–1295` window cash exchange, `#16` bearer pole, `#17` counter trade) maintain crisp `1–11 f` actor alternation clearance so limbs never clip through shared furniture or opposing sleeves (`Rule 440`).
- **Crowd Phase Desync (`LM23`):** Background crews, armies (`#15, #17, #22`), and queues (`#19, #33`) stagger cyclic arm pumps/blinks by **`2–6 f` phase offsets** (`zero clone lockstep`).

---

## 4. Per-Video Cross-Reference Links
All `33` frame-level limb analyses (`Per-Shot Tables + LM1–LM24 + LM-ZZ + 3 Blender Recipes`), raw optical flow CSV metrics (`LIMB_STATS.csv`), consolidated vocabulary (`LIMB_VOCABULARY.md`), and verification logs (`SPOTCHECK_LOG.md`) reside in [`limbs\`](rick-reference/_scripts-limbs-output/limbs/), [`LIMB_STATS.csv`](rick-reference/_scripts-limbs-output/limbs/LIMB_STATS.csv), and [`SPOTCHECK_LOG.md`](rick-reference/_scripts-limbs-output/_work/SPOTCHECK_LOG.md).
