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

## Limb and movement checks (owner's notes of Dec 22 02:31Z), one command: `limbchecks.sh X.blend CONTACTS.json [OUTDIR]`
- `armlayer.py` far arm behind the body, near arm in front, nothing half in and half out; `armjump.py` one-frame jumps, morphs, blinks, both arms bent the same way.
- `movecheck.py` wholebody, armswing, selfmove, bracecheck, gripcheck, footlevel, walkbounce, looseparts (one read of the blend; `--only a,b`).
- `facedir.py` face, coat front and toes of a turned body point the same way as the camera sees them (mirrored coat or leg cards). A look over the shoulder: contacts `{kind: lookback, char, f0, f1}`.
- `headjoin.py` every head touches its coat, every frame, as the camera sees it. The fix for a loose head is charfix/bl_headseat.py (8lsacm).
- `insertcheck.py` key in keyhole: position, turn, size, shape; `twohandcheck.py` one hand per job.
- Owner's second round, Dec 22 19:13Z (issue rows 56-65): `hipover.py` legs and body one piece; `propclip.py` props and hands go through nothing (scene `clip_ok` waives one clip: a, b, who, frames, why); `curbfeet.py` shoes on the ground, not in the kerb;
  `handrules.py` things held where a person holds them (scene `grip` names the spot), no arm resting on the chest or sticking out without a job, no key left in the lock (contact `"left": "why"` allows it);
  `planneeds.py` the clothes, props and marks every action needs, the same from shot to shot, and one new detail per shot. Each new video writes its own table like `needs_lisbon.json`; a builder names his detail in scene `details`.
- Owner Dec 22 20:43Z and 20:47Z (rows 66, 67): `stepcheck.py` an action shows all its steps in order (key: in the lock, turned, the lock reacts, out). Each new video lists its actions like `steps_lisbon.json` (or scene `gate_steps`); a key, lock, lid or door that moves without a listed action fails.
  `legtop.py` the openings the legs come out of stay the same on every frame. It runs `hipsocket.py --check` (queue builder) and `hem_clean.py --check` (Q) plus its own flip measurement. Repair: `hipsocket.py OUT.blend`, then `hem_clean.py IN.blend OUT.blend`; both repairs together pass on S12-S13. Seated person: contacts kind `legfront`.
- Owner Dec 22 21:30Z and 21:31Z (rows 68, 69): `propfly.py` a loose prop that pops, is thrown or drops strains first, starts fast, is pulled down evenly, turns, bounces lower each time and settles where we see it (list `flights` in the same table as stepcheck).
  `jumpstep.py` nobody jumps on straight knees, changes place without steps, or grows longer legs. Painted leg cards have no knee, so a jump needs the walk or acting legs. Carried or falling: contacts kind `legsok`.
- Independent verifier, Dec 22 21:44Z (row 70): `seecheck.py` draws people and loose things into a small picture on every frame and fails a prop in the air with no hand on it, a prop or arm that is there from one frame to the next, a prop through a sleeve, a held prop sunk behind its own sleeve, a prop or somebody's arm over a face, a moustache on and off.
  Waive in the table's `see_ok` (kind, thing, who, frames, why). `scene_starts` in the same table = first frame of each scene, so a blend between scenes is no jump. It needs the contacts to call a held prop sunk; without them it prints a NOTE. Not tested: hair, hats, glasses, clothes that change. About .2 s a frame; FR="100 200" runs only those frames.
  `waivercheck.py` (mvp-bridge checks/) no gate line is waived without a name, frames and a reason.
- They read the evaluated scene through the camera (`rigread.py`). They cannot run on a Rick video: limits come from his measured numbers where the header says so, the rest are set by eye.
- Contacts they need: every hand that holds, pushes or pulls something is an event {shot, char, hand, prop, grab, release, kind}. Extras: `"far": true` (a far arm that must show in a push),
  `"light": true` (a push without body weight), `"into": name` (a hand working inside something), kind `"pull"` (the hand must be on the handle).
- A line FRAMES + NOT RUN means the scene property "shots" does not cover 90 % of the frames of the blend (left over from an older scene): correct it, then run again.
- FAIL = seen on screen. NOT RUN = nothing of that kind in the blend, or a person the checks could not read. Neither is a pass.

## Videokit people (rig.py, new videos)
- All checks read them since Dec 23: `kitrig.py` gives the kit's people the names of the Lisbon rig when a check opens the blend (NAME_root, NAME_arm+1 .. become SHOT_NAME, SHOT_NAME_n31 ..). Nothing is saved.
  Shot = file name up to the first `_` (p02.blend is shot p02) unless the scene property `shots` says otherwise. Contacts and tables may use the short names (e1) for "char" and "who".
- Who holds what: apply `videokit_contacts.patch` in the videokit folder (`patch -p1 < videokit_contacts.patch`). hold() then notes which hands a prop follows, and `run.py PART save` writes them into the blend (scene property gate_contacts).
  limbchecks.sh still wants a contacts file: write that property to a file first. A prop that the hands follow (hat taken off, rope pulled) is not noted: add it by hand.
- Each video still writes its own NEEDS and STEPS tables; without them planneeds and propfly say NOT RUN, and stepcheck only lists things that move without a plan.
- Proven on the balloon video @d4cf600, the version the independent verifier failed at 21:44Z: telescope on the face f53-74, stamp f532-535, book f961-1011, chicken there at once f1149, watch f1335-1348 and gone f1353, drumstick gone f1640.
  Not seen by seecheck: ropes (curves, not solid things) and what a person holds the wrong way round. Falling paper and paper planes need a line in "flights".
