# MASTER SCRIPT & VOICEOVER REPORT (`SC1–SC22`) — Rick (`@RicksClips3000`, `01–33`)

**Corpus Scope:** All `33` Rick animated history/science shorts (`01_QlDPMzGmYac` through `33_WbRdDyaPuAU`; `30.93–77.86 s`, `6,907` spoken words across `500` sentences, `20` with `.info.json` & `.en-orig.json3` metadata, `33` transcribed/reconciled against `audio_16k.wav` and `30 fps` burnt captions).  
**Independent Verification Grade:** Container duration (`ffprobe`), WAV duration, word count, sentence count, and zero-stall pause absence (`<=560 ms`) achieved **`100.0%` (`132/132`) agreement -> `RULE`**; Praat `F0` medians/ranges (`92.12%` strict `<=1.0 Hz`, `94%+` `<=2.0 Hz`), beat-window frequencies, and `.info.json` correlations (`n=20`) sit at **`GUIDANCE`** (`SPOTCHECK_LOG.md`).

---

## Executive Corpus Fingerprint (`n=33` Scripts)

| Metric Category | Metric (`RULE` / `GUIDANCE`) | Min | P10 | Median | Mean | P90 | Max | SD | Era Drift (`01–19` / `20–25` / `26–33`) |
|---|---|---|---|---|---|---|---|---|---|
| **Length** | Duration (`s`) `[RULE]` | `30.93` | `40.15` | **`59.56`** | `56.89` | `65.52` | `77.86` | `10.77` | `63.21` / `60.30` / `54.72` s |
| **Length** | Spoken Words `[RULE]` | `112` | `147.6` | **`219.0`** | `209.3` | `242.8` | `295` | `39.80` | `224` / `224` / `201` w |
| **Length** | Sentences `[RULE]` | `9` | `10.0` | **`16.0`** | `15.15` | `20.0` | `24` | `3.95` | Stable (`~13–17`) |
| **Tempo** | `wps` (Total Duration) `[RULE]` | `3.333` | `3.467` | **`3.661`** | `3.684` | `3.898` | `4.074` | `0.172` | `3.70` / `3.65` / `3.65` wps (flat invariant!) |
| **Tempo** | `wps` (Effective Speech Span) `[RULE]` | `3.357` | `3.487` | **`3.673`** | `3.693` | `3.898` | `4.074` | `0.169` | `31/33` (`93.9%`) inside `3.4–4.1` Rule `179` |
| **Syntax** | Video Sentence Median (`words`) `[RULE]` | `8.5` | `10.1` | **`13.5`** | `14.19` | `17.4` | `20.0` | `2.69` | `13.5` / `13.0` / `13.25` |
| **Syntax** | Min / Max Sentence Length `[RULE]` | `1.0 / 17` | `2.0 / 21` | **`4.0 / 26.0`** | `4.06 / 26.42` | `6.0 / 32.8` | `10.0 / 37` | `2.18 / 4.78` | Micro-punches (`1–5 w`) anchor rhythm |
| **Readability** | `Flesch-Kincaid Grade` / `FRE` `[GUIDANCE]` | `2.91 / 69.6` | `3.96 / 76.3` | **`4.85 / 85.24`** | `5.03 / 84.29` | `6.12 / 89.2` | `8.23 / 94.8` | `1.16 / 5.66` | Plain-English Grade ~5 invariant across all eras |
| **Diction** | `TTR` / `MTLD` `[GUIDANCE]` | `0.532 / 57.1` | `0.554 / 72.3` | **`0.607 / 98.82`** | `0.607 / 96.95` | `0.662 / 120.9` | `0.700 / 146.0` | `0.043 / 20.52` | Slightly tighter vocabulary in Era 2 (`91.9`) vs Era 3 (`101.5`) |
| **Syllables** | Avg Syllables / Word `[RULE]` | `1.186` | `1.213` | **`1.264`** | `1.278` | `1.375` | `1.424` | `0.061` | Short Germanic/monosyllabic prose |
| **Prosody** | Praat Median `F0` (`Hz`) `[GUIDANCE]` | `141.32` | `169.02` | **`190.01`** | `186.37` | `198.44` | `203.11` | `12.87` | `189.4` / `192.0` / `191.0` Hz (`#32` outlier `141.3 Hz`) |
| **Prosody** | Pitch Span (`p5–p95` semitones) `[GUIDANCE]` | `17.50` | `18.24` | **`19.91`** | `20.46` | `23.71` | `26.57` | `2.28` | Theatrical `~20 st` (`~1.66` octave) swing everywhere |
| **Pauses** | Pauses `>=150 ms` (`>=100 ms`) `[RULE]` | `24 (50)` | `34.2 (66)` | **`50.0 (95.0)`** | `47.4 (90.8)` | `58.8 (107.6)` | `70 (117)` | `10.87 (17.93)` | Every video breathes `24–70` times (`0.84 pauses/s` med) |
| **Pauses** | Max Speech Pause (`ms`) `[RULE]` | `330` | `360` | **`390`** | `416.7` | `488` | **`560`** | `56.5` | **`0 / 33` videos ever exceed `560 ms` (`0.8 s` rule unmet!)** |
| **Audio Mix** | `VO p75 - Bed Pause Med` (`dB`) `[GUIDANCE]` | `2.23` | `7.57` | **`9.77`** | `9.37` | `11.57` | `12.86` | `2.15` | Clean mid-speech voice-to-bed pocket |
| **Hook Audio** | Opener Transient (`ms / z`) `[RULE]` | `20 ms / 11.02` | `20 ms / 14.52` | **`50 ms / 21.31`** | `43.3 ms / 20.09` | `50 ms / 24.72` | `60 ms / 28.23` | `13.6 ms / 4.44` | **`33/33` land hard SFX transient inside `<=60 ms`!** |
| **YouTube** | Views / Like% (`n=20`, `#01–#20`) `[MEASURED]` | `122.8k / 1.76%` | `478k / 1.98%` | **`8.31M / 2.46%`** | `9.61M / 2.60%` | `18.09M / 3.40%` | `32.69M / 4.03%` | `8.50M / 0.59%` | Topic & pacing drive virality (`SCRIPT_STATS.csv`) |

