# Part 2 Addendum — Timings, Camera, Joins & Audio for `21–25` vs `01–19` & Nov 26 Rules

*Reliability Grades:* Built from caption-masked upper-`60%` `3x3` tile-median `4f` subpixel FFT (`motion_4f_1080`), audio spectral/pause analysis, frame-by-frame `.mp4` timeline logging across all `5` newest shorts (`21–25`, `94` total shots/beats, `67` explicit scene joins), and `15` independent raw-MP4 frame-exact spot checks (`12/15 = 80.0%` match; exact joins/cuts `6/7 = 85.7%`, holds `4/4 = 100%`, long-span FFT `2/4`). Motion/timing numbers below therefore carry **`GUIDANCE`** grade (`75–98%`); masked harmonic key/BPM values carry **`UNCERTAIN`**.

## 1. Transition & Event Inventory (`21–25`, `94` Beats / `67` Explicit Joins)

| Video ID | Dur (`s`) | Total Beats | Hard Cuts (`1–2f`) | Dissolves / Whip-Blends | Portals / Iris / Cutaway | In-Shot `3D` Swoops / Relights | Method Tag |
|---|---|---|---|---|---|---|---|
| `21_e9NoHjAXYIY` | `62.23` | `21` | `8` (`f37,99,209,387,884,1101,1161,1657`) | `5` (`3–33f`, incl. whip blends) | `0` *(wiper rewind `6f`)* | `8` *(incl. `69f` cabin hold->push)* | `[MEASURED: 21]` |
| `22_i4hYq1oSXTg` | `66.83` | `19` | `0` *(+ `1f` ladder pop `f1137`)* | `14` (`10–18f`, med `~14f`) | `0` | `5` *(macro spark flight `f1518–1758`)* | `[MEASURED: 22]` |
| `23_TRUkQ1wbV2E` | `61.07` | `18` | `3` (`f321,1004,1295`) | `9` (`4–16f`, med `~10f`) | `1` *(bullet POV `f49`, `15f`)* | `5` *(knife pan, `42 px/f` whip)* | `[MEASURED: 23]` |
| `24_aD73kaL_PtY` | `59.43` | `19` | `9` (`f687,732,815,860,938,1069,1122,1369,1552`) | `4` (`3–11f` whips/blends) | `1` *(oval iris `9f` `f1299`)* | `5` *(incl. `2` uncut relights)* | `[MEASURED: 24]` |
| `25_R-mWVMM-LAs` | `59.07` | `17` | `3` (`f970/1043/1718` cut/dives) | `9` (`4–17f`) | `1` *(exploded sphere `f1307`)* | `4` *(crane dive, spiral fuse track)* | `[MEASURED: 25]` |
| **`21–25` Total** | **`308.6 s`** | **`94`** | **`23` (`24.5%` beats / `34.3%` joins)** | **`41` (`43.6%` beats / `61.2%` joins)** | **`3` (`4.5%` joins)** | **`27` (`28.7%` major in-shot bridges)** | **`[GUIDANCE]`** |

**Two Distinct Editing Modes Emerge in `21–25`:** Unlike `01–19` (`3.1%` hard cuts), Rick splits `21–25` into **(a) Modern Action Hard-Cut Mode** (`21` with `8`, `24` with `9` `1f` cuts — `52%` of explicit joins! — driving slapstick crash/radar punchlines), and **(b) Classical Dissolve/Track Mode** (`22` with `0` hard cuts & `14` `10–18f` dissolves; `23, 25` with `3` hard cuts & `9` dissolves) `[MEASURED: 21–25 timelines]`.

