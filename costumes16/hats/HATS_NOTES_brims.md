# C16 brimmed 3D hats (fork H2, Dec 7 2026 ~20:30Z)
Module `hats_brims.py`: `fn(name, D)` -> object, origin = band bottom centre, +Z up, front -Y; parts parented. Built on `hat3d_base` (lathe + edge split, smooth). Ink = hatrig Freestyle (hull kept on but turned off by the rig).
Render: `blender -b --python hatrig.py -- hats_brims <fn> out.png front|q <seat>`. Sheet: new-analysis-16-costumes/hats/c16_hats_brims_vs_rick.jpg (Rick crop | old 2D card | 3D front | 3D q), v3 after 3 passes.
Dims are by eye on Rick crops (+-0.05 D), INFERRED. Colours sampled sRGB from the crops (code converts to linear).

| hat | Rick source | dims (D) | colours (sRGB) | seat (drop of band bottom under head top) | still differs |
|---|---|---|---|---|---|
| bowler | #03 14.3 s, #23 24.5 s | dome 1.0 wide, 0.54 tall; brim 1.48, sides up 0.15 | felt (20,18,22) glossy, band (104,102,110) | fitted 0.32 | Rick's always tilted ~15 deg on the head; ours reads slightly grey from sky reflection (coat 0.25) |
| tophatw | #23 20.8 s | crown 0.84-0.88 wide, 0.72 tall; band 0.11; brim 1.30, sides up 0.14 | white (240,238,232), band + brim near-black | fitted 0.32 | Rick's crown flares a little more at the top |
| porkpie | #05 0.3 s (PERCHED, G130) | brim 0.66, crown 0.48 wide, 0.21 tall, telescope dent | crown (112,72,44), cream band (228,208,160) 0.03-0.10, brim (104,70,46) | perched 0.07 | Rick's crown is a touch taller and the dent rim darker |
| ranger | #23 1.8 s | crown 0.74 wide, 0.36 tall, soft crease; brim 1.80, sides up 0.09 | felt (122,96,58), band (70,52,34), light edge (196,170,120); gold lamp badge + white lens | fitted 0.32 | Rick's brim has a brighter white edge glint line |
| sheriff | #24 22.3 s | crown 0.72 wide, 0.42 tall; brim 1.60, sides up 0.16, front dip | felt (118,78,46), band (62,40,26); gold aviators with amber lenses on the crown front | fitted 0.32 | Rick's glasses are bigger and sit tilted on the brim; crown dent shallower in ours |
| straw | #05 17.8 s | crown 0.64 wide, 0.34 tall; brim 1.92, rim droops; band 0.13 two blues | straw weave (238,208,116)/(196,156,70), band (40,100,196) + (110,170,232) | 0.12 (brim near head-top level) | Rick's band is taller (most of the visible crown) and his weave is coarser; strands thinner in Rick |
| bucket | #11 7.3 s | crown 1.04 wide, 0.52 tall; brim slopes down to 1.64 | cloth (124,134,52), band (78,84,36), 5 glossy lures (blue, green, orange-red, pink, orange) + white hooks | 0.36 (brim at the brows) | Rick's lures sit more on the band and are bigger; brim slope steeper |
| cowboy | #07 10.0 s | crown 0.54 wide, 0.47 tall, crease + front pinch; brim 1.84, tips up 0.14 | felt (232,212,160), edge (246,232,196), under (196,170,120), band (150,106,62) + light stripe | fitted 0.32 | Rick's crown has two clearer humps; brim more upturned at the tips. Replaces hat3d_base.cowboy (navy felt, hatching artefacts) |

All: Rick lights from screen-left (C16 shade study); the rig matches. Brims use EDGE_SPLIT 48 deg so the edge reads crisp.
