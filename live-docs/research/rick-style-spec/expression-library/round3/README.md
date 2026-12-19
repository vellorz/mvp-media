# Round 3 rig benchmark (Nov 22 2026, from owner's 5:28 PM CT review of round 2)
Code: vellorz/mvp-media branch claude/project-thread-v7vnb2 commit 5d8d84e (engine/cartoon-3d/render/blender/det/: expressions.py, cast.py, lib.py, benchsheet3.py).
Sheet: benchmark_r3.jpg (ours, then Rick crops from ref-crops/). Rebuild: python3 benchsheet3.py ref-crops/ out.jpg

Owner verdicts on round 2 -> what changed
- Approved unchanged: pencil, chevron, curled, walrus, toothbrush, droop, whitebeard, stubbledots, sidepart, topknot, beanie3d, turned faces, off-centre mouths (pixel-identical to round 2).
- Redrawn: goatee (Rick #25, hangs past the chin), king (Rick #17: curled thin moustache + long narrow goatee), fullbeard (Rick #22 soldier; old ref was a masked robber),
  bowl (#09), bangs (#12), spiky (#08), curly (#02), cowlick (#11/#13: full hair + rising strand), messy (#13), tophat3d (#23), cowboy3d (#07), flatcap3d (#03), trucker (#24), bowler3d (#03/#23).
- Removed (BANNED, code ignores them): sideburns, afro.
- Hats: hair is erased above every hat3d brim and kept only hugging the side of the head, as in Rick.
- More turn variety: per-face extras tokens lookL/lookR (turn + mouth same side), mouthL/mouthR/mouthC, tiltL/tiltR (head tipped 8 deg).

Builder notes
- Tall items get a taller head texture: expressions.pads(c) -> (top, bottom) px (tophat/cowboy 256 top, bowler 128, spiky 128, cowlick 160, curly 64; goatee/king 128 bottom, fullbeard 160). lib.char() makes the face card taller by the same ratio so the head does not move. Any tool that assumes head textures are square must use pads().
- Known gaps: Rick's full beard hangs a little further; Rick's cowboy brim is wider than our 1024 canvas allows; spiky locks still a touch more regular than Rick's.
