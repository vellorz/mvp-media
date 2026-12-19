# Change report, Nov 22 2026: script gate and VO pace gate
Written by the coordinator thread "Redesign weekly video schedule" (single writer of the document loop for the two extra videos).

Three core findings (unchanged, see master guide v1.7): scene-time shape, bed level and swing, sets and bodies.

## What happened
- Cape Cod: the doubter line landed at 23 s; the outline asks for 8-15 s. Owner accepted this one video and asked for stricter outline-following next time.
- Detroit: the recorded VO missed the 3.4-4.1 words/s pace (rule 179) and is being re-recorded.
- Owner's words: "make sure we follow the reference guide outline more strictly next time around." and "I don't know why you're not following the documents accordingly."

## What changed
- RULES_CONSOLIDATED.md (mvp-media, branch claude/project-thread-idjjf0): rules 323 (script gate before recording) and 324 (VO pace gate right after recording) appended; backup RULES_CONSOLIDATED_backup_2026-11-22_pre-script-gate.md. New sha256 is in the git commit and in RESUME notes below.
- Both scheduled-task prompts: step "SCRIPT AND VO GATES" added (see sunday-task-prompt.txt, thursday-task-prompt.txt).
- Builders now write SCRIPT_GATE.md before recording and VO_PACE.txt after recording, in each video's build folder.

## How the next render adjusts
1. Script is checked row by row against rules 173-179 and the beat table before any VO is generated; any failed row means a rewrite.
2. VO words per second and gaps are measured straight after recording; outside range means re-record before anything is built on it.
3. The verifier's text check reads both files and fails the video if either is missing or dated after the work it gates.

Not yet done: gap-report entry and guide addendum for these two videos; they are appended when each video's verifier reports come back.

## Addition, same night: rule 325 (beat windows)
Hook 0-3 s, "You see," 3-8 s, doubter 8-15 s, escalations 15-35 s, turn 70-75 %, reveal 70-90 %, payoff on the last word; one protagonist and a doubter. Cape Cod also used a group in place of one protagonist. The gate uses the guide's newer reveal window (70-90 %) over rule 173's 50-85 %. Both task prompt files carry the windows.

## Addition Nov 22, 1:55 PM CT: owner's review of the Detroit video (rules 326-328)
- 326 cast heads: no big beards or bushy mustaches, no dark long-hair slab behind a woman's head; check sheet for new heads before the build; final look is the owner's pick from mon-detroit/review/face_options.png.
- 327 time-jump props: the year marker changes with each spoken year and stays in frame; pack-time probe.
- 328 music: a rejected bed means two or more original options and the owner picks before the mix.
- Documents: RULES_CONSOLIDATED.md sha256 701ece5d (commit 58e9902, backup _pre-detroit-review); gap report entry S sha256 6bd072a5; guide v1.8 sha256 3ae7443f (v1.7 kept byte for byte, checked); copies in versions/ and PROTECTED-COPY ledger-snapshots/2026-11-22/; RESUME.md line added; both task prompt files extended.
- How the next render adjusts: Detroit re-edit swaps the two heads, adds the year cards at about 44 s and gets a new bed after the owner's pick; every later build checks new heads on a sheet first.

## Addition Nov 22, 2:10 PM CT: owner picked the cast looks (rule 326a)
All six approved: D1 clean-shaven, D2 slim mustache, D3 light stubble; M1 side-part bob, M2 ponytail, M3 top bun. Big beard and long-hair slab banned. RULES sha256 a8984960; gap report S.1 sha256 9e53f444; guide v1.9 sha256 c24c366a; RESUME line, version copies and both task prompt files updated.

## Addition Nov 22, 3:56 PM CT: Rick cast mandatory, full-body cast sheet (rule 329)
Cause: the D.C. cast sheet had no arms; rule 326's "all heads side by side" wording allowed a heads-only sheet. Change: whole characters on every sheet beside Rick reference frames; missing-limb and proportion check blocks render, pack and owner preview; coordinator checks first. RULES sha256 64356777; gap report S.2 sha256 5a4b9457; guide v1.10 sha256 8fc66f08; RESUME, copies and both task prompt files updated. Next render: D.C. sheet redone and checked before anything else.

## Addition Nov 22, 4:01 PM CT: reference gate for cast, assets and sets (rule 330)
Owner asked for mock-ups beside Rick references for cast and assets, strict reliance on every document and the loop after every render. Change: pre-build REFERENCE_SHEETS/ gate with a PASS/FAIL checklist; documents re-read and hash-listed at the start of every run and builder; loop after every render and owner review. RULES sha256 96fe0557; gap report S.3 sha256 00e95f01; guide v1.11 sha256 48ce6f32; RESUME, copies and both task prompt files updated.

