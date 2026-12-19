# 03 SETS, ASSETS, PROPS, LIGHT (playbook, Dec 16 2026)

**Repos** (vellorz/mvp-media, checked heads):
- yzrarr a0f8bcd: `sets-kit/`
- ajqd7l 326862e: `asset-lib/`
- 5kt6vs a4ef81c: `render-test/rvk7/`
- tkrtgf b033b0e: `engine/cartoon-3d/RULES_CONSOLIDATED.md`

The v10 chain pins sets at yzrarr 6a71f892. Pin shas in every chain (AT.3).

**Look:** Rick's newest semi-real diorama tier (#21-#27).
- 0 px ink on sets (owner card Dec 14; rule 650).
- Clean stylised PBR with real relief. No photo-scan look, no photo sky, no whole-frame grain (650).
- Warm key / cool fill, light haze, painted cloud sky.
- DOF off or f/11+ on set shots (651). Only macro inserts are soft.
- Real-world prop scale (654). Words only on 3D objects (656).

## 1. Steps

**S0. Read docs + rule 330 reference sheets.**
- Re-read from disk: RESUME.md, RULES_CONSOLIDATED, master guide, gap report (AV.*, AZ.*).
- Sheet for every NEW set, and every new asset with no passed sheet on file:
  - Our still left, 2+ Rick frames of the same kind of place or object (similar camera size) right.
  - PASS/FAIL lines: ink, shading, palette/saturation, detail, scale vs a character, 3 depth layers.
- Tool: `python3 research/rick-style-spec/new-analysis-15-rick-sets/kit/sbs.py ours.png rick.png out.jpg`
- Output: `<build>/REFERENCE_SHEETS/`. Write each sheet path into the asset manifest.
- **GATE:** any FAIL = redraw before the build. Rick frames are comparison only: never copied or traced.

**S1. Build the hub from a scene-kit preset (one hub per video, 611; 360 world, 657).**
- Commands (yzrarr `sets-kit/scenekit.py`):
  - `python3 scenekit.py list`
  - `python3 scenekit.py build PRESET out.png [W H SPP] [K=V]`
  - `python3 scenekit.py check PRESET still.png`
- Presets: day harbour_day, street_day_snow, day_road, town_street; night night_street, harbour; interior bookshop, printshop, livingroom, interior_counter, garage; storm_road PC/UE5 only.
- Blender 4.2.3 Cycles; warm the phfetch cache with one run before parallel runs.
- `ALIB=1` routes props through the library (alibhook.py, rick_deep). `ALIBONLY=` limits the ids; `ALIBVAR_<id>=rick_recolor_crimson|teal|tan` recolours.
- **NEW CITY:** no preset exists for a new setting. Copy the nearest preset's script and follow `new-analysis-15-rick-sets/SCENE_RECIPE.md` v2:
  5 stations + near/mid/far layers planned; scanned PBR tinted to Rick's palette; game-quality assets; light per time of day + an FX layer; >= 10 props (interior) / >= 7 (exterior); near edge-cut object in 80 % of shots; S0 sheet first.
- **GATES:**
  - `blender -b -P test_X.py -P blockprobe.py -- out.png 64 112 1`: no untextured mesh > ~1 % of frame (`detailpass.run()` fixes most).
  - `stations_*.sh` five stations (aerial, low close, insert, reverse, approach): no void, set edge or float.
  - `scenekit.py check` PASS per station.

**S2. Asset library.**
- API: ajqd7l `asset-lib/api/alib.py`.
  - `alib.place(id, loc, rot[, height, variant])`
  - `alib.place_class('crate', loc, seed)`
  - `alib.list_ids(cls)`
