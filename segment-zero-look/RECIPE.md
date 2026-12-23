# Segment Zero's realistic settings, and how we build them in Blender (Dec 23 2026)
Scope: SETTINGS ONLY. Rick stays the model for people, acting, pace and camera. Style is copied, never his footage, sets, lines or music.
STATUS: APPROVED by the owner, Dec 23 22:35Z ("Yes, with soft backgrounds"). How to use the tool: LOOK.md. The text below is the research and the first version (Vienna street); numbers in the recipe part are of that version.

## How he makes them
- He says on his channel page that he builds every Short in code with Claude. His sales pages (codedshorts.com, read through a stored copy) name the engine: three.js + Remotion. No AI video generator, no Blender.
- He sells the kit: skill 29.90 EUR, full pack 69 EUR (prices rise Jan 1). It lists 104 places, props and characters, 76 materials, 42 skies, 8 light moods, "one continuous camera with focus pulls". Origin of the models and textures is NOT stated. Not bought: budget is $0.
- Everything below comes from looking at his frames, so the settings are our reading, not his numbers.

## What makes the settings look real (11 videos looked at, 5 newest measured at 1080p)
1. Real models, not toy shapes: thin window bars, deep window openings, rain pipes, drains, rivets, panel lines, lettering on everything.
2. Small-scale surface: brick, wood and paving at true size, each with wear, dirt, dents, wet or snowy patches.
3. Two-colour light: a low warm sun or lamp against BLUE shade. Shade measures b* -1.4 for him, 0.0 for Rick, +7 for our two films (ours is brown).
4. Lamps and lit windows burn in nearly every picture, by day too.
5. Air: things fade to blue or gold with distance.
6. Lens: the person is sharp, the street behind is soft.
7. Darker picture, bright middle: median lightness 37 (Rick 50), middle 6 lighter than the edges (Rick 4, ours 0 to 2).
8. Wet ground that mirrors the lamps; steam, snow, sparks.

| median of 30 frames a film | dark | middle | bright | colour | shade b* | light b* |
|---|---|---|---|---|---|---|
| Segment Zero (5) | 9 | 37 | 83 | 20 | -1.4 | 12.7 |
| Rick (3 newest) | 13 | 50 | 89 | 18 | 0.0 | 5.6 |
| Ours, balloon | 10 | 44 | 88 | 20 | +7.3 | 10.5 |
| Ours, Beethoven | 8 | 34 | 92 | 16 | +6.8 | 12.5 |

(Whole frames, people included.)

## Our recipe: szlook.py
Runs on a FINISHED scene of ours. People, props in hand, acting and camera stay. All surfaces are made in Blender by code: no downloads, no licence to log.
    python szlook.py SCENE.blend FRAME PERCENT OUT.png hour=day|night samples=20 focus=METRES
1. house(): same footprint as our old house, new model (windows 8 cm deep, 19 thin shutter slats, cornice, gutter, pipe, single tiles).
2. plaster(), stone(), wood(), tile(), metal(), pane(): cloud, streak, dirt, chips, fine grain, bump.
3. paving(): one real stone each, 9 cm, tilted and toned one by one; wet patches lower the roughness.
4. AIR table: day sun 8.0 at 30 degrees (1, .80, .52), fill blue .95; night moon 2.6 blue, lamps (1, .5, .16).
5. haze(): every surface fades to the haze colour with distance (inside the surface, so edges stay clean under blur).
6. air(): f/2.6 by day, f/1.3 at night, focus on the lead; faint glow; edges down 28 %.
Set focus per scene to the lead's distance.

## Where it conflicts with Rick
| Point | Rick rule | New look |
|---|---|---|
| Background blur | off in about 9 of 10 shots | on in most shots |
| Brightness | middle 50 | darker, about 37 (his; ours already varies 34 to 44) |
| Surfaces | calm, one tone a stone, 79 % of props without wear | grain, dirt and wear everywhere |
| Shade | neutral | blue |
| Shapes | slightly chunky game models | thin, true to life |
Unchanged: near-white faces (lightness 92 to 93 in the tests, limit 85), no outlines on sets, low camera, wall at an angle, far view, one big thing.
Measured with setmatch.py (one frame each, Rick's limits, no video encode first; a hint, not the full three-view check):
night now 3 fail 6 warn, new look 3 fail 3 warn (grain too low, soft edges, warm/cold split too strong); day now 1 fail 6 warn, new look 1 fail 4 warn.
So the new look sits no further from Rick on this check than what we have. The real clashes are background blur and the strong warm/blue split, plus the taste rule on wear.

## Not done
- Done since: rooms, land, city wall, trees, sea, theatre, jail, sunset, eclipse (43 of the 59 scenes of both films looked at as test stills, covering every kind of place in them). Snow, rain and modern vehicles are not covered: no scene of ours has them yet.
- Time per frame at 1080x1920 on a 4-core cloud machine: 90 to 100 s at 20 samples, against 58 to 64 s now at 16.
