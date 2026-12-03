# GESTURE-FROM-SCRIPT CHOREOGRAPHY RECIPE (`LM19` Synthesis Manual)

> **Purpose:** Gives writers, animators, and rigging pipelines a deterministic, continuous-motion system to turn ANY raw script line + stressed word timings into Rick-authentic expressive free movement (`100% >1 px/f` alive, asynchronous, speech-locked, and smooth across cuts).

---

## 1. The Generative Decision Pipeline (From Spoken Word to Frame Keys)

1. **Step 1 — Assign Continuous Rhythm Grid (`Sublayer 1` Baseline):**
   - Set timeline = **`30.0 fps` (`1s`)**. Every visible character receives continuous sinusoidal/Perlin background life (`1.5–3.0 px/f`, never `0.0 px/f` unless explicitly tagged `MOTIVATED_FREEZE` for comic paralysis).
   - **Standing Idle Budget:** Apply slow torso sway (`0.4–0.6 Hz`, `±1.5–2.5°`), subtle head micro-nod on secondary syllables (`±2–4°`), hip micro-bounce (`1–2 px`), **AND allocate `1` arm (`~70%` R or L) to a quiet anchor or gentle prop pendulum** (cup, phone, coin bag, hip pocket, clipboard, table edge).
   - **Mandatory Blink Layer (`Sublayer 1b`):** Fire `2–3 f` closed-eyelid blinks every **`22–45 f` (`0.7–1.5 s`)**, shifting mood swaps cleanly *behind* closed blink frames (`Mood Bridge`).
2. **Step 2 — Map Rhetorical Script Triggers onto Gesture Pulses (`Sublayer 2`):**
   - Scan sentence for stress anchors (`0.6–1.3` phrases/s): **(a) Hook Action Verb** (`0.00–1.5 s`), **(b) Contrast Hinge** (`"Yet,"`, `"But,"`, `"Instead,"`, `"Until,"`), **(c) Number / Magnitude Claim**, **(d) Quoted Dialogue Line**, **(e) Reveal Hinge (`"You see,"`)**, **(f) Punchline Word**.
   - **Lead-Lag Rule (`LM9 / LM22`):** Fire **Eye/Brow + Blink prep at `-2..0 f`**, start **Head Tilt (`5–10°`) + Torso Lean (`8–22°`) simultaneously on frame `0`**, peak **Limb Stroke Apex at `0 to +2 f` onto the stressed vowel**, and trail **Forearm / Hand / Held Prop lag at `+1 to +3 f`**.
3. **Step 3 — Enforced Asymmetry, Zone Hopping & Repeat Avoidance:**
   - **Single-Arm Dominance (`75%+`):** Never mirror both arms in matching angles unless expressing extreme shock/panic/victory (`clutch_head`, `victory_up`, `#28` ear steam). If `Arm A` points/gestures in `Zone A/B` (`upper/forward`), `Arm B` MUST hold `Zone C/D` (`waist/prop/behind-back`).
   - **Repeat Cooldown Rule:** Never repeat the exact same gesture silhouette (`wrist zone + C-curve polarity`) within **`<= 3.0 s` (`90 f`)**, and alternate dominant hand side (`L -> R` or `C-up -> C-down`) across consecutive phrases.
   - **Co-Articulated Melt Rule:** On consecutive beats separated by `< 15 f` (`0.5 s`), skip `retraction-to-hip`; transition directly from **Post-Stroke Hold A -> smooth `3–5 f` spline arc -> Stroke Peak B**.
4. **Step 4 — Contrast Gate (`Motivated Hold` Check):**
   - If the script contains a comic pause/anti-climax line (`"Then, nobody moved."`, `"Nobody knows."`, stunned witness beat), clamp `Sublayer 1` + `Sublayer 2` to **`0.0 px/f` across `14–22 f`**, letting background props, sweats, or time-lapse lighting carry visual change (`#01, #07, #17, #21, #33`).

## 2. Hard "NEVER" Anti-Patterns
1. **NEVER freeze limbs `> 3 f`** during dialogue or standing listening unless explicitly scripting comic paralysis.
2. **NEVER deploy rigid V-hinged elbows or `180°` plank arms** — keep continuous C-curves (`sagitta >= 6%`, `3–5x` stroke fillet).
3. **NEVER animate twin arms symmetrically in phase** on casual exposition.
4. **NEVER start a limb strike cleanly on a cut without `2 f` prep or cross-cut continuity**; overlap cross-dissolves while arms/cameras remain moving (`>=2 px/f`).
5. **NEVER allow two reaching arms to cross on shared furniture props simultaneously** — enforce `2–11 f` **Baton-Relay Alternation** (`#19 f1251–94`).

