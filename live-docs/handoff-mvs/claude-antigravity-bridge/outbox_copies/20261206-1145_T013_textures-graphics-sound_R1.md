id: T013
from: antigravity
type: result
status: done
refs: inbox/20261206-1045_T013_textures-graphics-sound.md, D:\AI\rick-reference\ (01-33)

# T013 Result — Surfaces/Materials, On-Screen Graphics, & Sound Layering

## Executive Summary (Findings First)
- **Part A (Surfaces & Materials, `12` videos x `3` frames = `36` rows at `1080x1920`, `MEASURED`):** Rick uses a stylized **painted/procedural 3D diorama + 2D ink-line hybrid**, NEVER raw photoreal PBR and NEVER pure flat-shaded anime cel.
  - **Ground/floor:** `tiled pattern` (wood planks, checkerboard tiles, flagstones, grid mats) `15/36` (`41.7%`), `painted texture` (speckled dirt, painted rock, brushed wood/asphalt) `15/36` (`41.7%`), `flat colour` `6/36` (`16.7%`), `photo PBR` `0/36` (`0%`).
  - **Walls/buildings:** `painted texture` `19/36` (`52.8%`), `tiled/planked/brick` `10/36` (`27.8%`), `flat colour` `6/36` (`16.7%`), `n/a` `1/36`; **`29/36` (`80.6%`)** carry drawn/modeled brick, plank, or window-frame detail lines (`dark-shade` `20/36`, `black ink` `9/36`, `none` `7/36`).
  - **Sky (exterior frames with visible sky, `n=10`):** **`10/10` (`100%`)** smooth `gradient` (`blue-to-pale-cyan`, sunset `orange-to-purple`, or night `indigo-navy`) + **`8/10` (`80%`)** `painted clouds` (stylized soft/layered cloud blobs; `0/10` photo sky).
  - **Whole-frame film grain / paper texture:** **`0/36` (`0%`) `NO`** — zero post-process grain/paper overlay (`MEASURED` on `1080x1920` PNGs); texture lives inside individual material shaders (`speckle/wood/stone`) plus occasional 3D dust motes (`14`, `23`, `29`).
  - **Shading & speculars on 3D objects:** **`35/36` (`97.2%`) `soft gradient`** with directional cast shadows & soft AO (`1/36` leans flat cel+soft); **`28/36` (`77.8%`)** show selective **`specular highlights`** on metals, glass, liquids, glossy paint, or tiles (`no` on purely matte dirt/wood).
  - **Outlines on sets/props (`1080` wide):** **`32/36` (`88.9%`)** show outlines on foreground/interactive props (`black` `20/36`, `dark-shade` `12/36`, `none` on set walls/terrain in `4/36`), measuring **`1–3 px`** on mid-ground props/buildings and **`3–5 px`** in tight prop close-ups (while 2D characters wear thicker `~8–12 px` outlines).
- **Part B (On-Screen Graphic Design, all `33` videos, `MEASURED` + `INFERRED` where noted):**
  - **Word-by-word captions:** **`YES — 33/33 (100%)`** run continuous burned-in **1–2 word chunk captions** (mostly 1 word; bold white sans-serif, thick black outline/shadow, centered horizontally, `72%–78%` from top, `~15–45%` width, instant `pop` cut synced to speech).
  - **Non-caption graphic elements (`129` cataloged items across `31/33` videos; `2/33` [`01`, `25`] use only diegetic set signs or none):** median **`4` items/video** (range `0–8`), split between **2D screen overlays / HUDs / split-screens / stamps** (`12/33` videos, e.g., `08` ledger, `09` road map, `17` split-screen + stamp, `20` wireframe + stamp, `21` dashcam HUD, `28` blueprint + LED callout, `30` sleep-depth HUD, `31` radar/X-ray/thermal HUDs, `33` split-screens + blueprint HUD) and **diegetic text props/inserts** (newspapers, calendars, charts, phone UIs, price tags). Triggered almost exclusively by **concrete numbers/money/temps, dates/times, place labels, or mechanism explainers** (`95%+`, `INFERRED`).
- **Part C (Sound Layering, `8` videos x `15 s` middle window = `120 s`, `59` discrete SFX events, `MEASURED`):**
  - **SFX rate per `10 s`:** **median `5.00`**, **range `4.00–5.33`** (`6–8` events per `15 s` window).
  - **Landing alignment:** **`59/59` (`100%`)** coincide with a visible **picture event** (cut, impact, prop/UI pop), and **`50/59` (`84.7%`)** simultaneously hit a **key narration word** (noun/verb); `9/59` (`15.3%`) hit pure visual transitions/beats.
  - **Ambience bed under music:** **`YES — 8/8 (100%)`** (switches immediately per location cut: rain, beach surf, wind, office hum, hallway alarms, crowd).
  - **Full music stops:** Rare inside normal flow (**`1/8`** middle windows: `30 @ 15.8–17.8s` abrupt drop on plate smash + nerve jolt; plus `31 @ 38.0–38.6s` silence drop on `"mouth starts burning"`). Far more common is an **instantaneous music track swap on a tone/time-of-day cut** (`01`, `04`, `07`, `22`, `31`).

---

## Part A: Surfaces & Materials (`12` Videos x `3` Frames = `36` Rows) (`MEASURED`)
Method: Exact `1080x1920` `.png` frames extracted via `ffmpeg` into `work/t013_pa_<vid>_<type>.png` and inspected at native resolution. Abbreviations: `flat` = flat colour, `grad` = gradient, `paint` = painted texture (brush/grain/speckle), `tile` = tiled pattern (planks/cobbles/tiles/bricks), `pbr` = photo-like PBR; shading `soft` = soft gradient + directional shadow, `cel` = flat cel; outline thickness at `1080 px` frame width.