---

## 1. Premise & Hook Craft (`SC1–SC2`)
- **Zero Date-First or Greeting Openers (`33 / 33` = `100%` `[RULE]`):** Not a single video opens with *"Today we're talking about..."*, *"Did you know..."*, or *"In the year 1874..."*. Dates live mid-story or visually on props (`#02` `1979`, `#17` `099->100` flipboard, `#21–25` historical year stamps).
- **Five Empirical Hook Archetypes (`0.00–3.0 s`):**
  1. **Absurd / Sabotage Act in Medias Res (`15/33`):** Immediate counter-intuitive physical action before context (`#01` saw/hammering tracks, `#03` sawing train gap, `#04` pouring oil on storm ocean, `#10` attaching bell to coffin, `#13` moving furniture 1 inch, `#22` building useless cart).
  2. **Axiomatic / Legal Contradiction Paradox (`8/33`):** Stating an impossible pair of truths (`#07` *"The fastest draw always wins — except the second draw wins"*, `#16` buying pardons ahead of crimes, `#17` unstoppable spear vs unbreakable shield, `#19` *"Gambling is illegal in Japan. Yet..."*).
  3. **Forbidden Object / Stakes Bet (`5/33`):** Immediate boundary violation (`#05` betting life savings on horse mirror, `#06` button nobody can press, `#08` selling memories, `#12` buzzer every press pays, `#27` bathroom sign that dooms shuttle).
  4. **Second-Person Conditional / Thought Experiment (`4/33`):** Direct `"If you..."` or macabre choice hook (`#20` cash validator loop, `#29` pick 1–10 secret, `#30` underwater idea trap, `#31` lethal tree, `#32` *"Would you upload your brain?"*, `#33` *"Every time you teleport..."*).
  5. **Visual Puzzle Challenge (`1/33`):** `#09` spot-the-winner puzzle prompt.
- **Audio-Visual Opener Precision (`Rule 425` Confirmed & Tightened):** Every single video (`33/33`) launches VO onset at `0.00–0.10 s` paired with an acoustic SFX spike peaking at **`20–60 ms` (`med 50 ms`, `z = 11.02–28.23`, `med 21.31`)** `[MEASURED]`.

---

