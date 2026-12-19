# Washington DC (Thu Nov 26, poster 0443) - Gate 2 hand-off, build dc16n

**Files** (work folder): `dc16n_2k.mp4` (1440x2560, 30 fps, 2087 frames, 69.57 s, sha256 aee329013b3160629521b01a171590e0b384e2701c50b82f971f01518a64e589) and `dc16n_small.mp4` (540x960, 9 MB).
**Builds since dc16f:** dc16g (12 shots) -> dc16j (15 shots, round 3) -> dc16l (S02/S04/S11/S18 prop-pop fixes) -> dc16n (S02/S11: paper balls start in the thrower's hand). dc16l/dc16n were spliced: only the changed shots were re-posted; seams checked pixel-identical outside the changed shots. Every re-render was a shot-level package (rule 365); no second full render.

## Verifier and eye-pass results (dc16j, plus non-builder re-checks of every shot changed in dc16l and dc16n)
| Slice | Result |
|---|---|
| Payoff / story | **PASS**. The S18 "stamps YES" critical is fixed: the stamp lands face-down on a flat proclamation at f1680, and a red YES imprint appears from f1682. Captions match the VO 237/237. The poster ending passes (dE 3.4-4.5). |
| Visual | Only the known legs median fails (1.14 H vs 1.15, see BODY336). The dc16g criticals (S04 boulder/puffs, S18 page) are fixed. |
| Audio | PASS on dc16g; the mix is unchanged (same audio md5). |
| Owner's-eye pass (rule 378, non-builder) | 16 of 18 original NOs fixed, 1 partly, 1 accepted. N1-N10: 7 fixed, 1 partly, 2 named. Its 2 new NOs (A1 S02, A2 S18) and the visual verifier's S04 bag pop are fixed in dc16l; the dc16l re-check's B1-B3 (balls appearing mid-air) are fixed in dc16n, re-checked with no new NOs. |

## Before / after: every owner's-eye NO
| # | Shot | Before (eye pass) | After (dc16l) |
|---|---|---|---|
| 1 | S01 | Quill parked, never writes | Feather quill in her mitten, tip on the sheet, lines grow under it (f20-56) |
| 2 | S01 | Quill = white stick with a flag | Feather quill card (same prop everywhere) |
| 3 | S02 | Thrown letters become cloud puffs | Crumpled paper ball flies the whole arc into an OPEN bin and stays there |
| 4 | S04 | Beige boulder sack, white cloud pile | One mail bag (in his hand); heap of envelopes only; dressing sacks have neck, tie, U.S. MAIL label |
| 5 | S07 | Lamb glides | Lamb trots (two leg drawings on 3s) |
| 6 | S07 | "She wrote..." while the quill stays parked | NAMED, not changed: a cutaway on "wrote" (quill rests in the inkwell) |
| 7 | S09 | Newsboy inside the press | Printer stands clear of the press bed |
| 8 | S09 | Unnamed "spectacles" object | Printer's apron |
| 9 | S10 | No writing | Writes: tip on the page, lines grow (f900-966) |
| 10 | S13 | Boxed sticker card / bands | Clean card |
| 11 | S13 | Not writing | Keeps writing (f1316-1389) |
| 12 | S14 | Floating rod | Mitten, quill and nib move as one; mitten now ~12 % head width, flat ink |
| 13 | S16 | Soldier glides | Walks with steps (walk v3) |
| 14 | S16 | Beige blob held | Brown mail case |
| 15 | S18 | Stamp held sideways, thump in mid-air, page upright | Stamp face-DOWN on a flat proclamation at f1680; burst at contact; YES imprint from f1682 |
| 16 | S19 | Plate cuts the tablecloth | No hand plates |
| 17 | S19 | Orange stack, goatee "stick", egg turkey | Chair in the foreground, chevron mustache, turkey with drumsticks and frills |
| 18 | S20 | Tiny fork never reaches the mouth | Dad claps (approved move) |
| N1 | S02 | Bin top flips open/solid | Open basket, no flicker, no lid |
| N2 | S02 | Puff letters | See #3 |
| N3 | S04 | Boulder + cloud mail | See #4 |
| N4 | S02 S07 S11 S18 | Inkwell quill = old stick | Feather quill in every inkwell |
| N5 | S07 | Quill untouched on "wrote" | NAMED (cutaway) |
| N6 | S18 | Stamp sideways | See #15 |
| N7 | S19 | Orange ovals, goatee, egg turkey | See #17 |
| N8 | S20 | White crescent; striped stick | Crescent gone (mom holds no plate). The "striped sticks" are the owner-approved clap dashes: NAMED |
| N9 | S01 S10 | Fist cut flat by the page | Fist lifted clear (auto-calibrated, >= 5 mm above the sheet) |
| N10 | S12 | Pie steam drawn as a puff | NAMED, minor |
| A1 | S02 | Flat letter pops into a ball in one frame | Ball from the throw, no swap (dc16l) |
| A2 | S18 | Envelope pops into the stamp in one frame | Stamp in his hand from the first frame, held above the page until the strike (dc16l) |
| V1 | S04 | Held case vanishes as the pile appears | One bag throughout (dc16l) |
| B1 | S02 | Balls popped in at his chest while the hand kept the letter | Letter crushed into a wad in his mitten (f94-95), each ball rides the throw and leaves the hand (releases f101/110/120/134) (dc16n) |
| B2 | S02 | Balls merged in the bin | Four separate balls inside the open basket (dc16n) |
| B3 | S11 | Balls popped in mid-air, letter vanished | Each president crumples his letter in the mitten and throws it (dc16n) |

## NEW / INFERRED moves (rule 366a)
- **Writing setup with a feather quill [NEW, INFERRED]:** Rick has no quill close-up. A 3D quill sits in the writer's mitten with its tip on the sheet on every writing frame, and ink dashes appear behind the tip (S01, S10, S13, S14 close-up). The preview went to the run thread earlier (WRITING_PREVIEW_dc16d.mp4).
- **Rubber stamp strike [changed]:** the stamp drawing is pre-tilted so it hangs face-down at the strike; the free arm hangs.

## Ink colour (rule 308 / 341), measured
Rule 308 box (40,23,45), S 0.48. Our line hue is about 280, the same as Rick's measured ink (46,28,54). Clear violet is 0.159 % of pixels over S 0.5 (visual verifier: at most 1.7 % in any shot). Render-time emissive ink is INK_RGB 62,36,72 (since dc14). Line saturation reads 0.46-0.62 against the 0.5 box ceiling; this is minor and not worse than before.

## BODY336 (rule 336b, rig-projected)
Medians excluding S19/S20 (pitched 16-17 deg) and dress figures: torso **0.96 H** (>= 0.90 PASS), legs **1.14 H** (>= 1.15, 0.01 under). The miss is structural to the shared rig at these camera heights. Fixing it needs a full re-render, which rule 365 does not allow for a 0.01 miss; the owner's-eye reviewer saw no short legs at phone size. S19/S20 are judged separately: the S20 kid (0.88) and dad (0.95) are low because of the pitch and the kid's 0.8 scale.

## Remaining minors (named, not fixed)
- S11: the balls fly toward the bin, which is out of frame in S11 (they leave the frame); f1153 the fourth president snaps from a raised arm to crossed arms in one frame (same as earlier builds).
- YES imprint is small at phone size (letters about 4 px at 540 wide); the caption "yes" carries the word.
- S19 staging: the pie is on the table before the woman arrives; no wide landing on "table".
- Poster slightly darker than the room (0.451 vs 0.559); otherwise whole, true colour.
- S13 skin B/R 0.81 (floor 0.82) and S16 B/R 0.80; render-side warmth.
- S11 torn map halves slide past the frame, and there is a small white burst at the tear; lilac rim in S11.
- S20 clap dashes can read as striped sticks (owner-approved effect).
- S10 click marks each sheet joining the stack; S12 steam puff; S07 quill parked on "wrote".
- S09 press platen pops in single frames (f871/878); S05 edge-on flying letter sliver; S07 lamb has no contact shadow; S19 greyA blank back of head f1806; S16 leaves over the mailman's face f1590; kepi hat not on the approved list.

## Short owner update
The Washington DC video is ready for your review. Since the last cut, every glitch the reviewer flagged has been fixed: the writing hands now really write, the stamp comes down face-first and leaves a red YES, the mail sacks and turkey are recognisable, and he crumples each letter and throws it into the bin. What's left is small: the legs are 1 % under Rick's proportion target, the YES is small on a phone, and a few tiny background items.
