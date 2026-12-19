id: T029
from: antigravity
type: result
status: done
refs:
  - inbox/20261207-2312_T029_set-object-detail.md
  - outbox/20261207-1802_T029_ack.md
  - outbox/20261207-0030_T025_sets-environment-census_R1.md
  - D:\AI\rick-reference\ (21, 22, 23, 24, 25, 26, 27)

# T029 Result — Rick's Set-Object Detail Bar (`#21–#27`, `56` Frames, `283` Objects)

> **Method & Evidence Labeling Note:**
> - **Frame Sampling (`MEASURED`):** Inspected **`56` native `1080x1920` middle frames** (`8` diverse shots per video across `#21–#27`: `work\t029_v21_01.png` .. `work\t029_v27_08.png`), matched 1:1 by timecode and caption against our `T025` shot sheets (`work\t025_21_sheet.png` .. `work\t025_27_sheet.png`).
> - **Object Census (`MEASURED` / `INFERRED`):** Logged **`283` distinct set-object rows** (`59, 39, 46, 37, 41, 35, 26` per video `#21–#27`), excluding 2D characters, captions, and sky/space backdrop. Frame-area shares (`frame_share_pct`), object counts, medians, rankings, and visible `subparts_count` / `decals` are `MEASURED` from the `56` inspected frames; `detail_tier`, `surface`, `wear`, `bevels`, and `recognisable_asset` pack attribution are `INFERRED` from visual inspection (`80–90%` confidence).

---

## Findings Summary

### 1. Share of Frame Area by Detail Tier (`A / B / C`), Per Video and Overall (`MEASURED`)

Each video sample covers `8` frames (`800` total frame-% points per video; `5,600` overall). Because 2D characters, captions, and sky/space occupy the remaining `~20.4%` of frame area (`1141 / 5600`), both **% of total frame area** and **% of measured set-object area** (`A + B + C = 100%`) are reported:

| Vid | Setting | Frames | Set Objects | Total Set Area (% pts) | Tier A Frame % (Set %) | Tier B Frame % (Set %) | Tier C Frame % (Set %) | Unmeasured (Sky/Char/Cap) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **`21`** | Suburban / Highway | `8` | `59` | `657` | `44.0%` (`53.6%`) | `38.1%` (`46.4%`) | `0.0%` (`0.0%`) | `17.9%` |
| **`22`** | Medieval Castle Siege | `8` | `39` | `637` | `51.6%` (`64.8%`) | `23.9%` (`30.0%`) | `4.1%` (`5.2%`) | `20.4%` |
| **`23`** | 1899 Gold Mine & Canyon | `8` | `46` | `701` | `31.4%` (`35.8%`) | `56.3%` (`64.2%`) | `0.0%` (`0.0%`) | `12.4%` |
| **`24`** | Prairie Road & Lone Tree | `8` | `37` | `634` | `56.4%` (`71.1%`) | `22.9%` (`28.9%`) | `0.0%` (`0.0%`) | `20.8%` |
| **`25`** | Night Samurai War Camp | `8` | `41` | `562` | `37.3%` (`53.0%`) | `31.1%` (`44.3%`) | `1.9%` (`2.7%`) | `29.8%` |
| **`26`** | Prison / Vault Tunnel Heist | `8` | `35` | `666` | `44.3%` (`53.2%`) | `33.8%` (`40.5%`) | `5.3%` (`6.3%`) | `16.8%` |
| **`27`** | Spacecraft & Mission Control | `8` | `26` | `602` | `59.0%` (`78.4%`) | `16.3%` (`21.6%`) | `0.0%` (`0.0%`) | `24.8%` |
| **All** | **`#21–#27` Overall** | **`56`** | **`283`** | **`4,459`** | **`46.3%` (`58.1%`)** | **`31.8%` (`39.9%`)** | **`1.6%` (`2.0%`)** | **`20.4%`** |

Key takeaway (`INFERRED`, `90%`): **~`98%` of Rick's set-object screen area is Tier A (`58.1%`) or Tier B (`39.9%`)**. Only `#23` (dominated by broad sculpted rock walls) drops below `50%` Tier-A set share (`35.8%`), while `#27` (riveted spacecraft bulkheads, portholes, consoles) reaches `78.4%` Tier-A set share.

---

### 2. Per-Class Detail Bar (`25` Object Classes Seen `3+` Times)

