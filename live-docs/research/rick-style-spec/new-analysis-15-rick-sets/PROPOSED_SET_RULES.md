# Proposed SET rules (sets thread, Dec 7 2026) — rule block 650-669

Status: PROPOSED, waiting for the owner. Nothing here is in RULES_CONSOLIDATED until he approves; then the text goes to the "Close every gap to Rick's style" thread to fold (it owns the rulebook and the BI task-prompt section).
Evidence: FINDINGS.md S1-S10. Two readers = me (124 census stills + 10 full-res frames + tests) and Antigravity T025 (84 shots #21-#27 at 1080p). "Agreed" below means both readers found the same thing.

## SET1 -> rule 650: SEMI-REAL STYLISED SETS (amends 589 for the newest tier)
Sets look like a stylised-real diorama (realism about 4 of 5): 3D models with stylised PBR materials and real relief (stone blocks, planks, bark grooves, wet asphalt), lit by real 3D light; 0 px ink on sets (592 stands). Never photo-real or photo-scanned surfaces (agreed: photo-real 0 %). Ground near the lens is the most real-looking thing in frame: 3D grass blades, gravel, packed dirt, wet road.
Sky: never a photo sky (agreed 0 %). Use stylised puffy cumulus over a gradient, soft volumetric-looking clouds (a blurred, desaturated HDRI shown to the camera is OK when it reads soft, kit/softsky.py), an overcast deck, or a night sky with a glowing moon disc.
Amends 589: drop "painted, tiled or flat with dark-shade or black detail lines" for ground and walls; keep "no photo sky, no photo-scanned PBR, no whole-frame grain".

## SET2 -> rule 651: DEPTH OF FIELD MOSTLY OFF (amends 570, 215 and the f-stops in 487)
About 90 % of Rick's newest shots have no visible depth of field; about 10 % have a softly blurred background, and those are macro prop inserts, a close-up or a view through a window. Never strong blur on both near and far (agreed: T025 none 90.5 %, soft 9.5 %; my full-res read: mild).
Rule: set shots render with DOF off or f/11+ so the set stays readable near to far. Keep 401 (foreground bokeh, sparingly) and 419 (macro prop shots f/1.4-2, at most 2 per video). Retire 570's "background about a third as sharp" target and its top/centre Laplacian proxy (it reads plain sky and plain walls as blur), 215's medium-shot background blur, and 487's "rooms f/2.8-4".

## SET3 -> rule 652: 3D GRASS AND STYLISED TREES OUTDOORS
Outdoor videos show 3D blade grass in about 1 shot in 4; where it appears it covers about 18 % of the frame (3-45 %), in verges, yards, field edges and at tree bases (agreed). Blades are tapered, stylised, dark at the root and light at the tip, and sway gently; not scanned grass clumps. Trees have sculpted, grooved bark and clumped leaf-card canopies. Kit: rickset.blade_clump + rickenv.scatter (about 26 clumps per m2 in verges, 7-12 at edges).

## SET4 -> rule 653: ATMOSPHERE, LIGHT AND LENS
- Key light from the side in about 60 % of shots (agreed).
- Haze: none about 55 %, light about 40 %, strong under 10 %.
- Bloom: light in about half the shots, heavy only on fires, explosions, headlights and bulb signs.
- Volumetrics in about 1 shot in 4: dust, sun shafts, rain, fog in light beams (593 stands for dust/smoke FX).
- Practical lights: median 2 per shot; night and interior sets always carry some (595 stands).
- Exposure locked: no eye-adaptation drift, even through a big flash.
- No lens effects: no chromatic aberration, no anamorphic streaks, no vignette, no 3D motion blur on camera or vehicle moves.
- Lenses wide (about 60 %) or normal (about 30 %); camera at eye (about 50 %), waist (25 %) or knee height.

## SET5 -> rule 654: CHARACTER SCALE AGAINST REAL PROPS
A standing adult is about 0.95x a sedan's height, about 1.05x a fence post, about 0.70-0.75x a doorway and about 0.35-0.50x a castle wall (agreed, inferred from frames). Sets and props stay at real-world size; characters are a little short against them.

## Held (one measurer or untested)
- Detail density: Rick fills 36-73 % of the frame with textured detail vs our tests' 16-43 % (one tool). Needs a second check.
- Engine choice: readers disagree (me: real-time/UE5; T025: Blender Cycles 75 %). The UE5 vs Blender A/B on the PC decides what we use, not a rule yet.

## SET7 -> rule 655 (proposed Dec 7 ~11:58Z, amends 564): PLACE AND TIME TRANSITIONS (S30)
- Each video picks one join style: dissolve-led (place changes mostly 9 f dissolves, like #21/#22/#25) or cut-led (place changes mostly hard cuts, dissolves only in the setup, like #23/#24). Rick's place changes split 18 dissolves / 17 hard cuts.
- Every narrated time jump ("Eventually", "the next week", "that night", "next morning") is a 9 f dissolve (5-13 f) centred on the time word (Rick 6/7).
- One FX wipe per video at the climax or a big time jump: a 3D fireball, dust cloud, money burst or smoke fills at least 80 % of the frame for 10-16 f and the cut hides under it (Rick 4/5 videos; 593's 3D-FX rule applies).
- No whip pans or 2D wipes at place changes (Rick 0/41); fast moves stay inside shots (565).
- Optional once per video: push in through a character's face, hard cut to that character's POV.
Kit: kit/transitions.py plan_joins(beats, style). Gate: rickcheck hard cuts per 10 s stays in 564's band.

## SET8 -> rule 656 (proposed Dec 7 12:56Z, amends 566/569): IN-FRAME GRAPHICS (S12 + S38, two reads)
- No floating 2D graphics: no titles, labels, arrows, maps or diagrams over the picture (Rick newest five 0/152 frames). The one exception is a device HUD (dashcam, phone screen) shown only in that device's POV.
- Words live on 3D objects in the set (signs, papers, money, labels, plaques), lit by the scene, in a real-world design style. They appear on about 10-20 % of frames, and only where the setting would have words. In period or foreign settings without them, crests and emblems on banners do that job.
- One hero sign or printed prop per video carries the joke or the stakes, recurs in the hub set, and changes state when the story turns (a counter that resets, a marquee that gains "DON'T", a headline).
- An abstract line is shown with an insert close-up of the object, a sign, a reaction or a POV. It is not shown with a diagram or map (amends 566 and 569's diagram/map clauses and 569's ~25 % text share).
Kit: kit/signs3d.py (gantry_sign, marquee_arrow, counter_board), test_town.py SIGNTXT=1, kit/gfx/hud_dashcam.py.

## SET9 -> rule 657 (proposed Dec 7 14:05Z, extends 611): HUB SETS ARE 360 WORLDS (S43)
- Rick shoots his hub from 6-7 camera stations facing every direction (#24: low close, along the road, aerial, inserts, under the tree, across the road, night POV; #22 the same pattern). So every hub set is built as a full world: ground and set dressing to the horizon in every direction, roads and paths running out both ways, far trees or terrain all round. No grey void, no visible end of a ground patch.
- Before any build, the hub passes a five-station still check: aerial, low close (character near the lens), insert of the hero sign/prop, reverse angle, approach along the road or path. Each still shows no void, no set edge and no floating object.
Kit: test_tree.py WORLD360=1 (recipe S43); same idea applies to fort, camp and house hubs.
- SET9 evidence update (S47, 14:23Z): 4/4 newest videos checked (#21 car-on-highway 66 %, #22 fort, #24 tree 65 %, #25 camp 74 %), each hub filmed from 5-7 stations. A moving hub (a car) needs the road world and the cabin built on all sides too.

## STATUS Dec 7 17:24Z
- OWNER APPROVED by card: SET8 = RULE 656 (17:17:34Z), SET7 = RULE 655 (17:17:47Z), SET9 = RULE 657 (17:18:41Z). 655 carries the pointer to the gap thread's rule 630 (9 f time-word dissolves, 4-8 f other sentence-join dissolves). Fold requested from the gap thread (owner of RULES_CONSOLIDATED on tkrtgf) at 17:24Z.
- Vehicles card: owner chose "Allow free Fab-licensed cars" (17:18Z). Free Fab-licensed car models may be used; no credits in videos (owner Dec 4 rule stands). Hand-built stays the fallback.
