---
videomd: 1
part: remake
tokens: 3181
---

## Remake plan

### Step by step

This is a 3D / animation. Do the steps in this order; the detail for each is in the matching subsection below.

1. **Write the content**: write yours in the same 8 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: one reference image per character, the same one in every shot: S. Holt, Mary Ellen (widow), Dr. A. Hale, Nightcap neighbour, Porch neighbours
3. **AI shots**: 11 shots (59 s) to make with a video model. Pick the model first: tell the agent which one and it plans the stretches, inputs and prompts for it (`rea-video plan <folder> --model <model>`)
4. **Voice**: the original is TTS voice-over; record it yourself or use TTS; 12 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
5. **Edit**: follow the order and lengths in the shot list; the original has 11 shots at 5.4s each; 9 transitions under “Edit”
6. **Subtitles and styled text**: timing and style under “Packaging layer”
7. **Music**: find a track at the same tempo and mood (source: to confirm, about 152 BPM, A minor)
8. **Sound effects**: 27; place similar ones from a library at the times under “Sound”
9. **Put it together and compare**: hand the shots you made to the agent; `rea-video remake` places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**10 3D render shots + 1 2D animation shot → 4 generation units, 5 Seedance 2.0 calls**

### Generation units

- Grouping: consecutive shots share a call where they fit, ≤15s per call; a long stretch is cut at a scene change first
- Inputs: the source stretch, subtitles erased, is the reference video; the model follows its shots, camera and pacing
- Audio: the model can generate action sound effects and ambience along with the picture; voice-over is better done as separate TTS and mixed in, so copy and timing stay editable
- Packaging: the text label, styled text on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

| Unit | Shots | Time | Length | Feed | Prompt |
|---|---|---|---|---|---|
| G1 | #1, #2 | 0.0–13.2s | 13.2s | reference video | draft |
| G2 | #3–#5 | 13.2–27.2s | 14.0s | reference video | draft |
| G3 | #6 | 27.2–46.4s | 19.2s (2 calls) | reference video | draft |
| G4 | #7–#11 | 46.4–59.5s | 13.1s | reference video | draft |

**G1 · shots #1, #2 · 13.2s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 0.0–13.2s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #1: amused (medium) · Holt: eyes-closed happy arcs, wide toothy grin with orange moustache; gravedigger: half-lidded deadpan, flat mouth (expression in the first frame, see “Acting and emotion”)
- Acting #2: panic (medium) · coffin man cycles sleeping, waking, alarm, annoyed, wide grin; neighbour wide shocked eyes (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), medium-soft, cool (daylight / cool-white LED), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Shot 1: Camera dives down into the open grave, then cranes up along a red-and-white string to a hanging gold bell on a wooden post; slow settle on the bell. Acting (moderate, not exaggerated): Holt: eyes-closed happy arcs, wide toothy grin with orange moustache; gravedigger: half-lidded deadpan, flat mouth; Both stand side by side by the grave; gravedigger holds a cigarette
Shot 2: Pull back from the bell to reveal the cross-section, hold, push in and tilt down to the coffin; dissolve to a snowy night bell post as the bell starts swinging. Acting (moderate, not exaggerated): coffin man cycles sleeping, waking, alarm, annoyed, wide grin; neighbour wide shocked eyes; coffin man lies still, finger tied to string
```

**G2 · shots #3–#5 · 14.0s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 13.2–27.2s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #3: nervous (medium) · neighbour: eyes snap open after lying back; porch moustached man: sweat drop, wide eyes (expression in the first frame, see “Acting and emotion”)
- Acting #4: annoyed (medium) · doctor half-lidded, resigned (expression in the first frame, see “Acting and emotion”)
- Acting #5 (key): smug (light) · half-lidded eyes, flat mouth, lip-flap (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), medium-soft, cool (daylight / cool-white LED), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Shot 1: Slow push-in on the neighbour, accelerating toward the window; dissolve into a snowy street of wooden houses with porch lights turning on left to right. Acting (moderate, not exaggerated): neighbour: eyes snap open after lying back; porch moustached man: sweat drop, wide eyes; neighbour sits up then lies down; porch trio shove each other forward
Shot 2: Slow truck right with a slight push as the woman drags the doctor. Acting (moderate, not exaggerated): doctor half-lidded, resigned; woman drags the doctor along the snow
Shot 3: Slow push-in and slight truck right; the doctor raises a certificate and slips a banknote into his pocket. Acting (very subtle, barely visible): half-lidded eyes, flat mouth, lip-flap; lifts the certificate then pockets the bill
```