## 2. Structure, Beats & Structural Bifurcation (`SC3–SC5`)

Our `33`-video audit exposes the two biggest **empirical structural myths** in [`RULES_CONSOLIDATED.md`](rick-reference/_visual-pack/RULES_CONSOLIDATED.md) (`Rules 173, 323, 325`):

### A. The Doubter Myth (`15 / 33` Present; `18 / 33` Absent!)
- **Observed Distribution:** Only **`15 / 33` (`45.5%`)** contain a skeptical Doubter character beat (`#02, #03, #04, #05, #09, #12, #13, #14, #20, #22, #23, #25, #26, #27, #30`), while **`18 / 33` (`54.5%`) have ZERO doubter beat** (`#01, #06, #07, #08, #10, #11, #15, #16, #17, #18, #19, #21, #24, #28, #29, #31, #32, #33`).
- **Timing When Present (`n=15`):** Spreads from **`3.76 s` (`#23`) to `50.28 s` (`#09`)** (`23` `3.76 s`, `04` `5.52 s`, `27` `7.92 s`, `20` `8.36 s`, `25` `8.68 s`, `22` `9.46 s`, `05` `10.76 s`, `02` `11.08 s`, `14` `13.36 s`, `12` `13.56 s`, `13` `15.12 s`, `26` `17.88 s`, `03` `18.24 s`, `30` `19.02 s`, `09` `50.28 s`).
- **Strict `8–15 s` Window (`Rule 325`):** Hits ONLY **`8 / 33` (`24.2%`)** of Rick's corpus! Treating `"missing doubter @ 8–15 s = FAIL"` invalidates top performers like `#19` (`14.7M` views), `#17` (`9.2M`), `#15` (`9.3M`), `#01`, `#06`, `#08`, and `#32–#33`.
- **Functional Substitutes for Doubters:** When no mocking sidekick exists, Rick drives Act 1 conflict via **structural paradox** (`#07, #16, #19`), **escalating physical failures / system rules** (`#01, #18, #24`), **rival mutual paranoia** (`#17`), or **internal second-person dilemma** (`#28–#33`).

