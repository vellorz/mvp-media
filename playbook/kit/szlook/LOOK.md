# LOOK.md: realistic settings (owner's yes, Dec 23 22:35Z: "Yes, with soft backgrounds")
Settings only. Rick stays the model for people, clothes, acting, pace and camera. Style is copied from Segment Zero, never his footage, sets, lines or music. Balloon, Beethoven and Lisbon are not redone.

**One command, last thing before a scene goes to the farm** (build, bake, arms, checks first; about 5 s, then the render):
    $P -I szlook.py out/PART/PART.blend FRAME 40 STILL.png save=out/PART/PART_look.blend
Render `PART_look.blend`. Run it once on a scene, always from the plain blend. It never touches people (`RKC_`, `RK_ink`), pictures (`pic_`) or posters.

| It does | By the name of the thing |
|---|---|
| Finds the hour itself: day, dusk, night, eclipse, room, roomnight, jail (or `hour=...`) and sets light, blue shade, haze, glow, lens | lamps: `key...` = the main lamp of a room |
| New houses, single setts, lanterns | `rkH_...`; ground with material `cob`, `cobn`, `cobst`, `farcob`, `b_sett` |
| Pillow-shaped blocks, slabs, boards become cut stone and sawn wood | `..._blocks`, `..._slabs`, `..._boards`, `tower`, `yardwall`, `quoins` |
| Green balls become leaves | material with `clump` in its name |
| Wear on everything else: uneven tone, specks, dirt where things meet, rubbed edges, changing shine | kind read from the material name (`KIND` table: wood, stone, metal, cloth, paper, land, leaf, food, water) |
| Sharp lead, soft background; the focus walks with the lead | nearest person near the middle, `..._root`; other person: `focus=METRES`. Nobody in the picture: the thing in the middle, followed through the scene, with a deeper sharp zone |

**Name materials for what they are**, or they get the plain kind `thing`. A flat painted lawn, a one-colour wall or a blank prop stays poor: build the shape first (steps 14, 15), this pass gives it surface and light, not form.

Pale ground (sand, snow) by day gets less sun by itself; the log line shows `SUN x`. Still too bright: `sun=.5`.

Checks: `setlook.py STILL.png...` (light, colour, blue shade, soft distance against 5 of his films) must end SETLOOK OK, and `test_szlook.py` SZLOOKTEST OK after every change of the tool. Then look at the still at full size:
- faces near-white (L 85 or more), the lead's face sharp, everybody who speaks readable
- lettering, signs and the poster readable and not worn away
- no paving over a floor that has its own stones, no piece of a roof in the air, no white or black hole in a floor
- shadows only from things that are in the set

Numbers (median, whole frames): middle lightness his 37, Rick 50; blue of the shade his -2, our films before +7, this tool -2.
What gives way to it: background blur off, neutral shade, props without wear, setmatch limits for grain, soft edges and the warm/cold split. All other Rick numbers stay: far distance, wall at an angle, one big thing, low camera, no outlines on sets.
Licence: every surface is made by code in Blender, nothing downloaded.
Skies: a sky picture, `rickland.sky` or a plain colour all work; a scene without any sky gets a plain blue one and the line NO SKY, then build a real one. Walls from `wallpaint.py` bring their own wear and get only a third of this one.
