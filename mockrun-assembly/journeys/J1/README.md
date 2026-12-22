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
