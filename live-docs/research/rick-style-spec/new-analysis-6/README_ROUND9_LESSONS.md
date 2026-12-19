# Round 9 (bf13) lessons for every future render (written 2026-11-21, BF thread)
Round 9 approved at Gate 2 with one known fault (37 s double zoom: S11 crane end + S12 push-in across the join, frames ~1105-1127). Not fixed in that video.
Read, in this order, with the render docs (RENDER_SPEC_v1.5.md, RULES_CLONE_v2.md, guide v1.6):
1. mvp-media engine/cartoon-3d/RULES_CONSOLIDATED.md, section "Round-9 lessons": rules 306-322 (each: cause, rule, probe, how a render adjusts). [C] = critical: 306 no double push across a join, 308 ink stays dull plum, 316 no blank back over 12 f, 317 no flat near-black band, 318 slow drift is a move or a declared hold.
2. new-analysis-6/BF_CHANGE_REPORT_round10_from_round9.md (this folder copy): round-10 build list.
3. Gap report entry R (05_gap-report.md): measured scorecard, 105/117 rubric rows, 24 of 41 measures in range.
Tool lessons: bedcheck.py/sfxcheck.py must average stereo channels (ffmpeg -ac 1 reads +3.01 dB hot; fixed in repo, rule 322); soft cuts of 7-8 f are not seen as joins; run post probes on every render (rule 321, six probes still to be written: joincheck, camlanding, ink sampler, black-share, poster brightness, tracker-threshold camstill).
Posting: round 9 scheduled Sat 2026-11-21 on all five platforms. Scheduled tasks still paused; they get the guide only when the owner says so.
Where these lessons are NOT yet folded in: guide v1.6 text (append-only; the Rick analysis thread carries them into its next loop).

## PC render-side lessons (reported by the PC session; not independently verified by the cloud thread)
- Shot clips overlap by 4-12 frames at every boundary (S11 ends 1125, S12 starts 1114). Assembly must trim each clip to its own frame range unless the overlap is a deliberate dissolve; a likely contributor to the 37 s double zoom (compare rule 306).
- Before a render, check free RAM (>= 5 GB). bf13 crashed at texture load ("Malloc returns null") while a Hermes router python used ~6 GB; a restart fixed it.
- Blender can hang after ALL_DONE and hold the GPU: the chain must stop it once the log shows ALL_DONE (chain.ps1 does).