- `answercheck.py` (18th check, Dec 23): when somebody does something, the other one answers 4 to 24 frames later and turns to it. Needs scene property gate_answers (actline.answers(P) of the acting page writes it), else NOT RUN.
- `mouthcheck.py` (19th check, Dec 23): a face drawing with two mouths, found by two pink spots (tongue, lips). Proven on S17 @4da93fd0 (yawning man), clean on @5e67a32e and 11 other Lisbon and 24 balloon blends. A second mouth that is only a black line is not seen: look at the face pictures at full size.
- seecheck POPIN / POPOUT: a thing that is still there but outside the picture, because the camera swings, no longer counts.
  Proven on the acting page's two samples: 3 of 3 and 6 of 6 answers found; built again without the reactions, all 9 fail. It sees that he answers, not whether the answer fits. "NOTE away" = he answers but not towards the cause: right for refusing, lying, shame.
- A throw, fall or pop listed under "flights" (6 frames or longer) is judged by propfly only: selfmove and twohandcheck skip those frames. The same thing unlisted still fails as UNHELD.
- **Dec 23, balloon and Beethoven notes: six more checks (20 to 25), 25 in one command.** Each fails on the films the owner saw, at the places he named, and was run on 5 Lisbon blends for false alarms. All read the 3D scene, not the names of a shot plan; text at the top of each file explains every line it prints.
  - `armbend.py` INWARD, SAMEWAY, KINK: direction of the elbow in the picture (Rick: 3 of 127 inward). Waiver `arm_ok`.
  - `facehold.py` STALE over 87 frames, FROZEN over 75; `python3 facehold.py --film A.json B.json ...` judges a whole film (FACEFILM). Waiver `face_ok`.
  - `setclip.py` BODY, LIMB, PROP through anything visible; SUNK, FLOAT on seats; STUB short front foot on a slanting leg. Waiver `clip_ok2`.
  - `partjoin.py` LOOSE parts of one thing that don't touch, AIR things that touch nothing. Waiver `join_ok`.
  - `touchcheck.py` BESIDE, NOROW, GLOVE, IDLE, KEYSTEPS and the rows of scene property `gate_touch`. Waiver `touch_ok`.
  - `signcheck.py` SMALL, FILL, UPSIDE, MIRROR lettering, empty FRAME, EYES behind dark glasses. Needs `tesseract` for words inside pictures (apt-get install tesseract-ocr). Waiver `sign_ok`.
  Every waiver needs a "why". Limits set by eye, not measured from Rick: letter size 2 % of the height, fill 72 % / 45 %, seat 13 %, the 34 frames of FACEFILM (Rick's middle is 30).

## Learning notes of Dec 23 21:05Z (balloon, Beethoven, Lisbon): seven more files, now 31 checks
Read `hard.list` first. `hardlist.py OUTDIR` (run by `limbchecks.sh`) prints the findings that stop a release, by themselves; the rest is a look. Why: far arms, grips and the hat in the window had been FOUND on these films, then waived or lost among 30 soft lines. A hard waiver counts only with `"crop"`: the path of the picture the reviewer (not the builder) looked at.
  - `armthrough.py` PIERCE an arm or leg changes from in front of a thing to behind it in the middle of it (book, picture frame, pillow; held things too, setclip left them out); START an arm begins on top of the held thing; SPLIT a ledge between a body and its own legs; OWNFACE; ROPE over a face (BAR = soft). Waiver `through_ok`.
  - `setpair.py` CROSS parts of the set through each other: leaf, lamp, sign, plant, box, line (pane in flowers, lamp in awning; setclip leaves out all that hangs on one parent). Waiver `pair_ok`.
  - `groundcheck.py` HOVER, NOBASE: every still thing needs a way down to the ground, and a tree, pillar or post must stand on its own foot; a big thing with a hidden foot counts from 12 pixels of gap on; a street that rolls past the camera is looked at too; HANG = soft. Waiver `ground_ok`.
  - `viewcheck.py` END the ground stops at bare sky (over 300 m away it is a horizon); PLAIN, PROP one smooth colour. Waiver `view_ok`.
  - `holdturn.py` STIFF the held thing doesn't turn with the lower arm; a gun: ONEHAND, SIGHTS, STOCK; a telescope: PUSH. Finds held things nobody listed. Held things it does not measure are listed as NOTE with the reason: judge those by eye. Waiver `turn_ok`.
  - `inkcheck.py` DRY, STILL, AWAY, UP: ink grows at the tip, top line first. Waiver `ink_ok`.
  - `signcheck.py`, new: FILL (could be 20 % bigger, emptier than Rick's middle sign), LOW (off the middle), SEAM (letters over a gap between boards).
  - `stepcheck.py`, new: step field `"open": {"obj","of","min"}` and fault SHUT (padlock already closed when it goes in); TEMPLATE = the table itself leaves out a step a padlock or telescope needs.
  - Clean scenes that pass: `hands/demo_use.py` (branch claude/project-thread-htvdl7) rifle, drumstick, letter, spyglass, pillow, watch. Which note is caught where, and what only eyes can judge: /mnt/project-files/mock-run-2026-12-22/checks_learning/NOTES_TO_CHECKS.md.
