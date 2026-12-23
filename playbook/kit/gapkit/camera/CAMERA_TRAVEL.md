# Camera travel and joins, like Rick (measured Dec 23)
Source: 7 full Rick videos (04, 10, 12, 22, 24, 34, 35), every frame, 83 travels, 105 joins. Joins were read by eye by one reader. A second, older measurement of 35 Rick videos agrees: fast zooms 4 to 34 a minute, middle 17, in every video.

## What Rick does
| | Rick, middle (lowest to highest) | Lisbon | Balloon | Beethoven |
|---|---|---|---|---|
| Travels a minute | 11 (6 to 16) | 14, mostly short swings | 1.7 | 0.9 |
| of these IN or OUT, not only sideways | 9 (3.6 to 14) | 4 to 5 | 0 | 0 |
| Frames per travel | 27 (15 to 47) | 16 | | |
| Size of the subject over a travel | in x2.8, out x0.32 | x1.1 | | |
| Fastest frame | 6 % of the picture width (14 % for one in ten) | | | |
| Joins without any link | 33 % (18 to 46) | | | |

- Speed: slow start, fastest in the middle, slow landing. The camera creeps on before and after (0.4 % of the width a frame); it never stands dead still.
- A travel FOLLOWS something or passes something: the oil stream, the string up to the bell, the rocket, the hook; over the wall to the army; between two people to the man behind them; through the window, the car door, the binoculars; down through the ground to the cellar; from the person to the prop and back.
- Of 105 joins 45 keep the same person or thing at the same spot of the picture (bell to bell, face to face), 26 go through a window, door, screen or eye, 34 have no link. Most common on both sides of a join: the camera pushes in before and goes on pushing in after.

## Steps for every video
1. PLAN. Group the scenes by place. Every place is ONE built set, large enough to fly through. For each join write one link: `travel`, `same:THING`, `through:THING` or `none`. Two scenes in a row in the same place are always a travel (owner, Dec 23). Write what each travel follows or passes. Run `linkcheck.py PLAN.json` (example_plan.json shows the format).
2. BUILD the set, then fly: `flight.py` (`View` for each held view, `via` points for windows, walls, gaps). It times the move to Rick's speed on the real distances and refuses a move that is too fast, too short or only sideways. `hits()` lists frames where the lens goes through something.
3. LOOK at every 3rd frame of each travel: the new subject is in the picture before the middle of the move, no blank wall fills the frame.
4. PREVIEW film: `travelcheck.py FILM --plan PLAN.json`.

INFERRED (no Rick number behind it): the lens has turned to the new subject after 60 % of the way.

## Limits
`travelcheck.py` counts moves, it does not know whether a move makes sense; that is step 3. It passes all 7 Rick videos and fails balloon and Beethoven; the limits come from the same 7 videos, so that pass is no independent proof.
The camera must be flown before the characters are baked: cards turn to the lens on every frame (`cam.pos(f)`).
