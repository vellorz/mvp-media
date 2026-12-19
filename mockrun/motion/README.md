# Track M (mock run Dec 19 2026): walk phase, never idle, whole-body motion, hand-prop contact, prop shots
Owner fixes 3, 9, 11, 12, 13 + owner note 22:35Z (no fixed pattern: every character moves its own way).
Pipeline (cloud: pip bpy==4.2.0 on python3.11; PC: Blender 4.2 -b X.blend -P script -- args):
1. `motionprobe.py -- PROBE.json [SHOTS=]` dumps every rig part per frame (root, hips, head, shoulders, hands, walk feet, cards).
2. Checks (pure python, seconds):
   - `walkphase.py PROBE.json` (fix 3) arm swing must not follow its own leg; Rick 5/5 traced walks pass (#04 #10 #12 #22 #24).
   - `bodymotion.py PROBE.json` (fixes 9, 11 + REPEATCHECK) idle runs, upper/lower body corr, upper-only share, repeated canned beats.
   - `blcollide.py --contacts` (fix 12, extends rule 708 tool) + `handprop.py contacts.json` SLIP/SLIDE/POP/THROUGH/SNAPGRAB/SNAPREL.
   - `propshots.py shotplan.json|csv` (fix 13) every prop action / insert cites a measured Rick example (`rick_propshots.json`).
3. Fix passes (bpy): `walkphase_fix.py -- PROBE.json OUT.blend`, `bodyfix.py -- PROBE.json OUT.blend [contacts.json]` (per-character
   seeded profiles, hands in contact world-locked). Order: after walkrig/walkarms/heldprop, before snaphold, grips and headpass fit.
4. `contactevents.py PROBE.json contacts.json OUT.json` -> track A audio events (step/grab/release).
5. `stillstrip.py` before/after stills (FOLLOW=char gives a labelled CHECK camera).
Thresholds marked INFERRED are replaced by track Q's Rick bands (Q3, Q5, Q9a/b) before they gate.
