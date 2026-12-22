# J1 v5 = FINAL version (Dec 22, owner notes of 19:13Z)
Same recipe as v4 below, `run_v4.sh BASE OUT` (about 6 minutes, trees included), with four new steps: K's finalcam (v4_inputs/camfollow, S04 + S05, once, before the acting), sleeves_j1.py (shared sleeves.py, copy in v4_inputs, plus the slip over the spoon hand), leafhide, bodyshade.py LAST before the trees (coat shade side; sleeves follow the coat's lamp point, else they go dark in the sun).
As built: S01 door ring lies flat on the leaf at every angle; grit trickles from the arch onto the right soldier's cap f61-71, he shuts his eyes and shakes it off f71-76. S02 loose sleeve slips over the spoon hand f173-183, shaken back f184-190; hammer handle no longer runs into the coat. S03 patch on the sleeve elbow; the sleeve slides down in the yawn and is his pillow on "bed" (instead of hugging: the far arm is hidden in that view). S04 spoon hand stays inside the picture; flour jumps out of his hair at the taps f392, f398. S05 flour thumbprint and custard stain on the recipe.
Checks on the final file (kbeb2u 20ce20db): HEADJOIN, ARMLAYER, HIPOVER, FACEDIR, PLANNEEDS, CURBFEET OK. PROPCLIP: 7 lines, all meant, named in clip_ok.py. Lines left, looked at in the picture: ARMJUMP 33 (hammer blows f219-249, quick arm moves in the yawn, tug and head taps); HANDRULES gripzone + GRIPCHECK f184-194 (the key is thrown from hand to hand); HANDHID (hammer hand close to the coat); FOOTLEVEL f246-258 (one foot up on the step); ARMSWING/WALKBOUNCE (pushing steps and the short stroll f155-214); SELFMOVE (spoon tucked in the belt); SLEEVES OFF/SNAP f174-183 = the sleeve slip itself.
lightonchar body: f310 pass; f195, f416, f435 still fail, the coat is mostly covered by sleeves, spoon or paper there.
Not run on this file: setmatch, viewcheck.
**The file that gets rendered is Q's: mvp-bridge e454ad56 final_q/S01-S05_final_q.blend** (J1_out @b2780500 + leg fixes). J1_out here is the same plus leg tops 3.5 cm higher (UP in hipsocket.py).
S20: the recipe that goes into the box is this one, with thumbprint (top left) and stain (bottom right).

# J1 v4 (Dec 22, owner notes of 02:31Z)
All acting is posed by hand on the finished v3 blend. `run_v4.sh BASE OUT` builds it in about 2 minutes: camera (j1cam, travel_k, K's k_j1cam), act_soldiers.py (doors, key, iron ring, second monastery f215-260), act_monk.py (f97-467), bubbles, shadowfix, foliage last. `FOL=""` leaves the trees out: same acting, previews much faster.
Inputs: v4_inputs/base.blend (BASE), v4_inputs/fc (FC), v4_inputs/sf (SF); KIT = merged cast kit from 8lsacm.
Don't run limbfix/armpose on it. Names: legs `_actleg/_actfoot`, spoon `spoon_act`, key `KEY2`, paper `recipe_act`, ring `J1_gate_ring`. Contacts: J1.contacts.json. Sound frames: sounds_v4.json.
Checks (Dec 22): facedir OK, headseat PASS, coplanar PASS, linkfix PASS, propground OK, wholebody OK; armlayer 6 single frames in quick turns; armjump lists quick swings M judged fine; attachcheck gave no result line. seamcheck PASS f30, f230, f390. lightonchar (one frame each, 360 px, tree-free blend): PASS f60, f130, f385; faces pass everywhere; FAIL body shade too weak f195 (monk .78, left soldier 1.0, his floor shadow angle off), f310 (.86), f435 (1.0). propbirth (B): only the letter at the collar, meant. Not run: setmatch, viewcheck.

# J1: gate shots S01-S05 (f0-466), one camera journey on cam_S01
- `J1_out.blend` packed, ready to render. cam_S02..S05 and CHR_/SHC_S02..S05 are aliases of the S01 ones for the per-shot PC driver.
- `J1.contacts.json` contacts (gate push f18-40, key f63-101, spoon taps f374 + f380, belly pat, recipe). Gate slam = f46.
- `GATES.txt` results of `gates_j1.sh` on this blend. Known faults: G rows in the shared DRAFT_CHECK_REPORT.md.
- Version 2 (Dec 21 23:27Z): rebuild with `run_v2.sh` (~20 min) on gate set occupu@d2a1abd7, cards 8lsacm@968add7a, motion 8no9kp. Kit = kit_lisbon + kit_cast2 + kepi_cards.py.
  Last steps on the blend (camera pull-back in S02, monk arm pass) are in run_v2.sh / j1cam.py, but were applied to the finished blend, not proven by a second full run.
- `bubble_pops.json`: thought bubble frames for sound. Views change at f108, f153, f201, f261, f348, f401.
- GATES.txt was run before those last two steps; the checks repeated afterwards are listed at its end.
- Soldier head cards carry a drawn kepi (`kepi_cards.py`). Swapping in new soldier cards removes the hats unless that script runs on them first.

## v8 (Dec 22, 22:05Z), after the verifier's round 1 (render/final/VERIFIER.md)
The file on this branch replaces e454ad56 (withdrawn). Changed against v5:
- Cut: the sleeve that slipped over the spoon hand, flour puffs at the taps, the thrown key (the soldier dangles it), the thumbprint on the recipe.
- Held props sit at `Y_FRONT` (-.148), in front of both sleeves; only the hand CARD comes forward (`DY` in act_monk.py). Moving the hand empty instead pulls the cuff forward through the paper.
- Recipe opens sideways, then downwards (f428-434) and shuts the other way round (f451-457).
- Door ring falls f62-73 (in the picture), rocks on its edge, wobbles before it tips. Doors meet faster. Nail goes in a quarter per blow. Hammer head no longer flashes. Camera follows the key out of the lock (shift_x f94-108).
- Far arm comes out from behind the body when he turns to us (f376 on). Chimney stands on the roof.
Previews and crops: mp.sh / mc.sh idea = 3 processes, 34 % size, 2 samples; crops at 100 %.

v9 (23:55Z): `propfront.py`, spoon leaving and entering the belt (f165-173, f402-413) moved in front of the sleeve along the line to the camera, so the picture doesn't shift. Only those frames differ from v8.
