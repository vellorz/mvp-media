# Brief: video for Sunday Nov 29 2026 — Strasbourg, France (slug: sun-strasbourg)
Poster: shop design 0559 (Soft Riviera family), file name "Strasbourg" under the owner's Batch Upscales folder. Copy lands in /mnt/project-files/modern-vista-social/handoff/2026-11-22_schedule-redesign/run-a/posters/ (the coordinator is getting it; start with sources, script gate and VO and the poster file will be there before you need it for the payoff scene). Etsy link for post text: https://www.etsy.com/shop/ModernVistaPrints?search_query=strasbourg
Target slot: Sunday Nov 29 2026, YouTube 4 PM, TikTok 6 PM, Pinterest 6 PM, Instagram and Facebook 7 PM Central. Earliest posting day is 3+ days after the run start (Sun Nov 22 12:00). If it is not through the verifier and Gate 2 by then it slides to the next free day, which the coordinator decides; Wed Nov 25 is the owner's no-video day. Never rush, never lower the bar.

## Story (outline from the coordinator's memory = [to verify]; you confirm every fact against 2+ sources)
First Sunday of Advent (trend: Advent / Christmas traditions). A 1605 account from Strasbourg is among the first written records of a decorated Christmas tree (roses, apples, paper, per the usual tellings); Strasbourg's Christmas market is among the oldest in France (1570). Outline from memory = [to verify]: the 1605 source and what it says, the Selestat 1521 record that competes for 'first', the market date. If the 'first' claim is contested say so plainly in the script rather than overclaim. Sources to start from: noel.strasbourg.eu culture-et-traditions, connexionfrance.com 'Did you know Strasbourg was France's first Christmas market', christianitytoday.com 'O Christmas Tree', selestat-haut-koenigsbourg.com histoire-arbre-de-noel.pdf. Pivot: the Strasbourg poster inside the payoff scene. Do not reuse the Salzburg Silent Night story.

## SCRIPT AND VO GATES (owner, Nov 22: follow the guide outline strictly)
Before ANY VO: check the script row by row against RULES_CONSOLIDATED.md rules 173-179 and the beat windows of rule 325 (hook 0-3 s, 'You see,' 3-8 s, quoted doubter 8-15 s, 2-3 escalations 15-35 s, turn at 70-75 %, reveal at 70-90 %, payoff on the last word, one protagonist role with a goal plus a doubter, 1-4 numbers, no CTA) on a 3.75 words/s timeline and save SCRIPT_GATE.md in your build folder. Any failed row = rewrite. Right after recording measure words/s and gaps from word times and save VO_PACE.txt (3.4-4.1 words/s, at most 3 gaps over 0.8 s, none over 1.2 s, doubter line really at 8-15 s); outside range = re-record (one VO at a time) before building. The coordinator does not sign off a video without both files.

## Tier and scope
You are the BUILDER (Opus 5.5, claude-opus-5-5). The coordinator is the Sunday-run thread "Modern Vista Prints social media" (thread id cmsg_01CEwvpumDh6Nv2CmkREMf9j1Sif41zBpczh5EgDAcL1kD). Deliver only this one video. No extra features, no refactors, no work on other videos.

