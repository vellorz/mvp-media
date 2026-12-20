# mockrun-assembly (track B, mock run 2026-12-19, Lisbon custard tart)
Builds the shot .blends from: sets (S occupu mockrun-sets/, S2 27tbj3 mockrun-interiors/), cast cards (C 8lsacm charfix/),
motion chain (M 8no9kp mockrun/motion/), camera (K nomqq7 camfollow/), light (S lightonchar_pass), per
lead/plan/shotplan.json + lead/vo/take1_final.words.json (L rnzi6r). Builds run on the PC (CPU only; GPU = track R).
PC work dir: D:\AI\MVP-render\mockrun\assembly. Hand-off to R: render/QUEUE.md line per blend.

## Per-blend chain (order is binding; each step names its owner)
| # | step | owner | notes |
|---|---|---|---|
| 1 | build: scene builder (lib + rickpack), shot cameras cam_SXX, timeline markers, res 1440x2560 30 fps, sets appended per loc | B | shotspec.json (Astra job) drives cast/actions/turn keys |
| 2 | walk + arms: walkrig, walkarms, heldprop (rvk7) | M | |
| 3 | walkphase_fix.py, bodyfix.py (per-character seeded profiles, contact hands world-locked) | M | before snaphold |
| 4 | face/lip passes, bl_facealive, bl_turnsync (ONE yaw per frame), headseat/facefront/v4ink | C | TURNPLAN json from shotspec |
| 5 | camfollow.apply_plan(camera_plan.json, subjects filled) | K | keys on delta transforms + lens; S25 poster pull is B's (nochain 40-100 %) |
| 6 | lightlink.apply(cast_card_objects, shadow_twin_objects) (mockrun-sets/lightlink.py), then lightonchar_pass.py (rule 723, LOC_SHADE=0.45) LAST before render | S | idempotent; re-run after any fix |
| 7 | nofs, csoff; grips re-keyed LAST (BUILD_ORDER I.3); headpass HP_MODE=fit | M/B | |
| 8 | gates (all must PASS before R): clipgate, faceclear, blcollide --contacts + handprop, walkphase, bodymotion, turnsync, facealive, facesanity, camfollow_check, lightonchar_check | all | failing shot is not queued |

## Sets (track S note 22:49Z)
Code on occupu mockrun-sets/: `blender -b -P street.py -- RIVER out.blend` (variants RIVER, QUEUE_DAY, QUEUE_DUSK, NOW); gate.py (GATE) ~90 min; blends later under mockrun-sets/blends/.
APPEND collections SET_STREET, LIGHTS, FX, MARKS (+ FX_SRC hidden sources). Street along +X, facades y=2.6 facing -Y, shop door x=0
(shop_doorL/R carry 'door_hinge_x'), MARK_walk_start (-8,1), MARK_walk_end (-0.9,1), MARK_shopdoor, MARK_queue_0..11; suggested cams CAM_truck_*.
Each key light has a hidden _CHR twin (light linking via lightlink.apply).

## Cast (track C note 22:59Z)
8lsacm@0124b8ac charfix/kit_lisbon/face2cards (monk_*, shopman_*; +blink/+browup/+look; @QR/@QL/@PR/@PL/@B) and kit_lisbon/bodycards
(btop/btopback/body, _btop_y+NNN, _armsX.png crossed arms 0.012 m in front of torso, rest arms hidden). Env: FACEVARDIR=TURNDIR=face2cards,
BODYTURNDIR=bodycards, TURNPLAN json or root 'yaw'. Then checks/turnsync.py + checks/facealive.py. Boy + soldier kits next.
Street: occupu@79fba46 mockrun-sets/blends/street_RIVER.blend (+QUEUE_DAY, QUEUE_DUSK, NOW).

## Motion-test blend S05-S07 (checkpoint 4), Dec 20 21:45Z
- `blends/mt_S05-S07_chain.blend` = build + full motion chain (track M 6975894 walkrig/walkarms/snapsoften ARMEND, C bl_facealive/bl_turnsync, K camfollow 8a0544c, lightlink). All images packed, compressed. 1440x2560, f401-583, Cycles. Rule 723 light pass (lightonchar_pass) NOT yet applied: track S runs it.
- `blends/mt_S05-S07_build.blend` = pre-chain build (for track M to re-run its chain). turnplan/contacts json beside it.
- Gates: `gates_S05-S07/` 22/22 PASS (motionprobe, blcollide, walkphase, bodymotion, handprop, contactevents, shouldergap, turnsync, facealive, headgap, camfollow_check).
- Fixes this round: S07 camera window moved to the real door opening (f536-556, push 12 %); knock hits the door face (was 1.4 m in air); reach starts on the last steps; shopman starts inside and steps out as the door opens; body joins each knock; idle weight shifts; walkrig bob clamped (M).
- Stills: `stills_S05-S07/strip_v2.jpg` (f430, 486, 505, 531, 541, 546, 570; 25 % cloud Cycles 16 spp).
- Open: faces still on 8lsacm@e4eb71fd (ears on 3/4); rebuild when C pushes the ear-free kit. Wide walk framing keeps the monk small (~15 % frame height) per K's plan.

## v2 (Dec 20 22:12Z) - replaces v1 (v1 had the extra-limbs fault)
- limbcount fix right after copy + final gate (0 bad of 227 character-frames); assembly no longer un-hides _body / _arm±1_arm cards.
- J2 base framing: monk 0.18 -> 0.22 of frame height, K 618de0e walk push 45 % (lands ~0.35 at the door, Rick median 0.34).
- knockfix.py after camfollow: knock hand solved per frame in world space (root LOCKED_TRACKs the camera).
- Door panels + knocker on the right leaf swing with it; shop man at door.x+0.38, steps out to 0.32 m in front of the wall.
- S07 point subject = S07_twoshot empty (monk -> doorway midpoint), window f536-580, push 12 %.
- M d57d3cd chain: probe4 + blcollide1 after snapsoften, ARMEND=contacts_bl1.
- Scene samples 16 + denoise (rvk7 standard). NOTE: chain already runs lightlink + lightonchar_pass (S v4 defaults); S may re-run its own.
- Gates 22/22 PASS + limbcount OK. Pending: legstretch (M 02cd379) and C's ear-free cards -> v3.
