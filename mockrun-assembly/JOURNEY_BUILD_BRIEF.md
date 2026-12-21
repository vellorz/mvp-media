# Journey build brief (track B swarm, Dec 21 2026, target: blends to R by ~01:00Z for the 05:00Z low-sample draft)

Owner wants a FULL 25-shot low-sample draft with sound today. Track B (thread "Assemble mock-run shot blends") owns assembly
and splits it by journey. You build ONE journey blend, run the chain, pass the DRAFT gate, push, and tell B (message_thread to B).

## Your journey (see PLAN_25_shots.md in this folder)
J1 GATE S01-S05 | J3 SHOP S10-S11 + J5 SHOP/VAULT S19-S20 + J6 SHOP S21 (interiors) | J4 QUEUE S12-S18 | J7 NOW S22-S24 + J8 PAY S25.
(J2 RIVER S06-S09 stays with B.)

## Inputs (clone vellorz/mvp-media; check out each branch as a worktree under /home/user/w/<suffix>, FETCH_HEAD detached)
- Reference builder to copy from: branch claude/project-thread-9j1jvm, mockrun-assembly/mt_build.py (S05-S08). Copy its helper
  section (append_set, key_hide, camera, rig_names/retex/add_char/show_char, face_seq, kloc, ground, _seat_ties, image packing,
  Standard view + 'Medium High Contrast', cycles samples 16) into mockrun-assembly/journeys/<J>/<J>_build.py and write your shots.
  Rig template: mockrun-assembly/rig/rig_bookseller.blend on 9j1jvm (rig-only extract of rvk7r_day_v4c; object S06_bookseller, kind teacher; pass it as RIG)

- Lead shot plan + words: claude/project-thread-rnzi6r mockrun-2026-12-19/lead/plan/shotplan.json (action, cast, framing per shot),
  lead/vo/take2_final.words.json, lead/plan/lisbon_cues_lead.json (narract cues).
- Camera: claude/project-thread-nomqq7 camfollow/plan/camera_plan.json (frame_spec, follow, crash, subjects). Name cameras exactly as
  the plan's "cam" field; every rig root's LOCKED_TRACK targets its journey camera. Set scene['shots'] = json {shot: [f0, f1]} for the
  shots in your blend (one entry per camera journey is fine, like mt_build). Correct plan.subjects names to your object names.
- Sets: claude/project-thread-occupu @8876597+ mockrun-sets/blends/ gate_GATE, street_RIVER, street_QUEUE_DAY, street_QUEUE_DUSK,
  street_NOW (MARK_* empties give positions). Interiors: claude/project-thread-27tbj3 mockrun-interiors/bakery.py (SHOP, PAY with the
  poster, VAULT; needs S_KIT = occupu mockrun-sets on sys.path; builds in < 1 min).
- Characters: claude/project-thread-8lsacm charfix/kit_lisbon (monk, shopman) and charfix/kit_cast2 (boyL, soldier). Baker, customer,
  family, crowd kits are being made by track C: until they land use placeholders (shopman body for bakers/customer, monk/shopman
  copies for crowd per rule 713: one outfit, faces varied) and log them.
- Talk: charfix/talk/quotes_lisbon.json (bl_lipflap) covers the quoted lines.

## Chain + gates (all in B's mockrun-assembly/)
  RFPLAN=<K plan> RFSHOTS=<your shots> CUES=<lead cues> mt_chain.sh BUILD.blend WORKDIR TURNPLAN.json CONTACTS.json CAMPLAN.json SHOTS
  (CAMPLAN = K plan filtered to your shots/cameras; see run_v4.sh + camplan_k_mt.json for the pattern), then gates.sh OUT.blend CONTACTS GATEDIR.
- DRAFT GATE (must PASS): blcollide, limbcount, limbroot, legjoin, coplanar --min-area 0.002, attachcheck (+ limbcheck/contactcheck for the PC).
- Everything else WARN only: log each as a row (shot, check, value) in /mnt/project-files/mock-run-2026-12-19/assembly/DRAFT_KNOWN_FLAWS.md
  (append only, re-read before writing).
- Owner never-again list (memory shot-assembly-track-b): no extra limbs, legs inside torso, wonky/detached arms, feet sinking/floating,
  props/people passing through each other, z-fight seams, light from empty interiors, no noses, 2D card turns only.
- Render 3-4 stills (25 % res, 8 spp) per shot and LOOK at them before handing over.
- If a shot can't be built in time: placeholder = set + K camera + static cards, marked in the flaws file. No gaps.

## Hand-over
Push blend (packed) + turnplan + contacts json to branch claude/project-thread-9j1jvm mockrun-assembly/journeys/<J>/ (only your folder;
fetch + merge before push). Message B with: commit, blend path, gate table, flaws rows. B queues the PC render with R and sends
contacts to A (audio resync) and the blend to S (rule 723 light pass).

## Update Dec 21 20:20Z (track B): hand over fast
- Owner 20:18Z: wants the draft SOONER, low quality is fine. Hand a journey over as soon as it plays end to end with faces in frame; log other flaws, don't fix them first.
- Pull mvp-media 9j1jvm @acd149c3 or later. In beat_mode plans mt_chain.sh now drops camfollow's chain/follow offsets (held to the camera's last frame, they drift faces off-frame) and runs beatpush.py (8 % lens push per beat). K's camfollow already skips crash zooms when `beat_mode: true`; without that flag they multiply on a shared camera (J1: 24 -> 181 mm).
- After the chain run `camprobe.py PLAN.json` (pitch, roll, lens, hero head position; FLAG lines) and look at one still per shot. The other gates do not catch bad framing.
- Chains started in the background stopped a few minutes after the turn ended in track B (twice). Wait for them inside the turn.
- armsettle's StopIteration on an absolute WORKDIR is fixed. Pack the build blend (pack_all) before the chain.
- Sets: occupu @b40fa54 (no MARK changes). Keep clear of a net pile (2.6, -3.8) and fish basket (-0.9, -3.78) on the quay coping.