| Object Class | Count (`MEASURED`) | Median Tier (`INFERRED`) | Median `subparts_count` (`MEASURED`) | Typical `wear` (`INFERRED`) | Typical `bevels` (`INFERRED`) | Notes |
|---|---:|---:|---:|---|---|---|
| `ground` | `28` | `B` | `2` | `dirt` (`20/28`) | `sharp` (`23/28`) | Dirt, asphalt/floor slabs, stone pavers; Tier A when broken/cobble/flagstone (`#22, #25, #26`) |
| `house wall` | `27` | `A` | `8` | `none` (`22/27`) | `sharp` (`18/27`) | Clapboard, CMU brick, riveted bulkheads, wood planks with trims/eaves/cornices |
| `tree` | `17` | `B` | `3` | `none` (`16/17`) | `rounded` (`15/17`) | Hero oak/conifers = Tier A (`#24`); distant roadside/forest = Tier B; aerial blobs = Tier C |
| `grass` | `15` | `A` | `1` | `none` (`15/15`) | `sharp` (`15/15`) | Individual 3D tapered blades casting crisp shadows (`#21, #22, #24, #25`) |
| `road` | `12` | `B` | `3` | `none` / `dirt` (`5/12`, `4/12`) | `sharp` (`11/12`) | Clean asphalt + crisp lane stripes + gravel shoulder normal maps |
| `car` | `10` | `A` | `11` | `none` (`8/10`) | `rounded` (`8/10`) | Mid-poly vehicles with mirrors, wheels, lights, interiors, and custom plates |
| `door` | `8` | `A` | `4.5` | `none` (`6/8`) | `sharp` (`6/8`) | Garage doors, crash-bar prison doors, iron-studded fortress gate (`30` subparts) |
| `castle wall` | `7` | `A` | `6` | `dirt` (`6/7`) | `soft bevel` (`6/7`) | 3D running-bond masonry blocks, merlons, arch voussoirs |
| `rock wall` | `7` | `B` | `3` | `dirt` (`7/7`) | `soft bevel` (`7/7`) | Sculpted mine/canyon sandstone with speckled bump and visible UV seams |
| `window` | `7` | `B` | `4` | `none` (`7/7`) | `sharp` (`5/7`) | Domestic sashes/mullions = Tier B; bolted spacecraft portholes/dome = Tier A |
| `sign` | `7` | `B` | `6` | `none` (`6/7`) | `sharp` (`6/7`) | Flat placards = Tier B; hero 36-bulb marquee & highway gantries = Tier A (`#21, #24`) |
| `terrain` | `6` | `B` | `3` | `dirt` (`5/6`) | `sharp` (`4/6`) | Patchwork furrowed farm fields and distant hills (`#22, #24, #25`) |
| `banner` | `6` | `B` | `2.5` | `none` (`6/6`) | `sharp` (`6/6`) | Heraldic cloth banners with gold trim, fringe, and iron wall brackets |
| `fence` | `6` | `B` | `5` | `none` (`5/6`) | `sharp` (`3/6`) | Barbed-wire wood posts, backyard picket fence, highway barriers |
| `tent` | `6` | `B` | `3.5` | `none` (`5/6`) | `sharp` (`3/6`) | Exterior canvas slopes = Tier B; interior with bamboo ribs & crest = Tier A (`#25`) |
| `lamp post` | `5` | `B` | `4` | `none` (`5/5`) | `rounded` (`3/5`) | Patio string bulbs (`12` parts), gooseneck streetlamp, inscribed lantern post |
| `rail track` | `5` | `A` | `8` | `light edge wear` (`3/5`) | `soft bevel` (`5/5`) | Flanged steel I-rails, bevelled wood ties, 3D gravel ballast (`#23`) |
| `cart` | `5` | `B` | `4` | `light edge wear` (`3/5`) | `soft bevel` / `rounded` | Spoked wood rocket carts (`#22`) = Tier A (`10–12` parts); background carts = Tier B |
| `car dashboard` | `3` | `A` | `14` | `none` (`3/3`) | `soft bevel` (`3/3`) | Backlit analog gauges, AC vents, physical rotary knobs, screens (`#21, #24`) |
| `desk` | `3` | `B` | `5` | `none` (`3/3`) | `soft bevel` (`3/3`) | Office/security desks (`5` parts) vs mission control `GUIDO` console (`14` parts, Tier A) |
| `monitor` | `3` | `A` | `9` | `none` (`3/3`) | `sharp` (`3/3`) | CCTV screens (`#26`) and mission control telemetry displays (`#27`) with live UI |
| `ceiling` | `3` | `B` | `4` | `none` (`3/3`) | `sharp` (`3/3`) | Pressed-tin Victorian ceiling (`#23`, Tier A) vs acoustic grid tiles (`#26, #27`, Tier B) |
| `tunnel` | `3` | `A` | `12` | `light edge wear` (`2/3`) | `soft bevel` (`2/3`) | Timber `SURE THING MINE` portal (`#23`) = Tier A; cutaway strata (`#26`) = Tier C |
| `lantern` | `3` | `A` | `6` | `none` (`3/3`) | `rounded` (`3/3`) | Hurricane oil lantern (`#23`) and pleated paper lanterns on brackets (`#25`) |
| `chair` | `3` | `A` | `5` | `none` (`3/3`) | `rounded` (`3/3`) | Tufted leather office chair (`#21`), tubular plaid lawn chair (`#24`), stool (`#25`) |

---

### 3. Top 15 Most Frequent Object Classes (Asset Shopping / Build List, `MEASURED`)

1. **`ground`** (`28`) — dirt paths, concrete slabs/sidewalks, stone flagstones, tiled floors
2. **`house wall`** (`27`) — clapboard siding, CMU block, wood planks, riveted metal bulkheads
3. **`tree`** (`17`) — grooved oaks w/ leaf-card canopies, pine clusters, bare autumn trees
4. **`grass`** (`15`) — instanced 3D tapered grass blade clumps (never flat green textures alone)
5. **`road`** (`12`) — striped asphalt lanes + pebbled gravel shoulders
6. **`car`** (`10`) — mid-poly civilian sedans, wagons, SUVs, vintage brass roadster
7. **`door`** (`8`) — multi-panel garage/entry doors, backlit steel security doors, timber gates
8. **`castle wall`** (`7`) — running-bond stone masonry blocks, archways, crenellations
9. **`rock wall`** (`7`) — sculpted sandstone/cave faces with stratified crevices
10. **`window`** (`7`) — residential sashes w/ shutters, barred prison windows, bolted spacecraft portholes
11. **`sign`** (`7`) — overhead highway gantries, lighted marquees, framed wall plaques/notices
12. **`terrain`** (`6`) — patchwork furrowed agricultural valley plots + distant hills
13. **`banner`** (`6`) — cloth clan/heraldic flags with poles and brackets
14. **`fence`** (`6`) — barbed-wire wood-post fences, dog-ear wood pickets, highway guardrails
15. **`tent`** (`6`) — pitched canvas war tents (with interior bamboo frame poles)

*(Tied just outside Top 15 at `5` appearances each: `lamp post`, `rail track`, `cart`.)*

---

### 4. Does Rick Ever Leave a Tier-C Primitive in Frame? (`MEASURED`)

**Yes, occasionally—`6` instances across `56` frames (`1.6%` of total frame area / `2.0%` of set-object area), NEVER as a hero foreground prop or main building (`0%` in `#21, #23, #24, #27`):**

1. **`#26` `7.0s` (`town_street_cutaway`, `42%` of frame):** The subsurface geological soil cutaway (`tunnel` cross-section) is a flat vector-shaded diagram with drawn root/pebble lines beneath the 3D town street.
2. **`#22` `26.7s` (`castle_battlements`, `28%` of frame):** Excavated earth/turf steps in the foreground courtyard are sharp blocky extruded polygons with flat-shaded dirt faces (`ground`), starkly simpler than the Tier-A 3D grass blades and castle wall behind them.
3. **`#25` `5.5s` (`aerial_night_camp`, `8%` of frame):** Distant roadside trees (`tree`) use smooth low-poly rounded blob canopies.
4. **`#25` `37.3s` (`night_drum_post`, `4%` of frame):** Distant background camp tent/mound silhouette (`tent`).
5. **`#25` `0.5s` (`night_camp_perimeter`, `3%` of frame):** Distant silhouette trees (`tree`).
6. **`#22` `43.9s` (`aerial_siege_wall`, `3%` of frame) & `#22` `2.7s` (`valley_outlook`, `2%` of frame):** Distant valley trees (`tree`) use faceted low-poly geometric canopies.

---

### 5. Recognisable Marketplace Packs (`INFERRED`)

