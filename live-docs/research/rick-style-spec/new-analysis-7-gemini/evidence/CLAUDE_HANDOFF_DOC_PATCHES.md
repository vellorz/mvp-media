# Claude Handoff Part 2 — Doc-by-Doc Patches & Build Rule Table (`_gemini-pack\`)

**How Claude Should Apply This Handoff:** Preserve `_gemini-pack\`'s existing physical-coherence, look, character-proportion, and caption rules (`v1.18–v1.34` rules `306–379`, which we did **not** refute). Append/revise **camera, transition, retention-pacing, and SFX/music sections** across the six target files below so the renderer stops building slow `5 f` linear dissolve slideshows and adopts Rick's full `01`–`19` kinetic + audio toolkit. Companion evidence & reasoning live in [`CLAUDE_HANDOFF_FINDINGS.md`](file:///C:/Users/artem/OneDrive/Desktop/ModernVistaPrints-Claude-Handoff/rick-reference/_gemini-output/CLAUDE_HANDOFF_FINDINGS.md) and [`SYNTHESIS.md`](file:///C:/Users/artem/OneDrive/Desktop/ModernVistaPrints-Claude-Handoff/rick-reference/_gemini-output/SYNTHESIS.md).

---

## 1. Surgical Patches by Target Document

### A. `rick-master-guide.md` (`v1.34 -> v1.35 addendum`)
1. **Remove outdated ban (`L79`) & update `L71–78` Join Table:**
   * **OLD (`L79`):** *"Never: whip pans as a default, full-frame slide wipes, zoom-blur, flash-to-white..."* and `L131`: *"no zoom (dolly only)."*
   * **PATCH:** Retire `L79` and `L131` *"no zoom"*. State that in `01`–`19`, **`48.6%` (`190/391`) of all beat changes are uncut in-shot 3D moves** (including `10–25 f` whip-pans/tilts at `40–140 px/f`, projectile dives `04 f13`/`07 f20`/`15 f43`, and `>20 px/f` bursts comprising `17.0%` median of runtime) `[MEASURED: 01–19]`. Explicitly permit **diegetic foreground wipes/tears** (`4.2%` of scene joins: `15 f535`, `16 f145/175`, `17 f1141`, `12 f858`) and **whiteout bloom dissolves** (`06 f1440–1456`, `08 f1955`) `[MEASURED: 06, 08, 12, 15–17]`.
2. **Qualify Dissolve Share & Duration (`L71`, `L74–75`, `L823–825`):**
   * **OLD:** `~85%` of joins; `v1.0` `2 f` push-through (`L75`), `v1.3` median `8 f` (`L825`).
   * **PATCH:** Across all `191` explicit scene joins in `01`–`19`, cross-dissolves are **`79.1%`** (`38.6%` of all `391` beats), with median **`10.0 f` (`0.333 s`, IQR `5–12 f`, max `18 f`)** `[MEASURED: 01–19]`. Match/portal/iris joins account for **`13.6%` (`26/191`)** using **`3–17 f`** swaps inside ongoing pushes (`05 f1601`, `07 f1311`, `10 f1579`, `16 f616`) `[MEASURED: 05, 07, 10, 16]`. True `1–2 f` hard cuts are only `3.1%` (`6/191`, `0–2`/video) in `01`–`19`; flag `#24`'s `13` hard cuts as `[UNVERIFIED_IN_THIS_RUN: #21–25 missing on disk]`.
3. **Replace Far-Band Camera Speed Table (`L1052–1060`) & Disclosure (`L1207`):**
   * **OLD (`ag` table):** Slow push peak `1.9% W/f`, pull peak `3.1% W/f`, orbit/pan `0.29% W/f` (because `S1/S2` & `L/D` broke on whip-pans, `L1207`).
   * **PATCH:** Add full-frame velocity targets (`4 f` subpixel FFT across `01`–`19`): median **`4.90 px/f`**, **`p90 = 28.5 px/f`** (`~2.6% W/f`), **`17.0%` frames `>=20 px/f`**, peak whip/dive spikes **`123–235 px/f` (`11–22% W/f`)**; `0–3 s` hook requires tight `0–1.5 s` prop hold/push followed by a **`>=40 px/f`** scale flip by `<=2.5 s` (`01 f7`, `02 f62`, `12 f25`) `[MEASURED: 01–19]`.
