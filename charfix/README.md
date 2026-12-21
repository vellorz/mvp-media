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
| monkhair.py | 14 | monk tonsure v3 (owner Dec 21 04:21Z): paints the ring on the bald monk cards of every view, bangs at cy-0.66R, side locks outside the brows (3/4 near side further out), and lowers any brow or mark (sweat drop) that would come within 0.062 head widths of the hair (Rick: bare forehead gap under an inked hair/hat edge; a fringe at brow level comes with no brows) |
| talkmouths.py | talk | talking-face cards (owner Dec 21 07:10Z): `<kind>_h_<key>+t<M>@F.png`, M = D/L/O/T/P/C (open, wide, o, teeth, pursed, closed). Keeps the key's eyes/brows/moustache, swaps only the mouth with the kit talk_* mouth (Rick rule 575: per-expression talk mouths). `--browup` also writes `<key>+browup+t<M>`. Q/P views via turncards. |
| lipplan.py | talk | finds each quoted line in the VO words json and plans the flap: opens 2 f after the first word, new shape every 3-6 f (~6 changes/s, Q16 frame study of Rick #22/#35) from D/L/O/T/P (never A-B-A-B), D + brow lift on stressed words, a stressed last word held as one shape, shut between phrases and 4 f at the end. `python3 lipplan.py WORDS.json SPEC.json OUT.json --offset F` (SPEC `-` lists candidate quotes) |
| bl_lipflap.py | talk | Blender pass (run BEFORE facealive and turnsync): env QUOTES, TALKDIR, SHOTS; swaps the speaker's visible face for the `+t` twin per plan frame. Writes scene['lipflap']. |
| checks/lipflap.py | talk | gate: in each quoted window the speaker's mouth flaps (coverage >= 70 %, 4.5-7.5 changes/s, median run 3-6 f, max 10 f except the held last word, >= 4 shapes per second-long line, no ping-pong) and never outside a quote. Rick numbers pass, shut/slow/ping-pong fail (tests/test_lipflap.py). |
| browfix.py | 14 | brows never touch hair on library heads, every view: isolates the brows against the same head turned without a face, restores hair/ink/skin exactly; brows move down together if there is room, else all come off (Rick: a fringe at the brow line has no brows). Also removes the stray profile line and white ghost eyes/teeth. `python3 browfix.py LIB TURNED OUT kinds`; `--check` = exact gate |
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
| checks/browhair.py | 5, 14 | brows never touch the hair: bare gap brow ink -> inked hair mass >= 0.05 HW (colour flushes without an ink edge are not hair). Old monk v2 FAIL, monk v3 PASS. Library casts: 1,565 turned cards of 10 kinds FAIL (fringe/bob women, glasses arms) - open |
| checks/armsx_check.py | 6 | arms on the body, one visible mitten, over/under gap, arms card in front of torso (+ run blcollide.py on the posed blend) |

## Evidence
evidence/*.json (toy before/after), stills in /mnt/project-files/mock-run-2026-12-19/characters/stills/.

## Owner fixes Dec 19 23:05-23:07 (v2 of track C)
- **No noses** anywhere: turncards.py no longer draws a nose on 3/4 or profile views. `checks/nosecheck.py FACEDIR` FAILs any 3/4/profile card with a skin bump on the facing side or an extra ink loop in the nose zone (old cards: FAIL 1976 of 2472; new: PASS monk/shopman 4944, soldier/boyL 4944, all 19 library kinds 6988).
- **Heads seated**: `seat.py` = one rule for every view and turn step (disc bottom 0.078 head widths into the torso top, = production headseat.py target). `checks/headgap.py` (blend mode, any toy/kit blend; or `--sheet`) FAILs a gap > +0.02 HW. Old toy blends FAIL (+0.048 HW every frame, the float the owner saw); tests/mk_toy.py now seats by seat.py (TOY_FLOAT=1 rebuilds the old float).
- **Crossed arms v3**: solid ink only: upper arms ON the outline, forearms a filled bow-tie (no knock-out gap), both mittens grip the opposite upper arm; turned cards drawn on each turned torso card. armsx_check v3 FAILs non-ink pixels inside the arms, small holes showing clothes, clothes strips between arm and outline, mitten count != 2. v2 cards FAIL 36/36, v3 PASS 36/36.
- **Turnarounds**: `turnaround.py OUT FACEDIRS BODYDIRS all` = every character at 0..180 deg in 15 deg steps + -45/-90, from the same 2D cards the shots use, heads seated, far arm behind past 30 deg. Sheets: /mnt/project-files/mock-run-2026-12-19/characters/turnarounds/ (23 characters, headgap PASS 345 tiles).
- New kits: `kit_cast2/` soldier (postman face2 head + Rick police build tunic, red collar, white cross-belts, INFERRED 1830s; 3D hat = hats_caps.kepi at build) and boyL (kidS head, cap re-dyed brown, cream shirt, braces, short trousers band, INFERRED).
- `views19/`: no-nose @QR/@QL/@PR/@PL + back@B head views and btop_y torso turns for all 19 library kinds.

## Dec 21 fixes found by browhair
- turncards.split_flush: a face-wide colour flush (rage, rage_red) is taken off before the turn and laid back as a tint (it was cut into a box on 3/4/profile and fired the glasses arm line). Applied to monk/shopman/soldier/boyL; library glasses kinds still need work (ghost lenses in the field), so views19 rage cards are unchanged.
- facevariants.parts: round ring eyes (surprise, stunned, dazed...) are no longer split as "brow touching eye", so +browup no longer cuts the ring (24 keys rebuilt on monk/shopman/soldier).
- Dec 21 talk cards: kit_lisbon monk + shopman `<key>[+browup]+t<M>` for 14 keys each (monk neutral, eager, smile, happy, proud, innocent, determined, worried, sad, side_eye, content, grin, surprise, deadpan; shopman neutral, deadpan, smug, skeptical, annoyed, stern, side_eye, frown, laugh, grin, angry, smug_grin, rage, surprise) in F/QR/QL/PR/PL; browhair 1,200 PASS after browfix on monk surprise+tD profiles. talkA-D aliases for M's talk.py.
- turncards.split_flush, even wash (boyL rage): when one flat colour covers the bare face, the clean card is the back disc plus the inked features only, and the turned face takes a flat wash; the neutral's hair mask is cut to hair-coloured pixels and whites stay white only when ink encloses them. Removes the light streaks on boyL rage/rage_red 3/4 and profile; soldier/shopman rage rebuilt the same way.
- checks/browhair.brows: a brow candidate must have skin under it and lie mostly outside the hair (hair strand lines and fringe edges were counted as brows), and a face-wide wash that fills the skin under the brows is not hair.
- Dec 21 browfix v2 on all 19 library kinds: views19 Q/P cards + 283 fixed @F cards (views19 now overrides those F cards too) and kit_draft. Exact gate PASS except grandma rage/rage_red. Do NOT use rage/rage_red on library kinds: the wash is boxed on 3/4 and profile.

## Dec 21 evening: turns that hold up (draft faults Q8, Q28, Q39)
| file | what |
|---|---|
| wrapcostume.py | one costume drawn as a map over (angle, height), read by every turn card: baker, sailor, organbuilder, shopman, monk. Use it for any costume with details that must reach the side or back |
| checks/costumewrap.py | gate for torso turns: BLANK (a view with no costume) and JUMP (belt appears, jacket changes colour between two views) |
| costumepop.py | belt yes/no is now decided once on the front card, the buckle moves with the turn |
| turncards.py | profile: front_clear takes hair off the facing side below the fringe (assets/bald_head.png); eyes move whole; 3/4: ring eyes and glasses keep their shape; drop_slivers removes scratches beside hair; VIEWS='Q'/'P' redoes one view |
| monkhair.py v4 | hair follows the real head outline (was a smooth ellipse inside a lumpy outline = double edge) |
| edgefill.py | same gap on the library heads: hair is filled up to the outline |
| checks/headedge.py | gate for a doubled head outline |
| kit_draft.py | draft cast from library heads and bodies; always built whole |
| kit_blinks.py | blinks and glances for a kit_draft cast (run after kit_draft.py) |
| safekeys.py | swaps the few face keys that break on some heads (rage_red, rage with glasses, cheesy_grin, cool_shades) for a clean face of the same mood; run last |
| moustache.py | shop man front cards: standard face marks + one clean moustache, mouth below it (then turncards, browfix). Q79 |
| armycap.py | soldier kit only, LAST step: army cap + short hair on every view (needs the bald cards: git show 2b2d012a) |
| facevariants.CLOSED | faces with shut eyes: no blink (cards are copies, bl_facealive skips them). Q78 |
| `stancecards.py`, `stances.json`, `bl_stance.py` | Standing legs: nine stances drawn from Rick (assets/rick_stances.csv), one per character and mood, swapped into a finished blend after turnsync. Env BODYDIRS. Hip ends and ground row never move. |
| `checks/stancevary.py` | Owner issue 17: nobody rests on a walk frame, no two people in a shot stand alike. `--rick` = proof on Rick, `--all` = whole video. |
| `checks/exitface.py` | Owner issue 3: the face is seen between an action and the walk-out. |
