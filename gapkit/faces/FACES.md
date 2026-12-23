# Faces and endings, from 7 Rick films looked at caption by caption (Q, Dec 23)
Numbers marked (eye) are my counts on one picture per caption, about 390 faces; the rest is measured. Pictures are private: /mnt/project-files/mock-run-2026-12-22/gapkit/faces/.

## How often a face changes, and which faces: two different things
| | Rick | Balloon | Beethoven |
|---|---|---|---|
| One expression stays on, middle | 21 frames (353 spans, 9 videos, checks thread) | lead 12, everybody else 26 | lead 6, everybody else 28 |
| Longest | 173, 90 % under 63 | lead 50, others 139 | lead 70, others 87 |
| Lead's share of time in one family of faces (eye for Rick) | 40-97 %, middle 62 | 29 % | 25 % |
| Frames from the last caption to the end of the film (Rick has no poster scene) | 13-23 | 48 | 37 (Lisbon 38) |

Rick changes OFTEN, but keeps coming BACK to the same home face: calm, smirk, calm, shock, calm. The owner's point 7 (faces stay too long) stands: it is the people around our leads who freeze. `facehold.py` is the gate for that. The home face never excuses a longer hold.
Not comparable, don't quote: "Rick 2 to 9 faces, ours 27 to 30". Rick's was counted by eye in coarse groups, ours by card names.

## Method for the plan
1. **Give each lead one own face, written in the cast list, that IS the joke.** The cook stays bored through storm and pirates. The widow never blinks at the bell. The boss grins while he ruins people. Default if nothing better: half-closed lids, short shut mouth off centre.
2. **At least half of the lead's time in that family.** Inside it the expression still changes about every 21 frames (Rick's middle): brow, look, mouth, a sweat drop that slides down. Side people too.
3. **Leave it a handful of times a film (INFERRED: 4 to 7), on the word that turns the story** ("dead", "nobody", "worse"), for 15 to 45 frames, then go back.
4. **Hold on purpose:** when everyone panics and the lead does not care, Rick keeps one face for 5 to 8 captions with a blink in between. Rare, at most once a film, signed `face_ok` with that reason.
5. **Opposites in one picture:** lead flat, the others wide-eyed. Round white eyes are rare, about 1 face in 8 (eye), so they still shock.
6. **Open mouths belong to whoever speaks or screams.** In a quoted line the mouth changes on every caption. While the narrator talks, mouths stay shut.
7. **Last face change on the last word:** widow smirks on "hers", archer on "misses", boss's eyes pop on "nobody".

## Endings: advice for the story's last beat
The poster payoff is our own promotional scene, which Rick doesn't have (owner, Dec 23 09:48Z). His ending times and camera numbers are no standard for it: it may stay as long as it needs. Use this section for the last beat of the story before it.

In Rick's films the joke lands ON the last word, then the film is over.
Kinds seen, one or two each, so pick a different one every time:
| Kind | Rick's example in our words |
|---|---|
| The weapon turns on the villain | the big wave drops on the pirates |
| Quiet winner | small smirk beside what they got away with |
| Winner with the disaster behind them | arms crossed, explosion at their back |
| Door opens on the dark truth | nice sign, sad person behind the glass |
| Too late, new proof | the thing everybody hit is gone, somebody hits the leftover |
| Loser who never finds out | officer fumes, steam from the ears |
| New habit | the careless driver now sits as straight as a pole |
Shared by all 7: it happens in the story's own place, the last line gives NEW information, a big face or a big event fills the last picture, the camera still travels in the last 2 seconds (busiest 10 frames move or zoom 8 to 70 % of the width in 7 of 7; balloon and Beethoven 1) and settles for about the last 20 frames.
**For our poster (ideas, no limits from Rick):** hang it in the story's own place, whole and readable, and give it a new funny payoff each time. Balloon and Beethoven both end on the same beige wall, same two lamps, small people under a poster: never build that picture again.

## Checks
- `facehold.py` (checks thread) is the gate for how long a face stays.
- `python3.11 -I ownface.py FOLDER_OF_BLENDS`: advice only, says whether each lead has a home face. Never blocks.
- `python3 -I endcheck.py FILM.mp4`: advice only, never blocks, not in the gate. It says how a film's last 2 seconds compare with Rick's story endings; a poster payoff may differ.