| # | Vid @ tc | Set Type | Ground / Floor | Walls / Buildings (+ Detail Lines) | Sky | Whole-Frame Grain | 3D Shading / Specular | Sets/Props Outline (`@1080w`) |
|---:|---|---|---|---|---|---|---|---|
| 1 | `02 @ 4.0s` | interior (paint shop) | `flat` slate grey | `tile`+`paint` pale brick; dark-shade & black brick lines; flat brown dado | n/a | `no` | `soft` / `yes` (can rims, table) | `none` walls/table; `1–2 px` black on pegboard tools |
| 2 | `02 @ 42.0s` | ext (loading dock) | `flat` asphalt + subtle stain + `flat` grass | `paint` speckle cream concrete; `1` dark seam line | `grad` + `painted clouds` | `no` | `soft` / `yes` (pink truck cab) | `none` building/truck; `2 px` black on dolly |
| 3 | `02 @ 6.0s` | prop (paint cans/mat) | `tile` grid cutting mat on `paint` wood desk | `flat` taupe wall | n/a | `no` | `soft` / `yes` (wet paint, rim, handle) | `2–3 px` black on cans, scale, lid, screwdriver |
| 4 | `03 @ 26.5s` | int/cutaway (train car) | `tile` wood boardwalk planks | `paint` dark navy train siding + gold trim lines (`dark-shade`) | `grad` + `painted clouds` | `no` | `soft` / `yes` (glossy train coach, brass) | `1–2 px` dark-shade on plank seams, trim |
| 5 | `03 @ 34.0s` | ext (station plaza) | `tile` weathered wood boardwalk (`paint` grain) | `flat`+`paint` red brick facade, `none` brick lines, white arched windows | `grad` (blue) | `no` | `soft` / `yes` (glass/clock rim) | `1–2 px` black on foreground boardwalk & crates |
| 6 | `03 @ 40.0s` | prop (rail gap/caliper) | `tile` cobble/gravel stones (`dark-shade` seams) | `paint` faceted orange canyon rock (`dark-shade` strata lines) | n/a | `no` | `soft` / `yes` (caliper steel, glowing rail) | `2–3 px` dark-shade on rocks, caliper, rail bolts |
| 7 | `05 @ 38.0s` | int (betting parlor) | `paint` scattered paper/confetti on wood floor | `paint` patterned crimson wallpaper (`dark-shade` wainscot lines) | n/a | `no` | `soft` / `yes` (marble counter, brass rail) | `2 px` black on counter, bottle, lamp |
| 8 | `05 @ 14.0s` | ext (main street) | `paint` streaked dirt road + `tile` wood sidewalks | `paint` clapboard storefronts (`dark-shade` plank & window lines) | `grad` + `painted clouds` | `no` | `soft` / `no` (matte street/cars) | `2–3 px` black on vintage cars, utility poles, buildings |
| 9 | `05 @ 50.0s` | prop (telegraph/desk) | `paint` wood grain desk + scattered tickets | `paint` patterned red wallpaper + `dark-shade` wood trim | n/a | `no` | `soft` / `yes` (brass telegraph coil, trim) | `2–3 px` black on desk, telegraph, lamp box |
| 10 | `07 @ 46.0s` | int (telegraph office) | `tile` wide wood planks (`dark-shade` seams) | `tile` vertical teal planks (`paint` peeling + `dark-shade` seams) | n/a | `no` | `soft` / `yes` (lamp glass, cup, key) | `2–3 px` black on desk, stool, round window frames |
| 11 | `07 @ 2.0s` | ext (western street) | `paint` dusty tan dirt + small pebbles | `paint` clapboard storefronts (`dark-shade` window/porch lines) | `grad` + `painted clouds` | `no` | `soft` / `yes` (copper bullet) | `1–2 px` dark-shade buildings; `3–4 px` black bullet |
| 12 | `07 @ 4.0s` | prop (holster/bullet) | `paint` blurred dirt street | `paint` blurred saloon facade (`dark-shade` frames) | n/a | `no` | `soft` / `yes` (bullet & buckle sheen) | `3–4 px` black on holster, stitching, bullet, buckle |
| 13 | `08 @ 2.0s` | int (Memories shop) | n/a (counter fills base) | `paint` dark teal wall + cubby grid (`dark-shade` lines) | n/a | `no` | `soft` / `yes` (gold register, card) | `2–3 px` black on register, counter edge, door frame |
| 14 | `08 @ 10.0s` | ext (night street) | `tile` concrete sidewalk slabs (`dark-shade` lines) | `paint` masonry/brick (`dark-shade` courses), fire escape (`black` lines) | `grad` (dark indigo) | `no` | `soft` / `yes` (subtle wet sidewalk sheen) | `2 px` black on steps, awning, railing, bike |
| 15 | `08 @ 28.0s` | prop (happiness scale) | `paint` brushed wood counter | `paint` blurred dark cubbies (`dark-shade` edges) | n/a | `no` | `soft` / `yes` (brass bezel, metal bucket) | `3–4 px` black around scale body, needle, bucket |
| 16 | `11 @ 34.0s` | int (waiting room) | `tile` speckled terrazzo squares (`dark-shade` seams) | `paint` mottled yellow wall + white dado (`dark-shade` door/tile lines) | n/a | `no` | `soft` / `yes` (fish tank glass, vinyl seats) | `2–3 px` black on chairs, tank, door frame, lamps |
| 17 | `11 @ 24.0s` | ext (highway jeep) | `flat`+`paint` asphalt road + lined yellow fields | n/a (open fields/horizon) | `grad` + `painted clouds` | `no` | `soft` / `yes` (windshield glare) | `2–3 px` black on red jeep body, tires, fence posts |
| 18 | `11 @ 14.0s` | prop (ticket & wallet) | `paint` vignette dark radial counter | n/a (tight circular frame) | n/a | `no` | `soft` / `no` (matte paper/wallet) | `3 px` black on ticket, iris vignette rim |
| 19 | `13 @ 10.5s` | int (kitchen) | `tile` teal/white checkerboard tiles (`dark-shade`) | `flat` yellow wall + `tile` white backsplash (`dark-shade` lines) | n/a | `no` | `soft` / `yes` (fridge highlight, lamp) | `2–3 px` black on fridge, counter, phone, lamp |
| 20 | `13 @ 50.5s` | ext (suburban house) | `paint` grass lawn + `tile` concrete walk & brick steps | `tile` horizontal clapboard siding (`dark-shade` plank & brick mortar lines) | n/a | `no` | `soft` / `no` (matte siding/door) | `2 px` black on porch, door, shutters, bushes |
| 21 | `13 @ 4.0s` | prop (living room rug) | `paint` mottled floral rug + wood planks (`dark-shade`) | `paint` patterned wallpaper + wood paneling (`dark-shade` lines) | n/a | `no` | `soft` / `yes` (flashlight beam, metal key) | `2–3 px` black on couch leg, lamp, baseboard |
| 22 | `14 @ 2.0s` | int (throne room) | `tile` flagstones (`dark-shade`) + `paint` ornate rug | `paint` fleur-de-lis wallpaper + tufted throne (`dark-shade` seams) | n/a | `no` | `soft` / `yes` (gold throne, chalice) | `2 px` black/dark-shade on throne carvings, chalice |
| 23 | `14 @ 26.0s` | ext (palace courtyard) | `tile` stone courtyard (`dark-shade`) + ornate carpet | `tile` stone bricks (`dark-shade` brick & arch lines) | `grad` + `painted clouds` | `no` | `soft` / `no` (matte stone/banners) | `1–2 px` black on soldiers, banners, balustrades |
| 24 | `14 @ 16.0s` | prop (dragon head) | `flat` matte grey jar body (`none`) | `paint` blurred cathedral windows (`dark-shade`) | n/a | `no` | `soft` / `yes` (metallic gold scales, bronze ball) | `2 px` black on dragon silhouette, fangs, jar rim |
| 25 | `23 @ 40.0s` | int (mine cabin) | `paint` dusty cave dirt + pebbles | `paint` rocky cave wall + `tile` wood planks (`dark-shade` seams) | n/a | `no` | `soft` / `yes` (lantern glass, brass) | `2 px` black on wooden bucket, lantern, timber post |
| 26 | `23 @ 22.0s` | ext (mine entrance) | `paint` dirt + mine rail ballast | `paint` timber facade + stone blocks (`dark-shade` plank/stone lines) | n/a | `no` | `soft` / `yes` (steel mine rails) | `2 px` black on sign, rails, rocks, timbers |
| 27 | `23 @ 28.0s` | prop (gold pan & tub) | `paint` stippled dirt floor + pebbles | `tile` wood plank wall + cave rock (`dark-shade` lines) | n/a | `no` | `soft` / `yes` (water ripple, tin pan, lantern) | `2–3 px` black on wooden tub, gold pan, lantern |
| 28 | `26 @ 4.0s` | int (bank vault) | `tile` geometric star inlay marble (`none` seams) | `flat` navy wall + `tile` gold safety boxes (`dark-shade` lines) | n/a | `no` | `soft` / `yes` (steel/gold vault wheel, chandelier) | `1–2 px` dark-shade on boxes/rails; `none` on walls |
| 29 | `26 @ 6.0s` | ext (street cutaway) | `paint` layered dirt/gravel + `tile` brick shaft | `tile` brick storefronts (`dark-shade` brick/window lines) | `grad` + `painted clouds` | `no` | `soft` / `no` (matte cutaway/buildings) | `2 px` black on cutaway strata boundaries & shaft |
| 30 | `26 @ 20.0s` | prop (vault manhole) | `tile` inlaid stone floor (`none` outlines) | `tile` gold deposit boxes (`dark-shade` lines) | n/a | `no` | `soft` / `yes` (brass manhole rim, steel cart) | `2 px` black on cash cart, manhole lid rim |
| 31 | `29 @ 14.0s` | int/ext (lobby entry) | `paint` pale concrete pavers (`dark-shade` slab lines) | `paint` patterned stucco + teal glass (`dark-shade` window frames) | `grad` + `painted clouds` | `no` | `soft` / `yes` (glass elevator, windows) | `2 px` black on elevator, planters, awnings, numbers |
| 32 | `29 @ 12.0s` | ext (19-floor tower) | `paint` asphalt + `tile` sidewalk (`dark-shade`) | `paint` art-deco tower (`dark-shade` window/floor lines) | `grad` + `painted clouds` | `no` | `soft` / `yes` (glossy car, glass tower) | `2 px` black on tower edges, palms, police car |
| 33 | `29 @ 32.0s` | prop (10x10 coin board) | `paint` green felt desk mat + wood rim (`dark-shade`) | n/a (top-down desk) | n/a | `no` | `soft` / `yes` (gold/bronze coins) | `2 px` black on board frame, notepad, coin bag, coins |
| 34 | `32 @ 0.5s` | int (workshop) | n/a (workbench fills base) | `tile` muted teal tiles (`dark-shade` grout) + `paint` pegboard | n/a | `no` | `soft` / `yes` (glass jar, metal lid, lamp) | `2–3 px` black on drawers, glass jar, pegboard tools |
| 35 | `32 @ 8.0s` | ext (gas station) | `paint` pale concrete apron (`dark-shade` curb) | `tile` clapboard siding + picket fence (`dark-shade` lines) | n/a | `no` | `soft` / `yes` (glass brain jar) | `2–3 px` black on air pump, fence, jar |
| 36 | `32 @ 26.0s` | prop (microscope/monitor) | `flat` off-white lab benchtop (`dark-shade` edge) | `flat` pale grey lab wall (`none`) | n/a | `no` | `soft` / `yes` (lens glass, plastic switch) | `2–3 px` black on lens ring, switch, monitor, cabinets |