## Addition Nov 22, 4:06 PM CT: provisional body rig targets (rule 331)
Measured by the Detroit builder against Rick video 10 (two frames, one measurer): legs 6.5 % head-width filled tubes (ours 3.8 % single stroke), arms 5.5-6 % with larger mittens, torso a capsule 1.05 x 0.85 with clothing detail (ours an egg). Guidance level until a second measurer confirms. Shared cast.py changes; Detroit, Cape Cod and D.C. adopt it before their final renders. RULES sha256 8082b68b; gap report S.4 sha256 3cd650d8; guide v1.12 sha256 11385880.

## Addition Nov 22, 4:53 PM CT: expression library (rule 332)
51 faces from 868 labelled Rick face changes; every cast member uses it; 14 or more distinct faces per video, 4 per featured character. RULES sha256 bbd35764; gap report S.5 sha256 a8756b8c; guide v1.13 sha256 628d8314.

## Addition Nov 22, 5:11 PM CT: Rick face and headwear benchmarks (rule 333, interim)
Owner: off-centre asymmetric mouths, Rick's varied hair and facial hair, angled hats and props; all three videos in progress adopt them. 326a's six-look limit is revised (Rick-matched looks allowed; the two rejected designs stay banned). Numbers pending analysis. RULES sha256 bd951a09; gap report S.6 sha256 de7eb12a; guide v1.14 sha256 36c094e1.

## Addition Nov 22, 5:20 PM CT: rule 333a (measured text for 333)
Turned characters with off-centre mouths, hat tilt 4-12 degrees in perspective, Rick-matched hair and facial hair set allowed as the owner approves each item, unique combinations per video. Evidence expression-library/round2/. RULES sha256 8285a7c7; gap report S.7 sha256 5c794b1f; guide v1.15 sha256 55d3397d.

## Addition Nov 22, 5:28 PM CT: owner's picks on the benchmark (rule 333b)
11 items usable now, 14 to redraw closer to Rick, sideburns and afro banned; references must show the same item. RULES sha256 6a7e0ffb; gap report S.8 sha256 78fb0828; guide v1.16 sha256 726aec3a.

## Addition Nov 22, 5:52 PM CT: round-3 redraws approved (333c) and living expression library (334)
The 14 held items are usable in round-3 form; sideburns and afro stay banned. Every build uses and extends the library from Rick references and lists new items on the owner's review page. Owner approved applying all of today's changes to Detroit, Cape Cod, D.C. and the next three videos, with the PC GPU available. RULES sha256 a7a1c4f2; gap report S.9 sha256 c7eb781b; guide v1.17 sha256 96d73e3f.

## Library additions log (rule 334d)
- Nov 22, 6:06 PM CT: kepi3d (1860s forage cap), added by the Washington, D.C. build. Rick references 15_022_0 and 02_006_0; sheet expression-library/additions/2026-11-22_washington-dc_kepi3d.jpg; code mvp-media claude/project-thread-v7vnb2 f5d4e80; on the owner's page as NEW, not yet reviewed by him. Noted gap: Rick's crown is rounder and sits lower. [Reported by the expression-library thread; sheet not opened by me.]

## Addition Nov 22, 6:20 PM CT: skin tint and Rick-sized features (rule 335)
Owner chose both. Heads are near-white tinted by scene light (warm, neutral, cool keys); eyes x1.4, brows x1.6, mouth x1.3. Revises the pure-white-heads rule. Applies to Detroit, Cape Cod, D.C. and the next three. RULES sha256 a9ef2614; gap report S.10 sha256 76587eaa; guide v1.18 sha256 cdd746f3.

## Addition Nov 22, 6:52 PM CT: skin tuned on the rendered frame (rule 335a, Cape Cod F25)
AgX Punchy washed rick_warm to grey; pre-compensated texture 255,214,178 renders at G/R 0.91, B/R 0.84 (Rick 0.92, 0.83). RULES sha256 ae7c8414; gap report S.11 sha256 12fdd3a1.

## Addition Nov 22, 9:39 PM CT: body lengths settled (rule 336)
No conflict between rule 331 and the guide: both in head widths, guide numbers are two-measurer medians (n about 77 each). Sheet build target and on-screen band defined; verifier addendum written (VERIFIER_ADDENDUM_2026-11-22.md). Detroit's cast reads short on screen (below the median floors) and is rebuilt to target before its re-render. RULES sha256 18505a4e; gap report S.12 sha256 3400f438; guide v1.19 sha256 c9422a4b.