- **No verbatim commercial pack (`Megascans`, `Synty`, `Kitbash3D`, `UE Starter Content`, `Poly Haven`) identified (`none`, `80–90%` confidence):**
  - **Not Megascans:** Rock cliffs/tunnels (`#23` `0.5s`, `2.4s`, `12.7s`) and hero tree bark (`#24` `0.7s`, `14.9s`) show stylized sculpting and visible tile UV seams rather than photogrammetry scans.
  - **Not Synty:** Sets use smooth shading, PBR roughness/bump maps, and chamfered bevels rather than Synty's flat-shaded faceted vertex-color aesthetic.
- **Pack-like external/kitbashed archetypes (`other`):**
  - **Mid-poly vehicles (`#21` `0.6s`, `5.9s`, `14.1s`, `30.9s`, `45.3s`; `#23` `20.4s`; `#24` `2.9s`, `22.9s`, `37.2s`, `43.7s`):** Resemble generic **BlenderKit / Sketchfab-style mid-poly vehicles** (`70%` confidence) heavily customized with custom plates (`WHPLSH`, `DRV-0001`, `SO 1142`), `SHERIFF` / `TOWING` liveries, live UI dash screens, and modelled crash damage.
  - **Distant low-poly valley trees (`#22` `2.7s`, `43.9s`; `#25` `5.5s`):** Resemble generic **low-poly stylized nature packs** (`65%` confidence), paired with an in-house Geometry Nodes / particle-hair 3D grass system (`#21`, `#22`, `#24`, `#25`).
  - **Cross-episode reuse (`#22` `2.7s` & `#25` `5.5s` valley terrain; `#24` `22.9s` & `#26` `7.0s`, `54.2s` town storefronts/CMU blocks):** Strongly indicates an **in-house reusable Blender Cycles environment library** (`80%` confidence).

---

## Per-Object CSV (`283` Rows Across `56` Frames)

