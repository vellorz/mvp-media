# full_v1 render-fault sweep (full.mp4, 59.5 s, 1080x1920)
Method: 119 frames at 2 fps as contact sheets, full-res grabs on suspects, ffmpeg blackdetect + scene-cut scan.

| t (s) | Fault | Severity | Evidence |
|---|---|---|---|
| 10-11 | Bookseller's arm crosses fishwife's chin (already known) | major | f21-f24 |
| 22.0-22.5 | Printer holds the Bókatíðindi sheet over his mouth and chin | major | f45-f46, hi 22.2: only the eyes show above the paper |
| 26.0-28.0 | Man in the white hat holds the journal in front of his mouth and moustache for about 2 s while he "reads" | major | f53-f56, hi 26.5/27.5: paper covers the lower half of his face |
| 37.5-39.0 | Two kids hold open books right in front of their faces, so only their hats and the tops of their heads show | major | f76-f78, hi 38.5 |
| 30.1-33.0 | Lighting pop: the dark night dissolve turns into a blown-out, sunlit interior (white ceiling glare and window) under the "night" caption | major | cutB strip 29.7-30.2: dark frames, then a bright jump at 30.13 |
| 33.5-34.5 | Close-up: a thin black arm or stick crosses the top-right of the face card | minor | f68-f69, hi 34 |
| 25.3-25.7 | Crossfade double exposure: a ghosted big head and the man in the white hat sit over the street scene for about 0.4 s | minor | f52, hi 25.5 (clean at 25.2 and 25.8) |
| 44.5-48.3 | Office officer close-ups: the hat or head is clipped at the top or left frame edge; at 48.0 only half his face is in frame, with the stamp arm crossing it | minor | f90-f92, f95-f97 |
| 42-44 | Night customs shot: a striped character is cut in half by the right frame edge | minor | hi 43.5 |
| 21.0-21.5 | Paper insert: a stray dark limb pokes in from the right edge with no body | minor | f43-f44, hi 21 |
| 15.0-16.0 | The bookseller's head touches or is cut by the top edge, and snow particles show over a sunny daytime harbour | minor | f31-f33 |
| 53.5-55 | Book-flood shot: a character at the left edge is cut in half | minor | f108-f110 |
| all | No black or empty frames (blackdetect found none). Captions stay clear of faces and are never cut off. No floating or sunk characters found. | ok | |

## Top 3
1. Faces covered by held props (22 s printer, 26-28 s journal reader, 38 s kids behind books): this happens in 3 more scenes on top of the known 10 s arm, so treat it as one fault and fix it at the source. Hold props at chest height, or offset them from the face card.
2. 30.1-33 s: the "night" Christmas room renders as bright daylight right after a dark dissolve. This is a lighting mismatch plus a visible brightness pop.
3. 44.5-48 s office officer: repeated head cropping at the frame edge, plus the stamp arm crossing his face at 48 s. Frame it wider or move the camera target down.