## Addition Nov 23, 12:15 AM CT: Detroit r10b signed off; rules 337-354
Detroit approved by the owner at Gate 2 and for scheduling Mon Nov 23. Rules 337-352 turn FINDINGS F1-F28 and the five known exceptions into rules; 353 and 354 record his two new asks (face angle changes within a scene; arm motion variety), numbers pending research. RULES sha256 4f6e4971; gap report entry T sha256 443ef204; guide v1.20 sha256 4c68f196. How the next render adjusts: merged rig to rule 336, unlit plum ink, noodle arms, depth staging, contact props, script gate rows for names, numbers and sources.

## Addition Nov 23, 2:10 AM CT: skin after the grade (rule 355, Detroit F29)
The grade solver lifted saturation to 2.4 on four Detroit shots and faces turned peach-orange (G/R 0.81, B/R 0.68). Owner kept r10b as scheduled and asked that it never recur. Rule 355 (commit d407c90), gap report entry T.1, guide v1.21, both task prompt files section V. Fix already in Detroit post.py and Cape Cod post_cc.py.

## Addition Nov 23, 2:12 AM CT: Pinterest Pins are last priority
Owner declined making the 6 static Pins early: "the pins in each scheduled task will be done with last priority". Added as section W to both task prompt files. No rulebook or guide change (scheduling process only).

## Addition Nov 23, 2:58 AM CT: coordinated motion library (rules 356-364)
Rules 356-364 appended verbatim (commit eb6207d); section X added to both task prompt files (every video uses motion-library combos and extends the library after each render; inferred items stay off until the owner approves). Gap report entry and guide addendum come from the motion-library thread.

## Addition Nov 23, 4:20 AM CT: motion library is the default and improves itself
Owner approved the motion library (3:45 AM CT) and asked for it in the scheduled tasks as a self-improving loop. Section Y added to both task prompt files: lib.combo by default, inferred or reworked combos need his OK by name, at least one library addition per run, lib.rigcheck at 0 faults before rendering. sunday sha256 ea2b57b325726d8d776bdff1947d615a47b9bc04ffa7ccf3e95e566bcbdae926, thursday sha256 e9da81c777c18848261e00bac3861d3c0a1611ec4176edca13b3f6d8397bb7c8.

## Addition Nov 23, 8:50 AM CT: motion library approvals updated (section Y.1, Y.2)
Owner approved startle_recoil, cross_arms_huff, jog, sprint and back-of-head faces as defaults; look_back_shrug, turn_away_back, double_take, clap and think_chin stay off pending rework. Y.1 gives the lib.rigcheck(frames) call. sunday sha256 6c11bbec671bc75431c4a479390fdb021dca87aa655c49b6602165eb17f0851b, thursday sha256 247a7e8a574abfcf0800369e1352613a03378aa356772f304b8f2ffd21fb26c7.

## Addition Nov 23, 10:52 AM CT: motion approvals (sections Y.3, Y.4)
Owner approved the reworked look_back_shrug, turn_away_back, double_take, clap, think_chin (10:49 AM CT). Default = measured + every APPROVED combo, code d5lr4u 714b4e0 or later; only the walk stays off. sunday sha256 2cab58b03d9959ba4fd5332db6cdb4518eb0421ae039d71311a675e23ccb2e12, thursday sha256 c1bbc48dce2fd31d97af3e866222c0f3b1bf984082861eed408e67927f2bb282.

## Addition Nov 23, 2:40 PM CT: one render per video (rule 365)
Owner asked why D.C. rendered twice back to back ahead of Cape Cod. Rule 365 (commit 624de7a), gap report entry W, guide v1.27, section Z in both task prompt files (sunday sha256 0ca87437de103b402a6c070fcf47d1b4511c2a802171fc3bc47491bec82d62a1, thursday sha256 4a5175a55357e5a9203d9bf1ae94a22601808cdad376d751e8cd152b4fbb627a).

## Addition Nov 23, 3:50 PM CT: library is a floor, shadows, walks approved (rules 366, 367)
Owner approved walks v3 and set two standing rules. Rules 366-367 (commit b0e01ea), gap report entry X, guide v1.29, section AA in both task prompt files (sunday sha256 e7c07ea372055b182367030bd318546c04ffd65045b357e9669ca7689e8fef6b, thursday sha256 b1612490c06f3931e918df4a7a8d199b310e261712f04cb5ff5a7e5c796ee824). Coordinator reading in 366(c): a move made for the current video may be used in it and is judged at Gate 2.

