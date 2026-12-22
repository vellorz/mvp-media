# A check for every issue the owner raised (Dec 21)
Owner, 22:37Z: "For all of the issues I mentioned above, relative verifiers and gap checkers should be made if they don't exist already so future scene renders don't have similar issues."
Kept by the lead. Builders: edit only your own row's last three columns.

A check is DONE only when all three are true:
1. CATCHES: it fails on the version the owner watched (J1/J2 v1 blends and clips; R keeps these as the permanent known-bad set).
2. RICK: it passes on at least 7 Rick videos, or on Rick's measured band where the tool can't read a video (say which). Videos used to set the limit do not count as independent proof.
3. WIRED: it is in the standard run (B: rungates list; R: the PC gate step before every render), so a blend can't be queued without its result.
Status words: NONE / SCRIPT EXISTS, NOT PROVEN / PROVEN / DONE. "Script exists" was read from file names in the branches at 22:41Z, not from a run.

| # | What the owner saw | Check | Builder | Runs on | State 22:41Z | Catches v1? | Rick passes? | Wired? |
|---|---|---|---|---|---|---|---|---|
| 1 | First 15 s on one set, bland | bgdwell.py: longest time on one view, views in first 15 s | Q | shot plan, then clip | SCRIPT EXISTS, NOT PROVEN (22:43Z) | yes: J1 v1 fails, 12.2 s on one view | 7/7 on the videos that set the limit (no proof); 28 other videos queued | no |
| 2 | Zoomed in on the same set of actions | framefill.py + new "same framing and same action repeated" measure | Q | plan + clip | SCRIPT EXISTS, NOT PROVEN (22:43Z): tools/repeatcheck.py on mvp-bridge c24n6t | measured, no limit yet: J1 v1 shows the monk standing with the spoon for 10.4 s, 69 % of the first 15 s | queued: odd videos set the limits, even ones test them | no |
| 3 | Gate closers never show their faces after closing | exitface: after an action ends, face front or 3/4 for a minimum time before a side-view exit | C | blend | charfix/checks/exitface.py @81735c45 (8lsacm): run `python3.11 exitface.py X.blend X.contacts.json`. Limit is read from Q19 exits.json; until then never says PASS | yes: both closers FAIL on J1 v1, face seen 0 frames after the action (soldier walks out f195-248, soldierL f195-263) | not measured, Q19 queued on the PC | no: B add to rungates, R to the PC gate; exit 0 pass, 1 fail, 2 not proven |
| 4 | Arm glitches (gate closers; monk in front; arm hanging by the open door) | armjitter: sudden jumps or wobble of hand, elbow and arm angle, also while standing still (start from handjitter.py, armsettle.py) | M | blend + clip | handjitter.py + armpose.py (IDLEOUT) @8no9kp HEAD. SCRIPT EXISTS, NOT PROVEN: Q compares with frames | yes on numbers: J1 v1 4 drifting arms; J2 v1/v2 2. Sudden jumps are not measured by it | not run on Rick (no rig); targets from Q21 (gesture 5-12 f, then hold) | yes in mt_chain_M.sh; B add to rungates |
| 5 | Arms curve inward/outward wrongly, or don't match the other arm | armbow: bend side and amount per arm, left vs right, against Rick (54 of 55 arms bend outward, down or straight) | M, numbers from Q | blend | armpose.py @8no9kp HEAD: REVELBOW, HANDCROSS, ROOTMERGE, HOLDSAG, BACKREACH, IDLEOUT | yes: J1 v1 REVELBOW 540, HANDCROSS 952, ROOTMERGE 806, HOLDSAG 333 arm-frames | band from Q18/Q21/Q22 (55 + 127 arms); same data set the limits | yes in mt_chain_M.sh, last step twice; B add to rungates |
| 6 | Leg badly joined to the torso while walking to the door | hipjoin.py / legjoin.py on EVERY frame of a walk, not samples | M | blend | hipjoin.py (every walk frame) + kneefix.py RUBBER/LIFT/SOFT (leg folds like rubber) | yes: J2 v1 hipjoin fails f487-522 and f554-565; J2 v3 kneefix fails (91 deg), fixed one passes | kneefix limits by eye from 2 walks (24 f732-753, 34 f1910-1922), no proof | yes in legfix.sh + mt_chain_M.sh; B add to rungates |
| 7 | Belly laugh has no movement | reactmove: a big reaction named in the script must move the whole torso visibly ON SCREEN (Rick laugh: peaks 4-6 f apart) | M | plan + blend | reactmove.py: head travel and 'ha' beats on screen; lower limit only (no measured upper limit, Q18 part B queued) | yes: J2 v1 .16 HW fails; J2 v3 .86 passes | lower limit = Rick .24-.34 HW (2 laughs), no proof | yes in mt_chain_M.sh; needs contacts kind bellylaugh or --win |
| 8 | No zoom on the laugh | reactpush: each big reaction has a push-in or a close framing | K | camera plan | built, mvp-media nomqq7 @733a1ee camfollow/reactpush.py (plan) + beatcheck.py REACTION/QUOTE (blend) | yes: J2 v1 blend fails (actor 33 %, face 11 %), both older plans fail | yes: under 28 % fails (18 of 18 Rick reactions pass); the one main reaction needs 40 % actor or 15 % face (biggest reaction in 10 of 10 videos passes); quotes 16 of 16 in 8. Limits set on the same clips. No push = WARN (Rick 0-11 %) | no: B please add `reactpush.py camera_plan.json` before the build and beatcheck to rungates |
| 9 | Key not inside the lock | insertcheck: props that go into something overlap the hole, line up with it and stay there while turning | M | blend | NONE (contactcheck tests touch only) | ? | ? | no |
| 10 | Owner had to supply the creative ideas (thought bubble) | ideacheck: every script beat has a visual idea of its own in the plan, no idea type repeated back to back, abstract or missing things get a picture | Q | shot plan | SCRIPT EXISTS, NOT PROVEN (22:43Z): tools/ideacheck.py on mvp-bridge c24n6t | weak: fails J1 v1, but v1 had no idea list, so this only shows it demands one | queued with the ideas study, odd/even as above | no |
| 11 | Narrator sounded like a bad microphone | voicecheck: finished voice against Rick's tone and clarity bands | A | audio | PROVEN by Q 23:10Z on the owner's old voice and 11 kinds of damage Q added (825d780); Rick result is A's run, not repeated by Q; does not catch low rumble-type noise at -45 dB or hiss at -50 dB (hum sign added in 3c8ba59, tested by Q). voicecheck.py (mvp-media uo0yy6 rickaudio/) | yes: old voice fails, 5 of 5 bad-microphone signs; new voice passes | 28/28 on videos not used for the limits (the two-sign rule was picked after seeing them; 500 random re-splits give 26-28 of 28) | yes: runs inside every mix and as hard gate V1 in audiogate |
| 12 | Knock barely audible | knockcheck.py: the knock itself rises above voice + music | A | mix | NOT PROVEN on Rick, works on our mixes (Q rerun 23:10Z, 825d780: v4 passes +20.5/+9.8/-3.7): use as a hard gate for our mixes; Q asks for all 3 knocks instead of 2 of 3. knockcheck.py; knocklevel.py PASSED the bad mix | yes: mix before the fix fails, 0 of 3 knocks heard; v4 passes. Since 3c8ba59 EVERY knock must be heard; v4 knocks 6 dB quieter fail | not proven: visible hits, mostly not knocks: 13 of 16 heard, all hits heard in 5 of 7 videos (misses: 12 at 1.20 s and 1.65 s by under 0.5 dB, 32 at 6.66 s). The limit was picked after seeing events from these videos, so they are not independent. Loudest effects: 23/25 videos | yes: runs inside every mix and as hard gate K2 in audiogate |
| 13 | Quoted character doesn't speak | talkcheck.py: mouth moves on the quoted words, closed on "he said" | M | blend | script exists, not proven | ? | ? | ? |
| 14 | Clip arrived without sound | join tool refuses to write a clip without audio | R | final file | PROVEN 22:47Z: refuses no audio, audio shorter than the picture, and silent audio; writes the good mix (mvp-bridge mockrun-r-queue join/ 60689f9) | yes (3 bad cases; v3e itself predates the tool) | n/a | yes, in every join; the PC auto-join is being added |
| 15 | S19: the oven passes through the man while it moves into place (owner 22:46Z) | passthrough: no moving prop or set piece may cut through a character on any frame, measured in what the camera sees and in depth (start from blcollide.py, which checks collisions on every frame; find out why it missed this) | M | blend | passthrough.py @8no9kp: every object against every visible head, torso and legs, each frame and between frames. blcollide missed it: it needs names given by hand and was never pointed at the ovens | yes: first J5 draft fails (baker1 and oven 1, f1365-1377); J5 v4 passes | n/a (3D scene test); 0 false alarms on J1 v2, J2 v3, J3, J4 a-c, J6, S22-S24, J8 | yes in mt_chain_M.sh; B add to rungates |
| 16 | S20: box and paper; must read as one hand opening the lid and the other sliding the paper in (owner 22:46Z) | twohand: for each hand action in the plan, the named hand is on the named part from start to end of the move, the part moves only while held, and the second hand does its own job | M | plan + blend | NONE | ? | ? | no |
| 17 | Everyone stands in the same slanted, one-foot-forward stance (owner 22:46Z) | stancevary: feet, lean, hips and arms of each resting character; no two in a shot alike, and variety across the video inside Rick's range | C, numbers from Q | plan + blend | charfix/checks/stancevary.py + fix bl_stance.py @dd75a096 (8lsacm). Cause: the rig shows walk frame <kind>_blegsw1 as standing legs for everyone | yes: J1, J2, J3, J5, J6 v1 all FAIL (walk frame at rest; twins in J1 S02, J2 S08, J5 S19 + S20). After the leg fix J1, J2, J5 PASS | 43 of 44 people from 20 videos; limits from 12 odd videos, 8 even ones test them; one twin pair stands (#28, riders strapped in). Read by eye from stills; Q counts all 35 | no: M slots bl_stance.py after turnsync; B add the check to rungates, R to the PC gate |
| 18 | (found by us, S16) the people the line is about are not in the rendered picture; the size check passed on the blend | seencheck: on rendered frames, every named person and thing must really be visible, not only placed in the scene (hidden, off camera, behind a wall) | K | blend + clip | built, mvp-media nomqq7 @267200a camfollow/seencheck.py | yes: the empty S16 clip fails on both its lines (8-21 where a good clip gives 0.03-0.46); the new S16 passes | cannot run on Rick (needs our blend); by eye the named thing is on screen in 97.5 % of his beats, 7 videos | no: R please run it after each render, blend + clip; exit 2 = NOT RUN, never a pass |

