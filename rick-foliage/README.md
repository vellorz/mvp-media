# rick-foliage
Plants built like Rick's (owner, Dec 22: "a lot of our bushes are simply green circles"; must hold for all future videos).
Rick crops stay private (mvp-bridge claude/project-thread-08p9yu research/rick-set-look/catalog); none are in this repo.

- `rick_tree.py` tree, bush, hedge, street_tree, cypress, far_tree_mesh, tuft_mesh, grass, sway. Replaces the older file of the same name (same tree() / bush() calls). Use it for every new set.
- `foliage_pass.py IN.blend OUT.blend` swaps plain plants in a finished set or journey blend, about 20 s. Run it BEFORE the light pass and shadowfix; a second run does nothing.
- `foliagecheck.py BLEND [CAMERA ...] [--frames 1,60]` fails green balls and cones, a flat green sheet near the lens, and background trees used too close. About 10-20 s a frame on a journey blend.

What Rick does: near plants are lumpy clumps of leaf-sized pebbles, lime in sun, near black below, with loose six-sided leaves and thin sprigs;
street trees are mossy puffs on thin stems; only distant shrubs are plain lumps; near grass is real blades, dark root to yellow-green tip.

Tested (Dec 22): gate_GATE and street_RIVER (occupu @1c24c10), J1_out (db4ph9 @aec88cb). The old gate and J1 fail the check, the swapped ones pass;
setcheck collisions and floating props 0 on the gate. Setmatch on four gate views: 0 FAIL (before the last bush and clearance fixes).
Not tested: sway in a moving clip (measured only: median drift about 1 cm over 60 frames, tips up to 7 cm), hedge and street_tree in a real set, night light.