## 2. Camera Grammar (`21–25` Caption-Masked `4f` FFT, `GUIDANCE`)
- **Active Moving Share (`>= 0.54 px/f`):** `61.8%` (`21`), `77.1%` (`25`), `82.6%` (`24`), `85.6%` (`22`), `86.3%` (`23`) -> **median `82.6%`** (`82–86%` in `4/5`) `[MEASURED: metrics.json]`.
- **Sustained Glide (`>= 2.00 px/f`):** **`49.1%–55.5%`** across `21–25` (median `54.2%`) — substantially gentler than `01–19`'s `71.0%` median `[MEASURED: metrics.json]`.
- **Fast Burst Share (`>= 20.0 px/f`):** **`0.6%` (`22, 25`), `1.7%` (`21`), `2.1%` (`23`), `2.4%` (`24`)** — **median `1.7%` (`~10x` LOWER than `01–19`'s `17.0%` median!)**, with isolated whips/crane pushes peaking cleanly at `22.48–42.37 px/f` (`21 f684`, `22 f754/1944`, `23 f1220`, `24 f770`, `25 f541`) `[MEASURED: metrics.json + motion_trace]`.
- **Median / `p90` Speeds:** Median `1.76–2.61 px/f` (med **`2.35 px/f`** vs `4.90` in `01–19`), `p90` **`10.48–13.02 px/f`** (med **`12.08 px/f`** vs `28.5` in `01–19`) `[MEASURED]`.
- **Longest Holds (`< 0.54 px/f`):** `19f (0.63s)` `23`, `24f (0.80s)` `24`, `27f (0.90s)` `22`, `45f (1.50s)` `25`, **`69f (2.30s)` `21`** (`f1506–1574` deadpan rainy-cabin stare into dashcam push) — **median `0.90 s`** (`<= 1.50 s` in `4/5`) `[MEASURED]`.
- **Hook Architecture (`0–3 s`, `5/5` `[MEASURED]`):** Every video executes a multi-beat spatial/scale hook *inside `3.0 s`*: `21` pedal crash -> `1f` cut `1.2s` reverse track -> SUV crash `2.9s`; `22` drill push-in (`0.9s`, `24 px/f`) -> fort wall crane (`2.4s`, `26 px/f`) revealing climbing army; `23` shotgun load (`0.5s`) -> bullet-POV tunnel dive (`1.6s`, `30.8 px/f`) -> cave impact `2.9s`; `24` seed drop (`0s`) -> oak eruption crane-out (`0.6–1.8s`, `26 px/f`) -> SUV crash `3.1s`; `25` lateral bomb-roll track (`0–0.8s`, `21 px/f`) -> sphere plunge -> `2.1s` reverse crane into enemy campfire.

## 3. Music & SFX Grammar (`21–25`, `GUIDANCE` + `UNCERTAIN`)
- **Bed Level & Story Swing (`[MEASURED]` on short `200–325 ms` pauses):** Audio overall median **`-17.83` to `-17.97 dB`**; pause bed sits at **`-24.26 dB` (`23`), `-24.84 dB` (`24`), `-27.44 dB` (`25`, single pause), `-29.09 dB` (`22`), `-31.85 dB` (`21`)** (med **`-27.44 dB`**, `~9.6 dB` below VO). Dynamic range across pauses splits sharply by story tone: tight `2.79–3.11 dB` (`22, 23`) vs dramatic `22.28–28.20 dB` endgame drop (`21, 24`) `[MEASURED: metrics.json]`.
- **Genre / Style Adaptation (`[INFERRED]`):** Beds keep rule `396b` historical styling (`21` chill synth groove, `22` percussive siege drums, `23` acoustic Western twang, `24` bouncy plucks, `25` Japanese shamisen + taiko) entering `0.05–0.15 s` with zero intro `[MEASURED/INFERRED]`. Key/BPM stay **`UNCERTAIN`** under dense VO (`sub_bpm_est` `72–155 BPM`, weak `ac = 0.037–0.057`) `[MEASURED]`.
- **SFX Synchronization:** `~40` spectral peaks logged per short (`z = 2.2–8.6`), hitting tight `-58 ms` to `+158 ms` around physical actions (crashes `21/24`, `25950 ms` slap shockwave `22`, `22675 ms` beam head-bonk `23`, `35875 ms` sword snap & `57425 ms` explosion `25`), plus comic pre-twist pauses (`25 f733–780` `"Then nothing happens"` `-27.44 dB` @ `25.58s`) `[MEASURED]`.

## 4. Comparison: `21–25` vs `01–19` (`SYNTHESIS.md`) vs `RULES_CONSOLIDATED` (`384–396b`) & `RENDER_SPEC_v1.6`

| Metric / Rule | `01–19` (`SYNTHESIS.md`) | **`21–25` (`[MEASURED]`)** | `RENDER_SPEC_v1.6` / Rules `384–396b` | Match / Conflict Verdict |
|---|---|---|---|---|
| Moving share (`>=0.54 px/f`) | Med `85.0%` (`70–99%`) | **Med `82.6%`** (`61.8–86.3%`) | Rule `384`: `>=80%`, target `85–95%` | **MATCHES** (`4/5` clear `77–86%`; `21` low `61.8%` w/ `2.3s` dashcam hold) |
| **Fast share (`>=20 px/f`)** | Med `17.0%` (`1–30%`) | **Med `1.7%` (`0.6–2.4%`)** | Rule `385` / CR #3: **`12–25%` (`floor 8%`)** | **CONTRADICTS `385`** — `21–25` sit **`~10x` below floor**! |
| **`p90` speed (`px/f`)** | Med `28.5` (`11–43`) | **Med `12.08` (`10.5–13.0`)** | Rule `385` / v1.6: **`p90 >= 25` (floor `18`)** | **CONTRADICTS `385`** — `21–25` sit at half `18` floor! |
| Median speed (`px/f`) | Med `4.90` | **Med `2.35` (`1.76–2.61`)** | Guidance `>=4.5` (`a7`) | **LOWER IN `21–25`** (smooth `2–3 px/f` drifts, not constant whips) |
| Peak whip/dive (`px/f`) | `40–235 px/f` | **`22.5–42.4 px/f` (`23` whip `42.4`)** | Rule `385/390`: `40–140 px/f` | **ONLY `23` hits `42 px/f`**; most `21–25` bursts peak `22–38 px/f`! |
| Hook `0–3 s` kinetic peak | `40–138 px/f` (`18/19`) | **`21–31 px/f` + `1–2` scale/cut flips** | Rule `388` / CR #2: **`>=40 px/f` by `2.5s`** | **CONTRADICTS `388` speed floor** (`21–25` rely on cut/POV flip at `21–31 px/f`) |
| Longest hold | Med `1.43 s` (`0.1–6.0s`) | **Med `0.90 s` (`0.63–2.30 s`)** | Rule `386`: `<2 s` (`6s` UI/gag) | **MATCHES** (`21` deadpan `2.30s` hold sits inside exception) |
| **Hard cuts (`1–2f`)** | `3.1%` joins (`0–2`/vid) | **`0` (`22`), `3` (`23,25`), `8–9` (`21,24`)** | Rule `393`: Free (`0` cap; notes `7–11` `#21–25`) | **CONFIRMS `393`** (validates bimodality: `0` vs `8–9` action cuts) |
| Dissolves (`%` joins / med) | `79.1%` / `10 f` | **`61.2%` / `~10–14 f` (moving)** | Rule `391`: `79%` / `10f` (`5–15f`) | **MATCHES**, lower `%` in `21, 24` due to hard cuts |
| Portals / Prop Wipes | `13.6%` + `4.2%` | **`4.5%` + wiper (`21, 24`)** | Rule `392`: `2+` per `60s` (`10–18%`) | **LOWER IN `21–25`** (`0–1` explicit portals/video; replaced by cuts/relights) |
| Bed Swing & Setting Inst. | `-24.5 dB` (`7.6 dB` sw) | **`-27.4 dB` (`2.8–28.2 dB` sw) / era-fit** | Rules `396a/396b` | **CONFIRMS `396a/396b`** (sparse pauses, dramatic end dips, matched instr.) |

## 5. Direct Contradictions to Nov 26 Kinetic Rules (`384–396`, `RENDER_SPEC_v1.6`, `CHANGE_REPORT`)
1. **Rule `385` & `RENDER_SPEC_v1.6` Kinetic Budget (`12–25% >=20 px/f`, `p90 >=25`, floor `8% / 18 px/f`) IS `01–19`-ERA, NOT `21–25`:** Measured with the identical caption-masked `4f` subpixel FFT algorithm (`recompute_motion_21_25.py`), ALL FIVE newest Rick videos (`21–25`) measure **`0.6–2.4% >= 20 px/f`** and **`p90 = 10.48–13.02 px/f`** (note `05_gap-report` row 16–18 already hinted `01–19`-style `p90` wasn't rising in `21–25`). Why didn't `21–25` feel dull? Rick traded violent `50–235 px/f` whip-spam for **continuous `2–12 px/f` `3D` glides (`82–86%` moving)**, **`3D` PBR lighting/relights**, **tight comedic `1f` hard cuts (`21, 24`)**, and **object-POV plunges (`23` bullet, `25` bomb roll)**. Enforcing a rigid `12–25% >=20 px/f` floor blindly against `21–25` style will force artificial whip-pan churn `[MEASURED + INFERRED]`.
2. **Rule `388` (`>= 40 px/f` hook move by `2.5 s`) Too Rigid:** In `21–25`, opening hooks peak at `21–31 px/f` (`22` drill `24 px/f` + `26 px/f` crane; `23` breech `28.6 px/f` + `30.8 px/f` bullet POV; `24` `26 px/f` tree pull-back; `25` `21 px/f` track + `25 px/f` ball dive) — the **retention trigger is an immediate visual surprise + scale flip or POV cut within `1.5–2.5 s`**, not crossing `40 px/f` `[MEASURED]`.
3. **Rule `392` (`>= 2` Portals/Prop Wipes per `60 s`) Not Followed in `21–25`:** Explicit aperture portals/wipes average `< 1` per video in `21–25` (`23` bullet dive, `24` iris + wiper, `25` cutaway, `21` wiper), replaced by hard cuts (`21, 24`) and lighting beats (`24, 25`) `[MEASURED]`.
4. **Actionable Fix for Our Docs:** Keep **`01–19` Kinetic Mode** (`10–17% >=20 px/f`, `16–19` whip-heavy montages) OR **`21–25` Cinematic-PBR + Action-Cut Mode** (`80–86%` moving at `2–13 px/f`, `20–35 px/f` purposeful cranes/whips, plus `3–9` `1f` comedic hard cuts & `2+` POV/relight/FX beats), rather than merging incompatible velocity targets `[INFERRED]`.
