# Mannerisms: how to pick one, and how to invent one
Works for any script. Data: `rick_beats.json` (263 beats, 18 Rick videos, track Q). Timings are measured in 6-frame steps. What a line
"means", its emotion and its relation are INFERRED labels from one reader.

## A. Pick (once per script, right after the voice-over is final)
1. Cut the script into beats: one per clause. For each, write **who the line is about** (79 % of Rick's beats belong to that person).
2. Write what it **means for that person** (win, loss, boast, refusal, reveal...) and the **emotion**. Not the literal words.
3. Mark the lines where **nobody acts**: the camera or a prop carries it, the character is walking or running, the poster is up. Rest is a
   choice and needs a reason in the sheet.
4. `mannerplan.py suggest` prints what Rick did on lines with that meaning and emotion, with real examples. Choose from it, or go to B.
5. Set the **relation** to the words. Rick: acts them out 53 %, reacts 24 %, adds a joke the words don't say 17 %, plays against them 4 %.
6. `mannerplan.py compile` checks the plan and writes the cues. It fails: a line with neither move nor reason, a move used more than twice
   or twice in a row, more than 75 % literal, no added joke, nothing resting, too many moving parts, tilts bigger than Rick's.

## B. Invent (when nothing in the list says it)
1. Name the **object or fact** in the line: bed, soup, recipe, three years.
2. Ask: **what would that do to his body, his clothes or what he holds?** Take the smallest sign that shows it. Rick's own inventions touch
   the thing the line is about and show a result the words leave out (the clerk wipes his sweat with a banknote).
3. Write it as one verb: "miss the bed". If you need two verbs it is two moves.
4. Build it in `build_moves.py` with `new(...)`: 2-3 parts, one of them carries the size, a face change, and which Rick moves it is made
   from. Hands aim at body spots (cheek, belly, mouth, temple...), never at raw coordinates. The head leans INTO a hand that holds it.
5. Size and hold come from the emotion, not from taste: 7 f reaction, 13 f mockery or pride, 19 f defeat. Surprise fast and small,
   showing off slow and wide.
6. **Still test:** render the peak with `stage.py`, no sound. If you can't name the feeling from one still, change the shape, not the timing.

## C. Timing the compiler applies
Starts 3 f before the word, lands about 6 f after it, done once, 6 f out. The face moves first or with the body. An earlier move gives way to
the next one. Micro-movement (blink, breath) goes on during a long hold.

## D. Run
    python3 mannerplan.py suggest BEATS.json WORDS.json
    python3 mannerplan.py compile BEATS.json WORDS.json CUES.json
    bpyrun.py -- X.blend narract.py CUES.json WORDS.json X.blend          body
    bpyrun.py -- X.blend facekey.py CUES.json KIT/face2cards X.blend      face (before talk, facealive, turnsync)
    bpyrun.py -- X.blend limbroot.py OUT.json --fix X.blend               keeps hands that touch the body where they are
On quoted lines the mouth belongs to the lip-sync pass; the move only sets the pose and the expression under it.

## E. Not covered yet
How often Rick leaves a line with no mannerism, what the other characters do meanwhile, and the camera (track Q's frame pass).
`facepalm` still bends the arm badly in front of the face: don't use it until fixed.
