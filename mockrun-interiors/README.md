# mockrun-interiors (track S2, mock run 2026-12-19): Lisbon bakery INTERIOR sets SHOP / PAY / VAULT

Branch vellorz/mvp-media `claude/project-thread-27tbj3`. Blender 4.2 (PC 4.2.23; cloud `bpy==4.2.0` in a python3.11 venv). Needs `envfx.py` from track S
(vellorz/mvp-media `claude/project-thread-occupu` mockrun-sets/): set `S_KIT=<that folder>`.

| File | What |
|---|---|
| bakery.py | `python bakery.py SHOP|PAY|VAULT out.blend` (PC: `blender -b -P bakery.py -- PAY out.blend`). Builds the set, lights, env FX, marks, camera stations. |
| s2mats.py | procedural semi-real surfaces (plaster, terracotta, Lisbon azulejo dado, brick + soot, limestone, wood grain, iron/brass/tin/copper, burlap, tart custard with black spots, flame). Poly Haven Barrel_01 is OFF by default (it is a modern red oil drum; S2_PHBARREL=1 to force). Uses a Poly Haven scan instead when `PH_CACHE` holds it on disk (default on the PC: D:\AI\ue5\phcache, layout `tex/<id>/diff_*`), no network. Renamed from mats.py so the S kit's mats.py cannot shadow it; S_KIT is appended to sys.path. |
| s2check.py | `python s2check.py X.blend [CAM ...]`: COLLIDE (shot-only props such as the S19 ovens, shown for the test, must not cut into any set mesh: BVH triangle overlap) + POSTER check (whole poster incl. frame + mat border inside the 9:16 frame with 2 % margin, 49 rays from the lens unoccluded, height share) on S25_END by default + SET LINT (>=1 `_CHR` key, env FX present, no plain untextured mesh, front wall camera-invisible). Exit 1 on FAIL. |
| interiorband.py | `python interiorband.py IMG ...`: our stills vs Rick's interior band (same metrics as astra/report.py: luma p10/p50/p90, saturation, lit-minus-shadow b*, plain-wall proxy). Results: RICK_BAND_S2.md. |
| still.py | cloud CPU preview still: `python still.py X.blend CAM out.png [PCT SPP FRAME]` (points the steam cards at CAM). |

## What each set holds
- **SHOP** (S10, S11, S19, S21): 7 x 6 x 3.4 m. Whitewashed plaster over a blue-white azulejo dado + rail, terracotta floor, beamed ceiling. Back: counter (panelled oak, dark top, tray of burnt-spot tarts, jar, ledger, brass scale), shelf runs (sugar cones in blue paper, glazed jars, copper), copper pans on a rail. Left: brick dome oven with arched mouth, sooty chamber, embers + 6 licking flames (driver-animated), tray of tarts INSIDE the oven (S11 paddle pull), paddle + log pile, cooling tray with steam. Centre: work table (flour, bowl of cream, 5 eggs, whisk, rolling pin, tart tins with dough + empty). Right: window (mullions, sill, sky card, facade across the street), sacks + barrels. Hanging brass oil lamp.
- **PAY** (S25): same shop, warm low late-day sun across to the back wall, and the framed Lisbon poster (0.82 x 1.23 m + mat + oak frame) centred behind the counter. `POSTER=` path (default lead/poster 1x; use the 4x file on the PC for 1440x2560).
- **VAULT** (S20): 2.6 m stone room, strapped oak door with lock plate + keyhole + ring (hinge pivot `S2_vault_door_pv`), table with iron recipe box (lid pivot `S2_ironbox_lid_pv`, brass hasp + padlock), folded recipe paper, ledger shelf, lantern on the table (warm pool, volume halo, motes), cold fill.
- **S19 new ovens** (SHOP only, never in PAY): collection `S2_S19_new_ovens` (hidden): two square brick ovens on iron wheels, END marks on free floor in front of the counter at (0.85, 2.95) and (2.25, 2.95), doors facing the room; the build track wheels the roots in from the street door. Door pivots `S2_bigoven{1,2}_door_pv` (rotate Z), fire lights `*_fire_CHR_S19` (rename to `*_fire_CHR` in the S19 shot). The fire light is driven by the door pivot angle (closed = off, full at 0.6 rad open), so a closed iron door never shows a warm cast; closed doors show only a thin ember seam (SEAMEM). Fixed 2026-12-21: v3 and older had them on top of the counter with the flues against the poster wall (owner caught it on the S19 station still); s2check COLLIDE now fails that (18 contacts) and passes the new marks (0).

