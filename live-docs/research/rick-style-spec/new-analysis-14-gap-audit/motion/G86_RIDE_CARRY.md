# G86 VEHICLE RIDING + CARRY (Rick, traced at 30 fps)
Dec 7 2026 ~11:30Z. Bursts /root/g61/v86 (v03 = #03 29.0, v11 = #11 23.5, c09 = #09 53.0; tool /root/g61/st78/burst.py). Catalog: vehicle 39 rows, carry 25.

## Ride samples
| # | t | words | vehicle motion | rider |
|---|---|---|---|---|
| 03 | 29.0-30.5 | "his go CLICKETY CLACK over every gap" | camera tracks with the carriage and pushes in to the window (~1.6x in 10 f). Jolt ONLY on the sound words: frame/window tilts ~3-5 deg over 2-3 f at 29.53-29.67 ("clickety"), back by 29.70; smaller jolt on "clack" | rides the jolt rigidly with the carriage (no own bounce); face pops to wide eyes ON "clickety" onset (29.43), sweat drop same frame; coffee cup jolts + splashes over 29.47-29.67; blink at 30.0; mouth wobble on "clack" |
| 11 | 23.5-25.0 | "he DRIVES 2 hours to the lottery" | ~6 f dissolve from the previous shot onto "drives"; car drives toward lens, camera tracks it: car red-mass centroid moves smoothly 345 -> 299 px (of 480) then flat; NO bob or vibration (measured frame to frame < 1 px jitter) | hands on wheel, body still; face swaps happy-closed / happy-open every ~6-8 f (singing); time passing shown by a sky grade sweep (sunset violet -> day blue over ~0.5 s on "hours") |

### Ride grammar
1. The vehicle glides; no constant engine bounce. Rick moves the CAMERA with it (track + slow push).
2. Shake/jolt is an EVENT: only on a sound word or bump word, 2-3 f tilt (3-5 deg) and back, everything in the vehicle rides it rigidly; props react (spill), face pops on the word onset.
3. Rider life = face swaps every 6-8 f (sing, chat) and one arm gesture at most (G65: wave/cheer); body still.
4. "Time passes" during a drive = sky/grade sweep, not a cut.

## Carry sample
| # | t | words | what happens |
|---|---|---|---|
| 09 | 53.0-54.8 | "he WALKS into their office with a BOX full of cards" | walker enters from behind the seated guard, box at waist with both forearms under it ("DESK STUFF" label to lens), box rides the body with no lag; camera pans with him then settles; he STOPS on "office" (53.67) at the desk, holds; smug-closed-eyes smile on "box" (54.33); seated guard swaps faces (side-eye, raised brow, squint) every 6-10 f as the listener |

### Carry grammar (with G65 catalog rows 01/04/05/07/09/12/15)
1. Light boxes: both forearms under, box at waist/belly, rigid to the torso (no secondary lag), body upright; label/face of the prop turned to the lens.
2. Heavy (cannonballs #15, pot #04): held lower (belly/hip), lean ~10 deg forward while walking, single-side pot on the hip with slight lean away.
3. Stop on the destination word, then the face (not the body) delivers the beat; listeners react with face swaps.
4. Two-hand trays held out toward the receiver with ~5 deg lean-in (#08).

## Ours vs Rick
- Ours: vehicle shots in sets thread models; our builds gave rigs a constant lib.alive drift inside vehicles (rules 608-610 retire that). No "jolt event" helper: GAP (small). Proposed helper: jolt(f, deg=4, n=3) on the vehicle parent + prop spill FX, keyed to sound words. Hand to sets thread (vehicles) + ours for riders.
- Carry: London carry lessons + parametric pick-up already size props and hold them rigid at the belly. Matches. No gap except "prop label faces lens" (check in builds).
- No new rule; candidate PS4 (vehicle jolt on sound words only, no idle bounce) if a second sample confirms. #03 is n=1 for jolt timing.
