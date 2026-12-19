# Render-readiness estimate: movement, actions, faces, camera, sound (gap thread)
Stamp 2026-12-08 04:27Z. Based on READINESS_AUDIT_2026-12-08.md (01:30Z, one reader) plus the work since: rickpack (G165/G169), camplan (G166), sound167 (G167), shot168 (G168/G170), G171 mouths. Estimates are judgement, not measurement.

| area | today's production build (rvk6w) | with rickpack + sound167 + face2 wired | what still separates us from Rick |
|---|---|---|---|
| movement | 50 % | 65 % | per-kind action cards exist for the teacher only; seated and hunched poses read stiff |
| actions | 35 % | 55-60 % | VERB609 is hand-keyed; planner classes now exist but hit ~1/2 on blind sets; sit, tool-use body still miss |
| faces | 45 % | 70 % | (faces thread owns this now) face2 + face life + rule 635 (no lip-flap on narration) |
| camera | 40 % | 60-65 % | per-action table in camplan; shot pattern planner only beats a baseline on cut-or-not (G170) |
| sound | 35 % | 60 % | cue planner and SFX levels built and gated on a test mix, never heard in a full video |
| overall (my areas) | ~40 % | ~60-65 % | |

What closed tonight: one switch (rickpack) wires faces152 + face life + react + gestures + action recipes + Rick's per-action camera, with 6 known traps that now stop the build with a fix hint; integration shot v2 beside Rick #02 reads close on structure, prop show and push timing. Sound planner gives Rick's 4-5 cues and SFX levels. Rule 634 (camera only where Rick moves it), 633 (faces) approved; 635 (no mouths on narration) on a card.

Top remaining gaps by visible impact:
1. Production build does not use rickpack/camplan/sound167 yet (wiring, ~1 day in the Reykjavik thread).
2. Shot structure: Rick uses ~2.6 framings per sentence, mostly by camera moves; our planner is unvalidated (G168/G170).
3. Action bodies: sitting, hunching over work, kneeling read wrong; cards only for the teacher.
4. Mouth flapping on narration (rule 635 card).
5. Eyelines: ours ~90 % to the lens, Rick ~55 %.

Recommendation: start rendering now, but as a 20-30 s PILOT through rickpack + sound167 in a real Reykjavik set, judged beside Rick, before any full 2K render. A full video tonight would land near the left column; a pilot is the fastest way to find what only a real scene shows (G163 found 13 breakages no solo test did).


Update 04:45Z:
- G172: action cards now build for every character kind (no longer teacher only). Also fixed a rickpack bug that made sit play the stand-up move.
- G173: shot planner v3 failed a third blind test. For framing, use the simple Rick default instead (about 3 framings per sentence, mostly camera moves, start and end on M; INFERRED).
- Estimates unchanged: about 40 % today and 60-65 % once wired. Gap 3 (action bodies) is now smaller.
