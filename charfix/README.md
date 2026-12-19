# charfix: track C of the Dec 19 2026 mock run (character turns, faces, new cast)

All character views are FLAT camera-facing cards swapped on single frames (rules 715/716 clarified: the turn is 2D, never a 3D mesh yaw).

## Generators (plain python3 + numpy + opencv + pillow)
| file | fix | makes |
|---|---|---|
| turncards.py | 1, 4, 14 | head views per face key: `@QR/@QL` 3/4, `@PR/@PL` profile, `<kind>_h_back@B.png` back of head (hair mass; bald/hat kinds keep the plain disc like Rick #04 f349) |
| bodyturn.py | 1 | torso drawings `<kind>_btop_y+NNN.png` every 15 deg: outfit slides round the unwrapped body (front + back card), door width 0.62+0.38|cos yaw|, ink at the card's own width |
| facevariants.py | 2 | `<key>+blinkhalf/+blink/+browup/+lookL/+lookR@F.png` micro-variants of every expression (mouths untouched, rule 635) |
| crossarms.py | 6 | `<kind>_armsX.png` folded-arms card (+ turned `_armsX_y+NNN.png`), sits ARMS_DZ 0.012 m in front of the torso card, meta json |
| newchar.py | 14 | new kinds: `monk` (choirman face2 + tonsure ring, brown hooded robe, rope belt), `shopman` (guestM face2 with traced moustache, white shirt, green waistcoat, apron) |
| views.py | 1 | yaw -> view (F <22, Q 22-55, P 55-110, B >110 deg), face suffix, body step, door, far arm; turn grammar A/B/C (Rick 22 events) |

## Blender passes (Blender 4.2; tested headless with the bpy 4.2 module on toy blends in tests/)
Chain order: face/lip passes -> **bl_facealive.py** -> **bl_turnsync.py** -> headseat / facefront / v4ink.
- bl_facealive.py: env FACEVARDIR, GAPMIN 9, GAPMAX 16; HOLD beats in scene['holds'] = {"<ch>": [[f0,f1]]}.
- bl_turnsync.py: env TURNDIR (head views), BODYTURNDIR (torso drawings), TURNPLAN json {ch: {"keys": [[f, yaw]], "kind": "A|B|C"}} or a keyed custom property "yaw" on the character root. Replaces rvk7 turnpass.py.

## Checks (each prints PASS/FAIL, exit code 0/1)
| check | fix | rule |
|---|---|---|
| checks/turnsync.py | 1 | no frame with head view != body view; never 2 torso cards or 2 face drawings at once |
| checks/facealive.py | 2 | longest unchanged-face run outside HOLD beats <= MAXRUN (provisional 24 f from Rick frame logs; Q1 band replaces it) |
| checks/facesanity.py | 5 | per card: 2 eyes / <=2 brows / 1 mouth (profile 1/1/1, back 0), eyes inside glasses lenses; per frame: one face layer and its card passed. Being hardened by GPT Astra job C-A1 (mvp-bridge claude/project-thread-8lsacm work/C-A1) |
| checks/armsx_check.py | 6 | arms on the body, one visible mitten, over/under gap, arms card in front of torso (+ run blcollide.py on the posed blend) |

## Evidence
evidence/*.json (toy before/after), stills in /mnt/project-files/mock-run-2026-12-19/characters/stills/.