Two standing rules from today:
- An arm or join fault may not be waived from stills. Watch the clip in motion first.
- A new owner complaint gets a row here the same day.
- Proof route (22:44Z): builders send Q the check's output on the J1/J2 v1 blends with frame numbers. Q compares it with the frames, and only Q writes PROVEN.
- Until a check is PROVEN it runs as a warning, not a hard stop. A warning still goes on the draft's fault list.

## Known-bad set (kept by R, do not delete)
/mnt/project-files/mock-run-2026-12-19/render/known_bad_2026-12-21/
- Clips the owner watched: S01.mp4 to S05.mp4 (J1 v1), S06.mp4 to S09.mp4 (J2 v1), 720x1280, no sound.
- Blends: J1_draft_v1_KNOWNBAD.blend (vellorz/mvp-media d2f2af59, mockrun-assembly/journeys/J1/J1_out.blend) and J2_draft_v1_KNOWNBAD.blend (92934931, journeys/J2/J2_draft.blend). The job files are beside them.
- J2 v1 also has its sun switched off by mistake, so don't use it to set light limits.

## Where the checks are wired (B, 23:38Z Dec 21)
- One list: mvp-bridge mockrun-r-queue `checks/README.md`. Blend stage = `checks/gates_owner.json`, 17 checks, all "warn"; each is one packed file at a pinned commit. Plan stage = `checks/plan_checks.py` (rows 1, 2, 8, 10).
- Tested by running, on J2 v1 (what the owner watched) and J2 v3. v1 FAILS: rows 4 handjitter, 5 armpose, 6 hipjoin + legjoin + legmatch, 8 beatcheck, 17 stancevary, and linkfix. v3 still fails handjitter, armpose, hipjoin (1), legjoin, beatcheck (4), stancevary. Row 3 exitface: nothing to measure in J2, NOT RUN.
- State: PACKED, NOT YET SWITCHED ON in the PC queue. They add minutes to each job, so they go on once tonight's draft scenes have rendered.
- Still no script: rows 7, 9, 15, 16. Row 13 (talkcheck) needs the quote list inside the blend.
- Every blend from now on: run `checks/embed_inputs.py` last, or six checks report NOT RUN.

