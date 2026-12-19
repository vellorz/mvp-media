id: T006
from: antigravity
type: result
status: done
refs: inbox/20261204-0320_T006_props-research-only.md, outbox/20261203-1610_T001_two-d-three-d-mix_R1.md, outbox/20261203-2133_T005_stockholm-limbs-audio-props_R1.md, D:\AI\mvp-bridge\work\

# T006 Result — Prop Toolchain Evidence, Free 3D Sources, Blender 4.2 Recipes & 30-Prop Catalog

*(Research-only pass: zero downloads, zero `curl`/`yt-dlp` calls, zero writes outside `outbox/` and `STATUS-antigravity.md`.)*

---

## Executive Summary (Findings First)

- **Q1 Toolchain Evidence (`@RicksClips3000`):**
  - **Official creator disclosure:** **UNKNOWN.** Local `yt-dlp` metadata (`work/yt_meta_01.info.json`, `work/yt_meta_28.info.json`) and public channel/creator searches (`https://www.youtube.com/@RicksClips3000`, `channel_id: UC_VeFWlNnRIg558hAeIpJ4w`) reveal **no** software credits, render-engine notes, asset-store links, or creator interviews. Video descriptions repeat only the video title (`tags: []`).
  - **Third-party community replication (SOURCE-CITED, NOT creator-confirmed):** External tutorial creators and GitHub kits reverse-engineering the `@RicksClips3000` look cite **Blender**, **Three.js / Remotion**, **Claude / Claude Code**, and **ElevenLabs / Fish Audio** (`github.com`, `thecreativesystem.io`, `youtube.com`).
  - **Pixel-level inference (`INFERRED`):** True 3D raytraced/PBR renderer (`Cycles` or raytraced `EEVEE Next`, **85–90%**) evidenced by optical DOF (`#28 t=19.0 s`), curved glass/chrome reflections of 2D character cards (`#29 t=18.0 s`, `#30 t=8.0–10.0 s`), 3D gobo shadow splits (`#26 t=17.0 s`), and `Track-To` zenith gimbal twist (`#02 t=38.80–38.90 s`). Asset stores & exact TTS/NLE remain **UNKNOWN**.
- **Q2 Free 3D Prop Sources (`$0`, `CC0` / `CC-BY`):** Listed **10** verified free sources (**Poly Haven, Kenney.nl, Quaternius, KayKit, Tiny Treats, Poly Pizza, Khronos glTF-Sample-Assets, ambientCG, ShareTextures, Smithsonian 3D**) with licenses, formats, prop classes, attribution rules, and **one verified direct URL to a specific small example asset per source** (**SOURCE-CITED**).
- **Q3 Blender 4.2 Build Recipes (`INFERRED`):** Concise primitives/modifiers, PBR shader values, bevel sizes, emissive setups, and outline rules (`0 px` PBR vs `2–3 px` Freestyle) for all 8 requested prop classes.
- **Q4 Props Catalog (`30` directly inspected props across `19` videos, `MEASURED`):** Sets, vehicles, furniture, containers, reflective spheres, glass pods, and hero mechanical props are consistently **3D meshes** (`~75–80%`), while flat paper currency/newspapers/Polaroids/cards, leaves, VFX, and close-up inked fruit (`#31`) are **2D inked cards** (`~20–25%`). Hand-prop contact relies on **`hand-over-object`** black circular/pill mittens overlapping grips/rims rigidly (`0` mesh bend/stretch), flipping to **`object-over-hand`** only when a wide flat sheet (`#03` newspaper) faces the camera.

---

## Q1. Toolchain Evidence for `@RicksClips3000`

