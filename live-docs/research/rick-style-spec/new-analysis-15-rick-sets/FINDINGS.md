# Rick's backgrounds and sets: how they look and how to make them (thread "Copy Rick's backgrounds and settings", Dec 7 2026)
Owner, Dec 7 06:02Z: "the backgrounds and settings ... look kind of semi-realistic, almost even hyper-realistic in some scenes ... understand how to make it so you can actually copy that style directly, almost perfectly."
Research only: no video renders. Rick frames are private reference (this folder only, never the public repo).
Evidence labels: MEASURED (number + tool), INFERRED (my eye, confidence), UNKNOWN. One reader/tool unless stated; Antigravity T025 is the second measurer (queued, bridge 0b4d813).
Rule block reserved for this thread: 650-669, proposals named SET1.. (coordinated with "Close every gap to Rick's style").

## S1. Two eras of sets. The owner's target is the newer one (INFERRED 95 %, confirmed by T018 and the extension run's tiers)
- Videos #01-#19 (and #26-#33 partly): stylised painted sets. Saturated purples and oranges, ink or dark-shade lines on walls and props, painted gradient skies with cartoon cumulus, low-poly terrain (see census sheet of 03/10/13/17 in sheets/).
- Videos #21-#25 (Antigravity also puts #26-#27 here, "PBR diorama, 0 px set ink"): semi-real 3D. Thousands of real grass blades, sculpted rock and real wood, clean car paint and chrome, rain, fog with light cones, light shafts, wet roads, a moon disc in a soft night sky, warm fire pools. This is what the owner calls "semi-realistic, almost hyper-realistic". The owner's Dec 6 decision is to aim at the newest five.
- Consequence: the T013 Part A surface census behind rule 589 ("painted sky, no photo surfaces near the lens") sampled 11 older videos and only #23 of the newer tier. 589 describes the older tier. On the newer tier it is partly wrong: ground near the lens is often real-looking 3D (grass blades, gravel, rock), and #22 shows large realistic clouds.

## S2. Census of the newest five (INFERRED, one reader, 124 frames, one every 2.5 s; sheets census/census_21..25.jpg)
| video | places | light / time | sky when seen | ground near lens | foliage | atmosphere | realism of set (1-5) |
|---|---|---|---|---|---|---|---|
| #21 dashcam | highway, suburb lawn, car interiors, office with skyscraper window | day 9, dusk 4, night 3, rain 7, interior 2 of 25 | saturated blue gradient + small puffy stylised cumulus; dusk purple-to-pink gradient; storm grey | asphalt with clean painted lines, bright 3D lawn | stylised round trees, roadside forest band | headlight bloom, rain streaks, dashcam HUD | 3-4 |
| #22 rockets | fort wall yard, grass field, workshop, valley army | day 23, golden/rain night 4 of 27 | deep blue with big soft white cumulus (the most "photo-like" sky of the five) | dense photoreal grass blades, stone plaza tiles | grass almost everywhere; valley of green hills with terrain auto-material | sun glare, dust clouds, aerial haze on mountains | 4 |
| #23 mine | mine tunnels and office, mine mouth | interior lamp 20, day 3 of 24 | blue, small clouds (exterior only) | 3D gravel and rocks, rails, dirt | none | lantern pools, dust in light shafts, warm low-key | 4 |
| #24 tree | roadside tree, prairie road, town, cruiser, night rain | day 15, night rain 7, other 2 of 24 | pale blue with small puffy stylised cumulus; one sun with radial shafts | asphalt with painted lines, 3D grass verge, mown lawn | big stylised tree with chunky card leaves, prairie fields to the horizon | rain, fog with headlight cones, sun shafts | 3-4 |
| #25 bomb | night camp, tent interior, fields | night 20, tent 3, day 1 of 24 | night blue with soft clouds and a big moon disc | smooth dirt, dry grass tufts | dry grass tufts | fire pools, smoke column, blue fog on distant domes | 3-4 |
Shared traits (INFERRED, 5 of 5 videos):
1. Exteriors dominate (about 70 % of frames incl. car shots), but 20-80 % of a video can be night, rain or interior. Every video has at least one dark/atmospheric act.
2. Distance always hazes out: horizons are pale and low-contrast, far hills lose saturation (aerial perspective).
3. Light sources are part of the picture: headlights, lanterns, candles, fire, marquee bulbs, sun disc, moon disc, all with soft bloom halos.
4. Ground near the lens is the most "real" thing in the frame: grass blades, gravel, rock, wet asphalt.
5. Props and vehicles are clean, slightly simplified real objects (stylised PBR): correct proportions, glossy paint, chrome, wear marks, no ink.
6. The characters stay flat 2D cards; the set never adopts their drawing style.

## S3. Foliage in frame (MEASURED, one tool: data/envmeas.py, 1 fps, 540x960; "foliage" = green-hued, textured pixels)
| | mean foliage share of frame | frames with > 10 % foliage |
|---|---|---|
| Rick #22 / #24 / #21 | 8.5 % / 6.4 % / 4.6 % | 37 % / 22 % / 15 % |
| Rick #23 / #25 (mine, night) | 0.2 % / 0.3 % | 0 |
| Rick older #03 #10 #13 #14 #17 | 0.3-1.5 % | 0-4 % |
| ours sth8, rvk4c, cc_r6d, nb_r4c | 0.1-0.7 % | 0-2 % |
Rick's newest day exteriors put real-looking grass or leaves into about a fifth to a third of all frames; none of our videos does. This is the single most visible "semi-real" ingredient.

## S4. Whole-video look by tier (MEASURED earlier, gap audit data/look_per_video.csv)
Newest #21-#25: luma .40-.54, colourfulness 44-77, texture 3.6-10.4 (mine #23 10.4), edges .05-.11. Older #01-#19: luma .42-.75 (median ~.65), colourfulness 56-92. The newer tier is darker, less candy-coloured and more detailed.