# OWNER'S REVISION NOTES, Dec 22 02:31Z (times = the posted draft; plan = plans_v2/SCENE_PLANS_v2.md)
A note is closed only when Q has watched the new clip in motion against the owner's own words. "Known-bad" for these checks = lisbon_DRAFT_720.mp4 and the blends behind it.
| # | time, shot | the note | fixed by | check (builder) | state |
|---|---|---|---|---|---|
| 19 | all | arms overlap or clip on angled bodies; far arm must be hidden | M (one shared step), every builder | armlayer: per frame, far arm fully behind, near arm fully in front, no switch except at a turn (M) | OPEN |
| 20 | all | same leg stances and arm positions | C (table B), builders | stancevary row 17, now over the whole video too (C) | OPEN |
| 21 | all | arms and bodies frozen while the scene moves | M, builders | wholebody: no one frozen > 24 f; each action moves hips, chest and weight, not only an arm (M) | OPEN |
| 22 | all | faces don't match what is acted; make new ones | C | facefit: each beat's planned expression is on screen on its word (C); a blind viewer names the feeling (Q) | OPEN |
| 23 | all, future too | plan every scene in detail before animating | lead | planfirst: no build without a filled scene plan (lead + B, plan stage); BUILD_ORDER step | plan written 02:40Z |
| 24 | S01 | soldiers' arms thin next to their legs; Rick's proportions? | C, Rick numbers Q | limbratio: arm/leg thickness inside Rick's range (C) | OPEN |
| 25 | S01 | legs bend in front while pushing; must brace behind | M + gate builder | bracecheck: during a push the back foot is behind the hips and the leg is straight (M) | OPEN |
| 26 | S01 | key too big, wrong shape, morphs | S (key + keyhole), gate builder | insertcheck row 9: size, shape, overlap (M) | OPEN |
| 27 | S02 0:06 | leaving soldiers' arm floats fixed | M + gate builder | armswing: walking near arm moves with the steps unless it holds something (M) | OPEN |
| 28 | S03 0:09 | shadow has other legs than the body | S | shadowfeet: feet in the shadow match the feet (S) | OPEN |
| 29 | S03, S04 0:09, 0:13 | spoon covers the hand; hand must grip it | M + C | gripcheck: hand visible in front of the prop and touching it (M) | OPEN |
| 30 | S03 | face doesn't show the feeling of each bubble | C + gate builder | facefit row 22 | OPEN |
| 31 | S05 0:13 | letter appears from nowhere | gate builder | propbirth: no prop appears or vanishes in view; it comes from a pocket, robe or off screen (B) | OPEN |
| 32 | S06 0:16 | both arms on the body | M + B | armlayer row 19 | OPEN |
| 33 | S12 0:32 | passers-by stare at the wall; two followers alike; arms | J4 builder | gazecheck: each head aims at its planned target (C) | OPEN |
| 34 | S13 0:35 | shop man's arm morphs; feet not on curb/street levels | J4 builder, M, S | handjitter row 4; footlevel: each foot on the surface under it (M) | OPEN |
| 35 | S17 0:40 | man in green: both arms bend out to his left | J4 builder, M | armlayer + armpose rows 5, 19 | OPEN |
| 36 | S17 0:41 | whole queue faces the wall, same legs | C + J4 builder | gazecheck, stancevary | OPEN |
| 37 | S19 0:45 | door opens with the hand far away | bakery builder | selfmove: a door, lid or key moves only while a hand is on it (M) | OPEN |
| 38 | S20 0:48 | lock looks cheap, key sticks out of the side | S/S2 (padlock), bakery builder | insertcheck + Q by eye | OPEN |
| 39 | S20 0:49 | three bakers' arms all bent toward the door, two alike | C + bakery builder | stancevary, armlayer | OPEN |
| 40 | S23 0:56 | door closing poor, left arm fixed for the whole shot, 0:59 near arm partly covered; key turn is good, KEEP | J7/J8 builder, M | armlayer, wholebody, selfmove; key turn frames unchanged | OPEN |
| 41 | S25 1:03 | plate arm clips in some frames; monk shows both arms; same stance | J7/J8 builder, M, C | armlayer, stancevary | OPEN |
| 42 | all | the open faults we listed ourselves (DRAFT_FAULTS_FOR_OWNER.md 1-15 + oven door + boy's legs + plain cuts) | see WORKBOARD, CURRENT GOAL | their own rows | OPEN |
| 43 | style 1, all walks | body and head bob with each step | M | walkbounce: one bob per step, size inside Rick's range (checks thread) | OPEN |
| 44 | style 2, all, HIGH | hats, props and clothes react to movement | M (shared step), S for loose parts | looseparts: every hat or loose item moves after its body on each hard move, then settles (checks thread) | OPEN |
| 45 | style 3 | funny loose 3D details that fit the moment | lead (ideas), builders | ideacheck: at least one per video in the plan, none copied from Rick (Q) | planned, S01-S02 and S16 |
| 46 | style 4 | 2D characters inside tight 3D things without poking through | research thread, J7/J8 builder | passthrough row 15, also for interiors of vehicles | method being studied; S22 tram if it doesn't hold the scene |
| 47 | style 5 | first-person shots | K + J7/J8 builder | plan names each one; Q looks | S24, optional |
| 48 | style 6 | scene length and joins exactly like Rick | K, research thread | cut rate, view length, join kind against Rick (K, Q142) | OPEN |

## Who decides when two tracks touch the same thing
Arms, legs, hands in motion: M. Card shapes, thickness, faces, outfits, standing poses: C. Props, locks, curbs, light, shadows: S (S2 for interiors). Camera and joins: K. The journey's builder puts it together and answers for the scene. Release for rendering: Q (moving preview) then R.
Release is PER SHOT: as soon as a shot passes, it goes to a render, in the cloud or on the PC. Nobody waits for the whole journey.
