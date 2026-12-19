# Brief: extra video for Tuesday Nov 24 2026 — Cape Cod (slug: tue-cape-cod)
Poster: /mnt/project-files/modern-vista-social/handoff/2026-11-22_schedule-redesign/posters/Cape Cod, Massachusetts.png (shop design 0454, Heritage Classic family). Etsy link for post text: https://www.etsy.com/shop/ModernVistaPrints?search_query=cape+cod
Target slot: Tue Nov 24, YouTube 4 PM, TikTok 6 PM, Pinterest 6 PM, Instagram and Facebook 7 PM Central. If it is not through the verifier and Gate 2 by then it slides to the next free day (Wed Nov 25 is free). Never rush, never lower the bar.

## Story (trend: Thanksgiving, Thu Nov 26; coordinator's outline from memory = [to verify], you confirm every fact)
The Pilgrims did not land at Plymouth Rock first. In November 1620 the Mayflower, aiming for the Hudson, anchored at the tip of Cape Cod (today's Provincetown Harbor). They signed the Mayflower Compact on board there, spent about five weeks exploring the Cape, dug up and took buried corn at what is still called Corn Hill (Truro), and had their "First Encounter" at the beach that still carries that name (Eastham). Only in December did they sail on to Plymouth. And the rock: no one wrote a word about Plymouth Rock until 1741, 121 years later, when 94-year-old Thomas Faunce pointed it out. Deadpan angle: America's most famous landing spot was the second stop. Pivot: the Cape Cod poster inside the payoff scene.
Treat the Wampanoag people with respect and accuracy; no caricature. Generic Pilgrim figures, no real likenesses.

## Tier and scope
You are the BUILDER (Opus 5.5, claude-opus-5-5). The coordinator is the Fable thread "Redesign weekly video schedule" (thread id cmsg_01CEwvpumDh6Nv2CmkREMf9j1Mju5nuj1gYPaeeTJSPXoe). Deliver only this one video. No extra features, no refactors, no work on other videos.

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
Work folder: /mnt/project-files/modern-vista-social/handoff/2026-11-22_schedule-redesign/extra-videos/<slug>/ with script.md (VO, sources, shot list), the 2K master and a copy under 10 MB, every verifier report per round, and FINDINGS.md (each verifier finding with cause, proposed rule, probe, how a render adjusts; new assets; reuse decisions; token and time notes). Push sources and posting copies to mvp-media on your own branch.
STOP when a render has passed the verifier with zero critical fails (or after a round whose remaining fails you cannot fix without a rule decision): message the coordinator thread with the paths. The coordinator signs off or sends it back. Only after sign-off do you show the video to the owner for Gate 2. State every claim with evidence or label it [INFERRED] or [uncertain].

## CORRECTION Nov 22 02:30 CT (coordinator; replaces the fallback sentence in line 3)
Wednesday Nov 25 is the owner's NO-VIDEO day and is never a fallback. If the target slot is missed, the video does not move on its own: Detroit may share Tue Nov 24 with Cape Cod at slots 4+ hours apart if it clears Gate 2 by then; otherwise either video is held and the coordinator thread asks the owner for a day. Thu-Sun belong to the Sunday run. Never rush, never lower the bar.
