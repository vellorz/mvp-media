# CAST GATE: Fri Nov 27, Nuremberg Christkindlesmarkt (rules 326a, 329, 330, 333-336)
Date: 2026-11-24, 06:35Z. Builder thread "Build Nuremberg Friday video". Status: **submitted for the run lead's / coordinator's check. No render, pack or owner preview until it passes.**

## Files
- `CAST_GATE_sheet_2026-11-24.jpg`:
  - Top: six Rick reference frames (research/rick-style-spec/frames, video#frame 10#0409, 10#0587, 10#0757, 14#0219, 14#0695, 14#0857).
  - Middle: all 13 characters WHOLE, built by `lib.char()` exactly as in the scene. Each has a body card, both arm cards on their shoulder pivots and the face disc. The renders come from `castcheck_nb.py` at the same scale.
  - Bottom: a heads grid for every character with the L2 turn, front, R2 turn and R1 turn, labelled with its hair, facial hair and hat IDs.
- `CAST_GATE_inscene_2026-11-24.jpg`: 14 low-res Cycles stills from the built scene, covering every set and every featured character.
- `CASTCHECK_gate1_nb1.txt`: the missing-limb and proportion check (rule 329). **RESULT PASS, 13 of 13.**
- `REFERENCE_SHEETS/2026-11-24_nuremberg_crown3d.jpg`: the one NEW library item, beside Rick video 17 at 1.5 s, 24 s and 25 s.
- `REFERENCE_SHEETS/2026-11-24_nuremberg_sets.jpg`: our sets beside four Rick frames, with a PASS/FAIL list (rule 330).
- `verify/CONTACTCHECK_nb1.txt` (rules 372/376): **PASS**. No floating set piece, no character inside furniture.

## Checks (H = head width 0.43 m)
| Check | Target | Measured | Result |
|---|---|---|---|
| Two arms with mitten hands | 2 per character | 2 per character, mirrored `_L` textures, mitten in every arm and prop card | PASS |
| Two legs, feet | 2 noodle legs, stub feet | 2 filled tubes, foot ovals; skirted characters are measured on the skeleton under the skirt | PASS |
| Torso | 0.85-1.2 H | 0.97-1.06 H | PASS |
| Legs | 1.1-1.3 H | 1.23 H | PASS |
| Total height | 2.9-3.35 H | 3.21-3.29 H | PASS |
| Shoulder joins | pivot on the side outline | all 26 on the outline | PASS |
| Long garments (Rick 10#0587, 10#0757) | 1670s girls and the Christkind reach the ankles | new ankle skirt on `bodice` (with apron) and `goldrobe` (with stars); neck-to-hem 1.97 H, inside rule 336's 1.6-2.2 | PASS (changed at this gate) |
| Hair, women (326a) | M1-M3 only | archivist M1 bob, partyB M2 ponytail, giver1678 + townB M3 top bun, recip1678 + Christkind curly (approved hairdo list 333c) | PASS |
| Men (326a) | D1-D3 | partyA D2 pencil mustache, partyC D3 stubble, townC D1 clean-shaven (topknot) | PASS |
| Facial hair (333b/c) | approved list only | walrus (photog), chevron (townA, vend1678), droop (vendor), pencil (partyA) | PASS |
| Hats (333c) | approved list only | flatcap3d (photog), beanie3d (townA), bowler3d (vendor); **crown3d NEW** (Christkind, sheet above) | PASS, plus 1 NEW for approval |
| Banned (326a) | no big beard, bushy mustache, long dark hair slab, sideburns, afro | none | PASS |
| Turned heads (353a) | turns in every shot over 2 s | 7 levels per face (L3..R3) generated for all 52 library faces; scenes use turn() and @L/@R faces; 14+ distinct faces in the video, 4+ per featured character | PASS |

## Changes made at this gate (compared with the Rick reference frames)
1. **The 1678 girls and the Christkind get ankle-length skirts.** Rick's long garments reach the ankles (10#0587, 10#0757). The ported dc `dress` skirt is now in `cast.py` for `bodice` (with a white apron) and `goldrobe` (with gold stars). In the combo split cards the skirt stays with the torso, so a lean never cuts it. [INFERRED from 2 reference frames]
2. Framing pass on the preview stills. Every featured head is now inside the 9:16 frame at 19-31 % of the frame width on its key frames. Group shots are staggered in depth, and the S17 camera cranes up to the Christkind (her head was 6 % before).

## Known differences from Rick (honest list)
- Our faces are peach for the whole cast; Rick mixes white and peach heads.
- The church front is plainer than Rick's castles. [INFERRED]
- The round-8 reworked moves and walks v3 live on another rig (d5lr4u), so this video uses none of them. See FINDINGS F2.

## After a pass
I prune and pack as `render-test/nb1` and push it to `claude/project-thread-7rv8u4`. The PC render goes in the queue after the DC fix render, coordinated through "Build Detroit Thanksgiving video". After that come post, the probes, the verifiers, the owner's-eye pass and FINDINGS.