4. **Update Sound Summary (`L60–61`, `L139–140`):** Ensure `v1.0`'s *"constant ~20 dB under, sparse SFX, no silence"* text carries an explicit `[RETIRED — see MUSIC_findings-and-spec + 01–19 pause swing & 6–14+ whoosh/video]` banner.

### B. `RULES_CLONE_v2.md`
* **Rule `134 / 182 / 302` (`L21`, `L54`, static holds):** Keep `>=85%` moving frames (`>=0.54 px/f`; verified `85.0%` median across `01`–`19`), **but drop** *"never fully still over 1 s except ending hold."* Replace with: median max still hold **`1.43 s` (`43 f`)**, normal cap `<2.0 s` (`60 f`), rare deadpan/chart hard cap `<=6.0 s` (`09 f959` `5.97 s`) `[MEASURED: 01–19]`.
* **Rule `137 / 180 / 181` (`L22`, joins):** Update dissolve duration band to **`5–15 f` (`median 10 f` / `0.333 s`, IQR `5–12 f`)** with moving camera overlap `[MEASURED: 01–19]`; retain `#24` hard-cut exception strictly as `[#21–25 UNVERIFIED]` and state `<=2` hard cuts/video (`3.1%` scene joins) for `01`–`19` style `[MEASURED: 01–19]`.
* **Rules `303–305` (`L55–57`, camera):** Add a **Whip/Crane Kinetic Class** (`10–25 f`, `40–140+ px/f`, `S-curve` `ease-in-out` + `ease-out` settle, targeting `12–25%` of total frames `>=20 px/f` and `p90 >=25 px/f`) so renders do not fall back to uniform `2–3 px/f` drifts `[MEASURED: 01–19]`.

### C. `RENDER_SPEC_v1.5.md`
* **Core Finding 1 (`L4`) & Section E (`L29`, Camera):** Update dissolves median `8 f` -> `10 f`; add mandatory **kinetic speed budget** (`40–55%` of beat transitions via uncut 3D camera bridges; `12–25%` of frames `>=20 px/f`; state-change cadence **`1.6–3.5 s`**, median `2.75 s`; `0–3 s` hook flip `>=40 px/f` by `<=2.5 s`) and **portal/wipe quota (`10–18%` of scene joins)** `[MEASURED: 01–19]`.
* **Section F (`L31`, Music):** Change *"electronic/loop 80–100 BPM, minor (D minor most often)"* note to state `[INFERRED — unverified in 01–19 under continuous VO]` and note that `01`–`19` match instrumentation to **historical/story setting** (`05` ragtime, `07` Western guitar, `15` pirate, `16` lute) rather than one fixed synth patch `[INFERRED: heard in mp4s]`.
* **Section G (`L33`, Scorecard):** Add numeric pass gates `R01–R13` below.

### D. `MUSIC_findings-and-spec.md` & `MUSIC_INFERENCE.md`
* **Retire H6 (`MUSIC_findings-and-spec.md L147` & `L93`) and Revise H3 (`L144`):**
  * **OLD H6:** *"No whoosh on ordinary joins. At most 2 per video..."* -> **NEW:** Expect **`6–14+` whoosh/motion SFX per video**, synced cleanly to every fast whip (`>35 px/f`), crane dive, and object portal `[MEASURED: 01–19]`.
  * **OLD H3:** *"Action SFX land 0 to 2 frames after the picture event, never before it."* -> **NEW:** SFX peaks span **`-127` to `+149 ms` (`-3.8` to `+4.5 f`)**, with **`43–47%` pre-cued `<0 ms`** (especially whip whooshes `-180` to `-20 ms` leading peak velocity, while short dissolves trigger `+15..+200 ms` arrival pops) `[MEASURED: 01–19; split pattern INFERRED]`.
