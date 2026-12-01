# Claude Handoff Part 1 — Exhaustive Analysis & Reasoning (`01`–`19`)

**Purpose:** Master reference of every verified finding from reverse-engineering Rick (`@RicksClips3000`) across videos `01`–`19`, explaining **why** our current `_gemini-pack` specs left our Blender renders feeling dull and providing full quantitative evidence for updating `_gemini-pack\`. All workspace files remain untouched; paired doc-by-doc patch instructions live in [`CLAUDE_HANDOFF_DOC_PATCHES.md`](file:///C:/Users/artem/OneDrive/Desktop/ModernVistaPrints-Claude-Handoff/rick-reference/_gemini-output/CLAUDE_HANDOFF_DOC_PATCHES.md).

---

## 1. Corpus Scope, Data Gaps & Measurement Pitfalls Uncovered

### 1.1 Exact Video Inventory
* **Analysed MP4s (`19/19` available):** `01_QlDPMzGmYac` through `19_eQR3pgMiUF0` (`1080x1920`, `30.00 fps`, `44100 Hz` stereo; lengths `34.43 s` [`18`] to `77.80 s` [`08`], median `63.17 s`), paired with `.info.json` and `.json3` captions `[MEASURED: 01–19]`.
* **Unavailable Videos:** `20_CJwgTrfrHL0` has `.info.json` and `.en-orig.json3` only (no `.mp4`). Newer videos `21`–`25` (`D:\AI\MVP-render\rick-new\`) were checked both sandboxed and unsandboxed and confirmed `MISSING_ON_DISK` `[MEASURED: filesystem scan]`. Any `_gemini-pack` claims exclusive to `#21`–`#25` (e.g., `#24` having 13 hard cuts, `#21–23` minor key tonics, `#21–25` `<250 Hz` bass share) remain **unverified** here and must stay clearly isolated from `01`–`19` rules.

### 1.2 Why Automated Measurement Tools Misled Earlier Passes (And How We Fixed It)
1. **Coarse-Grid FFT Blindness:** Integer pixel phase-correlation on `1/12`-scale frames quantizes displacement in `12 px/frame` steps, collapsing Rick's signature `2–6 px/f` micro-drifts to `0.0` (`40–70%` false "static" read). Switching to **4-frame parabolic subpixel FFT correlation** on a top-half background ROI (`0.125 px/f` resolution at 1080p, caption band masked) recovered true motion coverage (`85.0%` median `>=0.54 px/f`) `[MEASURED: 01–19]`.
2. **False Hard-Cut Triggers:** Thresholding frame-to-frame correlation (`corr < 0.65`) falsely fires on violent `50–235 px/f` whip-pans (`03 f1886` train crane-out, `12 f1689` beat hold -> fast pan `f1710–1735`), sudden prop/VFX reveals (`02 f764` cell floor cracks), and lightning flashes (`04 f1181/1219/1259`). Across 18 targeted spot checks on contact strips (`spotcheck_AB.jpg`, `spotcheck_CD.jpg`), we caught and corrected 4 mislabeled timeline rows (`02 f762`, `03 f1886`, `12 f1689`, `15 f1475`) and separated **true isolated 1–2 f cuts** (`6` across `19` videos) from kinetic whips and 5 f dissolves `[MEASURED: 01–19]`.
3. **Far-Band Tracker Blindness in `_gemini-pack`:** `rick-master-guide.md` (`L1052–1060`, `L1207`) explicitly admitted that trackers `L`/`D` only measured *slow far-band* moves (`push-in peak 1.9% W/f`, `pull-out peak 3.1% W/f`) and **"whip pans broke both solvers."** Dropping those broken high-speed whip intervals out of `RENDER_SPEC_v1.5.md` and `RULES_CLONE_v2.md` — combined with `v1.0 L79`'s literal ban (*"Never: whip pans as a default, full-frame slide wipes"*) and `MUSIC_findings-and-spec.md H6`'s *"At most 2 whooshes"* — is the **primary structural reason** our renders copy Rick's characters cleanly yet feel kinetically sluggish and "dull."

---

## 2. Camera Grammar & Kinetic Signature (`01`–`19`)