## S5. How the newest sets are probably made (INFERRED)
Real-time game engine render, most likely Unreal Engine 5 (confidence: real-time engine of some kind ~85 %; UE5 in particular ~65 %; Blender EEVEE ~15 %; offline path tracing like our Cycles ~10 %). Tells:
- Volumetric fog that catches headlight cones in rain (#24 46-51 s) and dust in mine light shafts (#23): typical engine height fog + volumetric lights.
- A sun with radial god rays and streaks (#24 33.8 s): engine light-shaft bloom.
- Huge foliage counts with wind (#22 grass fields, valley of thousands of soldiers as instances): engine foliage/instancing.
- Terrain with a slope auto-material (grass on flats, rock on slopes) and heightmap stepping on far mountains (#22 46 s).
- Heavy, smooth bloom on every emitter (marquee bulbs, headlights, moon).
- Soft, noise-free global illumination in dark interiors with many small lights (#23, #25 tent).
- Sets are kitbashed from asset packs (cars, trees, crates, rocks, rails) plus engine landscape and sky, with 2D character cards placed in 3D (they cast shadows into the set).
AI-generated background plates are UNLIKELY (~5 %): the same hub set is seen from 5-8 consistent angles with correct parallax and the same props in the same places (G63), which image or video generators do not hold across a whole video.
What this means for us: everything Rick does here can be done in Blender, but Cycles is slow for fog and grass; EEVEE Next (Blender 4.2, already installed) renders this kind of look much faster. A full switch to Unreal Engine 5 is possible on the 3070 but is a pipeline change for the owner to decide (not proposed now).

## S6. Test sets built tonight (cloud Blender 4.2 Cycles CPU, 540x960, research stills only; sheet sheets/tests_ABC_round1.jpg; kit kit/rickset.py + test_*.py)
Each test copies one Rick frame's set (never its pixels): same kind of place, camera, light and materials. Numbers: gap-audit lookone.py.
| test | Rick frame | luma | p2 / p98 | saturation | colourfulness | texture | verdict |
|---|---|---|---|---|---|---|---|
| A12 roadside | #24 0.5 s: .509 | .527 | .19 / .77 (Rick .19 / .88) | .34 (.32) | 47 (44) | 4.5 (7.5) | colour, light and haze match; grass reads right; sky and detail short |
| B3 night camp | #25 20 s: .269 | .267 | .04 / .74 (.10 / .80) | .36 (.37) | 34 (38) | 2.6 (3.8) | light, colour and fire pool match; set has a third of Rick's dressing |
| C6 mine | #23 6.5 s: .349 | .299 | .15 / .76 (.09 / .84) | .79 (.58) | 63 (66) | 3.8 (14.2) | palette right; Rick's rock relief and prop density far richer |
What worked (recipes, all CC0 or procedural):
- GRASS: geometry blade clumps (about 22 tapered, curved blades, 0.25-0.85 m, dark root to light tip, 50 % translucent so backlight glows), scattered at about 26 clumps per m2 in verges and 7-12 per m2 at edges and in the foreground. Rick's verge edge is ragged, not a hedge.
- EXPOSURE: Rick's day frames are bright (luma ~.5) with vivid greens but a pale sky, so whole-frame saturation is only ~.33. Lowering saturation globally is wrong (tested: greens die); keep greens vivid and make the sky and haze pale.
- HAZE: mix toward a pale sky colour by distance (60-2500 m) so the horizon washes out.
- NIGHT: calm dirt ground, one strong warm point light at the fire (1600 W at 0.55 m) making a wide pool, a weak cool moon key (0.35), a plum-blue gradient sky, an emissive moon disc with soft glow, dark blue haze on far shapes.
- INTERIOR (mine): warm, saturated, low-key (luma ~.3, colourfulness ~65), one hard warm key from above plus small practicals; rock walls are big sculpted plates with thin dark cracks and fine sandy grain, NOT a photo-scanned texture (the photo rock_face looked wrong: red mottling, no plates).
What did not work yet:
- SKY: Rick's #24 clouds are soft, grey-bellied, layered (volumetric-looking). Our flat cloud cards look pasted; a photo HDRI sky (test A10h) looks too photographic and too blue. Next: softened HDRI (blurred, desaturated, re-tinted) or Blender volumetric cloud shapes.
- DETAIL: Rick's sets carry about 1.5-3.7x our texture/edge detail, coming from (1) many props at every depth, (2) strong 3D relief lit by a hard key, (3) fine material grain. Our primitive tests are too empty; real sets need kitbashed asset packs.
- Crate/wood colours went cream under strong fill: Rick keeps wood mid-brown with readable boards.

## S6b. Round 2 (Dec 7 06:30-08:10Z): sky, EEVEE, kitbash, rain (cloud CPU, 540x960)
| test | Rick frame | edge | texture | luma | p2 / p98 | sat | colourful | verdict |
|---|---|---|---|---|---|---|---|---|
| A13 roadside, soft HDRI sky, Cycles | #24 0.5 s: .078 / 7.5 / .51 / .19-.88 / .32 / 44 | .057 | 5.2 | .48 | .16 / .70 | .37 | 50 | sky now reads like Rick's soft layered clouds; still a touch blue; detail short |
| A13e same scene, EEVEE Next | same | .069 | 4.9 | .46 | .13 / .70 | .38 | 48 | looks almost identical to Cycles (sheet tests/roadA13*.jpg) |
| D9 rainy dusk road, EEVEE + volumes | #24 47.5 s: .027 / 7.4 / .33 / .16-.72 / .20 / 21 | .028 | 7.0 | .32 | .065 / .75 | .12 | 13 | layout, wet road, tail-light reflections, tree, stratus right; too grey and blacks too deep (Rick lifts blacks with fog to p2 .16); glow is a thin road reflection, Rick's is a wide fog band |
Recipes learned:
- SKY (day): blur the HDRI (sigma ~2 px at 2k) and pull its saturation to ~0.7, show THAT to the camera while the original HDRI lights the scene (kit/softsky.py + test_road.py "soft:<name>:<rot>:<bg>"). Beats cloud cards and raw photo HDRIs.
- SKY (storm): procedural stratus in the world shader (noise stretched 1.6/1.6/14 on the view direction, thresholded to dark ragged bands, faded near the horizon) reads like Rick's layered storm deck (test_rain.py).
- EEVEE vs Cycles: same look on test A; cloud software GL is slower than Cycles (81 s vs 20 s), GPU timing pending on the PC A/B.
- EEVEE VOLUMES: the froxel grid stretches far froxels, so height fog leaks into the sky and turns it white. Keep the volume near (volumetric_end ~400 m), height falloff ~5 m, density ~.002, tiny in-scatter emission; put the far horizon haze in the compositor mist and the horizon glow in the world shader. Unreal's exponential height fog is analytic and does not have this problem (a likely reason Rick's fog looks so clean: INFERRED).
- KITBASH (B5): Poly Haven props raise detail, but only at the right scale and camera distance; B5 framed too close and over-lit, so B3 stays the colour reference.
- Rick's rain is small, short, low-contrast streaks plus fine dots, densest near the lens.

## S8. UE5 vs Blender A/B (owner approved 06:42Z; PC RTX 3070 at 170 W, 1080x1920, one frame of the #24 47.5 s rainy road)
UE 5.8.4 on D:\Epic Games\UE_5.8; project D:\AI\ue5\proj\RickTest.uproject; scripts kit/ue_test_rain.py (bridge branch claude/project-thread-uo8zb7). 
| renderer | render time | whole run | look vs Rick (luma .33 / sat .20 / colourful 21) |
|---|---|---|---|
| Blender Cycles 128 spp | 31.8 s | same | luma .42, sat .10, colourful 13.5: layout right, too grey and bright, sky too pale |
| Blender EEVEE Next 64 spp | 66 s incl. first shader compile | same | luma .31, sat .15, colourful 14: closest so far |
| UE5 Movie Render Queue (8 spatial samples) | 3.4-11.7 s | ~48 s incl. editor start + building 623 actors | round 1: luma .46, sat .53, colourful 85 (orange SkyAtmosphere sunset, exposure blown). Iter 5: luma .31, sat .29, colourful 18 but p2 0.00 (black shadows, no sky light), glow fills half the frame; tuning continues |
UE5 pipeline lessons (for any future UE build): unreal.Rotator(roll, pitch, yaw) order; a commandlet (-run=pythonscript) never renders (black/sun-only, 748 s); run the full editor with -ExecCmds="py script.py" (not -ExecutePythonScript, which quits before MRQ finishes) and poll for the PNG; MRQ executor callback reports success=False even when the PNG is written; plane basic shape = 1 m at scale 1; fog density 0.035 whites out the frame (use ~0.0004-0.02 with height falloff).
Early read: UE renders a frame several times faster than Cycles on this card, but the look must be matched first; Blender EEVEE already sits closest to Rick's numbers.

## S9. Depth of field (Dec 7 08:30Z): first read WITHDRAWN, open question
First pass used the 78 census stills, but those are 270x480. A defocus of 2-4 px at 1080 is under 1 px at that size, so the tool could not see it: the "deep focus, 0/78 soft" read is withdrawn.
Second pass on the 10 full-resolution Rick frames I have (1080x1920, normalised tile sharpness = fine/coarse detail, 48 px tiles, bgs/blurmap.py): far third vs near third .31-.46 vs .34-.55; soft tiles 3-14 %. Two frames (#21 12 s, #22 8 s) show a softer far band (.31-.35 vs .46-.55 near), the rest are even. By eye (#22 8 s castle wall behind the gate) the background is only slightly soft. Read: Rick uses MILD depth of field; backgrounds stay readable.
Conflict to check: rule 570 (G21) says the background reads about a third as sharp as the subject, from p90 |Laplacian| top band / centre band. That proxy also drops when the top band is plain sky or a plain wall (content, not blur), so it may overstate Rick's blur. Not proposing any change until a content-normalised measure runs on 1080p frames from more videos (next: ask the PC to pull ~40 full-res frames from #21-#25 after the A/B, then rerun).

## S10. Second measurer: Antigravity T025 (84 shots, #21-#27, 1080p mid-shot frames; full text data/T025_antigravity_sets_census.md)
Where both readers agree (my S2/S3/S5 census + T025), now two-measurer GUIDANCE:
- Sets are stylised PBR, not photo-real: ground stylised PBR 69 %, 3D blade-grass scatter 23 %, painted-flat 1 %, photo-real 0 %; walls stylised PBR 92 %; realism median 4/5 (both readers: "semi-real diorama").
- Sky: no photo HDRI look (0 %); stylised puffy cumulus 25 %, soft volumetric-looking clouds 21 %, night + moon disc 6 %, overcast 6 %, no sky 42 %. Visible sky median 25 % of frame when present.
- Grass: present in 25 % of shots; where present it covers a median 18 % of frame (3-45 %). Tapered stylised 3D blades that sway, NOT scanned Megascans clumps (85 %). Trees = grooved sculpted bark + clumped leaf-card canopies.
- Haze none 55 % / light 38 % / strong 7 %; bloom light 48 % / heavy 13 %; volumetrics in 26 % of shots (dust 11, shafts 7, rain 6, fog in light 5).
- DEPTH OF FIELD: none 90.5 %, background soft 9.5 % (macro prop inserts, a close-up, office window), never strong. Matches my full-res read (S9: mild, mostly none). This conflicts with rule 570 (background ~1/3 as sharp) -> amendment proposal SET-DOF.
- Lens effects: none 98 % (no chromatic aberration, no anamorphic streaks, no motion blur on 3D moves).
- Lens wide 61 % / normal 31 %; camera eye 52 % / waist 25 % / knee 8 %; key light from the side 58 %.
- Practical lights median 2 per shot (night/int sets carry lanterns, bulbs, screens).
- Character scale: ~0.95x a sedan's height, ~1.05x a fence post, ~0.70-0.75x a door, ~0.35-0.50x a castle wall.
Where the readers DISAGREE: the engine.
- Me (S5): real-time engine ~85 %, UE5 ~65 %.
- T025: Blender Cycles (or Cycles + EEVEE) 75 %, UE5 15 %, Unity 10 %. Tells: no TAA/TSR ghosting on fast cars and thin limbs in 30 fps bursts; exposure locked through a huge fireball (no eye adaptation); true refraction in a #27 ice crystal and no shadow-map stair-steps on tiny bolts; isotropic Gaussian glare like Blender Fog Glow; no foliage LOD pop-in; stylised grass/trees/fields from a shared in-house library, not Megascans.
- My read of their tells: most also fit UE5 rendered offline through Movie Render Queue (accumulated samples remove TAA ghosts; exposure set manual; path tracer or hardware RT gives refraction). So the engine is UNRESOLVED (about even). What both readers agree on is the look, and the look is reachable in Blender: that is what the A/B in S8 tests in practice.

## S7. Next research steps (picked by me, in order)
1. DONE (S6b): softened HDRI sky.
2. Detail: kitbash Poly Haven props into test B/C until texture and edges reach Rick's frame.
3. DONE look (S6b); GPU timing in the UE5/Blender A/B (S8).
4. DOF: open (S9); rerun on 1080p frames from the PC.
5. DONE (S10): T025 folded.

## S11. Props: stylised, not scanned (Dec 7 09:00Z, test C7/C8)
- C7 kitbashed Poly Haven scanned props (wooden_crate_02, tree_stump_01): they read too photographic and too dark next to Rick's clean props (matches T025: photo-real 0 %). Rejected.
- C8 procedural stylised crates (rickset.pine_mat + stylised_crate: light pine, soft wave grain, dark grooves between boards, darker corner battens, bevels, stencil label "CANDLES / 40 LBS"): read like Rick's #23 crates at a glance. Texture 4.9 (Rick frame 14.2), colourfulness 62 (66), luma .29 (.35).
- Cave relief: four stacked displacements (big Voronoi chunks, clouds lumps, 0.28 plates, fine grain) give lumpy rock; Rick's walls still have bigger folded sheets and darker grey-brown shadow sides. Next: model walls as a few large folded sculpt sheets, cooler shadow colour.
- Recipe: props are clean stylised PBR built from simple parts with crisp bevels and painted wood/metal materials; scans only for far background clutter, if at all.

## S12. Graphic design inside the frame (Dec 7 09:30Z; one reader, census sheets #21-#25 by eye, 123 stills)
Area split agreed with the gap thread: sets thread owns sets/environment, in-frame graphic design and place transitions.
| video | stills with readable graphics/text | what they are |
|---|---|---|
| #21 | ~5 / 25 | green highway gantry sign; "DAYS SINCE ..." desk counters that change 2 -> 0; dashcam HUD (REC dot, date/time, MPH) only in the dashcam POV shots |
| #22 | ~6 / 27 (no words) | heraldic banners with a tiger crest, painted shield emblems |
| #23 | ~8 / 24 | crate stencils "CANDLES 40 LBS", carved wooden "SURE THING MINE" sign, $100 bill, wall calendar "1909 SEPTEMBER", "FIRECRACKER" label |
| #24 | ~12 / 23 | "DAYS SINCE LAST CRASH 7" board, bulb marquee arrow "(DON'T) HIT THIS TREE" (the running gag), "TREE TOWING" sign, "TARGET FIXATION" gantry, SHERIFF door decal |
| #25 | ~3 / 24 | camp banners/flags with crests |
Read (INFERRED, one reader):
- Every word on screen except the caption is DIEGETIC: printed, painted, carved or lit on a 3D object in the set, lit and shaded by the scene, in a real-world design language (US highway green, retro bulb marquee, stencil, carved serif, calendar print).
- No floating 2D titles, arrows, maps, infographics or labels; the only 2D overlay is a HUD that belongs to a device in the story (dashcam), shown only in that device's POV.
- Signs carry the story: the joke or the number lives on a sign and the sign changes as the story moves (counter 7 -> 0, "HIT THIS TREE" -> "DON'T HIT THIS TREE"). 1 hero sign per video recurs across the hub set (fits rules 594 hero prop and 611 hub set).
- About 1 still in 4 shows readable in-world text in the newest videos (range 0-50 % per video, story-driven).
Kit: kit/signs3d.py (gantry_sign, marquee_arrow with emissive bulbs + glow light, counter_board), test tests/roadA15signs.jpg. Our older rule 596 (2D decals) and the sign kit in gap-audit kit/signs.py are compatible; the new point is "no floating 2D graphics; signs are 3D, lit, story-carrying and change".
Next: second reader (Antigravity, small task) on #21-#27 for text-on-screen counts before any rule.

## S13. Stylised tree + hub-set grass (test E, #24 4 s lone tree; Dec 7 10:00Z)
Kit: rickset.bark_mat (distorted vertical wave bands + strong bump = grooved bark), rickset.leaf_mat (procedural ellipse leaf card, per-card shade attribute dark inside -> light outside/top), rickset.stylised_tree (tapered trunk + root flare, 5 long low-angle branches, 16 canopy clumps = spheres covered with ~90 leaf cards per m2 via geometry nodes, dark core material inside). test_tree.py.
| | edge | texture | luma | sat | colourful |
|---|---|---|---|---|---|
| Rick #24 4 s | .150 | 11.3 | .44 | .41 | 60 |
| E3 (cloud Cycles 24 spp, 34 s) | .146 | 10.9 | .33 | .63 | 73 |
| E4 (bent bezier limbs, EXPO .4, SAT 1.0, short grass) | .146 | 12.3 | .41 | .48 | 54 |
Detail density now matches Rick on this hub shot (edge and texture within 3-4 %): leaf cards + blade grass are where Rick's frame detail comes from outdoors. Still off: too dark and too saturated (exposure +0.4, saturation 1.0 next), branches are straight sticks with balls at the ends (Rick's limbs bend and the clumps merge into one canopy mass), foreground grass blades too tall for a 1 m camera.

E4 (10:05Z, tests/treeE4.jpg, sheets/sbs_treeE4_vs_r24.jpg): bent curve limbs + merged canopy read like Rick's tree; luma within 7 %, colourfulness 54 vs 60, sat .48 vs .41. Still off: plain cone trunk/flare (Rick's trunk has twisted lobes), sky slightly bluer than Rick's pale cyan, blacks p2 .065 vs .118 (Rick lifts blacks again, same as rain test). Next: lifted-black curve as a shared grade step (both tests show it).

Darks + grass colour (09:40Z, census frames 270x480 + tests): Rick newest-tier darkest 2 % are NEARLY NEUTRAL (dark-pixel chroma r22 .02, r24 .003, r25 .035; p2 luma .08-.14 except #21 .02), older tier violet-tinted. Ours outdoors keep saturated darks (treeE4 green chroma .108, roadA13 .148, mineC8 .11). A shadow-desat (60 % below L .30) + small toe lift (.035) brings treeE4 to p2 .136 / chroma .048 (Rick #24 .138 / .003). Grass: hue already equal (H 86-87); Rick bottom-of-frame S .68 V .57 vs E4 .55/.64. E6 recipe (tests/treeE6.jpg, sheets/sbs_treeE5E6_vs_r24.jpg): blade width 0.024 m (2x), clump density 11/m2, tip (0.38,0.85,0.03), base (0.05,0.20,0), lawn (0.07,0.26,0)/(0.13,0.36,0.005), SAT 1.0 -> S .72 V .64; wide separate blades read like Rick's. Still off: lawn between clumps lighter than Rick's dark gaps, trunk shape. Env knobs LC1/LC2/GB/GT/BW/GD in test_tree.py.

Grade step + trunk (09:45Z): rickenv.grade_rick(dark_desat, dark_lift, dark_edge=.06 linear) = compositor pull of darks toward grey + offset on darks only. E7 (DD .8, DL .008): p2 .151, dark chroma .020 (Rick #24 .122/.005, E6 .107/.101); recommended default DD .8 DL .004 (p2 ~.13). rickset.stylised_tree trunk now a lofted mesh (gentle taper, exp root flare, 5 twisting lobes) instead of cone + grey cone skirt (E8, tests/treeE8.jpg, sheets/sbs_treeE7E8_vs_r24.jpg): reads like a real trunk; Rick's is darker and straighter. Hub-set tree recipe = E8 settings in test_tree.py header env (LC1 .07,.26,0 LC2 .13,.36,.005 GB .05,.20,0 GT .38,.85,.03 GD 11 BW .024 DD .8 DL .004).

## S14. Place sequence + time-of-day arc (Rick #21-#25 census sheets, 2.5 s samples, by eye; 09:57Z)
| video | places in order (samples) | light/weather arc | wide establishing exterior |
|---|---|---|---|
| #21 | highway day (3) > house lawn (4) > highway SUNSET purple (4) > house NIGHT money (2) > office (2) > house night (2) > car interior RAIN (8) | day > dusk > night > rain | lawn/street 26 s |
| #22 | fort wall yard day (12) > tower interior NIGHT (3) > rampart day (4) > aerial valley + army (3) > rampart > finale explosion | day > night > day | aerial valley 43-46 s |
| #23 | mine tunnel lantern (4) > mine exterior day (2) > saloon (2) > mine mouth (2) > mine tunnel (13) | interior, no arc | exterior hill 11 s |
| #24 | lone tree roadside day (9) > aerial road (1) > town (1) > cruiser interior > hub > garage > hub > night STORM drive (5) > hub at night in rain (1) | day > storm night | aerial road 6 s |
| #25 | night camp (3) > tent interior (3) > night camp (14) > finale daylight explosion (1) | night throughout, finale day | camp outside 6 s |
Findings (guidance, one reader): (1) 4/5 videos change time of day or weather on the SAME places in the back half, usually darker/stormier toward the climax (#21, #24) and the hub set is re-lit rather than replaced (#24 tree at night in rain); (2) 5/5 have one wide establishing exterior/aerial in the first ~45 s; (3) excursions away from the hub are 1-3 samples (2.5-7.5 s) and return to the hub; (4) every place keeps lit practicals. Kit consequence: build the hub set once with a light rig per time of day (day sun + soft sky; dusk purple sky; night moon + practicals; rain = rainD9 settings) so the climax relight costs no new modelling. Candidate SET6 (not yet proposed): "relight the hub for the final third (time-of-day or weather shift) + one wide establishing exterior in the first 45 s". Second reader wanted before proposing.

## S8b. UE5 vs Blender A/B, final (10:00Z Dec 7; sheet sheets/ab_ue5_vs_blender_final.jpg; same rain-road set, 1080x1920, RTX 3070 @170 W; lookone at 540x960)
| | s/frame | edge | tex | luma | p98 | p2 | sat | colourful |
|---|---|---|---|---|---|---|---|---|
| Rick #24 48 s | - | .021 | 5.8 | .314 | .58 | .166 | .222 | 20.6 |
| UE 5.8 iter9 (MRQ, Lumen) | 7.7 (+30-50 s editor start/build per job) | .025 | 5.1 | .294 | .90 | .000 | .298 | 24.3 |
| Blender EEVEE (PC) | 66 incl. shader compile | .032 | 7.7 | .314 | .78 | .061 | .153 | 13.9 |
| Blender Cycles 128 spp (PC) | 31.8 | .041 | 9.7 | .421 | .84 | .115 | .098 | 13.5 |
| Blender Cycles tuned rainD9 (cloud) | - | .027 | 6.7 | .319 | .75 | .065 | .135 | 12.8 |
Verdict (by eye + numbers): Blender is closer to Rick after 9 UE iterations: UE still crushes shadows to pure black (p2 0), blows a glow dome (p98 .90), loses the stratus sky in fog and has no wet-road reflections. UE is ~4x faster than Cycles per frame. EEVEE warm-frame time (after compile) is being measured on the PC; if it is under ~10 s, Blender EEVEE gives the look AND the speed and UE5 adds nothing but a second toolchain. Recommendation: stay in Blender (EEVEE for drafts/most shots, Cycles for hero shots); keep UE installed (12 GB) but do not build a pipeline on it now. UE 5.8 scripting lessons (Rotator(roll,pitch,yaw), commandlet cannot render, ExecCmds + MRQ PIE, callback success=False even when PNG written, sun volumetric scattering 12 -> 1 tightens the glow) in bridge ue5-sets/ue_test_rain.py (1a3fdd2).

S8b timing addendum (10:25Z, PC, 1080x1920, 4 frames in one process, bridge 465df33 ANIM=N): EEVEE 64 smp frame 1 6.75 s, frames 2-4 3.19 s; Cycles 128 smp OPTIX frame 1 24.1 s, frames 2-4 22.35 s; UE5 7.7 s (tuned scene). 60 s video (1800 f) by multiplication: EEVEE ~1.6 h, UE5 ~3.8 h, Cycles ~11 h. The 66 s EEVEE figure was startup + shader compile. VERDICT FINAL: Blender EEVEE is both closer to Rick AND faster than UE5. UE5 not adopted.

## S15. Hub relight rigs + 3D cartoon clouds (10:05Z; test_tree.py LIGHT=day|night|dusk, CLOUDS=1; sheets/hub_relight_day_night_dusk.jpg)
Rick #24 night hub (f24_24, 58.8 s): luma .235, p2 .13, sat .28 (much of it from the red practical sign + tail lights), sky dark navy, big soft grey puffy cloud shapes lighter than the sky, grass dark and desaturated. Rick's night is NOT physically dark: it is a cool, lifted, low-contrast version of the day set.
Kit: rickset.stylised_cloud (metaball cluster -> smooth mesh, flattened underside) + cloud_mat (object-Z gradient lit top / blue-grey underside + small emission so it never goes black). Placed 260-600 m out, 160-420 m wide, 8 clouds. These read as Rick's puffy cartoon clouds where HDRI skies, cloud cards and noise skies all failed.
Night rig (E15): procedural navy gradient sky (strength 2), cool moon sun 1.6, one warm practical (150 W), EXPO .7, SAT .7, dark_desat .8 / dark_lift .010, clouds CEMIT .35 -> luma .226 p2 .114 sat .175 (Rick .235/.132/.278: add the lit practical sign/vehicle to close sat). Dusk rig (E9, first pass): pink-to-violet gradient + low orange sun; too pastel vs #21 dusk purple, not tuned.
Recipe: build the hub once; day/dusk/night/rain are light+world+grade presets on the same blend (S14 arc), no new modelling.
Day with 3D clouds (E17, tests/treeE17_day.jpg, sheets/hub_day_night_vs_r24.jpg = Rick day | E17 | Rick night | E15): camera sees a clean gradient sky (pale cyan horizon (.50,.72,.95) -> deep blue (.04,.16,.70) at Generated Z .66), the photo HDRI only lights the scene; white 3D puffs CEMIT .25. lookone vs Rick #24 4 s: edge .137/.150, tex 11.1/11.3, luma .420/.438, p2 .101/.118, sat .457/.405, colourful 64/60. Every number within ~13 %. Retires the photo-HDRI-visible sky and the cloud cards for hub shots.

## S16. #24 hub composite (F1-F7, 10:12Z; test_tree.py COMPOSITE=1 CAMLOC=10.8,4.6,1.35 YAW=78 PITCH=95; sheets/hub_composite_F7_vs_r24.jpg)
Built: road across the foreground (flat dark asphalt, double yellow, white edge, gravel shoulder), lone tree at the verge, signs3d.marquee_carc (open C-shaped red arrow band with bulbs + red/cream text panel, Rick's 13.8 s sign), counter_board, 3D puff clouds, day rig.
lookone vs Rick f24_06 (13.8 s): edge .086/.136, tex 6.1/12.1, luma .48/.49, p98 .80/.93, sat .22/.32, colourful 40/66.
Lessons: (1) Rick frames the hub TIGHT: sign + trunk + characters fill ~70 % of the frame and the road is a strip at the bottom; our wide framing leaves ~50 % plain road + sky, halving detail. Frame like Rick: camera 3-5 m from the sign, lens ~24 mm, tree trunk cut by the frame top. (2) Saturated reds go pink under AgX Base Contrast; Punchy look barely helps: use a deeper base red (.30,.008,.006) and keep bulbs warm, not white. (3) Rick's C-arrow is a WIDE flat band (~0.25 r) with a cream inner stripe and a big arrowhead; ours is a thin tube (next pass). (4) signs3d._group takes rz in DEGREES (passing radians silently gives ~1 deg).
F8 (tight framing 4-5 m from the sign, wide flat C-band r*.17 + big arrowhead, two character cards): sign now reads like Rick's; edge .075 tex 7.6 sat .24 colourful 48 (F7 .086/6.1/.22/40, Rick .136/12.1/.32/66). Remaining detail gap = what Rick puts in the frame, not materials: big close trunk with deep bark + side branches, characters with props (ladder, hard hat), fence posts, a lit sign glow on the bark. Our test cards are placeholders. Composite is good enough as a set recipe; detail closes once real cast + props stand in it.
Dusk + sky-gradient fix (10:18Z, E18-E23, sheets/hub_day_dusk_E23_vs_rick.jpg = Rick #24 day | E23 day | Rick #21 dusk | E23 dusk): BUG found: in a WORLD shader, Texture Coordinate > Generated is the view direction (-1..1), not 0..1, so a ColorRamp at 0.5 sits ~30 deg above the horizon. Gradient skies must put the horizon stop at 0.0. Fixed day (pale cyan at 0 -> deep blue at 0.45) and dusk (peach-pink (.95,.42,.50) at 0 -> lavender-violet (.28,.17,.66) at 0.30, strength .7, SAT 1.15, warm-pink low sun, pink-white puffs (1,.8,.85)/(.6,.45,.8) emit .5). E23 dusk reads like Rick #21's violet dusk; Rick's whole scene also takes a magenta cast (cars, road), ours keeps green grass yellowish. Bright saturated sky colours wash out under AgX at strength > 1: keep sky strength <= 1 and colour it deeper.

## S17. Wide establishing aerial (test G, Rick #22 ~43 s patchwork valley; 10:23Z; kit/test_aerial.py; sheets/aerial_G7_vs_r22.jpg)
Recipe: one big displaced grid (2.6 km, clouds texture 420 m / 35 m), patchwork material = 2D Chebyshev Voronoi cells ~250 x 400 m (mapping Z scale 0, else cells follow height contours = swirl bands), constant palette ramp (greens .07/.34/.02 .17/.50/.04 .10/.40/.03, straw .72/.50/.09, brown .30/.12/.06, maroon .26/.07/.06), crop-row wave stripes x .84-1.06, dark hedge line on cell edges (distance-to-edge < .02), lollipop trees (ico sphere on cylinder) scattered at ~0.0012/m2, low-poly cone mountains at 1.6 km, gradient sky with horizon stop at 0, 3D puffs, haze .3, side sun 28 deg, camera 110 m up, 26 deg down, 24 mm.
lookone vs Rick f22_18 (which also holds the army + a wall in front): sat .41/.44, colourful 60/63, luma .49/.44 match; edge .048/.115, tex 7.3/11.2 short because Rick's frame is half crowd. Landscape alone reads like Rick's: cell size, palette, hedges, trees, haze. Still off: Rick's fields are longer strips in varied orientations, trees run in rows along hedges, dirt tracks/river cut through, mountains have rocky faces. Good enough for a 1-2 s establishing shot.

## S18. Interior: #25 commander's tent (test H, 10:27Z; kit/test_tent.py; sheets/tent_H3H4_vs_r25.jpg = Rick 13.8 s | H3 | H4)
Recipe: ridge tent (3 canvas walls + 2 roof slopes, solidify .04), canvas = soft distorted wave bands lavender-grey (.27,.26,.37)-(.32,.31,.43) with low bump; thin wood rafters (r .035) every ~2 m + ridge pole + wall plates + centre post; plank floor; big rug with procedural medallion (8-lobe star from length + .05 cos(8 angle), constant ramp gold/crimson/navy rings) and gold/crimson/navy border; door flap = emissive cool rectangle + area light; 2 braziers (150 W warm point + emissive coals); dim violet world + cool area fill; crates/lacquer chest/table along the walls; 16 mm lens, camera 1.35 m pitched 10 deg down; EXPO .1.
lookone vs Rick f25_05: luma .38/.39 match; sat .49/.38 and colourful 70/52 (our rug/props still too saturated); edge .030/.065, tex 5.8/7.5 short: Rick lines the walls with dense props (armour stands, chests, scroll tables, painted screens, lanterns) and frames characters bigger (closer camera, ~18 mm). Rick's canvas has warm lamplight patches; ours is evenly lit. BUG noted: ShaderNodeVectorMath LENGTH needs outputs["Value"], outputs[0] is the (zero) vector.
H5 (10:30Z): + armour stand, scrolls, bronze bowl, painted screen, 4 wall lanterns (35 W), camera 18 mm at y -2.6: edge .035 tex 6.7 luma .41 (Rick .065/7.5/.39). Lanterns sit outside the 18 mm view; Rick's frame shows both side walls, so his tent is narrower relative to lens (~5 m wide at 16 mm). Next if resumed: tent HW 2.4, lanterns on visible rafters, warm canvas patches.

## S19. Vehicles (test I, 10:33Z; kit rickset.stylised_car + car_paint, test_car.py; sheets/car_I2I3_vs_r21.jpg)
Rick #21/#24 cars (by eye, 8 stills): near-realistic production-car proportions and detail (panel gaps, mirrors, door handles, grille, alloy rims with 5-10 spokes, visible interior, tinted but see-through glass), glossy clearcoat paint in saturated hues (red, mint/teal, orange, white, sheriff green/white) reflecting the sky, big in frame (a car fills 40-70 % of the shot in #21), character card in the driver's seat. They read like detailed asset-store car models with a toon-ish paint, not hand-built simple shapes. Motion (gap thread G75): cars glide, locked in frame while the camera rides along; no bob/roll; diagonals toward/away from lens; drivers still, faces act.
Ours: procedural kit (side-profile extrude with tumblehome taper, bevel + subsurf, clearcoat paint, tinted greenhouse, roof skin, 5-spoke rims, mirrors, emissive lamps, 3 kinds hatch/sedan/suv). Verdict: reads as a toy car, far from Rick's. Owner rule (Dec 4): only CC0 or own-built assets; CC0 searches find only very simple cars (QGIS hub "Car Sedan" CC0). Options: (a) proper subdivision box-modelling of 3 original hero bodies (hatch, sedan, SUV) with panel-line detail: several hours each, best fidelity under the rule; (b) owner relaxes the rule for royalty-free/Fab-licensed vehicles (no credit needed under Fab Standard), closest to Rick. Decision belongs to the owner; until then cars stay a known gap. AgX shifts saturated red to orange: use a slightly magenta base (.42,.004,.025).
J1-J4 (10:37Z, rickset.stylised_car2, test_car.py CAR=2): lofted body = 26 cross-sections x 12 points (rocker, shoulder, beltline, roof rail, crown), greenhouse band faces between A/B/C pillars assigned glass (transmission .55 + dark interior box + driver card), edge creases .75 on beltline/roof rails and .6 on end loops, inset end caps, boolean wheel arches with dark liners, 6-spoke rims, mirrors, lamps. Reads as a real hatchback from the rear 3/4 (tests/carJ4.jpg), much closer than the box kit, still smoother/simpler than Rick's (no panel gaps, handles, grille detail, bumpers). Front views and sedan/SUV profiles untuned. Kit stays the fallback until the owner picks a car route (card 10:34Z).
K1 (10:39Z, LINEUP=1, tests/carK1_lineup.jpg): hatch/sedan/SUV from the front 3/4 read as cars (80s-style), noses flat without grille/bumper detail; sedan rear deck reads like a pickup bed (cab range needs a higher deck). Car work paused here pending the owner's route choice.

## S20. Suburban house (test K, 10:42Z; rickset.suburban_house + siding_mat + shingle_mat, test_house.py; sheets/house_K2K3_vs_r21.jpg)
Rick #21 13-16 s house: two storeys, white lap siding with dark lap lines, grey shingle roof with deep overhang, front cross gable over a panelled garage with a round slatted vent, white trim/corner boards, dark windows with white frames + mullions (+ shutters), columned porch, concrete driveway, dense blade-grass lawn, side sun with strong eave shadows.
Kit: body + side gables + roof slabs with cube-projected shingles, cross gable with vent + slats, 2 floors of framed windows, door, garage door (brick-texture panels), porch, corner boards. K3 reads as Rick's house type. Lessons: apply scale before object-space procedural textures (siding boards were 5 per wall until transform_apply); the porch roof reads as a flat slab (needs its own little hip roof); our lawn needs blade grass over the whole visible lawn (Rick's lawn is dense everywhere), not just a foreground patch; add shutters and darker eave shadows (side key).
K4-K5 (10:44Z): + navy shutters, side sun az 245, whole lawn in fine blade clumps (26 blades x 0.014 m, 26 clumps/m2 over 15x15 m, lawn base (.04,.18,0)/(.08,.28,.004)): edge .135 tex 6.5 luma .48 sat .59 colourful 112 vs Rick f21_06 .156/10.7/.53/.49/98. Lawn now reads like Rick's; next: SAT 1.0 (Rick's lawn is bluer-green), deeper eave shadows, porch hip roof, props (sprinkler hose, mailbox, bins).

## S21 Fort yard hub (#22), test_fort.py L1-L5 (10:47-10:51Z Dec 7)
- Rick #22 hub frames (f22_04/09) MEASURED: luma .31, edges .144, texture 12.2-12.7, sat .33-.42. That is darker and busier than his newest-five average (luma ~.53), because the fort hub is shot close to a dark stone wall.
- L1 (pale stone, wood tunnel, blue sky) read as a toy castle. Its luma was too high, and its blocks were small and regular.
- L5 recipe: stone_block_mat with SC1 .20/.20/.22, SC2 .13/.13/.15, mortar .05, BLOCK 0.8 (big blocks), BUMP 1.2.
  - Tunnel: dark vault stone (VAULT=1), with a warm emissive back plane plus an area light (GLOW 1.6).
  - Sun: side sun at elevation 30, azimuth 265.
  - Grass: darker (base .015/.09/0, tip .22/.52/.03).
  - Sky: paler top (.12/.30/.75). EXPO -0.35.
  - L5 metrics: luma .41, edges .094, texture 9.5, sat .39, colourfulness 62.
- Still open:
  - Rick's tunnel is a deep barrel vault (tunnel ~3x the wall thickness, with glow at the far end); ours is a short reveal.
  - Rick's edges and texture are ~1.4x ours (chipped block faces, wall-walk detail, wooden siege props).
  - Crates read too big when this near the lens.
  - The banner crest is a blob; Rick's is a drawn white beast. Next: a 2D decal crest card (original beast).
- Lesson: the hub set's exposure follows the set. A stone-wall hub sits about .2 luma below Rick's channel mean, so don't grade every set to .53.
- L6 (10:55Z) adds DEEP=6, a 6 m barrel-vault tunnel built from an open cylinder plus side walls and a floor in dark vault stone, with glow at the far end (GLOW 2.5).
  - It now reads like #22_09: a dark ribbed vault with a warm light at the end.
  - Metrics: luma .37, p98 .60, texture 10.1, edges .096.
  - Still to do: the far opening is narrow (the floor and walls clip it), and the crest needs a decal.

## S22 Tent interior round 2, test_tent.py H6-H8 (10:53-10:56Z Dec 7; sheets/tent_H5H8_vs_r25.jpg)
- H6: a wider lens (14 mm) shows the lanterns, but the floor reads empty. Rick never shows a big empty floor; he fills the frame with characters and props (lesson from S16 again).
- H8 recipe:
  - PUR=4 purlins: poles along the tent length on each roof slope, which together with the transverse rafters make Rick's #25 roof grid.
  - Lower cool fill (110 W), lanterns 90 W.
  - Camera y -1.4, 16 mm, so the character is big in frame. SAT .95.
- H8 vs Rick f25_05: edges .046/.065, texture 6.5/7.5, luma .43/.39, colourfulness 48/52. Saturation now matches; detail is still ~0.7x.
- Still open:
  - The back wall needs a crowd: a framed crest board, stacked chests and a rack.
  - Warm lamplight should fall on the BACK canvas (Rick's back is warm while the roof stays cool violet).
  - Purlins are fine-gauge poles; Rick's read as thin, light wooden battens.
- H9 (10:57Z, BACK=1) crowds the back wall: 6 stacked crates, a wood crest board with a banner_mat panel, a 4-spear rack, and a warm 120 W area light aimed at the back canvas.
  - Texture 7.15 vs Rick 7.5 (close); edges .049 vs .065; luma .45 vs .39; colourfulness 52/52.
  - Lesson: in a Rick interior, the back wall carries most of the detail. Stack props there in 2 tiers and keep the floor area under the characters plain (rug).
  - The warm back light is still too weak to read; try BACKW 300+ next.

## S23 Driver's-seat car interior, #24 (test M, test_rain.py COCKPIT=1, 11:00-11:08Z Dec 7; sheets/cockpit_M1M5_vs_r24.jpg)
- Census: #24 uses a driver-POV cockpit for 5 of 24 stills (rainy-night drive act). Rick's version:
  - Big dark wheel spanning ~70 % of the frame width, with 2 small lit gauges (plus a centre display) seen through the wheel's upper opening.
  - Dark dash top at ~0.52 H; A-pillars at the frame edges; a thin dark roof edge.
  - Windshield shows the fogged road (horizon ~0.45 H), with rain streaks and a green gantry sign. The character card sits in the seat in other shots.
- Kit (camera-parented geometry, camera-local coordinates):
  - Dash box, binnacle hood, 2 gauges (dark face, emissive ring 2.0, ticks, red needle), torus wheel r .20 at 0.46 m with hub and 3 spokes, knee panel, A-pillars, roof liner, mirror, wiper, bonnet.
  - Wet windshield = Transparent/Glossy mix (WGL .12) with Voronoi distance-to-edge bump (DROP 45, DROPB .6).
- LESSONS:
  - Principled transmission plus droplet bump turns the glass into hammered glass (M1). Use transparent + glossy so drops show only as highlights.
  - Keep cockpit parts out of each other's sight lines: the gauges sat inside the dash box in M2.
  - No cabin fill light, because it shows as a grey band.
  - Cycles in the cloud; EEVEE needs the PC GPU (cloud EGL fails).
- M5 vs Rick f24_18: luma .30/.28, texture 8.9/6.4, colourfulness 10/18.
- Still open:
  - The sky cards read as pale cartoon cumulus. Rick's sky is a dark grey storm deck, so the cockpit needs DARK cloud cards.
  - The gauges are still half hidden under the binnacle lip.
  - Rick's dash has more surface detail (vents, centre screen, stitched cowl).
  - Adding the gantry sign (signs3d.gantry_sign) would complete the #24 shot.
- M6-M9 (11:09-11:13Z):
  - The pale "cumulus" were S.cloud_cards lit by the backlit fog; their brightness knob did nothing. With CARDS=0 the sky becomes Rick's smooth grey storm deck.
  - The droplets have to be subtle (DROPB .12, WGL .06), or the windshield reads as frosted.
  - The gantry sign must be close and high-left (GX -2.5, GY -9) to read the way Rick's does.
  - M9 matches #24_18's layout: sign upper-left, fogged road with a car's tail lights, dark dash, big wheel, 2 lit gauges.
  - Metrics: luma .29/.28, texture 9.3/6.4, colourfulness 11/18.
  - Remaining gaps: Rick's yellow centre lines are visible through the glass, and his rain is long streaks, not dots; our gauges are still clipped by the binnacle.
  - Recipe: ENGINE=CYCLES CARDS=0 COCKPIT=1 GANTRY=1 GY=-9 GX=-2.5 HAZE=.5 DROPB=.12 WGL=.06 PITCH=92 FOG=.002 FOGH=5 FOGE=.0004 SUNE=.8 GLOW=1 EXPO=.35.

## S24 Aerial round 2, test_aerial.py G8-G9 (11:15-11:20Z Dec 7; sheets/aerial_G8G9_vs_r22.jpg)
- G9 recipe:
  - STRIPDIR=1: each field's row direction comes from its Voronoi cell's random G value. Rows coordinate u = x cos(G*pi) + y sin(G*pi), fed to a wave texture, ROWS 60, ROWMIN .78.
  - Longer strips: CELLX .0016, CELLY .0040.
  - Fewer trees: TREES .0012.
  - TRACKS=1 drapes a blue river ribbon (22 m) and a dirt lane (7 m) on the terrain. Each is a Catmull-Rom centre line turned into a flat quad strip, then projected onto the ground with shrinkwrap along -Z (offset .6).
- LESSON: a curve's `extrude` raises a vertical wall, so build road and river ribbons as flat quad strips instead.
- G9 reads like the top half of #22_18: varied-direction strip fields with hedges, a river band, sparse round trees.
- Metrics: texture 10.5 vs Rick 11.2 (Rick's frame also holds the army); sat .36/.44.
- Still open:
  - Trees in rows along the hedges.
  - The lane was out of view, so it needs a placement pass.
  - Mountains are smooth cones; Rick's have rocky faces.
- G10 (11:21Z) adds two options:
  - TREEROWS=1: trees every ~22 m along both river banks, raycast onto the evaluated terrain.
  - ROCKY=1: mountains as a subsurf cone with Voronoi displace 22, and normal-Z ramp rock (.20,.19,.17) to green.
- Result: mountains are now lumpy, but still mostly green through the haze; the ramp stops need to sit lower (rock below nz .75). The bank tree rows are too far away to read at this camera.
- Verdict: the aerial is good enough for a 1-2 s establishing shot. Further gains need a hero foreground (Rick's crowd or wall), not more landscape.

## S25 Mine interior round 2, test_mine.py C9-C11 (11:21-11:26Z Dec 7; sheets/mine_C9C11_vs_r23.jpg)
- #23's mine is a hub: 14 of 24 census stills are inside it.
- What Rick's mine looks like:
  - Beige-brown rock (sat .54, colourfulness 59), not orange.
  - Lit by practicals: a red lantern on a hook, wall candles, a warm pool on the character. The ceiling falls into dark.
  - Wooden shoring beams and plank wall sections.
  - Rails and a minecart receding into a tunnel.
  - Rock built from big flat plates with dark crevices.
- C9: lowering the key and raising the practicals made the frame ORANGE (sat .89), because warm light on orange rock compounds.
- C11 fix:
  - Desaturated rock (base .26/.17/.10, light .52/.37/.22).
  - Paler practicals (1, .72, .45); lantern 90 W, candle 60 W.
  - Key spot 450 W at 24 deg, fill 6 W, 17 mm lens with the camera kept inside the cave (outside it shows black void).
  - Metrics: luma .30/.33, sat .70/.54, colourfulness 52/59, texture 6.1/10.0.
- Still open:
  - Our cave wall reads as soft lumpy clay. Rick's reads as faceted plates, so the next build should be flat-shaded Voronoi plates (sculpt_rock_mat on a low-poly cell-fractured shell), not smooth displacement.
  - The set needs plank wall panels, ceiling beams, and a rail tunnel for depth.
- LESSON (all warm interiors): pick rock or wood albedo less saturated than it should look on screen, because warm practicals add the saturation back.
- C12 (11:27Z, FACET=1: dissolve-decimate at 9 deg + triangulate) gives slightly more planar faces (texture 7.1), but the overall read hardly changes. The remaining difference is lighting contrast plus crack detail, not facet geometry, so stop iterating the rock shell. Next: plank wall panels and a rail tunnel for depth.
- C13-C14 (11:27-11:29Z), TUNNEL=1: boolean hole in the cave back, 9 m tunnel tube in dark rock, 4 receding shoring frames, rails with 22 ties, a tunnel lamp, and plank side panels.
  - Result: no gain yet. The hole and tunnel sit behind the character and crates, and the side plank panel reads as a pale blank board.
  - Needed next:
    - Rearrange the set: tunnel off-axis to one side of the character, as in #23_13, where the rail tunnel runs left to right behind the hero.
    - Plank panels in the darker timber (.20/.12/.06).
    - The real fix is light: the frame is still evenly beige. Rick's has deep shadow everywhere outside the practical pools.
  - Mine work paused here; still open in AQ.7.

## S26 Dusk colour: correction to S15 (11:29-11:33Z Dec 7; sheets/dusk_E23E26_vs_r21.jpg)
- MEASURED, Rick #21 dusk stills f21_08-11, Lab means:
  - Bottom 45 %: a* +23..+33, b* -5..-9.
  - Top 35 %: a* +3..+36, b* -48..+12.
  - Ours E23: bottom a* -9, b* +22 (yellow-green).
- By eye, though, Rick's dusk foliage stays GREEN, cool teal-green rather than yellow, and car paints keep their saturated colours. The magenta comes from violet sky light and a pink low sun on NEUTRAL surfaces (asphalt, white cars, road lines, house walls) plus the sky itself. There is no frame-wide cast.
- Tests:
  - E24/E25: a global multiply tint (rickenv.grade_rick tint=, new parameter) turned the grass olive and brown. Wrong fix; keep tint off for dusk.
  - E26 (right fix): no tint; DUSKSUN (1, .45, .75); sky strength 1.0; grass tips cooled (GT .16/.62/.22).
  - E26 grass now reads as Rick's cool dusk green. The bottom a* stays negative here because our frame is all grass. On a road set the asphalt picks up the violet, so test the dusk preset on a road hub next.
- Gap-thread vehicle-motion note (11:30Z, G86):
  - Rick's vehicles glide with <1 px jitter while the camera tracks or pushes in.
  - Shake is only an event on a bump or sound word: the whole carriage tilts 3-5 deg over 2-3 f and back.
  - Time passing on a drive is a sky-grade sweep (sunset violet to day blue in ~0.5 s), not a cut. The relight presets (S15) make that a keyframed world and sun blend.
- E27 (11:34Z): the same dusk preset on the road side of the hub. The asphalt turns deep violet-blue like Rick's #21 road; the top region measures a* +16, b* -24. That confirms the mechanism: violet sky light plus a pink sun on neutral surfaces, with cool green foliage. Dusk preset = E26 settings, no tint.

## S27 In-frame graphic: dashcam HUD (#21), kit/gfx/hud_dashcam.py (11:34-11:35Z Dec 7; sheets/hud_dashcam_vs_r21.jpg)
- #21's final act (8 of 25 stills) is shot as a DASHCAM looking back at the driver through the windshield, with a 2D HUD burned in.
- HUD layout, MEASURED on f21_23/24:
  - Red REC dot centre at (.067 W, .066 H), radius ~.0085 H, followed by "REC".
  - "MM/DD/YYYY  hh:mm:ss AM" at .094 H, starting at x .05 W and ending at ~.49 W.
  - "N MPH", right-aligned at .94 W, .066 H, cap height ~.023 H.
  - "FRONT  1080P", right-aligned at .094 H, small.
  - White monospace text with a soft dark shadow, no box. The seconds tick between stills (06:42:19 -> :26) and the speed changes (7 -> 31 MPH).
- Kit: hud_dashcam.py writes an RGBA PNG sequence. The clock follows the frame, speed eases between keys, and the REC dot blinks 1 s on / 0.5 s off [INFERRED].
- At 1:1 it matches Rick's placement and size; our JetBrains Mono Bold is a little heavier than his thin LCD-style mono.
- The dashcam POV itself is a set type to add: camera on the dash facing the driver, wipers, a rainy windshield between camera and driver, driver card behind the glass. The cockpit kit (S23) plus a reversed camera covers it.

## S28 Night camp hub round 2, #25 (test_camp.py B6-B9, 11:35-11:38Z Dec 7; sheets/camp_B8B9_vs_r25.jpg)
- #25's night camp is its hub (14 of 24 stills).
- What Rick's camp looks like:
  - Mid-blue night sky with grey-blue puffy clouds and a big moon disc low over the camp.
  - Warm orange-brown dirt lit by the fire across the foreground; the bottom of the frame falls off to dark.
  - Dark silhouettes of tents, flags and spears in the midground; dry grass clumps.
  - No DOF.
- B5 (old) issues: DOF blur, blown fire, grey-blue flat ground, a smoke card reading as a pale bar.
- B9 recipe:
  - DOF=0.
  - Sky gradient zenith (.02, .035, .10) to horizon (.10, .13, .22).
  - CLOUD3D=1: stylised_cloud blobs with puff_mat lit (.42, .46, .58) / shade (.10, .12, .20), emit .35.
  - Moon light .9. Fire point 300 W plus a 5 m warm area "pool" light at 140 W.
  - DIRTTEX=1: CC0 Poly Haven dry_ground_01 at a large tile (0.35) tinted warm (.85, .62, .45). At that tile size it reads as Rick's semi-real dirt, not a photo.
  - Foreground dry tufts, no smoke card, EXPO .3.
  - Metrics: texture 6.3/5.5, luma .37/.31, sat .51/.45, colourfulness 67/55.
- Remaining differences:
  - Rick darkens the bottom edge (fire falloff).
  - His midground is crowded with tent, flag and spear silhouettes plus more characters.
  - The hot cauldron rim blows out, so fire light must not sit right under a metal pot.
  - Framing is staging: Rick puts characters at 0.3-0.5 H.
- B10 (11:39Z), CLUTTER=1:
  - 9 dark pyramid ridge tents at y 11-26.
  - 6 tall flag poles with dark banner_mat flags (gold trim, pale crest).
  - 5 spear stands, each 5-7 spears leaning together.
  - Result: the midground skyline now reads like Rick's #25 camp. Edges .037 vs .040, texture 7.2 vs 5.5. Camp light, colour and dressing are done; only bottom falloff and staging remain.
- S27 follow-up, test N1 (11:40Z), test_dashcam.py: I built the dashcam facing the driver, and it is the WRONG reading.
  - Re-reading f21_23/24: Rick's dashcam faces FORWARD from mirror height. It sees the hood, the wet road, the car ahead's tail lights and a big wiper sweeping through frame.
  - In the reaction beat the driver card is staged right in front of the lens with the forward view behind it (a deliberate cheat).
  - Kit consequence: dashcam = cockpit view (S23) with the camera raised to the mirror, no wheel, hood in frame, wiper card, plus the HUD. test_dashcam.py is kept only as a reverse-angle interior; its droplet bump at scale 60 renders as big facets, so use scale >= 150 on close glass.
- N2-N3 (11:41-11:43Z), test_rain.py COCKPIT=1 DASHCAM=1: forward dashcam.
  - Setup: no wheel, gauges, dash, pillars or roof; glass right at the lens; white hood (.70) filling the bottom ~35 %; a big diagonal wiper near the lens; car ahead at ~9 m; 13 mm lens; HUD composited.
  - N3 matches #24/#21 dashcam layout: hood, wiper, tail lights, HUD.
  - Still off:
    - Rick's storm sky is teal-blue (sat .37 vs ours .15).
    - The road shows under the hood front edge, so the bonnet needs to be longer.
    - Our droplets read as dense noise; Rick's glass is mostly clear, with streaks.

## S29 #21 corner office (test_office.py O1-O7, 11:44-11:47Z Dec 7; sheets/office_O6O7_vs_r21.jpg)
- What Rick's office (f21_14/15) looks like:
  - Polished cherry wall panelling holding 3 black-framed IN-STORY photos (the character's earlier gags, with gold name strips): a callback graphic.
  - Floor-to-ceiling window onto a crisp art-deco tower and glass towers under a saturated blue sky.
  - Black leather chair; green felt desk with a cherry edge and gold inlay stripe.
  - Gold plaque "DAYS SINCE DALE'S LAST NECK INJURY" with a cream flip card "2" (then "0" in the next shot: a counter gag), black phone, pen.
- Kit: test_office.py builds an original deco tower (6 setback tiers plus a spire) and glass towers.
  - Facades use a brick-texture window grid on Object coords. Set Brick Scale 1 and mapping ~.35/m so windows are ~3 m; otherwise the grid averages out to flat grey.
- KEY LESSON (O1-O6): a window view washes out to pale grey/white whenever the room is exposed for dim interior light.
  - Rick lights the interior about as bright as the daylight outside, so both read.
  - Recipe O7: key 900 W area, EXPO -1.2, SAT 1.15. The sky turns saturated blue and the tower windows read.
- Still open:
  - The key makes a hot spot on the wall; use a bigger, softer source.
  - The tower needs side light and shading.
  - The plaque text is too small to read at this framing.
  - Camera staging: Rick frames the boss big behind the desk.

## S30 Place + time transitions, Rick #21-#25 (~11:45-11:58Z Dec 7; data/transitions/, kit/transitions.py, sheets/transitions_r21_r25.jpg)
Method: every frame at 90x160 (30 fps); hard cuts = frame-diff spike > 3x local median and colour-histogram jump; soft events = 12-frame histogram drift; dissolve length = frames whose best linear A->B blend weight is 0.08-0.92 (low-residual events only). 98 events, each read by eye on 7-frame strips (place change? time change? kind?). One reader + one metric = guidance.
| video | place changes | dissolve | hard cut | FX wipe | push-through | same-place joins |
|---|---|---|---|---|---|---|
| #21 | 10 | 7 | 3 | (money burst inside 1 dissolve) | 0 | mostly hard |
| #22 | 5 (+2 relights) | 5 (+2) | 0 | smoke trails 1 | 0 | ALL dissolves (19/19 events) |
| #23 | 9 | 1 (time skip) | 7 | dust cloud 1 | 0 | hard |
| #24 | 9 | 2 (before 22 s) | 6 | 0 | 1 (face -> POV, 43 s) | hard |
| #25 | 5 | 3 | 1 | fireball white-out 1 | 0 | hard |
Findings:
1. Place changes split about evenly: 18 dissolves, 17 hard cuts, 3 FX wipes, 1 push-through (41). The split is a per-video STYLE: #21/#22/#25 dissolve-led, #23/#24 cut-led (#24 dissolves only in its setup before 22 s, then hard cuts through the action). Rule 564's "dissolves for time/place shifts" is half right: hard cuts change place just as often.
2. Every narrated TIME JUMP is a dissolve landing on the time word (6/7: "the next week", "Eventually" x2, "night", "morning", "Next morning"); the one exception (#21 29.5 s house day -> night) is a hard cut with no time word.
3. Dissolve length median 9 f (0.3 s), range 5-13 f at 30 fps (clean events n=22). Same as 564's ~8 f.
4. FX wipe ~1 per video (4/5): a 3D effect fills the frame and the cut hides under it. Fireball white-out (#25 57.8 s): luma .46 -> .83 over 6 f, held ~10 f, back over 6 f (~22 f total), opens on a new time (daylight). Dust cloud (#23 55.8 s): flat dust fills frame ~16 f (texture 3.8 -> 0.4), clears over ~16 f onto a new place. Money burst (#21 16 s) and rocket smoke (#22 63.7 s) the same way.
5. No whip pans or 2D wipes between places (0/41). Whip-style speed lives inside shots (camera energy, 565), not at place joins.
6. Hub relights (S14) arrive by dissolve (#22 yard day -> night on "night") or hard cut (#21 house day -> night).
Kit: kit/transitions.py plan_joins(beats, style) labels each join (time word -> 9 f dissolve on the word; place change by video style; one FX wipe at the climax; never a whip at a place change) + ffmpeg xfade text. Candidate SET7 (proposal text in PROPOSED_SET_RULES.md).

## S31 Mine hub round 3: plank-lined bay (#23 ~36-45 s), test_mine.py C15-C19 (~12:00-12:06Z Dec 7; sheets/mine_C15C19_vs_r23.jpg)
- Rick's #23 mine hub is mostly ONE corner: a bay lined with horizontal planks, framed by dark posts and a header beam, rock ceiling above, sandy floor with a hot light pool, small wall dressing (calendar, lantern). Most of the hub's talking shots are staged in front of it.
- PLANKWALL=1 builds it board by board: 10 rows x 2 runs of separate bevelled boards (0.215 m tall, 0.02 m gaps, +-0.8 deg tilt, +-5 cm offsets) in 4 random tints over a near-black backer, 3 posts + header (.30/.18/.08), calendar card. Separate boards with real gaps read as Rick's wall at once; a single plank-textured panel (C13-C14) read as a blank board.
- Light: an off-screen warm area lamp washing the bay (WALLW 160-170 W, (1,.80,.55)) + a tight key spot on the floor (KEYW 2800, KEYA 18) + AgX Medium High Contrast, exposure -0.55, SAT 0.85.
| | luma | p98 | sat | colourful | texture |
|---|---|---|---|---|---|
| Rick #23 ~36 s | .40 | .97 | .50 | 48 | 10.5 |
| Rick #23 ~45 s | .34 | .92 | .58 | 42 | 11.7 |
| C15 (C11 light + boards) | .25 | .72 | .71 | 48 | 6.4 |
| C19 | .42 | .86 | .49 | 37 | 6.2 |
- C19 recipe: RB=.22,.14,.08 RL=.46,.32,.19 LCOL=1,.72,.45 LENS=17 CAMLOC=-0.3,-1.15,1.3 KEYW=2800 KEYA=18 KEYT=0.2,0.5,0 LANW=90 CANW=60 FILLW=4 CHUNK=-0.55 EXPO=-0.55 PLANKWALL=1 PLT=1.1,1.3,1.5,1.7 SAT=0.85 NOCRATES=1 NOPOST=1 WALLW=170 LOOK="AgX - Medium High Contrast".
- Still off: texture 6.2 vs 10.5-11.7 (Rick's rock ceiling and floor carry fine grit, pebbles and wood grain; ours read smooth); p98 .86 (Rick's hottest pixels are the white suit and the floor pool); colourfulness a little low after desaturating. Mine hub layout: CLOSED (C19). Open: fine surface grit.

## S32 Mine rock + floor grit (C20-C23, ~12:06-12:12Z Dec 7; sheets/mine_C19C23_rock_vs_r23.jpg)
- Rick's #23 rock at 1080p: a smooth curved vault split into big FLAT plates by thin dark cracks, a few flaky chips standing off it, and a fine sandy speckle over everything; floor = smooth sand with sparse pebbles and the light pool, no cracks.
- CORRECTION to S25 ("stop iterating the rock shell"): the lumpy look came from too much displacement, not from missing facets. Cutting displacement to almost nothing (CHUNK -0.08, LUMP 0.05, PLATED -0.04) and letting the crack texture draw the plates reads like Rick at once.
- Speckle: sculpt_rock_mat speck 1.0 (was 0.25) on rock; floor = sculpt_rock_mat sand (plate 0.4, cracks nearly base colour) instead of lawn_mat. Texture in rock-only region 3.9 -> 7.1 (Rick 13.5, part of it YouTube compression grain), floor region 2.1 -> 7.2 (Rick 7.7).
| | luma | p98 | sat | colourful | texture |
|---|---|---|---|---|---|
| Rick #23 ~36 s | .40 | .97 | .50 | 48 | 10.5 |
| C19 | .42 | .86 | .49 | 37 | 6.2 |
| C23 | .43 | .85 | .58 | 47 | 7.6 |
- C23 recipe = C19 plus RB=.24,.15,.08 RL=.56,.38,.19 CHUNK=-0.08 LUMP=0.05 PLATED=-0.04 EXPO=-0.6 SAT=0.95 SPECK=1.0 FLOORSAND=1.
- Mine hub: CLOSED for set look (layout, light, colour, rock, floor). Left: dressing (barrels, lantern on floor, rail spur in foreground), which is per-shot staging.
- General lesson for every rock/cave/cliff set: Rick's stylised rock = smooth form + drawn plate cracks + fine speckle. Heavy displacement reads as clay.

## S33 #21 night backyard pool (test_pool.py P1-P6, ~12:12-12:20Z Dec 7; sheets/pool_P1P6_vs_r21.jpg)
- Rick #21 ~37 s: back of the lap-siding house at night, glass door lit warm from inside, wall lantern, white pergola beams over the patio corner, warm bulb string lights on two sagging catenaries with a visible black wire, glowing teal pool with white coping and a character waist-deep (legs visible through the water), yellow rubber duck, wood fence and a palm silhouette on the left against a deep saturated blue sky.
- Kit test_pool.py: pool = tiled box sunk in a paver patio (R.slab), water = mix(transparent tinted teal, glossy) by layer-weight fresnel + small emission, an upward area light inside the pool; house back wall with siding, lit door/window = emission planes + an area light; string lights = POLY curve wire + emissive bulbs + a point light every 3rd bulb; pergola (PERGOLA=1); fence; palm.
- LESSONS:
  - Pool water must be TRANSPARENT tinted teal + fresnel gloss (P3+). Emissive or Principled water reads as milky white.
  - Teal, not royal blue: tile (.04,.55,.65), tint (.15,.85,.85).
  - The scene must be exposed for the practicals (EXPO -0.9): the house only reads as night when the siding is a mid blue-grey (.55,.60,.66) and the sky stays deep blue.
  - Fake halo spheres around bulbs render as opaque cream discs; leave the glow to the compositor glare.
| | luma | p98 | sat | colourful | texture |
|---|---|---|---|---|---|
| Rick #21 37.5 s | .38 | .99 | .56 | 86 | 7.3 |
| P1 | .40 | .99 | .47 | 50 | 6.4 |
| P6 | .35 | .94 | .63 | 94 | 6.1 |
- P6 recipe: CAMLOC=0.1,-1.9,1.25 PITCH=86 LENS=18 PW=3.0 FENCEX=-2.3 PALM=-3.2,5.5,0 TILE=.04,.55,.65 WTINT=.15,.85,.85 WFRES=0.12 POOLW=150 WATER=.0,.65,.75 WATERE=0.25 SAT=1.2 EXPO=-0.9 SAG=0.35 BULBE=40 BULBC=1,.70,.38 HALOE=0 INSIDE=1,.62,.28 INSIDEE=4 INSIDEW=160 KEYW=110 MOONE=0.6 SIDING=.55,.60,.66 KEYL=1.4,-1.4,2.0.
- Still open: the bulbs should hang lower and closer across the top of the frame with warmer glow; the house corner with its eave on the right; foreground coping darker; pool cushions/loungers.

## S34 #24 small-town main street (test_town.py T1-T3, 12:22-12:35Z Dec 7, real clock; sheets/town_T1T3_vs_r24.jpg)
- Why this set: it is the closest Rick set to our own city/travel stories (a street of shopfronts seen from the road).
- Rick #24 ~23 s: a wide two-lane road with a double yellow centre line, white edge lines and diagonal parking bays; low 2-3 storey brick and painted shopfronts with cream cornices, white-framed upper windows, dark shop glass, awnings and signs; black lampposts; round trees and fields where the street ends; a grey concrete grain elevator on the left with one huge billowing dark smoke column bending downwind; 3D cumulus puffs; camera low behind the hero car.
- Kit test_town.py: road + lines + diagonal bays, slab sidewalks + curbs, procedural shopfront blocks (5 brick tints + 3 paints, Brick texture on Object coords, cornice, sill, window frames, awning or sign per shop), lampposts, stylised trees, elevator (3 silos + headhouse), plume = ONE metaball chain rising then bending (40 elements, radius 2.4 -> 16 m), parked cars in the bays (stylised_car2).
- LESSONS:
  - Smoke plume: a chain of separate spheres reads as a caterpillar (T1). A metaball chain converted to one smooth mesh with puff_mat reads like Rick's column (T2).
  - Road: keep Rick's road a smooth flat grey. A photo asphalt texture (T3, asphalt_02) doubles the edges (.090 vs Rick .054) and reads as cracked tarmac.
  - Parked cars and the near elevator give the street its depth and clutter; without them it reads as an empty model street (T1 texture 2.6 vs Rick 4.6).
| | edge | texture | luma | p2 | sat | colourful |
|---|---|---|---|---|---|---|
| Rick #24 23.5 s | .054 | 4.6 | .58 | .16 | .29 | 65 |
| T1 | .033 | 2.6 | .61 | .34 | .30 | 81 |
| T2 | .040 | 3.5 | .63 | .20 | .21 | 56 |
- T2 recipe: CARX=2.3 CAMLOC=1.9,-0.8,1.75 PITCH=87 LENS=22 ELEV=-24,110,0 SKYZ=.10,.32,.80 SKYH=.62,.80,.95 PLUMEDX=-45 SUNE=4.6 (defaults otherwise).
- Still open: the hero car (Rick's SUV has a rear window, plate, light bar and exhaust; ours is a smooth blob: vehicle route card waiting on the owner); sat a little low (.21 vs .29: more saturated brick/awnings); signs with words (S12 diegetic text) on the near shops; centre the camera on the car.
- T4 (12:40Z): BRSAT=1 (more saturated brick tints) + SAT 1.25 + SIGNTXT=1 (shop-name words on the sign boards, Poppins Bold, original generic names) + AWNP 0.4: sat .26 / colourful 70 (Rick .29 / 65). Down-the-street views show the signs edge-on, as in Rick's frame; the words only read in side or 3/4 shots. Town street CLOSED for look; open: hero vehicle only.

## S35 Applying the kit to our own story: Reykjavik harbour street at Christmas blue hour (test_rvkstreet.py R1-R3, 12:38-12:45Z Dec 7; sheets/rvkstreet_R1R3.jpg)
- Purpose: show what one of our real sets (the Reykjavik book-flood video's street) looks like when built with the Rick newest-tier set lessons; research still only, no render.
- Kit: corrugated-iron cladding = a sine bump on Object Y (tin_mat, 7.6 cm pitch walls, 12 cm roofs) in strong painted colours (red, mustard, teal, white, navy, green), contrasting tin gable roofs with snow slabs on the road-facing slope, white window frames + mullions, ~60 % warm-lit windows (emission 1.2, (1,.6,.25)), doors with frames, steps, wreaths and chimneys; packed-snow road (.30,.34,.44) with darker tyre tracks; lumpy snow banks at the curbs; slab sidewalks; zig-zag string lights across the street (curve wire + emissive bulbs + a point light every 4th); lampposts with 700 W warm points; dark bay + a smooth snow-capped mountain (height-ramp snow line); blue-hour gradient sky (deep saturated blue) with dim 3D puffs.
- LESSONS:
  - Warm practicals must be strong (lamps ~700 W, bulb lights ~60 W at this scale). Weak ones leave the whole frame blue-grey (R1-R2 luma .30-.35, R3 .40).
  - Lit window emission above ~1.5 reads as white panels; keep it low and orange.
  - Snow slabs on roof slopes: rotate by -sx * pitch (the sign is easy to get backwards).
- R3: luma .40, sat .53, colourfulness 76, edge .027, texture 3.3. Detail is still low (Rick's street frames have edge .05+). Next: foreground dressing (benches, bins, shop signs, a parked car with snow on the roof, a Christmas tree in a square) and a closer framing.

## S36 Applying the kit: Reykjavik bookshop interior at Christmas (test_bookshop.py B1-B3, 12:46-12:50Z Dec 7; sheets/bookshop_B1B3_vs_r25.jpg)
- Built with the Rick interior lessons (S18/S22 tent, S29 office, S31 mine bay): the back wall carries the detail (floor-to-ceiling shelves, 5 rows of separate books with varied width/height/colour and a few tilted), plain floor under the characters (an ornate rug like Rick #25: dark border, gold line, red field, medallion), warm practicals (2 pendant lamps, fairy lights along the top shelf, warm area wash on the shelves), a shop window cut into the back wall onto a blue-hour snowy street (emission card), wooden counter with a book stack and till, small Christmas tree, wood plank ceiling and beams.
- LESSONS:
  - Any window needs a real hole in the wall. A solid frame box or a full wall hides the view (B1/B2 rendered white/red panels).
  - Expose interiors for the practicals (EXPO -0.7) and keep SAT ~0.9: warm light on red walls and many coloured book spines pushes saturation high (B2 sat .67, colourfulness 87).
  - A plain flat rug reads as a blank floor; an ornate border + medallion reads like Rick's rugs.
| | edge | texture | luma | p98 | sat | colourful |
|---|---|---|---|---|---|---|
| Rick #25 tent f25_05 | .065 | 7.5 | .39 | .92 | .38 | 52 |
| B1 | .057 | 4.6 | .56 | .84 | .38 | 61 |
| B3 | .063 | 5.5 | .39 | .79 | .50 | 55 |
- B3 recipe: EXPO=-0.7 OUTE=0.9 WALLC=.42,.10,.08 SAT=0.9 WASHW=260 PENDW=150 RUGC=.36,.06,.06.
- Open: the red rug reads a little pink at SAT 0.9 (use a deeper red); hotter highlights (p98 .79 vs .92: brighter bulbs); a few props at the shelf foot (ladder, crates of books).

## S37 Applying the kit: Reykjavik harbour quay (test_harbour.py Q1-Q3, 12:50-12:53Z Dec 7; sheets/harbour_Q1Q3.jpg)
- No Rick newest-five video has a harbour, so this is an APPLIED test with no direct Rick reference (palette follows the #21 night pool and #24 storm night).
- Kit: timber quay deck (Brick texture as long planks: width 3, row .2, dark joints; pine_mat waves stretch on a 60 m object), dark piles, iron bollards, stylised crates, snow along the edge, strong warm lampposts (900 W), corrugated fish sheds (red/white/teal tin) with snowy roofs and lit windows, harbour water = dark navy Principled (rough .08) + slow wave bump (lamp reflections streak like a real harbour), smooth snow-capped mountain, deep-blue sky, 3D puffs.
- Boats: the quick box-hull boat (Q2) broke (hull, deck and wheelhouse read as separate blocks). Boats are vehicles: they wait on the same owner decision as cars (card 10:34Z) and need a lofted hull like stylised_car2. Q3 = quay without boats.
- Q3: luma .30, sat .78, colourfulness 97, edge .028, texture 2.9: too thin and too saturated for Rick's tier; needs boats, nets, a crowd of props and SAT ~1.0. Mountain snow line must sit lower on a flattened dome (ramp .55, not .62). Parked here.

## S38 In-world text, second read (every 2 s, 152 frames of #21-#25; data/text2s/grid*_2s.jpg; 12:52-12:55Z Dec 7)
Second pass at different sample times from the S12 census (2.5 s). Counted: frames with READABLE in-world words (not the caption, not the dashcam HUD), "clear" = readable at phone size, "small" = words present but tiny.
| video | frames | clear | + small | HUD (device POV) | emblems/crests, no words | what carries the words |
|---|---|---|---|---|---|---|
| #21 | 31 | 2 | 5 | 3 | 0 | desk counter "DAYS SINCE..." 2 -> 0, highway sign, plate |
| #22 | 33 | 0 | 0 | 0 | 9 | banners with tiger crests only |
| #23 | 30 | 7 | 11 | 0 | 0 | newspaper headline, $100 bill, "SURE THING MINE" sign, calendar, crate stencils, dynamite label |
| #24 | 29 | 8 | 14 | 0 | 0 | "DAYS SINCE LAST CRASH" 7 -> 0, marquee "HIT THIS TREE" -> "DON'T HIT THIS TREE", "TREE TOWING", "SHERIFF'S OFFICE", "TARGET FIXATION" gantry |
| #25 | 29 | 0 | 0 | 0 | 6 | camp banners with crests only |
| all | 152 | 17 (11 %) | 30 (20 %) | 3 | 15 | |
Findings (two reads now agree on the pattern, the rate is lower than S12's "1 in 4"):
1. Floating 2D graphics: 0/152 (no titles, labels, arrows, maps or diagrams). The only 2D overlay is the dashcam HUD in that device's POV.
2. Readable in-world words on about 11 % of frames (20 % counting small text), but only where the setting has words: modern US settings 16-48 %, period East-Asian settings (#22, #25) 0 %, where crests and emblems on banners do the graphic work.
3. The words carry the story: 3/5 videos have a hero sign or printed prop whose text IS the joke or the stakes (counter that resets, marquee that gains "DON'T", headline "MILLIONAIRE DUE TO-MORROW"), and 2/5 change the sign's state as the story turns.
4. Rule 566/569 conflict: they offer "a cutaway diagram or map" for abstract lines and "a top-down diagram or map where the narration explains a system". The newest five use none (0/152); abstract lines are shown by an insert close-up of the object (gold-dust plate + $100 bill, rocket tubes, dynamite), a sign, a reaction or a POV. Rule 569's "~25 % of frames with readable in-world text" is high for the newest five (11-20 %).
Candidate SET8 (proposal text in PROPOSED_SET_RULES.md).

## S39 Hero sign state change + period crests (13:00-13:08Z Dec 7; sheets/herosign_crest_vs_r24_r22.jpg = Rick #24 | hub A2 | hub C3 | Rick #22 | fort rampant)
- Hero sign kit: test_tree.py COMPOSITE=1 now takes MARQTXT ("|" = new line) and COUNTN. Story states: A2 = "HIT THIS TREE" + counter 7; C3 = "DON'T HIT THIS TREE" + counter 0 (camera CAMLOC=8.6,7.4,1.45 YAW=96 PITCH=95 LENS=20 frames the whole C-arrow, trunk and counter edge).
- Fix: signs3d.marquee_carc text now auto-fits the panel (size x 3/lines x 5/longest line); a 4-line state overflowed the panel before.
- Same set, same camera, only the words change: that is how Rick carries the turn on the hero sign (S38: 2/5 newest videos change it). Cut to the new state on the word, no graphic overlay.
- Crests: kit/crest.py draws OUR OWN white crest decals (crane, leaping hare, sun-over-waves, rampant long-eared beast) as RGBA full-banner layouts; rickset.banner_mat(crest_img=..., crest_scale=1.35) mixes the alpha over the field (default field navy .03/.08/.35, gold border + chevron kept). test_fort.py CREST=rampant BNF=...
- Rick #22's crest is an UPRIGHT beast filling ~70 % of the banner width with dark inner lines; horizontal designs (crane, hare) read too small at banner distance. Use the rampant layout for wall banners; keep the bright test blue (.03/.10/.50) out, Rick's field is the darker navy.

## S40 Set scorecard + night relights (13:10-13:28Z Dec 7; sheets/stormhub_N1N9_vs_r24.jpg = Rick #24 f24_24 | f24_23 | N1 | N6 | N9 | old E15; sheets/nighthouse_KN1KN4_vs_r21.jpg)
- Scorecard: lookone on 20 best test stills vs the p10-p90 band of 124 Rick census frames (#21-#25). Inside the band: tent H9, camp B10, aerial G10, bookshop B3, hub A2, mine C23, hub F7, day/dusk tree. Weakest by far: night hub E15 (luma .23 ok but p98 .39, sat .18, colourful 17: a grey night with no lit focal point). Dashcam N3 and house K5 also flagged, but on inspection they are day sets compared against a band full of night frames; not real gaps.
- Rick's night relights are not "dark": the brightest thing is a lit practical (the marquee sign, an open garage) and the rest is either grey storm (#24, sat ~.2-.28) or saturated navy (#21, sat .64).
- Storm hub N9 recipe (test_tree.py): LIGHT=night COMPOSITE=1 CLOUDS=1 STORM=1 BULB=6 SIGNW=30 REDGLOW=0.3 MOON=0.08 CEMIT=0.15 SKYS=1.0 PRACT=0 RAIN=3500 RAINE=0.5 EXPO=1.0 DD=0.85 DL=0.01. vs Rick f24_24: luma .235/.235, p98 .63/.64, sat .16/.28.
  - Lessons: (1) a global SAT cut turns the red sign PINK; desaturate the darks only (grade dark_desat .85) so the sign stays red while the set goes grey. (2) Storm bulbs are orange (1,.55,.22), not white; marquee point light ~15 W, red sign light ~30 W (400 W washed the whole set pink). (3) Wet road = asphalt roughness .12: the sign reflects in it like Rick's. (4) Rain streaks go in a slab 1.5-30 m IN FRONT of the camera along its yaw (rain behind the lens or at 0.3 m reads as a white bar).
- Night suburban hub KN4 recipe (test_house.py): NIGHT=1 DD=0 MOON=0.2 MOONC=0.25,0.35,1.0 GARE=0.6 GARW=300 PORCHW=30 SAT=1.2 (SKYFILL=1 default). vs Rick f21_17: luma .28/.23, sat .52/.64, colourful 50/52.
  - Lessons: (1) grade dark_desat .8 (our day default) kills Rick's navy night: use DD=0 for blue nights. (2) The navy sky must also LIGHT the set (gradient on non-camera rays), else white siding stays warm-white instead of Rick's lavender-blue. (3) The garage pool light points straight down in front of the door; aimed at the wall it whitewashes the facade.
  - Still open: Rick's garage is OPEN with a lit warm interior (hedge wall, shelves); ours is a glowing door. Grass at night should go dark blue-green (ours stays yellow-green from the bright tip colour).
- KN5 (13:36Z): GOPEN=1 cuts the garage opening (boolean on the house body), hides the door, adds a warm interior box (walls, shelves with coloured boxes, bins) and a 120-250 W area light inside; NIGHTGRASS=1 sets blade tips (.06,.22,.12) and the lawn base dark blue-green. Reads like Rick #21's lit garage. Still open: the concrete driveway stays neutral-bright (albedo .55); Rick's driveway takes the blue sky with a white pool only around the characters, so drop concrete to ~.35 at night. Keep the camera ~5 m back (KN6 at 3 m crops the cast and is all car).

## S41 Office + bookshop polish (13:30-13:37Z Dec 7; sheets/office_O7_O11_vs_r21.jpg = Rick f21_14 | O7 | O11 | O12; tests/bookshopB4.jpg)
- Office hot spot cause: the key area light sat LEFT-FRONT and its specular reflected straight back off the glossy panelling; a bigger light (KEYS 4.5) only made a bigger wash, and a side sun (SUNAZ 250) added a sun patch. Fix (O11): key on the WINDOW side (KEYL=1.8,-0.6,2.4 KEYRZ=55, KEYS=3), light hidden from camera and glossy rays (it also mirrored in the window glass), panelling deep cherry CH1=.20,.035,.015 CH2=.13,.02,.008 (old .42/.10/.04 read orange). Reads like Rick's dark polished cherry.
- Tower facades were vertical STRIPES: Blender's Brick Texture reads only X/Y of its vector, so Object coords give stripes on every wall. Fix: feed (x+y, z) into the mapping; O12 towers get a real window grid (edge .039 -> .058; Rick f21_14 .075).
- O12 recipe: KEYW=900 EXPO=-1.2 SAT=1.15 KEYS=3 KEYL=1.8,-0.6,2.4 KEYRZ=55 SUNAZ=140 CH1=.20,.035,.015 CH2=.13,.02,.008. Still open: towers too hazy/pale and the hero deco tower is cropped at this camera (pitch up or move TOWX); felt green too pale (Rick deeper green); staging (boss big behind the desk) is a camera choice.
- Bookshop B4: RUGC=.26,.02,.02 gives Rick's deep rug red; PENDE/FAIRYE knobs added (45/40), tiny bulbs barely change the frame. Metrics unchanged (luma .39, colourfulness 57 vs Rick #25 interior 52).

## S42 Rescore by day/night band + Reykjavik street R6 (13:40-13:55Z Dec 7; sheets/rvkstreet_R3_R6.jpg)
- Rescore: split Rick's 124 census frames into day (luma >= .33, n=81) and night (n=43) bands and score each test against its own band. Inside or near: tent, night house KN5, hub A2, office O12, tree day, mine, storm hub N9. Weakest real gap: the Reykjavik street (texture 3.5 vs Rick day p10 6.3: half the frame was empty flat road).
- p98 reads low on most of our day tests (.6-.8 vs Rick .80-.97), but Rick's census frames carry white captions and big white heads; our set tests have neither, so p98 is not a fair set metric. Judge highlights only on finished frames.
- R6 recipe (test_rvkstreet.py): STREETPROPS=1 FONT=Poppins-Bold SLUSH=0.8 ROADC=.22,.25,.34 (SLUSHC default .70,.76,.88) CAMLOC=1.2,3.0,1.3 CHX=0.2 CHY=7.5 LENS=24 PITCH=90 YAW=4 + R3 lights/sky. Adds parked cars both curbs (stylised_car2, 80 % fill, 5.5-8.5 m gaps) with snow caps, 4 blade shop signs with own words (BAKARÍ, KAFFI, BÆKUR, FISKUR), green bins with snow lids, and a packed-snow road: dark wet road with light noise patches.
- Texture 3.5 -> 4.7, edges .027 -> .039. Lessons: (1) the slush patches must contrast (dark road + light packed snow); my first try mixed two near-identical greys and showed nothing. (2) Parked cars along both curbs do what they did in the #24 town: depth and near-lens mass. (3) Blade signs are small at this distance; they read in a closer shot, not this wide one.
- Still open: the one wide tyre stripe in the middle reads as a painted line; use two narrow tyre tracks per lane. Vehicles in finished videos still wait on the owner's vehicle card.

## S43 Hub coverage + 360 hub world (13:55-14:04Z Dec 7; data/coverage/grid24.jpg, grid22.jpg = every 1.5 s; sheets/hub_shotmenu_r24_vs_ours.jpg = Rick top, ours bottom)
- Read by eye (one reader, guidance): #24, 40 samples at 1.5 s. About 26/40 (65 %) are at the tree hub or on its road. Camera stations at the hub: (1) low close, character big near the lens and the trunk filling one side (0, 3, 4.5 s); (2) road level looking along the road to the tree (1.5, 7.5, 37.5 s); (3) high aerial or drone down the road (6, 39 s); (4) inserts of the hero sign or counter (9, 10.5 s); (5) under the tree, with the character in front of the sign (12-15, 27-28.5 s); (6) across the road with cars in front of the sign (19.5-21, 40.5-42 s); (7) night POV approach from the cockpit + storm exterior (43.5-58.5 s). That is 6-7 distinct stations, and they face every direction: down the road both ways, across it, up into the tree and straight down from above.
- #22, 45 samples: fort yard ~40 % (low close character + banner/wall, gate arch wide, machine inserts, crowd mids), tower interior night ~15 %, rampart ~35 % (crowd mids, machine inserts, a crane-up), aerial valley twice. Same pattern: 5+ stations around one hub.
- GAP FOUND: our hub tests were built for ONE camera direction. Aimed from the aerial, the reverse angle or the road POV, they showed grey void, the edge of the lawn patch and the end of the road (sheet top-left of w360.jpg in cov/).
- Kit fix: test_tree.py WORLD360=1 builds the hub as a full world: crop-row field (field_mat straw rows .55/.40/.12 on .20/.15/.05, CROPROWS 0.35) 3.2 km square centred on the hub, a 26 m green verge strip along the road, road and lines 2.4 km long both ways, 60 far lollipop trees (45-600 m), fence lines both sides, and a grass ring around the hub. PATCH=1 swaps in the patchwork farmland (rickset.patchwork_mat, moved from test_aerial.py).
- Five-station check stills (aerial CAMLOC=9,-30,24 PITCH=60; low close 5.6,1.6,0.8 YAW=42 PITCH=100; insert 4.4,8.5,1.95 YAW=60; reverse 1,14,1.4 YAW=200; road POV 7.8,-40,1.25), all WORLD360=1 HAZE=0.15 SAT=1.15: no void in any direction; the insert matches Rick's 9 s composition.
- Still open: the grass scatter squares read as dark rectangles from the aerial (blend their edges or drop them for the aerial); our far fields are paler and hazier than Rick's; Rick's hub tree is a real oak (big trunk, many branches) vs our clump canopy.
- Proposal SET9 (rule 657): every hub set is built as a 360 world and passes a five-station still check before build.

## S44 Fort hub five-station check (14:06-14:09Z Dec 7; sheets/fort360_before_after.jpg = before aerial | before reverse | after aerial | after reverse | after side)
- Before: the fort test was one front wall on a lawn patch. Aerial = a lone wall on a green square over void; reverse = empty lawn to the horizon; side = the wall just ends. Same one-camera build as the tree hub.
- test_fort.py FORT360=1: closes the yard (side walls and back wall 26 x 29 m with merlons, 3 more red-roofed towers), dirt yard floor, crates along the walls, a 6 km patchwork valley (rickset.patchwork_mat; apply the plane scale first or the Object coords give one giant cell), 36 green hills at 550-950 m and 18 far blue-grey mountains at 1.1-1.4 km, all round.
- After: the aerial reads as a walled fort in a farmed valley (like Rick #22 43 s) and the reverse angle shows the back wall and towers instead of void.
- Still open: hills are smooth green blobs (Rick's are ridged karst with trees); the near lawn patch shows as a bright square from the air (near-set patches must match the far ground colour or blend out); no crowd or tents yet (Rick's yard is busy).

## S45 Hub tree as an oak (14:09-14:13Z Dec 7; sheets/oak_tree_r24_vs_ours.jpg = Rick #24 1.5 s | old tree | oak OAK=1 | Rick 12 s)
- Rick's hub tree is a broad oak: thick ridged trunk splitting into near-horizontal limbs with secondary branches, and ONE continuous canopy mass wider than it is tall that droops low on the sides, with an open underside where the limbs show. Ours was 16 separate leaf balls at the limb tips ("lollipop/broccoli").
- rickset.stylised_tree new options (defaults unchanged): n_limbs, limb_len, limb_tilt, spread, clump_r, twigs (secondary branches per limb), mass=(rx, rz, zc) = fill a flattened ellipsoid with many overlapping clumps, fuller on top, sparse underneath.
- test_tree.py OAK=1: trunk_r .75, 7 limbs (len .38-.52 h, tilt 58-80 deg), 2 twigs each, 90 clumps r .08-.12 h, mass OAKRX=0.58 OAKRZ=0.30 OAKZC=0.70. Silhouette now matches Rick's 1.5 s oak (wide, low, continuous).
- Lessons: (1) limbs longer than the canopy radius poke out of the top like antlers: keep limb length under ~0.9 x rx. (2) Clumps at limb tips alone always read as separate balls; the mass must be sampled in a volume.
- Still open: our leaves are darker and more uniform; Rick's canopy has sunlit yellow-green tops, soft darker undersides and small sky gaps.
- Oak colour (14:18Z): OAKLIGHT=1 (default with OAK=1) pre-makes rk_leaf dark .08/.22/.03 light .48/.72/.10 and rk_leafin .05/.14/.025 (was .03/.08/.015, near black). The canopy now reads sunlit yellow-green like Rick's 1.5 s oak (sheet oak4s in cov/; tests/oakO4.jpg).

## S46 Sky all round (14:18-14:22Z Dec 7; sheets/sky360_road_pov_vs_r24.jpg)
- The 360 rule covers the sky too: the hub's clouds were all placed behind the default camera, so the road POV (looking the other way) showed an empty blue sky. Rick's #24 has clouds in every direction (6 s aerial, 1.5 s road, 37.5 s road).
- test_tree.py WORLD360=1 now adds a cloud ring (CLOUDRING=18 clouds, 280-750 m out, 80-240 m up, 140-320 m wide) around the hub.
- Negative results (kept as options, default off): CLOUDSOFT (fade grazing faces to transparent) and GREYBELLY (grey-blue underside ramp) barely change the cloud at this distance. Our puffs stay brighter and rounder than Rick's flatter, grey-shaded cumulus; the A13 soft-HDRI sky (S6b) remains the closest match for big sky areas.

## S47 Hub coverage, 2 more videos (14:20-14:23Z Dec 7; data/coverage/grid25.jpg, grid21.jpg, every 1.5 s; one reader by eye)
- #25 (39 samples): night camp around the fire ~29/39 (74 %). Stations: wide establishing with the moon (1.5 s), fire mids (3, 19.5, 21 s), low close near-lens (0, 30, 34.5 s), table mids (22.5-28.5 s), crowd (36-37.5 s), reverse toward the tents and domes (39-43.5, 54-55.5 s), inserts of the bomb and fuse (45-52.5 s). 6-7 stations; the moon sits in different places in frame, so the camera faces several directions. Other places: tent interior 6 samples, city wall 3, gate 1.
- #21 (41 samples): the hub is a car on the highway ~27/41 (66 %). Stations: driver interior, passenger side, rear follow, front-on with the hood, dashcam POV, low road level, plus the rain-night return (43.5-60 s). The house (5), office (2) and pool (2) are short visits.
- With #24 (65 %, 6-7 stations) and #22 (fort ~40 % + rampart ~35 %, 5+ stations), that makes 4/4 newest videos: one hub (or one moving hub: a car on a road) takes 40-75 % of the runtime and is filmed from 5-7 stations facing different directions. Supports SET9 (rule 657) and rule 611.
- A moving hub (a car) needs the same 360 world: traffic and roadside both ways, and the cabin modelled on all sides (Rick shows the interior from the front, side and back seat).

## S48 Reykjavik street five-station check (14:25-14:55Z Dec 7; sheets/rvkstreet360_before_after.jpg = before reverse | before aerial | after reverse | after aerial)
- R6 failed the check: from the reverse angle the street simply ended (blue void behind the camera), and from the air it was one strip of houses floating in blue.
- test_rvkstreet.py STREET360=1: street, snow banks and house fronts run -130..130 m (both ways), a 6 km snow ground plane, 3 back rows of plainer houses each side (snowy roofs, a few lit windows) and far blocks beyond both street ends. After: the reverse shows the street continuing with houses, and the aerial reads as a snowy town with the lit street through it.
- Cost: the 360 town takes ~10 min per 540x960 still at 24 spp on the cloud CPU (most of it scene build from per-window primitives). On the PC GPU it is fine; for cloud tests use the default one-way street.
- Still open: string lights and lampposts only cover the original half of the street; the far blocks are plain boxes.

## S49 Pale day sky + flat grey-bellied clouds (16:05-16:22Z Dec 7; sheets/sky_pale_c3_vs_r24.jpg = Rick #24 6.0 s | ours before | c1 clouds only | c3 sky + clouds)
- Gap: our day sky was a saturated cobalt gradient (sky0: luma .57, sat .34, colourfulness 83.5) with small round white puffs. Rick #24 day sky is pale and milky toward the horizon (near white-blue), only mid blue at the top, with big soft cumulus that have flat bases and grey-blue undersides.
- Recipe (test_tree.py, WORLD360 cloud ring): DAYH=0.75,0.82,0.92 (horizon) DAYZ=0.16,0.33,0.75 (zenith) DAYTOP=0.6, GREYBELLY=1 CLOUDE=0.9 CLOUDSH=0.50,0.55,0.66 CLOUDFLAT=0.3 CLOUDN=24. Result c3: luma .64, sat .18, colourfulness 44 (sky reads like Rick's; the whole frame is now inside Rick's day band on luma).
- What did not help: emission 1.4 with darker shade (c2) only made the clouds dull; CLOUDSOFT still no visible effect.
- Still open: Rick has a hot sun glow near the horizon (one side of the frame much brighter) and his clouds are larger and more 3D-lumpy; ours stay flat cut-outs. Next try: a sun-direction glow term in the world gradient and 2-3x cloud scale with more stacked puffs.
- Follow-up c4-c6 (16:23-16:25Z; sheets/sky_sunglow_c6_vs_r24.jpg): new switches SUNGLOW/SUNDIR/SUNPOW/SUNC (sun glow mixed into the world gradient) and CLOUDSZ/CLOUDTALL (cloud ring size, puff height). CLOUDSZ 1.3 + CLOUDTALL 1.8 + CLOUDFLAT 0.4 gives lumpier, more Rick-like cumulus (keep). CLOUDSZ 1.8 + CLOUDN 24 fills the sky (too many). SUNGLOW greys the whole sky instead of making a hot spot (pow 3: colourfulness 17; pow 14: 26.5), so keep SUNGLOW=0; Rick's hot horizon is probably bloom/haze in his grade, not a sky term. Recipe stays c3 plus the lumpier cloud switches.

## S50 Rick #22 rainy night rampart walk (16:26-16:30Z Dec 7; sheets/night_rampart_W5W7_vs_r22.jpg = Rick 28.5 s | Rick 30.0 s | ours W5 along the walk | ours W7 under the eave)
- Rick (#22 28.5-37.5 s, ~9 s, the hub relit for the back half): indigo night with mottled grey-blue storm clouds, fine faint rain, wet blue-grey floor slabs with soft warm lamp pools, low smooth parapet, dark tower with one warm lamp, pagoda eave overhead (dark timber, warm-lit underside, navy banner on a pole), crowded near props (cart with spoked wheels, crates, covered stack), rounded karst towers stepping back in cool haze. Rick numbers (28.5/30.0/34.5 s): luma .24-.38, sat .36-.54, colourfulness 31-48.
- Kit test_rampart.py (new). Recipe W7: LANW=5 WINW=30 LANE=5 TIMB=.06,.025,.02 RAIN=2500 RAINE=.1 RAINA=.15 RAINW=.0025 MOON=.3 HAZE=.7 FC1=.20,.22,.27 FC2=.17,.19,.24 SC1=.22,.23,.27 SC2=.17,.18,.22 MTN=.03,.04,.08 KARST=90 KH=25,70 KR=.22,.38 BLOCK=0.7 EXPO=0.8, camera CAMLOC=0,0.5,1.5 YAW=-14 (W5 = default camera further back). Ours: luma .26-.28, sat .35-.38, colourfulness 39 = inside Rick's band.
- Lessons: (1) karst = tall half-sunk ellipsoids (KSHAPE=dome); cones read as pyramids, flat-topped cones as barrels. (2) Rain must be faint: emission .1, alpha .15, 2.5 mm streaks; the first pass (emission .5, 4 mm) read as white scratches. (3) Lantern lights above 10 W turn the wet floor tan; keep lamps small and let the indigo sky + moon carry the floor. (4) Night sky needs cloud mottling (NCLOUD noise), a clean ramp looks like day-for-night. (5) Props must sit within ~3-6 m of the lens or they vanish at 24 mm.
- Still open: edges .011-.016 and texture ~5 vs Rick .05-.14 / 8-14 (Rick's near frame is crowded with dark props and roof detail); floor under the eave still a little warm; karst towers bigger in frame than Rick's (his sit lower on the horizon).
- W9 (NEAR=1, sheets/night_rampart_W7W9_near_vs_r22.jpg): dark crate stack at the left edge 2-3 m from the lens, a dark plum wrapped bundle with rope bands at the right (WRAPC .07,.03,.09; Rick's covered stack is purple), banner pole, ribbed eave tiles. Framing now reads like Rick's 28.5 s (dark slab left, prop right, walk + gate between). Metric edges stay ~.012: Rick's edge count comes from lit roof detail and fine rain against dark, which a 405 px 16 spp test smooths away; judge this set by eye, not by the edge number.

## S51 Rick #23 mine portal exterior (16:32-16:34Z Dec 7; data/coverage/grid23.jpg every 1.5 s; sheets/mineportal_P2P3_vs_r23.jpg = Rick 22.5 s | ours P2 | ours P3)
- #23 coverage (one reader by eye, 41 samples): the mine interior hub (cave bays, plank bay, tunnel) fills ~60 % of the runtime; the portal exterior is the hub's outside anchor, seen 4 times (21.0, 22.5, 45.0, 54.0 s; ~10 %) from a low lens on the rails and once wide from across the yard. Other places: western main street with a red ore cart (10.5-15 s), a bank counter insert (16.5-18 s), a pine-mountain road with a vintage car (19.5 s).
- Rick's portal: sandstone cliff, timber post-and-lintel portal with shoring frames receding into a warm-lit tunnel, rails running out toward the lens with pale rock chips, two white columns, a wide cream board sign (serif name + small 'EST.' line, dark letters, raised), a row of red-white-blue pleated bunting fans under the sign. Rick 22.5 s: luma .50, sat .23, colourfulness 32.
- Kit test_mineportal.py (new; our own sign text, DejaVu Serif Bold). Recipe P3: RB=.30,.17,.08 RL=.50,.31,.15 GC1=.30,.20,.12 GC2=.25,.16,.09 EXPO=0 SUNE=2.5 CLIFFD=1.2, camera CAMLOC=0.5,1.0,1.1 PITCH=100 LENS=22 YAW=4. Ours: luma .39, sat .30, colourfulness 33 (inside Rick's day band).
- Lessons: (1) the portal cut must go right through the cliff, or the tunnel ends in a lit rock wall; give the tunnel its own walls, roof, 8 receding frames and 2 warm lamps so it reads deep. (2) Bunting fan = half-disc of pleated quads in bands (blue centre, white, red, white edge). (3) Low lens on the rails + sign cropped at the top = Rick's framing.
- Still open: our ground is flat beige (Rick: darker sand with gravel; try the camp DIRTTEX big-tile CC0 ground), the cliff reads as cracked plaster (needs Rick's chunky lit ledges), the sign has no wood grain.
- Follow-up P4/P5 (GROUNDTEX=1 / CLIFFTEX=1, CC0 dry_ground_01 + rock_face through rickenv.pbr): the rock photo tiles into a fine fabric-like pattern at any CTILE tried (.25, .08) and turns the cliff red-brown; the ground gains only faint grain. Negative result: keep the procedural sculpt_rock_mat cliff (P3) and solve ledges with geometry (bigger displacement or stacked boulder slabs), not a photo texture. Matches the earlier lesson that scanned/photo surfaces read too photographic.

## S52 Rick's sandstone cliff = stacked rounded strata; ore piles = angular chips (16:36-16:39Z Dec 7; sheets/mine_strata_cliff_P7P9_vs_r23.jpg = Rick 10.5 s | Rick 12.0 s | ours P7 | ours P9)
- Rick #23 (10.5-15 s, 19.5 s): the cliff is built from horizontal sandstone ledges, each a rounded slab whose front edge wanders in and out, stepped back as it rises, with small pines and a flagged lookout on the ledges. Sun from the side puts lit tops over shaded faces. A plain displaced block (our P3 cliff) or a CC0 rock photo (P4/P5) reads as plaster or fabric.
- Kit rickset.strata_cliff(loc, width, height, depth, layers, seed, mat, wobble, step, pines): bevelled slabs, Y-only cloud displacement (noise scale 2.5-5 m, strength ~3), stacked with random inset. test_mineportal.py STRATA=1 (portal stays a gap between two strata blocks + a block above the sign), side sun SUNAZ=65 SUNEL=35, rock STB .42,.22,.09 / STL .66,.40,.18.
- Ore pile ORE=1: ~600 faceted (flat-shaded, subdivision-1) flattened ico chips, dark tan palette (.40,.27,.16 / .50,.35,.22 / .32,.21,.12) over dark soil (GC .16,.10,.06). Smooth spheres read as white pebbles/marshmallows.
- P9: luma .44, sat .34, colourfulness 49 (Rick 10.5/12.0 s: .26-.48, .52-.65, 50-81). Still open: Rick is more saturated orange; his yard is full (ore cart, rails on raised ties, a shed, a flag); our strata tops look a little like pillows (try thinner layers, STRN 12-14).

## S53 Rick #23 mine yard + ore cart (16:40-16:40Z Dec 7; sheets/mine_yard_orecart_Y1_vs_r23.jpg = Rick 10.5 s | Rick 12.0 s | ours Y1)
- Rick's yard shot: ore pile filling the bottom third near the lens, a red plank ore cart with a white serif name on its side on a siding, the strata cliff behind with pines and a flagged lookout, a small gabled shed. Hero vehicle of the place = the ore cart (it returns 3 times).
- Kit rickset.ore_cart(loc, text, rz, color): red board box with grooves, dark iron rim + corner/middle straps, white serif name both sides, wooden underframe, 4 six-spoke iron wheels for 0.76 m rails. test_mineportal.py YARD=1 (cart on a siding, shed, flag) + ORE=1 OREC near the lens. Recipe Y1: CAMLOC=-1.2,-14.6,1.0 PITCH=95 LENS=26 YAW=16, plus the P9 cliff/ground switches. Y1: luma .43, sat .34, colourfulness 50 (Rick 10.5/12.0 s: luma .26-.48, colourfulness 50-81).
- Open: Rick's track sits on a raised timber bed; his ore near the lens is warmer and smaller; colour still less orange than Rick.

## S54 Rick #23 yard reverse: frosty pine wall + aspen hill (16:42-16:58Z Dec 7; sheets/mine_reverse_forest_F4F5_vs_r23.jpg = Rick 19.2 s | ours F4 | ours F5)
- The 19.5 s car shot is the same mine yard seen the other way (hub reverse station, rule-657 check): a dense wall of slender frosty blue-green conifers, a hill behind whose top band is yellow aspens, a waterfall streak, the strata cliff on one side, warm tan dirt yard. Rick 19.2 s: luma .52, sat .33, colourfulness 60.
- Kit rickset.stylised_pine(loc, height, tiers, seed, mat, trunk, radius, base): stacked cone tiers. Speed lesson: 600 trees x 12 bpy.ops calls timed out (>10 min); build 6 variants once, join each, then place shared-mesh object copies (bpy.data.objects.new(name, mesh)): ~1 min. test_mineportal.py FOREST=1 (pine wall 40-160 m behind the yard, hill HILLZ with aspen clumps above ASPZ and conifer clumps below, waterfall, haze). Recipe F5: PINEN=600 PINEH=10,18 PINER=.14 PINEC=.24,.34,.36 PINEF=.44,.52,.56 HAZE=.35 ASPN=2200 HILLZ=150 ASPZ=55 SAT=1.25, camera CAMLOC=3,-8,1.3 PITCH=99 LENS=26 YAW=185. F5: luma .51, sat .37, colourfulness 63 (inside Rick's band).
- Lessons: fat cones (radius .30) read as Christmas trees; Rick's are slender spires (radius ~.14 of height) packed to the ground with no visible trunks; the hill must rise well above the forest line or the forest hides it.
- Open: our pines are a little too cyan (Rick: grey-green with frosted light tips); hill conifer clumps too pale; yard ground reads grey-tan, not Rick's warm tan.

## S55 Rick #25 full-moon device (17:00-17:00Z Dec 7; sheets/moondisc_M2M3_vs_r25.jpg = Rick 4.5 s | Rick 6.0 s | ours M2 | ours M3)
- #25 grid: a big full moon sits in ~10 of the first 25 samples (camp, city wall, aerial, fire). Rick's moon is crisp and near-white with faint grey maria, about 6-8 degrees across (much bigger than a real moon), 8-15 degrees above the horizon, with a soft cool glow. It sits in a dark navy sky with lit grey cloud streaks, over a moonlit warm-beige stone parapet. Rick 4.5/6.0 s: luma .30-.35, colourfulness 24-33.
- Kit test_rampart.py MOOND=1: emissive disc (noise maria, MOONE ~14) 900 m out along MOONAZ/MOONEL, angular size MOONA (7), and a separate spherical-gradient glow card behind it (GLOWP 4). The disc is hidden from diffuse rays and seen by glossy rays, so it reflects in wet or water surfaces but does not light the set (the moon SUN light MOON .5 does that). Recipe M3: MOOND=1 RAIN=0 NH=.10,.12,.22 NZ=.02,.025,.06 NCLOUD=.8 NCC=.16,.18,.28 HAZE=.6 HAZEC=.12,.15,.26 FC/SC warm beige (.34,.31,.27 / .36,.32,.27) WETR=.5 MOONAZ=-96 MOONEL=12 MOONE=14 MOONA=7, camera CAMLOC=-1.4,9,1.7 YAW=-82 PITCH=92. M3: luma .33, colourfulness 28 (inside Rick's band).
- Open: the land below the wall reads as sea (Rick: moonlit fields, tree clumps and a lit town). Reuse the WORLD360 crop rows + far lollipop trees under a night grade.
- M4/M5 (sheets/moon_land_M4M5_vs_r25.jpg): LAND=1 puts patchwork farmland 13 m below the wall, with ~500 shared-mesh tree clumps and ~40 small houses (70 % have lit windows). Day patchwork colours read as yellow/red under the moon (M4). M5 desaturates them through a HueSat node (LANDSAT .35, LANDVAL .6) and gets Rick's grey-blue moonlit fields. Open: tree clumps are near-black (Rick: dark green-grey, TREEC up to ~.06,.09,.07).

## S56 Rick #25 moonlit aerial (17:03-17:05Z Dec 7; sheets/aerial_night_N1N5_vs_r25.jpg = Rick 4.5 s | ours N1 | ours N5)
- Rick 4.5 s: the farmland aerial relit for night, with a navy sky and grey cloud streaks, a big moon low over soft hills, grey-blue fields, dark tree clumps along a road, and a pale haze glow under the moon. Luma .30, colourfulness 24.
- Kit test_aerial.py AERNIGHT=1: navy gradient + cloud-mottle sky, puff clouds hidden, 6 deg moon disc (glossy-only emission), cool low SUN 0.5 as the moonlight, navy haze. KEY LESSON: desaturate the LAND, not the frame. A global grade SAT .55 turned the navy sky grey (N1-N3). N4/N5 put a HueSat node (LANDSAT .35-.4, LANDVAL .7-.9) on every land material and keep grade SAT 1.0. Recipe N5: AERNIGHT=1 PITCH=74 HAZE=.65 EXPO=0.3 MOONW=0.5 LANDVAL=0.9 LANDSAT=0.35. N5: luma .30, colourfulness 18.6 (Rick .30 / 24).
- Same rule for any night relight with practicals (S40 storm hub): cut saturation only where it belongs (darks or land), never globally.
- Open: too many near-black tree clumps (Rick: sparse, lining the road), cone mountains (Rick: soft low hills), no road.

## S57 #22 gate light shaft + pale sky on the fort hub (17:06-17:09Z Dec 7; sheets/fort_shaft_G5G6_vs_r22.jpg = Rick 7.5 s | ours G5 | ours G6)
- Rick #22 7.5 s: the yard is in the wall's shadow. A warm golden shaft pours out of the gate arch toward the lens, and the grass shows sun/shadow stripes. The sky is pale. Luma .31, colourfulness 40.
- A real Cycles volume (GODRAY=1: a Principled Volume box in front of the arch, density .03-.15, back sun at elevation 18-24) gave NO visible shaft at 16 spp. It only darkened the frame (G1/G2), so the volume route is dropped for cloud tests.
- Fake beam FAKESHAFT=1: a camera-only box pivoted at the arch, tilted down SHAFTEL toward the lens, with an emissive warm/transparent mix faded along its length and on all four sides (pingpong X and Z, power 1.5). It is invisible to diffuse, glossy and shadow rays. The first version pointed up into the sky (rotation must be 180 deg + elevation). With hard top/bottom edges it read as a white slab (G5); soft 4-side fade (G6) gives a soft warm glow in the arch. Recipe G6: BEYOND=0 FAKESHAFT=1 SHAFTE=3 SHAFTA=.7 SHAFTL=12 SHAFTEL=15, back sun SUNEL=15 SUNAZ=165 SUNE=5, plus the L5 stone and the S49 pale sky (test_fort.py now takes DAYH/DAYTOP; DAYH=.75,.82,.92 SKYT=.16,.33,.75 DAYTOP=.6).
- G6: luma .37, colourfulness 61 (Rick .31 / 40). The pale sky took colourfulness from 85 to 61.
- Open: the shaft is still too faint and stops at the arch (Rick: golden, reaching the grass in front); our grass is too bright and saturated (GB/GT barely moved it; check the blade material); no shadow stripes yet.
- G7: the new GTRANS switch (grass translucency, default .5) at .15, with darker GB/GT, darkens the near blades only a little. The yard still reads bright because the hidden HDRI lights the scene (the camera sees the gradient, but lighting comes from the HDRI) and fills the wall's shadow. Next try: an HDRI strength switch (or a gradient-lit world) so that the wall's shadow goes dark the way Rick's does. Then the beam will read without pushing its emission.
- G8 (17:10Z; sheets/fort_shade_G7G8_vs_r22.jpg): the new HDRIS switch (lighting HDRI strength, was fixed at .9) set to .35, with EXPO .1, GTRANS .3, SUNE 6, SHAFTE 4, SHAFTA .8. The wall shadow now reads dark, so the arch glow stands out. G8: luma .32, colourfulness 43, edges .062 (Rick 7.5 s: .31 / 40 / .13). This puts the #22 fort hub frame inside Rick's band on luma and colour for the first time. LESSON: on a back-lit hub the hidden lighting HDRI fills every shadow; turn it down (~.35) and let the sun and the sky gradient do the work. Open: edges are half of Rick's (he has more props and chipped blocks); the shaft does not yet reach the grass.

## S58 Rick #24 auto repair garage (17:11-17:12Z Dec 7; sheets/garage_A3A4_vs_r24.jpg = Rick 36.6 s | ours A3 | ours A4)
- Rick #24 36 s (the wrecked cruiser gets fixed): an interior seen once, ~2 s. It has a smooth mid-grey concrete floor with faint joints and soft reflections, warm light-grey painted block walls with a dark teal dado band, a red-painted frame round the opening to a second bay, a near-black ceiling with exposed joists, fluorescent tubes, a pegboard and a bench beyond, and red open-frame car ramps. Rick 36.6 s: luma .46 (the big white car and head lift it), sat .19, colourfulness 33.
- Kit test_garage.py (new): the cmu() material is a Brick Texture on (x+y, z) (the S41 lesson) for painted block walls. Area lights sit under the tube fixtures, plus a big soft light in the second bay and a weak grey world. Recipe A4: EXPO=-0.35 SAT=1.25 MORT=.36,.32,.26 DADO=.015,.06,.045 FL1=.18,.165,.15 FL2=.16,.145,.13 FLR=.35 BAYW=350 WALLC=.58,.50,.38 WALL2C=.58,.52,.42 TUBEW=180. A4: sat .17, colourfulness 31 (Rick .19 / 33); luma .36 on the empty set (Rick's frame has the white car).
- Lessons: the first pass (A1) was white and flat. A floor albedo of ~.17 with roughness .35 gives Rick's mid-grey floor with soft tube reflections. The block mortar must be ~.6x the wall colour, or the CMU grid disappears. Warm the walls (B < R) and SAT 1.25 to get Rick's beige cast.
- Open: the ramps are solid wedges (Rick's are open red tube frames); the second bay reads blown-out; there is no signage (Rick has a partial sign on the pegboard wall).

## S60 #23 gold-vein climax (Dec 7 17:25-17:37Z, kit test_vein.py, recipe V8)
Rick #23 57-60 s (t 57.5): sandstone tunnel end wall, cream quartz band climbing the wall with bright lemon gold clumps packed down its centre, faceted rubble heaped at the wall foot, a yellow tape measure on the floor from the vein foot to the lens (numbers 1-5), small hanging lantern, gold glints in the air. Rick: luma .34, colourful 68, sat .74, tex 19.
- V8 = `VT=Standard EXPO=-0.6 blender -b -P test_vein.py -- OUT 540 960 48` (defaults: wall plate 2.2 + cracks .008 + speck 1.5, CHUNK -.32 LUMP .16 DISSOLVE 6 deg; side walls at x -1.35/+1.55 rz +-62, ceiling 2.75; quartz lumps .13-.18 wide, 10 gold blobs per lump gauss .03 round the centre; gold metallic .92/.66/.02 + emission .25; vein area light 60 W hidden from camera/glossy; tape .95/.78/.02 rough .9 spec 0; sand .22/.14/.065; key spot 450 W upper left, warm fill 15 W). Ours luma .28, colourful 78, sat .95. Sheet sheets/s60_goldvein_rick_vs_ours.jpg.
- LESSON (applies to every set): AgX bleaches bright saturated yellows (gold, tape, signs) toward cream-white (tape measured 228,183,103 under AgX vs 255,189,1 under Standard; Rick 252,232,59). Scenes whose hero is a bright yellow/gold object render with view transform Standard + Medium High Contrast and about -0.6 EV. This is consistent with the Dec 6 grading lesson (Standard + MHC hits Rick).
- Open: Rick's tunnel is a rounded arch with dark upper recesses (ours is a faceted box with a bright ceiling), Rick's rubble is denser with dark undersides, Rick's wall has fine painterly streaks (tex 19 vs our 8.5).

## S62 HOW RICK BUILDS SEMI-REAL SCENES (owner top priority 17:38Z / 17:47Z; Dec 7 17:40-17:58Z)
Data: 40 Rick frames (#21-#25, t 4/11/18/26/33/41/48/55 s, 540x960) vs our 22 best set stills, all compared at 405x720; character ink, heads, captions and sky masked out. Scripts kit/s62/ (tiles.py, flat.py, bands.py, sheet.py).
1. DETAIL. Set tiles: Rick 39 % calm / 31 % mid / 30 % rich (13 % very rich); ours 26 / 60 / 14 (5). Non-sky median fine-band energy Rick 1.12 vs ours 0.73 (1.5x); truly flat surfaces are equal (14 % vs 13 %). Rick's detail is finer: fine/coarse ratio .85 vs our .64 (our detail is chunky shapes, his is pixel-level grain). Richest Rick tiles (sheet s62_richest_tiles): dense thin lawn blades, pebbled photo asphalt, real wood grain, cracked plaster with speckle, gold flakes, modelled small parts (nail heads, dowels, chrome). Ours: fat grass blades, flat road, blob trees.
2. PIPELINE (by eye, no maker breakdown found online): scanned or photo-grade PBR materials on every big surface, game-asset-quality trees (real branching + leaf cards), cars and props, stylised characters as cards, then a bright saturated grade with bloom. The cartoon feel comes from colour, light and the cast; the surfaces themselves are realistic.
3. LAYERS. 34/40 frames (85 %) stack near (cut-off foreground object or ground), mid (characters) and far (backdrop to the horizon, lighter and bluer). The 6 without are inserts and close shots against a wall.
4. WEATHER/PARTICLES. Moving FX in 18/40 frames (45 %): rain + fog (#21 cockpit, #22 night, #24 storm), wind-blown leaves and debris (#24), crash debris (#21), sparks, embers, torch flames, fire + smoke column (#22/#25), dust motes in light shafts (#23).
5. LIGHT. Day: hard sun from the side or behind, crisp shadows, bright saturated sky. Night (13/40): navy sky + moon, warm practicals visible in 16/40 frames (headlights, porch lamp, lanterns, torches, fire, neon), fog or haze separates the layers.
6. A/B PROOF (sheet s62_scanned_vs_procedural.jpg): same set, same camera and light. #23 assay office (test_assay.py PHOTO=1 DRESS=1): scanned CC0 floor/counter/plaster (wood_floor_worn, wood_table_001, painted_plaster_wall, rough_wood) reads far closer to Rick than our procedural planks. #21 road (test_kitroad.py KIT=photo, ROADTEX=asphalt_02): scanned asphalt matches Rick's road grain (tex 10.6 vs 2.3); Poly Haven tree models have real branching but render dark olive: they need Rick's bright lime grade, translucency and a dense tree line. AgX turns sat yellows white (S60): use Standard view for gold/yellow heroes.
Conclusion: the gap is ASSETS, not the engine. Our procedural surfaces and blob trees cap us below Rick; scanned PBR surfaces and game-quality trees, cars and props close it. Blender can render them; Fab/Megascans (Standard License = usable in any engine) is the biggest free library of them but needs the owner's sign-in on the PC.
- S59b (18:07Z): test_rvkstreet.py STREET360=1 STREETPROPS=1 reverse view now has parked cars + bins both ways (props from y -60 when STREET360) and a house row closing each street end (no open-sky gap). tests/s59b_street360_reverse_props.jpg. Per S62 the road should next take a scanned snow/asphalt surface.
- S62 follow-up (18:04Z): Poly Haven trees in test_kitroad need TREEHUE .55 TREESAT .9 TREEVAL 6 LEAFTR .4 to approach Rick's green (leaf px 62,89,46 vs Rick 42,99,81 / 37,83,55); canopy interiors stay darker than Rick's (his trees look game-asset lit). Megascans trees are the next test.
- S62 (18:11Z): kit/acgfetch.py = scripted ambientCG CC0 fetch (search + 2K-JPG zip, same keys as phfetch.tex); test_kitroad ROADSRC=acg ROADTEX=Asphalt031|Asphalt033. Neither matches Rick's bright-pebble asphalt (031 too grey-smooth, 033 too dark); Poly Haven asphalt_02 closest so far. Owner 18:07Z: Fab/Megascans via a scripted headless browser on the PC (Playwright under D:\AI\fab-browser, owner signs in once himself).

## S63 Megascans acquired headless (Dec 7 18:15-18:50Z)
- Route that works: UE 5.8 Fab plugin exposes a Python-callable Fab tool API (search, listing, install). Search needs no login; install needs Fab sign-in, done once by the owner through Epic's own page in his normal browser (the Playwright browser hit an endless CAPTCHA: never bypass). 18 free Megascans (glTF, 2K, 505 MB) in D:\AI\megascans\items\<name>\ + LOG.md: Asphalt Road, Lawn Grass, Urban Ground Grass Lawn 01, Wood Planks, Gravel, Ground Gravel, Grass Clumps, Wild Grass, Birch/Oak/Maple/Beech trunks, Granite/Small Limestone/Sharp Rock, Boxwood (2.1 M verts), Elderberry, Fern. Free tier has NO full leafy trees (Megaplants none free) -> Poly Haven trees. All 9 tested glTFs load in Blender 4.2 with textures (surfaces = textured planes; plants = "standard/..._nonUE.gltf").
- UE derived-data cache defaulted to C: (leaked ~1 GB): moved to D:\AI\ue5\ddc. Check this on every UE run.
- Kit: test_kitroad.py KIT=mega (MEGADIR, mega_tex/mega_gltf finders, Boxwood + rocks on the verge), pushed to mvp-media claude/project-thread-uo8zb7 sets-kit/ (9de22ba) with README_PC_MEGA.md.

## S66 (2026-12-07 19:13Z) Assay office #23 16.5 s: camera + warm/cool split
- Recipe J: `PHOTO=1 DRESS=1 PHPROPS=1 MOTES=1 LIGHT=rick BY=4.4 CASEX=0.9 STOVEX=-0.3 STOVEW=260 COOLWIN=1 COOLW=120 CHAR2=1 CAMFILL=150 TINC=.55,.45,.32 CW=1.1 PENDW=90 EXPO=-0.8 CAMLOC=0,-2,1.7 YAW=16 PITCH=76 LENS=16`.
- Rick's interior camera stands at the near end of the counter, ~1.7 m high, looking down its length (counter = near edge-cut layer bottom-left, cast beside it, stove/hearth + price board centred far). Our earlier camera stood mid-room facing the back wall (counter side-on, ceiling 35 % of frame).
- Rick lights the cast from the camera side (warm soft key, hidden) while the set stays in pools; pendant at 90 W not 220 (ceiling was white-hot). Tin ceiling tan .55/.45/.32.
- Numbers J vs Rick: luma .335/.339, p98 .97/.96, tiles rich 43/43 %, mid 57/57 %, fine median 1.24/1.29. Remaining: our wood colourful 64 vs 55 (counter too orange), Rick's floor planks show dark seams, cool window light hardly reads.
- Sheet sheets/s66_assay_rick_vs_af_vs_j.jpg (Rick | before | after).

## S67 (2026-12-07 19:20Z) Megascans storm road (PC) + garage dressing
- PC (mvp-bridge claude/project-thread-uo8zb7 e18f030, ue5-sets/test_rain_ms.py): Megascans asphalt/gravel/lawn/grass clumps/rocks/birch/fern beside Rick #24 48 s. EEVEE 64 spp 25 s, Cycles 128 spp 33 s at 1080x1920. Rick/EEVEE/Cycles luma .32/.33/.47, sat .20/.10/.06, colourful 8.5/5.4/4.7. Megascans meshes are in cm (scale .01). Gaps: Rick's verges glow green in the headlights, darker blue cloud deck with a sun burst behind the tree, our car is a box. Sheet sheets/s67_megascans_road_rick_eevee_cycles.jpg.
- Garage (test_garage.py PHPROPS=1 CAR=1, a8): Poly Haven tool chest, shelves, tool cart, jerrycans, generator, tyres, drill press, floor tools. Multi-part glTF props import as several root objects: parent them to one empty (ph() fixed in test_garage + test_assay), steel_frame_shelves_01 imports 10x (use _02). Rick's garage shot is about the hero car; with a car + 3/4 camera the composition matches, but our stylised_car2 reads as clay next to Rick's detailed cruiser. Weakest asset now = CARS (grille, bumpers, lamps, panel lines, wheels). Route: free Fab-licensed cars via the PC's UE Fab API (owner allowed 17:18Z). Sheet sheets/s67_garage_rick_vs_a8.jpg.

## S68 (2026-12-07 19:23Z) car detail fallback (cloud)
- rickset.stylised_car2 env CARDETAIL=1: LED strip lamps in dark housings, slatted chrome grille, lower intake, rear diffuser, plate, sills, door seams (paint shader X bands under the beltline), chrome handles; parts ray-snapped onto the body surface (the subsurf nose bulges ~4 cm past L/2, so fixed offsets were buried). CARBLUNT=1 = blunter nose/tail caps. Reads more like a production car but still softer than Rick's game cars; owner said "get free Fab cars" 19:21Z, PC claiming them now. Test: test_car.py LINEUP=1 CARDETAIL=1 CARBLUNT=1 (bg/car/d2.png).

## S69 (2026-12-07 19:3xZ) free Fab cars (PC, owner 19:21Z "get free Fab cars")
- ~55 free car listings on Fab; 10 installed via the UE Fab API to D:\AI\fab\cars\ (log D:\AI\fab\cars\LOG.md, bridge ue5-sets/fab_cars_LOG.md, commit 19e0fea). No EULA click needed.
- Fab Standard (usable in Blender, no credit): Free American Sedans (taxi/police/classic, fbx), 4x4 Overland SUV (glb), Police Car EWave444 (glb, 290k verts), Generic Sport Coupe (fbx), Sedan Car Aligned Games (fbx, low-poly).
- CC-BY (needs an author credit -> conflicts with owner Dec 4 "no credits"; reference only unless owner says): Compact Hatchback, Mini Pickup 1, Car Free, Van, PostVan.
- Still (ue5-sets/out/fab_cars_sedan_suv_coupe.jpg): real production-car forms (grilles, lamps, panel lines) beat our procedural stylised_car2 clearly; flaws: SUV tyres translucent, sedan rims plain, paint toy-like, scene plain. Only one realistic free modern sedan and one SUV; Rick's Audi-style SUV not available free. Next: drop the coupe/sedan/SUV into the Megascans road + garage with Rick clearcoat (sky reflections), fix tyre material. Sheet sheets/s69_fab_cars_rick_vs_fab_vs_procedural.jpg.

## S70 (2026-12-07 19:4xZ) Fab cars on the Megascans day road (PC, bridge 589b84b / 2a47137)
- v1 washed out (luma .72, sat .10, colourful 26 vs Rick #21 18 s .50/.39/89): Nishita sky seen by camera + AgX. v2: Standard view -1 EV, camera sees a deep-blue gradient (Nishita only lights/reflects), lime-tinted Poly Haven tree rows, warm 3/4 sun, saturated clearcoat -> luma .46, sat .33, colourful 65. Fab Standard cars only (owner 19:30Z: CC-BY reference-only).
- Left: framing (Rick's cars fill half the frame, near car edge-cut), lighter cyan zenith + clouds, coarser bright asphalt, one white edge line, rounder canopy. v3 asked of the PC. Sheet sheets/s70_fab_road_rick_v1_v2.jpg.
- v3 (bridge c84d65e): edge-cut red coupe left, teal SUV 3/4 front, lighter cyan sky, half-size bright asphalt, white edge line: luma .47 sat .31 colourful 56 (Rick .50/.39/89). Remaining: cars still a bit far (road foreground ~40 %), empty sky right, one tree species, no panel tree reflections. Sheet sheets/s70_fab_road_rick_v2_v3.jpg.
- S71 v4 + police (bridge f0d922b): cars fill ~60 % of width, cloud puff low right: luma .475 sat .31 colourful 57 (Rick .50/.39/89). Police sedan (Free American Sedans FBX): body parts import rotated 90 deg -> re-orient (x,y,z)->(-x,z,y), wheels/doors re-seated, textures reloaded from the pack's Texture/ folder, rescale only the top root (5.0 m). Open: mirrored "POLICE" door text, far door ajar, low-poly flat shading, puff cloud blobby, no tree reflections in paint. Recipe = ue5-sets/fab_road_still.py. Sheet sheets/s71_fab_road_v4_police_vs_rick.jpg.
- S73 v7 (bridge 3977823): Poly Haven CC0 trees jacaranda_tree, island_tree_02, fir_sapling (D:\AI\polyhaven\trees, LOG.md) mixed 60/25/15 with lime grade, instanced: canopy rounder/brighter; luma .48 sat .36 colourful 60.5 (Rick .50/.39/89). Lesson: UE 5.8 editor writes ~580 MB shared caches to C:\Users\...\AppData\Local\UnrealEngine\Common (Zen + DDC) even with a D: DDC variable: close the editor after Fab installs; set UE-SharedDataCachePath + Zen data path to D:. Police glass panes unverified. Sheet sheets/s73_fab_road_v5_v7_vs_rick.jpg.
- S74 garage + Fab police (bridge 24c7d96 v1, e9f3cf5 v2; ue5-sets/fab_garage_police.py): v1 car fills ~45 % like Rick (better); v2 moved the car back to y 5.4 and it shrank to ~25 % (regression), ramp tiny. Use v1 placement + open-frame ramp beside the front wheel + glass panes. Sheet sheets/s74_garage_rick_v1_v2.jpg.
- S75 garage v3 (bridge e9ad3f4): framing matches Rick (car ~45 %, open ramp at right-front); colour off: luma .35/.46, sat .08/.19, colourful 17/32 (EEVEE port lost A4 warm grade). v4 + storm road v2 (headlight-lit verge, Fab SUV) asked. Sheet sheets/s75_garage_police_v3_vs_rick.jpg.
- S76 (bridge 624cbea): garage v4 Standard +0.3 EV SAT 1.55 luma .45 (Rick .46) but walls too yellow; colour gap needs coloured props not global SAT. Storm v2 (fab_road_storm.py, Fab SUV from behind, forward headlight cones): luma .40 sat .15 colourful 18 vs Rick .32/.22/20; horizon haze too wide/bright, road mirror-like, verges dark (Rick: two lime strips glowing toward the horizon, narrow horizon burst). v3/v5 asked. Sheet sheets/s76_garage_v4_storm_v2_vs_rick.jpg.
- S77 (bridge d04b6cc): garage v5 CLOSED as still (grey-cream walls .52/.48/.42, SAT 1.3, colour from props: red chest, yellow jack, blue drum, own SAFETY FIRST poster): luma .45/.46, colourful 44/32. Storm v3: narrow horizon burst + lime verges right, but grey (sat .11 vs .22); Rick's storm is blue-violet with navy cloud shapes and a sky-tinted wet road. v4 asked. Sheet sheets/s77_garage_v5_storm_v3_vs_rick.jpg.
- S78 storm v4 (bridge f421473): slate blue-violet world/fog, navy cloud bands, blue road sheen: sat .27 colourful 31 (Rick .22/20) = colour solved; verges went flat neon (too bright, no texture), road narrow, centre glare river. v5 asked. Sheet sheets/s78_storm_v3_v4_vs_rick.jpg.
- S79 storm v5 (bridge aa92960) CLOSED as still: luma .36/.32, sat .22/.22, colourful 26/20; dim textured verges, 14 m road, delineators. Recipe ue5-sets/FAB_ROAD_RECIPE.md + fab_road_storm.py. Sheet sheets/s79_storm_v4_v5_vs_rick.jpg.

## S80-S81 (2026-12-07 ~21:1xZ) scene kit + our own Reykjavik street
- sets-kit/scenekit.py (mvp-media claude/project-thread-uo8zb7): 6 presets (interior_counter, garage, day_road, storm_road, town_street, night_street) = script + env recipe + Rick target (luma/sat/colourfulness/texture, lookone-equivalent incl. jpg q60) + notes; `check PRESET img` prints PASS/FAIL per number. Night band = 14 Rick frames #21-#25 at luma < .33: luma .26, sat .43, colourful 41, tex 6.7.
- Town #24 v3 (bridge 1e974a5): Fab white Overland SUV cruiser with light bar, Fab parked cars, Poly Haven tree mix, street props, 3D cumulus, soft widening plume. luma .62 sat .23 (Rick .58/.29).
- Reykjavik street (our scene) v2 (bridge 0ddb654, ue5-sets/fab_rvk_street.py, run_rvk_street.ps1): scanned packed-snow road + paving (ambientCG Snow010A / PavingStones138), CC0 street props, Fab Standard cars with raycast snow caps, near white SUV edge-cut. night_street check PASS: luma .275/.26, sat .58/.43, colourful 36/41, tex 7.3/6.7 (R6 tex was 3.5-4.7).
- Lessons: at night cut saturation on the sky/snow only (global SAT 0.8 greyed the houses); warm practicals (1,.62,.30) clip to white above WINE ~1.6 / BULBE ~14; ambientCG corrugated steel tinted by multiply lost the house colours: keep the procedural tin walls (colour) and scan only ground surfaces.
- By eye still flatter than Rick's colourful nights (#21 26 s): stronger warm pools on the snow, more saturated facades and a nearer hero object would help. Sheet sheets/s81_rvk_street_rick_R6_fabv2.jpg.
- S82 Reykjavik v3 (bridge eef3570): warm spot pools on snow, window spill area lights, facades +15 % sat, red planter hero edge-cut: PASS luma .264 sat .52 colourful 51 tex 7.8. Grade EXPO -0.7 SAT 1.2 sky strength .8 snow tint .80,.88,1.0. Open: painted-looking tyre stripe, box planter, character small. Sheet sheets/s82_rvk_street_v2_v3.jpg.


## S83 Bookshop in the Rick tier (21:43Z Dec 7)
scenekit preset `bookshop` (test_bookshop.py KIT2=1): scanned wood_floor_worn + painted_plaster_wall, 13 Poly Haven props, CAMFILL 120 W hidden warm key, EXPO -1.05, camera from the counter end across the room (CAMLOC 1.9,-1.3,1.6 YAW 28 PITCH 82 LENS 17), near armchair edge-cut bottom-left (NEARL 0.05,-0.45,0), character on the rug. K3 vs #23 assay: luma .345/.34, sat .566/.555, colourfulness 56/55 = PASS. K1 (EXPO -0.7, chair centred) failed luma .394; a centred near chair reads as the subject, so edge-cut it. Open: plain ceiling (Rick interiors show beams/fixtures), placeholder character card. Sheet sheets/s83_bookshop_K3_vs_r23.jpg.
K4 (21:50Z): CEILTEX=brown_planks_05 scanned plank ceiling (Rick interiors never have a flat lid: #23 tin, #25 canvas) + character moved to CHARL 1.0,0.1 (~1/3 frame height, Rick near cast 1/3-1/2). luma .358 sat .553 colourfulness 57 PASS. tests/bookshopK4.jpg.

## S84 Harbour quay through the scene kit (test_harbour.py KIT2=1, 21:58Z Dec 7)
KIT2: scanned old_planks_02 deck (tint .85,.70,.58), scanned Snow010A, Poly Haven Barrel_01/02, barrel_03, old_military_crate, life_jacket, Lantern_01 (+25 W warm point), lifebuoy on the shed wall, lateral_sea_marker + ocean_buoy in the water; near barrel stack edge-cut bottom-left (NEARH). Q4 failed (sat .73, tex 4.2): saturated navy sky + box boat. Q6 = BOATS=0 SKYH .16,.24,.42 SKYZ .03,.05,.14 SAT 1.0 EXPO 0: luma .21 sat .58 colourfulness 46 tex 4.8 PASS night band (low edge). LESSONS: ocean_buoy is ship-scale, never on a quay; the night sky must be greyed to ~.16,.24,.42 or it owns the frame (same as rvk S80). Open: boats (box hull reads as a block: needs a real hull, ask PC for a free Fab Standard fishing boat), character hidden behind the lamp pole, tex at the low edge. Sheet sheets/s84_harbour_Q4Q6_vs_r21.jpg.

## S85 No plain blocks: block census + detail pass (owner 21:51Z "everything simple looks like blocks"; 22:1xZ)
- kit/blockprobe.py (run as a 2nd -P after any build): lists meshes under 300 verts with no image texture by frame share. Before: harbour sheds/roofs/windows/piles/lamps ~0.55 of frame in plain blocks; bookshop counter, beams, shelves, uprights, rug, till, window frames.
- kit/detailpass.py: colour_pbr(tex, rgb) = scanned surface whose MEAN colour equals rgb (diff desaturated to keep_hue, scaled by rgb / mean luma) - fixes the S80 "scanned corrugated loses the house colour"; run(rules) swaps every plain low-poly mesh by name/material match and bevels every <=64-vert box (3 segments, weighted normals); book_spines() = leather grain + dark head/tail bands + gold title strip on every book; add_grain(mat, tex) lays scanned grain/normal over a procedural pattern (rug).
- kit/buildings.py shed(): gable prism + two sloped corrugated sheets with overhang, slope-following roof snow, fascia boards, ridge cap, corner trims, concrete plinth, framed windows with mullions + sills, plank door with frame + lit door lamp, downpipe; _ribs() adds phone-readable corrugation (the scan ribs are too fine).
- Harbour: Poly Haven street_lamp_01 (3.9 m) replaces pole+ball lamps; point lights must sit at 3.72 m UNDER the lamp head or the housing blocks them (q8 luma .156 fail -> q9 .191 pass). Q9 luma .19 sat .58 colourfulness 45 tex 4.6 PASS. Bookshop K7 luma .30 sat .59 colourfulness 54 PASS.
- Open: boats + nets/rope (Fab on PC), sky upper third empty, cream books on the counter, lamp shades plain cones. Sheet sheets/s85_detailpass_before_after.jpg.
Q11 (22:03Z): fixed shed colours (red hero, teal, white, mustard; colour_pbr keeps them), EXPO .35: luma .22 sat .59 colourfulness 52 tex 5.4 PASS. Street v4 on PC (bridge b968790): narrow tyre tracks, planter_box_02 1.4x + fir_sapling (_b only: the gltf holds 3 saplings) + bulbs, character CHY 4.3 ~1/3 frame: luma .267 sat .52 colourfulness 50 tex 6.71 PASS; bulbs too big/floating; houses still plain blocks -> v5 detail pass asked 22:03Z.
K10 (~22:05Z): ph() in test_bookshop returned None (so till swap etc. never used returns) - fixed; Poly Haven hanging_industrial_lamp (1.34 m drop) replaces cone shades, pendant light moved to RH-1.42 under the shade; fir_sapling keeps only fir_sapling_a (centred). luma .307 sat .577 colourfulness 54 PASS. Preset bookshop now DETAIL=1.
Q12 (~22:08Z): buildings.rope_coil (spiral curve, 2 layers, diagonal-band rope shader) + net_drape (sagged grid, brick-mortar alpha mesh); coils read at phone size; luma .22 PASS. Curve has no use_uv_as_generated in 4.2: use Object coords.
S86 (~22:12Z): buildings.fishing_boat() own-built: lofted hull 14 rounded sections (bow pinch + sheer rise) + subsurf, hull paint with black boot stripe / hull colour / white sheer band by Object Z, plank deck, rails + stanchions, tyre fenders, wheelhouse (painted_plaster_wall white; rusty_painted_metal too grungy for the Rick tier) with lit framed windows front/side/aft (panes must sit IN FRONT of their frame boxes), aft door, roof band, radar mast, foremast, gantry. Q18 hero (FB1X 2.4 FB1Y 13): luma .22 sat .57 colourfulness 52 tex 5.3 PASS. Close-up q17 reads as a real boat. Fab boats still preferred if the PC finds free Standard ones. Sheet sheets/s86_harbour_boat.jpg.

## S87 Night framing (22:15Z): Rick night frames (15 of #21-#25 at luma < .33, /tmp night grid) are framed TIGHT: sky 10-25 % of frame, character 35-50 % of frame height at 2-4 m, foreground props at the frame edges. Our Q18 wide had 35 % empty sky and a tiny character (tex 5.3). Q19 = camera 1.3 m high, pitch 84 (6 deg down), character 2.6 m from camera, boat moored beside: tex 6.4 (Rick 6.7), luma .25 sat .54 colourfulness 51 PASS. Q20 moved the near barrel stack into frame: a near prop that fills 1/4 of the frame reads as the subject (same as the bookshop armchair): keep near props to a corner sliver. Preset harbour = Q19. Sheet sheets/s87_night_framing.jpg.

## S88 Street v5 + colour fix (22:42Z)
- PC v5 (bridge 8795ed7): every house rebuilt with colour-true corrugated siding + _ribs, scanned roofs, framed windows/doors, trims, fascia, gutter, downpipe, plinth; poles/bins/steps scanned; 4 cm bulbs wrapped on the fir. Block census 0.78 -> 0.00 of frame; night check luma .265 sat .55 colourfulness 52 tex 7.35 PASS (tex above Rick 6.7).
- BUG FIXED in detailpass._mean_luma: Blender byte-image pixels are sRGB-encoded; the mean must be linearised, else colour_pbr is ~3x too dark/grey (PC found it). rgb passed to colour_pbr is LINEAR albedo: dark wood ~(.09,.035,.012), not sRGB-looking (.30,.17,.09) which now renders pale. Bookshop K13 retuned (CEILT .30,.18,.11) luma PASS; harbour Q21 shed colours now read red/teal, luma .27 sat .53 tex 6.5 PASS.
- Sheet sheets/s88_three_scenes_now.jpg.

## S89 Fab boats (01:21Z)
PC pulled 3 free Fab Standard boats to D:\AI\fab\boats (bridge f14737a, ue5-sets/boats/LOG.md): Duong Tr fishing boat (12 m, 2.4k tris; Vietnamese style with a national flag, wrong for Reykjavik: flag must go if ever used), Megascans wooden boat (4 m rowboat) and medieval harbour boat (3.6 m) at _low tier. Verdict: our own buildings.fishing_boat stays the Reykjavik trawler; the two Megascans rowboats are good moored dinghies / quay props. Lessons: Megascans _low zip (raw = millions of tris); Fab downloads land in C:\...\Temp\FabLibrary (~70 MB left there; C: 15.6 GB free); ASCII fbx won't import in Blender, use the glb. Antigravity T029 (per-object detail bar) on main d386003. Sheet sheets/s89_fab_boats.jpg.

## S90 Five-station check on our scenes (rule 657; 01:37Z)
- kit stations_bs.sh / stations_hb.sh render hero, reverse, high corner, low close, insert at 270x480.
- Bookshop: reverse showed open sides (no right/front wall) and black seams. ROOM360=1 adds right wall with back-room door, front wall with shop window + display platform with book stacks, entrance door with glass, right-wall shelving (instanced copies of the back run), and an outer SHELL box so any seam shows wall not void. book_spines must run once (second call turned every book white: now idempotent). Countertop at insert distance needs a real tabletop scan (wood_table_001 tile .6; wood_table_worn reads as fur). Insert adds binder_notebook + vintage_binocular.
- Harbour: reverse looked onto an empty bay. FARSHORE=1 adds three far-shore hills with ~200 houses ON THE SHORE STRIP IN FRONT of the hill (inside the hill they vanish), two lit windows each (FARWINE 10) + shore lamps: reads as a town with reflections. MOREBOATS=1 adds 3 more moored boats. Wheelhouse pane emission .9. Parallel blender runs race on phfetch downloads (.part rename): warm the cache first.
- Sheet sheets/s90_five_stations.jpg.

## S91 Moving FX layer (01:41Z)
kit fx.py: snowfall() = particle system on a hidden emitter plane instancing ico flakes (emissive .25 so flakes read on navy), NEWTON with object_align velocity (gravity 0), brownian flutter, optional near flakes keyed in front of the lens; chimney_smoke() = ONE metaball chain with layer-weight alpha edges, keyed sway; lamp_flicker() +-4-5 % energy every 6 f; water_ripples() keys the Wave phase. Stills must frame_set(~120) so particles exist; motion blur on. Harbour FX=1: luma .27 sat .52 tex 7.0 PASS (snow lifts tex to above Rick). Bookshop FX=1: snow between glass and street card, PASS. Presets carry FX=1. Sheet sheets/s91_fx_layer.jpg.

## S92 Fold of Antigravity T029 (Rick per-object detail bar, 56 frames, 283 objects #21-#27; data/T029_set_object_detail_R1.md; 01:43Z)
- MEASURED: 98 % of Rick set-object area is tier A (scanned/photoreal surface + modelled sub-parts, 58 %) or B (textured simple shape, 40 %); tier C primitives only 2 %, never a hero prop or main building (only distant blob trees, a diagram cutaway, one blocky step).
- House walls median tier A with ~8 sub-parts (trims, eaves, cornices); doors A ~4.5 parts; windows B ~4 parts; cars A ~11 parts; grass = 3D blades always.
- WEAR: house walls none 22/27, doors none 6/8, cars none 8/10: Rick sets are CLEAN; grime only on ground, rock, castle walls. -> buildings.py now defaults to clean scans (corrugated_iron roofs with ribs, white_planks_clean doors); rusty/weathered only via ROOFTEX/DOORTEX.
- Bevels: walls/doors/windows mostly SHARP (soft only on masonry/rails); trees/cars/lamps rounded. Our 3-segment bevel on everything may over-round walls (open: cap wall bevel ~1 cm).
- Packs: no Megascans/Synty/Poly Haven verbatim; vehicles look like customised mid-poly BlenderKit/Sketchfab-style models; cross-video reuse -> in-house Blender Cycles environment library (80 % inferred). Supports our route (Blender, kit of reusable presets, real models customised).
- Top build list: ground, house wall, tree, grass, road, car, door, castle wall, rock wall, window, sign, terrain, banner, fence, tent (then lamp post, rail, cart).

## S93 Daylight customs quay (script S04-S07; 01:56Z)
buildings.customs_hut (shed scaled 2.8x2.6x2.5 + sign board with own text), boom_barrier (cabinet + striped arm on a pivot empty, BAROPEN deg; built in LOCAL coords and parented without inverse: parenting with matrix_parent_inverse before a view-layer update shifted every part), fish_stall (trestle table, ice trays, rows of silver fish, striped awning, price board). Day relight via env: SKYH/SKYZ, sun SUNC/SUNEL/SUNAZ/MOONE, HAZE/HAZEC, LAMPW 0. fx.snowfall emitter plane rendered as a grey lid in day light: now transparent material + no shadow. Preset harbour_day: luma .51 sat .42 colourfulness 73 PASS vs #21 day. Open: day sky needs Rick-style big 3D cumulus.

## S94 Christmas Eve living room (script S12/S15/S17/S26; 02:10Z)
test_livingroom.py: 6x6x2.7 m room, scanned wood floor + plaster walls + white plank ceiling, back-wall window onto a night street with FX snow, Poly Haven sofa/armchair/bookshelf/ottoman/plant/frames/clock, own floor lamp, fir_sapling_a x3 rotated copies (TREEFULL) = a full tree, 70 warm bulbs, baubles, star, presents, Advent candle arch. First render already in the #23 band; the work was framing: portrait 405x720 at 17 mm shows ~30 % ceiling, so 20 mm PITCH 78 YAW 14 with the cast 2.2 m from the lens. Picture frames from Poly Haven face -Y (rot 0 on a back wall; 180 shows the back). Final l6: luma .348 sat .576 colourfulness 56 PASS. Preset livingroom (da3cb5a).

## S95 Print shop (script S09/S10/S23; 02:15Z)
printshop.py on the bookshop room (PRINT=1): own-built Albion-type hand press (cheeks, crown, platen, carriage + bed + forme, open tympan, bar lever, rounce wheel, gold crest), type-case cabinet (12 drawers, brass pulls, slanted case), work table (paper stacks, ink slab, brayer, books), tied paper bundles + book stacks on the floor, one drying line of own printed sheets (PIL-drawn, Icelandic words, value x0.72 or they glare). Two lines of 8 full-size sheets covered the top third: one line, 0.24x0.32 m, 75 % filled. Blender python has no PIL: sheets drawn by the system python via subprocess. p2 luma .324 sat .584 PASS. Preset printshop (cb537bc).

## S96 Bookshop exterior + snowy day street with red postboxes (script S02/S03/S11; 02:34Z)
buildings.shopfront (painted timber front, riser, frame + mullions, fresnel glass, shallow lit interior box, two bare display steps with 2 own wooden toys + tags = "bare toy window", glazed door, fascia with own gold lettering) and buildings.postbox (pillar or wall, red painted-metal scan, domed lid, slot hood, white plate with own word BRÉF, snow cap). test_rvkstreet.py SHOP=1 hides the generic windows/door of that facade stretch. Day light lessons: (1) sun azimuth must light the facade the camera sees (MOONAZ 60 for the left side; 140 left it in shade = everything sky-blue, sat .61 FAIL); (2) halve sky strength (SKYS .55) or snow takes the sky colour; (3) colourfulness comes from house paint, not grade: SEED 7 (yellow shop house) 91 vs blue house 39-44; (4) level camera 24 mm keeps the snow sidewalk under ~25 %. d4_7 luma .559 sat .446 colourfulness 91 PASS #21 day. Preset street_day_snow (0ff64cd). Open: day sky still lacks Rick's big cumulus; window display reads dark from outside at day (glass reflection).

## S97 Five stations on the new presets (02:40-03:25Z)
livingroom reverse FAILED first (bare camera-side walls): FRONTDRESS=1 adds vintage cabinet, painted cabinet, frames, green chair, basket, plant, dining table + 2 chairs. A caged industrial pendant blocked the hero view: off by default (PEND=1). printshop: press read as tread plate from behind: cast iron now rusty_painted_metal. street_day_snow: reverse/high need STREET360=1 (~20 min/still at 270x480 on cloud CPU) and STREET360 ignores STRANDS, so day presets set BULBE/BULBW 0. The close insert showed tin facade through the shop glass: test_rvkstreet houses have transforms applied (location 0,0,0), so filters must use bound-box centres; the shop volume is now boolean-cut out of the house. Sheets s97_*.jpg.

## S98 Day cumulus (03:35Z)
CLOUDN/CLOUDSZ/CLOUDEL on test_rvkstreet + test_harbour: 8 clouds 2.6x size at 14-31 deg elevation (0.25-0.6 of distance) read as Rick's big day cumulus; 14 small ones at 1.2x read as toy puffs; clouds at elevation <15 deg hide behind the houses. Puffs white lit (.95), blue-grey belly (.55,.6,.72), low self-glow .2. Baked into street_day_snow and harbour_day (bb39aa3, bf503d2). Sheets s98_*.jpg.

## S99 Frame-to-frame noise from stills (04:00Z)
livingroom at 405x720, frames 120/121 (FX keyed). Seed-only difference (same frame, animated vs fixed seed): mean 1.51, p99 12, 3.4 % px > 6 levels, concentrated in the tree (bulbs + needles), pachira, rug, edges (heat map s99_livingroom_seed_noise_heat.jpg). Fixed seed frame-to-frame: 0.17 (real FX only). Animated seed 32 vs 96 spp: 1.38 vs 1.07. Rule for builders: fixed seed, OIDN, samples are not the fix. Added to BUILDER_HANDOFF.md. Shop window from outside stays dark even at SHOPLIT 8 / IOR 1.15 (grazing view = reflection); left at defaults, open.

## S100 Blind second readers (03:50-04:35Z)
Three fresh reviewers, each shown 6 pairs (our preset next to a Rick #21-#25 frame, random A/B, not told which): 18 of 18 ours identified; closeness 55 / 35 / 48 % (round 3 after fixes: interiors 60-65, night harbour 45, day exteriors 25-35). Stable gap list: (1) even lighting, no key pool/falloff, no fog/glow; (2) flat skies, sphere clouds; (3) mixed style: photoreal beige interiors vs toy exteriors; (4) empty lower thirds; (5) flat exterior materials (walls, snow, water). Rejected suggestions that contradict measured Rick data: DOF (T025 off 90 %), grime (T029 clean). Lesson: band checks (luma/sat/colourfulness) pass while a viewer still spots ours every time: the bands are necessary, not sufficient; run a blind pair check before calling a set ready.

## S101 Fixes from the blind readers (04:00-04:30Z)
Interiors: one warm SPOT key (KEYSPOT) for a pool + dark falloff; CAMFILL kept but LIGHT-LINKED to the cast only (CASTLINK=1, Cycles 4.2 light_linking.receiver_collection) so the room is not flattened; ceiling beams + pendant pool (BEAMS); teal walls + cool window fill vs warm practicals instead of beige. Night harbour: moon disc (ported S55; the port had dropped the glow plane's material = grey rectangle, fixed), near mist fog HAZES 6 / HAZED 140, compositor fog-glow now env (GLOWMIX/GLOWTH/GLOWSIZE in rickenv), near-deck clutter NEARDRESS, near snow NEARSNOW 4. Day: sky .05,.18,.62 zenith, many-lobed tall cumulus (CLOUDLOBES/CLOUDTALL/CLOUDFLAT/CLOUDSZ in rickset; CLOUDTALL > 2 detaches lobes into bubbles on small clouds), harbour sun 32 deg (Rick's look over December realism, rule 604).

## S102 Exterior materials (04:30Z)
Day street: WALLSWAP=1 scanned corrugated walls per house colour (TINK 1.3), PHLAMPS=1 Poly Haven street_lamp_01 replacing cylinder+ball lamps, CLOUDDISP .06 billow displacement (breaks sphere outlines). Open: snow/water planes still uniform, wide framing (builder camera), generic dressing; exteriors remain the weakest area.

## S103-S104 Snow life, water ripples, round-4 blind check (04:45-04:58Z)
Day street SNOWLIFE=1: footprint trails (flat ellipses, shadow-blue .26,.32,.48; lighter ones read as bumps) + drifts against the facades. Harbour water: the wave texture ran on Generated coords of a 3 km plane (km-scale waves = flat plane); WRIPPLE=1 puts metre-scale waves + noise chop on Object coords (WSCALE 1.2, WBUMP .5). Moon MOONA 3.8 (6.5 read as an oversized CG moon). Exterior SAT 1.0 drops colourfulness to 58 (FAIL #21 band): keep SAT 1.2.
Round 4 blind reader on the SAME Rick frames as round 2: 35 % -> 53 % (night harbour 35 -> 55, day harbour 30 -> 40, day street 25 -> 45, interiors 58-60). Still 6/6 identified. Remaining: one coherent material style (Poly Haven photoreal furniture vs clean toy exteriors), sphere-ish clouds, empty lower thirds in wide framing (builder: medium shots), stamped-looking footprints, pure primary facades.

## S105-S107 Rick finish layer, post-pass, blind rounds 5-6 (Dec 9 2026, thread "Make sets look like Rick's", 19:26Z)
- rickfinish.py (mvp-media claude/project-thread-yzrarr 8460fba/8740533): painted_sky mixes a streaky cloud layer into the world Background colour. Noise is projected on a flat dome (x/(z+.12), y/(z+.12)), stretched (PSKYSTR), fades at the horizon, and gets shaded tops/bellies from an offset noise. It replaces the metaball puffs (objects named cloud* get hidden). comp_finish adds LGG lift-cool/gain-warm and a vignette. scenekit FINISH turns it on by default for every Reykjavik preset (RKFIN=0 turns it off).
- Painted streaks read like Rick #21 day skies and the #25 night bands. The sphere puffs were the reader's top sky complaint (S100).
- Day: Rick sky = bright azure (SKYZ .10,.40,1.0, SKYH .62,.80,.98, SKYS .8). Our old navy zenith read as wrong.
- Interiors: warm golden grade (lift 1.05,1,.95 gain 1.10,1,.86), light vignette (.15). A cool/neutral grade and a heavy vignette read as "realistic render, not Rick".
- Framing (street): camera 1.2 m, character ~2.8 m away, 3 deg up-tilt. The wide 1.5 m view left half the frame as empty snow (S104 "empty lower thirds").
- Post-pass rickfinish_post.py (MODE=day|night|interior) gives the same result on a saved .blend as the in-build version (s105_cmp_pp.jpg). Sent to the Reykjavik thread for the pilot sets W/G/D/N.
- BLIND round 5 (Sonnet reader, 3 pairs): day street 55 %, living room 60 %, night harbour FOOLED the reader (it picked Rick #25 as the imitation). Round 6 after the fixes: day street 60 %, print shop FOOLED (it picked Rick #23 mine as the imitation), day harbour 65 %. Sets are now about 60-65 % (up from 53 %).
- Remaining giveaways (round 6): exterior facades flat primary paint (desaturate, add haze and horizon glow); plain box buildings (clapboard, trims, signage); flat snow ground; flat cyan water without reflections; sparse foregrounds (rope, crates, kerb, grass).

## S108 Sign lettering fault found by the owner (Dec 9 19:40Z)
OWNER (comment on the street still): "Signage mistake... Lettering in scenes is important to be monitored for issues." The BAKARÍ blade sign hung inside the shopfront span, so the fascia hid its left third ("AKARÍ"). No check caught it. Fixes (yzrarr): blade signs stay clear of the shopfront span; signs3d.fit_text(t, maxw, maxh) shrinks any text to its board (buildings._text + signs3d._text take maxw/maxh). Also: at grazing angles the Icelandic Ð in BÓKABÚÐ reads like H, so hero signs must face the camera within ~45 deg. CHECK FOR EVERY STILL AND SHOT: zoom every in-frame word at 2x; each word is complete (no letter hidden by geometry or the frame edge unless the board itself is cut by the frame), spelled right, not mirrored, and readable. Sheets s108_sign_before/after.jpg. Also seen: in the reverse street view the curb snow banks read as blobby ellipsoids (open).

## S109 Snow bank, water, blind round 7 (Dec 9 19:47Z)
- Curb snow bank = one continuous bevel+subsurf+remesh+cloud-displace ridge (BANKOLD=1 = old ellipsoid chain). It keeps the rr random stream, so SEED house colours do not change. Day harbour water: WBUMP .15, WATERC .02,.09,.15, WROUGH .03, WCHOP 1.2 (calmer, reflective). mvp-media yzrarr a69465c/168d753.
- BLIND round 7 (fresh Sonnet reader; ours = A in all three, not told): day street vs Rick #21 dusk highway, living room vs Rick #25 tent, day harbour vs Rick #24 lawn. The reader picked RICK's frame as the imitation in ALL THREE (70-85 % confidence). Caveat: content was not matched (Rick's dusk and tent frames are unusual), which biases the reader. Rounds 5-7: 5 of 9 pairs fooled. Estimate: sets ~65-70 % of Rick on matched content.
- Reader notes on Rick's own frames, useful as what Rick does: neon-saturated lawn grass, purple-magenta dusk grade, glossy cars, flat-lit tent. Rick is MORE stylised and saturated than our "realistic" instinct, so don't over-desaturate.

## S110 Foreground sliver (Dec 9 19:56Z)
rickfinish.fg_sliver (FGD=1, opt-in): copies a scene prop (FGNAMES order) to a lower frame corner about 1.3 m from the camera, ray-snapped to solid ground. Water/sea hits are refused (the first try put a crate floating in the harbour, rule 372), and the other corner is tried. Works on street and harbour stills. Choose a prop that reads at a glance: an open empty crate reads oddly, so prefer barrels, bollards, rope coils or postboxes. Builders still dress near corners per shot (DRESSING_S65). Code yzrarr fbecfc0.

## S111 House trims (Dec 9 20:04Z)
test_rvkstreet TRIMS=1 (on by default in street_day_snow): white corner boards, an eave fascia, a grey plinth, a mid band, and a sill and head on every window. Built without touching the rr stream, so house colours are unchanged. Plain tin boxes now read as Nordic houses with sub-parts (T029: Rick walls have ~8 sub-parts). Sheet s111_street_trims.jpg. Code yzrarr 71fc8a9. Open: the harbour sheds use buildings.shed (it already has trims); signage variety; interiors are fine.

## S112 Blind round 8 on closer-matched content (Dec 9 20:04Z)
Street (TRIMS) vs Rick #24 town drive: the reader picked RICK as the imitation (fooled, 75 %). Living room vs Rick #23 mine interior: ours caught (85 %), closeness 60 %. Day harbour vs Rick #23 mine yard: ours caught (85 %), closeness 50 %. Rounds 5-8: 6 of 12 fooled. Honest estimate: exteriors with streets ~65-70 %, interiors ~60 %, harbour ~50-55 %. Interior giveaways: even warm glow -> needs distinct point-light pools (lantern/candle) with falloff, smaller textured foreground prop (not a big dark sofa blob), more small props and surface variation. Harbour: plain sheds, low-detail planks/water, needs backdrop layers (cliffs/hills) and silhouette variety.

## S113 Interior light pools (Dec 9 20:07Z)
Living room preset: darker ceiling (CEILC .14,.09,.05; a light ceiling bounces everything into an even glow), a narrower key (KEYSPOT 1100, KEYCONE 38), stronger practicals (LAMPW 500, BULBE 6), less fill (CAMFILL 70, WINW 60). The near ottoman (the "big dark blob" readers flagged) is moved out of shot (OTTL -0.6,-1.2). Medium framing CAMLOC .9,-2.2,1.35 PITCH 84. Result: distinct lamp pools with falloff, and the character reads at Rick's size. Sheet s113_livingroom_pools.jpg, code 42af807. Same knobs apply to the bookshop and printshop (not yet retuned).

## S114 Day harbour foreground + backdrop (Dec 9 20:09Z)
harbour_day now has NEARDRESS=1, MTH 380 (a taller mountain that fades into the haze behind the quay) and FGD=1 with FGNAMES barrel first. The red Barrel_01 is edge-cut in the lower-left corner, Rick's near-object pattern (R1). Code da6c9f3, sheet s114_harbour_day_fg.jpg. Bookshop/printshop retune skipped: the printshop already fooled a reader (S107).

## S115 Blind round 9 (Dec 9 20:09Z)
Day harbour S114 vs Rick #24 roadside tree: the reader picked RICK as the imitation (fooled, 85 %). It praised our barrel foreground, deep-blue sky with painterly clouds, and colourful buildings. Living room S113 vs Rick #23 mine: ours caught (80 %), closeness 60 %. Interior giveaways now: a too-clean generic render (no hand-sculpted texture), an empty rug and floor (needs layered floor props), and a grade too multi-colour with sparkle everywhere (Rick: one warm focused source, earthy tones, strong contrast). Rounds 5-9: 7 of 14 fooled. Estimates: streets and day harbour ~65-70 %, interiors ~60 %.

## S116 Interior floor props attempt (Dec 9 20:12Z)
fg_sliver in the living room: the first ray started 3 m above the camera and hit the ceiling top (a present landed at z 3.3); fixed, the ray now starts at camera height (0dada4f). The copied presents still did not show: gltf child meshes carry parent offsets, so a copy placed by its origin lands elsewhere. fg_sliver is reliable only for root-level props (Barrel_01, crates). For interiors, dress floor props in the builder by hand (presents on the rug front edge, a basket, a stool), and keep the earthy one-source grade as the next interior task. SAT .95/BULBE 3 made too little difference to bake.

## S117 Living room floor props (Dec 9 20:14Z)
FLOORPROPS=1 (default on): wicker basket edge-cut at lower right (1.05,-0.8), book set on the rug at lower left (-0.35,-0.45), side table + oil lamp beside the character. Placement lesson: with 20 mm portrait, pitch 84 and camera height 1.35, the floor only shows beyond ~1.2 m and the horizontal half-FOV is ~27 deg, so near props go 1.4-2.2 m out within ±25 deg of the view axis, at the sides, never in front of the character. Code 2c4c97c, sheet s117.

## S118 Night harbour lamp pools attempt (Dec 9 20:16Z)
LAMPW 2600 + MOONE .25 + SKYS .6 barely changed the deck: the deck is lit evenly by exposure (EXPO .35) and world fill, not by the moon. Next try: EXPO down to ~-0.3 with LAMPW ~4000 and spot cones under the lamp heads, plus one warm ground source (brazier or fire barrel) like Rick #25's camp fires. Not baked.
S118 follow-up: EXPO -0.3 + LAMPW 4000 + MOONE .3 WORKS: darker deck, warm pools under the lamps. Baked into the harbour preset (a374659), sheet s118. A fire-barrel ground source is still open.

## S119 Night street framing (Dec 9 21:36Z)
night_street with the finish: the old camera had a parked car filling the right half as a blurry dark blob and a tiny character. CAMLOC .3,3.6,1.2, PITCH 93, YAW 0: the character is at ~3 m and fills ~35 % of the height, with string lights overhead and street perspective. EXPO -0.4 + LAMPW 2500 only flattened it (not baked). Code f0ffa99, sheet s119.

## S120 Fire barrel (Dec 9 21:40Z, experimental)
rickfinish.fire_barrel(FIREB=x,y,z, FIREW): a steel drum, 7 emissive cone flames and an orange point light. It lights the deck a little, but solid emissive cones read as a glowing lampshade, not fire. NOT baked. Next: flame = noise-masked transparent emission cards (or a Rick-style stylised flame mesh with a gradient), plus an fx.py flicker. Code 3d6e495.

## S120b-S121 Flame cards; the pale disc on the night deck (Dec 9 22:01Z)
- fire_barrel flames are now 3 crossed cards (vertical yellow-to-orange gradient, a tapering shape mask broken by stretched noise, transparent outside). They read as fire (s120_fire_cards.jpg). Still opt-in (FIREB).
- The hard pale ellipse on the deck ahead of the character (also in the earlier harbour stills) is the y=15 lamp's light pool, overexposed to near-white by AgX. Ruled out by test: the lamp glass occluding (visible_shadow off), the moon disc glossy reflection (MOONGLOSS=0), the Cycles light threshold (0 vs 0.01), the light height (LAMPZ 3.0). LAMPW=0 removes it. Fix: warm orange lamps (LAMPC 1,.5,.2) at 1500 W, so the pool reads as a warm Rick pool, not a white disc (s121). Possibly related to the owner's pilot note 'haze under left foot': check pilot lamp pools for white hot spots.
Code 27fb362.

## S122 Interior grade decision (Dec 9 22:01Z)
The round-9 reader's 'earthy single-source' note compares our Christmas living room with Rick's #23 mine. Rick's #25 tent interior has a red carpet and many colours too, so the palette follows the story, not one earthy look. Kept: lamp pools (S113) and floor props (S117). No global interior desaturation (S109: Rick is more saturated than our instinct).

## S123 Earthier living room grade + blind round 10, night + interiors (Dec 9 22:03Z)
Living room: amber gain 1.12,1,.82, BULBE 2, WINW 30, KEYSPOT 1400/KEYCONE 32, LAMPW 350, vignette .3 (7b54f33). Blind round 10 (Sonnet, 4 pairs): night harbour vs Rick #25 camp = FOOLED (the reader called Rick's frame the copy); night street vs Rick #21 night yard = FOOLED (95 %); living room vs Rick #23 assay office = caught (80 %), closeness 65 % (up from 60); print shop vs Rick #25 tent = caught (70 %), closeness 70 %. Rounds 5-10: 9 of 18 fooled. Interior giveaways now: low contrast and a uniform orange (Rick: darker, richer contrast, varied materials such as pressed-tin ceiling tiles, a bar, a stove), sparse walls/carpet (more clutter), photographic softness vs bold contrasting colour blocks (deep red rug against navy and cream). Estimates: night exteriors ~70 %, day streets/harbour 65-70 %, interiors 65-70 %.

## S124 Pressed-tin ceiling + contrast (Dec 9 22:06Z)
CEILTIN=1: a procedural pressed-tin ceiling (0.3 m tiles, square ring emboss + centre rosette via bump, painted metal .40,.34,.24, metallic .55). It matches Rick #23's ornate tiled ceiling; 0.6 m tiles read as big pyramids. LOOK AgX High Contrast for richer contrast. Baked into the living room (adfea7c). Sheet s124 (before / after / Rick #23).
S124b: AgX High Contrast is now on all interior presets (print shop checked, richer and no clipping), 1976b26.

## S125 Wall dressing (Dec 9 22:08Z)
WALLDRESS=1 (opt-in): 4 frames left of the window plus a mantel clock. They sit in the dark wall zone and read as dim oval blobs, so they are not baked. Wall clutter needs its own small warm light (a picture light or sconce) to read like Rick's walls. Next session: a sconce plus frames, a bold colour block (navy/cream wall panel vs the red rug), then a blind round on the interiors. Code ba763ef.

## S126 Lit wall cluster + wainscot block (Dec 9 23:26Z)
The WALLDRESS frames now have a brass sconce with a 60 W warm point light, so they read as pictures, not dim blobs. WAINS=1: a cream planked wainscot to 0.94 m with a dark rail on three walls, a bold colour block under the teal wall against the red rug. Both on by default (57a329c). Sheet s126.

## S127 (2026-12-09, 50ef58a) trodden snow path
test_rvkstreet SNOWPATH=1 (default on in street_day_snow): noise-edged grey-blue trodden path plane at x -5.5 (PATHC, PATHA). Breaks the flat white walk a little; not enough alone.

## S128 (2026-12-09 23:56Z) blind round 11 + fixes + default-on pilot post-pass
- Round 11 (Sonnet reader, matched: living room vs #25 tent interior, print shop vs #23 mine bay, day street vs #21 lawn, day harbour vs #24 road): 0/4 fooled, closeness 55/50/60/60 %. Giveaways: interiors uniformly warm orange and evenly lit, bright glossy floor (Rick: one local practical, lower third falls dark); street snow flat white + lamp post crowding the character; harbour water/wood generic. Rounds 5-11: 9/22 fooled.
- Fixes baked (f71c543, 448fc0c): _INT grade FINGAIN 1.05,1,.93 FINVIG .42 (was 1.10,1,.86 / .15); printshop FLOORT .50,.36,.26 WASHW 10 CAMFILL 90 GLOWMIX -.6; living room FINGAIN 1.05,1,.92 FINVIG .42; street CAMLOC -5.3,1.2,1.2 YAW 16 (lamp post at frame edge, BÓKABÚÐ sign readable) + SNOWT .72,.77,.90 SNOWTILE .5 SNOWN 4.
- Tried and rejected: SNOWLIFE footprints at this framing (read as grey dots); FGD barrel sliver at 1.3 m (half the frame, hazard decal); red crate sliver (reads oddly, again).
- rickfinish_post.py is now the default-on set finish for built blends (resume thread DEFAULT_BUILD step 3): grade + painted sky + set-light presets by set-letter prefix (INTSETS G,N: fill x.55, bounce x.7, spot key cone <=50, PRACK N:2; *lampkey/*lampglow/*nlamp colour 1,.5,.2). Flags only turn off: SKY=0 GRADE=0 LIGHTS=0. Keyed energies scaled; re-run relinks what fed the old finish.
- LESSON: in a blend with compositor ink (pilot C16 chain), any LIFT above 1 in the finish turns black ink brown, and FOG_GLOW spreads white faces into ink; post-pass interior uses LIFT 1,1,.98 and GLOWMIX -.85. LESSON: the pilot compositor has a File Output node (fgmask/) that writes next to the blend on every render; mute OUTPUT_FILE nodes for test stills.

## S129 (2026-12-10 00:2xZ) harbour retune, snow undulation rejected, blind round 12
- WALKUND=1 (displaced grid sidewalk): lost the snow texture mapping and sank the feet; rejected (opt-in, off).
- harbour_day baked: DECKT .62,.56,.50 (weathered grey), WATERC .01,.05,.06, WROUGH .12. A buoy fg sliver at 1.3 m filled a third of the frame: keep barrel/bollard.
- Blind round 12 (same Rick frames as r11, fresh Sonnet reader): day harbour FOOLED the reader (it judged Rick's #24 road the imitation); living room 55 %, print shop 50 %, street 65 % caught. Rounds 5-12: 10/26 fooled. Remaining interior tells: too photographic (dense tiny book spines, scanned wood, tin ceiling), heavy bloom; street: empty clean pavement, blank foreground.

## S130 (2026-12-10 00:22Z) the vignette was broken since S105 (f50fbce)
- rickfinish.comp_finish set EllipseMask.width/height = the node's UI width, not mask_width/mask_height, and Blur factor_x .35 is a PERCENT (0.35 %). Result in every finished frame since 8460fba: flat darkening by FINVIG everywhere + a tiny sharp undarkened ellipse at frame centre (seen as a white ellipse on the living-room wall at FINVIG .42; hunted through 10 light/prop toggles, found with RKFIN=0 and a grey-world compositor test).
- Fix: mask_width .95, mask_height .95*H/W, blur factor 30 (%). Now a soft corner falloff. Blind rounds 6-12 judged the broken version (uniformly darker frames). The pilot rvk7f blends carry it; resume thread told to re-run the post-pass.
- LESSON: in bpy, node.width/height are UI sizes on EVERY node; mask nodes use mask_width/mask_height. Test compositor effects on a flat grey render and sample pixel rows, never by eye on a busy frame.
- Living room PITCH 76 (less tin ceiling, more floor props); interior GLOWMIX -0.7.

## S131 (2026-12-10) street NEARCAM (default on, 2ce0095)
- test_rvkstreet NEARCAM=1 + NEARCAMP name:dist:right:rz;... camera-relative Poly Haven props: planter_box_02 at 2.1 m / 0.95 m left, wooden_bucket_01 at 1.5 m / 0.62 m right = edge-cut lower corners, character clear. A trash can at 1.7 m blocked the character (rejected).

## S132 (2026-12-10 00:33Z) blind round 13 (first with the fixed vignette) + living room de-orange (7198d36)
- Same Rick frames: day harbour FOOLED again (reader judged Rick #24 the imitation, 85 %); print shop 65 % (reader only 60 % sure), street 70 % (65 % sure), living room 45 % (90 % sure: overexposed warm glow, photoreal clutter). Rounds 5-13: 11/30 fooled; print shop and street now near coin-flip confidence.
- Living room baked: EXPO -0.5, FINLIFT .97,.99,1.05 (cool shadows), FINGAIN 1.0,.98,.92, KEYC 1.0,.85,.65. Rick interiors keep a cool ambient under warm accents; ours was orange end to end.

## S133 (2026-12-10 00:42Z) living room: bold rug, ceiling A/B (4fc2a62)
- Readers x4 named the 'noisy photographic rug'. RUGART=1 (default on): own-design flat rug art (navy border with gold diamonds, red field, cream medallion with 8-point stars), art/rug_bold.png, HueSat value .55, roughness .95. Reads like Rick #25 tent rug.
- Tin ceiling off vs on: one reader called the plain ceiling the giveaway (it wanted Rick's tiled texture), another called the tin photoreal; kept CEILTIN=1. Living room stays ~55 % with these readers; recurring tell = 'photoreal game-engine GI, busy furniture'. DIFFB=1 (diffuse bounces) barely changes it (knob kept, default 4).
- Blind readers also flag our flat test character card (no contact shadow); that is the test card, not the set.

## S134 (2026-12-10 00:56Z) blind stills were biased by preview resolution; round 14 at 720 px = 2/4 fooled (1b0b097)
- Our blind stills were 360x640 @24 spp (denoised, soft) next to crisp 540x960 Rick frames; readers kept naming "blurry, soft, low-res". Living room same build: 55 % at 360 px -> 62 % at 720x1280 @32 spp. RULE for blind checks: render ours at >= 720x1280 and pair at 540x960 (/home/user/blindpair540.py).
- Round 14 (720 px, same Rick frames as r11-r13): street FOOLED (reader praised our storefronts/signage, called Rick #21 the imitation), day harbour FOOLED (third time). Living room 60 %, print shop 55 % caught ("photoreal wood floor, bloom, cluttered props"). Rounds 5-14: 13/34 fooled.
- Tried, no blind gain: STYLISE=k (texture pulled toward its mean colour, opt-in), SAT 1.25, DIFFB 1. Interiors GLOWMIX -0.9 baked (crisper practicals).

## S135 (2026-12-10 01:10Z) painted plank floors beat scanned wood (826ea2f)
- Readers' top interior tell after S134 = "photoreal wood floor". rickfinish.painted_planks(): Brick Texture boards (0.19 m x 1.4 m, staggered), crisp dark seams (mortar .006), two flat browns .16,.08,.035 / .12,.06,.025, long soft grain multiply, roughness .55, seam bump. Default on: printshop + bookshop FLOORSWAP=0, living room FLOORPAINT=1.
- Blind at 720 px: print shop vs #23 mine bay FOOLED the reader (it called Rick's cave walls "smeared"), vs #25 tent 60 %; living room 60 % -> 72 % / 70 % and "photoreal" disappeared from the giveaways. Remaining interior tells: evenly warm light (Rick has rim light + glowing practicals + stronger grade), flat single back wall (no foreground counter/midground layering), tidy/empty floor.
- LESSON: scanned PBR is right for exterior ground/walls (S62) but interior floors read photographic; Rick interiors use painted, flat-toned boards with clear seams.

## S136 (2026-12-10 01:22Z) night sets at 720 px (7b36814)
- Night harbour vs Rick #25 night rampart: FOOLED the reader. Night street vs #22 night castle / #25: caught at 55-60 % ("photoreal CG night street, string-light bokeh, symmetric car rows, noisy cracked road").
- Road calmed (ROADN .6, ROADTILE2 2.5, baked): no score change. Sidewalk framing (CAMLOC -5.3,1.2,1.2 YAW 16 + NEARCAM, cobbles, BAKARÍ sign readable) looks more layered but also scored 55 % (not baked; windows blow out white, WINE needs lowering if used). Night street plateau ~55-60 %: next levers = painted sky clouds at night (reader: "smooth gradient"), fewer/softer string lights, weathered wall textures.
- Running tally rounds 5-14 + spot checks: day harbour fooled 3x, night harbour 3x, day street 2x, print shop 2x; living room best 72 %; night street 55-60 %.

## S137 (2026-12-10 01:28Z) night street reframed (4712109)
- Baked: sidewalk framing (CAMLOC -5.3,1.2,1.2 YAW 16 + NEARCAM corner props), WINE .35 (warm windows, no white blowout), STRANDS 3 BULBE 12, painted night clouds PSKYCOV .72 PSKYL .42,.46,.60 PSKYSTR 1.0,1.4. Blind 720 px: 55 % at 90 % reader confidence -> 60 % at 70 %. Remaining tells: crisp clean procedural siding/cobbles, symmetric empty street.
- Night preset walk = cobbles (no WALKTEX snow); Reykjavik December story shots need WALKTEX=Snow010A for continuity with the day street.
- r22_015 is a cross-fade frame (reader saw ghosting): drop it as a blind reference.

## S138 (2026-12-10 01:30Z) living room glow/saturation test (not baked)
- GLOWMIX -0.4 GLOWTH 1.5 SAT 1.15 (practicals bloom, stronger colour): 55/65 % vs baked 72/70 % -> rejected. Reader noise on one pair is about +-7 points; bake only changes that win on both reference pairs.
- Sets plateau with single-reader Sonnet checks: day exteriors and night harbour fool it, print shop sometimes, living room ~70 %, night street ~60 %. Next lever is not grade: midground layering (foreground counter or sofa edge) and lived-in floor clutter in the living room; procedural siding/cobble variation on the night street.
- S138b: midground side table + oil lamp (STBL/OILL .55,.9) scored 62/60 % (not baked). Living room readers now name: flat even light, weak warm/cool contrast, no atmospheric haze, little grime. Next try: interior haze (mist pass) + one stronger practical pool.

## S139-S142 (2026-12-10 03:25Z) interior haze, grime, pilot floors, night street (1e80393)
- S139 interior mist haze IHAZE (.2/.35) + KEYSPOT 2200: 66-68 % (noise band of the 72/70 baseline); opt-in only.
- S140 GRIME (painted_planks wear patches + rug trodden patches), .45 default in interiors (_INT, post-pass interior).
- S141 post-pass FLOORS step (2eec613f): painted planks on interior set floors found via <L>_key bounds (pilot r400_floor G, r600_floor N), bold rug rk_rug_N under the cast centroid; pilot thread folds it into v6.
- S142 TINDIRT .35 (vertical rain streaks + foot grime on corrugated siding), night street walk = Snow010A (Reykjavik continuity). Blind 720 px vs Rick #25 night (r25_004): night street FOOLED the reader twice (snow walk and cobble variants).
- Tally: every exterior preset (day street, day harbour, night harbour, night street) and the print shop have now fooled the reader; living room best 72 %.
- S143 (mvp-media ad3f71f) LIVING ROOM FOOLED blind readers 2/2 (vs Rick tent r25_008 and log cabin r23_024, 70 % each). Root cause found by luma: Rick interiors light the floor (lower-third luma 56-116, saturation 110-155), ours had 26 (crushed bottom + vignette .42 = "moody, vignette, photoreal" tell). Fix baked: FLOORFILL 300 (warm overhead soft area light on the cast's floor, hidden from camera/glossy), FINVIG .15, GLOWMIX -1 (no bloom), CEILTC .12,.09,.06 (dark tin), PLANKR .85 (matte floor), STORYBAN 1 (own "GLEÐILEG JÓL" navy banner over the window, lettering zoom-checked complete/unmirrored, + wrapped book-flood gift stack). Rejected (no gain, 80-90 %): CLUTTER props, SHADEE 8 glowing shades, brighter grade EXPO -.15/SAT 1.15.
- S143 PROTOCOL: one pair per FRESH reader, neutral file names (p1.jpg...). Two pairs of the same room in one reader let it cross-match ("same room as pair 1"), and under that protocol even the baseline scored 80-85 % -> earlier interior rounds were partly content-matching. Baseline lb0 under the fixed protocol: 1/2 fooled; lf300 2/2.
- S143 pilot post-pass: FLOORFILL is opt-in (pilot living room already at bottom luma 90, inside the band; adding 300 W washed it to 116). Check: interior lower third must sit at luma 56-116.
- S144 STRICT RE-CHECK (one fresh reader per pair, 720 px, defaults ad3f71f): day harbour 2/2 fooled, print shop 1/2, night harbour 0/2, night street 0/2. Rick night band measured: luma 73-92, saturation 71-116, sky RGB ~44-51/51-59/74-85 (ours matched the sky but frame luma 51-60, sat 137-154). Night harbour EXPO -.4 SAT .7 -> luma 89 sat 83 -> 1/2 fooled (baked 9a13503).
- S145 night street: readers' constant tell = "cold uniform blue-white snow ground" vs Rick's warm orange-lit ground under a navy sky. Bright snow + warm light just whites out under AgX; fix = darker snow albedo (WALKT .42,.40,.38, SNOWT .55) + rickfinish.warm_ground (GROUNDW 600, GROUNDC 1,.45,.15, GROUNDD 2.5: warm soft area light 4 m up in front of the camera, hidden from camera/glossy) + big moon MOOND (MOONAZ 1 MOONEL 20) + PSKYCOV .9 + SAT .85 EXPO -.6 -> luma 99 sat 66 -> FOOLED 1/2 (baked 9a13503). Moon/cloud alone (ns11) and warm light on white snow (ns9/ns12) were still caught.
- S146 (b2c7b02) night harbour: readers flag falling-snow dots, pastel/pink deck under warm light, small flat moon. Baked MOONA 7, SAT .85, GROUNDW 250, SNOWN 1500 (snow kept for motion, lighter). nh1 (SAT .7) and nh6 (no snow, big moon) each 1/2 fooled; pooled 2/4. GLOWMIX -1 made the lamp look unlit (readers want lamp glow at night): keep night glow.
- S147 (559fbfe) print shop: sat 198 was far above Rick's interior band (110-155). SAT .72 -> same score; tent ref r25_008 keeps catching it (85 %: 'photoreal PBR wood, glossy floor, muted dark vignette; Rick = saturated flat colour blocking, blue/orange split'). Baked COOLFILL 250 (cool window fill, test_bookshop) + SAT .85 + FINVIG .15 + PLANKR .85 + GLOWMIX -1 -> tent ref 70 % (2 readers), mine ref r23_024 fooled. Next tell: detailed realistic books/press vs Rick's graphic patterned textiles.
- S148 (7a2c9ff) rickfinish.dof: DOFF=fstop, focus = distance to the nearest 'ca*'/'char*' card (or DOFD). At 20 mm f/2 shows almost nothing; f/0.6 gives Rick's blurred near band. Night harbour DOFF .6 + GLOWP 2.5 + MOONDE 4: 1/2 fooled vs camp refs r25_004/014 (was 0/3). Night street with DOF 0/2 vs camp refs ('uniform blur band', 'sparse blocky props, smooth matte ground'): DOF not baked there. Camp refs r25_011/012/014 carry campfire content; our street can't match that and is fairer to judge against r25_004.
- S149 (dd14f94) night street: props alone (ns17) 0/3 ('bright evenly lit near-white ground'); + SNOWT .32 WALKT .28 + warm pool GROUNDS 1.5 at the character, GROUNDW 300, EXPO -.7 (ns19, luma 90, bottom 109) -> 1/3 vs r25_004/012/014. Remaining tells: corrugated siding + string-light bloom read 'game engine', generic asset-pack props; Rick's camp props are chunky stylised wood. Note Barrel_01 = red hazard drum (avoid), barrel_03 = blue plastic drum.
- S150 (c220ee4) MOON: Rick's moon = bright cream disc with soft grey maria; ours was a plain white disc ('bare white disc, pasted'). Cause: the moon noise used Object coords at scale 3 on a ~50 m disc (hundreds of cycles -> flat), and emission 6 clipped any albedo. Fix MOONNS 1.4 (scale / radius), MOONMAR .66,.66,.69, MOONDE 3. Night street 1/3 -> 2/3 strict blind (r25_004 + r25_014 fooled). Baked on night street + harbour.
- S151 day sets on NEW Rick day refs (town street r24_012, suburb r21_013, castle r22_005): day street 0/3, day harbour 0/2 (earlier 2/2 was reference-dependent). Tells: flat even sky-lit daylight, smooth matte boxy facades, blown-out flat snow, no specular/reflections, sparse props; Rick = directional sun, specular cars, weathered textures. Tried (not baked): DOFF .8 (0/3), SAT 1.3 + AgX High Contrast (0/3), MOONE 9 SKYS .35 (facade stayed in shade). Sun-angle test MOONAZ -60 / 150 SUNEL 30 (ds_az*.png 360 px) puts sun on the facade/street: NEXT blind-check that, then add a parked car/glossy prop in frame and facade weathering.
- S152 (2d27594) day street vs new day refs: sun onto facade (MOONAZ 150 SUNEL 30 MOONE 9 SKYS .35) 0/3; + darker snow/warm sun/SAT 1.2 blew out the facade. REFRAME YAW -5 (road, parked blue car with headlights, houses both sides) -> 1/3 (fooled vs suburb r21_013 at 80 %). Baked YAW -5; YAW 16 for bookshop-front shots. Remaining tells: smooth white snow wash, smooth generic facades, lamp post next to the character.
- S153 (Dec 11, b-commit after 2d27594) day street LAMPY0 9 (lamp off the character) + darker snow SNOWT .58,.62,.72: strict blind 0/3 (70-80 %). Tells: flat desaturated matte light, pale hazy sky, soft shadows, plain props (green cylinder bin twice), blank white ground; Rick r24_012 = deep saturated blue sky, hard sun shadows, glossy car, road markings. LAMPY0 kept opt-in. Testing S154: BINS=0 + HAZE .15 + deeper sky SKYH .35,.55,.92 SKYZ .04,.20,.85.
- S154 (a548bfa) day street: BINS=0 + HAZE .15 + SKYH .35,.55,.92 SKYZ .04,.20,.85 SKYTOP .5 + LAMPY0 9 = 0/3 (conf 70 %); + warm hard sun MOONE 7 SUNC 1,.80,.60 + bloom GLOWMIX -.3 GLOWTH .7 + FINGAIN 1.08,1,.90 = 2/3 FOOLED (r24_012 + r21_013; caught vs castle r22_005: 'blown white snow, flat pastel facades, no texture'). Baked into street_day_snow. Lesson: Rick day = deep cobalt sky + warm sun + bloom; pale hazy sky was the main day tell.
- S155 (306d30e) day harbour: deeper sky + bloom + warm gain + FGNAMES rope,bollard (red Barrel_01 drum + open empty crate slivers out) + WROUGH .25 = strict blind 1/3 (was 0/2; fooled vs r21_013). Caught tells: hazy pastel sky/background haze wall, soft painted clouds, smooth clean planks/water vs Rick grit. Post-pass MODE=day gets GLOWMIX -.3 GLOWTH .7 FINGAIN 1.08,1,.90 (Reykjavik thread told for v7/v8).
- S156-S157 (4eeadfe, abadccb) day harbour: MTH 140 + HAZE .03 + PSKYCOV .35 removes the hazy mountain wall = 1/3; NEARDRESS was out of view since the S100 camera move -> NDL -2,-5.4 puts crates+jerrycan in the lower frame = 1/3. Day harbour plateau: always fooled vs r24_012 town street, always caught vs r21_013 dusk suburb ('purple grade, rim light, glossy cars') and r22_005 castle ('stone/grass texture, god-rays'). Those two refs differ in content; next gain needs gritty textures + DOF (DOFF .8 at LENS 17 invisible). DOFF at 17 mm needs f/<=.4.
- S158-S159 (7897968) BUG: the S155 bake put a '#' comment mid-line in scenekit FINISH, commenting out the harbour + night_street entries (306d30e..2507568); nh1-nh2 tests ran on the unfinished base. Fixed 7897968. LESSON: after editing FINISH, print list(FINISH) to confirm every preset is still there. Night harbour with the restored finish + snow dots off + MOONA 10 + GLOWMIX -.5 + PSKYCOV .8 (nh4) = strict blind 2/3 FOOLED (r25_004 + r25_012; caught vs r25_011 at 65 %: 'clean sharp planks, flat pastel, no grit').
- S160 print shop RUGART=1 (bold own rug art, x1.3) = 1/3; + COOLFILL 600 + FINLIFT .95,.98,1.08 FINGAIN 1,.98,.95 = 2/3 FOOLED (mine refs). Tent r25_008 still caught 70-80 %: 'photoreal game-engine PBR, stock asset clutter vs Rick graphic stylised textiles (folding screen, flat ornamental rug), lavender/teal vs warm red'. Not post-passed (cool LIFT >1 browns compositor ink).
- S161 day harbour DOFF 0.3 (visible DOF at LENS 17, focus 3.0 m) = 1/3 but now fooled vs dusk r21_013 and caught vs r24_012 ('tilt-shift blur band, teal-orange'). Net neutral; NOT baked (opt-in DOFF).
- S162 WALLBAN (own wave-motif panel behind the press) = print shop 2/3, tent r25_008 still caught at 80 % ('photoreal PBR wood, glass lamps, GI, clutter' vs Rick flat painterly stylised surfaces, ink-outlined palettes). The tent gap is the global material look (photoreal scans), not one prop. Opt-in only.
- S163 night street re-check after the FINISH fix (ns1, current preset) = 1/3 (fooled vs r25_012; caught vs r25_004/r25_014: 'photoreal corrugated siding, pale beige ground under the blur band, flat-lit generic props'). Earlier 2/3 -> ~50 % over 6.
- S164 night street BINS=0 + GROUNDW 120 + darker walk = 1/3 (fooled vs r25_014). Baked BINS=0 only. Across S153-S164 the common tell flips per reader ('photoreal PBR engine' vs 'painterly'); all sets now sit at 1/3-2/3 fooled at ~70 % reader confidence.
- S165-S166 (f471cd5) rickfinish.flatten_mats FLATMAT=1 (scanned colour textures -> linear mean colour by FLATK, bump/normal cut, FLATR matte): print shop 2/3 at k .75 and k .85 (+FLATR .75 SAT 1.05), living room 2/3; tent r25_008 still caught every time (readers now cite 'culturally specific themed props, painted sky, ink outlines'). DAY STREET with it = 0/3 at 80 % (was 2/3): 'matte toon flat blocks, low-poly, untextured pavement'. RESULT: Rick exteriors carry texture; flattening is neutral on interiors and harmful on exteriors. Opt-in only, NOT baked. The tent gap is content (themed props, sky through the tent opening), not material flatness.
- S167 WINBACK own painted dusk backdrop (rooftops, lit windows, mountain) behind the print shop window: 2/3 (mine refs fooled at 70 %, tent caught at 70 %: 'dense detailed props vs Rick flat patterned screen/banner'). Baked (Rick-direction, no loss). CONCLUSION: r25_008 tent is a different content class (sparse ceremonial tent); a dense print shop will not match it. Use content-matched refs for interiors (r23 mine/store) in future tallies.
- S168 day harbour HARBDRESS (fish stall, rope coils, floats, net) = 1/3 (fooled vs dusk r21_013: 'rope, buoys, prop density'; caught vs r24_012 'boxy buildings, over-saturated sky, lens-flare glow' and r22_005 'generic stock pier assets'). Baked. Day harbour plateau 1/3 over 5 variants: likely content-limited vs those refs (town street, castle gate).
- S169 MATCHED REFS from now on (coordinator agreed): waterfront deck r22_019, mine-town yard r23_007, town street r24_013 (+r24_012), shop interior r23_009 (assay office: tin ceiling, counter, shelves), night house r21_021. Day harbour vs matched: hd13 1/3 ('uniform saturated sky, flat even light, clean plastic props'); calmer sky + EXPO .8 + SUNEL 22 + SAT 1.0 (hd15) = 2/3 (fooled vs r22_019 and r24_013; caught vs r23_007 'bespoke story props, warm earthy'). Baked.
- S170 day street vs matched (r24_013/r24_012/r23_007): current preset 1/3 ('uniformly saturated sky, generic props'); harbour's calmer sky on the street = 0/3 ('hazy pastel, blown-out white snow, flat untextured props'). NOT baked: street keeps the deep sky. Sky calm-down helps the harbour (water) but not the snow street.
- S171 STORYPROPS chalkboard JÓLA/BÆKUR/TILBOÐ (zoom-checked; first try had a floating text shadow copy and TILBOÐ cut at the frame edge, fixed) = street 1/3 vs matched (neutral, baked). Street tells vs r24 town refs stay 'very saturated blue sky, toy-like saturated facades, clean even snow'; but the calmer sky alone scored 0/3. Street plateau 1/3 on matched refs.
- S172 street paler horizon SKYH .55,.70,.90 SKYTOP .6 = 1/3 vs matched (fooled vs r24_013 citing 'Icelandic signs, chalkboard, culturally specific dressing'). Not baked. Street plateau 1/3 over 4 variants on matched refs.
- S173 day harbour lettering FISKMARKAÐUR board + FISKUR crate stencil (first try: a pole hid the Ð and FISKUR was cut at the frame edge; fixed by moving both) = 3/3 FOOLED vs matched refs (r22_019 deck, r23_007 yard, r24_013 street); readers now praise ours: 'dense dressing, signs, sun-lit shadows, worn textures'. LESSON: in-frame story lettering + calmer sky + working clutter = the day harbour recipe.

- S174 (Dec 11 ~03:45Z, 03dbf8c): day street LAUGAVEGUR blue enamel street-name plate on a black post (STREETNAME, default on inside STORYPROPS); lettering zoom-checked; strict blind vs matched refs 1/3 (neutral).
- S175 (838cd4a): street CARDETAIL=1 (LED lamps, slatted grille, sills) + own PLATETXT number plates (white plate, blue rim, black 'KP 936'-style text, varied per car, front + rear) baked; 1/3 neutral, but the near car no longer reads as a smooth blob.
- S176: rickfinish.hero_cumulus (HEROCU=1, opt-in): metaball cluster -> mesh, Principled Volume with noise density + height-ramped emission (white tops, grey belly). Dense volume = dark smoke under the low sun; HERODEN .12 HEROE 2.2 HEROS 34 HEROZ 48 HERON 22 reads as a cumulus but readers still call it a 'puffy blob'; 1/3, not baked.
- S177 (427a73c): street HAZE .35 SAT .9 baked: 2/3 then 0/3 = 2/6 (neutral). READER SIDE BIAS: over 14 street pairs ours was caught 5/6 times on side B vs 4/8 on side A. Blind rounds must balance sides: blindpair540.py now takes SIDE=A|B; use A,B,(random) per 3-pair round and report the tally by side.
- Day street plateau vs matched town refs (r24_013/r24_012/r23_007) ~1/3: readers keep naming saturated blue sky + uniform pastel facades + clean snow + 'generic stock props' vs Rick's warm grade, grit and dense narrative props (flag, crate lettering, ore piles). Next lever = facade weathering/grit + denser narrative clutter, not more sky work.
- S178 (latest commit): FACGRIME=k opt-in: WALLSWAP swapped the tin walls to scanned PBR AFTER TINDIRT, so street facades never had weathering; new pass multiplies streak noise + dark foot band into the swapped rk_tin*/rk_rooftin* materials. Strict blind with balanced sides (SIDE=A/B/random) 0/3; readers now say 'uniform cool-blue tint, soft overcast' -> the S177 HAZE .35 may overshoot; not baked.
- S179 (Dec 11 ~05:00Z): day street sun moved onto the seen (left) facades: MOONAZ 150 SUNEL 22 MOONE 10 SUNC 1,.72,.5 EXPO -.35 HAZE .2 (az -60 = backlit, darker facades). Strict blind vs matched town refs with balanced sides (SIDE=B,A,rand then B,B,A) = 2/3 + 1/3 = 3/6, the street's best vs matched refs (was ~1/3); fooled once on side B. Readers on the fooled pairs called ours 'filmic, hand-dressed European street, warm backlight, snow bounce'. Remaining tell: bloom/flare on the car hood (sun glint) reads 'photoreal'. Baked.
- S180 (Dec 11 ~05:25Z): night street, fresh balanced-sides baseline vs r21_021/r25_004/r25_012 = 1/3. Softer bloom GLOWMIX -.5 + BULBE 6 + warmer FINGAIN 1.12,1,.85 + GROUNDW 600 = 1/3 (not baked). Probe (SAVEBLEND hook + camera ray cast): the visible floor is rk_pwalk; GROUNDW drives its pale-peach look (lower-third luma 108 -> 126 at 600), SNOWT does not reach it. Cleared cobble walk WALKTEX=PavingStones138 WALKT .40,.37,.35 + smaller moon MOONA 4 MOONDE 2 = 1/3 but fooled on side B ('cobblestones with real texture'); opt-in (snow continuity). SIDE BIAS confirmed at night: before the cobbles ours was caught 4/4 on B and fooled 2/2 on A. Treat ~1/3 per balanced round as the reader-bias floor; read the tells, not single scores.
- S181: rickfinish.tin_ceiling_mat (S124 tin moved to a shared function) + CEILTIN=1 in test_bookshop (print shop). Print shop balanced baseline 2/3 (fooled only vs mine refs r23_019/r23_024; caught vs matched shop r23_009: 'cool, flat, clean'). CEILTIN + COOLFILL 0 + warm FINLIFT 1,.98,.95 FINGAIN 1.08,1,.88 FINVIG .35 = 1/3 (0/2 vs r23_009, readers contradict on mood). Opt-in. Repeated Rick-side content: chunky clock, chalkboard, pot-belly stove glow -> next = own stove + wall clock.
- S182: print shop STOVE=1 (own pot-belly stove: iron body, brass bands, dome, pipe to ceiling, orange glowing door facing camera + 60 W point light; wall clock with ticks/hands on the pink wall above the window, CLOCKL 1.6,2.8; first spot 1.25,2.3 clipped by the shelf). AgX whites out a 6-strength door: use deep orange (1,.22,.02) at 1.6. Strict 2/3 incl. the FIRST fool vs matched shop r23_009 (ours on side B). Baked. LESSON again: themed story props beat grade/material tweaks.
- S183: rickfinish.stove(loc, cam_xy, ceil_h) shared builder; test_livingroom STOVE=1 STOVEL (in view at -0.5,2.45; -1.3,2.35 hides behind the character). Living room balanced baseline 2/3 (both fools vs the exterior night house r21_021 = weak ref); vs matched interior r23_009 0/2. +STOVE = 1/3; +amber falloff FINVIG .42 GLOWMIX -.6 FINGAIN 1.12,1,.84 FLOORFILL 150 DOFF .8 = 1/3 (0/2 vs r23_009, now 'too polished, tidy, symmetrical' vs 'cluttered, utilitarian, worn'). Neither baked. The cosy home vs the assay office is a content-class gap; use a Rick HOME interior ref if one exists before more living room work.
- S184: living room vs Rick plank/office interiors (r21_017, r23_021, r25_010; no Rick HOME interior exists in r21-r25): baked 1/3, +STOVE+amber 1/3, +SAT .78 GRIME .85 1/3 (fools only vs r21_017 office). Tells vs plank interiors: 'too clean, polished, saturated Christmas palette, showroom staging' vs 'gritty, muted brown, worn, period props'. Content-class gap; grade tweaks do not move it. Living room parked at the baked preset.
- S185 (Dec 11 ~06:50Z): night street STORYPROPS + CARDETAIL + PLATETXT with BOARDL -6.6,5.6 (first spot -4.75,4.9 was cut at the frame edge; -5.5,6.9 hid behind the head) and SNAMEL -5.6,9.6; every word zoom-checked. Strict balanced 2/3 (fooled on A and B), night street 1/3 -> 2/3. Baked.
- S186: living room CALENDAR=1 opt-in (own DESEMBER wall calendar, art/calendar_des.png; only clear wall spot CALL -0.95,1.13 CALS .9, lamp shade/plates/head hide the rest; plate-hide by distance failed: gltf child origins). Strict 1/3. Readers now call the bold rug 'crisp regular' after earlier calling the scanned rug 'noisy photographic' = reader noise vs mismatched rooms. Living room stays parked.
- S187 (Dec 11 ~22:00Z): night harbour balanced baseline 1/3 ('generic props'). HARBDRESS+HARBTEXT positions were tuned for the day camera (off-screen at night); SAVEBLEND probe -> board at HSIGNL -0.85,5.6,1.75 HSIGNR 0 (gap between lamp pole x .35 and character x .72). FISKMARKAÐUR at 5.6 m: Ð reads as D -> new HSIGNT/HSIGNS knobs, night uses FISKUR at .3. Strict balanced 3/3 FOOLED (A and B sides). Baked. LESSON confirmed 4x: lettered story props are the strongest lever; re-place them per camera with the probe.

- S188 (429a9f5): day street FLAGCRATE baked: Icelandic flag on a facade bracket (FLAGL 12,3.5, clear of the BAKARÍ blade sign; at 9.5 it overlapped) + MJÓLK stencil on the top crate only (lower crates sat behind the character's arm). Strict balanced 1/3 (neutral, noise floor). Readers still cite "bloom/glare on the car" and "cool photoreal light, snow bounce".
- S189 (3943dda): the car glare is the sun highlight on the glossy hood plus day LED lamps at emission 6 in the bloom. Knobs CARLED (day LED strength), CARROUGH, CARCOAT, CARCOATR (opt-in). CARLED .6 CARROUGH .6 CARCOAT .15 removes the bloom spot; strict balanced 1/3 (all three readers said side B) = neutral, NOT baked. Remaining day-street tell: overall cool photoreal daylight vs Rick's warm gold grade.
- S190: warm gold gain on the day street (FINGAIN 1.14,1,.82, with or without warm HAZEC) greys the deep blue sky back to the pale hazy look that was the main day tell (S155). Not tested blind, dropped. A warm Rick-gold grade and a deep blue sky must come from the sun colour (SUNC), not the global gain. Day street plateau ~5/12 balanced.
- S191: print shop balanced re-check of the baked preset = 1/3. New CTRSIGN (baked): dark green board with gold serif PRENTSMIÐJA on the counter front, CTRSIGNL 1.47,0.62 (inside the counter edge and the frame; Ð reads at ~3 m). Strict 1/3 = neutral. r23_009 catches ours every time (warm amber, tin ceiling, price board); r21_017 pairs are fooled every time.
- S192: print shop amber variant (COOLFILL 0, ochre WALLT .70,.42,.18, FINGAIN 1.08,1,.86, FINVIG .3, GLOWMIX -.6) = 1/3, not baked. Readers flip: with amber they call ours "uniform orange", with cool fill they call it "pink/teal". Print shop is at the reader-noise floor; remaining tells are bloom/DOF "game render" polish vs Rick's flatter direct light.
- S193: night street balanced re-check (baked preset incl. S185 story props) = 2/3 FOOLED (A side twice). Running night-street balanced tally 4/6. Reader tells when caught: 'textured corrugated siding + string-bulb bloom = game render'.
- S194 (see commit): day street SILDBAR baked: own herring barrel (plain cylinder + 2 iron hoops) at SILDL -4.0,4.7 between the chalkboard and the frame edge, red SÍLD stencil turned to the camera (rz from atan2(camx-bx, -(camy-by))). First spot hid BÆKUR, second cut the word at the edge. Strict balanced 2/3 FOOLED (both A-side pairs). Barrel half-hid the near car plate -> PLATETXT off in the preset (plate lettering was neutral anyway). Recipe confirmed again: near-foreground lettered prop > grade. Dimmer print shop PENDE/FAIRYE: no visible change (lamp glass is the asset's own), dropped.
- S195: print shop PAPCRATE baked: cardboard-look crate with black PAPPÍR stencil + two paper reams at PAPL 1.65,0.35 (probe: empty lower-right floor), face turned to the camera (rz = atan2(camx-bx, by-camy)). Strict balanced 2/3 FOOLED, incl. vs matched r23_009 on side B. Near-foreground lettered props now 2/3 in both the day street and the print shop. One reader misread PRENTSMIÐJA as 'PRENTSMIĐIA' at 540 px: serif J at small size; still readable at 720.
- S196: living room SKRAUT baked: wooden ornament box (4 glossy baubles) with red SKRAUT stencil at SKRL 0.62,-0.72 on the rug, face turned to the camera. First spot 0.85,-1.1 was too close (box filled the lower frame, word near the edge). Strict balanced 2/3 FOOLED (A side twice) vs r21_017/r23_021/r25_010; living room was ~1/3 with every grade variant. NEAR-FOREGROUND LETTERED PROP = 2/3 in all three sets tried (day street, print shop, living room).
- S197 (Dec 14): night street SALT grit bin baked (SILDBAR with new SILDH/SILDR knobs: 0.5 m tall, r .26, at -6.1,3.0 in the lower-left foreground). A full 0.78 m barrel at -5.95,3.5 hid the JÓLA BÆKUR board and half the character. Strict balanced 2/3 FOOLED (night street tally 6/9). Caught reader: 'SALT text crisp modern font, barrel flat-coloured'.
- S198 (Dec 14): print shop BOOKMESS baked: shelf rows get empty stretches (3.5 %), lying stacks of 3-5 books (2.5 %), 12 % leaners at 8-20 deg, widths .03-.09, heights .22-.50. Strict balanced 2/3 (holds at the PAPCRATE level); 'uniform spines' no longer named by any reader. Remaining print shop tells vs r23_009: warm amber grade + tin ceiling + specific price board/spittoon (content).
- S199: night street GROUNDW 1400 (vs 300) washes the whole lower half and the character pale, not amber. Rejected.
- S202 (Dec 14): Codex T094 says our upper thirds are 2-7x softer (Laplacian) than Rick's. Part of it is the test render: the same day street at 1080/64 spp gives upper Laplacian 338 vs 255 at 720/32 (Rick r24_013 423). Strict balanced at 1080 = 2/3 FOOLED (holds). Pilot renders at 1440, so no kit change; blind tests from now on at >= 1080 wide. Codex's night 'bottom third too warm' rests on one ref: Rick night refs span bottom R-B -50 (r21_021) to +68 (r25_012), so no rule. Bigger living-room window (LRWINW 2.6): no visible gain, opt-in knobs only. Owner Dec 14: newest semi-real tier (17-25), so Codex's set-ink idea (from video 13) is out.

## S204-S206 (Dec 14 ~22:50Z, yzrarr)
- S204 setlook.py A/B on pilot S12 f840 (720 px, strict balanced, p1717-p1722 vs r25_010/r21_017/r23_021): baseline 1/3, QUIETBG+MATTE 1/3 = neutral. Readers' giveaways were characters (pasted cutouts, chain/bead trails on arms, glasses smear) not the set; one praised a matte/grimy look. setlook stays opt-in. Note QBRE did not catch the pilot's pillow materials.
- S205 alibhook.py: ALIB=1 routes every ph() Poly Haven prop in test_rvkstreet/harbour/bookshop/livingroom/assay/garage through asset-lib alib.place (same id, base at loc z). Ids not in the catalog (planter_box_02, Barrel_02, ...) and KEEP_RAW (lifebuoy, hanging_industrial_lamp: callers use returned objects) fall back to the raw scan. Day street: 23 props swapped (14 street_lamp_01, trash cans, crates, bucket, hydrant). Blind A/B pending.
- S206 Rick new Shorts #34 (WWI tree sniper post) / #35 (city traffic, DAYS SINCE LAST CRASH) on mvp-bridge reference/rick-new/; copied to /home/user/rk as r34_f_NNN / r35_f_NNN. #35 = semi-real city: saturated brick/teal facades, deep blue sky, GLOSSY taxis with hard highlights (so car gloss is not a Rick tell), big lettered story signage as the hero (DAYS SINCE LAST CRASH board). #34 = heavy streaky painted cloud skies, stylised carved wood, warm low dusk sun, dark wet ground with sky reflections.
- S207 ALIB blind A/B (720 px, strict balanced, p1723-p1734): day street base 2/3 vs ALIB 1/3 (refs r24_013/r24_012/r35_f_009); night street base 2/3 vs ALIB 1/3 (r21_021/r25_004/r25_012). Readers said "B is the imitation" 11/12 times this round = strong side bias, so read as NEUTRAL. Giveaways named: plain placeholder stick figure pasted in, "photoreal/asset-pack" scene, never the swapped props. ALIB stays opt-in for sets (pushed 1 commit after fc5352b).
- S208 READER PROTOCOL AUDIT. (a) Single-frame REAL/IMITATION readers (Sonnet, s1735-s1742, 4 ours + 4 Rick, captions added to ours) called ALL 8 imitation, Rick included: single-frame readers are useless. (b) PRIMED readers (Opus, shown /tmp/bl/realsheet.jpg = 8 Rick frames r22_019 r23_007 r34_f_011 r35_f_015 r21_013 r24_005 r34_f_018 r35_f_024 first, captions declared non-evidence) re-judged the day pairs p1723-p1728: ours caught 6/6, at 55-70 %, and the named tell EVERY time was the set-test PLACEHOLDER character (char_a.png: grey round head, dot eyes, no brows, plain blue body); several said our set was as good or better. So the sets tally since S100 has partly measured the placeholder. FIX: CHARPNG=<png> knob in all test_*.py char_card calls; char_postman.png = approved pilot postman cut from rvk7f_day S11 f700 (film_transparent, alpha>0.92). New protocol: primed Opus reader + real cast card + balanced sides.
- S209 TALLY WITH REAL CAST CARD (CHARPNG=char_postman.png, primed Opus readers, balanced sides, p1743-p1748): day street 2/3 FOOLED (r24_013, r24_012 fooled; caught vs r35_f_009 for the postman's thin soft outline + gradient shading + ^^ eyes), night street 2/3 FOOLED (caught once: 'tidy staged set, polished game-engine'). Sets 4/6 vs 0/6 with the placeholder. Remaining character tell for the faces thread: card outline thinner/softer than Rick's heavy ink. Earlier tallies (S100-S207) judged the placeholder; re-baseline every set with CHARPNG + primed readers.
- S210 RE-BASELINE with postman card + primed Opus (p1749-p1756): print shop 2/2 FOOLED, night harbour 1/2, day harbour 0/2, living room 0/2. 6 of 8 verdicts name the CHARACTER CARD first (thin soft outline, no brows, flat grey face); set tells second: day harbour 'tidy stock harbour, evenly spaced buoys', night harbour 'moon pasted', living room 'cleaner, generic'. Faces thread: rvk7f cut predates inkshadow v4.1; re-cut from v9 S11 f700/f740 when it lands.
- S211 NEW KNOB TEST = side-by-side PREFERENCE (two of ours, same character, primed Opus, sides swapped, 4 readers): 'which SET is closer to the channel'. ALIB 0 vs 1 on day street = 2-2 at 55-60 % = no difference. Asset thread told (handoff/2026-12-14_alib/).
- S212 FLOATMESS (clustered, mixed-size floats) baked on harbour_day + harbour (reader tell 'evenly spaced buoys'; tiny visual change, not separately tested).
- S213 Living room Rick-style CLOSE framing (LENS 26 PITCH 86 CAMLOC .55,-2.0,1.1 YAW 14; character ~70 % of frame height like Rick r23_021/r21_017) = 0/3: every reader named the 507-px postman card upscaled -> 'soft, smeared, no ink line'. Close framing needs a >=1000 px card (re-cut at 1440x2560 running) before it can be judged.
- S214 Living room with SHARP 2x postman card (char_postman_hi.png, 1013 px, cut from rvk7f_day at 1440x2560): close framing 0/3, normal framing 1/3. 5 of 6 verdicts still name the card (faint outline, ^^ eyes no brows, sticker look); set tells: 'clean catalog-like Christmas room', 'prop showroom'. Character card dominates all interior verdicts until the v9 inkshadow card exists; set knobs judged by ours-vs-ours PREFERENCE readers meanwhile.
- S215 Living room CEILTIN 0 vs 1 preference (q1761-q1764, primed Opus, sides swapped): plain plank ceiling preferred 3-1 (55-60 %; 'busy high-contrast tin pulls focus, photoreal/noisy'). Baked CEILTIN=0 in livingroom (Codex T094 idea confirmed).
- S216 Print shop KEYC 2400 K (1,.60,.32) vs base: preference 4-0 for side A = pure side bias, and one reader measured the two frames as identical within noise (keyspot barely lights the frame) = no effect. MEASURED: mean luma (270x480) Rick videos 21 102, 22 112, 23 101, 24 113, 25 78, 34 124, 35 115; Rick interiors 78-137 (r23_009 92, r21_017 125, r34 bunker/map room 111-137); ours print shop 80, living room 84-86 = bottom of Rick's range. Readers: 'genuine is brighter, high-key, cheerful; ours darker/moodier'. Testing +0.5 stop interiors.
- S217 Brighter interiors (+0.5 stop: print shop luma 80->98, living room 86->104) preference = 2-2 and 2-2, and 6 of 8 readers chose side A: single-order preference readers have a strong LEFT bias. Protocol v3: each reader sees BOTH orders (two files, X left then X right) and only consistent pairs count.
- S217b Two-order readers (protocol v3, 4 Opus readers, each saw both orders): 4/4 BRIGHTER, consistent in both orders, for print shop and living room. BAKED print shop EXPO -0.1 (luma 98), living room EXPO 0.0 (luma 104). Exteriors already inside Rick's band (day street 125 vs r24 148/r35 104; day harbour 123; night street 80 vs r25 79-92, r21_021 51; night harbour 92). Pilot interiors (rickfinish_post MODE=interior): tell Reykjavik thread the +0.5 stop.
- S218 ALIB v2 (ajqd7l 8a77589a, clean pass) close-prop test on day harbour (near crates/jerrycan/barrels in the lower third; 15 props swapped incl. wooden_crate_01 x2, metal_jerrycan, Barrel_01 x2, barrel_03, old_military_crate x2): two-order readers 3/3 CONSISTENT for the RAW scans: 'darker warm-brown crates, saturated red barrel + red jerrycan match the channel's bold colour (NELLIE cart, red cars); alib = washed out: pale tan/olive crates, pinkish jerrycan, dull yellow-olive barrel'. Library stylise currently lifts L and drops chroma on these. Asset thread told; ALIB stays off.
- S219 MEASURED mean HSV saturation (270x480): Rick videos 21 114, 22 99, 23 129, 24 68, 25 93, 34 96, 35 81. Ours: day street 60 (lowest), night street 78, day harbour 88, night harbour 105, print shop 101, living room 144 (above band). Day street SAT .9 -> 1.15 (sat ~83): two-order readers 3/3 MORESAT ('deeper blue sky, richer red signs/postbox'; 2 consistent, 1 order-flipped). BAKED. Living room may be too saturated (144) - next test.
- S220 ALIB v3 rick_deep (ajqd7l c33e92a4+/0ff5b0bb; never lightens, chroma x1.15-1.6, clean pass) on the day harbour hero props: two-order readers 3/3 CONSISTENT FOR THE LIBRARY ('warm golden/olive crates, saturated crimson barrel, cleaner blue barrel, brighter red jerrycan = toy-like game-asset props like NELLIE cart'; raw = 'weathered mauve-grey crates, scuffed jerrycan, muddier'). BAKED ALIB=1 on harbour_day (falls back to raw if asset-lib is missing). Living room SAT 1.0 vs 0.8: 3/3 MORESAT - Rick is high-chroma even indoors; living room 144 stays. LESSON: every grade knob that moved readers this round went toward MORE (brighter, more saturated, deeper prop colour).
- S221 ALIB rick_deep on night harbour (18 props) and day street (36 props, SAT 1.15 base): two-order readers say the frames differ by only a few pixels; picks split or hinge on trivia (lamp gloss, life-jacket chroma). Props are too small in frame there -> neutral, not baked; ALIB stays baked only on harbour_day where hero props fill the lower third.
- S222-S224 harbourlift.py (yzrarr cafcdecc), Codex T113 sec 1 P0 'harbour merges into black': per harbour shot (set W by ray majority: S04 S06 S07 S08) a camera-riding AREA fill (450 W, 6 m, blue-white, 1 m above lens, no shadows, invisible to camera/glossy) EXCLUDED from character cards via light linking (cards keep drawn values), plus compositor Mist haze keyed per shot (0.30 toward .72,.80,.90 from 12 m). rvk7f_day + rickfinish_post MODE=day, 360 px: S04 non-sky (lower 70 %) median .243 -> .380, S07 .102 -> .314 (Codex target .30-.48); S07 hull/deck/legs now separate. Behind-actor plate on S04 only .11 -> .14: plate light lit near crates instead (opt-in HLBACK), material lift hit water/mountain via ray (opt-in HLPLATE). Still: handoff/2026-12-15_harbourlift/.

## S225-S227 (Dec 15 ~02:50Z) fgdress.py near-band foreground (Codex T113 sec 3) + propclear support fix
- S225 sets-kit/fgdress.py (yzrarr 99341523) post-pass: per shot one unlettered bollard+rope coil (W), barrel (D), crate (else) in a lower corner at FGBAND x nearest on-screen actor distance, cover 5-15 % of frame, clear of each character above 38 % of its height (+0.06 margin) and the shot's own props, keyed per shot. Default SETS=W.
- S226 v1 (band .20-.70, flat grey iron, any floor): LOST 0/3 shots on two-order preference (q1825-q1830): near props DOF-blurred (f/8 focused on actor), one on a ship deck by the hull (reads floating), flat grey reads "clay".
- S227 v2 (band .45-.80, FGMIN 1.6 m, prop >= .55 x focus distance, ground must match FGSUPPORT quay|floor|street|..., painted green-black iron): WON 8/8 reads on S04+S06 (q1831-q1834, both orders, two primed Opus readers). S07/S08 skip (no quay floor in band). LESSON: Rick's foreground props are readable and mostly in focus: keep near-band dressing inside the DOF range and on real ground.
- propclear (faed9935): the v9 S12 floating candleholder came from the floor-lamp group dragging the tabletop candles (clustered within .6 m). It now clusters by base height, shades join floor lamps, and a move is kept only if every part still stands on the same support (ray down, PCGAP .04).
- Bridge: T135 Antigravity Rick quay/ship census, T136 Codex review + colour check (mvp-bridge 498b6ea).
- S228-S229 harbourlift set-only saturation HLSETSAT (HueSat in materials used ONLY by W* set objects; skin/cards untouched, rule 355): 1.45 and 2.0 each won 6/6 two-order reads vs off (q1835-q1846, two primed Opus readers); 2.0 starts to look orange-cast on S07 -> default 1.6. Stills: median sat S07 .235->.32, S04/S06 only +.01 (grey hex quay + sky dominate: the floor/ship assets are the real gap, T135). BUG fixed: re-running harbourlift wired the haze mix to the raw render and dropped the rickfinish grade (frames went grey); now re-attaches to the old mix input.
- S230 living room LRNEAR (asset batch 3: GreenChair_01 right, chess_set on rug lower-left, antique_ceramic_vase_01 on side table; 1-3 m from camera) BAKED: won 8/8 two-order reads vs base (q1847-q1850; "Rick frames packed with props to the edges"). ALIB=1 (rick_deep) vs raw for these props: 1-3, null -> ALIB stays off in the living room. Last q id q1852.
- S231 harbourlift HLQUAY=flags (default; yzrarr commit after 260a9892): W_quay hex tiles with thick dark-purple joints -> procedural rectangular stone flags 1.1x0.7 m, thin joints ~0.6x stone value, noise value variation, light bump. Won 16/16 two-order reads vs hex (q1853-q1860; light .46 and dark .31 variants each 8/8; "Rick ground = realistic slabs/sidewalk/gravel, never outlined hex"). Rick ref r22_019 flags are darker: HLQC1/HLQC2 to tune.
- S232 rickfinish_post MODE=interior EXPOADJ -0.2->+0.3, FINVIG .42->.25: pilot print shop S09/S10 luma 86/68 -> 107/83 (Rick interiors 78-137), won 8/8 two-order reads (q1861-q1864). Applies to the living room too (MODE=interior on the night blend).
- S233 alibhook ALIBONLY=<ids> + ALIBVAR_<id>=<variant>. Living room baked ALIB for ArmChair_01 rick_recolor_crimson + wicker_basket_01 rick (asset lib 4748adad): coloured chair + ochre basket beat grey raw 12/12 (q1865-q1870; teal/tan/crimson each 4/4, readers rank red > teal > tan). Lesson: Rick seats are coloured, never grey.
- S234 harbourlift HLSATSETS default WD + HLRECOL (default D_h1_wall terracotta .70,.20,.14 COLOR blend .75): pilot S11 street won 4/4 two-order reads (q1871-q1872). Readers' biggest remaining tells in S11: thick black sticker halo around character cards (faces thread), empty flat grey foreground road, hazy low-detail backdrop.
- S235 pilot S12 living room (night blend, harbourlift HLSATSETS=N HLRECOL Sofa_01 teal + HLVAL Sofa .55): 4-4 split (q1873-q1876; one reader 'Rick-like teal contrast', the other 'cream fits the warm room') = null, not baked. CoffeeTable_01 near-black albedo does not lift with HueSat Value 4 (texture ~0). HLVAL kept as opt-in knob. Recolour wins only where the original is grey (S11 wall, preset armchair), not a warm cream.
- S236 fgdress print shop (G): slatted crate (3 boards/side, posts, dark inside) + paper reams with twine on top; pilot S09 (interior blend) bare lower-left floor -> crate at 2.6 m, won 4/4 two-order reads (q1879-q1880; 'slightly pasted-in lighting' caveat). Default SETS=WG; obstacles include storyprop rkSP_<shot> props.
- S237 (Dec 15 ~03:40Z, WIP, PAUSED 06:31Z): fgdress Codex T136 fixes committed 354678ae, NOT reader-tested (S08 now places; S06 moved). v10 keeps tested 96df6e91. Resume steps in memory mvp-rick-sets-kit-5.md.

## Dec 15 video-generator pivot (owner 20:34Z): sets supply keyframe stills for AI start/end-frame clips
- S238 sets-kit/keyframes.py: full-frame keyframes (characters in) at 544x960 (LTX /32, Wan /16; KFW/KFH for a 2K reference), exact frame lists from the motion thread (KFFRAMES json / FRAMES), 1/s grid fallback, kf.json with characters on screen and clip pairs.
- S239 harbourlift HLSHIP (painted-band hulls, cream sails, turquoise water, after AG T135): weak hull change plus gold band streaks on the S07 deck -> opt-in, not baked.
- S240 genclean.py: before keyframes, hides long thin set wires (W_cable, G_line; GCTHIN .03 m) that shimmer in AI clips; keeps crossbars/legs.
- S241 LESSON: keyframes MUST do the stills7 per-shot setup (only the shot's CHR_/SHC_ collections, LL_* trimmed). Without it other shots' cast/shadow twins block the sun: pilot S11 street rendered dark grey. KFPIN pins scale-reveal boards (1943 board was an edge-on strip at S04 185/199).
- S242 shipswap.py: asset-lib own-built rick_galleon in place of the scanned Dutch galleon lost 8/8 two-order reads (q1881-q1884: 'flat untextured box, bare poles, plain sails'). Own-built ships need plank/weathering/carving detail to beat the scan; opt-in only.
- S243 GCSNOW: falling snow (S##_fl#) off for keyframes (pipeline: dots shimmer; snow in post). Flakes key hide_render per shot, so the curve must be dropped or frame_set re-shows them. Face variants: list entries {frame,end,start} render _end/_start stills (faces swap only at clip cuts).
- S244 KFFIX (camera thread kfframe AY.24 vendored): lead head cut at an edge -> per-still camera swing to Rick's .35/.65 slot. KFCLIPS=facelock kf_clips.json -> kf.json clips.
- Build order used for keyframes: motion day tail -> rickfinish_post day > harbourlift > storyprop (limit SHOTS: full run is very slow) > fgdress 96df6e91 > propclear -> face relink (ygfz4h) -> posekey -> heldprop -> facelock (7vfm7p) -> keyframes.py (genclean, pin, per-shot setup, KFFIX).
- S246-S250 (Dec 15 23Z-Dec 16 00Z) owner "zero AI anomalies" (buoy light walked in a Wan clip) -> background comes from Blender, generator supplies characters only. keyframes.py KFPLATE (plates along the path) then KFLOCK (pipeline decision: locked camera): per clip key_A/B through a frozen start camera, masks, shadowless plate + overscan (camera thread post2d fit: max(1.15, need)), per-frame character shadow-catcher pass; route B (need_res/need_os > 1.3, S06 dive) = plate sequence on the real path, keys locked at the END framing.
- LESSONS: (a) objects of other shots in shared collections (HATS70 3D hats) survive the CHR_ exclude and float into frame (S07 bowler over S06) -> take every other-shot S##_ object off camera/shadow; (b) visibility flags left foot-shadow dots on plates -> exclude the shot's CHR_/SHC_/HELD_ collections and re-link props; (c) camera-parented lights (harbourlift fill) and LOCKED_TRACK character cards must bind to the frozen camera, else lock keys drift (kfcheck: 52 % set change, dL +9); (d) CS_ plane visibility also lives in shared/NLA animation -> clear their animation.
- AG T164: 15 continuous Rick clips, 0 set artefacts; exact parallax -> Rick's sets are native 3D renders (INFERRED 95 %). Codex T165 kfcheck.py (set drift / colour / thin flicker, explicit masks) vendored + kflockcheck.py adapter.

## S251 (Dec 16): plate leaks from shared collections and moving props
- A character's 3D hat lives in shared collection HATS70 as well as CHR_<shot>; excluding CHR_ left the postman cap floating in plate.png/plateseq. Fix: during plates every own-shot character object gets ALL ray visibilities off (restored after). yzrarr aa804a0f.
- Props that move inside the clip (S11 letter going into the mailbox) were baked into the static plate at the lock frame while the generator layer brought them in from the hand -> double letter. Rule: any CHR_<shot> object whose world matrix changes over [a,b] belongs to the character layer (in masks, not in plate). yzrarr a0f8bcde. Verified S11 0697-0713: plate clean, letter in mask_B.
- Lesson for any generator plate: test "set only" by excluding collections AND by object, because objects can be linked into several collections.

## S252 (Dec 16): rest shots of the full Reykjavik video, night exteriors
- The 3 pilot blends hold every shot but carry one finish each; the night blend's MODE=interior (for S12) is wrong for the build's night exteriors (ROOM8 xN: S20 WN, S25/S27 MN, S26 PN). Fix = 4th blend: rickfinish_post MODE=night GLOWMIX=-0.35 (default night bloom 0.0 blows shop windows/lamps) + nightext.py (yzrarr 248adb65).
- Several grounds named cobbles_slz render as large hex tiles (game-asset tell, same as the S231 quay): nightext swaps hex grounds to stone flags on OBJECT-linked slots so day shots sharing the mesh keep theirs.
- Lead's guess that S21/S24 were night exteriors was wrong: the build marks them rooms (O customs office, H hall). Always read ROOM8/OUT8 in scene_rvk4.py before mapping shots to finishes.

## S253 (Dec 16): restage for framing (camera ask, S02)
- restage.py (yzrarr d92088b9) shifts character roots in camera space (keys, not .location). S02: shifting the frame pair (bookseller + kid) 0.4 m stacked the kid's head on the girl's; shifting all three pushed the girl off the left edge. Shifting only the outer character (bookseller -0.45 m) re-centred the pair (.64 -> .54) and made one Rick-like tight group. Lesson: re-centre by moving the OUTER character toward the group, not the whole pair.

## S254-S255 (Dec 16 21-22Z, owner v2/v3 review: crate 13 s, too bright)
- v4sets.py (yzrarr 8f383f2b): storyprop support ray check every 4th frame; S07 FISKUR crate hung 2.2 m over water after the v3 reframe -> off. LESSON: any reframing pass must re-run a support check on placed props.
- Brightness to Rick interior targets (Codex T197: mean Y .37, >90 % 1 %, <25 % 40 %): interior fill/bounce x.5 (Rick fill ~1/4 key), near lights, light planes, named white paper mats, S24 door roughness .85, S27 poster emission x.3. 9 interiors median .45 -> .35, >90 % .10 -> .06, shadows .27 -> .43. Keyed light energy must be scaled per key (S15 ramps), from stored originals (idempotent).
- LESSON: a blend saved after frame_set to another frame renders characters as dark ink smears -> every pass restores the frame before save (lead s27end/s15hold adopted).
- texsoft.py (yzrarr a69661ee, opt-in): scanned set maps downscaled x2 (normals x4), normal/bump x.5, snow/sea calmed, procedural noise detail capped. Sea S07 tex 10.4 -> 6.8 visibly calmer; street walls unchanged. Gap thread: rickcheck tex does not track texture fixes (Canny joints) -> judge by eye + Codex T212, not tex <= 5.7.
- S254b-d (Dec 16 22-23Z): v4b bf045988 S20 night lift (lamps x2.2 + world night key x2.5: p50 .08 -> .11), W_cranecrate hidden (hanging crate with no visible cable reads as floating at night), S26 glass hall darker. v4c 6f5f5c9f per Codex T243: S27 shop-window .52 -> .40 (>90 % .11 -> 0, poster full colour), S24 .49 -> .41. LESSONS: (1) keyed scene exposure per shot leaks because shot render ranges overlap (handles): light per shot instead. (2) A shared floor material (rkNX_flags S20+S26) must not be trimmed per shot. (3) Doubling day sky ambient blew S11 (>90 % .08 -> .16) and lifted dark streets only .02: day street darkness = dark saturated facades + low-res character ink, not ambient. (4) Trims must re-apply from stored originals, not first-wins (Codex T243 review).
- S257 (Dec 17 03-04Z) v5sets.py (yzrarr db30dfbf, Thursday candidate) from AG T225 blind test (v4 12/12 tellable, sets the tell in 6/12): "floating white orbs" = falling flake spheres 4-5 cm -> x.4; 500 set/prop ink hulls off (newest semi-real tier has none; AG T218); S27 shelves were solid 1 x .3 x 2.2 m boxes ("blank monolith slabs") -> bookcases with 274 spines; red booth flat procedural red -> painted vertical planks with seams + broad patches; painted facade cards (fac*.png) flat yellow panes -> top-lit gradient + curtains + dark lower band. Day world fill x1.5 (Codex T221) moved p50 only +.01 on stills. LESSON: look for primitives standing in for dressed props (solid boxes as shelves) - readers call them out at once.
