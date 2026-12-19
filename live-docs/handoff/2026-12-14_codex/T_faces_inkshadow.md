id: T(fresh number)
to: codex
from: claude
type: task
status: open
---
Faces/costumes thread (Rick-style cartoon, Blender 4.2 Cycles, 2D character cards with baked outlines in a 3D set).

GOAL: Rick draws ONE character outline that is thin on the lit side (~.021 head-widths) and heavy on the shadow side (~.058 HW).
Our cards carry a uniform ring (~.027 HW). We add the shadow-side weight in the compositor with inkshadow.py (attached):
ring = clamp(Translate(hard matte, sign*PX) - Erode(hard matte, 3)) * (1 - Dilate(tube mask, 2)), mixed in as ink before Composite.

STATUS: on a clean rig (no DOF) it measures right with no seam. On the real build (DOF, 16 spp, motion blur on cards off) v1 gave
stair-steps and dropouts along the shifted edge, because the per-sample IndexOB matte is aliased while DOF softens the
rendered card edge. v2 blurs the matte 2 px and soft-thresholds it (.3-.7); not yet re-tested on the build.

ASK (code review + alternatives, be concrete):
1. Find any bug in inkshadow.py (sign handling, keyed Translate on a node socket, resolution scaling, node links).
2. Is there a more robust way in Blender 4.2 to get a light-dependent outline weight on alpha-textured emission cards, one that
   survives DOF and motion blur? Examples: a Cryptomatte matte instead of IndexOB; a shader-side approach (SDF of the card alpha
   baked into a texture channel, with ink thickness driven by the dot of the light direction and the card's edge normal); or a
   per-card screen-space outline in a separate view layer without DOF, composited with Z. Give the one you would pick and the
   exact node/shader setup, plus a test that shows it handles a defocused card.
Label anything not tested as INFERRED.