## Addition Nov 23, 4:20 PM CT: new moves previewed before the render (rule 366a)
Owner asked to see new moves before rendering. 366a replaces 366(c) (commit 0ed047a), gap report entry X.1, guide v1.30, section AB in both task prompt files (sunday sha256 4134223c7f168e70a51074a5eca98d1234cb6c57e8be9fad84ada3261a7542d6, thursday sha256 5d667628691efae33d18953ba450dc93d905f8552dbf2c0b7d3bdb9e2101bfa4).

## Addition Nov 23, 4:25 PM CT: the preview never holds the render (rule 366b)
Owner corrected 366a a minute later. 366b (commit 3a41e17), gap report entry X.2, guide v1.31, section AC in both task prompt files (sunday sha256 dde547c6283b6aa2650dc1f18405e83f27f1a1412c55aa95891db6302efb3d69, thursday sha256 ce88212df0eda4024ed6aedaa6bf916eca3faa1c4d756aa81878d60df16569b8).

## Addition Nov 23, 4:30 PM CT: shadow check method (rule 367a)
Motion-library thread tested rule 367: rig fix (blob height stack) and a shadows-only probe; 10 % holds on one clip. Rule 367a (commit 756d477), section AD in both task prompt files (sunday sha256 4c709d5b009995694b7a6593a42e1a7589a0f480deceb25e5b6ae389992314c3, thursday sha256 a77cd87c4daff15441d6394da17e3dbcfcfff80ca3bb337465683a668a91c147). Gap report V.6 and guide v1.32 were written by that thread.

## Addition Nov 23, 7:45 PM CT: PC dispatch guard (rule 368)
Owner: his PC was never asleep or offline. Rule 368 (commit a017bc5), gap report entry Y, section AE in both task prompt files (sunday sha256 0468f0bf728142d3b159bef133b40a2a09ba8e050f35a68ae4168daf6204e664, thursday sha256 96f5da691aee7066dea6c54c54fa7a8dd03b8ef883b1a3e8b6f2e9f71045505c). No guide change (process only).

## Addition Nov 23, 7:50 PM CT: senders fix render starts themselves (rule 368a)
Owner gave full permission to troubleshoot renders that do not start. Rule 368a (commit b1603ea), gap report entry Y.1, section AF in both task prompt files (sunday sha256 450ccc7401fcb72d905ad1742594e0aaf89df5e57964a169ad49412798d21c07, thursday sha256 bc8bd6799ac02293c36cf3f6145f965e59120163e8ca8373157e53815c19e6f7).

## Addition Nov 23, 10:05 PM CT: Cape Cod round 6d signed off for Gate 2; rules 369-371, 367b
Gap report entry Z, guide v1.33, rulebook commit 8752ecb, section AG in both task prompt files (sunday sha256 2cb97e1290f092c0b28f122dda1863900c02e45d5f19e4977ff3f0b1464a8b9f, thursday sha256 e9ed96cfd7ca39e92225094a2ab1f65ee512b8cfc02bb2734c981756b83f6882). Nothing scheduled; Gate 2 with the owner.

## Addition Nov 23, 10:50 PM CT: owner's Cape Cod review; rules 372-379, 367c, 336b
Owner approved Cape Cod r6d for Tue Nov 24 and listed clipping, sliding, tool-use, prop, sign, boat-camera and shadow faults that no verifier caught. Rules 372-379, 367c and 336b (commit b18e384), gap report entries Z.1 and Z.2, guide v1.34, section AH in both task prompt files (sunday sha256 9cc7e4bdafc362edbaacfc5dc8643197ecb714629931445bec4610643cfc503f, thursday sha256 7d60c8035d52ade066870d35f914af939d31f3419f3c328908335747489ab5ba), new tool engine/cartoon-3d/render/eyepass.py. contactcheck, SLIDE and the boat-camera check are specified but not yet coded. No re-render of Cape Cod (rule 365).

## Addition Nov 26, 12:40 AM CT: four-video owner review; rules 380-383, 374f
Change list for the next render: hung objects on anchored lines (380); no garment flicker at card swaps (381); falling objects have source and landing (382); characters stay on their side of desks and tables (383); tools gripped and aimed correctly (374f); eye pass 13 questions. Commit 44c2b0d, gap report entry AA, guide v1.35, section AJ. No re-render of the four videos.

## Addition Dec 2, 7:10 AM CT: London owner review; rules 443-448
Change list for the next render: propcheck.py (MOVER, CAMJUMP, DWELL, FLOAT = 0) and flashcheck.py on every video; helpers solved once per shot (443); text dwell 30 frames (444); props rest or are held (445); no flashes (446); tool strokes judged in motion (447); cargo lashed (448). Commit 455227e, gap entry AE, guide v1.53, section AW.