### 2.1 Subpixel Velocity & Moving-Time Profile
* **Active Moving Frames (`>=0.54 px/f`, matching `_gemini-pack`'s `0.05% W/f`):** Median **`85.0%`** (`Q25 = 81%`, `Q75 = 91%`, min `69.6%` in `11`, max `98.7%` in `18`) `[MEASURED: 01–19]`.
* **Sustained Glide (`>=2.0 px/f`):** Median **`71.0%`** (`Q25 = 58%`, `Q75 = 80%`, max `92.8%` in `18`) `[MEASURED: 01–19]`.
* **High-Speed Kinetic Bursts (`>=20 px/f`, i.e., `>=1.85% W/f`):** Median **`17.0%` of ALL frames** (`Q25 = 14%`, `Q75 = 21%`, max `30.2%` in `18`; only `0.8%` in dialogue-heavy `19`) `[MEASURED: 01–19]`.
* **1080p Speed Distribution:** Overall median **`4.90 px/f`** (`Q25 = 2.81`, `Q75 = 6.61`, max `12.99` in `18`), **`p90 = 28.5 px/f`** (`Q25 = 25.15`, `Q75 = 32.65`, peak `p90 = 43.3 px/f` in `03`/`15`), and isolated whip/dive spikes hitting **`123–235 px/f`** (`01 f1063` `123.1 px/f`, `02 f1387` `143.3 px/f`, `07 f451` `224.8 px/f`, `15 f805` `235.5 px/f`) `[MEASURED: 01–19]`.
* **Longest Static Holds (`<0.54 px/f`):** Median max-hold per video **`1.43 s` (`43 f`)**, `Q25 = 1.11 s`, `Q75 = 2.00 s` (`0.13 s` min in `18`). Mid-video holds `>1.0 s` *do* occur when framing readable UI/cards or deadpan gags (extremes: `5.97 s` on lottery grids `09 f959`, `3.57 s` in `11`, `2.97 s` in `10`) `[MEASURED: 01–19]`.

### 2.2 Five Recurring Choreography Recipes
1. **The `0–3 s` Two-Beat Hook Scale Flip (`18/19` videos):** Opens at `0.0 s` on VO word 1 in a locked/gently drifting tight shot (`MCU`/`MS`) framing an absurd focal prop (`01` hammering coaster, `02` pink paint, `06` forbidden button, `12` "FIRE EMPLOYEE" button, `14` soup frog), then fires a **`40–138 px/f` crane reveal or whip-pan at `0.9–2.5 s`** expanding stakes before `3.0 s` (`01 f7–51`, `02 f62–87`, `03 f51–92`, `12 f25–91`, `15 f43–74`) `[MEASURED: 01–19]`.
2. **Whip-Pan / Whip-Tilt Geography Bridges (`18/19` videos):** `10–25 f` S-curve (`ease-in-out`) horizontal or diagonal whips (`40–140 px/f`, often panning `dx = 44–132 px/f`) linking separate zones within one 3D stage (`03 f630–654` canyon whip, `05 f1414–1501` booth->wire->telegraph, `07 f1114–1226` poker table) `[MEASURED: 03, 05, 07]`.
3. **Projectile / Object-Follow Dives:** Camera accelerates with a thrown/fired hero object (`03 f51` train track, `04 f13–129` oil stream -> stern -> pirates, `04 f551` grappling hook, `07 f20–91` bullet-time ride, `15 f43–74` cannonball crashing through ship roof) `[MEASURED: 03, 04, 07, 15]`.
4. **Object-Anchored Portal Push-Throughs (`16/19` videos):** `20–37 f` accelerating push into a reflective/framed aperture — pocket mirror (`05 f368`), brass telescope (`05 f1601`), eye pupil (`07 f1311`), Polaroid (`08 f1267`), yellow handset (`09 f1485`), frosted window (`10 f1176`), trash rim (`11 f369`), peephole (`13 f660`), CRT glass (`02 f1387`) — swapping inside `3–17 f` into a wide exit reveal `[MEASURED: 02, 05, 07–13]`.
5. **Eased Deceleration Tails & Pre-Twist Pushes:** Fast whips use bell-curve acceleration (`ease-in-out`); push-in/pull-out reveals lock cleanly with an `ease-out` zero-jerk settle onto nouns/clues (`06 f1718` `0048`, `09 f1227` `$500`, `12 f1355` shoe scuffs), contrasting wider shockwave pull-outs (`01 f1831`, `05 f1857`, `15 f1790`) `[MEASURED: 01, 05, 06, 09, 12, 15]`.

---

## 3. Transitions & Retention Logic (`391` Events, `191` Scene Joins)

### 3.1 Full Visual Event vs Explicit Scene-Join Breakdown
| Category | All Events (`n=391`) | Explicit Scene Joins (`n=191`) | Durations & Motion Behaviour | Tag |
|---|---|---|---|---|
| **In-shot 3D swoop/whip/crane/track** | **`48.6%` (`190`)** | — *(uncut bridge)* | `14–90 f` (`0.47–3.00 s`); whips `10–25 f` (`40–235 px/f`) | `[MEASURED: 01–19]` |
| **Cross-dissolve** (incl. bloom/motion) | **`38.6%` (`151`)** | **`79.1%`** | `2–18 f`, **median `10.0 f` (`0.333 s`)**, IQR `5–12 f` (`n=97`) | `[MEASURED: 01–19]` |
| **Match cut / Portal / Iris** | **`6.6%` (`26`)** | **`13.6%`** | `3–17 f` object-aligned swap inside ongoing push/pull | `[MEASURED: 01–19]` |
| **Prop Wipe / Tear / Rip** | **`2.0%` (`8`)** | **`4.2%`** | `4–18 f` occlusion sweep (`138–186 px/f`: smoke, trees, paper) | `[MEASURED: 12, 15–17]` |
| **Isolated Hard Cut (`1–2 f`)** | **`1.5%` (`6`)** | **`3.1%`** | `1–2 f`; `0–2`/video in `01–19` (`01 f630/1053`, `14 f92`, `17 f840`, `18 f65`) | `[MEASURED: 01, 14, 17, 18]` |
| **Static Hold / In-shot VFX Pop** | **`2.6%` (`10`)** | — | `12–90 f` hold; `1–4 f` lightning/crack/impact VFX (`01`, `02`, `04`) | `[MEASURED: 01, 02, 04]` |

* **Why Motion + Dissolve Hides Seams:** In `19/19` videos, Rick begins camera movement **before** a dissolve completes (overlapping `5–12 f` smoothstep blends with ongoing pan/push/pull velocities `>=2 px/f`) `[MEASURED: 01–19]`. Static cross-dissolves feel slide-show-like; moving cross-dissolves feel continuous.
* **Retention Beat Cadence:** Across `01`–`19`, a major visual state change (speed burst `>=20 px/f`, scale flip, portal/dissolve, prop pop, or relight) fires every **`1.6–3.5 s`** (grand median **`2.75 s`** per video) alongside continuous `3.7–4.2 words/s` narration `[MEASURED: 01–19]`. Ranked #1–#10 consistency drivers: (1) uncut 3D bridges `19/19`, (2) whip bursts `>=40 px/f` `18/19`, (3) continuous `2–12 px/f` micro-drift `19/19`, (4) `0–3 s` prop->world flip `18/19`, (5) motion-overlapped dissolves `19/19`, (6) pre-cued/tight SFX `19/19`, (7) portals/match-cuts `16/19`, (8) doubter/escalation beats every `6–10 s` `17/19`, (9) `200–370 ms` pre-twist pause+dip `13/19`, (10) diegetic wipes/relights `9/19` `[MEASURED: 01–19]`.

---

## 4. Audio, Music & SFX Grammar (`01`–`19`)

* **Loudness & Speech Dominance:** Integrated mix **`-14.0` to `-15.1 LUFS`**, `LRA 1.7–2.3 LU` (`10`–`14`); VO runs almost non-stop at **`-15.31 dBFS` median** (`-14.76` to `-16.95 dBFS`, `0–4` pauses `>=200 ms` per video) `[MEASURED: 01–19]`.
* **Bed Dynamics (Confirmed Dynamic, NOT Flat):** Across `13` videos with measurable speech pauses (`200–370 ms`), pause bed median sits at **`-24.50 dBFS`** (`~9.2 dB` below VO median overall; `-18.65` to `-31.40 dBFS`) with **`7.60 dB` median swing** (`1.4–15.5 dB` across `8` multi-pause videos). Rick rides the underscore down `4–15 dB` right before twists (`06 59.93 s`, `09 16.85 s`, `12 13.25 s`, `15 40.21 s`) and swells into finales (`02 64 s`, `04 62 s`, `08 77 s`) without stopping across `18/19` videos `[MEASURED: 01–19]`.
* **SFX Layering & Pre-Cue Window (Crucial Correction):** Fast camera whips (`>35 px/f`), portals, and physical actions reliably carry layered whoosh + foley/impact transients (`8–25` peaks/min, spectral flux `z = 2.2–9.9`) — **NOT `0–2` whooshes/video**. Across `521` matched `_fast.json` events, SFX peak **`-127 ms` (`Q25`) to `+147 ms` (`Q75`)** around onset (**median `+13 ms`**, **`46.8%` pre-cued `<0 ms`**); across `198` verified table joins, **`Q25 = -110 ms`**, **median `+30 ms`**, `Q75 = +149 ms` (`42.9%` pre-cued `<0 ms`, `abs_med = 133 ms`). Whips/portals favor `-180` to `-20 ms` pre-cues; short dissolves favor `+15` to `+200 ms` arrival pops (`16`) `[MEASURED: 01–19; offset split INFERRED]`.
* **Instrumentation Contrast & Honest `[UNCERTAIN]` Boundaries:** Audible beds switch style to fit historical setting (`05` ragtime, `07` Western guitar, `08` minor synth/piano, `09` heist pluck, `15` pirate, `16` lute) rather than one synth/UK-garage palette `[INFERRED: heard in mp4s]`. Exact BPM (`ac = 0.025–0.101`, median `0.055`), exact key/mode tonics, bar loop lengths, and isolated SFX sub-layers cannot be reliably extracted from baked stereo `.mp4`s under nonstop VO `[UNCERTAIN]`.