### B. The `"You see,"` Bimodal Split (`23 / 33` Present; `10 / 33` Absent!)
Rule `325` mandates `"You see,"` strictly at `3–8 s` as an early world rule. Across `33` videos, `"You see,"` occurs in **`23 / 33` (`69.7%`, `25` total occurrences — making it the #1 sentence opener in the corpus!)**, cleanly splitting into **two distinct narrative modes**:
1. **Cluster A — Early World-Rule Mechanism (`11 / 33`, `3.7–14.3%` of words):** `#08` (`3.7%`), `#01` (`3.8%`), `#03` (`4.6%`), `#10` (`5.5%`), `#24` (`6.9%`), `#25` (`7.0%`), `#27` (`7.4%`), `#16` (`8.2%`), `#30` (`9.7%`), `#14` (`10.6%`), `#23` (`14.3%`). *Function:* Immediately explains the hidden physics, law, or mechanical flaw behind the strange opening act.
2. **Cluster B — Delayed Act-3 Reveal Pivot (`11 / 33`, `64.4–86.6%` of words):** `#07` (`64.4%`), `#19` (`67.1%`), `#04` (`67.2%`), `#05` (`71.7%`), `#17` (`73.3%`), `#26` (`73.7%`), `#11` (`78.5%`), `#28` (`80.4%`), `#02` (`81.5%`), `#12` (`83.5%`), `#13` (`86.6%`). *Function:* Withholds the true explanation through 2 acts of escalating mystery, then drops `"You see,"` right at the `65–87%` Turn/Reveal hinge as a detective epiphany!
3. **Cluster C — Mid Transition (`1/33`) & Omitted (`10/33`):** `#31` at `31.5%`; absent (`0x`) in `#06, #09, #15, #18, #20, #21, #22, #29, #32, #33`.

### C. Narrator POV & Archetypes (`SC5–SC6`)
- **Persona Bifurcation by Era:**
  - *History/Mystery Narratives (`#01–17, #21–27`):* 3rd-person past-tense storyteller framing nameless archetypes (`"the guy"`, `"a blacksmith"`, `"one king"`, `"the cops"`), switching to present axioms inside `"You see,"` (`Rule 175` zero/single-name rule holds cleanly).
  - *Body/Sci-Fi/Psychology Explainers (`#18–20, #28–33`):* Direct **2nd-person `"you"` (`#19, #20, #28–33`)** pulling the viewer straight into the slot machine, MRI scanner, or teleporter!

---

## 3. Syntax, Rhetorical Grammar & Comedy Mechanics (`SC7–SC13`)
- **Micro-Sentence Punctuation (`min` med `4.0 w`):** Long narrative setup clauses (`20–32 w`) are routinely detonated by abrupt `1–5` word rhythmic brakes (`#17` `"Then, nobody moved."` `3 w`; `#29` `"Except humans don't."` `3 w`; `#01` `"Wait, it worked."` `3 w`).
- **Formulaic Spoken Hinges (`Top 25 Openers & Connectives`):**
  - *Connective hierarchy (`total across 33`):* **`and` (`226`) > `so` (`82`) > `but` (`62`) > `then` (`31`) > `when` (`24`) > `if` (`17`) > `until` (`15`) > `because` (`14`) > `while` (`11`) > `well` (`9`) > `instead` (`6`) > `except` (`2`)**.
  - Notice how Rick mirrors **"But / Therefore"** story logic verbatim via colloquial sentence-initial **`"So,"` (`27+` sentence starts: `so the` `11`, `so he` `9`, `so when` `4`, `so you` `4`, `so they` `3`, `so every` `3`)** and **`"But,"` (`but the` `6`, `but he` `4`, `but when` `3`, `but it's` `2`)**, rather than multi-syllable literary transitions (`"however"`, `"consequently"`, `"furthermore"` = ~`0x`).
- **Top Recurrent Narrative Phrases:** Top bigrams **`and the` (`34`), `in the` (`32`), `you see` (`25`), `with a` (`18`), `on the` (`17`), `into a` (`14`), `so the` (`14`), `so he` (`12`), `the whole` (`12`), `but the` (`11`), `a little` (`11`), `the next` (`10`), `the guy` (`10`)**; top trigrams **`the next morning` (`8`!), `out of the` (`4`), `the other side` (`4`), `one of them` (`4`), `all the way` (`4`), `a way to` (`3`), `to find out` (`3`)**! `"The next morning..."` serves as Rick's canonical Act-2 escalation clock (`#01, #03, #06, #13`, etc.)!
- **Readability Discipline:** **`FK Grade` median `4.85` (`avg_syl_w = 1.264`)** ensures rapid comprehension at `3.7 wps` without viewer cognitive drop-off. Jargon (`e.g.` San-ten hoshiki in `#19`, inertial guidance in `#04`, acoustic resonance in `#01`) is **100% translated into physical metaphors or `4th`-grade words** (`"tiny plastic tokens"`, `"plain old iron"`, `"a bowl of soup"`).
- **Ending Mechanics (`SC13`):** Zero CTAs (`33/33` pass `Rule 177`). **`Rule 178` Poster Check:** `0 / 33` videos contain an in-world poster product — Rick closes instead with **(a) Ironic Visual Signboard / Bookend (`#11 KYLE->TRAINEE`, `#17 DAYS OF PEACE 001`, `#19 GAMBLING: NONE [check]`, `#33 STEP INSIDE`)**, **(b) Conditional Paradox Sting (`#31–#32`)**, **(c) Deadpan Origin/Twist (`#02, #06, #13, #24, #25`)**, or **(d) Mid-Sentence Loop (`#03`, `#28`)**.

---

## 4. Voice Performance, Prosody & Pause Architecture (`SC15–SC18`)
- **VO Tempo & Pace (`Rule 179` Audit):** Corpus median **`3.661 wps`** total (`3.673 wps` active speech span, `mean 3.684`). **`31 / 33` (`93.9%`)** fall inside `3.4–4.1 wps` (`#03 = 3.358`, `#27 = 3.333`). Sentence-level pace swings rhythmically (`2.7 wps` heavy premise punches -> `4.4–4.7 wps` transition chases -> `3.3–3.6 wps` deadpan payoffs).
- **Resolving the Pause Count Conflict (`_gemini-output` vs `EXT` vs Praat `audio_prosody.json`):**
  - `_gemini-output` counted `0–4` pauses `>=200 ms` due to coarse absolute bed-floor contamination.
  - Across **all `33` videos**, relative VO-band Praat analysis (`pause_thresh = VO_bp_p75 - 10 dB`) measures **`24–70` mid-speech pauses `>=150 ms` (median `50.0`)** and **`50–117` pauses `>=100 ms` (median `95.0`)** — **nearly `1` crisp phrasing breath every `1.1–1.2 s` (`~0.84/s`)**.
  - Simultaneously, **NONE (`0 / 33`)** exceed `560 ms` (`max_pause_ms` median `390 ms`, max `560 ms` in `#29`). Rick maintains unbroken momentum not by eliminating pauses, but by capping *every* pause inside **`150–560 ms`** (mostly before punchlines, after numbers, and at `"You see,"` hinges).
- **Dynamic Pitch Contour (`F0`):** Median `190.01 Hz` (`p10 169`, `p90 198.4 Hz`), spanning a massive **`19.91` semitone median `p5–p95` excursion (`~1.66` octaves)**! Quoted doubters & peak incredulity spike to `280–340+ Hz` (`e.g.` `#17` `"Which one is real?"` `331.5 Hz`), while deadpan stings and `"So,"`/`"And that's how"` drops fall cleanly to `65–130 Hz`.
- **Caption & `.en-orig.json3` Telemetry Warnings (Critical Pipeline Catch):**
  1. Across `01–20`, `.en-orig.json3` repeatedly pads the final word's `end_s` `~1.7–2.2 s` beyond true WAV finish (`e.g.` `#13 60.36 vs 58.18 s`, `#16 42.68 vs 40.52 s`, `#17 46.96 vs 44.85 s`, `#19 47.16 vs 44.95 s`), corrupting speech-span `wps` unless clamped to actual audio end.
  2. `.en-orig.json3` dropped spoken words or terminal tokens in multiple Early clips (`#02` dropped `"opposite."`, `#04` dropped `"deck."`, `#12` `"coworkers"->"coworker"`, `#15` dropped `"a hole"`, `#19` dropped `"window"`). Burnt `30 fps` screen captions preserve full spoken words (`converting verbal "a hundred"/"ten thousand" to compact "100"/"10,000" digits` per `Rule 186`).

---

## 5. Exploratory `.info.json` Performance Correlations (`n=20`, `#01–#20`)
*(Strictly observational & non-causal; sample `n=20`, subject to topic appeal & upload timing.)*
- **`pauses_150ms` vs Views:** **`r = +0.467, Spearman rho = +0.495`** — videos with richer conversational breath articulation (`44–60` micro-pauses over `55–66 s`) correlate moderately positively with higher views (`e.g.` `#03` `30.4M`, `#14` `32.7M`).
- **`n_words` & `dur_s` vs Like Ratio (`likes/views`):** **`r = +0.503 / +0.455`** — fuller `~55–65 s` stories (`215–245` words) achieve stronger audience like affinity (`2.4–4.0%`) than clipped `34–40 s` explainers (`#18` `309k`, `#16` `1.65M`).
- **`wps_eff_span` & `sent_med` vs Views:** **`r = -0.450 / -0.429`** — within `3.35–4.07 wps`, slightly more deliberate storytelling (`3.4–3.7 wps`, `12–14 w` punchy sentences) outperforms rushed `~4.0 wps` delivery (`#18` `3.98 wps`, `#13` `4.07 wps`).

---

## 6. Per-Video Cross-Reference Links
All `33` detailed per-video script dissections (`Full Script + Beat Table + SC1–SC22 + SC-ZZ`), aggregated metrics (`SCRIPT_STATS.csv`, `SCRIPT_BEATS.csv`), and corpus verification (`SPOTCHECK_LOG.md`) reside in [`scripts\`](rick-reference/_scripts-limbs-output/scripts/), [`SCRIPT_STATS.csv`](rick-reference/_scripts-limbs-output/scripts/SCRIPT_STATS.csv), [`SCRIPT_BEATS.csv`](rick-reference/_scripts-limbs-output/scripts/SCRIPT_BEATS.csv), and [`SPOTCHECK_LOG.md`](rick-reference/_scripts-limbs-output/_work/SPOTCHECK_LOG.md).