---

## 3. Five Complete Worked Examples (Neutral Script Lines -> Frame-by-Frame Keys `@ 30 fps`)

### Example 1 — Absurd Hook Action Line (`0.00–2.40 s`, `72 f`)
*Neutral Line:* `"A baker bolted an iron vault door onto his oven."` (`Stress on "bolted" @ f018, "iron vault" @ f036`)
- **`f000–006` (Cold Walk-In & Sway):** `Hero` enters slightly left (`loc_x -0.05->0.0`), `Torso` leans `+6°`, `Arm_L` grips wrench handle (`Zone B`), `Arm_R` swings down softly behind hip (`Zone D`, `-15°` C-arc), `Eyes = "Focused_Narrow"`.
- **`f007–011` (Blink + Wrench Wind-Up):** `Eyes = "Blink_Closed"` (`f008–09`), `Torso` counter-leans `-8°` (`anticipation`), `Arm_L` lifts overhead (`rot_z -115°`, `SIMPLE_DEFORM -32°`) pulling wrench back; **`Opener Transient z >= 12` hits `@f002`!**
- **`f012–019` (Strike Stroke on `"bolted"`):** `Arm_L` snaps downward (`-115° -> +10°` over `5 f`, `2 f` **Trailing Ghost Smear** `f015–16`), wrench locks vault bolt `@f018` (`+0 f` word sync!) triggering `3 f` spark star (`f018–20`); **Forearm lags `+2 f`** settling at `f020`.
- **`f021–035` (Continuous Transition Melt -> Showcase):** Without dropping arm to hip, `Arm_L` relaxes `+10° -> +35°` on hip (`Zone C`), `Arm_R` unfolds upward (`Zone A` palm-open gesture toward oven door), `Torso` rocks subtly (`NOISE 0.02`), `Head` tilts `+7°` toward viewer proudly `@f036` (`"iron vault"`).
- **`f036–072` (Continuous Pride Hold):** `Eyes` blink (`f048–49`, `2 f`), `Torso` breathes (`1.8 px/f`), `Arm_R` gently emphasizes palm outward (`f050–56` `+5°` pulse) before camera glides/dissolves (`f068–72`) with limbs *still mid-motion*.

### Example 2 — Quoted Mocking Doubter Line (`2.00 s`, `60 f`, Skeptic Archetype)
*Neutral Line:* `The foreman squinted and laughed, "You'll never bake a single loaf!"` (`"laughed" @ f012`, `"never" @ f032`, `"loaf!" @ f050`)
- **`f000–010` (Skeptical Entry & Lean):** `Foreman` holds clipboard in `Arm_L` (`Zone C`, resting steady against chest); `Eyes = "SideEye_Squint"`, `Head` angles `L2` (`3/4` turn) tilting `-5°`.
- **`f011–015` (Step Turn to Viewer + Laugh Bob):** `2 f` blink (`f011–12`) bridges turn (`L2 -> L1 -> Front @f014`), `Torso` rocks backward `-9°` on vertical laugh bob (`f012–15`, `3 f` laugh hop).
- **`f016–034` (Quoted Lip-Sync + Fingerless Point Strike):** On quote onset (`f018`), `Mouth_Decal` switches to dynamic talk shapes (`Open_Teeth / Grin / O`); `Arm_R` shoots out horizontally (`Zone B` pointing mitt sweep `f027–33`, `SIMPLE_DEFORM +18°`), peaking **`+1 f` after `"never"` (`f033`)** while `Head` shakes left-right (`±6°`).
- **`f035–052` (Akimbo Transition Melt & Jab):** Without resting down, `Arm_R` bends smoothly inward landing knuckles onto right hip (`akimbo_scold`, `f038–42`), `Torso` leans `+12°` forward on `"single loaf!"` (`f047–52`, `+2 f` elbow flare `f050–52`).
- **`f053–060` (Smug Exit Drift):** `Eyes` lock `"Smug_Half"`, `Head` tilts `-4°` holding subtle breath oscillation (`2.1 px/f` flow).

