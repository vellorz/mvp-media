# Sets like Rick (measured Dec 23)
Rick's 4 newest full videos (22, 24, 34, 35): 60 scenes, one frame each, counted by eye by one reader. Ours: 12 evenly spaced frames each of balloon and Beethoven.

## Why ours look cheap, in numbers
| | Rick | Balloon | Beethoven |
|---|---|---|---|
| Far distance in the picture (sky line, land, street end) | 46 of 60 | 6 of 12 | 1 of 12 |
| A wall filmed straight on | 3 of 60 | 6 of 12 | 11 of 12 |
| Whole person standing free in the open, both legs to the feet | 14 of 60 | 3 of 12 | 10 of 12 |
| One big thing (a fifth of the picture or more) | 48 of 60 | 8 of 12 | 4 of 12 |
| Long lines that lie dead level | 11 to 33 % | 53 % | 85 % |
| Colour variation of the ground | 14.6 to 15.5 | 11.9 | 10.7 |

The old set check (setmatch) gives both films no FAIL: it measures how busy the surface is, and small even bricks count as detail. More texture on a flat wall right behind the people does not close this gap. In the balloon scene files the camera stands at 0 to 5 degrees to the wall in 11 of 27.

## Rules
1. **See far.** Outdoors the picture reaches the horizon. Indoors there is an opening with something behind it, or the room is seen at an angle with its far corner.
2. **Turn the camera 20 to 45 degrees** to the main wall, so its lines run into the depth. INFERRED: the angle range; Rick's exact angles were not measured.
3. **Put the person in something:** behind a table, in a basket, among sandbags, in a car.
4. **One big thing** made for this story fills a fifth of the picture.
5. **Ground:** large calm surface with a few big marks (road line, puddle, crack, shadow, grass edge). Not one small brick pattern from edge to edge.
6. **Light:** low sun, long shadows across the ground, also from things outside the picture (blinds, a tree). A dark part and a bright part in the same picture.
7. **Sky** with two-tone clouds takes a third to half of an outdoor picture.

## Tools and checks
- `rickland.py`: painted skies (noon, storm, sunset, dusk), valley with fields, river, trees, hills and mountains, mud with puddles and tracks, road, shadows from outside the picture. New seed and colours for every video.
- `viewcheck.py PLAN.json` before building: far, angle, cover, big thing per scene.
- `python3.11 -I viewscene.py FILE.blend` on each scene file: measures far distance and wall angle, so the plan can't just claim them.
- `setfilm.py FILM` on the preview and the final film. Passes Rick's 4 newest, fails both of ours.
- Then still the look with your eyes: each place beside 2 Rick frames.

## Limits
rickland was judged by eye beside frames 22 f1885, 34 f1160, 34 f275, 24 f221. Close grass is not in it: use the foliage parts. Rick's older video 10 (toon style) fails setfilm on level lines.

## The far end of a street (added Dec 23, owner on Lisbon 0:42: "you can see where the terrain ends")
Rick, 26 wide pictures in 12 videos (study N1): no end by accident. The ground runs on behind the last big thing for 9 to 25 % of the picture's height, then houses, a hill, a bend or haze close it. One bare horizon in 96 scenes, and there the emptiness is the joke.
- **Streets:** `closer.street_end(loc, rot, width, kind, seed, houses)` where the street stops: `bend`, `square` (with a tower), `steps`, `gate`. Its ground lies on from yours, hills stand behind the roofs. Another kind, seed and colours in every video.
- **Open land:** `rickland.valley`. **Haze** in the colour of the sky at the horizon: `closer.veil`.
- `closer.house(...)` is one painted front with real window reveals, shutters, sills, tiles, chimney; near the camera give it `px=300`.
- Look at the frame where the camera turns furthest, not only at the first: that is where the Lisbon street showed its end. Then `viewcheck.py` of the check kit.
