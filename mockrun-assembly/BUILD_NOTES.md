# BUILD_NOTES: mt_S05-S07 (track B), status 2026-12-19 23:30Z
Status: NOT BUILT on the PC. Stopped on coordinator order 23:24Z (PC RAM needed for track R renders); build moves to the cloud.
Astra shotspec done (astra/shotspec.py, 5/5 tests, shotspec.json at plan timing; re-run with --words take2_final.words.json).

## Approach (for the cloud build)
1. Timing: never hard-code frames. Read astra/shotspec.json; per shot use f0/f1, beats[].f, turnplan, walks, props[].contact,
   camera[] (all absolute frames from shotspec, so a re-time = re-run shotspec + rebuild).
2. Scene: lib.init(end=f1_S07); 1440x2560, 30 fps. Shot cameras cam_S05/cam_S06/cam_S07 (lib.cam), timeline markers S05/S06/S07 bound to them.
3. Sets: APPEND (not link) from mockrun-sets/blends: gate_GATE.blend (occupu@15b0f1b) collections SET_GATE, LIGHTS, FX, FX_SRC(hidden), MARKS
   for S05; street_RIVER.blend (occupu@79fba46) SET_STREET, LIGHTS, FX, FX_SRC, MARKS for S06/S07. Both sets share world origin, so
   parent each set's top objects to an empty (SETROOT_GATE / SETROOT_RIVER), offset GATE by +100 m in Y, and key collection
   hide_render/hide_viewport per shot range. Rename the second LIGHTS/FX/MARKS on append (Blender adds .001): keep GT_sun/_CHR names.
   RIVER: monk walk MARK_walk_start (-8,1) -> MARK_walk_end (-0.9,1); door leaves shop_doorL/R, hinge x in prop 'door_hinge_x'.
   GATE: KEY_big on bench (3.0,1.85,0.52), MARK_lock keyhole, GATE_leafL/R open by rotation_euler.z = open_sign*angle.
4. Cast with lib.char (rvk6/src/lib.py): needs (a) CASTJSON env pointing at a cast.json with entries `monk` and `shopman`
   (charfix/newchar.py defines them: monk = choirman face2 + tonsure, brown hooded robe, rope belt; shopman = guestM face2 +
   moustache, white shirt, green waistcoat, apron; copy priest/guestM entries as the template: body, skin, faces, library,
   mouth_side, turn); (b) lib.TX re-pointed (module global, set after import: `lib.TX='<texdir>/'`) at ONE flat dir holding
   charfix/kit_lisbon/face2cards/* + kit_lisbon/bodycards/* + shadow.png. Card names lib loads: `<kind>_body`, `<kind>_bodyw1/w2`
   (walkers), `<kind>_h_<facekey>`, `<kind>_<armkey>` and `<kind>_<armkey>_L` (mirrored, never negative scale), `shadow`.
   Calls: ch=lib.char('monk_1','monk','S06',loc,(f0,f1),face0='neutral',walker=True,camname='cam_S06'); lib.walk(ch,f0,f1,p0,p1);
   lib.faces(ch,[(f,'key'),...]); lib.gesture/combo for beats; lib.finish(ch).
   Rig names per instance <inst>: root empty `<inst>` (LOCKED_TRACK to the shot camera), body cards `<inst>_body[w1|w2]`,
   head pivot `<inst>_hp`, neck `<inst>_head`, face cards `<inst>_d_<facekey>`, arm pivots `<inst>_ap-1/_ap1`, arm cards
   `<inst>_arm<sx>_<key>`, shadow `<inst>_shadow`; lean rig `<inst>_lean`, hand cards `<inst>_h3L/R` from the later lib layers
   (lines ~943/1218 redefine char()). Collections CHR_<shot>.
   One instance per shot (S05 monk_1 close, S06 monk_1 walker, S07 monk_1 + shopman_1), each billboarded to its own camera.
5. Turns: write shotspec turnplan to TURNPLAN json; run charfix bl_facealive (FACEVARDIR=kit_lisbon/face2cards) then bl_turnsync
   (TURNDIR=face2cards, BODYTURNDIR=bodycards). S06: hold front through first 30 %, then profile right (keys 438->461, 0->90).
6. Camera: fill camera_plan.json "subjects" (monk -> monk_1 root, shop_door -> shop_doorL), camfollow.apply_plan(plan) after
   cameras + resolution exist; S06 hold through the turn then pan-follow with 10 % push; camfollow_check.py must PASS.
7. Then the README chain (M walk/arms, lightlink.apply + lightonchar_pass last, nofs/csoff, gates).

## Placeholders / known issues
- shotspec S07 beat "opens" is assigned to monk_1; it should be the door (shopman_1 opens from inside). Fix in shotspec verb map.
- shotspec rick_ref/rick_class null for S06 (the plan has none).
- extras x2 in S06: kind "extra" doesn't exist; use existing rvk7 kinds (fishwife, sailor) as placeholders.
- Props paper (S05) and spoon (S07): no asset blends on the PC; use the builder's procedural props (regen_prop/heldprop) with
  the hand-contact intervals from shotspec props[].contact.

## Owner motion note (22:39Z, Celyxi + Rick "ancient jar") folded in as build requirements for this test
Hands stay locked on props during contact intervals (no passing through); a prop close-up insert on each contact beat (S05 paper,
S07 knuckles); faces change every 9-16 f outside holds (bl_facealive); a "point + go" style beat = point gesture keyed on the word.
Small/child characters: same rig, kid body scale (BSY kid 0.82). Research of the Celyxi videos is not done yet (no time on the PC).
