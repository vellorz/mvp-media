# Rick style notes, Dec 22 (owner's six points, measured)
Main source: Rick 35 (the spike video, fRiuArwaa5E). Also 04, 10, 12, 22, 24, 34. 30 fps, hw = head widths.
MEASURED = tracked frame by frame. BY EYE = read off frame tiles (+-3 f). INFERRED = our reading, not seen in Rick.
Learn the mechanism, never copy his gag, footage or lines.

## 1. Walk bounce (MEASURED, two walks in 35)
- f553-590, step 12-13 f: the body dips TWICE per step (.08-.10 hw): feet widest, and feet passing.
- The head dips on the same frames and once more in between: every 3.2 f, .07 hw. No lag on the shared dips. Head tip about 1 deg.
- f975-1018, faster legs: head and body as one, .08-.10 hw, every 3.6-4 f.
- Bounce stops when he stops. Earlier side walks (07, 21, 24) bob .21-.33 hw once per step: use that for brisk or silly walks.

## 2. Hats and props react (HIGH PRIORITY)
| moment | what happens | numbers |
|---|---|---|
| "Are you insane?" 35 f839-873, MEASURED | sink and tip forward, shoot up, head stops, HAT KEEPS GOING, lands crooked | sink .22 / 10 f / 7.5 deg; rise .55 / 10 f; hat top 2-3 f after the head top; lift .13; 11 deg back; lands 3 f; stays ~6 deg off |
| waking 35 f778-784, MEASURED | hat over the eyes pops up to its seat | 2 f up, .10 too far, settled by f784 |
| pulling the blind 35 f785-802, MEASURED | head goes with the arm, then swings back | 11 deg forward in 7 f, 27 deg back in 9 f; torso about a third |
| shouted at 04 f428-460, MEASURED | tall hat blown over away from the shout, flaps | 20 deg in 6 f, then 20-34 deg every 6-7 f |
| slapped 22 f775-781, BY EYE | helmet flies off | 3-4 f |
| airbag 35 f1276-1282, BY EYE | sunglasses slide from the hair onto the eyes, then he grins | 6 f |
Rules: (a) stuck on the way up, leaves only when the head STOPS; (b) one hop, never a wobble loop; (c) it does not land perfectly; (d) the person next to him reacts too (she ducks and shuts her eyes, f859-866).
Not found: aprons, belts, scarves or hair that lag. A feather stays within 2 deg of its hat. Small swings on those are INFERRED: under .05 hw and 5 deg.
Do not copy the shadows in the f839 scene (owner).

## 3. Loose 3D things as comedy (BY EYE)
- 35 f486-545: the taxi he has just fixed is hit from behind. His stack of brake boxes bursts, and the brake disc HE FITTED rolls out (~f513), crosses in ~28 f and tips flat as the picture blends away. He only stares.
- 24 f118-142: tyre rolls past the sitting man in 14 f, tips over in 4 f, stays flat. 24 f339-354: same after the sign drops to 0.
- 24 f1048-1064: the lawn chair folds up under him on "fall over".
- Quiet jokes in the set: "best previous record: 0 days", cobwebs on the counter, a bird's nest in it (35 f990-1010).
Recipe: the thing comes from the story object itself; it arrives AFTER the hit, when the joke seems over; one slow roll of 0.5-1 s, tips, lies still; the person stays deadpan; the narrator never mentions it. Once or twice a video.

## 4. Flat people in tight 3D spaces (BY EYE, 35 f36-78, 725-772, 1212-1308, 1339-1363, 1475-1524, 1617-1755)
How he does it:
- The camera sits where the near door or windscreen would be, so that side of the car is simply not in the picture. Only a sill or a roof edge frames the bottom or top.
- The body card stands just IN FRONT of the seat back, bottom on the cushion. The whole head is clear in front of headrest, pillar and roof.
- Only four things may overlap the body: the wheel, the belt (drawn on the body), the airbag, the lower sill.
- Arms run to the wheel rim, legs are thin lines going down into the dark footwell.
- From OUTSIDE (f1755+) only head and shoulders show in the window; the door hides the rest.
- The camera moves little and never crosses to the card's edge.
His flaws, to avoid: seat and leg run through each other (f738, f1700); hand hidden behind the wheel with no grip (f1500); outside, the head is cut flat by the door with no shoulders (f1760).
Our rule: people card at least a hand's width in front of the seat back; roof .3 hw above the hat; hand drawn ON the rim; shoulders visible above the door line; check every frame for the card touching roof, pillar or door.

## 5. First person (BY EYE)
35 f606-724 wheel and drill, no hands; 24 f1302-1369, 1473-1552, 1638-1754 driving; 12 f524-577 desk with two forearms; 12 f645-769 walking, phone rises from below; 34 f1848-1965 through binoculars.
- Show the person first. Go in with a 5 f blend, or a ~12 f dive into the pupil. Stay 2-4 s. Come out on their face reacting.
- Eye height, level horizon, thing centred. Hands come from the bottom or the sides, or are left out while the tool works alone.
- Something keeps moving: wiper, road, wheel turning on the word, thumb.

## 6. Scene length and joins (BY EYE, 7 videos, 105 scenes; scenes7.json, scenecheck.py)
- Seconds per scene, 10 % / middle / 90 % / longest: 1.3 / 3.0 / 9.0 / 23.0. Newest video: 1.2 / 1.9 / 5.6 / 11.3.
- 10-21 scenes a minute (middle 13.5). The FIRST scene lasts 1.2-10 s, middle 2.5.
- Joins 8-18 a minute, middle 15, nearly all blends of 3-6 f. Video 24 is the exception, 13 plain cuts. About 1 in 4 place changes is one camera travel with no join.
- Shape: many places of 1-3 s round one or two long homes.
- Limits: found by one reader; joins +-3 f, travels +-8 f. scenecheck passes Rick 7/7, but its limits come from the same 7.

## Our Lisbon cut (lisbon_NEXT_720.mp4) against this
- 13 scenes, 11.8 a minute, middle 3.6 s: inside Rick's range.
- FAULT: the first scene (monastery gate, f0-467) lasts 15.6 s. Rick's longest first scene is 10.0.
- Fix proposal: two cutaways on words already in the voice. f207-272 "The country had closed every monastery": other monastery doors shutting. f401-467 "a secret recipe only the monks knew": the old monastery kitchen, monks hiding the recipe. The gate then runs 6.9 s, 4.3 s and the video has 16 scenes, 14.6 a minute.