* **Pause Bed & Dynamic Swing Clarification:** Add `01`–`19` speech-pause measurements (`-24.50 dBFS` median bed = `~9.2 dB` below `-15.31 dBFS` VO median; `7.60 dB` median swing; deliberate `4–15 dB` twist dips in `13/19` videos like `06 59.93 s`, `09 16.85 s`, `12 13.25 s`, `15 40.2 s`), reconciling stem-separator `14–18 dB` voice-to-music estimates vs direct pause-window readings `[MEASURED: 01–19]`.
* **Update `MUSIC_INFERENCE.md` (`L8–9`):** Clarify that *"soft synth pads and plucks / UK garage"* is an **owner-style target** (`L11`), whereas Rick `01`–`19` actually vary genre by era/setting `[INFERRED: heard in mp4s]`, and mark BPM/key/bar length `[UNCERTAIN]` when VO runs continuously (`ac <= 0.101`).

### E. `05_gap-report.md`
* **Add New Diagnostic Section ("Why Our Renders Feel Dull vs `01`–`19` Kinetic Spec"):**
  * Explains why hitting `BF` average shot length (`3.65 s`) was not enough: `05_gap-report.md` lists our median camera speed at `2.45–3.34 px/f` (`Dresden/Salzburg`), `50%` shots `>4 s`, uniform `5 f` linear dissolves, `5.65 dB` bed range, and low SFX counts — directly caused by following `v1.0` bans and the crippled `far-band` camera table. Adding the `01`–`19` targets (`4.90 px/f` med, `28.5 px/f` `p90`, `17%` `>=20 px/f` whips, `48.6%` uncut 3D swoops, `17.8%` portals/wipes, `2.75 s` event cadence, and `-127..+149 ms` whooshes) closes the kinetic gap.

---

## 2. Ready-to-Embed Numeric `RULE TABLE` (`R01`–`R13`)