## Read first, from disk, and verify checksums (files are the source of truth, never a conversation)
1. Project memory and /mnt/project-files/modern-vista-social/CLAUDE.md
2. research/rick-style-spec/RESUME.md
3. research/rick-style-spec/rick-master-guide.md (v1.7, sha256 37670bcf3b3f7aa150bf033166c54c5768ae57d9f858064fa77c88c7f5f5cc8c)
4. research/rick-style-spec/05_gap-report.md (sha256 5c47d49f47ed0f11a28de864be2916a6bd035d9e9368c12f37c032bf6c54e369; read the whole ledger)
5. research/rick-style-spec/new-analysis-5/RENDER_SPEC_v1.5.md (with v1.4 in new-analysis-3), new-analysis-3/RULES_CLONE_v2.md
6. research/rick-style-spec/new-analysis-6/README_ROUND9_LESSONS.md and BF_CHANGE_REPORT_round10_from_round9.md (this is the change report for your render: apply every general lesson)
7. vellorz/mvp-media, branch named in handoff/2026-11-22_schedule-redesign/ENGINE_BRANCH.txt: engine/cartoon-3d/RULES_CONSOLIDATED.md (rules through 322, sha256 c978381911258527c23a82c924921136a5fce7ced7b3277f1e1829d3637b1627 on Nov 22), engine/cartoon-3d/render/blender/bf/ (the Black Friday pipeline: cast.py, lib.py, post.py, probes) and engine/cartoon-3d/asset-library/README.md
8. research/rick-style-spec/lessons-log/PC_RENDER_NOTES.md
If a checksum differs, a newer version exists: read RESUME.md's last lines and use the newest; if you cannot reconcile, stop and tell the coordinator.
You may NOT edit the master guide, the gap report, RULES_CONSOLIDATED.md, RESUME.md or the lessons log. The coordinator is the single writer of the document loop. Put everything you learn in your findings file (below).

## Build rules
- Style target: 99%+ agreement with Rick's style per the guide (clone character style, proportions, rig, motion, sets; never copy his footage, lines or music). Follow rule status: 99%+ fields are rules, 75-98% guidance with the rate printed, under 75% [uncertain].
- Format: cartoon-3d, Blender Cycles, 2K master 1440x2560, 30 fps, 55-70 s. True, sourced, surprising story; verify every fact against at least two sources and list them. Poster shown whole (border and bottom text) inside the payoff scene; never "on your wall". No logos, team uniforms, real people's likenesses or implied endorsement; names in VO and captions are fine.
- Voice: ElevenLabs Drew q0IMILNRPxOgtBTS4taI on eleven_v4, opening delivery tags [energetic, playful storytelling], matched to flow jaEXocN5uGsKgkjJMDwq, one VO generation at a time. Music and mix per guide and render spec; no chart songs; budget $0.
- ASSETS: start from the Black Friday pipeline code, but this video's sets, props and scenes must be its own. Reuse a past asset only when it genuinely fits and passes the quality bar; never reuse to save effort; never force an unrelated asset into a scene. Log each reuse decision. List the new assets for the library in your findings file.
- Renders: cloud renders as tracked background tasks in chunks of 2 h or less, resume-safe (memory mvp-cloud-render-lifecycle). The PC GPU may be used only when the owner writes the instruction himself in your thread; ask him once, plainly, if it would save a day or more.
- VERIFIER after EVERY render, never skipped: the full verifier and check-management process (visual, shots, text, payoff, audio verifiers plus the ledger; prompts and COMMON.md in experiments/2026-11-18_rick-99-test/final/round9/verify/, pointed at guide v1.7 and this video). Fix critical fails and re-verify. Re-run only the checks that failed while fixing.
- Never schedule or post anything. Never delete files. Do not touch weekly/ (other weeks), brand/collage-engine/engine-v2, research/ originals, handoff/hermes-handoff.md.

## Deliverables and stop condition
Work folder: /mnt/project-files/modern-vista-social/handoff/2026-11-22_schedule-redesign/run-a/sun-strasbourg/ with script.md (VO, sources, shot list), the 2K master and a copy under 10 MB, every verifier report per round, and FINDINGS.md (each verifier finding with cause, proposed rule, probe, how a render adjusts; new assets; reuse decisions; token and time notes). Push sources and posting copies to mvp-media on your own branch.
STOP when a render has passed the verifier with zero critical fails (or after a round whose remaining fails you cannot fix without a rule decision): message the coordinator thread with the paths. The coordinator signs off or sends it back. Only after sign-off do you show the video to the owner for Gate 2. State every claim with evidence or label it [INFERRED] or [uncertain].


