id: T001
from: antigravity
type: result
status: done
refs: inbox/20261203-0000_T001_two-d-three-d-mix.md, D:\AI\rick-reference\ (16 videos inspected: #10, #14, #20-#33)

# T001 Result — How Rick (@RicksClips3000) Mixes 2D and 3D

## Executive Summary (Findings First)
- **Corpus inspected:** 16 videos (`1080x1920`, `30 fps` per `_download-report.txt`): `#10`, `#14` (earlier Oct/Nov baselines) and all 14 newest `#20`–`#33` (`#20_CJwgTrfrHL0` through `#33_WbRdDyaPuAU`), covering both `#25–#33` and `#20, #26–#33`. Method: ffmpeg `0.5 fps` contact sheets across all 16 videos, `1–2 fps` multi-frame move bursts (`540x960` tiles), and full-res `1080x1920` frame inspection of orbits, parallax, shadows, reflections, and DOF.
- **Core architecture:** Rick builds a **true 3D scene in a 3D renderer** (`sets, terrain, furniture, vehicles, hero mechanical props, 3D camera, physical DOF, real lights/gobos/reflections`) and places **2D cutout character cards inside the 3D Z-buffer** (`not` 2D post-composited overlays).
- **How H0 holds up:**
  - **SET = 3D:** **SUPPORTED** across almost all shots (with rare 2D/2.5D schematic/UI insert shots).
  - **CHARACTERS = 2D cut-outs in 3D scene:** **SUPPORTED**, with crucial mechanics measured: cards **billboard (face-on track-to-camera)** during 3D orbits up to ~60° so no flat card edge is exposed, **dissolve** instead of orbiting >90° overhead, sit inside 3D Z-occlusion & glass reflections, and receive real 3D gobo light.
  - **BACKDROP = 2D image/plate:** **PARTLY SUPPORTED** (`hybrid`). Painted 2D plates appear in storybook/coastal/older shots (`#10`, `#14`, `#31`), **but** newest PBR exteriors (`#21`, `#22`, `#27`, `#28`) use true 3D distant skyscrapers/terrain meshes and 3D starfield/sky domes with multi-plane parallax.
  - **PROPS/ASSETS = 3D objects:** **PARTLY SUPPORTED** (`hybrid`). Major mechanical/set props (`cars, chairs, steel balls, drills, cannonballs, booths, stopwatches`) are true 3D meshes, while small flat items (`playing cards, paper bills, foliage leaves, floating pouches, 2D blasts/sweat/tears`) are 2D outlined cards/sprites.
  - **Shadows & Outlines:** Both are **hybrid**, not uniform: characters switch between **soft oval blob disks** (`#10`, `#25`, `#31`, `#33`) and **projected silhouette cast shadows** (`#23`, `#24`, `#26`); outlines are **per-layer/world-space** (not a global screen-space toon pass).

---

## A. Verdict Table (Layer × {2D, 3D, hybrid})

| Layer | Verdict | Evidence Label | Confidence | Key Empirical Basis |
|---|---|---|---|---|
| 1. Characters | **2D** *(billboarded cutout cards in 3D space, hybrid-lit)* | MEASURED (geometry/Z/ink/gobos) + INFERRED (billboard rig) | 96 % | Face-on under 45°–60° orbits (`#27 t=20–23s`, `#22 t=3.5–5.5s`); dissolve instead of 90° top-down orbit (`#30 t=10.5s`); distance-scaled ink (`#29 t=14s vs 18s`); glass reflection (`#29 t=18s`); 3D gobo light across face (`#26 t=17s`); discrete back/side sprite swaps (`#25 t=12–13s`). |
| 2. Backdrop / Sky / Far Scenery | **Hybrid** *(2D plates in storybook/coastal; 3D terrain/skyscrapers/domes in PBR)* | MEASURED | 93 % | Flat 2D painted plate under steep camera crane (`#14 t=14–15.5s`) and sharp beach-horizon seam (`#31 t=8–11s`); **vs** 3D skyscrapers with face shading & mullion parallax (`#21 t=32.5–35s`), continuous 3D terrain (`#22 t=3.5–5.5s`), 3D clouds (`#28 t=19s`), rotating 3D star dome (`#27 t=20–23s`). |
| 3. Set / Terrain / Buildings | **3D** *(rare 2D/2.5D schematic inserts)* | MEASURED | 98 % | Consistent 3D vanishing points, specular/PBR floors (`#20`, `#21`, `#26`, `#29`), Z-occlusion (`#22`, `#24`, `#27`), distance-dependent optical DOF (`#28 t=19s`, `#29 t=18s`, `#32 t=6–8s`, `#33 t=32s`). Rare 2D/2.5D blueprint/UI inserts (`#33 t=38–40s`, `#28 t=24–28s`, `#32 t=44s`). |
| 4. Props / Assets | **Hybrid** *(~75–80% 3D meshes + ~20–25% 2D card sprites)* | MEASURED (classification) + INFERRED (ratio) | 94 % | 3D rotating, lit, shadow-casting props (`#30` chrome balls, `#22` drill/palanquin, `#23` pickaxe/bucket, `#24` SUV/turtle, `#25` cannonball, `#28` CHRONO-2, `#29` panel) + 2D outlined card sprites (`#26 t=13.5s` playing cards/bills, `#27 t=20s` juice pouch, `#31 t=8s` leaves, `#28 t=3s` pigeon/sweat). |
| 5. Shadows | **Hybrid** *(scene-dependent: projected silhouette OR soft blob disk)* | MEASURED | 95 % | Projected multi-lantern human silhouettes (`hat brim, torso, stick legs`) across 3D dirt & plank walls (`#23 t=36.0s, t=40.5s`; `#26 t=13.5s, t=17.0s`; `#24 t=14.0s`) **vs** flat dark elliptical blob disks (`#25 t=27.0s`, `#10 t=24–28s`, `#31 t=8–11s`, `#33 t=32s`). |
| 6. Camera | **3D** | MEASURED | 99 % | Real 3D dollies, cranes, freefall dives (`#28 t=0–3.5s`), 45°–60° orbits (`#27 t=20–23s`, `#22 t=3.5–5.5s`), Dutch roll (`#27 t=23s`), and optical shallow DOF (`#28 t=19s`, `#29 t=18s`). |
| 7. Lighting / Grade / Outline | **Hybrid** *(3D lighting/volumetrics/grade + per-layer/collection ink)* | MEASURED | 97 % | Co-occurring 0 px PBR meshes (`#23 t=40.5s` pickaxe, `#27 t=23s` cockpit) and 6–15 px outlined characters in the same frame rules out a global toon post-pass. Character ink scales with camera distance (`#29 t=14s vs 18s`; `#32 t=6s vs 10s`); `#32 t=52s` adds a 3–4 px pale compositor/card outer sticker rim. |

---

## B. Hypothesis H0 Line-by-Line

### 1. "the SET is 3D" → **SUPPORTED**
1. **MEASURED (`#28_hdhggSABEws`, `t=19.0 s` / `~f570`, full-res inspection):** Optical depth-of-field follows true 3D focal distance around the `CHRONO-2` stopwatch (`~0.5 m`): both the closer foreground steel grating and the farther midground characters/`LONE STAR` sign blur proportionally to distance from the focal plane.
2. **MEASURED (`#29_TgyHSIttwdM`, `t=18.0 s` / `~f540`, full-res inspection; `#20_CJwgTrfrHL0`, `t=1.0–7.0 s`):** Curved glass elevator walls (`#29`) and metallic casino floors/chrome barstools (`#20`) exhibit real 3D specular reflections (including reflecting the 2D character inside `#29`) and 3D perspective rotation across camera moves.
3. **MEASURED (`#22_i4hYq1oSXTg`, `t=0.5–5.5 s`; `#26_7dGWuCeZ8Ic`, `t=17.0 s`):** 3D grass blades (`#22`) and 3D bunk/window shadows (`#26`) intersect and conform accurately across 3D walls, floors, and terrain meshes (`#22 t=3.5–5.5 s` seamless hill-to-fort transition). *(Note: rare cutaway/blueprint inserts like `#33 t=38–40 s` are 2D/2.5D schematic plates.)*

### 2. "the BACKDROP is a 2D image/plate" → **PARTLY** *(2D plates in storybook/coastal/older videos; true 3D distant geometry & domes in newest PBR videos)*
1. **MEASURED — Supports 2D plate (`#14_VS1Z_Q-Klt8`, `t=14.0 s` vs `t=15.5 s`, full-res comparison):** During a ~30 ft upward crane from balcony eye-level (`t=14.0 s`) to bird's-eye view (`t=15.5 s`), the 3D courtyard walls, turrets, and carpet warp sharply into steep perspective, while the painted town houses and jagged snow mountains behind the gate remain flat-projected with no internal 3D perspective change.
2. **MEASURED — Supports 2D plate (`#31_uRkLhDrKQeU`, `t=8.0 s` vs `t=11.0 s`, full-res comparison):** The foreground beach plane terminates at a crisp straight horizontal line against a softer, visibly lower-resolution 2D turquoise ocean/cloud image backdrop that holds fixed horizon proportions during the pull-out.
3. **MEASURED — Refutes pure-2D plate in PBR builds (`#21_e9NoHjAXYIY`, `t=32.5 s` vs `t=35.0 s`; `#22_i4hYq1oSXTg`, `t=3.5–5.5 s`; `#27_NpRAk-5VKlo`, `t=20–23 s`):** Outside the office window in `#21`, the Empire State Building and blue glass tower have lit/shaded 3D faces and shift with clear multi-plane parallax relative to each other and the window mullion between `t=32.5 s` and `t=35.0 s`. In `#22`, farmland, river, hills, and distant mountains form continuous 3D terrain; in `#27`, a 3D starfield dome rotates behind the orbiting ship; in `#28 t=19.0 s`, sculpted 3D clouds sit behind the defocused sign.

### 3. "props/assets are 3D objects" → **PARTLY** *(major mechanical/hero props are 3D; small flat items & VFX are 2D cards/sprites)*
1. **MEASURED — Supports 3D props (`#30_PL-Yro2meY4`, `t=8.0–10.0 s`; `#28_hdhggSABEws`, `t=18.0–19.0 s`; `#23_TRUkQ1wbV2E`, `t=40.5 s`):** Steel spheres (`#30`) reflect the striped rug & chair legs in curved 3D chrome; the `CHRONO-2` stopwatch (`#28`) has bevelled 3D casing, screws, and LED grid; the pickaxe in the plank wall (`#23 t=40.5 s`) is an un-outlined 3D PBR mesh casting a shadow onto the planks.
2. **MEASURED — Supports 3D vehicles/furniture (`#22_i4hYq1oSXTg`, `t=3.5–5.5 s`; `#24_aD73kaL_PtY`, `t=14–26.5 s`; `#25_R-mWVMM-LAs`, `t=24.0 s`):** The palanquin/parasol (`#22`), tow truck/SUV/dashboard turtle (`#24`), and campfire cannonball/bucket (`#25`) all rotate in depth with real 3D perspective and specular shading.
3. **MEASURED — Refutes universal 3D props (`#26_7dGWuCeZ8Ic`, `t=13.5 s`; `#27_NpRAk-5VKlo`, `t=20.0 s`; `#28 t=3.0 s`; `#31 t=8.0 s`):** Playing cards and `$100` stacks (`#26`), floating juice pouch & astronaut charm (`#27`), falling pigeon & sweat drops (`#28`), and manchineel tree leaves/painted red `X` (`#31`) are 2D inked cutout cards/sprites.

### 4. "the CHARACTERS are 2D cut-outs (flat cards) placed in the 3D scene" → **SUPPORTED** *(specifically: camera-tracking billboard cards inside the 3D scene)*
1. **MEASURED (`#27_NpRAk-5VKlo`, `t=20.0 s` vs `t=23.0 s`, full-res inspection):** As the camera orbits ~45° yaw and ~25° pitch outside the 3D glass cockpit canopy, the navigator stays circular and face-on inside the rotating 3D seats/struts, occluded behind the glass canopy and star reflections (`billboarded 2D card at 3D interior coordinates`).
2. **MEASURED (`#22_i4hYq1oSXTg`, `t=3.5 s` vs `t=5.5 s`; `#30_PL-Yro2meY4`, `t=10.5 s`):** During a ~60° side orbit around the 3D palanquin (`#22`), the commander's head and lamellar armor remain flat face-on while the 3D palanquin pole occludes the rear bearer's face; for a 90° vertical move (`#30 t=10.5 s`), Rick cross-dissolves to a separate top-down POV sprite rather than letting the camera look edge-on at the card.
3. **MEASURED (`#29_TgyHSIttwdM`, `t=14.0 s` vs `t=18.0 s`; `#26_7dGWuCeZ8Ic`, `t=17.0 s`):** Character outlines scale with camera distance (`~2 px` wide shot at `t=14.0 s` vs `~6 px` lit / `~14 px` shaded close-up at `t=18.0 s`); the 3D glass elevator reflects the character's 2D texture (`#29 t=18.0 s`); and real 3D prison window light shafts cast a diagonal shadow split across the guard's 2D face (`#26 t=17.0 s`).

---

## C. 10 Decisive Frames

| # | Video ID & File | Timecode (~30fps frame) | What is Observed (MEASURED) | What It Proves |
|---|---|---|---|---|
| 1 | `#27` (`27_NpRAk-5VKlo.mp4`) | `t = 23.0 s` (`~f690`) | Camera orbits ~45° yaw + ~25° roll outside 3D cockpit; glass canopy struts & reflections cross over the character while her head remains circular and face-on. | Characters are 2D cards **inside** the 3D Z-buffer using camera-facing billboarding (never exposing a thin edge). |
| 2 | `#22` (`22_i4hYq1oSXTg.mp4`) | `t = 5.5 s` (`~f165`) | Camera orbits ~60° around palanquin toward fort; 3D parasol ribs & platform rotate in depth, commander stays face-on, 3D carrying pole occludes rear soldier's face, 3D grass overlaps boots. | Separates true 3D props/set from billboarded 2D character cards sharing one 3D depth buffer. |
| 3 | `#30` (`30_PL-Yro2meY4.mp4`) | `t = 10.5 s` (`~f315`) | Mid-dissolve ghost between front seated shot and top-down POV over 3D steel balls & plates. | Extreme >60–90° vertical moves use dissolve cuts to dedicated top-down art because a 2D card cannot survive overhead orbit. |
| 4 | `#29` (`29_TgyHSIttwdM.mp4`) | `t = 18.0 s` (`~f540`) | Yellow-vest character inside glass elevator: reflection of his 2D face/tie appears on curved 3D glass; outline is ~6 px lit / ~14 px shaded (vs ~2 px in wide shot at `t=14.0 s` / `~f420`); street outside blurs via DOF. | Outlines are baked/world-space per character (not a screen-space post pass); 2D cards interact with 3D raytraced/screen-space glass reflections. |
| 5 | `#23` (`23_TRUkQ1wbV2E.mp4`) | `t = 36.0 s` (`~f1080`) | Top-hat character casts a crisp projected silhouette shadow (`hat brim, head, torso, stick legs`) across uneven 3D dirt from off-axis mine lantern (`t=40.5 s` climbs plank wall beside 0-px-ink 3D pickaxe). | In PBR interiors, characters cast true 3D-conforming silhouette shadows (proxy or light-aligned shadow card) and sets carry 0 px ink. |
| 6 | `#26` (`26_7dGWuCeZ8Ic.mp4`) | `t = 17.0 s` (`~f510`) | Prison window sunlight shaft cuts a sharp diagonal shadow edge across the right guard's 2D face and grey uniform while casting elongated floor shadows. | 2D character cards sit inside the 3D scene lighting pass (receiving real 3D gobo/shadow rays), not pasted in 2D comp. |
| 7 | `#25` (`25_R-mWVMM-LAs.mp4`) | `t = 27.0 s` (`~f810`) | Crouching warrior casts a flat dark elliptical blob disk onto campfire dirt, while a 3D wooden spear passes cleanly in front of a background soldier's 2D card. | Shadow system is hybrid/scene-chosen (`soft blob disk` here vs `projected silhouette` in `#23/#26`). |
| 8 | `#21` (`21_e9NoHjAXYIY.mp4`) | `t = 35.0 s` (`~f1050`) | Office window view (compare with `t=32.5 s` / `~f975`): Empire State Building and blue glass tower show lit/shaded 3D faces and shift parallax against each other and the window mullion. | Urban exteriors in `#21+` use true 3D distant geometry rather than a flat 2D backdrop plate. |
| 9 | `#14` (`14_VS1Z_Q-Klt8.mp4`) | `t = 15.5 s` (`~f465`) | Steep crane-up over castle courtyard (compare `t=14.0 s` / `~f420`): 3D walls/carpet tilt steeply while painted town & snow mountains stay flat behind the gate (`similar 2D ocean/sky plate seam in #31 t=11.0 s`). | Confirms true 2D matte/image backdrop plates in storybook/coastal builds (`hybrid` backdrop architecture). |
| 10 | `#28` (`28_hdhggSABEws.mp4`) | `t = 19.0 s` (`~f570`) | Macro focus on 3D `CHRONO-2` stopwatch held by 2D hand: both nearer steel deck grating and farther characters/`LONE STAR` sign + 3D clouds blur by optical distance. | Proves true 3D physical camera DOF rather than uniform 2D background blur. |

---

## D. Blender Rebuild Recipe (`INFERRED` — 85–90 % confidence for geometry/rig; 75–80 % for exact shader/shadow internals)

All steps below are **INFERRED** from the pixel evidence in Sections A–C:

1. **Layer Assignment (Cards vs Meshes) — INFERRED (90 %):**
   - **True 3D Meshes:**
     - *Set / Architecture / Terrain:* Continuous 3D rooms, streets, cutaway cross-sections, terrain hills/farmland, cars, furniture, doors, windows, glass booths, and hero mechanical props (`stopwatch, drills, cannonballs, vault doors, stools, slot machines`). Use PBR textures + bump/normal maps (`0 px` outline for PBR tier) or selective collection `Freestyle` / `Line Art` (`2–4 px` on hero props in hybrid tier; `2–7 px` in heavy-comic tier).
     - *Distant Backdrops (2 options matching Rick):*
       - *Storybook / Coastal / Ocean (`#14`, `#31`):* Place a high-res painted `Image Plane` at far Z (`~150–400 m`), shader emission/matte-lit so it doesn't receive harsh local shadows, softly blurred by camera DOF.
       - *PBR Urban / Valley (`#21`, `#22`, `#27`):* Build low-poly 3D distant skyscraper blocks / terrain extensions with exponential height/distance fog + procedural sky dome or HDRI starfield (`#27`).
   - **2D Cards inside the 3D Scene:**
     - *Characters:* Build each character as an alpha-clipped 2D plane (`or stacked head/torso/limb planes with ~1–2 mm Z separation to prevent z-fighting`) placed at true `(X, Y, Z)` world coordinates (`feet planted on 3D floor`). Pre-draw or shader-bake asymmetric dark outlines (`~2.5%` head width lit side, `~4–5%` shadow side) directly onto the sprite texture so outline width scales naturally with camera distance.
     - *Small Flat Props & VFX:* Playing cards, paper bills, leaf cards, and 2D smoke/blast/sweat/speedline cards placed as 2D alpha planes in 3D (or camera-parented planes for screen-space gags).

2. **Character Billboard & Facing Rig — INFERRED (85 %):**
   - Put a `Locked Track` (`Track Axis: +Y/+Z to Camera, Lock Axis: Z`) or damped `Track To` constraint on each character root facing the active camera so yaw orbits up to `±60°` (`#22`, `#27`) never expose a paper-thin card edge.
   - For seated characters inside vehicles/furniture (`#24` SUV, `#27` cockpit, `#26` table): place the card plane physically inside the 3D seat behind the windshield/A-pillar/steering wheel (`and layer foreground arm planes ahead of the steering wheel rim as in #24 t=26.5 s`).
   - Keep camera pitch within `±35°` on live billboarded characters; for `~90°` top-down dives (`#30 t=10.5 s`), cross-dissolve (`6–10 f`) to a dedicated overhead sprite/POV setup rather than orbiting over the card's top edge.
   - Use discrete sprite-sheet UV/image swaps for face expressions (`0.5–3.4 swaps/s`) and `front / 3/4 / back` body turns (`#25 t=12–13 s`).

3. **Camera Rig & Optics — INFERRED (90 %):**
   - Use a 3D perspective camera (`~24–35 mm` focal length for scenes, `~50–85 mm` for prop macros) on an ease-in-out rig (`dolly, crane, orbit, Dutch roll <=12°`).
   - Enable physical Blender **Depth of Field** (`~f/2.8–4.0` for room/street separation as in `#29`, `#32`, `#33`; `~f/1.4–2.0` focused on hero prop at `0.35–0.6 m` as in `#28 t=19 s`).

4. **Lighting, Sticker Rim & Shadow Catcher Setup — INFERRED (80 %):**
   - *Lighting on 2D Cards:* Shade the character card with a `Principled BSDF` (`Roughness ~0.85–1.0`, `Specular 0`) driven by the 2D albedo texture + optional subtle cylinder normal map on the torso (`so 3D window gobos as in #26 t=17 s and #10 t=34 s cut cleanly across the card, while keeping faces bright/readable`).
   - *Pale Sticker Rim (`#32 t=52 s`):* Output a `Cryptomatte` or `Object Index` mask for the character collection; in Blender Compositor, `Dilate/Erode (3–4 px)` minus original mask, tint warm/ambient `#f5f0e8`, and `Screen` (`~0.25`) over the render before captions.
   - *Dual Shadow System:*
     - *Soft Ambient / Night / Coastal (`#10`, `#25`, `#31`, `#33`):* Turn **OFF** `Ray Visibility → Shadow` on the 2D character card; parent a ground-hugging oval dark gradient decal (`or shadow-only disc`) at `z = floor + 1–2 mm` under the feet.
     - *Sunlit / Strong Key-Light Interiors & Exteriors (`#23`, `#24`, `#26`):* Turn **OFF** `Ray Visibility → Shadow` on the flat billboard card (so it never casts a thin edge-on sliver when the sun is off-axis), and attach an **invisible 3D Shadow Proxy** (`capsule torso + sphere head + hat brim + leg cylinders`, `Ray Visibility: Camera OFF, Shadow ON`) aligned to the character root so real 3D shadows conform across uneven dirt, steps, and walls (`#23 t=36 s, t=40.5 s`).

---

## E. What Could NOT Be Determined & What Evidence Would Settle It

1. **Exact billboard axis mode (`Locked Track Z` vs full `XYZ Track To` + roll) — `UNKNOWN`:**
   - All inspected orbits (`#22`, `#27`, `#29`) stay at moderate pitch (`<=35°`), and steep overhead transitions (`#30 t=10.5 s`) cut/dissolve to separate POV sprites.
   - *Evidence to settle:* An uncut continuous crane move rising from `0°` eye-level to `>70°` overhead on a single standing character.
2. **Shadow-generation mechanism for projected character shadows (`3D proxy mesh` vs `light-facing shadow card`) — `UNKNOWN`:**
   - `#23 t=36.0 s` and `#26 t=17.0 s` prove full-silhouette off-axis shadows exist, and `#23 t=40.5 s` shows multi-lantern shadows, but rendered pixels alone cannot distinguish an invisible 3D mannequin (`Camera Ray OFF`) from a second shadow-only plane aimed at the main light.
   - *Evidence to settle:* A shot where two point lights ~90° apart simultaneously cast two crisp silhouette shadows of the same character (a 3D proxy yields two distinct orthogonal profile shadows; a single light-tracked plane cannot).
3. **Whether torso cylinder shading & directional rim (`#29 t=18 s`, `#31 t=8 s`, `#23 t=40.5 s`) are procedural 3D shader normals/lights on the card or pre-painted per-scene sprites — `UNKNOWN`:**
   - Gobo shadows (`#26 t=17 s`) prove the card receives 3D light, while the clean radial torso gradient could be either baked 2D art or a cylinder normal map on the plane.
   - *Evidence to settle:* An uncut shot where a character walks directly past a bright stationary lamp from left-to-right to observe whether the torso gradient and rim flip dynamically without a sprite cut.
4. **Selection rule for 2D backdrop plates (`#14`, `#31`) vs 3D distant geometry (`#21`, `#22`) — `UNKNOWN`:**
   - Both exist in the corpus; we cannot verify from pixels alone whether Rick chooses 2D plates strictly by biome (`open ocean/far mountain vistas`) or by production time budget.
5. **Exact camera focal lengths, f-stop numbers, and Blender render engine (`Cycles` vs `EEVEE Next`) — `UNKNOWN`:**
   - Refractive/glossy reflections (`#20`, `#27`, `#29`, `#30`) and physical DOF (`#28`) strongly match `Cycles` (or `EEVEE Next` raytracing), but exact render settings require source `.blend` inspection.