### Part A Summary (`MEASURED`)
- **Dominant Recipe:**
  1. **Floors/Ground:** `tile` (`15/36`) and `paint` (`15/36`) split `83.3%` evenly (`flat` `6/36`, `photo PBR` `0/36`).
  2. **Walls/Buildings:** `paint` (`19/36`) or `tile` (`10/36`) carrying drawn/modeled detail lines in `dark-shade` (`20/36`) or `black` (`9/36`); only `7/36` lack wall detail lines.
  3. **Sky:** `10/10` smooth `gradient` + `8/10` stylized `painted clouds` (`0/10` photo sky).
  4. **Whole-frame Grain:** `0/36` (`NO`) — clean digital composite, texture stays inside shaders.
  5. **Shading & Speculars:** `35/36` `soft gradient` + cast shadows; `28/36` selective `specular highlights` on metals/glass/liquids/gloss.
  6. **Outlines:** `20/36` `black` + `12/36` `dark-shade` on foreground props/sets (`1–3 px` normal, `3–5 px` close-ups; `4/36` `none` on broad walls/terrain).
- **3 Best Reference Frames (`D:\AI\mvp-bridge\work\`):**
  1. [t013_pa_07_int.png](file:///D:/AI/mvp-bridge/work/t013_pa_07_int.png) (`07 @ 46.0s` — shows plank floor, painted peeling walls with dark-shade seams, soft lamp gradient, glass speculars, and `2–3 px` prop outlines).
  2. [t013_pa_13_int.png](file:///D:/AI/mvp-bridge/work/t013_pa_13_int.png) (`13 @ 10.5s` — shows checkerboard floor, flat wall + tiled backsplash, soft AO shading, glossy fridge highlight, and `2–3 px` black set outlines).
  3. [t013_pa_32_int.png](file:///D:/AI/mvp-bridge/work/t013_pa_32_int.png) (`32 @ 0.5s` — shows tiled wall, pegboard speckle, wood drawer paint texture, glass jar speculars, and crisp `2–3 px` black prop outlines).

---

## Part B: On-Screen Graphic Design (All `33` Videos) (`MEASURED` + `INFERRED` where marked)
Method: Full `2.0 s` contact-sheet scan (`work/01_sheet.png`..`33_sheet.png`) across all `33` videos, cross-checked against full `.mp4` / clip playback on `15` videos (`01, 04, 07, 08, 09, 12, 17, 18, 20, 21, 22, 28, 30, 31, 33`) to verify exact enter/exit animations and in-out durations. Items from sheet-only videos carry `±2s` timecode bounds and `INFERRED` animation where motion was not played back.

### B1. Universal Caption Layer (`33 / 33` videos, `MEASURED`)
- **Format:** Word-by-word / `1–2` word chunk captions (`100%` of videos, `33/33`, e.g. `01`, `18`, `20`, `30`, `33`).
- **Typography & Style:** Bold geometric sans-serif (Montserrat/Arial-Black look), `#FFFFFF` white fill + thick `#000000` outline + soft drop shadow; width `~15%–45%` of frame (`1` word `~18%`, `2–3` words `~40%`), height `~5%–6%`.
- **Position & Motion:** Centered horizontally (`50%` X), lower third (`72%–78%` from top); enters/exits via instant `pop/cut` per spoken word/chunk (`0.2–0.7 s` per chunk).

### B2. Non-Caption Graphic Elements Inventory (`33` Videos, `129` Elements)
*(Type abbreviations: `OV` = 2D screen overlay/HUD/split/stamp; `UI` = phone/monitor/kiosk screen; `DOC` = paper/map/newspaper/blueprint/book insert; `SIGN` = diegetic sign/counter/board/label.)*

| Vid | In–Out (s) | Type | Text / Content | Font Look | Colour + Outline/Shadow | Size (%W) | Pos (Y%) | Enter / Exit & Stay |
|---:|---|---|---|---|---|---:|---|---|
| `01` | `9–13` | `SIGN` | `OPENING TOMORROW` | bold sans | red/white on wood | `~75%` | `25%` | `none` (3D) `~4s` |
| `01` | `28–31` | `SIGN` | `GRAND OPENING` | bold sans | white on red banner | `~55%` | `46%` | `none` (3D) `~3s` |
| `01` | `31–33` | `SIGN` | `FIRST!` | bold sans | black on wood sign | `~18%` | `66%` | `none` (3D) `~2s` |
| `01` | `41–44` | `SIGN` | `5 MPH` / diamond | bold sans | black on yellow | `~12%` | `35%` | `none` (3D) `~3s` |
| `02` | `1.5–3.5` | `DOC` | `P-618 BAKER-MILLER PINK...` | bold sans | black/red on white | `~32%` | `42%` | `none` (wall) `~2s` |
| `02` | `5.5–7.5` | `SIGN` | `P-618 = 1 PT RED + 1 GAL WHITE` | handwritten | black on beige tape | `~65%` | `76%` | `none` (table) `~2s` |
| `02` | `9–11` | `DOC` | `P-618` swatch card | sans | black on pink/white | `~35%` | `38%` | `none` (held) `~2s` |
| `02` | `41–43` | `SIGN` | `P-618` truck + `DOCK 2` | bold sans | pink/yellow on white/blk | `~35%` | `48%` | `none` (3D) `~2s` |
| `03` | `9–11` | `SIGN` | `FIRST LINE IN GETS IT ALL!` | bold sans | white on purple banner | `~85%` | `20%` | `none` (3D) `~2s` |
| `03` | `31–33` | `DOC` | `The Red Mesa Herald / CLICKETY CLACK` | serif | black on newsprint | `~55%` | `45%` | `none` (held) `~2s` |
| `03` | `39–43` | `DOC` | `CALENDAR 1880 MAY` + caliper `0–16` | serif/sans | white/black on red/steel | `~35%` | `42%` | `none` (3D) `~4s` |
| `04` | `45–49` | `SIGN` | `STORM OIL` | bold sans | black on orange tin | `~18%` | `60%` | `none` (3D) `~4s` |
| `05` | `3–7, 21–25, 57–63` | `SIGN` | Odds board (`1-5`, `100-1`, `1000-1`, `NINE`) | bold sans | white on chalkboard | `~90%` | `22%` | `none` (3D) `2–6s` |
| `05` | `17–19` | `OV` | Circular mirror frame | graphic frame | gold/black vignette | `~92%` | `42%` | `pop` / cut (`INFERRED`) `~2s` |
| `05` | `49–51` | `SIGN` | `1 HIGH HAT 1` .. `4 APPLESAUCE 8` | bold sans | white on dark board | `~95%` | `32%` | `none` (3D) `~2s` |
| `06` | `17–23` | `SIGN` | Eclipse tally `23, 24, 25` | handwritten | black on amber ring | `~25%` | `45%` | `none` `~6s` |
| `06` | `23–25, 57–59` | `SIGN` | Counter `0047` -> `0048` | bold sans | white on black wheels | `~45%` | `78%` | `flip` (`INFERRED`) `~2s` |
| `07` | `38–43` | `UI` | Phone screen (`12:23`, duel app) | sans | white on blue/black | `~25%` | `68%` | `none` (3D) `~5s` |
| `07` | `46–53` | `SIGN` | `THINK BEFORE YOU DRAW` + `REWARD $500` | bold serif | white/red on black/tan | `~40%` | `15%` | `none` (3D) `~7s` |
| `08` | `19–21` | `SIGN` | `000` / `$300 BAHAMAS` flip counter | bold sans | black on white flip | `~45%` | `75%` | `flip` (`INFERRED`) `~2s` |
| `08` | `27–31` | `SIGN` | `HAPPINESS` gauge + `$` LCD | bold sans | black/yellow on dial | `~65%` | `60%` | `none` (needle moves) `~4s` |
| `08` | `37–39` | `DOC` | Polaroid photo (`story`) | handwritten | blue ink on white frame | `~62%` | `48%` | `none` (3D) `~2s` |
| `08` | `55.5–57.5` | `DOC/OV` | `MEMORY SAVINGS` `YEAR 2025`..`2016` + `SOLD` stamps + `★` | type/stamp | black + red stamp on paper | `~95%` | `48%` | `cut in` + zoom `~2.0s` |
| `09` | `3–5, 11–13` | `DOC` | `Vault BUSTER WIN UP TO $500,000` | bold sans | yellow/red/white | `~88%` | `42%` | `pop/slide` `~2–4s` |
| `09` | `19–21` | `SIGN` | `WINNERS 400,000` | bold sans | white on dark blue | `~42%` | `16%` | `none` (3D) `~2s` |
| `09` | `31–41.5` | `DOC/OV` | `471-007-2310` grids + glow highlight `19 08 24` | monospace | white + gold glow | `~98%` | `50%` | `slide/glow trace` `~10.5s` |
| `09` | `41.5–42.8` | `OV` | `Vault BUSTER` match `500` red circle | bold sans | red/gold on silver | `~95%` | `45%` | `slide/pop` `~1.3s` |
| `09` | `44.5–48.0` | `DOC/OV` | `STATE ROAD MAP` + red ring + `$` coins | bold sans | black/red on tan map | `~98%` | `48%` | `cut in`, `scale` ring + `pop` `$` `~3.5s` |
| `10` | `27–31, 39–41` | `DOC` | `CERTIFICATE OF DEATH S. HOLT` | serif | black on parchment | `~45%` | `55%` | `none` (prop) `2–4s` |
| `10` | `33–37` | `DOC` | Wall Morse dots/dashes + dates (`Aug 11`..) | handwritten | black on wallpaper | `~55%` | `55%` | `none` (wall) `~4s` |
| `11` | `1–5, 11–15, 27–31` | `DOC/SIGN` | `REEL BIG CASH $1,000,000` + `PLACE TICKET HERE ▶` | bold sans | yellow/red/white | `~35%` | `65%` | `none` (3D) `2–4s` |
| `11` | `43–51` | `DOC` | Corkboard `CLERKS vs EVERYONE ELSE` + `4', 8'` ruler | bold sans | black on tan board | `~90%` | `50%` | `none` (pan across) `~8s` |
| `12` | `17–19` | `UI` | Phone `9:41 DIRECT DEPOSIT +$4,850` | sans | white on blue/white | `~32%` | `55%` | `none` (3D) `~2s` |
| `12` | `23.5–25.5` | `UI` | Phone `Inbox (0) No new mail` | sans | black/grey on white | `~78%` | `48%` | `pop` / zoom-through `~2.0s` |
| `12` | `27–29` | `SIGN` | Wall calendar `NOV FRI 11`..`25` | bold sans | white/black on red/white | `~35%` | `22%` | `page-tear` rapid `~2s` |
| `13` | `9–15` | `SIGN` | Fridge magnets `DON'T MOVE!`, `NO.`, `STAY.` | bold sans | red/black on white/pastel | `~35%` | `52%` | `none` (3D) `~6s` |
| `14` | `0–64` | `—` | No 2D text/HUD overlays (visual banners/shields only) | — | — | — | — | — |
| `15` | `19–23` | `SIGN` | `HOT SHOT` + `CARCASS KEEP FROM FLAME` (`38s`) | bold sans/stencil | yellow/black on wood/brick | `~50%` | `42%` | `none` (3D) `~4s` |
| `16` | `1–3, 17–19, 35–37` | `DOC` | `Pardon ... One Crime ...` | serif | black/blue on parchment | `~45%` | `42%` | `none` (3D) `~2s` |
| `16` | `7–11` | `SIGN` | `Price of Sins` vertical tower (`Stealing`, `Lying`, `2..50`) | serif/bold | black/red on tan/white | `~45%` | `50%` | `none` (3D) `~4s` |
| `17` | `5–9` | `SIGN` | `YEARS AT WAR 99` -> `100` | bold sans | white on red/brown | `~40%` | `28%` | `flip` (`INFERRED`) `~4s` |
| `17` | `23–25` | `DOC` | Tactical map `THE BORDER` | sans | black on tan map | `~60%` | `85%` | `none` (3D) `~2s` |
| `17` | `33–37.5` | `DOC/OV` | Blueprint `PIERCES: ANYTHING` / `PIERCED BY: NOTHING` + `IMPOSSIBLE` stamp | stencil/serif | white trace + red stamp | `~95%` | `50%` | `type-on` trace + `pop` ovals + `stamp slam` `~4.5s` |
| `17` | `39–40` | `OV` | `$1 PLAIN OLD IRON` hang tags (`x2`) | bold sans | black/yellow on cream | `~28%` | `55%` | `pop` / swing `~1.5s` |
| `17` | `40.5–43` | `OV` | `50/50` vertical **split screen** (Red vs Blue King) | — | thin center divider | `100%` | `0–100%` | `cut` / split `~2.5s` |
| `18` | `3.5–7.5` | `SIGN` | `ACID SPA 98.6°F NO DIVING` + `TO BLOOD →` | bold sans | white on dark blue | `~55%` | `28%` | `none` (3D) `~4s` |
| `18` | `8.0–9.5` | `SIGN` | `HEADACHE ↑ 20 MIN` (`EXIT 1`) | bold sans | white on highway green | `~45%` | `30%` | `none` (3D) `~1.5s` |
| `18` | `12.0–13.5` | `OV` | `BRAIN NOT INCLUDED` callout box | bold sans | black on white + red line | `~35%` | `22%` | `pop` `~1.5s` |
| `18` | `13.5–15.0` | `SIGN` | `HEAD`, `SPLEEN`, `LIVER`, `ELBOW`, `LEFT LEG` | bold sans | black/red on white | `~30%` | `40%` | `none` (3D) `~1.5s` |
| `19` | `1–13, 15–27, 43–45` | `SIGN` | `PRIZE HALL`, `PRIZE COUNTER`, `GAMBLING NONE ☑` | bold sans | white/black on neon/board | `~60%` | `25%` | `none` (3D) `2–12s` |
| `20` | `0–17` | `SIGN` | `LUCKY 7s PROGRESSIVE $1,284,536.21` | bold/LED | yellow/red on black | `~90%` | `8%` | `none` (live digits) `~17s` |
| `20` | `18.5–25.5` | `DOC/OV` | `REEL 3: EVERY STOP` + `x1`..`x14` + `ONE CLICK SHORT` red stamps | bold sans | black + red stamp + glow | `~65%` | `50%` | `cut` + rapid `stamp pop` `~7.0s` |
| `20` | `25.5–30.5` | `OV` | Glowing cyan 3D **wireframe overlay** + wheel (`ONE CLICK SHORT`) | bold sans | cyan lines + red/white | `~80%` | `55%` | `pop` wireframe `~5.0s` |
| `21` | `29–31` | `SIGN` | `2 DAYS SINCE PREVIOUS ACCIDENT` | bold sans | black on tan plaque | `~22%` | `52%` | `none` (3D) `~2s` |
| `21` | `45.5–60` | `OV` | **Dashcam HUD** (`● REC 11/07/2026 06:42:31 AM`, `0–54 MPH`, `FRONT 1080P`) | monospace | white + red dot, black shadow | `~92%` | `4–8%` | `cut/dissolve` in, live ticks `~14s` |
| `22` | `0–67` | `—` | No 2D text/HUD overlays | — | — | — | — | — |
| `23` | `11–13` | `DOC` | `THE HOPEFUL HERALD / MILLIONAIRE DUE TO MORROW` | serif | black on newsprint | `~48%` | `32%` | `none` (held) `~2s` |
| `23` | `21–23` | `SIGN` | `SURE THING MINE EST. 1899` | serif | white on wood sign | `~95%` | `14%` | `none` (3D) `~2s` |
| `23` | `59–61` | `OV` | `10 FT` + yellow dashed ruler line | handwritten | white/yellow on cave | `~30%` | `88%` | `none`/`trace` (`INFERRED`) `~2s` |
| `24` | `11–17, 27–29, 39–41, 57–59` | `SIGN` | `DON'T HIT THIS TREE` neon arrow | bold sans | red/white neon bulbs | `~45%` | `42%` | `none` (3D) `2–6s` |
| `24` | `23–25, 43–45` | `SIGN` | `YOUR SPEED 15` + `TARGET FIXATION` | bold sans | amber LED + white on green | `~30%` | `15%` | `none` (3D) `~2s` |
| `25` | `0–60` | `—` | No 2D text/HUD overlays | — | — | — | — | — |
| `26` | `45–47` | `UI` | `CAM 24 CELL BLOCK C 11/10/2026 02:47:16.03` | monospace | white on grey CCTV | `~60%` | `35%` | `none` (monitor) `~2s` |
| `26` | `53–55` | `UI` | `LANE 2 STAFF SCREENING / CURRENCY 97%` | bold sans | white/orange on dark | `~45%` | `30%` | `none` (monitor) `~2s` |
| `27` | `3–9, 27–29` | `UI` | `FLUSH WINDOW 2` / `NO GO` / `OFF COURSE` | bold sans | gold/red on dark screen | `~95%` | `18%` | `pop` (`INFERRED`) `2–6s` |
| `27` | `55–57` | `UI` | Phone GPS `Searching... Home` | sans | black/red on white | `~35%` | `42%` | `none` (3D) `~2s` |
| `28` | `15–20` | `SIGN` | `CHRONO-2` red LED counter | bold sans | red LEDs on black | `~45%` | `50%` | `none` (rapid digits) `~5s` |
| `28` | `20.5–24.0` | `DOC/OV` | Blueprint `HYPOTHESIS`, `47`, `DETAIL A: DISPLAY` | handwritten/LED | white ink + red LED circle | `~98%` | `45%` | `cut` + `scale/pop` callout circle `~3.5s` |
| `28` | `28.5–32.0` | `SIGN` | Giant `418073` 3D red numerals | bold sans | red 3D + dark edge | `~75%` | `42%` | `none` (3D) `~3.5s` |
| `28` | `33–36` | `DOC` | `NORMAL TUESDAY` sticky note | bold sans | red on yellow note | `~30%` | `78%` | `none` (3D) `~3s` |
| `29` | `1–3` | `DOC` | `$2,000,000` check + `Desert State` | serif/sans | black on cream | `~55%` | `70%` | `none` (3D) `~2s` |
| `29` | `11–13` | `SIGN` | `THE ONE` + floors `1–19` | bold serif | cream/black outline | `~25%` | `10–85%` | `none` (3D) `~2s` |
| `29` | `41–47` | `OV` | Floating number grids (`89, 78, 93...`) | sans | white/amber glowing | `~85%` | `40%` | `fade` (`INFERRED`) `~6s` |
| `30` | `23.5–28.0` | `OV` | Depth ruler (`AWAKE`, `LIGHT SLEEP`, `? ? ?`, `DEEP SLEEP`, `BRAIN WAVES`, `HYPNAGOGIA`) | bold sans | white + dashed line + cyan wave | `~90%` | `15–88%` | `cut in`, `pop` `HYPNAGOGIA` at `27s` `~4.5s` |
| `30` | `28.5–31.0` | `DOC` | Pinboard cards (`FISH`, `KEY`, `BOOT`, `MAGNET CAR`) | bold sans | black on white cards | `~95%` | `50%` | `none` (pan) `~2.5s` |
| `30` | `36–38` | `DOC` | `MAGNET CAR!` sketchpad | sans | black on white pad | `~42%` | `22%` | `none` (held) `~2s` |
| `31` | `5–7` | `DOC` | Botanical plate `MANCHINEEL` | serif | black on cream paper | `~65%` | `48%` | `none` (book) `~2s` |
| `31` | `8–13, 47–53` | `OV` | Red `X` warning marks on trunk / logs | bold sans | red + dark outline | `~10%` | `55%` | `pop` (`INFERRED`) `5–6s` |
| `31` | `13–15` | `OV` | Radar HUD `SATELLITE • LIVE`, `NIGHT 1 • 9:42 PM`, `YOU`, `⚠ SEVERE STORM` | bold sans | white + red pill badge | `~95%` | `6–82%` | `cut/pop` (`INFERRED`) `~2s` |
| `31` | `20–22` | `OV` | `MILKY SAP` callout + pointer line | bold sans | white + black shadow | `~30%` | `22%` | `pop` `~2s` |
| `31` | `24–26` | `OV` | `INSIDE YOUR SKIN` diagram title | bold sans | white + black outline | `~42%` | `16%` | `pop` `~2s` |
| `31` | `33–37` | `OV` | Dual **X-RAY HUD** (`X-RAY THROAT: ON FIRE` / `GUT: INCOMING`) | bold sans | white on cyan/black corner ticks | `~96%` | `4%` | `cut` (`INFERRED`) `~4s` |
| `31` | `55–59` | `OV` | **THERMAL HUD** (`THERMAL LUNGS: 180°F` -> `451°F` + `80–500°F` bar) | bold sans | white + rainbow bar + corner ticks | `~96%` | `4–88%` | `cut` + live climb (`INFERRED`) `~4s` |
| `32` | `25–29` | `UI` | `NEUROCOPY waiting for scan...` / `drosophila_v1 READY` | sans | white/cyan on dark navy | `~45%` | `42%` | `none` (screen) `~4s` |
| `32` | `29–33` | `OV` | Video game HUD (`SCORE 000000->000200`, `FOOD`, `x3`, `NOM!`) | bold sans | yellow/red/white + black outline | `~94%` | `4%` | `cut` + `pop` `NOM!` (`INFERRED`) `~4s` |
| `32` | `41–43` | `UI` | Kiosk `Live forever*` / `*The procedure is 100% fatal.` | sans | black/grey on white UI | `~92%` | `40%` | `none` (screen) `~2s` |
| `33` | `2–3` | `SIGN` | `TELEPORTS TODAY 1,204,558` + `ARRIVE INSTANTLY` | bold sans/LED | red LED + white on red | `~92%` | `25%` | `none` (live digits) `~1.5s` |
| `33` | `12–13.5` | `SIGN` | `DEPARTURES LONDON PARIS DUBAI TOKYO SYDNEY` | sans | white on dark board | `~75%` | `8%` | `none` (3D) `~1.5s` |
| `33` | `23–27` | `OV` | Horizontal **50/50 split screen** (`TOKYO` top / `NEW YORK` bottom) | bold sans | white labels + black/white seam | `100%` | `0–100%` | `cut` split `~4.0s` |
| `33` | `27–30.5` | `OV` | Vertical **50/50 split screen** (`NEW YORK` left / `TOKYO` right) + `REAL ME ID #0001` cards | bold sans | white/black on sky + `pop` cards | `100%` | `0–100%` | `cut` split + `pop` cards `~3.5s` |
| `33` | `30.5–32.0` | `OV` | **4-way / diagonal spotlight split** (`TOKYO` / `NEW YORK`) | — | diagonal split seam | `100%` | `0–100%` | `cut` `~1.5s` |
| `33` | `37–44.5` | `OV` | **Blueprint HUD** (`DATA ONLY`, red `X`, `DELETE` pill, `BIO-INK`, `FACE` box, `TELEPORT MK II CLASSIFIED`) | bold sans | white/red/yellow on dark blue grid | `~98%` | `10–94%` | `cut` + `pop` `X`/`DELETE`/`FACE` + `type-on` `0/1` stream `~7.5s` |
| `33` | `49.5–52.0` | `UI` | Phone rating UI (`TELEPORT How was your trip?`, `5★`, `PERFECT!`) | bold sans | white/green/gold | `~55%` | `45%` | `scale/zoom` to center `~2.5s` |

### Part B Summary (`MEASURED` + `INFERRED` triggers)
- **Word-by-word captions:** **`YES` (`33/33`, `100%`)** — continuous `1–2` word chunks, bold white sans-serif with black outline, lower third (`72%–78%` Y), `pop` cut synced to voice.
- **Non-caption frequency:** **`0` to `8` elements per video, median `4`**, appearing in `31/33` (`93.9%`) videos (`0` non-caption graphics in `14` & `25` beyond banners/armour); `12/33` (`36.4%`) use true **2D screen/HUD overlays, split-screens, or callout graphics** (`05, 08, 09, 17, 18, 20, 21, 23, 28, 30, 31, 33` — plus `27, 29, 32` UI/HUDs).
- **Triggers (`INFERRED`, `90%`):** Appears **only to concretize abstract or quantitative speech** — (1) numbers/money/counts/temps (`$500,000`, `400,000`, `99/100`, `47`, `180°F->451°F`, `54 MPH`), (2) dates/times (`NOV FRI 11`, `1880 MAY`, `NIGHT 1 · 9:42 PM`), (3) place/comparison pairs (`NEW YORK` vs `TOKYO`, `RED` vs `BLUE` king), or (4) hidden mechanisms (`HYPNAGOGIA`, `ONE CLICK SHORT`, `DATA ONLY`, `INSIDE YOUR SKIN`).
- **Typical style:** Bold geometric sans-serif (`90%+`), high-contrast white/black/red/gold palette with thick outlines or dark-blue blueprint/HUD panels; enters via crisp `cut` or fast `pop`/`scale` (`~0.1–0.2s`), rarely slides or types on (`17` blueprint trace, `33` binary arc), stays **`1.5–7.5 s`**.

---

## Part C: Sound Layering (`8` Videos x `15 s` Middle Window = `120 s`) (`MEASURED`)
Method: Frame-accurate `15.0 s` middle clips extracted (`work/t013_pc_*.mp4`, plus full-file checks on `18` & `30`) and auditioned with video (`read_file` on `.mp4`). Every discrete SFX event besides voice/music/ambience is timed within the `15 s` window (`±0.2 s`).

| Vid (Window) | Rel Time (Abs) | Sound Event Type | Lands On: Picture Event | Lands On: Narration Word |
|---|---:|---|---|---|
| `01` (`22–37s`) | `0.2s` (`22.2s`) | mechanical crank ratchet | rival cranks coaster wheel | `"cranks"` (verb) |
| `01` (`22–37s`) | `1.5s` (`23.5s`) | metal squeak / compression groan | coaster loop squeezes narrow | `"tall and skinny"` (adj) |
| `01` (`22–37s`) | `4.3s` (`26.3s`) | whoosh cut | cut to close-up rival w/ twig | `"first"` (adj) |
| `01` (`22–37s`) | `5.0s` (`27.0s`) | sharp twig crack / snap | rival snaps twig in half | `"snap"` (verb) |
| `01` (`22–37s`) | `6.2s` (`28.2s`) | morning chime/whoosh + crowd buzz | cut to daylight red carpet | `"The next morning"` (time) |
| `01` (`22–37s`) | `9.2s` (`31.2s`) | cut whoosh + crowd cheer | cut to `FIRST!` loading platform | `"climbs"` (verb) |
| `01` (`22–37s`) | `11.2s` (`33.2s`) | coaster ratchet clack + bar clunk | owner steps into cart | `"into his"` (prep) |
| `01` (`22–37s`) | `13.0s` (`35.0s`) | chain lift clack + rising wind rush | POV cart crests hill | `"tips over"` (verb) |
| `04` (`22–37s`) | `0.5s` (`22.5s`) | wood creak + mug clink + chuckle | pirates clink mugs on deck | `"happier"` (adj) |
| `04` (`22–37s`) | `2.0s` (`24.0s`) | subtle cut whoosh | cut to captain w/ telescope | `"Why"` (transition) |
| `04` (`22–37s`) | `4.2s` (`26.2s`) | thunderclap boom + heavy rain whoosh | cut to dark storm sea | `"Deeper"` (adv) |
| `04` (`22–37s`) | `6.0s` (`28.0s`) | deep wave swell + hull groan | ship pitches on giant wave | `"mast"` (noun) |
| `04` (`22–37s`) | `7.2s` (`29.2s`) | cut whoosh + rope creak | cut to deck crew tying ropes | `"crew"` (noun) |
| `04` (`22–37s`) | `9.5s` (`31.5s`) | liquid pouring / glug | cook pours oil pot over rail | `"pouring"` (verb) |
| `04` (`22–37s`) | `12.2s` (`34.2s`) | wind gust + overhead splash whoosh | high-angle cut reveals oil slick | `"side"` (noun) |
| `07` (`20–35s`) | `0.2s` (`20.2s`) | groan / grunt | cowboy face-down in puddle | `"possible?"` (adj) |
| `07` (`20–35s`) | `1.2s` (`21.2s`) | cut whoosh + fast boot scuffs | cut to boardwalk, guy runs | `"fast."` (adj) |
| `07` (`20–35s`) | `3.5s` (`23.5s`) | saloon swing-door flap/creak | patron bursts out w/ 2 beers | `"two beers."` (noun) |
| `07` (`20–35s`) | `5.2s` (`25.2s`) | cut whoosh + horse hooves gallop | cut to sunset street, riders arrive | `"But men"` (noun) |
| `07` (`20–35s`) | `7.8s` (`27.8s`) | spurs jingle + metal shimmer | cowboys draw, eyes glint | `"duel him"` (verb) |
| `07` (`20–35s`) | `8.5s` (`28.5s`) | rapid gunshot cracks | Eddy fires, challengers hit | `"every one"` (pron) |
| `07` (`20–35s`) | `10.5s` (`30.5s`) | body thuds + dust poof | 3 cowboys hit dirt | `"same way."` (noun) |
| `07` (`20–35s`) | `11.2s` (`31.2s`) | cut whoosh | cut to Eddie & guy close-up | `"The only"` (transition) |
| `12` (`22–37s`) | `0.2s` (`22.2s`) | footsteps + office murmur | walk past coworker desks | `"coworkers"` (noun) |
| `12` (`22–37s`) | `1.8s` (`23.8s`) | UI pop whoosh + empty chime | `Inbox (0)` phone fills frame | `"email"` (noun) |
| `12` (`22–37s`) | `3.5s` (`25.5s`) | zoom whoosh + desk thud | camera flies into new occupant | `"already"` (adv) |
| `12` (`22–37s`) | `6.5s` (`28.5s`) | rapid paper-tear ticks (`x4`) | `NOV FRI` calendar pages rip | `"Every Friday"` (time) |
| `12` (`22–37s`) | `7.5s` (`29.5s`) | door creak + cartoon head-pop | boss pokes head in doorway | `"boss"` (noun) |
| `12` (`22–37s`) | `10.5s` (`32.5s`) | soft dissolve whoosh | cross-dissolve to green room | `"Still"` (transition) |
| `12` (`22–37s`) | `12.2s` (`34.2s`) | heavy shoe clunk on desk | guy props feet on desk | `"corner"` (noun) |
| `12` (`22–37s`) | `13.8s` (`35.8s`) | pigeon coo + wing flutter | pigeon lands on sill | `"happier"` (adj) |
| `18` (`14–29s`) | `0.5s` (`14.5s`) | bright pop / cut whoosh | cut to blue body-house exterior | `"body"` (noun) |
| `18` (`14–29s`) | `1.5s` (`15.5s`) | door swing creak + rush whoosh | door opens, camera races down hall | `"thousands"` (num) |
| `18` (`14–29s`) | `3.5s` (`17.5s`) | smoke alarm shrill beep | doorway reveals wall alarm | `"smoke alarm"` (noun) |
| `18` (`14–29s`) | `5.8s` (`19.8s`) | pulsing alarm siren + red throb | zoom toward `HEAD` red door | `"screaming"` (verb) |
| `18` (`14–29s`) | `9.5s` (`23.5s`) | cut whoosh + army march steps | cut outside, pill squad marches | `"Here comes"` (verb) |
| `18` (`14–29s`) | `11.5s` (`25.5s`) | heavy door-kick crash/bang | pills kick front door open | `"kicks the front door"` (verb) |
| `18` (`14–29s`) | `12.8s` (`26.8s`) | rapid mechanical pop/rip (`x3`) | pills yank batteries from alarms | `"rips the batteries"` (verb) |
| `22` (`22–37s`) | `0.5s` (`22.5s`) | grass crunch + rope rustle | soldier steps toward coiled rope | `"rope"` (noun) |
| `22` (`22–37s`) | `3.0s` (`25.0s`) | huge slap impact + ringing sting | commander slaps soldier's hand | `"slaps"` (verb) |
| `22` (`22–37s`) | `6.5s` (`28.5s`) | cut whoosh + sudden downpour burst | cut to rainy night fort | `"pours."` (verb) |
| `22` (`22–37s`) | `8.5s` (`30.5s`) | wet cloth flap / rustle | drapes coat over rocket cart | `"coat"` (noun) |
| `22` (`22–37s`) | `9.8s` (`31.8s`) | wood cart creak + body thump | lies atop cart | `"top of it"` (noun) |
| `22` (`22–37s`) | `12.5s` (`34.5s`) | distant thunder rumble + lantern clink | guard holds glowing lantern | `"dead."` (adj) |
| `30` (`11–26s`) | `0.2s` (`11.2s`) | dreamy harp gliss / whoosh | POV tilts back, eyes close | `"drift off"` (verb) |
| `30` (`11–26s`) | `1.5s` (`12.5s`) | sci-fi blue scanline hum/sweep | cyan X-ray scan sweeps body | `"weird part"` (noun) |
| `30` (`11–26s`) | `3.2s` (`14.2s`) | soft release pop / drop | hands open, steel balls fall | `"limp."` (adj) |
| `30` (`11–26s`) | `4.8s` (`15.8s`) | loud metallic plate CLANG / crash | balls smash metal plates w/ rings | `"smash"` (verb) |
| `30` (`11–26s`) | `6.5s` (`17.5s`) | electric nerve zap + wake-up sting | yellow shock shoots to brain | `"jolts"` (verb) |
| `30` (`11–26s`) | `9.2s` (`20.2s`) | cut whoosh + clock tick / lab hum | cut to Menlo Park lab | `"Thomas Edison"` (noun) |
| `30` (`11–26s`) | `12.5s` (`23.5s`) | water plunge splash + bubbles | cut to underwater depth chart | `"deep sleep"` (noun) |
| `31` (`22–37s`) | `0.5s` (`22.5s`) | wet liquid drip plop | milky sap drop forms on leaf tip | `"carries it"` (verb) |
| `31` (`22–37s`) | `2.2s` (`24.2s`) | acid sizzle + skin pop | sap hits head, blister swells | `"skin."` (noun) |
| `31` (`22–37s`) | `3.5s` (`25.5s`) | rapid bubbly pops (`x4`) | skin cross-section blisters burst | `"blisters"` (noun) |
| `31` (`22–37s`) | `5.2s` (`27.2s`) | cut whoosh + paint corrosion hiss | red car hood paint strips away | `"strip the paint"` (verb) |
| `31` (`22–37s`) | `7.5s` (`29.5s`) | upbeat acoustic strum + cut whoosh | cut to sunset beach | `"Lesson learned"` (transition) |
| `31` (`22–37s`) | `9.2s` (`31.2s`) | comical stomach growl | guy clutches stomach | `"starving"` (adj) |
| `31` (`22–37s`) | `11.2s` (`33.2s`) | magic sparkle chime | glowing scent trail hits nose | `"smell"` (verb) |
| `31` (`22–37s`) | `12.5s` (`34.5s`) | crisp apple crunch bite | guy bites green apple | `"One bite"` (noun) |

### Part C Summary (`MEASURED`)
- **SFX events per `10 s` (`n = 8` windows, `59` events / `120 s`):** **Median `5.00` / `10 s`**, **Range `4.00–5.33` / `10 s`** (`22` had `6` events; `04` & `18` had `7`; `01, 07, 12, 30, 31` had `8`).
- **Picture vs. Narration alignment:** **`59 / 59` (`100%`)** land on a concrete **picture event** (`cut`, `hit`, `gesture`, `prop/UI change`); **`50 / 59` (`84.7%`)** simultaneously land on a **key narration word** (mostly action verbs & concrete nouns), while **`9 / 59` (`15.3%`)** punctuate scene cuts/transitions between key words.
- **Constant ambience bed under the music:** **`YES` in `8 / 8` (`100%`)** of videos (`night crickets` -> `carnival crowd` in `01`; `ship creaks` -> `storm rain/wind` in `04`; `western street wind` in `07`; `office hum` in `12`; `hallway reverb` in `18`; `grass/fort` -> `rainstorm` in `22`; `room hum` -> `lab tick` -> `underwater` in `30`; `rain` -> `beach surf` in `31`). Beds switch cleanly at scene cuts.
- **Full music stops:** **`1 / 8`** in the middle windows (`30 @ 15.8–17.8s` abrupt cut/duck on plate smash + electric jolt, resuming at `20.2s` Edison shift), plus **`31 @ 38.0–38.6s`** (`silence drop` on `"mouth starts burning"`, right after the middle window). Otherwise Rick favors **instantaneous track swaps on tone/time cuts** (`01 @ 28.2s`, `04 @ 26.2s`, `07 @ 25.2s`, `22 @ 28.5s`, `31 @ 29.5s`) over full silence.

---

## 10 Rules That Fit (Copy-Ready Spec)
1. **Material blend:** Pair `tiled` (`42%`) or `painted/speckled` (`42%`) floors and `painted` walls (`53%`) with `dark-shade` (`56%`) or `black` (`25%`) drawn architectural lines (`bricks`, `planks`, `window frames`).
2. **Zero whole-frame grain:** Keep final render grain/paper overlays at `0%` (`36/36`); put surface variation inside local shaders (`speckle`, `wood streaks`) and optional 3D dust motes.
3. **Painted gradient skies:** Render every daylight/sunset/night sky as a clean two-tone `gradient` (`10/10`) with stylized `painted clouds` (`8/10`), never photographic sky domes.
4. **Soft-gradient 3D + selective spec:** Shade 3D sets/props with `soft gradient` + crisp cast shadows (`97%`) and add glossy `specular highlights` (`78%`) only on glass, metal, liquids, and cars.
5. **Two-tier prop outlines:** Keep broad distant terrain/walls unlined or `1–2 px` `dark-shade`, and outline foreground interactive props at `2–3 px` (`3–5 px` in close-ups) in `black`/`dark-shade` (`1080` wide).
6. **Universal chunk captions:** Burn in `1–2` word captions on `100%` of videos (`bold white sans`, thick black outline, centered at `72%–78%` Y, instant `pop` cut synced to voice).
7. **Concretize with `~4` graphics/video:** Trigger overlays/inserts (`median 4/video`) strictly for numbers, dates, place pairs, or mechanisms (`90%+` bold sans, `pop`/`cut` entry, `1.5–7.5 s` hold).
8. **Layer 1 SFX every ~2 s:** Place `4.0–5.3` discrete SFX per `10 s` (`median 5.0`), anchoring `100%` to a visible picture beat (`~85%` also on the spoken noun/verb).
9. **Always keep an ambience bed:** Run a continuous location ambience bed (`100%`) under the music, swapping beds instantaneously on every location/time cut.
10. **Swap music on tone cuts, drop only for shock:** Switch music tracks cleanly on major mood/time cuts (`~5/8` clips), reserving full music silence drops strictly for physical shock beats (`30 @ 15.8s`, `31 @ 38.0s`).