### 1. Official Channel & Metadata Checks (`UNKNOWN` for creator-stated toolchain)
- **Channel identity (`SOURCE-CITED`):** `Ricks Clips` (`@RicksClips3000`, `channel_id: UC_VeFWlNnRIg558hAeIpJ4w`), URL: [https://www.youtube.com/@RicksClips3000](https://www.youtube.com/@RicksClips3000); channel creation date listed as `2025-08-26` on [channelbirthday.com](https://channelbirthday.com/) and tracked on [viewstats.com](https://www.viewstats.com/).
- **Video metadata (`MEASURED` from existing local files `work/yt_meta_01.info.json` and `work/yt_meta_28.info.json`):**
  - `#01` (`QlDPMzGmYac`): `description` = `"This Shape Saved Roller Coasters"`, `categories` = `["Entertainment"]`, `tags` = `[]`. No software, asset-store, or voice credits.
  - `#28` (`hdhggSABEws`): `description` = `"The Scientist's Insane Time Test"`, `categories` = `["Entertainment"]`, `tags` = `[]`. No software, asset-store, or voice credits.
- **Creator interviews / pinned notes / tool-credit lines:** **UNKNOWN.** Web searches across YouTube, Reddit, and creator profiles found no verified interview, pinned comment, or official disclosure from the `@RicksClips3000` creator naming their 3D app, render engine, 2D drawing tool, asset stores, voice source, or NLE.

### 2. Third-Party Reverse-Engineering Discussions (`SOURCE-CITED` as external speculation only)
- Multiple independent creator breakdowns and open-source replication templates analyze the `@RicksClips3000` style (not confirmed by Rick himself):
  - **The Creative System** (`thecreativesystem.io`) and **YouTube / Reddit / GitHub** tutorials (`github.com`, `revid.ai`, `higgsfield.ai`) document automated replication stacks combining **Blender** (3D environments, lighting, camera paths, DOF, ACES grading) or **Three.js / Remotion**, **Claude / Claude Code** (scripting/storyboarding), and **ElevenLabs / Fish Audio** (deadpan TTS + word-level captions).
  - *Caveat:* These citations prove only what **imitators** use to mimic `@RicksClips3000`, not what `@RicksClips3000` actually uses internally.

### 3. Pixel-Level Toolchain Evidence (`INFERRED` from video + timecode)
- **3D App & Raytraced PBR Renderer (likely Blender Cycles or raytraced EEVEE Next — `INFERRED`, 85–90%):**
  - `#28 t=19.0 s` (`work/t004_28_chrono.png`): True optical shallow Depth of Field blurs both foreground steel grating and background characters/`LONE STAR` sign proportionally around the `CHRONO-2` focal plane (`~0.5 m`).
  - `#29 t=18.0 s` (`work/t004_29_glass.png`) & `#30 t=8.0–10.0 s` (`work/t004_30_chairball.png`): Curved glass elevator wall reflects the 2D character card; chrome steel spheres reflect concentric rug rings and wooden chair legs accurately in 3D raytraced reflections.
  - `#26 t=17.0 s` (`work/26_f510_barslight.png`) & `#23 t=40.5 s, 46.23–47.10 s` (`work/23_f1215_wallshadows.png`): Real 3D window gobos cut diagonally across 2D character faces, and dual point lanterns cast simultaneous diverging shadows.
- **2D Billboard Character Rig inside 3D Z-Buffer (`INFERRED`, 90%):**
  - `#02 t=38.80–38.90 s` (`work/v1_f054.png`–`v1_f057.png` per `T003`): Overhead crane to `~85°` produces a `~90° CCW` head spin characteristic of a 3D `Track-To` zenith gimbal/up-vector twist, while `#22 t=5.5 s` and `#27 t=23.0 s` show 2D character cards Z-occluded behind 3D poles/canopies.
  - `#05, #06, #22, #25, #29` (`T005`): Arms use fixed-length bone segments (`median 0.29x` body height) interpolated **on ones (`30 fps`)** with `0` smear frames and discrete 1-frame sprite turns (`#17 t=26.7->26.8 s`).
- **Asset Stores & 3D Prop Origin (`UNKNOWN` specific store; `INFERRED` 75% mixed kitbash + custom hero):**
  - Co-occurrence of `0 px` PBR props (`#23 t=40.5 s` pickaxe, `#24 t=26.5 s` Sheriff SUV, `#32` tools/vehicles) with custom hero gadgets (`#28 t=19.0 s` `CHRONO-2`, `#29 t=18.0 s` `THE ONE`, `#33 t=0.0 s` `NEW YORK` teleport pod) and 2D inked cards (`#20 t=12.0 s` `$100` bill, `#03 t=31.5 s` newspaper) points to a hybrid kitbash + custom Blender modeling workflow, though exact asset stores remain **UNKNOWN**.
- **Audio & Editing (`INFERRED`, 80%; specific TTS/NLE `UNKNOWN`):**
  - Consistent `-14.1` to `-16.1 LUFS` broadcast loudness, `-38 dBFS` continuous ambience bed, and `1.1–1.8 s` multi-band explosions (`T005`) indicate standard NLE/DAW bus limiting; whether VO is human or AI TTS is **UNKNOWN**.

---

## Q2. 10 Free 3D Prop Sources (`$0`, `CC0` / `CC-BY`) — URLs Only, No Downloads

| # | Source & Portal URL | Licence | Formats | Useful Rick Prop Classes | Attribution Rule | Direct URL to ONE Specific Small Example Asset |
|---|---|---|---|---|---|---|
| 1 | **Poly Haven** ([polyhaven.com/models](https://polyhaven.com/models)) | `CC0 1.0` | `.blend`, `.glb`/`.gltf`, `.fbx` | Realistic PBR chairs/barstools, lamps, clocks, barrels, tools, props | None required | [https://polyhaven.com/a/bar_chair_round_01](https://polyhaven.com/a/bar_chair_round_01) *(Bar Chair Round 01)* |
| 2 | **Kenney.nl** ([kenney.nl/assets/category:3D](https://kenney.nl/assets/category:3D)) | `CC0 1.0` | `.glb`, `.fbx`, `.obj`, `.dae` | Low-poly cars/SUVs, furniture, blasters, tools, retro urban props | None required | [https://kenney.nl/assets/car-kit](https://kenney.nl/assets/car-kit) *(Car Kit)* |
| 3 | **Quaternius** ([quaternius.com](https://quaternius.com/)) | `CC0 1.0` | `.blend`, `.fbx`, `.obj`, `.gltf` | Furniture, house interiors, cars/transport, medieval & sci-fi tools | None required | [https://quaternius.com/packs/ultimatefurniture.html](https://quaternius.com/packs/ultimatefurniture.html) *(Ultimate Furniture Pack)* |
| 4 | **KayKit (Kay Lousberg)** ([kaylousberg.itch.io](https://kaylousberg.itch.io/)) | `CC0 1.0` | `.gltf`, `.fbx`, `.obj` | Stylized furniture, dungeon/restaurant/prototype props | None required | [https://kaylousberg.itch.io/kaykit-furniture-bits](https://kaylousberg.itch.io/kaykit-furniture-bits) *(Furniture Bits)* |
| 5 | **Tiny Treats (Isa Lousberg)** ([tinytreats.itch.io](https://tinytreats.itch.io/)) | `CC0 1.0` | `.fbx`, `.gltf`, `.obj` | Stylized kitchens, bakery/food, park benches, household props | None required | [https://tinytreats.itch.io/baked-goods](https://tinytreats.itch.io/baked-goods) *(Baked Goods Set)* |
| 6 | **Poly Pizza** ([poly.pizza](https://poly.pizza/)) | `CC0 1.0` & `CC-BY 3.0` *(check per model)* | `.glb`, `.gltf`, `.obj` | Single tools (pickaxe), barrels, cars, chairs, food, handhelds | None for `CC0`; credit author for `CC-BY 3.0` | [https://poly.pizza/m/e54e2797-c7b2-424a-bfbc-fb9d1e97fd79](https://poly.pizza/m/e54e2797-c7b2-424a-bfbc-fb9d1e97fd79) *(Pickaxe by Kenney, CC0)* |
| 7 | **Khronos glTF-Sample-Assets** ([github.com/KhronosGroup/glTF-Sample-Assets](https://github.com/KhronosGroup/glTF-Sample-Assets)) | `CC0-1.0` / `CC-BY-4.0` *(per asset `README.md`)* | `.glb`, `.gltf` | Clean PBR hero props (lantern, toy car, boombox, sheen chair) | None for `CC0-1.0` (`Lantern`); credit required for `CC-BY-4.0` (`BoomBox`) | [https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/Lantern](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/Lantern) *(raw `.glb`: [Lantern.glb](https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/Lantern/glTF-Binary/Lantern.glb))* |
| 8 | **ambientCG (3D Models)** ([ambientcg.com/list?type=3DModel](https://ambientcg.com/list?type=3DModel)) | `CC0 1.0` | `.obj`, `.fbx`, `.usdz` (+ 1K–4K PBR maps) | Photogrammetry food/fruit & nature props + PBR surface textures | None required | [https://ambientcg.com/view?id=3DApple001](https://ambientcg.com/view?id=3DApple001) *(3D Apple 001)* |
| 9 | **ShareTextures (Models)** ([sharetextures.com/models](https://www.sharetextures.com/models/)) | `CC0 1.0` | `.blend`, `.fbx`, `.obj` + PBR maps | Desk lamps, interior furniture, office & household props | None required | [https://www.sharetextures.com/models/furniture/desk-lamp-1](https://www.sharetextures.com/models/furniture/desk-lamp-1) *(Desk Lamp 1)* |
| 10 | **Smithsonian 3D Digitization** ([3d.si.edu](https://3d.si.edu/)) | `CC0 1.0` | `.glb`, `.obj`, `.stl` | Historical chairs, clocks, mechanical tools, space capsules | None required | [https://3d.si.edu/object/3d/side-chair:57d30b85-3549-40dc-99c3-255249867462](https://3d.si.edu/object/3d/side-chair:57d30b85-3549-40dc-99c3-255249867462) *(Side Chair)* |

*(Bonus verified $0 pools: **GGBotNet PSX Style Cars** [`CC0`, [ggbot.itch.io/psx-style-cars](https://ggbot.itch.io/psx-style-cars)], **NASA 3D Resources** [Public Domain, [github.com/nasa/NASA-3D-Resources](https://github.com/nasa/NASA-3D-Resources)], and **Sketchfab CC0** filter e.g. `CC0 - Chair 2` by plaggy.)*

---

## Q3. Blender 4.2 Build Recipes for 8 Prop Classes (`INFERRED`)

*(All recipes target `<30 min` procedural/kitbash assembly matching `#20–#33` PBR vs hybrid-inked tiers.)*

| # | Prop Class (Rick Ref) | Primitives & Modifiers | PBR Material Values (`Principled BSDF`) | Bevel Size | Emissive Details | Outline Rule |
|---|---|---|---|---|---|---|
| 1 | **Hero Gadget** (`#28` `CHRONO-2` stopwatch) | Rounded-rect `Cube` casing + `Boolean`/`Inset` screen recess + `Cylinder` top toggle & 4 Phillips corner screws + `Array` (`6x6x2`) LED sphere/dome grid + side grip pads | Casing `#2b2624`, `Metallic 0.35`, `Roughness 0.45`; rubber pads `Roughness 0.85`; lens `Transmission 0.95`, `Roughness 0.05`, `IOR 1.5` | `3–5 mm` casing chamfer (`3` segs); `1–2 mm` bezel | LED domes `#ff2a1a` `Emission Strength 6–12`; crisp white text decals (`OFF/ON`, `CHRONO-2`) | **`0 px`** (PBR hero tier; readable from silhouette + screws + LED glow) |
| 2 | **Car / SUV** (`#21` sedan, `#24` Sheriff SUV) | `Mirror` + `Subsurf` mid-poly body shell; **hollow cabin** (`separate A-pillar/roof/windshield glass` so 2D driver sits inside); 4 instanced wheel/tire cylinders; interior dash + wheel | Paint `Metallic 0.2–0.6`, `Roughness 0.25`, `Coat Weight 0.85`, `Coat Roughness 0.08`; glass `Transmission 0.92`, `Roughness 0.03`, `IOR 1.5`; tire `Roughness 0.85` | `8–15 mm` body panel/arch seams | Headlights `#fff6e0` (`Strength 8–15`); taillights `#ff1818` (`Strength 4–6`); dash gauges (`Strength 2–3`) | **`0 px`** in PBR (`#21/#24`); optional `1–2 px` Freestyle on stylized/retro vehicles |
| 3 | **Chair / Stool** (`#20` barstool, `#30` chair, `#25` stool) | `Cylinder` or `Cube` seat + `Bevel` cushion (`#20`) + 4 tapered `Cylinder` legs + stretcher bars (`Mirror X/Y`) | Wood `Roughness 0.55–0.70` + stretched `Noise` bump; casino vinyl `#c81e1e`, `Roughness 0.35`; chrome base `Metallic 1.0`, `Roughness 0.08–0.12` | `2–4 mm` on wooden seat & legs | None | **`0 px`** in PBR (`#20/#25`); **`2–3 px` Freestyle** on interior/storybook wood (`#30`) |
| 4 | **Chrome Ball** (`#30` steel balls, `#25` cannonball) | `UV Sphere` (`48x24` segs) + `Shade Smooth` + `Subsurf` level 1–2 (eliminates facet wobble in curved reflections) | `#30` Chrome: `Base #e8eaed`, `Metallic 1.0`, `Roughness 0.03–0.06`. `#25` Iron: `Base #1f2226`, `Metallic 0.85`, `Roughness 0.30–0.38` + fine `Noise` bump | `N/A` (smooth sphere) | None | **`0 px`** (curved speculars & world reflections carry readability) |
| 5 | **Vault Door** (`#26` bank vault) | Thick `Cylinder` drum + `Empty`-rotated `Array` (`24x`) locking bolts & hinge lugs + 5-spoke `Torus/Cylinder` handwheel + bevelled gauge header + 2 dial rings | Brass center `#c9a24d`, `Metallic 0.92`, `Roughness 0.28`; steel rim `#8f969e`, `Metallic 0.95`, `Roughness 0.32`; radial `Noise` bump | `4–8 mm` chamfered drum rim & bolts | Subtle backlit gauge faces (`Strength 1.5–2.5`) + engraved `OPENS 9:00 AM MON` plate | **`0 px`** (PBR metal speculars define bolts & spokes) |
| 6 | **Slot Machine** (`#20` `LUCKY 7s`) | `Cube` cabinet with curved top marquee + recessed glass window + 3 `Cylinder` reels (UV symbol strip) + `Cylinder` red `SPIN` dome + bill validator slot | Lacquered trim `Roughness 0.22–0.30`; chrome bezel `Metallic 1.0`, `Roughness 0.08`; window glass `Transmission 0.90`, `Roughness 0.04` | `5–10 mm` cabinet & button collar | Marquee sign + jackpot LEDs (`Strength 4–8`), validator green slot (`Strength 5–7`), `SPIN` button (`Strength 3`) | **`0 px`** (PBR + high-contrast emissive signage) |
| 7 | **Pickaxe / Tool** (`#23` pickaxe, `#26` shovel, `#25` katana) | Tapered `Cylinder` handle (`subtle Bend`) + extruded `Cube` head (`Mirror` + `Crease` on forged edge) | Ash wood `#b8986b`, `Roughness 0.65` + wood `Noise` bump; forged iron `#3a3d42`, `Metallic 0.90`, `Roughness 0.32–0.42` | `1.5–3 mm` on forged blade/pick edges (catches lantern glint) | None | **`0 px`** in PBR (`#23/#26`); `1–2 px` edge-only ink if matched to comic/samurai tier (`#25` hilt) |
| 8 | **Glass Elevator Wall** (`#29` shaft) | Thin curved `Cylinder` arc (`Solidify 12–16 mm`) + brass vertical mullions & curved `Torus` handrail + recessed wood/brass `"THE ONE"` panel with 19 `Cylinder` buttons | Glass `#ffffff`, `Transmission 0.95`, `IOR 1.51`, **`Roughness 0.02–0.04`** *(required so Cycles reflects 2D character cleanly)*; brass `#c59555`, `Metallic 0.92`, `Roughness 0.25` | `2–3 mm` brass moldings & panel trim | Rainbow backlit elevator buttons (`Strength 4–8`) on active floor numbers | **`0 px`** on glass & brass (character card inside carries its own baked ink) |

---

## Q4. Props Catalog (`30` Props from Existing `work\` Frames & Contact Sheets, `MEASURED`)

*(All entries verified directly from existing PNGs in `D:\AI\mvp-bridge\work\` — `02_sheet.png` through `33_sheet.png`, `t004_*.png`, `q4_*.png`, and `t005_*.png`.)*

| # | Video ID | Timecode | Prop | 3D Mesh or 2D Card | Use | Motion Type | Notes (reflection, shadow, outline px, contact) |
|---|---|---|---|---|---|---|---|
| 1 | `#02` | `06.0 s` | Paint mixing bowl & wooden stir stick | 3D mesh | held / stirred | stir / swirl | `02_sheet.png`; overhead macro, ~1–2 px dark outline on rim & stick |
| 2 | `#02` | `58.0–62.0 s` | Knitting needles, yarn ball & pink scarf | 3D mesh (bench/yarn) + 2D/thin (needles/scarf) | held / sat in | rhythmic knit bob | `t004_02_stopwatch.png`, `02_sheet.png`; `hand-over-object` mittens grip needles |
| 3 | `#02` | `60.0–64.0 s` | Analog dial stopwatch | 2D inked prop | held | static hold | `02_sheet.png`; black mitten grips top crown (`~2–3 px` ink outline) |
| 4 | `#03` | `32.0 s` | *The Red Mesa Herald* newspaper | 2D card | held | static / subtle tilt | `t004_03_paper.png`, `03_sheet.png`; **`object-over-hand`** hides both hands behind wide sheet |
| 5 | `#04` | `46.0–48.0 s` | `STORM OIL` tin & copper pot | 3D mesh | set dressing / held | static / pour | `t004_04_tin.png`, `04_sheet.png`; `1–2 px` dark Freestyle outline on 3D metal |
| 6 | `#13` | `44.0 s` | `SOLD!` Polaroid photo | 2D card | held | static / slight tilt | `t005_q1_13_rest.png`, `13_sheet.png`; `hand-over-object` mitten on lower-left corner, shallow DOF |
| 7 | `#13` | `54.0 s` | Brass house key | 2D card / thin mesh | held | lifted | `13_sheet.png`; dark mitten overlaps shaft (`hand-over-object`) |
| 8 | `#16` | `18.0–22.0 s` | Feather quill, wooden stamp & Pardon scroll | 3D mesh (stamp/desk) + 2D/thin (quill/scroll) | held / stamped | writing / stamp press | `t005_q1_16_pardon_02.png`, `16_sheet.png`; `hand-over-object` mittens grip quill & stamp handle |
| 9 | `#20` | `00.0–16.0 s` | `LUCKY 7s` slot machine & red barstools | 3D mesh | set dressing / sat in | reel spin / camera orbit | `20_sheet.png`; chrome pedestal reflections + emissive marquee, `0 px` ink |
| 10 | `#20` | `12.0 s` | `$100` currency bill | 2D card | held / inserted | rigid linear slide | `t004_20_slot.png`, `20_sheet.png`; `hand-over-object` circular mitten + thumb crease, thin ink border |
| 11 | `#21` | `18.0 s` | Red sedan & teal SUV | 3D mesh | sat in / driven | highway cruise / crash | `t004_21_car.png`, `21_sheet.png`; 2D driver cards seated inside 3D glass cabin, `0 px` ink |
| 12 | `#21` | `28.0 s` | Falling `$100` cash bills | 2D cards (instanced) | thrown / falling | flutter / cascade | `21_sheet.png`; crisp outlined 2D rectangles piling around character |
| 13 | `#22` | `00.0–10.0 s` | Wooden rocket launcher & hand crank | 3D mesh | held (crank) / fired | crank spin (`30 angles/s`) | `22_sheet.png`; `0 px` PBR wood/brass, `hand-over-object` mitten on crank handle |
| 14 | `#22` | `04.0 s` | Bamboo palanquin & silk parasol | 3D mesh | sat in / carried | `60°` orbit + sway | `22_sheet.png`; 3D carrying pole occludes rear bearer's 2D card |
| 15 | `#23` | `14.0 s` | *The Hopeful Herald* newspaper | 2D card | held | static / rigid tilt | `23_sheet.png`, `t005_q3_23_bar.png`; **`hand-over-object`** mittens clasp top corners |
| 16 | `#23` | `24.0–28.0 s` | Blue-rim gold pan & wooden water tub | 3D mesh | held (pan) / set dressing (tub) | swirl / dip | `t004_23_goldpan.png`, `23_sheet.png`; `0 px` PBR, two mittens grip pan rim |
| 17 | `#23` | `26.0 s`, `40.5 s` | Wooden-handle steel pickaxe | 3D mesh | held / embedded in wall | swing / static | `t004_23_pickaxe.png`, `23_sheet.png`; `0 px` PBR mesh, casts crisp 3D shadow onto plank wall |
| 18 | `#23` | `48.0 s` | `TIMBERLINE` dynamite stick | 2D card / stylized mesh | held | rigid raise + spark fizz | `t005_q1_23_dyn2_01.png`, `23_sheet.png`; `hand-over-object` mitten wraps middle of stick |
| 19 | `#24` | `26.0 s` | Sheriff SUV, steering wheel & dash turtle | 3D mesh | sat in / driven | highway drive / shake | `t004_24_suv.png`, `24_sheet.png`; `0 px` PBR, mittens layered *in front of* 3D steering wheel rim |
| 20 | `#24` | `16.0–22.0 s` | Folding lawn chair | 3D mesh | sat in | static / blown away | `24_sheet.png`; thin tubular frame + fabric seat, `0 px` ink, grass intersection |
| 21 | `#25` | `08.0 s`, `36.0 s` | Cast-iron cannonball & katana sword | 3D mesh | held / struck | lifted / sparks / blade snap | `q4_25_bomb.png`, `t004_25_cannonball.png`, `25_sheet.png`; `0 px` PBR ball, `~1–2 px` edge glint on sword |
| 22 | `#25` | `32.0 s` | Camp wooden bench & wooden stool | 3D mesh | sat in / set dressing | static | `q4_25_bomb.png`, `25_sheet.png`; `0 px` PBR wood under warm firelight bounce |
| 23 | `#26` | `04.0 s`, `10.0 s` | Bank vault door & brass coin cart | 3D mesh | set dressing / wheeled | static / cart push | `q4_26_vault2.png`, `26_sheet.png`; radial locking bolts, `0 px` PBR steel/brass |
| 24 | `#26` | `12.0 s`, `46.0–58.0 s` | Playing cards + patterned lunchboxes | 2D cards (cards) / 3D mesh (boxes) | held / carried | deal / carry walk | `q4_26_shovel.png`, `26_sheet.png`; `hand-over-object` mittens on lunchbox handles |
| 25 | `#27` | `20.0–23.0 s`, `52.0 s` | Space cockpit canopy + phone & telescope | 3D mesh | sat in / held | `45°` orbit / aim | `27_sheet.png`; glass canopy reflects star dome & occludes navigator 2D card |
| 26 | `#28` | `18.0–19.0 s` | `CHRONO-2` LED stopwatch | 3D mesh | held | macro focus / LED ticks | `t004_28_chrono.png`, `28_sheet.png`; `0 px` PBR, red emissive LEDs, shallow optical DOF |
| 27 | `#29` | `14.0–20.0 s` | Curved glass elevator & `"THE ONE"` panel | 3D mesh | set dressing / pressed | ascent / button glow | `t004_29_glass.png`, `29_sheet.png`; curved glass reflects 2D character card cleanly |
| 28 | `#30` | `00.0–10.0 s` | Chrome steel balls, wooden chair & `$1.29` pie tins | 3D mesh | held / sat in / dropped | on-ones drop | `t004_30_chairball.png`, `30_sheet.png`; raytraced chrome reflects rug; `2–3 px` ink on chair/tins |
| 29 | `#31` | `36.0–38.0 s` | Bitten green manchineel apple (close-up) | 2D card / inked prop | held | bitten / raised | `t004_31_fruit.png`, `31_sheet.png`; heavy `~6–10 px` ink outline + `hand-over-object` thumb crease |
| 30 | `#32` & `#33` | `#32 04.0 s` / `#33 00.0 s` | Glass brain jar (`#32`) & `NEW YORK` glass teleport pod (`#33`) | 3D mesh | carried (`#32`) / entered (`#33`) | carry walk / beam glow | `q4_32_carry.png`, `q4_32_jar.png`, `33_sheet.png`; arms cross *over* `#32` jar front; `#33` pod refracts/occludes 2D character |

### 10-Line Summary: Always 3D vs Always 2D & Hand-Prop Contact
1. **Always 3D (`MEASURED`):** Vehicles/transport (`#21, #22, #24, #27`), furniture/seating (`#02, #20, #24, #25, #29, #30, #33`), large architectural/mechanical devices (`#20` slot machine, `#26` vault, `#29` elevator, `#33` teleport pod), reflective spheres/glass (`#30` chrome balls, `#32` brain jar), and volumetric tools/containers (`#23` pickaxe/pan, `#04` pot/tin).
2. **Hero Close-Up Rule:** Mechanical hero gadgets (`#28` `CHRONO-2`) are built as detailed `0 px` PBR 3D meshes with real emissive LEDs, screws, and shallow DOF; organic close-up snacks/fruit in comic scenes (`#31` bitten apple) may stay heavily inked 2D cards (`6–10 px` outline) to match the character's hand.
3. **Always 2D (`MEASURED`):** Flat paper items (`#03`/`#23` newspapers, `#20`/`#21`/`#26` currency bills, `#26` playing cards, `#13` Polaroid, `#16` scroll, `#28` blueprint), tiny loose foliage/VFX (`#25`/`#32` sweat drops, `#26`/`#31` scattered leaves), and graphic cutaway/UI overlays (`#26` tunnel soil strata, `#31` X-ray/thermal).
4. **Default Hand-Prop Contact (`hand-over-object`):** Rick sells grip primarily by placing a **single fingerless circular/pill black mitten** cleanly *in front of* the prop's handle, rim, or edge (`#20` bill corner, `#23` pickaxe/pan/dynamite, `#28` stopwatch sides, `#30` chrome ball tops, `#32` jar front).
5. **Thumb Detail Only in Macro:** Medium/wide grips use pure circular mittens (`0` fingers, `0` thumb); close-up hero grips (`#20` bill, `#29` button, `#31` apple) add a single rounded thumb crease/nub overlapping the front edge.
6. **Exception (`object-over-hand`):** Only when a wide flat sheet faces camera squarely (`#03 t=32.0 s` *Red Mesa Herald*) does the prop card sit in front of both hands while stick elbows protrude past the left/right edges.
7. **Vehicle & Cockpit Contact:** For seated drivers/pilots (`#21, #24, #27`), the torso/head card sits *inside* the 3D cabin behind glass windshields and A-pillars, while foreground arm/mitten planes layer *in front of* the 3D steering wheel rim (`#24 t=26.0 s`).
8. **Rigid Parenting (`0` Mesh Deformation):** Held props (`#20` bill, `#23` newspaper/dynamite, `#25` sword, `#28` stopwatch) tilt and move rigidly with the grip pivot—never rubber-hose bending or paper-cloth fluttering.
9. **Timing & Interpolation:** Hand-prop gestures animate **on ones (`30 fps`)** with smooth keyframe tweening (`0` smear frames) between held beats (`T005`).
10. **Occlusion & Reflection Sell Integration:** 3D poles, doors, and glass (`#22` palanquin, `#27` canopy, `#29` elevator, `#33` pod) physically occlude and reflect the 2D character & prop cards inside one shared 3D Z-buffer.