### Example 3 — Physical Escalation List w/ Baton-Relay Prop (`2.50 s`, `75 f`)
*Neutral Line:* `"So he stacked bricks, chains, and two padlocks over the handle."` (`"bricks" @ f014`, `"chains" @ f034`, `"padlocks" @ f054`)
- **`f000–024` (Phase 1 `bricks`):** `Hero` leans forward `+14°` (`Arm_L + Arm_R` both cradle heavy brick card, staggered knee bend `2 f` absorb `@f014–16` as brick lands on ledge; `2 f` sweat tick `@f016`).
- **`f025–044` (Phase 2 `chains`):** `Arm_R` releases immediately (`f025–30`, looping around to snag hanging chain coil while `Arm_L` braces hip); swings heavy drape over vault handle (`f032–38`), chain links lag `+3 f` swaying downward (`f038–43`).
- **`f045–075` (Phase 3 `padlocks`):** `Hero` drops into crouch (`Leg_L/R` knee curve `135°`, `Head` grins wryly with `2 f` blink `f048–49`), hoists twin padlocks (`Arm_R` swings up `+1 f` ahead of `Arm_L` — asymmetric stagger!), snapping lock shut cleanly on `"padlocks"` (`f054`, `3 f` white impact ring + metallic glint sparkle `@f055–58`).

### Example 4 — Delayed `"You see,"` Reveal Hinge + `180°` Step Turn (`2.20 s`, `66 f`)
*Neutral Line:* `"You see, the vault wasn't trapping heat inside — it was a decoy safe."` (`"You see," @ f004–014`, `"decoy safe." @ f046–062`)
- **`f000–012` (Back-to-Front Pivot on `"You see,"`):** `Hero` starts turned `back` toward oven (`f000–004`), initiates **graded `4 f` turnaround (`back -> peek white disc @f006 -> 3/4 smirk @f008 -> front @f009`)**, timed to `"You see,"` breath pause (`250 ms` dip!).
- **`f013–030` (Expansive Deductive Sweep):** `Arm_L` stays hooked cleanly in apron pocket (`Zone C/D`), while `Arm_R` traces an upward-outward **`S-curve` palm presentation** (`shoulder first f014 -> elbow curve f016 -> mitten unfold f018`, `2 f` distal drag!), `Head` tilting `+8°` toward viewer.
- **`f031–048` (Blink Bridge into Reveal):** Smooth `3 f` slow squint-blink (`f033–35`) flips expression to `"Smug_KnowItAll"` (`f036`), `Arm_R` reverses arc inward flipping open false wooden panel door (`f044–49` `Ease-Out`).
- **`f049–066` (Payoff Freeze Contrast?):** Wait — `"decoy safe"` reveals empty blueprint cavity: `Arm_R` holds open latch with gentle `NOISE` breathe (`1.9 px/f`) while glowing `$1` interior light flickers gently (`0` freeze needed!).

### Example 5 — Deadpan Anti-Climax & Bookend Payoff (`2.40 s`, `72 f`)
*Neutral Line:* `"The thieves spent three days cutting in... only to find fresh sourdough."` (`"three days..." @ f000–032`, `"only to find" @ f036`, `"fresh sourdough." @ f052–68`)
- **`f000–032` (`Sublayer 2` High-Effort Exhausted Action -> Fatigue):** `Thief` hunched forward `+25°` (`Zone B`), `2`-handed blowtorch trembling in rhythmic `12 Hz` jitter (`1s` sparks cascading outward), heavy sweat droplets scrolling down temple (`f005–30`).
- **`f033–048` (`MOTIVATED_FREEZE` Bridge):** Vault door falls open (`f033–36`); `Thief`'s torch drops vertically to side (`f037–39`), **body locks into an intentional `16 f` deadpan shock freeze (`f040–055`, `<=1 px/f` limb delta!)**, eyes bugging wide (`Wide_Shock`) with mouth flat horizontal line (`"o"` -> straight deadpan).
- **`f056–072` (Soft Slump Payoff on `"fresh sourdough."`):** Right as VO hits `"fresh sourdough."` (`f056`), `Thief`'s posture deflates gently downward (`Torso` slumps `-6°`, `Arm_R` droops limp `Zone D`, `2 f` sad blink `f060–61`), steam puffs gently off golden bread loaf beside him while camera pulls softly outward into loop/EOF (`f072`).
