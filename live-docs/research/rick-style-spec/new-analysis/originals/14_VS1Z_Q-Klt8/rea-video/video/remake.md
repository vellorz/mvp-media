---
videomd: 1
part: remake
tokens: 4296
---

## Remake plan

### Step by step

This is a 3D / animation. Do the steps in this order; the detail for each is in the matching subsection below.

1. **Write the content**: write yours in the same 16 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (live footage) needs the original files, listed under “What to prepare”; one reference image per character, the same one in every shot: Scholar/inventor, Emperor, Courtiers and guards
3. **AI shots**: 21 shots (64 s) to make with a video model. Pick the model first: tell the agent which one and it plans the stretches, inputs and prompts for it (`rea-video plan <folder> --model <model>`)
4. **Live shots**: 1 shots to film yourself; camera and light under “Shoot” below
5. **Voice**: the original is TTS voice-over; record it yourself or use TTS; 11 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
6. **Edit**: follow the order and lengths in the shot list; the original has 22 shots at 3.0s each; 14 transitions under “Edit”
7. **Subtitles and styled text**: timing and style under “Packaging layer”
8. **Music**: find a track at the same tempo and mood (source: to confirm, about 140 BPM, F major)
9. **Sound effects**: 25; place similar ones from a library at the times under “Sound”
10. **Put it together and compare**: hand the shots you made to the agent; `rea-video remake` places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**21 3D render shots → 6 generation units, 6 Seedance 2.0 calls; live action 1 shot → 1 scene, 1 camera setup**

### Generation units

- Grouping: consecutive shots share a call where they fit, ≤15s per call; a long stretch is cut at a scene change first
- Inputs: the source stretch, subtitles erased, is the reference video; the model follows its shots, camera and pacing
- Audio: the model can generate action sound effects and ambience along with the picture; voice-over is better done as separate TTS and mixed in, so copy and timing stay editable
- Packaging: the text label, styled text on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

| Unit | Shots | Time | Length | Feed | Prompt |
|---|---|---|---|---|---|
| G1 | #1–#6 | 0.0–13.5s | 13.5s | reference video | draft |
| G2 | #7–#11 | 13.5–26.9s | 13.4s | reference video | draft |
| G3 | #12, #13 | 26.9–31.8s | 5.0s | reference video | draft |
| G4 | #15–#18 | 33.1–46.1s | 13.0s | reference video | draft |
| G5 | #19–#21 | 46.1–58.4s | 12.3s | reference video | draft |
| G6 | #22 | 58.4–64.8s | 6.4s | reference video | draft |

**G1 · shots #1–#6 · 13.5s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 0.0–13.5s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #1: deadpan (medium) · half-lidded eyes, flat mouth (expression in the first frame, see “Acting and emotion”)
- Acting #2: deadpan (medium) · stick pushes the ball into the jaws (expression in the first frame, see “Acting and emotion”)
- Acting #3: stern (medium) · brows lowered, flat mouth (expression in the first frame, see “Acting and emotion”)
- Acting #4: stern (medium) · brows low, mouth open (expression in the first frame, see “Acting and emotion”)
- Acting #5 (key): panic (medium) · scholar: wide eyes, sweat drop; emperor: stern face then fanged laugh (expression in the first frame, see “Acting and emotion”)
- Acting #6: amused (medium) · closed laughing eyes (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (almost no lit / shadow edge), warm (about 3000–4000K), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Shot 1: Slow drift, then a snap push-in and truck right to a close-up of the dragon's mouth. Acting (moderate, not exaggerated): half-lidded eyes, flat mouth; raises stick toward the dragon mouth
Shot 2: Snap push-in to the jaws, drift, crane up and arc over the jar to reveal a throne hall. Acting (moderate, not exaggerated): stick pushes the ball into the jaws
Shot 3: Locked medium with a slight drift. Acting (moderate, not exaggerated): brows lowered, flat mouth; raises one finger
Shot 4: Locked medium, slight drift. Acting (moderate, not exaggerated): brows low, mouth open; wags finger
Shot 5: Fly down the carpet and push in on the emperor, then pull back as he laughs. Acting (moderate, not exaggerated): scholar: wide eyes, sweat drop; emperor: stern face then fanged laugh; scholar arm up; emperor shakes with laughter
Shot 6: Orbit with slow push-in, then crane down to a low angle on a frog under a dragon spout. Acting (moderate, not exaggerated): closed laughing eyes; bodies shake
```

**G2 · shots #7–#11 · 13.4s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 13.5–26.9s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #7: smug (medium) · heavy-lidded, small frown (expression in the first frame, see “Acting and emotion”)
- Acting #8 (key): startled (medium) · eyes pop wide (expression in the first frame, see “Acting and emotion”)
- Acting #9 (key): bored (medium) · half-lidded reflected face (expression in the first frame, see “Acting and emotion”)
- Acting #10: amused (medium) · tears, open mouths (expression in the first frame, see “Acting and emotion”)
- Acting #11 (key): smug (medium) · deadpan then wink (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (almost no lit / shadow edge), warm (about 3000–4000K), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Shot 1: Crane up to reveal the army, crane back down to the emperor. Acting (moderate, not exaggerated): heavy-lidded, small frown; stands still
Shot 2: Slow push-in then a fast push-in on the frog mouth and gold ball. Acting (moderate, not exaggerated): eyes pop wide; jolts upright
Shot 3: Pull back with tilt up from the bowl. Acting (moderate, not exaggerated): half-lidded reflected face; still
Shot 4: Slow pull-out with a drift right. Acting (moderate, not exaggerated): tears, open mouths; one falls backward
Shot 5: Push-in with ease-out. Acting (moderate, not exaggerated): deadpan then wink; raises goblet
```