```csv
vid,t_s,object,frame_share_pct,detail_tier,surface,wear,subparts_count,bevels,decals,recognisable_asset,notes
21,0.6,car seat,18,A,fabric,none,6,rounded,none,other: BlenderKit/mid-poly vehicle interior (70%),two-tone stitched leather driver seat with lever and seatbelt
21,0.6,car dashboard,16,A,plastic,none,14,soft bevel,text,other: BlenderKit/mid-poly vehicle interior (70%),illuminated analog gauges and AC vents and rotary knobs
21,0.6,car door panel,12,A,plastic,none,5,soft bevel,none,other: BlenderKit/mid-poly vehicle interior (70%),molded door card with red leather insert and handle
21,0.6,car roof liner,12,A,fabric,none,6,soft bevel,labels,other: BlenderKit/mid-poly vehicle interior (70%),headliner with sunroof frame and visor airbag label
21,0.6,car floor mat,10,B,plastic,light edge wear,4,soft bevel,none,none (85%),trimmed floor mat and ribbed brake and gas pedals
21,0.6,steering wheel,5,A,plastic,none,4,rounded,none,other: BlenderKit/mid-poly vehicle interior (70%),chunky steering wheel rim and hub
21,0.6,phone,4,B,glass,none,2,soft bevel,text,none (90%),glowing smartphone on seat displaying 10:24 notification
21,0.6,tree,2,B,other,none,2,rounded,none,none (85%),distant roadside trees visible through windshield
21,0.6,air freshener,1,B,other,none,2,sharp,text,none (90%),hanging dollar-bill air freshener from mirror
21,5.9,car dashboard,24,A,plastic,none,16,soft bevel,text,other: BlenderKit/mid-poly vehicle interior (70%),SUV dash with live FM 101.3 nav screen and airbag warning
21,5.9,road,22,B,other,dirt,3,sharp,none,none (90%),highway asphalt lanes with yellow line and rumble strips
21,5.9,steering wheel,12,A,plastic,none,7,rounded,text,other: BlenderKit/mid-poly vehicle interior (70%),stitched wheel with backlit cruise and phone button pods
21,5.9,car,10,A,metal,heavy grime,10,soft bevel,text,other: BlenderKit/mid-poly vehicle (70%),rear-ended red sedan with crumpled bumper and WHPLSH plate
21,5.9,tree,7,B,other,none,3,rounded,none,none (85%),dense highway treeline with leaf-card canopies
21,5.9,car hood,6,B,metal,none,3,soft bevel,none,other: BlenderKit/mid-poly vehicle (70%),white SUV hood with wiper blade
21,5.9,fence,5,B,other,none,4,soft bevel,none,none (85%),concrete Jersey barrier left and steel W-beam guardrail right
21,5.9,sign,3,A,metal,none,8,sharp,text,none (85%),overhead steel truss gantry with Ambervale green exit signs
21,5.9,glass,1,B,glass,heavy grime,1,sharp,none,none (90%),radial spiderweb crack pattern on windshield
21,14.1,house wall,28,A,wood grain,none,12,sharp,none,none (80%),white horizontal clapboard suburban house with eaves and shutters
21,14.1,grass,24,A,other,none,1,sharp,none,none (85%),dense 3D tapered grass blades casting crisp shadows
21,14.1,hospital bed,12,A,metal,none,14,soft bevel,labels,none (80%),wheeled hospital bed with side rails and chart clipboard
21,14.1,car,8,A,metal,none,8,rounded,none,other: BlenderKit/mid-poly vehicle (70%),glossy red sedan parked on driveway
21,14.1,road,7,B,other,none,2,sharp,none,none (90%),clean concrete driveway slabs with expansion joint
21,14.1,door,6,A,wood grain,none,8,sharp,none,none (80%),white multi-panel garage door with top lites and blue front door
21,14.1,window,4,B,glass,none,4,sharp,none,none (80%),upper story house windows with green shutters
21,14.1,briefcase,2,B,other,none,4,soft bevel,none,none (85%),open brown leather briefcase holding cash
21,30.9,road,24,B,other,light edge wear,3,soft bevel,none,none (90%),concrete driveway apron and curb in headlights
21,30.9,cash pile,16,B,other,none,3,sharp,text,none (85%),giant mound of banded 100-dollar bricks and loose bills
21,30.9,car,13,A,metal,light edge wear,12,rounded,none,other: BlenderKit/mid-poly vehicle (70%),lime supercar with rear wing and alloy wheels and red bow
21,30.9,truck,10,A,metal,dirt,9,soft bevel,none,other: BlenderKit/mid-poly vehicle (70%),white box delivery truck with dented front bumper and grille
21,30.9,grass,9,A,other,none,1,sharp,none,none (85%),3D grass blades bordering driveway
21,30.9,tree,6,B,other,none,3,rounded,none,none (85%),night-lit suburban clump trees
21,30.9,house wall,5,B,wood grain,none,5,sharp,none,none (80%),background two-story suburban house silhouette
21,34.5,desk,24,B,wood grain,none,5,soft bevel,none,none (85%),wood executive desk with green felt blotter and brass trim
21,34.5,window,22,B,glass,none,3,sharp,none,none (85%),tall office window framing 3D skyscraper tower
21,34.5,house wall,18,B,wood grain,none,2,sharp,none,none (85%),vertical walnut plank office paneling
21,34.5,sign,8,B,wood grain,none,9,sharp,text,none (90%),three framed injury photos and DAYS SINCE DALE desk flip sign
21,34.5,chair,4,A,other,none,3,rounded,none,none (85%),black tufted leather executive chair
21,34.5,phone,2,B,plastic,none,4,soft bevel,none,none (85%),black desk phone with coiled cord
21,37.7,pool,22,A,other,none,4,soft bevel,none,none (85%),refractive swimming pool water with concentric ripples and coping
21,37.7,house wall,18,A,wood grain,none,7,sharp,none,none (80%),clapboard house exterior and patio roof overhang
21,37.7,lamp post,9,A,metal,none,12,rounded,none,none (85%),ten patio string light bulbs plus wall sconce and post lantern
21,37.7,tree,8,B,other,none,4,rounded,none,none (85%),palm fronds and deciduous backyard trees
21,37.7,door,7,B,glass,none,3,sharp,none,none (85%),glowing glass patio doorway
21,37.7,fence,5,B,wood grain,light edge wear,8,sharp,none,none (85%),dog-ear vertical wood privacy fence
21,37.7,pool toy,4,B,plastic,none,4,rounded,none,none (85%),glossy yellow rubber duck floating in pool
21,37.7,pool float,4,B,fabric,none,5,rounded,none,none (85%),dark-teal ribbed lounger and folded striped towels
21,37.7,window,3,B,glass,none,4,sharp,none,none (85%),lit rear windows with red curtains
21,41.2,road,26,B,other,light edge wear,3,sharp,none,none (90%),night concrete driveway scattered with loose bills
21,41.2,house wall,24,A,wood grain,none,10,sharp,none,none (80%),garage gable with round louvered vent and neighbouring house
21,41.2,cash pile,8,B,other,none,2,sharp,text,none (85%),garage interior stuffed floor-to-ceiling with cash stacks
21,41.2,car,7,A,metal,none,8,rounded,text,other: BlenderKit/mid-poly vehicle (70%),lime supercar with open scissor door and DRV-0001 plate
21,41.2,tree,5,B,other,none,3,rounded,none,none (85%),front-yard hedge row and trees
21,41.2,door,3,B,metal,none,3,sharp,none,none (85%),open garage door frame with overhead lights
21,45.3,car,42,A,metal,none,14,soft bevel,none,other: BlenderKit/mid-poly vehicle (70%),wood-paneled station wagon with roof rack and seats in rain
21,45.3,tree,22,B,other,none,4,rounded,none,none (85%),rainy roadside deciduous forest trees
21,45.3,road,12,B,other,dirt,2,sharp,none,none (90%),wet dark asphalt reflecting red taillight
21,45.3,car,4,A,metal,none,4,rounded,none,other: BlenderKit/mid-poly vehicle (70%),red sedan ahead in rain
21,45.3,coffee cup,2,B,plastic,none,3,rounded,labels,none (85%),disposable coffee cup with lid and logo sleeve
22,0.7,castle wall,48,A,other,dirt,8,soft bevel,none,none (80%),3D running-bond stone masonry wall with crenellations and arch
22,0.7,grass,22,A,other,none,1,sharp,none,none (85%),tall 3D blade grass tufts flanking dirt path
22,0.7,ground,10,B,other,dirt,1,sharp,none,none (85%),textured packed dirt courtyard path
22,0.7,launcher rack,9,A,wood grain,light edge wear,10,soft bevel,none,none (85%),perforated wooden rocket frame with iron straps being drilled
22,0.7,banner,4,B,fabric,none,4,sharp,posters,none (85%),blue cloth castle banner with white tiger and gold fringe
22,0.7,tower roof,1,B,wood grain,none,2,rounded,none,none (85%),red conical turret roof tip
22,2.7,terrain,52,B,other,dirt,4,soft bevel,none,none (85%),patchwork valley crop fields with furrow normal maps and river
22,2.7,grass,12,A,other,none,1,sharp,none,none (85%),3D grass tufts along foreground hilltop ridge
22,2.7,ground,10,B,other,dirt,1,sharp,none,none (85%),foreground brown dirt ridge with scattered light pebbles
22,2.7,tree,2,C,other,none,2,sharp,none,other: low-poly nature pack (65%),distant low-poly faceted trees along river
22,6.9,castle wall,44,A,other,dirt,8,soft bevel,none,none (80%),stone gatehouse archway with iron portcullis spikes
22,6.9,ground,22,B,other,dirt,2,soft bevel,none,none (85%),dirt courtyard embedded with flat stone cobbles
22,6.9,banner,4,B,fabric,none,4,sharp,posters,none (85%),hanging blue tiger heraldic banner
22,6.9,door,3,B,wood grain,none,3,sharp,none,none (85%),open wooden castle gate leaf inside arch
22,6.9,grass,2,A,other,none,1,sharp,none,none (85%),3D grass clump beside archway
22,6.9,cart,2,B,wood grain,light edge wear,3,sharp,none,none (85%),wooden trestle cart leg lower right
22,14.2,house wall,38,A,wood grain,dirt,10,soft bevel,none,none (80%),timber fort shed and round turret with red conical roof
22,14.2,grass,22,A,other,none,1,sharp,none,none (85%),dense 3D blade grass fortress yard
22,14.2,cart,10,A,wood grain,light edge wear,10,soft bevel,none,none (80%),wooden launcher cart with spoked wheel and trestle sawhorse
22,14.2,banner,2,B,fabric,none,2,sharp,posters,none (85%),distant blue castle wall banners
22,18.9,rocket arrow,36,A,wood grain,none,8,rounded,text,none (85%),bamboo rocket arrows with twine lashings and stamped paper tubes
22,18.9,rocket board,32,A,wood grain,none,4,soft bevel,none,none (85%),macro view of bevelled holes in wooden launch board
22,18.9,castle wall,6,A,other,dirt,2,soft bevel,none,none (85%),DOF-blurred dark stone masonry top background
22,26.7,castle wall,34,A,other,dirt,10,soft bevel,none,none (80%),crenellated stone curtain wall and watchtower turret
22,26.7,ground,28,C,other,dirt,6,sharp,none,none (85%),blocky primitive stepped earth pit with flat vertical faces
22,26.7,grass,12,A,other,none,1,sharp,none,none (85%),3D blade grass tufts on foreground turf blocks
22,26.7,tent,3,B,fabric,none,4,sharp,none,none (85%),white supply tent and wooden barrels in distant courtyard
22,26.7,rope,2,B,other,none,2,rounded,none,none (85%),coiled braided hemp rope on turf pedestal
22,26.7,banner,2,B,fabric,none,2,sharp,posters,none (85%),castle wall tiger banner
22,32.2,ground,32,A,other,dirt,4,soft bevel,none,none (80%),wet stone flagstones with rain puddles and splash rings
22,32.2,cart,24,A,wood grain,light edge wear,12,soft bevel,none,none (80%),12-spoke wooden cart loaded with bamboo arrows and purple cloth
22,32.2,house wall,22,A,wood grain,none,12,soft bevel,none,none (80%),tiered East Asian pagoda with curved ribbed tile roof
22,32.2,lamp post,4,B,wood grain,none,4,soft bevel,none,none (85%),four warm glowing wall and hanging pagoda lanterns
22,32.2,rope,3,B,other,none,2,rounded,none,none (85%),coiled heavy twisted rope on wet flagstones
22,43.9,terrain,55,B,other,dirt,4,soft bevel,none,none (85%),distant patchwork farm valley and dirt track
22,43.9,castle wall,10,B,other,light edge wear,3,sharp,none,none (85%),foreground stone parapet ledge with two iron hooks
22,43.9,grass,8,A,other,none,1,sharp,none,none (85%),3D grass tufts at base of wall
22,43.9,tree,3,C,other,none,2,sharp,none,other: low-poly nature pack (65%),distant low-poly faceted valley trees
22,43.9,banner,2,B,fabric,none,2,sharp,posters,none (85%),yellow boar-crest army flags
23,0.5,rock wall,46,B,other,dirt,2,soft bevel,text,none (85%),sculpted mine cave walls with visible UV seams and 100 chalk mark
23,0.5,ground,16,B,other,dirt,2,sharp,none,none (85%),textured mine tunnel dirt floor
23,0.5,rail track,12,A,metal,light edge wear,10,soft bevel,none,none (85%),flanged steel mine rails and bevelled wooden cross ties
23,0.5,timber beam,10,B,wood grain,dirt,6,sharp,none,none (85%),receding square-set mine shoring timber frames
23,0.5,gun,5,A,metal,light edge wear,8,soft bevel,none,none (85%),detailed break-action double-barrel shotgun
23,0.5,lamp post,2,B,metal,none,4,rounded,none,none (85%),ceiling dome light and receding wall lanterns
23,0.5,pickaxe,2,B,wood grain,dirt,4,sharp,none,none (85%),pile of discarded wooden pickaxes and rubble lower right
23,2.4,rock wall,62,B,other,dirt,3,soft bevel,none,none (85%),cave alcove rock wall with speckled bump and UV seams
23,2.4,ground,18,B,other,dirt,12,sharp,none,none (85%),dirt cavern floor with scattered angular 3D gravel stones
23,2.4,crate,6,B,wood grain,light edge wear,5,sharp,text,none (85%),stenciled TIMBERLINE POWDER CO wooden crates
23,2.4,gold nugget,3,B,metal,none,1,rounded,none,none (85%),glowing lumpy metallic gold nugget in niche
23,2.4,barrel,2,B,wood grain,dirt,3,rounded,none,none (85%),small wooden stave keg stool
23,2.4,bottle,1,B,glass,none,4,rounded,none,none (85%),pair of glass salt and pepper shakers on crate
23,2.4,candle,1,B,other,none,3,rounded,none,none (85%),tiny wall-mounted candle sconce
23,12.7,rock wall,36,B,other,dirt,6,soft bevel,none,none (85%),tall stratified sandstone canyon cliff with perched shack and pines
23,12.7,rail track,22,A,metal,dirt,12,soft bevel,none,none (85%),steel rails and ties over 3D pebble gravel ballast and switch post
23,12.7,minecart,16,A,peeling paint,light edge wear,10,sharp,text,none (85%),chipped orange wood minecart stenciled NELLIE with flanged wheels
23,12.7,ground,8,B,other,dirt,1,sharp,none,none (85%),packed canyon dirt road
23,12.7,house wall,5,A,wood grain,none,8,sharp,none,none (85%),background mine cabin with clothesline shirts and cat prop
23,17.2,counter,22,A,wood grain,light edge wear,10,soft bevel,text,none (85%),varnished wood counter with glass-cased brass scale and gold dish
23,17.2,ceiling,22,A,metal,none,4,soft bevel,none,none (85%),embossed Victorian pressed-tin ceiling tiles and pendant lamp
23,17.2,house wall,20,A,plaster,none,12,sharp,text,none (85%),store walls with brick hearth and stove and TODAY $20.67 chalkboard
23,17.2,ground,12,B,wood grain,light edge wear,2,sharp,none,none (85%),wide-plank hardwood floorboards
23,17.2,bottle,1,B,glass,none,5,rounded,none,none (85%),five colored apothecary bottles on wall shelf
23,20.4,rock wall,24,B,other,dirt,4,soft bevel,none,none (85%),sunlit canyon rock cliff face
23,20.4,tree,22,B,other,none,4,rounded,none,none (85%),dense pine and autumn aspen mountain forest slope
23,20.4,ground,18,B,other,dirt,2,sharp,none,none (85%),packed gravelly mountain dirt road
23,20.4,car,18,A,metal,none,18,rounded,none,other: BlenderKit/mid-poly vehicle (65%),detailed 1900s white-and-brass open touring roadster
23,20.4,rail track,4,A,metal,none,4,soft bevel,none,none (85%),foreground steel rail and ties
23,20.4,grinding wheel,2,B,wood grain,dirt,4,rounded,none,none (85%),stone grindstone on wooden A-frame right
23,23.2,rock wall,30,B,other,dirt,3,soft bevel,none,none (85%),sandstone cliff surrounding mine entrance
23,23.2,tunnel,26,A,wood grain,light edge wear,12,soft bevel,text,none (85%),timber mine portal with SURE THING MINE EST 1899 sign and bunting
23,23.2,rail track,16,A,metal,light edge wear,8,soft bevel,none,none (85%),curved steel rails and ties entering tunnel
23,23.2,ground,12,B,other,dirt,6,sharp,none,none (85%),dirt entrance yard with scattered grey rocks
23,28.2,house wall,28,B,wood grain,light edge wear,6,sharp,none,none (85%),horizontal rough-sawn plank shack walls inside cave
23,28.2,rock wall,24,B,other,dirt,2,soft bevel,none,none (85%),dark cavern ceiling and rock wall right
23,28.2,ground,22,B,other,dirt,3,sharp,none,none (85%),speckled dirt floor with wet splash zones
23,28.2,washtub,7,A,wood grain,dirt,6,rounded,none,none (85%),wooden stave washtub with iron hoops and water droplets
23,28.2,lantern,3,A,metal,none,6,rounded,none,none (85%),3D hurricane oil lantern with wire guards on floor
23,28.2,sign,2,B,other,none,2,sharp,text,none (85%),1909 wall calendar pinned to plank wall
23,28.2,gold pan,2,B,metal,light edge wear,2,rounded,none,none (85%),ribbed blue metal gold pan
23,45.4,tunnel,34,A,wood grain,light edge wear,12,soft bevel,text,none (85%),SURE THING MINE timber portal with turned posts and bunting
23,45.4,rock wall,26,B,other,dirt,4,soft bevel,text,none (85%),cliff face with rock clusters and 99 scratch mark
23,45.4,rail track,14,A,metal,light edge wear,6,soft bevel,none,none (85%),foreground steel rails and ties
23,45.4,ground,12,B,other,dirt,6,sharp,none,none (85%),dirt yard with stone clusters
23,45.4,tool rack,5,A,wood grain,light edge wear,12,soft bevel,none,none (85%),wall-mounted wooden rack holding five pickaxes
24,0.7,grass,44,A,other,none,2,sharp,none,none (85%),dense 3D blade grass with tiny yellow wildflowers
24,0.7,tree,22,A,wood grain,light edge wear,3,rounded,none,none (85%),deeply grooved stylized oak trunk base and root flare
24,0.7,terrain,12,B,other,dirt,1,sharp,none,none (85%),flat striped tan crop field
24,0.7,fence,5,B,wood grain,none,5,rounded,none,none (85%),wooden posts with four-strand barbed wire
24,0.7,dirt mound,4,B,other,dirt,8,rounded,none,none (85%),dug planting burrow with soil ring and clods
24,0.7,road,3,B,other,none,2,sharp,none,none (90%),two-lane asphalt road edge right
24,2.9,tree,46,A,wood grain,none,6,rounded,none,none (85%),lone oak with grooved bark and clumped leaf-card canopy
24,2.9,road,24,B,other,dirt,3,sharp,none,none (90%),two-lane asphalt highway and textured gravel shoulder
24,2.9,grass,12,A,other,none,1,sharp,none,none (85%),3D grass roadside ditch
24,2.9,terrain,6,B,other,none,1,sharp,none,none (85%),flat prairie crop fields
24,2.9,car,4,A,metal,none,10,rounded,none,other: BlenderKit/mid-poly vehicle (70%),swerving silver station wagon on highway
24,2.9,fence,3,B,wood grain,none,2,sharp,none,none (85%),receding prairie post-and-wire fence
24,14.9,tree,32,A,wood grain,none,6,rounded,none,none (85%),grooved oak trunk and leaf canopy
24,14.9,sign,26,A,metal,light edge wear,45,soft bevel,text,none (85%),curved 36-bulb marquee arrow and DON'T HIT THIS TREE sign and straps
24,14.9,road,14,B,other,none,2,sharp,none,none (90%),clean asphalt highway foreground
24,14.9,grass,8,A,other,none,1,sharp,none,none (85%),3D grass strip along tree base
24,14.9,ladder,4,B,metal,none,8,sharp,none,none (85%),aluminium ladder leaning against tree
24,17.9,truck,34,A,metal,none,18,soft bevel,text,other: BlenderKit/mid-poly vehicle (70%),red-and-white utility tow truck with TREE TOWING roof sign and rocket
24,17.9,tree,24,A,other,none,3,rounded,none,none (85%),overhanging clumped oak foliage
24,17.9,grass,14,A,other,none,1,sharp,none,none (85%),3D blade grass shoulder
24,17.9,road,10,B,other,dirt,1,sharp,none,none (90%),coarse textured gravel shoulder
24,22.9,road,34,B,other,light edge wear,3,sharp,none,none (90%),main street asphalt with double yellow center lines
24,22.9,car,22,A,metal,none,14,rounded,text,other: BlenderKit/mid-poly vehicle (70%),white-and-green Sheriff SUV with dual exhaust and SO 1142 plate
24,22.9,house wall,10,A,brick,none,16,sharp,text,none (80%),two-story brick storefronts with striped awnings and BAR blade sign
24,35.4,grass,22,A,other,none,1,sharp,none,none (85%),sunlit 3D blade grass along fence
24,35.4,chair,10,A,metal,none,8,rounded,none,none (85%),overturned tubular aluminum folding lawn chair with plaid webbing
24,35.4,terrain,10,B,other,dirt,2,sharp,none,none (85%),flat prairie crop field
24,35.4,fence,8,B,wood grain,none,5,rounded,none,none (85%),wooden posts and barbed-wire fence
24,37.2,house wall,44,A,brick,none,8,sharp,none,none (85%),painted cinderblock repair bay with steel I-beams and red door frame
24,37.2,car,24,A,metal,none,16,rounded,none,other: BlenderKit/mid-poly vehicle (70%),Sheriff SUV front view with mesh push bumper and lightbar
24,37.2,ground,16,B,other,none,2,sharp,none,none (90%),smooth concrete garage floor with safety line
24,37.2,shelf,5,B,wood grain,none,8,sharp,text,none (85%),wall tool pegboard with wrenches and SAFETY sign
24,37.2,step stool,3,A,metal,none,6,rounded,none,none (85%),red tubular rolling mechanic step stand
24,43.7,car dashboard,38,A,plastic,none,14,soft bevel,text,other: BlenderKit/mid-poly vehicle interior (70%),Sheriff SUV night dash with backlit gauges and radar unit
24,43.7,road,22,B,other,none,3,sharp,none,none (90%),wet rain-soaked highway lit by headlights
24,43.7,sign,12,A,metal,none,6,sharp,text,none (85%),overhead steel truss gantry with TARGET FIXATION green sign
24,43.7,car hood,3,B,metal,none,2,soft bevel,none,other: BlenderKit/mid-poly vehicle (70%),white SUV hood edge
25,0.5,ground,24,B,other,dirt,2,sharp,none,none (85%),moonlit packed dirt camp track
25,0.5,tent,18,B,fabric,dirt,3,sharp,none,none (85%),beige canvas command tent slope
25,0.5,grass,16,A,other,none,1,sharp,none,none (85%),dry olive 3D blade grass verge
25,0.5,tree,3,C,other,none,2,rounded,none,other: low-poly nature pack (65%),distant silhouette clump trees
25,3.3,ground,38,B,other,dirt,3,sharp,none,none (85%),packed dirt camp with wooden drainage slot
25,3.3,campfire,8,A,other,dirt,14,rounded,none,none (85%),stone fire ring with split logs and tripod iron kettle
25,3.3,bench,6,B,wood grain,light edge wear,8,soft bevel,none,none (85%),rustic wood plank bench and stool and firewood stack
25,3.3,barrel,5,B,wood grain,none,6,rounded,none,none (85%),stave wooden barrel and spoked supply cart
25,3.3,grass,4,A,other,none,1,sharp,none,none (85%),dry 3D grass tufts
25,3.3,tent,3,B,fabric,none,3,sharp,none,none (85%),distant pitched canvas tents
25,3.3,banner,2,B,fabric,none,3,sharp,posters,none (85%),tall black heraldic camp banner with clan crest
25,5.5,terrain,48,B,other,dirt,4,sharp,none,none (85%),moonlit patchwork valley fields and dirt road
25,5.5,house wall,10,A,wood grain,none,8,soft bevel,none,none (80%),Japanese tiled-roof wooden pavilion with glowing shoji screens
25,5.5,tree,8,C,other,none,2,rounded,none,other: low-poly nature pack (65%),rows of low-poly smooth blob canopy roadside trees
25,5.5,cart,1,B,wood grain,none,4,rounded,none,none (85%),wooden handcart carrying grain sacks
25,7.8,castle wall,34,A,other,dirt,6,soft bevel,none,none (85%),weathered cut-stone battlement parapet with embrasure
25,7.8,ground,26,A,other,dirt,2,soft bevel,none,none (85%),square bevelled stone terrace pavers
25,7.8,house wall,2,B,wood grain,none,4,sharp,none,none (85%),distant lit Japanese pavilion below parapet
25,11.0,tent,42,A,fabric,none,10,rounded,posters,none (85%),command tent interior with segmented bamboo rafters and clan banner
25,11.0,rug,24,B,fabric,none,2,sharp,posters,none (85%),ornate red and gold medallion patterned rug
25,11.0,armor stand,5,A,metal,none,6,rounded,none,none (85%),laced red samurai armor dummy on wood stand
25,11.0,chest,4,B,wood grain,none,6,soft bevel,none,none (85%),stacked red-and-black lacquered chests with brass corners
25,11.0,screen,4,B,wood grain,none,4,sharp,posters,none (85%),painted Japanese folding room divider screen
25,11.0,brazier,3,A,metal,none,5,rounded,none,none (85%),tripod black iron brazier with glowing coals and kettle
25,11.0,table,3,B,wood grain,none,6,soft bevel,none,none (85%),low dark-wood desk with scroll and teacup
25,17.8,tent,38,A,fabric,none,10,soft bevel,posters,none (85%),tent interior wall with bamboo poles and timber doorway frame
25,17.8,rug,22,B,fabric,none,2,sharp,posters,none (85%),ornate patterned floor rug
25,17.8,castle wall,5,A,other,dirt,3,soft bevel,none,none (85%),moonlit exterior stone parapet visible through doorway
25,17.8,armor stand,5,A,metal,none,7,rounded,none,none (85%),samurai armor mannequin with katana and candlestick
25,17.8,screen,4,B,wood grain,none,4,sharp,posters,none (85%),folding painted divider screen
25,17.8,lantern,2,B,other,none,4,rounded,none,none (85%),pair of glowing yellow paper lanterns
25,19.0,door,48,A,wood grain,dirt,30,soft bevel,none,none (80%),iron-studded timber fortress gate with round rivets and wicket door
25,19.0,ground,20,A,other,dirt,2,soft bevel,none,none (85%),bevelled cut-stone courtyard slabs
25,19.0,house wall,18,A,other,dirt,5,soft bevel,none,none (85%),stone gatehouse side wall and roof rafters
25,19.0,lantern,3,A,other,none,6,rounded,none,none (85%),hanging pleated paper lanterns on iron wall brackets
25,19.0,chair,3,B,wood grain,none,5,sharp,none,none (85%),simple wooden guard stool
25,37.3,ground,30,B,other,dirt,2,sharp,none,none (85%),packed camp dirt yard
25,37.3,drum,8,A,wood grain,none,6,rounded,none,none (85%),black war drum on slatted wooden stand
25,37.3,fence,6,B,wood grain,none,6,sharp,posters,none (85%),distant camp palisade posts and spears and banners
25,37.3,lamp post,5,A,wood grain,none,5,sharp,text,none (85%),inscribed wooden post with hanging pleated paper lantern
25,37.3,tent,4,C,fabric,none,1,rounded,none,none (85%),distant camp tent silhouette
26,1.0,house wall,38,B,brick,light edge wear,2,sharp,none,none (85%),white and blue painted cinderblock prison cell walls
26,1.0,ground,28,A,other,heavy grime,18,sharp,none,none (85%),cracked maroon floor slab with broken tunnel hole and rebar and rubble
26,1.0,bunk bed,14,A,peeling paint,light edge wear,8,soft bevel,none,none (85%),scuffed grey painted steel double bunk bed
26,1.0,window,4,B,metal,none,3,sharp,none,none (85%),high barred prison window
26,1.0,shovel,2,B,metal,light edge wear,3,soft bevel,text,none (85%),spade labeled D.O.C. GROUNDS
26,5.2,vault door,44,A,metal,none,35,soft bevel,text,none (85%),ornate geared brass-and-steel vault door with 24 bolts and 4 gauges
26,5.2,ground,28,A,metal,light edge wear,5,soft bevel,text,none (85%),inlaid floor with raised brass EST 1921 hatch lid
26,5.2,house wall,12,A,other,none,8,soft bevel,text,none (85%),fluted green marble columns and gilded frieze
26,5.2,cart,2,B,metal,none,4,rounded,none,none (85%),rolling steel utility cart right edge
26,7.0,tunnel,42,C,other,none,5,sharp,none,none (85%),flat illustrated soil strata cutaway below 3D town street
26,7.0,house wall,18,B,brick,none,16,sharp,text,none (85%),bank facade and brick storefronts and church steeple and prison wall
26,7.0,road,10,B,other,none,3,sharp,none,none (90%),3D city avenue with crosswalk and double yellow lines
26,7.0,water tower,3,B,metal,none,4,rounded,text,none (85%),COBBLE FALLS water tower and tall floodlight poles
26,7.0,tree,2,B,wood grain,none,2,rounded,none,none (85%),bare winter street trees
26,13.7,house wall,42,A,metal,none,25,sharp,text,none (85%),two-tier steel cellblock balconies and barred doors and SPIN TO WIN TV
26,13.7,ground,22,B,other,dirt,2,sharp,none,none (90%),grey concrete dayroom floor with yellow safety stripe
26,13.7,table,18,B,metal,none,11,rounded,none,none (85%),round steel prison dining table with four attached stools
26,13.7,playing cards,2,B,other,none,6,sharp,none,none (85%),stacked decks and loose playing cards
26,31.5,house wall,48,B,brick,none,2,sharp,none,none (85%),cream painted cinderblock wall with blue dado
26,31.5,door,26,A,metal,light edge wear,8,sharp,none,none (85%),backlit dark steel double doors with barred lites and scuffs
26,31.5,ground,18,B,other,dirt,2,sharp,stains,none (85%),concrete corridor floor with boot footprint decals
26,42.7,house wall,34,A,brick,none,6,sharp,none,none (85%),painted CMU wall with yellow/green dado and overhead cable ladder
26,42.7,monitor,26,A,plastic,none,9,sharp,text,none (85%),three wall-mounted CCTV monitors showing CAM 24 and timestamps
26,42.7,ceiling,12,B,plaster,none,2,sharp,none,none (85%),suspended acoustic drop-ceiling grid
26,42.7,desk,8,B,wood grain,none,5,soft bevel,none,none (85%),laminate wood security desk with camera controller and blue mug
26,51.2,xray scanner,28,A,metal,none,22,soft bevel,text,none (85%),airport-style baggage X-ray machine and 14-roller conveyor and UI monitor
26,51.2,house wall,26,B,plaster,none,8,sharp,text,none (85%),navy screening wall with LANE 2 and STAFF EXIT signs and clock
26,51.2,ground,18,B,other,none,2,sharp,none,none (90%),light grey floor tiles with yellow safety line
26,51.2,door,10,A,brick,none,6,sharp,text,none (85%),open doorway showing exterior brick BARBER shop with striped awning
26,51.2,lunchbox,3,B,plastic,none,5,soft bevel,posters,none (85%),red plaid bag and pink kitty lunchbox on rollers
26,54.2,house wall,34,A,plaster,light edge wear,10,sharp,text,none (85%),navy and cream prison exterior with hazard stripe and distant town
26,54.2,ground,28,A,other,dirt,16,sharp,none,none (85%),speckled concrete sidewalk with 15 3D fallen autumn leaves
26,54.2,lunchbox,8,B,plastic,none,16,soft bevel,posters,none (85%),13 stacked patterned kids lunchboxes and gift-bow briefcase
26,54.2,tree,6,B,wood grain,none,4,rounded,none,none (85%),bare winter-autumn street trees with sparse leaves
26,54.2,lamp post,2,B,metal,none,3,rounded,none,none (85%),black gooseneck streetlamp
27,0.5,house wall,34,A,metal,none,8,soft bevel,none,none (85%),riveted grey spacecraft bulkhead panels with wood ledge and grab bar
27,0.5,window,26,A,metal,none,12,rounded,none,none (85%),bolted curved spacecraft porthole framing Earth horizon
27,0.5,ground,18,B,other,none,2,sharp,none,none (90%),glossy black-and-white checkerboard floor tiles
27,0.5,toilet,10,A,other,none,6,rounded,none,none (85%),white porcelain flush toilet with chrome lever and TP roll
27,2.7,planet,45,B,other,none,2,rounded,none,none (85%),curved Earth globe with continents and cloud layer
27,2.7,spacecraft,12,A,metal,none,22,soft bevel,text,none (85%),LODESTAR orbital craft with solar wings and dish and fuel tanks
27,6.7,monitor,40,A,plastic,none,10,sharp,text,none (85%),giant telemetry wall with glowing 3 and MET/CST/LOS clock bar
27,6.7,ground,18,B,other,none,1,sharp,none,none (90%),speckled dark-blue control room floor
27,6.7,desk,18,A,metal,none,14,soft bevel,text,none (85%),GUIDO consoles with binders and glowing GO/NO GO button pedestals
27,6.7,ceiling,12,B,plaster,none,5,sharp,none,none (85%),blue grid acoustic ceiling with LED cove and downlights
27,12.2,house wall,42,A,metal,none,10,soft bevel,none,none (85%),riveted galley bulkheads with diamond-quilted counter apron and stowage bags
27,12.2,ground,18,B,other,none,2,sharp,none,none (90%),light speckled galley deck laminate and rubber mat
27,12.2,monitor,14,A,plastic,none,3,sharp,text,none (85%),wall screen displaying Houston control room NO FLUSHING TONIGHT alert
27,12.2,door,8,A,metal,none,3,rounded,none,none (85%),rounded teal spacecraft bulkhead doorway
27,12.2,sign,3,B,metal,none,2,sharp,text,none (85%),yellow HEAD AFT restroom direction sign
27,15.5,house wall,52,A,metal,none,8,soft bevel,posters,none (85%),riveted dark-blue sleep bay panels with MY DAD drawing and floating notebook
27,15.5,sleeping bag,14,B,fabric,none,6,rounded,text,none (85%),padded green and blue wall-strapped zero-G sleeping pods
27,15.5,window,8,A,metal,none,4,rounded,none,none (85%),bevelled vertical space porthole
27,20.7,window,52,A,glass,none,12,sharp,text,none (85%),faceted glass cockpit dome canopy with overhead grab handles and plaque
27,20.7,control console,16,A,metal,none,20,soft bevel,text,none (85%),corrugated cockpit instrument racks with lit buttons and 123.50 readout
27,20.7,seat,12,A,fabric,none,10,rounded,none,none (85%),two navy pilot seats with orange stripes and armrests
27,31.2,spacecraft,42,A,metal,none,28,soft bevel,text,none (85%),hero close-up of riveted LODESTAR hull with lit windows and solar array
27,38.5,house wall,42,A,metal,none,2,soft bevel,none,none (85%),crinkled gold Kapton MLI thermal foil insulation blankets
27,38.5,pipe,34,A,metal,none,14,soft bevel,none,none (85%),bolted circular flanges and chrome pipes and yellow/red wiring harness
27,38.5,hose,10,A,plastic,none,4,rounded,none,none (85%),corrugated translucent flexible waste hose glowing cyan
27,38.5,sign,2,B,other,none,1,sharp,text,none (85%),yellow WASTE VENT arrow hazard decal
```
