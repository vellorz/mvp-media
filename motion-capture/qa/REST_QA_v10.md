# Rest-shot QA on the v10 cloud copy (capture thread, Dec 16 ~02:40Z)
Blend: motion thread's rvk7n_cloud_rest.blend (day mode, v10 motion passes on the 13 rest shots; NO camera passes, eyeline, headpass, set looks, csoff).
Probes: clipgate.py + framecheck.py + limbread.py + idleprobe.py (5kt6vs a4ef81c0), rickprobe.py (new, this folder). Raw JSON here.

## BLOCKING (clipgate rule 692 / limbread)
| # | shot | frames | who | fault | owner |
|---|---|---|---|---|---|
| 1 | S03 | 147-150 | S03_shopkeeper_h31 | CLIP: hand 11 cm inside a set mesh | motion |
| 2 | S21 | 1385-1444 | O_stamp + O_stampknob | GRIP: stamp moves for 60 f but no hand holds it (1.0 m from nearest hand); CLIP into set mesh 1436-1437 | motion (prop/ACTS) |
| 3 | S24 | 1537-1544 | H_jdrop_0_pages | GRIP: pages move unheld (1.5 m off); CLIP at 1537 | motion (book-wave props) |
| 4 | S20 | 1311-1318 | W_barw0, W_barw1 | GRIP: moving props not in a hand | motion |
| 5 | S15 | 955 / 958 | S15_girl both hands, S15_kid h31 | JUMP: single-frame hand glitch | motion |
| 6 | S15, S17, S02, S26 | shot | S15_girl .35, S15_kid .22, S17_boy .40, S17_girl .39, S17_c2 .11, S02_girl .15, S26_kid .10 HW | BOB: head bob above the .10 HW cap on STANDING characters (none of them walk, root still) | motion |
| 7 | S17 | 1121-1124, 1151-1157 | S17_fisherman / boy / girl readbook hand cards | PROPHID: held book 33-56 % hidden (fisherman's hat3r covers his) | motion/faces |
| 8 | S27 | 1666-1696 | S27_fisherman_h3-1 readbook | PROPHID: book 33 % hidden for 30 f (behind M_shopwin_fh-1_ink window ink) | motion/sets |
| 9 | S02, S15, S26 | first frame | two-shot pair | FRAME_PAIR: midpoint .65 / .38 / .67 W (Rick .42-.54) | camera (camera passes not in this copy: re-check after them) |
| 10 | 12 of 13 shots | all | CS_<char>_shadow planes | SHADOWCARD x301: csoff.py not run on this copy. BLOCKING if chain_rvk7r doesn't run csoff on the rest shots | sets / lead |

## UN-RICK MOTION (rickprobe; Rick: limb snaps 2-6 f, holds 5-15+ f, no slow drift)
v10 is close to Rick overall: median move 3-5 f, longest holds 9-15 f per character (pre-v10 base had 32 flags, v10 has 18). Remaining:
- LONG MOVES (one gesture eased over > 8 f): S03 bookseller 135-163 (29 f) + 171-183, S03 shopkeeper 143-162 + 166-183 (S03 is the worst shot: both characters moving 61-68 % of the time), S21 customs 1393-1413 (21 f), S17 c2 1109-1127 and fisherman 1108-1125 (18-19 f), S27 fisherman 1671-1683, S15 girl/kid 951-963, S16 bookseller 1033-1042. Fix: snaphold on these spans (split into 3-5 f snaps between holds).
- DRIFT (slow continuous float > 10 f): S15 teen 972-981, S19 bookseller 1233-1243, S23 printer 1472-1491, S24 kid 1532-1552. Fix: idlefloor/HOLDSWAY off or hold dead still there.
- No walkers in the rest shots on this copy (all roots still), so walk cadence/bob doesn't apply. If S24-S26 crowd should walk, walkrig didn't fire.