**G3 · shots #12, #13 · 5.0s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 26.9–31.8s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #12: dazed (medium) · closed eyes (expression in the first frame, see “Acting and emotion”)
- Acting #13: tired (medium) · small figure (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (almost no lit / shadow edge), warm (about 3000–4000K), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Shot 1: Pull-out then push-in on the jar drifting up-left. Acting (moderate, not exaggerated): closed eyes; flung through the arch
Shot 2: Locked sky, hill layer scrolling down-left. Acting (moderate, not exaggerated): small figure; pulls the cart
```

**G4 · shots #15–#18 · 13.0s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 33.1–46.1s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #15 (key): startled (medium) · closed eyes then wide eyes (expression in the first frame, see “Acting and emotion”)
- Acting #16: panic (medium) · sweat, stare, grin (expression in the first frame, see “Acting and emotion”)
- Acting #17: mocking (medium) · smirk, laugh (expression in the first frame, see “Acting and emotion”)
- Acting #18: dejected (medium) · flat mouth, drooped eyes (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (almost no lit / shadow edge), warm (about 3000–4000K), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Shot 1: Slight push, then pull-out 3.7x with tilt up. Acting (moderate, not exaggerated): closed eyes then wide eyes; wakes up
Shot 2: Slow push-in with slight drift. Acting (moderate, not exaggerated): sweat, stare, grin; runs with a lantern
Shot 3: Truck right and push past guard one. Acting (moderate, not exaggerated): smirk, laugh; guard two leans and laughs
Shot 4: Slow dolly-out matching the walk. Acting (moderate, not exaggerated): flat mouth, drooped eyes; walks toward camera
```

**G5 · shots #19–#21 · 12.3s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 46.1–58.4s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #19 (key): shocked (medium) · wide eyes (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (almost no lit / shadow edge), warm (about 3000–4000K), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Shot 1: Static, crash push-in toward the palace, slow drift up the smoke. Acting (moderate, not exaggerated): wide eyes; stands by the jar
Shot 2: Crane down along the pendulum with a slight orbit, then tilt up the rod to a wall lamp
Shot 3: Locked, then slow tilt-down following the ball
```

**G6 · shots #22 · 6.4s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 58.4–64.8s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (almost no lit / shadow edge), warm (about 3000–4000K), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Pan right and crane down to the jar, then pedestal-down through a cracked street into strata
```

### Shooting scenes

Shoot every shot of one scene before moving to the next; within a scene, shoot the wider sizes first and the close-ups last so the lighting is set only once. Leave about 1s of handle at both ends of every take.

**S1**: shots #14 (1.23s on screen); city gate, hill, camp, wall walk, road, stone gate, sunset hill, torches
- Lighting: coloured ambient light (RGB lights / neon), key light frame left, three-quarter front, warm (about 3000–4000K)
- Setup medium close-up · moving camera (gimbal / handheld pan) · push-in: shots #14, 1.23s on screen, shoot about 3.2s

### Real material in the picture (the original files are needed)

1 shots, 1.23s (2%) contain real material (screen recordings, screenshots, photos, embedded video); a model cannot stand in for them:

- **live footage** (whole frame): shots #14, 1.2s in all

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

**all 19 shots**

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #1 | scholar | deadpan (medium) | half-lidded eyes, flat mouth | raises stick toward the dragon mouth | — | expression in the first frame |
| #2 | scholar | deadpan (medium) | — | stick pushes the ball into the jaws | — | expression in the first frame |
| #3 | scholar | stern (medium) | brows lowered, flat mouth | raises one finger | — | expression in the first frame |
| #4 | scholar | stern (medium) | brows low, mouth open | wags finger | — | expression in the first frame |
| #5 | scholar then emperor | panic (medium) ★key | scholar: wide eyes, sweat drop; emperor: stern face then fanged laugh | scholar arm up; emperor shakes with laughter | — | expression in the first frame |
| #6 | courtiers | amused (medium) | closed laughing eyes | bodies shake | — | expression in the first frame |
| #7 | emperor | smug (medium) | heavy-lidded, small frown | stands still | — | expression in the first frame |
| #8 | scientist | startled (medium) ★key | eyes pop wide | jolts upright | — | expression in the first frame |
| #9 | emperor | bored (medium) ★key | half-lidded reflected face | still | — | expression in the first frame |
| #10 | courtiers | amused (medium) | tears, open mouths | one falls backward | — | expression in the first frame |
| #11 | emperor | smug (medium) ★key | deadpan then wink | raises goblet | — | expression in the first frame |
| #12 | inventor | dazed (medium) | closed eyes | flung through the arch | — | expression in the first frame |
| #13 | inventor | tired (medium) | small figure | pulls the cart | — | expression in the first frame |
| #14 | inventor | calm (medium) | closed eyes | sits by the fire | — | actor plays it |
| #15 | inventor | startled (medium) ★key | closed eyes then wide eyes | wakes up | — | expression in the first frame |
| #16 | inventor | panic (medium) | sweat, stare, grin | runs with a lantern | — | expression in the first frame |
| #17 | guards | mocking (medium) | smirk, laugh | guard two leans and laughs | — | expression in the first frame |
| #18 | inventor | dejected (medium) | flat mouth, drooped eyes | walks toward camera | — | expression in the first frame |
| #19 | inventor | shocked (medium) ★key | wide eyes | stands by the jar | — | expression in the first frame |

- **expression in the first frame**: Get the expression right in the first frame; the prompt only describes the motion and the change
- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once