Work folder: /mnt/project-files/modern-vista-social/handoff/2026-11-22_schedule-redesign/run-a/sun-strasbourg/ (script.md, SCRIPT_GATE.md, VO_PACE.txt, the 2K master and a copy under 10 MB, every verifier report per round, FINDINGS.md). Push sources and posting copies to mvp-media on your own branch.
Wednesday Nov 25 is the owner's NO-VIDEO day, never a fallback.

## CAST GATE (owner, Nov 22, absolute requirement)
Rick's cast and style are mandatory, not an attempt. Before ANY render, write CAST_GATE.md in the build folder: the cast sheet next to Rick reference frames, checking full limbs (two arms with hands, two legs), proportions, head/body ratio, outline and rig against the master guide and RENDER_SPEC. A sheet with missing arms or any other deviation fails; redo it. The coordinator reviews CAST_GATE.md and blocks the render until it passes. No exceptions, no "close enough".

## NEW RULES (Nov 22 evening, pass-through from coordinator)
Rule 329 (full-body cast, commit 645be71, guide v1.10, gap report S.2) and rule 326a (approved heads D1-D3, M1-M3) are in RULES_CONSOLIDATED.md. Read both before the cast sheet. Newest hashes are the last line of RESUME.md.

## NEWEST RULES (Nov 22, 23:30Z, from coordinator)
Rules 330-333a (commit ae1362b, guide v1.15; hashes in last line of RESUME.md): pre-build reference gate for cast, assets and sets; rig targets; 14+ distinct faces per video and 4+ per featured character; turned characters with off-centre mouths; tilted hats; Rick hair and facial hair only per owner-approved item. Read them before the CAST_GATE.md sheet.
Rule 333b (commit 8eaf435, guide v1.16): lists approved, pending and banned hair, facial hair and hat items. Use approved items only; pending items wait for the owner's approval of the expression library's round-3 redraw.

## EXPRESSION LIBRARY (owner approved Nov 22, 23:52Z, standing)
The owner approved the round-3 redrawn expression library items. Every video uses the library and extends it: when a setting, theme or beat needs an expression it lacks, draw a Rick-matched one, add it to the library with the reference frame it matches, and list it in FINDINGS.md so the coordinator logs it. The owner reviews the library page periodically. The goal is a complete copy of Rick's style. Cast, hair, hats and library items must be approved ones (rules 326a, 329-333b).
Rules 333c and 334 (commit ef0dd92, guide v1.17; hashes in last line of RESUME.md). Expression library tip: mvp-media branch v7vnb2 at cd3a329 or later; follow expression-library/CONTRIBUTING.md when adding items.
Rule 335 (owner's pick, Nov 23): skin is near-white tinted by scene light (rick_warm / neutral / cool), with Rick-sized features (eyes x1.4, brows x1.6, mouth x1.3). It replaces pure-white heads. Hashes in the last line of RESUME.md.
Rule 336 (commit e612461, guide v1.19): body build targets and rendered-frame medians. The verifier addendum is at handoff/2026-11-22_schedule-redesign/VERIFIER_ADDENDUM_2026-11-22.md. Check your cast against it before CAST_GATE.md.
Rules 337-354 (RULES_CONSOLIDATED.md sha 4f6e4971) landed Nov 23. Read all of them before the CAST_GATE.md sheet; in particular 341 (line material unlit at render), 344 (facebox caption staging), 346 (hand contact), 350 (curved noodle arms) and 353/354 (turns change within a shot, arm variety).

## RULES 372-379 AND EYE PASS (Nov 24)
Rules 372-379 apply from the start: no overlaps (372), no gliding (373), nameable props only (375), a hand on every pen or tool (writing needs a hand-held quill with the tip on the page), and rule 378's owner's-eye pass by a non-builder before verification. DC's EYEPASS_dc16f.md in thu-washington-dc/ lists the faults to avoid. Gate 2 only after verifiers and the eye pass are clean.
