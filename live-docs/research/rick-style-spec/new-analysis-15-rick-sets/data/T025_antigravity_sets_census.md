id: T025
from: antigravity
type: result
status: done
refs:
  - inbox/20261207-0625_T025_sets-environment-census.md
  - outbox/20261207-0005_T025_ack.md
  - outbox/20261206-2015_T018_props-2d-3d_R1.md
  - D:\AI\rick-reference\ (21, 22, 23, 24, 25, 26, 27)

# T025 Result — Rick's Semi-Real "PBR Diorama" Sets & Environment Census (`#21–#27`, Second Measurer)

> **Method & Evidence Labeling Note:**
> - **Shot Sampling (`MEASURED`):** Sampled **`84` shots** (`12` evenly/set-diverse shots per video across `#21–#27`) at the exact shot middle frame (`1080x1920`). Shot boundaries for `#21–#25` follow `T018` shot logs (`outbox/20261206-2015_T018_props-2d-3d_R1.md`); `#26` and `#27` were probed via `ffprobe` (`1,659 f / 55.30 s` and `1,836 f / 61.20 s`, `30 fps`) and sliced into `0.5 s` overview sheets (`work\t025_26_05s.png`, `work\t025_27_05s.png`) to locate shot midpoints.
> - **Frame Sheets & Native Inspections (`MEASURED`):** All `84` middle frames were rendered into 7 `4x3` sheets (`work\t025_21_sheet.png` .. `work\t025_27_sheet.png`), supplemented by `5` native `1080x1920` frames (`work\t025_hi_21_s20.png`, `work\t025_hi_23_s01.png`, `work\t025_hi_24_s07.png`, `work\t025_hi_27_ice.png`) and `4` five-frame consecutive motion bursts (`work\t025_burst_21_car.png`, `work\t025_burst_22_grass.png`, `work\t025_burst_24_suv.png`, `work\t025_burst_25_exp.png`).
> - **Labeling:** Counts, shares, medians, timecodes, and practical light counts are `MEASURED` from the `84`-shot sample. Per-shot visual classifications (e.g., `lens`, `cam_height`, `char_scale`, `realism_1to5`, `ground_class`) and the `ENGINE` attribution are `INFERRED` with stated confidence %.

---

## 1. Summary & Medians (`84` Shots Across `#21–#27`)

### 1A. Overall Census Medians & Shares (`n = 84` shots)