## Lights (rule 723: key lights end with `_CHR`)
SHOP: `S2_SHOP_window_sun_CHR` (sun through the window, cool-warm), `S2_oven_fire_CHR` (orange, flicker), `S2_oil_lamp_CHR` (warm, flicker). Fills: window area fill, ceiling bounce, oven inner fire. PAY: `S2_PAY_window_sun_CHR` low and warm + poster picture light. VAULT: `S2_vault_lantern_CHR` (flicker) + cold fill.
All flicker / flame motion = drivers on frame (no keys, no caches): any frame renders on its own.

## Env FX (envfx.py from track S)
Flour motes only along the window sun shaft (rule 719), sun-beam volume (`BEAMDEN`), steam off the cooling tray and the counter tray, oven smoke wisp, heat shimmer card over the oven mouth (refractive, 4D noise), vault motes + lantern halo. Steam/smoke cards face `S2_FX_FACE`, an empty that copies the rotation of the camera in its `follow_cam` constraint: set that target to each shot camera.

## Marks + camera stations
Empties `S2_MARK_*` (monk_table, monk_oven, counter_server, counter_customer, vault_shopman, vault_door_in, vault_keyhole). Cameras `S2_CAM_S10_A`, `S10_B_topdown`, `S11`, `S19`, `S21`, `WIDE`, `S25_A`, `S25_END`, `S20_A`, `S20_B`, `S20_KEY` are starting stations; track K owns the moves.

## Env knobs
SPP, RW/RH, EXPO (shop), VEXPO (vault), SUNW, BEAMW, BEAMDEN, MOTES, BOUNCEW, FIREW, FIREEM, LANTERN_W, VFILL, HALODEN, POSTER, POSTER_EMIT, PH_CACHE, S2_SCAN.

## Look notes (v3, tuned to Rick's interior band)
- `grade()` compositor per set: saturation (SHOP .92, PAY 1.12, VAULT 1.35) + lift-gamma-gain lift with cool shadows (Rick lit areas warmer than shadows). Env S2_SAT, S2_LIFT. Exposure SHOP +0.25, PAY -0.25, VAULT +0.85 (VEXPO); bounce 80 W from above (Rick key is overhead in 55 % of interiors).
- Rick interiors (astra/RICK_INTERIORS.md): 0-2 visible practicals, dust 15 %, beams 8 %, fire 3 %, no steam/smoke in the sample. Our oven smoke/steam is story-driven (S11 'steam', S19 'hot ones'); keep it subtle.

## Look notes (v2)
- Fire: pure-emission flames (FIREEM 1.4): under AgX a stronger emission turns peach/white, 1.4 keeps it orange. Lamp flame 2.5. Look `AgX - Punchy` (LOOK env).
- Poly Haven scans when PH_CACHE points at the cloud pack's `ue5_phcache` (PC: D:\AI\ue5\phcache): weathered_planks (beams/ceiling/oak), brick_wall_005 (plain brick), Barrel_01 model. Without it everything is procedural (both pass s2check).
- Oven mouth: brick arch ring hides the face/dome boolean seam; the dome cutters run right through it (a short cutter leaves a brick cap inside).

## Status (see WORKBOARD S2 RESUME block)
v1 sets build + pass s2check (poster S25_END: inside, 0/49 occluded, 54 % of frame height). Cloud preview stills in stills/. v2: fire reads orange, arch ring, scans optional. Open: sun-beam volume: BEAMDEN 0.25 default; shafts read from S2_CAM_WINDOW (stills/v4), not from WIDE which faces away, scanned textures on the PC (PH_CACHE) not yet tried, Astra Rick-interior measurements (astra/) pending to tune density/light bands.