- Default variant `rick_deep`: never lightens, chroma x1.15-1.6, hue pull only on wood/trunk/foliage, clean pass. The studio variant `rick` lost the in-set blind 0/3: do not use it in sets.
- Missing files rebuild themselves: `alib.ensure` = phfetch + `tools/stylise.py` + `params/<id>.json`. On the PC, cache under `D:\AI\asset-lib\`.
- Library: 179 assets (155 ok, 17 near, 7 pending). 148 are Poly Haven CC0, 31 own-built.
- Own-built (`blender -b -P ownbuilt/ownbuilt.py -- BUILT <id>`; blends in `handoff/2026-12-15_alib/`): rick_galleon_v2 (planked, carved stern, seamed sails; genfit 62 = mid/far or cropped), rick_rowboat, letter_bundle + 7 held props with grip_* empties, type_case, post_box, handcart, tent.
- **New-asset calibration:**
  1. Check the seed class on the RAW render.
  2. `tools/lookdev.py`: sun screen-left, white cube lit L95, shade ~L48, JPEG q85.
  3. `calibrate.py ID 0` -> `stylise.py` -> re-render -> `calibrate.py ID 1`.
  4. `build_lib.py` writes the blueprint and sheet.
- **GATES:**
  - Lit L within 8 and C within max(8, 25 %) of the class target (`status: ok`).
  - Judge props IN the set with the final grade, never in the studio only (AZ.5).
  - Recolour only GREY seats/walls.

**S3. rickfinish_post (ON; every built blend, after the motion passes).**
- Command: yzrarr `sets-kit/rickfinish_post.py`: `blender -b X.blend -P rickfinish_post.py -- MODE=day|night|interior SAVE=X.blend`
- MODE by set letter: W harbour and D street = day (or night); G print shop, N living room, B bookshop = interior.
- The interior blend in the chain also sets `PLANKC1=.20,.10,.04 PLANKC2=.15,.075,.03`.
- Adds: painted cloud world layer; warm/cool split, vignette, bloom; light presets (interior fill x.55, bounce x.7, N practicals x2, key cone <= 50 deg, warm exterior lamp pools).
- Off flags `SKY=0 GRADE=0 LIGHTS=0`. Idempotent.
- v10 order (chain_rvk7n.bat lines 137-148): rickfinish D=day, I=interior, N=interior -> harbourlift D -> storyprop D/I/N -> fgdress D/I -> propclear D/I/N.
- **GATE:** `RKFIN post-pass applied` printed per scene; luma inside the band (`scenekit.py check`).

**S4. harbourlift (day blend).**
- Command: `blender -b D.blend -P sets-kit/harbourlift.py -- SAVE=D.blend [SHOTS=]`
- W shots get a camera-side sky fill (HLFILL 450) and mist depth haze (HLMIST .30, 12-112 m).
- Defaults:
  - `HLQUAY=flags`: stone flags (won 16/16 vs hex).
  - `HLSATSETS=WD`.
  - `HLRECOL=D_h1_wall:.70,.20,.14:.75`: terracotta wall (won 4/4).
- **GATE:** `HARBOURLIFT_OK n`; no harbour shot sinks to black.

**S5. storyprop: one lettered near prop per camera.**
- Command: `blender -b X.blend -P sets-kit/storyprop.py -- MODE=.. SAVE=X.blend SHOTS=S04,S11`
- Places a crate/barrel/box 1-4.5 m from camera, lower third, letters to the lens, visible only in its own shot.
- Words default to Icelandic. A new city sets `SPTEXT_<shot>=` and `SPKIND_<shot>=`. `SPOFF=` skips a shot.
- ALWAYS limit `SHOTS`: a full run is very slow.
- **GATE:** `STORYPROP_OK n`; read every SKIP reason; 2x zoom word check per still (nothing cut by a fascia or frame edge, AV.2).

**S6. fgdress: one unlettered, edge-cropped near-band prop per shot.**
- Command: `blender -b X.blend -P sets-kit/fgdress.py -- SAVE=X.blend [SETS=WG|all] [SHOTS=]`
- W bollard + rope, D barrel, G crate + reams (won 4/4); band 0.45-0.80 x actor distance, >= 1.6 m, 5-15 % of frame, clear of heads/hands.
- **GATE:** `FGDRESS_OK n`.

**S7. propclear: practicals never stand between a character and the lens.**
- Command: `blender -b X.blend -P sets-kit/propclear.py -- SAVE=X.blend SHOTS=`. It is slow, so list only shots with lamps or candles.
- **GATE:** `PROPCLEAR_OK`; no unexplained STUCK; clipgate FLOAT clean.

**S8. Optional passes and render settings.**
- OFF: setlook.py (no blind gain, AV.12); shipswap.py (SWLIB default is v1: point at v2). Allowed: softsky.py (650); fx.py FX on ~45 % of shots.
- Render: Cycles `use_animated_seed` OFF, OIDN; static neighbour frames mean abs diff < 0.5 outside FX.

**S9. Year markers, hero sign, poster payoff.**
- 327: narrated years change the in-world marker within 2 f of the word. It stays in frame and the surface is never bare.
  - Probe: every scripted year has an object keyed visible at its word and inside the frame. Else FAIL the pack.
  - Year boards (`*yearboard*`) come from the scene build.
- 656: one hero sign/prop recurs in the hub and changes state at the turn.
- Poster (owner rule; guide row 20; 458 = MVP brand insertion): in-world object inside the payoff shot; the camera's last move lands on it; WHOLE poster with border visible; no "on your wall", no CTA; video ends <= 1.2 s after the last word.
- **GATE:** all 4 poster corners and the border are in frame; the 327 probe is green.

**S10. Stills + blind A/B gate.**
- Stills: `stills7.py FAST=0 PCT=25 SPP=8 SHOT:frame` (5kt6vs).
- Leak probe: no other-shot S##_/HATS70 object visible in a shot. Flat props >= 10 mm above their surface.
- Blind protocol v3 (FINDINGS S208-S217):
  real cast card `CHARPNG=sets-kit/char_postman_hi.png`; PRIMED Opus readers (8-frame Rick realsheet first); one pair per fresh reader, neutral names; ours >= 720x1280 paired at 540x960; sides balanced A/B; knob tests both orders, consistent answers only; v8+ blends (rvk7 ink-ring halo is a tell).
- **PASS:** each set fooled >= 2/3 per balanced round. ~1/3 is reader noise: read the named tells.

## 2. Rick targets

**MEASURED:**
- 0 px set ink on #21-#27. Rick sets show 0/15 artefacts (AG T164).
- Preset bands (lookone at 540x960; luma / sat / colourful):

| Band | Luma | Sat | Colourful | Extra |
|---|---|---|---|---|
| Day | .50±.08 | .39±.12 | 89±30 | |
| Night | .26±.07 | .43±.22 | 41±30 | tex 6.7 |
| Interior | .34±.05 | .555±.12 | 55±20 | |

- 0-255 ranges: interior luma 78-137; night luma 73-92, sat 71-116; day street HSV sat 68-129.
- Tiles calm/mid/rich 39/31/30 %; 11 props/frame; 3 layers in 85 % of frames.
- Prop L/C (265 patches; Codex T106 says treat these as guidance):
  - raw wood 56/34 (hue 72), painted wood 56/40, car paint 58/32, fabric 48/54, foliage 57/40, trunk 55/18, whites L95-99; shade ~0.5 x lit; 2/3 clean; ~0 specular.

**GUIDANCE (with rates):**
- DOF off ~90 % (651).
- Side key ~60 %; haze none 55 / light 40 / strong <10 %; bloom ~half; volumetrics ~1 shot in 4; practicals median 2 (653).
- FX in ~45 % of frames.
- Near-band object 0.20-0.70 x actor distance, 5-15 % (Codex T113). Near layer in 80 % of shots.
- Words on 10-20 % of frames.
- Seats coloured, never grey.
- When unsure, err brighter and higher-chroma (AV.12).

**INFERRED (tuned on blind reads, not measured):**
- Day sky: SKYH .38,.55,.85, SKYZ .05,.18,.62, SKYTOP .5, SUNC 1,.85,.68, HAZE <= .15, SAT 1.15-1.2.
- MODE tables: day EXPOADJ -.2, FINGAIN 1.08,1,.90, GLOWMIX -.3; interior +.3, FINVIG .25; night -.7.
- Story words, own-built designs, rick_deep gains, genfit.

**Blind record:**

| Test | Result | Source |
|---|---|---|
| Asset triad | 9/10 | AZ.1 |
| rick_deep vs raw | 3/3 (studio 0/3) | AZ.6 |
| Living-room near props | 8/8 | AZ.7 |
| Coloured seats | 12/12 | AZ.7 |
| Quay flags | 16/16 | S231 |
| Interior +.3 stop | 8/8 | S232 |
| Streets, v3 protocol | 2/3 | AV.12 |
| Lettered props | 2/3 per set | AV.11 |
| Own-built galleon v1 vs scan | LOST 8/8 | AV.15 |

## 3. Known open faults

1. **Night exteriors get the interior finish.** MODE is per blend, so night exteriors (S20 S21 S24-S26) on the v10 night blend get MODE=interior. Needs a 4th blend or a `SCENES=` split (`handoff/2026-12-16_full/PLAN.md`).
2. **Galleon v2 is untested** against the scanned galleon; the ocean still reads photoreal.
3. **blindpair540.py is not in git** (it lived in ephemeral /home/user). Rebuild it from kit/sbs.py plus the protocol.
4. **fgdress Codex T136 fixes (354678ae) are not reader-tested;** v10 uses 96df6e91. Its docstring says default SETS=W; the code uses WG.
5. **No coded 327 probe in sets-kit.**
6. **Remaining reader tells:** S11 bare road, hazy backdrop; Rick flags darker (HLQC1/2); CoffeeTable_01 near-black; "Unreal" bloom, uniform book spines, glossy car paint.
7. **Rules 658-669 are reserved for sets; none is approved.**
8. **A full rebuild is not reproducible from git** (AT.2). Ship the cast tar and a src snapshot with every package.
9. **storyprop and propclear are slow:** always pass SHOTS.

## 4. Sources
yzrarr sets-kit/ (BUILDER_HANDOFF.md + the scripts named above); ajqd7l asset-lib/ (README, doc_gap_AZ1.md, catalog.json, api/alib.py, tools/); 5kt6vs DEFAULT_BUILD.md, chain_rvk7n.bat, daysky.py; tkrtgf rules 327/330/458/650-657; research/rick-style-spec/ RESUME.md, gap report AV.1-AV.16 + AZ.1-AZ.9, guide row 20, new-analysis-15-rick-sets/ SCENE_RECIPE.md + FINDINGS S208-S251; handoff/2026-12-09_sets, 2026-12-14_alib, 2026-12-14_asset-lib, 2026-12-15_alib, 2026-12-15_fgdress, 2026-12-15_harbourlift; owner rules from memory (no set ink Dec 14; poster with border, never "on your wall").

## Appendix: AI keyframe route (OPTIONAL; owner rejected raw AI clips Dec 16)

- Run after S3-S7: `blender -b X.blend -P sets-kit/keyframes.py -- OUT=kf/ SHOTS= [KFFRAMES=kf_pose.json] KFCLEAN=1`
  (genclean: wires/snow/CS_ planes off, no motion blur; KFPIN pins yearboards; per-shot CHR_ setup).
- `KFLOCK` gives locked key_A/B, masks and a shadowless plate. Moving props go in the character layer.
- **GATE:** `python3 sets-kit/kflockcheck.py LOCKROOT` = 0 flagged pairs before generation; `--vs-plate` on generated frames.