| Column | Distribution / Median / Share | Label |
|---|---|---|
| **Sample size** | `84` shots (`12` per video across `#21–#27`) | `MEASURED` |
| **`int_ext`** | `ext 51.2% (43)` / `int 27.4% (23)` / `mixed 21.4% (18)` | `MEASURED` |
| **`ground_class`** | `stylised PBR 69.0% (58)` / `3D scatter 22.6% (19)` / `painted-flat 1.2% (1)` / `n/a 7.1% (6)` / `photo-real PBR 0.0%` | `INFERRED` (~92%) |
| **`wall_class`** | `stylised PBR 91.7% (77)` / `n/a 8.3% (7)` / `photo-real PBR 0.0%` / `painted-flat 0.0%` | `INFERRED` (~92%) |
| **`foliage`** | `none 52.4% (44)` / `card-leaf trees 40.5% (34)` / `3D blade grass 25.0% (21)` / `bushes 1.2% (1)` / `photoreal trees 0.0%` *(overlap where grass+trees co-occur)* | `INFERRED` (~90%) |
| **`grass_coverage_pct`** | Overall median `0%` (`63/84` have `0%`); where grass present (`n=21`): median **`18%`**, range `3%–45%` | `MEASURED` (visual area) |
| **`sky`** | `none 41.7% (35)` / `gradient+puffy stylised cumulus 25.0% (21)` / `soft volumetric-like clouds 21.4% (18)` / `night+moon disc 6.0% (5)` / `overcast 6.0% (5)` / `photo-like HDRI 0.0%` | `INFERRED` (~90%) |
| **`sky_pct`** | Overall median **`9.0%`**; where atmospheric sky visible (`n=49`): median **`25.0%`** (range `2%–55%`) | `MEASURED` (visual area) |
| **`haze`** | `none 54.8% (46)` / `light 38.1% (32)` / `strong 7.1% (6)` | `INFERRED` (~88%) |
| **`horizon_contrast`** | Among `n=48` visible horizons: `low 47.9% (23)` / `med 43.8% (21)` / `high 8.3% (4)` (`n/a 42.9% (36)` overall) | `INFERRED` (~85%) |
| **`dof`** | `none 90.5% (76)` / `background soft 9.5% (8)` / `strong both near+far 0.0%` | `INFERRED` (~90%) |
| **`time_of_day`** | `day 39.3% (33)` / `interior-lamp 27.4% (23)` / `night 25.0% (21)` / `dusk 4.8% (4)` / `golden 3.6% (3)` | `INFERRED` (~92%) |
| **`key_dir`** | `side 58.3% (49)` / `front 29.8% (25)` / `back 11.9% (10)` | `INFERRED` (~85%) |
| **`practicals_count`** | Overall median **`2.0`** / mean **`3.33`** per shot (range `0–41`; spiked by `#24`'s 36-bulb marquee) | `MEASURED` |
| **`volumetric`** | `none 73.8% (62)` / `dust 10.7% (9)` / `light shafts 7.1% (6)` / `rain 6.0% (5)` / `fog in light 4.8% (4)` | `INFERRED` (~90%) |
| **`bloom`** | `light 47.6% (40)` / `none 39.3% (33)` / `heavy 13.1% (11)` | `INFERRED` (~88%) |
| **`lens_fx`** | `none 97.6% (82)` / `vignette 1.2% (1)` / `flare (4-pt glint) 1.2% (1)` *(0 CA, 0 anamorphic streaks, 0 3D motion blur)* | `MEASURED` |
| **`cam_height`** | `eye 52.4% (44)` / `waist 25.0% (21)` / `knee 8.3% (7)` / `high 7.1% (6)` / `aerial 6.0% (5)` / `ground 1.2% (1)` | `INFERRED` (~88%) |
| **`lens`** | `wide 60.7% (51)` / `normal 31.0% (26)` / `ultra-wide 4.8% (4)` / `tele 3.6% (3)` | `INFERRED` (~82%) |
| **`char_scale`** | Typical standing human vs vehicle/door/wall: `~0.95x sedan_height` (`#21,#24`), `~0.70–0.75x door/portal` (`#23,#26,#27`), `~0.35–0.50x castle_wall/gate` (`#22,#25`), `~1.05x fence_post/parapet` (`#24,#25`) | `INFERRED` (~80%) |
| **`realism_1to5`** | Overall median **`4.0`** / mean **`3.98`** (`4` = `92.9%`, `3` = `4.8%`, `5` = `2.4%`) | `INFERRED` (~90%) |

### 1B. Per-Video Summary (`12` Shots Each)

| Vid | Setting | `int / ext / mix` (`MEASURED`) | Dominant Ground / Foliage (`INFERRED`) | Med Grass % / Sky % (`MEASURED`) | Dominant Time / Key (`INFERRED`) | Practicals Med (Mean) (`MEASURED`) | Top Volumetrics / Bloom (`INFERRED`) | Top Cam / Lens (`INFERRED`) | Set Realism Med (`INFERRED`) |
|---|---|---:|---|---:|---|---:|---|---|---:|
| **`21`** | Suburban / Highway | `0 / 8 / 4` | `stylised PBR` (10) / `card-leaf trees` (9) | `0%` (`22–38%` yards) / `22.5%` | `day` (8), `night` (3) / `side` (7) | `2.5` (`3.17`) | `rain` (2), `fog` (2) / `light` (4), `heavy` (3) | `eye` (5), `waist` (4) / `wide` (8) | `4.0` |
| **`22`** | Medieval Castle Siege | `0 / 12 / 0` | `3D scatter` (7) / `3D grass+trees` (7) | `14%` (`10–35%`) / `4.0%` | `day` (8), `golden` (2) / `side` (9) | `0.0` (`0.50`) | `dust` (3), `rain` (1) / `none` (9), `heavy` (2) | `eye` (6), `high` (3) / `wide` (7) | `4.0` |
| **`23`** | 1899 Gold Mine & Canyon | `8 / 2 / 2` | `stylised PBR` (10) / `none` (10) | `0%` / `0.0%` | `interior-lamp` (8) / `side` (7) | `1.5` (`1.83`) | `dust` (3), `shafts` (2) / `none` (7), `light` (5) | `eye` (8), `waist` (4) / `wide` (6) | `4.0` |
| **`24`** | Prairie Road & Lone Tree | `0 / 8 / 4` | `3D scatter` (6), `stylised PBR` (6) / `3D grass+trees` (6) | `6%` (`12–45%`) / `26.5%` | `day` (9), `night` (2) / `side` (9) | `2.0` (`10.58`) | `fog+rain` (2), `shafts` (1) / `none` (6), `light` (5) | `eye` (5), `waist` (3) / `wide` (9) | `4.0` |
| **`25`** | Night Samurai War Camp | `2 / 9 / 1` | `stylised PBR` (8), `3D scatter` (4) / `3D grass` (5) | `0%` (`3–18%`) / `36.5%` | `night` (7), `dusk` (2) / `side` (6) | `2.0` (`2.42`) | `dust` (2) / `light` (7), `heavy` (3) | `waist` (6), `eye` (4) / `wide` (7) | `4.0` |
| **`26`** | Prison / Vault Tunnel Heist | `8 / 1 / 3` | `stylised PBR` (10) / `none` (10) | `0%` / `0.0%` | `interior-lamp` (7), `day` (4) / `side` (5) | `1.0` (`1.42`) | `light shafts` (4) / `light` (6), `heavy` (2) | `eye` (8), `waist` (3) / `wide` (8) | `4.0` |
| **`27`** | Spacecraft & Mission Control | `5 / 3 / 4` | `stylised PBR` (9) / `none` (12) | `0%` / `0.0%` *(space)* | `night/space` (7), `int-lamp` (5) / `side` (6), `front` (6) | `3.5` (`3.42`) | `none` (12) / `light` (10), `heavy` (1) | `eye` (8) / `wide` (6), `normal` (3) | `4.0` |

---

## 2. Per-Shot Census CSV (`84` Rows)

```csv
vid,t_s,place,int_ext,ground_class,ground_note,wall_class,foliage,grass_coverage_pct,sky,sky_pct,haze,horizon_contrast,dof,focus_subject,time_of_day,key_dir,practicals_count,volumetric,bloom,lens_fx,cam_height,lens,char_scale,realism_1to5,notes
21,0.6,suv_cab,mixed,stylised PBR,carpeted cab floor and textured rubber pedals,stylised PBR,none,0,gradient+puffy stylised cumulus,18,none,n/a,none,driver,day,side,3,none,light,none,eye,ultra-wide,0.85x cab_height,4,seated driver torso vs SUV cabin interior
21,2.3,highway,ext,stylised PBR,grey textured asphalt with tire marks and dashed lane line,stylised PBR,card-leaf trees,0,gradient+puffy stylised cumulus,42,light,low,none,red_sedan,day,side,2,dust,light,none,knee,wide,0.95x sedan_height,4,faceted low-poly cumulus puffs and concrete sound barrier
21,5.9,suv_dash_highway,mixed,stylised PBR,highway asphalt lanes and matte dash plastic,stylised PBR,card-leaf trees,0,gradient+puffy stylised cumulus,20,light,low,none,red_sedan,day,front,3,none,light,none,eye,wide,1.0x sedan_height,4,standing man near red sedan bumper; gantry sign overhead
21,11.6,suburban_yard,ext,3D scatter,dense 3D blade grass lawn beside concrete driveway,stylised PBR,3D blade grass+card-leaf trees,38,gradient+puffy stylised cumulus,28,none,high,none,stamp_man,day,side,0,none,none,none,knee,wide,0.95x sedan_height,4,individual tapered 3D grass blades casting crisp shadows
21,14.1,suburban_driveway,ext,3D scatter,3D blade grass lawn and concrete driveway,stylised PBR,3D blade grass+bushes,22,gradient+puffy stylised cumulus,8,none,high,none,bed_patient,day,side,0,none,none,none,waist,wide,0.95x sedan_height,4,white clapboard house and garage behind hospital bed
21,20.8,sunset_highway,ext,stylised PBR,textured asphalt with double yellow center lines,n/a,card-leaf trees,0,gradient+puffy stylised cumulus,30,light,med,background soft,red_sedan,dusk,back,8,fog in light,heavy,none,knee,normal,0.95x sedan_height,4,purple-peach sunset gradient; heavy bloom on 8 headlights
21,30.9,night_driveway,ext,stylised PBR,concrete driveway apron and curb,stylised PBR,card-leaf trees,0,soft volumetric-like clouds,25,light,low,none,green_lambo,night,side,4,fog in light,heavy,none,waist,wide,n/a,4,box truck headlights blowing out side of green car and cash pile
21,34.5,insurance_office,mixed,stylised PBR,matte green desk blotter surface,stylised PBR,none,0,gradient+puffy stylised cumulus,18,light,low,background soft,boss,day,side,0,none,none,none,eye,normal,1.0x office_chair_back,4,wood paneling inside; skyscraper skyline softened through window
21,37.7,backyard_pool,ext,stylised PBR,reflective blue pool water with tile coping and wood deck,stylised PBR,card-leaf trees,0,soft volumetric-like clouds,15,none,med,none,pool_man,night,side,12,none,heavy,none,eye,wide,0.85x fence_height,4,10 glowing patio string bulbs plus porch lantern and doorway
21,41.2,night_garage_driveway,ext,stylised PBR,paved driveway with subtle night sheen,stylised PBR,3D blade grass+card-leaf trees,5,soft volumetric-like clouds,30,none,low,none,drivers,night,front,3,none,light,none,waist,wide,0.75x garage_door_height,4,overhead garage fixture lighting three standing characters
21,45.3,wagon_cab,mixed,stylised PBR,wet asphalt glimpsed outside door glass,stylised PBR,card-leaf trees,0,overcast,10,strong,low,background soft,driver,day,front,1,rain,none,none,eye,normal,0.9x wagon_cab_height,4,vertical rain streaks and droplets outside wood-panel wagon
21,57.7,wet_highway_dashcam,ext,stylised PBR,wet reflective asphalt with SSR-like taillight streaks,stylised PBR,card-leaf trees,0,overcast,45,strong,low,none,red_sedan,day,back,2,rain,light,vignette,waist,wide,n/a,4,dashcam overlay; red sedan skids slightly airborne over wet sheen
22,0.7,castle_courtyard,ext,3D scatter,dense 3D blade grass flanking packed dirt courtyard path,stylised PBR,3D blade grass,35,gradient+puffy stylised cumulus,2,none,n/a,none,engineer,day,side,0,none,none,none,eye,normal,0.35x castle_wall_height,4,repeating running-bond stone masonry blocks and blue tiger banner
22,2.7,valley_outlook,ext,stylised PBR,patchwork farm fields and dirt foreground on hill,stylised PBR,card-leaf trees,0,soft volumetric-like clouds,30,light,med,none,valley_army,day,side,0,dust,none,none,aerial,wide,0.1x field_width,4,aerial view from parapet shadow over green/tan patchwork fields
22,4.4,dusty_valley_road,ext,3D scatter,dirt road with pebble scatter and grassy verges,n/a,3D blade grass+card-leaf trees,10,soft volumetric-like clouds,3,light,low,none,warlord,day,side,0,dust,none,none,high,wide,0.55x palanquin_height,3,2D inked shields mixed into 3D valley set; dust plume behind army
22,6.9,castle_archway,ext,stylised PBR,worn dirt and cobble courtyard floor,stylised PBR,card-leaf trees,0,soft volumetric-like clouds,2,none,med,none,soldiers,day,side,0,none,none,none,eye,normal,0.45x archway_height,4,stone gatehouse archway opening onto distant green hills
22,14.2,fortress_yard,ext,3D scatter,3D blade grass tufts and worn dirt yard,stylised PBR,3D blade grass+card-leaf trees,18,soft volumetric-like clouds,22,light,med,none,captain_engineer,golden,side,0,none,none,none,eye,normal,0.75x launcher_cart_height,4,warm late-afternoon light on red conical watchtower roof
22,18.9,rocket_board_macro,ext,stylised PBR,stone courtyard floor blurred in background,stylised PBR,none,0,none,0,none,n/a,background soft,rocket_arrow,day,side,0,none,none,none,eye,tele,n/a,4,shallow DOF macro shot on bamboo rocket arrow and perforated board
22,26.7,castle_battlements,ext,3D scatter,3D blade grass growing across stepped stone blocks,stylised PBR,3D blade grass+card-leaf trees,22,soft volumetric-like clouds,18,light,med,none,engineer,golden,side,0,none,none,none,high,wide,0.4x castle_wall_height,4,golden-hour dusk clouds behind red conical turret
22,32.2,night_pagoda_yard,ext,stylised PBR,wet stone flagstones with puddle specular reflections,stylised PBR,none,0,overcast,12,light,low,none,engineer_on_cart,night,side,4,rain,light,none,eye,wide,0.6x launcher_cart_height,4,night rain streaks and 4 warm wall lanterns on pagoda facade
22,40.4,dusk_valley_army,ext,3D scatter,3D grass and trampled dirt slope,stylised PBR,3D blade grass+card-leaf trees,18,soft volumetric-like clouds,28,light,med,none,enemy_soldiers,dusk,side,0,none,none,none,eye,normal,0.35x palanquin_height,3,2D inked shields in 3D grass; blue mountain haze behind
22,43.9,aerial_siege_wall,ext,3D scatter,3D grass at wall base and patchwork valley fields,stylised PBR,3D blade grass+card-leaf trees,25,none,0,light,n/a,none,siege_army,day,side,0,none,none,none,aerial,wide,0.7x inked_shield_height,4,high downward angle from stone parapet over dozens of soldiers
22,53.2,launcher_fuse_insert,ext,stylised PBR,wood cart trestle and dark stone parapet edge,stylised PBR,none,0,none,0,none,n/a,none,igniting_fuses,day,front,1,none,heavy,none,waist,wide,n/a,4,strong radial bloom from 82-fuse ignition hub
22,64.7,castle_wall_explosion,ext,3D scatter,3D grass slope and valley fields beneath fireball,stylised PBR,3D blade grass+card-leaf trees,10,soft volumetric-like clouds,5,light,med,none,fireball,day,front,1,dust,heavy,none,high,wide,n/a,4,huge volumetric-like fireball and sky lightning bolt above valley
23,0.5,mine_tunnel,int,stylised PBR,textured cave dirt with 3D steel rails and wood ties,stylised PBR,none,0,none,0,none,n/a,background soft,miner_shotgun,interior-lamp,back,4,light shafts+dust,light,flare,waist,normal,0.75x timber_post_height,4,crisp volumetric spotlight cone w/ dust motes + 4-pt star glint on gun
23,2.4,mine_alcove,int,stylised PBR,packed mine dirt with scattered gravel stones,stylised PBR,none,0,none,0,none,n/a,none,gold_nugget,interior-lamp,side,2,light shafts,light,none,eye,normal,1.8x crate_height,3,2D inked sandwich in 3D rock alcove; orange glow cone from nugget
23,9.9,deep_mine_tunnel,int,stylised PBR,mine dirt floor and curved steel rails,stylised PBR,none,0,none,0,light,n/a,none,miner,interior-lamp,side,5,none,light,none,eye,wide,0.75x timber_post_height,4,hanging brass lantern foreground plus 4 receding tunnel lamps
23,12.7,canyon_mine_yard,ext,stylised PBR,gravel ballast and wooden rail ties,stylised PBR,card-leaf trees,0,none,0,strong,low,none,minecart_nellie,day,back,1,dust,none,none,waist,normal,1.0x minecart_height,4,layered sandstone cliff with sparse pines; golden canyon dust haze left
23,17.2,assayer_store,int,stylised PBR,wide wood plank floorboards,stylised PBR,none,0,none,0,none,n/a,none,miner_assayer,interior-lamp,front,2,none,light,none,eye,wide,1.55x counter_height,4,pressed-tin ceiling tiles and wood clapboard store walls
23,20.4,mountain_mine_road,ext,stylised PBR,packed mountain dirt road and foreground rail,stylised PBR,card-leaf trees,0,gradient+puffy stylised cumulus,22,light,med,none,vintage_roadster,day,side,0,dust,none,none,waist,wide,0.95x roadster_windshield,4,dense low-poly pine forest on distant sunlit mountain slope
23,23.2,mine_portal,mixed,stylised PBR,dirt yard and steel rails entering dark portal,stylised PBR,none,0,none,0,light,n/a,none,investors,day,side,4,none,none,none,eye,wide,0.75x portal_height,4,SURE THING MINE timber portal framed against rock slope
23,28.2,panning_shack,int,stylised PBR,textured mine dirt floor,stylised PBR,none,0,none,0,none,n/a,none,prospector,interior-lamp,front,1,none,none,none,eye,wide,3.2x washtub_height,4,horizontal rough-sawn plank shack walls inside rock cavern
23,32.9,gold_pan_macro,int,stylised PBR,mine dirt and rails softly blurred below,stylised PBR,none,0,none,0,none,n/a,background soft,gold_flakes,interior-lamp,side,3,none,light,none,waist,tele,n/a,4,macro focus on gold nugget and flakes; receding tunnel lamps
23,42.2,shack_calendar_wall,int,stylised PBR,n/a (framed waist-up),stylised PBR,none,0,none,0,none,n/a,none,two_miners,interior-lamp,front,0,none,none,none,eye,normal,4.5x calendar_height,4,warm plank wall with 1909 SEPTEMBER wall calendar
23,45.4,mine_portal_rack,mixed,stylised PBR,dirt yard and rails,stylised PBR,none,0,none,0,none,n/a,none,investors_inside,day,side,0,none,none,none,eye,wide,0.9x tool_rack_height,4,pickaxe rack left of timber portal
23,58.7,gold_vein_wall,int,stylised PBR,n/a (rock wall framing),stylised PBR,none,0,none,0,none,n/a,none,gold_vein,interior-lamp,front,0,none,light,none,eye,normal,0.75x gold_vein_height,4,sculpted ochre rock face with glossy metallic gold vein
24,0.7,prairie_lone_tree,ext,3D scatter,dense 3D blade grass with small dirt burrow,stylised PBR,3D blade grass,45,soft volumetric-like clouds,15,light,low,none,planter_man,day,side,0,none,none,none,knee,wide,1.05x fence_post_height,4,sculpted grooved tree trunk and barbed-wire fence
24,2.9,rural_highway_tree,ext,3D scatter,2-lane asphalt road and dense 3D grass shoulder,stylised PBR,3D blade grass+card-leaf trees,20,gradient+puffy stylised cumulus,25,light,med,none,lone_tree_car,day,side,2,none,none,none,waist,wide,0.95x wagon_height,4,lone tree with clumped leaf-card canopy casting long road shadow
24,7.4,aerial_plains_highway,ext,stylised PBR,striped tan/green crop fields split by straight highway,n/a,card-leaf trees,0,gradient+puffy stylised cumulus,35,light,med,none,lone_tree,day,side,0,none,none,none,aerial,wide,n/a,4,flat plains horizon with single roadside tree and long shadow
24,14.9,roadside_marquee_tree,ext,3D scatter,asphalt edge and 3D blade grass at tree base,stylised PBR,3D blade grass+card-leaf trees,15,gradient+puffy stylised cumulus,12,none,med,none,marquee_sign,day,side,36,none,light,none,eye,normal,0.95x marquee_sign_height,4,36 glowing bulbs on arrow sign; stylized grooved bark and leaf clusters
24,17.9,roadside_tow_truck,ext,3D scatter,gravel shoulder and 3D blade grass tufts,n/a,3D blade grass+card-leaf trees,15,gradient+puffy stylised cumulus,30,none,med,none,tow_truck,day,side,0,none,none,none,waist,wide,0.75x truck_cab_height,4,red tow truck parked on grassy roadside shoulder
24,22.9,town_main_street,ext,stylised PBR,smooth grey asphalt with double yellow center stripes,stylised PBR,none,0,soft volumetric-like clouds,45,light,med,none,sheriff_suv,day,side,2,none,none,none,knee,wide,n/a,4,two-story brick/painted main street storefronts and dark-bellied clouds
24,25.7,sheriff_cab_side,mixed,stylised PBR,crop field glimpsed past SUV hood,stylised PBR,none,0,gradient+puffy stylised cumulus,20,light,med,none,sheriff,day,side,2,none,none,none,eye,normal,0.9x suv_cab_height,4,sharp SUV paint reflections and zero motion blur on road
24,28.4,crashed_suv_tree,ext,3D scatter,asphalt road and 3D grass foreground strip,n/a,3D blade grass+card-leaf trees,12,gradient+puffy stylised cumulus,15,none,med,none,crashed_suv,day,side,36,none,light,none,waist,normal,n/a,4,side profile of Sheriff SUV nose-first into tree trunk
24,35.4,prairie_fence_godrays,ext,3D scatter,tall sunlit 3D blade grass along fence,stylised PBR,3D blade grass,35,soft volumetric-like clouds,55,light,low,none,overturned_chair,day,back,0,light shafts,light,none,ground,wide,1.05x fence_post_height,4,diagonal sun god-rays descending through hazy bright sky
24,37.2,repair_garage,mixed,stylised PBR,smooth concrete bay floor with red/white safety lines,stylised PBR,none,0,gradient+puffy stylised cumulus,5,none,med,none,mechanic_suv,interior-lamp,front,4,none,light,none,eye,wide,0.95x suv_height,4,painted cinderblock bay with overhead fluorescent lights and open bay door
24,43.7,night_rain_gantry,mixed,stylised PBR,wet asphalt lanes lit by SUV headlights,stylised PBR,card-leaf trees,0,overcast,38,strong,low,none,gantry_sign,night,front,4,fog in light+rain,light,none,eye,wide,n/a,4,rain streaks and dense volumetric fog in headlight beams toward TARGET FIXATION
24,50.9,night_rain_marquee,mixed,stylised PBR,wet asphalt reflecting fog and lit arrow sign,stylised PBR,card-leaf trees,0,overcast,28,strong,low,none,lit_marquee,night,front,41,fog in light+rain,heavy,none,eye,wide,n/a,4,heavy fog bloom around 36-bulb marquee + 5 glowing dash screens
25,0.5,night_camp_perimeter,ext,3D scatter,dirt ground with dry 3D grass tufts,stylised PBR,3D blade grass+card-leaf trees,18,soft volumetric-like clouds,30,light,low,none,samurai_bomb,night,side,0,none,none,none,knee,wide,0.45x tent_height,4,cool blue moonlight on dark olive 3D grass and canvas tent slope
25,3.3,night_campfire,ext,3D scatter,packed dirt with sparse grass and wooden planks,stylised PBR,3D blade grass+card-leaf trees,4,night+moon disc,45,light,low,none,three_samurai,night,front,2,dust,heavy,none,waist,wide,2.2x bench_height,4,bright glowing full moon disc and warm campfire flame with smoke column
25,5.5,aerial_night_camp,ext,stylised PBR,patchwork green/tan valley fields and dirt road,stylised PBR,card-leaf trees,0,night+moon disc,30,light,low,none,barracks_road,night,back,5,none,light,none,aerial,wide,0.35x barracks_eave,4,same patchwork field terrain style as #22 lit by full moon disc
25,7.8,night_castle_parapet,ext,stylised PBR,stone terrace pavers,stylised PBR,none,0,night+moon disc,38,light,med,none,samurai_bomb,night,back,2,none,light,none,waist,normal,1.05x parapet_wall_height,4,moonlit stone battlements overlooking warm-lit pavilion
25,11.0,commander_tent_int,int,stylised PBR,ornate red/gold patterned rug over tent floor,stylised PBR,none,0,none,0,none,n/a,none,captain_soldier,interior-lamp,front,2,none,light,none,eye,wide,0.85x armor_stand_height,4,draped canvas ceiling panels and folding screens inside command tent
25,17.8,tent_doorway_twilight,mixed,stylised PBR,ornate tent rug transitioning to outdoor dirt,stylised PBR,none,0,soft volumetric-like clouds,8,none,low,none,sneaking_samurai,dusk,front,4,none,light,none,eye,wide,0.85x tent_door_height,4,warm interior lanterns vs blue dusk camp visible through doorway
25,19.0,fortress_gate_int,int,stylised PBR,large cut stone floor slabs,stylised PBR,none,0,none,0,none,n/a,none,gate_guard,interior-lamp,side,3,none,light,none,eye,wide,0.5x gate_height,4,iron-studded timber gate and wall lanterns
25,23.5,night_camp_bench,ext,stylised PBR,packed camp dirt,n/a,card-leaf trees,0,night+moon disc,50,light,low,none,three_samurai,night,front,2,none,light,none,waist,normal,2.2x bench_height,4,full moon disc centered behind dark pine silhouettes
25,37.3,night_drum_post,ext,3D scatter,packed dirt with tiny edge grass tufts,stylised PBR,3D blade grass,3,night+moon disc,35,light,low,none,samurai_crowd,night,side,4,none,light,none,waist,normal,1.35x drum_stand_height,4,hanging camp lanterns and moonlit night camp
25,42.0,night_torch_camp,ext,3D scatter,dirt yard with dry 3D grass tufts,stylised PBR,3D blade grass,12,soft volumetric-like clouds,40,light,low,none,torch_samurai,night,side,4,none,heavy,none,waist,wide,0.8x tent_eave_height,4,bright torch flame bloom illuminating dry grass and tent
25,49.3,dusk_camp_spool,ext,3D scatter,dirt yard with 3D grass and rounded hillock,stylised PBR,3D blade grass+card-leaf trees,12,soft volumetric-like clouds,38,light,low,background soft,close_samurai,dusk,side,0,none,none,none,eye,normal,3.8x wood_spool_height,4,soft blue twilight sky and softened distant camp behind close-up
25,58.3,castle_mushroom_cloud,ext,stylised PBR,cut stone parapet blocks,stylised PBR,card-leaf trees,0,soft volumetric-like clouds,55,strong,low,none,mushroom_cloud,golden,back,1,dust,heavy,none,waist,normal,1.05x parapet_wall_height,4,massive glowing mushroom cloud; exposure on stone wall stays steady
26,1.0,prison_cell_day,int,stylised PBR,smooth maroon epoxy floor with jagged dirt dig hole,stylised PBR,none,0,gradient+puffy stylised cumulus,3,none,n/a,none,prisoner_digging,day,side,0,light shafts,light,none,eye,wide,0.75x bunk_height,4,diagonal sunlight beam from barred high window onto cell floor
26,3.5,tunnel_strata_cutaway,mixed,painted-flat,layered orange/tan cross-section strata with brick shaft,stylised PBR,card-leaf trees,0,gradient+puffy stylised cumulus,15,light,med,none,tunnel_cutaway,day,side,0,none,none,none,eye,normal,0.1x building_height,3,illustrated geological cross-section beneath 3D brick city row
26,5.2,bank_vault_int,int,stylised PBR,polished dark floor with circular brass floor hatch,stylised PBR,none,0,none,0,none,n/a,none,prisoner_in_hatch,interior-lamp,front,0,none,light,none,waist,wide,0.35x vault_door_dia,4,giant geared brass vault door and marble columns
26,7.0,town_street_cutaway,mixed,stylised PBR,paved city avenue over painted-flat tunnel cutaway,stylised PBR,none,0,gradient+puffy stylised cumulus,30,light,med,none,street_bank,day,side,0,none,none,none,high,wide,n/a,4,3D town avenue with water tower and church steeple above dirt cutaway
26,13.7,prison_dayroom,int,stylised PBR,dark concrete floor with yellow safety stripe,stylised PBR,none,0,none,0,none,n/a,none,card_players,interior-lamp,back,6,light shafts,light,none,eye,wide,1.8x table_height,4,two-tier steel cellblock balconies and overhead high-bay haze
26,16.2,cellblock_corridor,int,stylised PBR,maroon cell floor,stylised PBR,none,0,none,0,none,n/a,none,cellmates,interior-lamp,back,1,light shafts,light,none,eye,ultra-wide,0.7x cell_door_height,4,bright corridor backlight streaming through turquoise cell bars
26,23.7,prison_cell_night,int,stylised PBR,dark floor illuminated from glowing tunnel hole,stylised PBR,none,0,none,0,none,n/a,none,cellmate_bunk,night,front,1,none,heavy,none,waist,wide,0.75x bunk_height,4,cool blue moonlight vs warm orange bloom from floor tunnel
26,31.5,prison_double_doors,int,stylised PBR,smooth concrete corridor floor with boot footprints,stylised PBR,none,0,none,0,none,n/a,none,double_doors,interior-lamp,back,0,light shafts,heavy,none,waist,normal,n/a,4,intense white light bleed around and under steel double doors
26,39.0,cell24_inspection,int,stylised PBR,maroon cell floor,stylised PBR,none,0,none,0,none,n/a,none,guard_bag,interior-lamp,side,2,none,light,none,eye,wide,0.75x cell_door_height,4,bright interior inspection under turquoise bars and painted block wall
26,42.7,cctv_security_room,int,stylised PBR,n/a (desk-up framing),stylised PBR,none,0,none,0,none,n/a,none,guards_cctv,interior-lamp,front,3,none,light,none,eye,normal,1.3x monitor_height,4,three glowing CCTV monitors lighting guards in dark room
26,51.2,xray_screening_lane,mixed,stylised PBR,light grey tile floor with yellow hazard line,stylised PBR,none,0,gradient+puffy stylised cumulus,2,none,n/a,none,guard_xray,interior-lamp,front,3,none,none,none,eye,wide,0.7x exit_door_height,4,staff screening room with open exit door showing brick building
26,54.2,autumn_prison_sidewalk,ext,stylised PBR,speckled concrete sidewalk with fallen leaves and asphalt,stylised PBR,card-leaf trees,0,gradient+puffy stylised cumulus,15,light,med,none,guards_boxes,day,side,1,none,none,none,eye,wide,0.65x door_frame_height,4,bare winter-autumn tree and scattered fallen leaves on sidewalk
27,0.5,spacecraft_head,mixed,stylised PBR,glossy black-and-white checkerboard tiles,stylised PBR,none,0,none,0,none,n/a,none,new_guy_toilet,interior-lamp,front,0,none,light,none,eye,wide,1.7x toilet_height,4,Earth horizon and deep space visible through curved bathroom porthole
27,2.7,earth_orbit_space,ext,n/a,n/a (Earth globe below),n/a,none,0,none,0,none,high,none,lodestar_ship,night,side,1,none,heavy,none,aerial,wide,n/a,4,LODESTAR spacecraft over curved Earth cloud deck; thruster bloom
27,6.7,mission_control_3,int,stylised PBR,speckled dark-blue control room floor,stylised PBR,none,0,none,0,none,n/a,none,flight_director,interior-lamp,front,6,none,light,none,eye,wide,1.4x console_height,4,huge dark telemetry wall with glowing world map and countdown 3
27,12.2,spacecraft_galley,int,stylised PBR,light speckled deck laminate,stylised PBR,none,0,none,0,none,n/a,none,three_astronauts,interior-lamp,front,3,none,none,none,eye,wide,0.75x bulkhead_door_height,4,riveted white/grey bulkheads with NO FLUSHING TONIGHT framed poster
27,15.5,spacecraft_sleep_bay,int,stylised PBR,dark metallic deck,stylised PBR,none,0,none,0,none,n/a,none,floating_astronaut,night,side,2,none,light,none,eye,wide,0.85x sleep_pod_length,4,dim blue sleep-mode bay with space porthole
27,20.7,cockpit_glass_dome,mixed,stylised PBR,dark cockpit deck with orange-trimmed seats,stylised PBR,none,0,none,0,none,n/a,none,navigator,night,side,4,none,light,none,high,ultra-wide,1.1x pilot_seat_height,4,faceted glass cockpit canopy against dense starfield
27,27.7,mission_control_alert,int,stylised PBR,speckled blue control floor,stylised PBR,none,0,none,0,none,n/a,none,flight_director,interior-lamp,front,4,none,light,none,eye,normal,1.4x console_height,4,red OFF COURSE telemetry curve and ticker bars
27,31.2,deep_space_lodestar,ext,n/a,n/a (deep space),stylised PBR,none,0,none,0,none,n/a,none,lodestar_hull,night,side,7,none,light,none,eye,normal,n/a,4,riveted dark hull with 7 lit orange windows and solar dish
27,38.5,waste_vent_pipe_bay,int,stylised PBR,textured yellow insulation bay panels,stylised PBR,none,0,none,0,none,n/a,none,waste_hose,interior-lamp,side,1,none,light,none,high,wide,n/a,5,crisp metallic pipe flanges and glowing blue waste hose
27,47.7,ice_crystal_macro,ext,n/a,n/a (deep space),stylised PBR,none,0,none,0,none,n/a,background soft,hex_ice_crystal,night,side,7,none,light,none,eye,tele,n/a,5,true glass refraction of hull stripe inside hex crystal + circular bokeh
27,53.2,cockpit_dome_wide,mixed,stylised PBR,cockpit instrument console,stylised PBR,none,0,none,0,none,n/a,none,three_astronauts,night,front,4,none,light,none,knee,ultra-wide,0.55x canopy_height,4,low wide angle inside glass canopy looking up into starfield
27,58.0,cockpit_telescope,mixed,stylised PBR,cockpit seat deck,stylised PBR,none,0,none,0,none,n/a,none,navigator_scope,night,side,2,none,light,none,eye,normal,1.05x pilot_seat_height,4,star nebula streak through glass canopy beside navigator
```

---

## 3. ENGINE & ASSET PACK ANALYSIS (`INFERRED`)

### 3A. Renderer / Engine Attribution
- **Primary Call: Blender (Cycles path-tracer, or Blender Cycles + EEVEE hybrid with 2D Grease Pencil / composited character layer)** — **`75%` confidence**
  *(Runners-up: Unreal Engine 5 with Lumen + disabled Motion Blur/Auto-Exposure `~15%`; Unity HDRP `~10%`.)*

### 3B. Concrete Forensic Tells Observed (with Timecodes)

1. **Zero TAA / TSR Ghost Trails Behind Fast-Moving Characters & Vehicles (`#21` `2.2–2.3 s`, `#22` `0.7–0.8 s`, `#24` `22.9 s`):**
   - Inspected consecutive 30 fps frames (`work\t025_burst_21_car.png` `f66–f70`, `work\t025_burst_22_grass.png` `f20–f24`, `work\t025_burst_24_suv.png` `f686–f690`). Fast-moving red sedan, Sheriff SUV (`SO 1142`), dark thin 2D character limbs, and wire fences show **zero temporal ghosting, smear, or disocclusion shimmer**—strongly against default UE5 TSR/TAA.
2. **Zero Auto-Exposure / Eye Adaptation Drift After Bright Events (`#25` `58.0–58.5 s`):**
   - Checked `work\t025_burst_25_exp.png` (`f1740–f1756`). As the massive glowing nuclear fireball expands and brightens across `16` frames, exposure on the foreground stone parapet, sky, and both characters remains **100% locked** (no darkening/recovery curve typical of UE5 default Eye Adaptation).
3. **True Ray-Traced Refraction & Crisp Shadowing on Micro-Details (`#27` `47.7 s`):**
   - In `work\t025_hi_27_ice.png` (`f1432`), the hexagonal foreground ice crystal shows **true physical refraction and internal reflection** of the `LODESTAR` orange hull stripe and the cockpit astronaut inside the crystal, plus clean circular bokeh on background droplets and **zero cascaded shadow-map (CSM) stair-stepping** on tiny hull hex bolts and panel seams. This is a strong Cycles/path-traced tell rather than real-time rasterized EEVEE/Unity/UE5 SSR.
4. **Zero Motion Blur on 3D Camera / Vehicle Moves (`#21` `2.2 s`, `#24` `22.9 s`):**
   - Even at highway speed (`#21` `2.2 s`, `#24` `22.9 s`), asphalt texture, license plates (`SO 1142`), and car edges stay razor-sharp frame-to-frame (3D motion blur disabled; speed cues rely on wheel spin, smoke/dust, rain streaks `#21` `57.7 s`, or 2D smears).
5. **Wind Animation on 3D Grass Without LOD / Foliage Pop-In (`#22` `0.7–0.8 s`, `#22` `2.7 s`, `#24` `7.4 s`):**
   - In `work\t025_burst_22_grass.png` (`f20–f24`), individual tapered 3D grass blades gently sway frame-to-frame. Across aerial pans (`#22` `2.7 s`, `#24` `7.4 s`, `#25` `5.5 s`), distant trees/fields show **zero LOD pop-in**.
6. **Specular / Wet-Surface Reflections Without Edge Cutoff (`#21` `57.7 s`, `#22` `32.2 s`):**
   - In `work\t025_hi_21_s20.png` (`f1731`), wet highway asphalt renders vertical glossy reflection streaks of the taillights, and the foreground white hood carries subtle edge reflections even near the bottom frame border (no harsh SSR screen-edge cutoff).
7. **Volumetric Cones + Isotropic Glare Bloom + No Anamorphic Lens Flare (`#23` `0.5 s`, `#24` `14.9 s`, `#24` `35.4 s`, `#24` `50.9 s`):**
   - Volumetric spotlights (`#23` `f14`, `work\t025_hi_23_s01.png`) and sunbeams (`#24` `f1062`) use clean smooth cones + floating dust motes; note the 2D character is composited/illuminated smoothly inside the cone while casting a ground shadow. Bloom (`#21` `37.7 s`, `#24` `14.9 s`, `#26` `23.7 s`) is soft isotropic Gaussian glare (matching Blender Compositor Glare / Fog Glow), with **no** default UE5 starburst/anamorphic lens flares (only a single stylized 4-pt glint on `#23` `0.5 s` shotgun).

### 3C. Asset & Pack Recognition (`INFERRED`)
- **Not Megascans / Not UE5 City Sample (`85%` confidence):**
  - **Grass (`#21` `11.6 s`, `#22` `0.7 s`, `#24` `14.9 s`):** Uniformly tapered stylized 3D blade tufts (`work\t025_hi_24_s07.png`)—looks like a custom Blender Geometry Nodes / particle-hair grass shader or a stylized nature asset pack, **not** Quixel Megascans scanned grass clumps.
  - **Trees & Bark (`#24` `2.9 s`, `#24` `14.9 s`):** Sculpted vertical-grooved stylized bark + clumped metaball/leaf-card canopy (`work\t025_hi_24_s07.png`)—custom stylized/procedural or Blender stylized tree generator, **not** Megascans photogrammetry.
  - **Clouds & Valley Terrain (`#21` `2.3 s`, `#22` `2.7 s`, `#25` `5.5 s`):** Low-poly faceted cumulus meshes (`#21` `2.3 s`, `work\t025_burst_21_car.png`) alongside soft procedural/volumetric cloud puffs (`#22`, `#24`, `#25`), and identical stylized patchwork agricultural fields in `#22` (`2.7 s`, `43.9 s`) and `#25` (`5.5 s`), pointing to a shared in-house Blender terrain/environment library.
  - **Vehicles (`#21`, `#24`):** Clean mid-poly stylized-realistic generic vehicles (red sedan, white/teal SUV, green supercar, Sheriff SUV, tow truck) lacking real manufacturer badges—custom-modeled or kitbashed mid-poly asset library (e.g., BlenderKit/Sketchfab-style mid-poly packs), **not** UE5 City Sample vehicles.