**G3 · shots #6 · 19.2s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` call 1: source 27.2–36.8s (subtitles and stickers erased); `@视频1` call 2: source 36.8–46.4s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #6 (key): calm (light) · wife: heavy-lidded, blank stare, lip-flap; Holt: eyes-closed smirk then wide toothy grin (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), medium-soft, cool (daylight / cool-white LED), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Slow push toward the wife, truck right to the shovel with a rack focus, swing back to a medium close-up. Acting (very subtle, barely visible): wife: heavy-lidded, blank stare, lip-flap; Holt: eyes-closed smirk then wide toothy grin; wife sits rocking; Holt sits up in the coffin
```

**G4 · shots #7–#11 · 13.1s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 46.4–59.5s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #7: calm (light) · blank stare (expression in the first frame, see “Acting and emotion”)
- Acting #8: calm (light) · half-lidded eyes, flat mouth (expression in the first frame, see “Acting and emotion”)
- Acting #9: tired (light) · blinks, lids sink and close (expression in the first frame, see “Acting and emotion”)
- Acting #10: calm (light) · eyes closed (expression in the first frame, see “Acting and emotion”)
- Acting #11: calm (light) (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), medium-soft, cool (daylight / cool-white LED), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Shot 1: Slow pull-back and truck left, easing to a hold. Acting (very subtle, barely visible): blank stare; rocking chair sways
Shot 2: Slow push-in as a light band slides down her face. Acting (very subtle, barely visible): half-lidded eyes, flat mouth; still
Shot 3: Slow push-in; she blinks, grows drowsy and falls asleep. Acting (very subtle, barely visible): blinks, lids sink and close; head droops while rocking
Shot 4: Locked high angle with a very slow push while the light shifts from night blue to dawn orange. Acting (very subtle, barely visible): eyes closed; asleep in the chair
Shot 5: Slow drift, big pull-out with truck right, settle, then arc and push toward the bell
```

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #1 | S. Holt (red-haired man) and g | amused (medium) | Holt: eyes-closed happy arcs, wide toothy grin with orange moustache; gravedigger: half-lidded deadpan, flat mouth | Both stand side by side by the grave; gravedigger holds a cigarette | — | expression in the first frame |
| #2 | coffin man (Holt) and nightcap | panic (medium) | coffin man cycles sleeping, waking, alarm, annoyed, wide grin; neighbour wide shocked eyes | coffin man lies still, finger tied to string | — | expression in the first frame |
| #3 | nightcap neighbour; porch trio | nervous (medium) | neighbour: eyes snap open after lying back; porch moustached man: sweat drop, wide eyes | neighbour sits up then lies down; porch trio shove each other forward | — | expression in the first frame |
| #4 | woman and doctor | annoyed (medium) | doctor half-lidded, resigned | woman drags the doctor along the snow | — | expression in the first frame |
| #5 | doctor A. Hale | smug (light) ★key | half-lidded eyes, flat mouth, lip-flap | lifts the certificate then pockets the bill | — | expression in the first frame |
| #6 | wife (Mary Ellen); Holt in cof | calm (light) ★key | wife: heavy-lidded, blank stare, lip-flap; Holt: eyes-closed smirk then wide toothy grin | wife sits rocking; Holt sits up in the coffin | — | expression in the first frame |
| #7 | widow | calm (light) | blank stare | rocking chair sways | — | expression in the first frame |
| #8 | widow | calm (light) | half-lidded eyes, flat mouth | still | — | expression in the first frame |
| #9 | widow | tired (light) | blinks, lids sink and close | head droops while rocking | — | expression in the first frame |
| #10 | widow | calm (light) | eyes closed | asleep in the chair | — | expression in the first frame |
| #11 | widow (in dissolve) | calm (light) | — | — | — | expression in the first frame |

- **expression in the first frame**: Get the expression right in the first frame; the prompt only describes the motion and the change