|id|Build Rule|Numeric Value / Range|Evidence|Tag|Conf.|Automated Verification Check|
|---|---|---|---|---|---|---|
|R01|Active camera motion share|`>=80%` frames `>=0.54 px/f` (target `85–95%`)|`01–19` med `85.0%` (`04` `94.1%`, `12` `93.8%`)|`[MEASURED: 01–19]`|High|4f subpixel FFT shift `>=0.54 px/f` share|
|R02|Whip/crane kinetic budget|`12–25%` frames `>=20 px/f`; `p90 >=25 px/f`|`01–19` med `17.0%`, `p90=28.5` (`03 f630`, `15 f799`)|`[MEASURED: 01–19]`|High|Share of frames `>=20 px/f` & 90th pct speed|
|R03|Max continuous still hold|`<2.0 s` (`60 f`) typical; hard cap `<=6.0 s`|`01–19` med `1.43 s` (`09 f959` `5.97 s` max)|`[MEASURED: 01–19]`|High|Max consecutive run `<0.54 px/f`|
|R04|Retention beat cadence|State change every `1.6–3.5 s` (med `2.75 s`)|`01` `2.1 s`, `05` `1.6 s`, `10` `2.3 s`, `16` `1.95 s`|`[MEASURED: 01–19]`|High|Med/max gap between joins or `>=20 px/f` peaks|
|R05|Hook (`0–3 s`) scale flip|`0–1.5 s` tight/hold -> `>=40 px/f` crane/whip `<=2.5 s`|`01 f7–51`, `02 f62–87`, `03 f51–92`, `12 f25–91`|`[MEASURED: 01–03,12]`|High|Peak `spd>=40 px/f` & scale change in `f15–90`|
|R06|In-shot 3D swoop ratio|`40–55%` of visual beats via uncut camera move|`190/391` (`48.6%`, `01–19`)|`[MEASURED: 01–19]`|High|Uncut kinetic peaks / total visual beat events|
|R07|Dissolve width & overlap|`5–15 f` (med `10 f / 0.33 s`), camera moving|`n=97` dissolves: IQR `5–12 f` (`06 f1137`, `15 f1473`)|`[MEASURED: 01–19]`|High|Blend width fit + edge `spd >=2 px/f` check|
|R08|Portal / prop-wipe quota|`10–18%` scene joins (`>=2` per `60 s`)|`34/191` (`17.8%`; `05 f1601`, `16 f145/616`)|`[MEASURED: 01–19]`|Med|Shot-list quota of portals/irises/prop-wipes|
|R09|Hard-cut rarity cap|`<=2` isolated `1–2 f` cuts/video (`<5%` joins)|`6/191` (`3.1%`; `01 f630`, `14 f92`, `17 f840`)|`[MEASURED: 01,14,17,18]`|High|Isolated `1–2 f` `corr<0.55` (excl. VFX flashes)|
|R10|Camera easing curves|`ease-in-out` whips/dives; `ease-out` settles|`02 f61`, `05 f1439`, `06 f1718`, `15 f43`|`[MEASURED: 02,05,06,15]`|High|Velocity profile fit (bell curve vs zero-jerk tail)|
|R11|SFX-to-join transient window|`-130..+150 ms` (`-4..+4.5 f`), `43%+` pre-cued|`n=521` `-127..+147 ms`; `n=198` `-110..+149 ms`|`[MEASURED: 01–19]`|High|Spectral flux `z>=2.2` offset vs join/whip ms|
|R12|Loudness & VO-to-bed delta|`-14.0..-15.1 LUFS`; VO `-15.3`, bed `-24.5 dB`|`01–19` VO `-15.31 dBFS`, pause bed `-24.50 dBFS`|`[MEASURED: 01–19]`|High|`ebur128` LUFS + speech-masked pause `p20` RMS|
|R13|Dynamic bed swing & twist dip|`>=6–15 dB` pause range; dip `4–15 dB` pre-twist|`01–19` med `7.60 dB` (`12 13.25 s`, `15 40.2 s`)|`[MEASURED: 01–19]`|Med|`max-min` `p20_db` across speech pauses|

---

## 3. Claude Integration Checklist (Do In This Order)
1. **Verify SHA256s & Preserve Unrefuted Rules:** Leave `RULES_CONSOLIDATED.md` `306–379` (physical coherence, skins, body rigs, captions, shadows) intact; append/revise only **camera, joins, pacing, and SFX/music** rules.
2. **Patch `rick-master-guide.md` -> `v1.35`:** Add top contradiction notice (retiring `L79` whip/wipe bans, `L131` *"no zoom"*, and `L1052–1060` slow-only speed ceiling), update join percentages (`48.6%` uncut vs `79.1%` scene-join dissolves at `10 f` med), and tag `#21–25`-only claims as `[UNVERIFIED_IN_01-19_PASS]`.
3. **Update `RULES_CLONE_v2.md`, `RENDER_SPEC_v1.5.md`, `MUSIC_findings-and-spec.md`, `MUSIC_INFERENCE.md` & `05_gap-report.md`:** Embed `R01–R13`, swap H3/H6 for `-127..+149 ms` pre-cued `6–14+` whoosh density, and update Blender camera generator scripts to emit `10–25 f` S-curve whip bridges + object portals instead of linear `5 f` dissolves.
4. **Update Check-Probes:** Upgrade optical-flow probe from `1/12` quantized / far-band-only to **4-frame subpixel FFT + `>=20 px/f` kinetic check (`R02`)**, ensuring whip-pans trigger kinetic pass rather than hard-cut false errors (`R09`).
5. **Re-Read `#21–#25` Once Restored to Disk:** Before locking `#24` hard-cut counts or minor-key tonic defaults as permanent rules, re-run this exact pipeline on `D:\AI\MVP-render\rick-new\` to separate true late-era shifts from old cut-detector false positives.
