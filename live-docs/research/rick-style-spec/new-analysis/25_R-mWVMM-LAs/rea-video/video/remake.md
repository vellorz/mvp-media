---
videomd: 1
part: remake
tokens: 3212
---

## Remake plan

### Step by step

This is a 3D / animation. Do the steps in this order; the detail for each is in the matching subsection below.

1. **Write the content**: write yours in the same 7 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: one reference image per character, the same one in every shot: Hero, Captain, Guards
3. **AI shots**: 13 shots (59 s) to make with a video model. Pick the model first: tell the agent which one and it plans the stretches, inputs and prompts for it (`rea-video plan <folder> --model <model>`)
4. **Voice**: the original is TTS voice-over; record it yourself or use TTS; 7 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
5. **Edit**: follow the order and lengths in the shot list; the original has 13 shots at 4.5s each; 3 transitions under “Edit”
6. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
7. **Sound effects**: 29; place similar ones from a library at the times under “Sound”
8. **Put it together and compare**: hand the shots you made to the agent; `rea-video remake` places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**13 3D render shots → 6 generation units, 6 Seedance 2.0 calls**

### Generation units

- Grouping: consecutive shots share a call where they fit, ≤15s per call; a long stretch is cut at a scene change first
- Inputs: the source stretch, subtitles erased, is the reference video; the model follows its shots, camera and pacing
- Audio: the model can generate action sound effects and ambience along with the picture; voice-over is better done as separate TTS and mixed in, so copy and timing stay editable
- Packaging: the subtitle, text label, styled text on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

| Unit | Shots | Time | Length | Feed | Prompt |
|---|---|---|---|---|---|
| G1 | #1, #2 | 0.0–12.4s | 12.4s | reference video | draft |
| G2 | #3–#5 | 12.4–19.6s | 7.2s | reference video | draft |
| G3 | #6, #7 | 19.6–32.8s | 13.2s | reference video | draft |
| G4 | #8, #9 | 32.8–39.1s | 6.3s | reference video | draft |
| G5 | #10 | 39.1–53.0s | 13.9s | reference video | draft |
| G6 | #11–#13 | 53.0–59.1s | 6.0s | reference video | draft |

**G1 · shots #1, #2 · 12.4s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 0.0–12.4s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #1: determined (medium) · brows low, flat mouth (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (wide lit-to-shadow ramp), cool (daylight / cool-white LED), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Shot 1: Hero (green tunic, topknot) pushes a black iron ball across a dusk road beside a lantern post; flat 2D figure in 3D set.Acting (moderate, not exaggerated): brows low, flat mouth; leans forward and swings the arm
Shot 2: Continuous 11.6 s camera move (hard cut at f26 to f270, dissolve at f266 and a hidden hard cut at f374 are inside the rea-video span): ball in foreground, camp and moon in background. rea-video shot 2 hides joins at f266 and f374.
```

**G2 · shots #3–#5 · 7.2s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 12.4–19.6s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #3: nervous (medium) · sweat drop, wide eyes (expression in the first frame, see “Acting and emotion”)
- Acting #4: suspicious (medium) · brows angled down, frown (expression in the first frame, see “Acting and emotion”)
- Acting #5: sneaky (light) · narrow eyes (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (wide lit-to-shadow ramp), cool (daylight / cool-white LED), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Shot 1: Red-carpet tent, captain (red hat, purple robe) sweating, hero bowing at lower left; 2D cards in a lit 3D tent.Acting (moderate, not exaggerated): wide eyes with a sweat drop; shoulders stiff
Shot 2: Low-angle wide of the tent, captain tall at centre, kid small at left. rea-video shot 4 hides dissolves at f543 and f573 only partly: its start f474 is a hard cut.Acting (moderate, not exaggerated): angled brows and a frown; upright stance
Shot 3: Hero crouched pushing the ball, huge moon behind; short dissolve beat.Acting (very subtle, barely visible): narrow eyes; crouched, pushing the ball
```

**G3 · shots #6, #7 · 13.2s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 19.6–32.8s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #7: angry (strong) · brows down, teeth (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (wide lit-to-shadow ramp), cool (daylight / cool-white LED), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Shot 1: 12.7 s static-ish wide on the camp, small figures round a fire, ball rolling in the foreground. One real take f590-f969.
Shot 2: Guard in red plaid armor raises a sword over the ball.Acting (openly expressed, features stay natural): brows down; sword raised
```

**G4 · shots #8, #9 · 6.3s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 32.8–39.1s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #8 (key): gleeful (strong) · wide grin, teeth, angled brows (first frame + performance transfer, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (wide lit-to-shadow ramp), cool (daylight / cool-white LED), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Shot 1: Close-up of a grinning guard, sparks flying from the ball (CG particles).Acting (openly expressed, features stay natural): wide grin and angled brows; leans over the ball
Shot 2: Wide moonlit camp, hero standing on a crate centre, others sit.
```

**G5 · shots #10 · 13.9s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 39.1–53.0s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #10: curious (light) · eyes wide (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (wide lit-to-shadow ramp), cool (daylight / cool-white LED), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Medium-wide of guards at dusk, torch lit, spear raised. rea-video #10 and #11 are one real 15.2 s take (f1174-f1628).Acting (very subtle, barely visible): eyes wide; spear raised
```

**G6 · shots #11–#13 · 6.0s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 53.0–59.1s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #12: alarmed (medium) · eyes wide (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (wide lit-to-shadow ramp), cool (daylight / cool-white LED), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Shot 1: Dark hill, glowing coil in distance, drawn white cracks on the road (2D ink overlay).
Shot 2: Camp wide in blue-hour light, antlered helmet figure at centre, two crouching at sides.Acting (moderate, not exaggerated): eyes wide; crouch
Shot 3: Full-frame CG fireball dissolving through white into daylight mushroom smoke (f1736-f1742).
```

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #1 | hero | determined (medium) | brows low, flat mouth | leans forward, arm swinging | — | expression in the first frame |
| #3 | captain | nervous (medium) | sweat drop, wide eyes | stiff, head tilted | — | expression in the first frame |
| #4 | captain | suspicious (medium) | brows angled down, frown | upright, arms down | — | expression in the first frame |
| #5 | hero | sneaky (light) | narrow eyes | crouched push | — | expression in the first frame |
| #7 | guard | angry (strong) | brows down, teeth | sword raised | — | expression in the first frame |
| #8 | guard | gleeful (strong) ★key | wide grin, teeth, angled brows | leans in over the ball | — | first frame + performance transfer |
| #10 | guard | curious (light) | eyes wide | spear raised | — | expression in the first frame |
| #12 | guards | alarmed (medium) | eyes wide | crouch | — | expression in the first frame |

- **expression in the first frame**: Get the expression right in the first frame; the prompt only describes the motion and the change
- **first frame + performance transfer**: The emotion is the point of the shot: get the expression right in the first frame; if that is not enough, act it once on camera and transfer the performance to the character (Runway Act-Two, Kling Motion Control, Wan Animate)
