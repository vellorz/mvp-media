---
videomd: 1
part: remake
tokens: 3303
---

## Remake plan

### Step by step

This is a tabletop / unboxing / product. Do the steps in this order; the detail for each is in the matching subsection below. 35% of the time is a 3D / animation; its steps are included.

1. **Write the content**: write yours in the same 6 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (live footage) needs the original files, listed under “What to prepare”; one reference image per character, the same one in every shot: the inventor, the commander, the enemy general, fort soldiers, enemy army
3. **AI shots**: 5 shots (24 s) to make with a video model. Pick the model first: tell the agent which one and it plans the stretches, inputs and prompts for it (`rea-video plan <folder> --model <model>`)
4. **Shoot**: 4 scenes, shoot each scene in one go; phone held vertical, mostly medium close-up; light: three-quarter key + fill (standard set-up) — key from the front-side of the subject, fill light or bounce board on the other side lifting the shadows, key: LED + softbox from 45° high on one side of the desk; grade: natural (close to the original colours) (setups under “Shoot”)
5. **Voice**: the original is human recording; record it yourself or use TTS; 11 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
6. **Edit**: follow the order and lengths in the shot list; the original has 10 shots at 6.7s each; 8 transitions under “Edit”
7. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
8. **Sound effects**: 30; place similar ones from a library at the times under “Sound”
9. **Put it together and compare**: hand the shots you made to the agent; `rea-video remake` places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**5 3D render shots → 4 generation units, 4 Seedance 2.0 calls; live action 5 shots → 4 scenes, 4 camera setups**

### Generation units

- Grouping: consecutive shots share a call where they fit, ≤15s per call; a long stretch is cut at a scene change first
- Inputs: the source stretch, subtitles erased, is the reference video; the model follows its shots, camera and pacing
- Audio: the model can generate action sound effects and ambience along with the picture; the voice was recorded by a person: record it separately and mix it in rather than having the video model speak, so copy and timing stay editable
- Packaging: the subtitle, text label on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

| Unit | Shots | Time | Length | Feed | Prompt |
|---|---|---|---|---|---|
| G1 | #3 | 36.9–39.1s | 2.2s | reference video | draft |
| G2 | #5 | 40.5–43.4s | 3.0s | reference video | draft |
| G3 | #8, #9 | 48.4–60.4s | 12.0s | reference video | draft |
| G4 | #10 | 60.4–66.8s | 6.4s | reference video | draft |

**G1 · shots #3 · 2.2s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 36.9–39.1s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (almost no lit / shadow edge), warm (about 3000–4000K), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Wide slightly high angle on a stone rampart at dawn, coat-covered cart in the middle, siege ladders swing up and slam against the wall top.
```

**G2 · shots #5 · 3.0s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 40.5–43.4s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #5 (key): nervous (strong) · D: mouths wide open and flapping, eyes wide; A: eyes half closed, mouth flat (first frame + performance transfer, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (almost no lit / shadow edge), warm (about 3000–4000K), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Medium shot, eye level, inventor centred between soldiers; soldiers shout and lean in, inventor stays still, slow push-in.Acting (openly expressed, features stay natural): row of soldiers with wide eyes and open flapping mouths lean in toward the inventor, who stands still with half-closed eyes and a flat mouth
```

**G3 · shots #8, #9 · 12.0s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 48.4–60.4s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #8 (key): determined (strong) · eyes narrowed, mouth set (first frame + performance transfer, see “Acting and emotion”)
- Acting #9: surprised (medium) · eyes wide, mouths open (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (almost no lit / shadow edge), warm (about 3000–4000K), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Shot 1: Medium shot, inventor beside the cart on the rampart; he pulls the cover off in one sweep and lights the rope end with a torch.Acting (openly expressed, features stay natural): eyes narrowed, mouth set; he sweeps the coat off the cart with one arm, then bends and lights the rope
Shot 2: Macro low angle under a wooden cart, camera flies along a burning fuse as the spark races through drilled holes; then wide on the cart bristling with rockets.Acting (moderate, not exaggerated): soldiers with wide eyes and open mouths lean back from the cart
```

**G4 · shots #10 · 6.4s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 60.4–66.8s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #10 (key): proud (medium) · eyes half closed, small smile (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (almost no lit / shadow edge), warm (about 3000–4000K), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Wide low angle: dozens of rockets launch off a cart in a smoke-trail lattice and rain on a packed army; then a close-up of the inventor with a small smile as a fireball blooms behind.Acting (moderate, not exaggerated): eyes half closed, a small smile, standing still facing camera while a fireball blooms behind
```

### Shooting scenes

Shoot every shot of one scene before moving to the next; within a scene, shoot the wider sizes first and the close-ups last so the lighting is set only once. Leave about 1s of handle at both ends of every take.

**S1**: shots #1 (4.8s on screen); valley below the fort, green hills, marching army
- Lighting: soft frontal light (flat light), key light frontal, warm (about 3000–4000K)
- Setup medium close-up · moving camera (gimbal / handheld pan) · push-in: shots #1, 4.8s on screen, shoot about 6.8s

**S2**: shots #2 (32.07s on screen); rampart, blue, crushed blacks, rain streaks, rim strokes
- Lighting: three-quarter key + fill (standard set-up), key light frame right, three-quarter front, warm (about 3000–4000K)
- Setup medium close-up · moving camera (gimbal / handheld pan) · pan / track: shots #2, 32.07s on screen, shoot about 34.1s

**S3**: shots #6 (1.67s on screen); rampart, sandstone floor, ladders, parapet
- Lighting: soft frontal light (flat light), key light frontal, warm (about 3000–4000K)
- Setup medium close-up · moving camera (gimbal / handheld pan) · push-in: shots #6, 1.67s on screen, shoot about 3.7s

**S4**: shots #4, #7 (4.7s on screen); field / enemy army, dense crowd, banners
- Lighting: soft frontal light (flat light), key light frontal, warm (about 3000–4000K)
- Setup medium close-up · moving camera (gimbal / handheld pan) · push-in: shots #4, #7, 4.7s on screen, shoot about 8.7s

### Real material in the picture (the original files are needed)

5 shots, 43.23s (65%) contain real material (screen recordings, screenshots, photos, embedded video); a model cannot stand in for them:

- **live footage** (whole frame): shots #1, #2, #4, #6, #7, 43.2s in all

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #1 | A | focused (medium) | eyes narrowed down at the board, mouth pressed flat | leans over the board, both hands on a hand drill, shoulders pumping; 0.0s drilling, eyes down; 2.0s camera leaves him, army in the valley | — | actor plays it |
| #2 | A, B, D | angry (strong) ★key | A: eyes closed and reopened on the commander's question (f404-413); in shot 6 brows crushed down, red face, popping veins, mouth wide open on the slap; B: mouth | A drills, carries the board, threads rope, swings an arm in a slap at f778; throws the coat over the cart at f916-936; 4.6s commander asks his question, mouth moving; 20.5s soldier reaches, A's face turns red with vein FX; 21.1s slap smear and shockwave ring; 25.7s rainy night, A throws coat over the cart; 29.3s A speaks his own line, lip-synced | Two in-picture quoted lines voiced by the narrator with lip-sync: the commander's question (f313-361 | actor plays it |
| #5 | A, D | nervous (strong) ★key | D: mouths wide open and flapping, eyes wide; A: eyes half closed, mouth flat | soldiers lean toward A and point; A stands still | — | first frame + performance transfer |
| #6 | A | calm (light) | eyes level, looking off toward the army, mouth closed | still, hands on the parapet | — | actor plays it |
| #8 | A | determined (strong) ★key | eyes narrowed, mouth set | pulls the coat off in one arm sweep, bends and lights the fuse; 0.0s grabs coat; 1.0s coat off, lights rope | — | first frame + performance transfer |
| #9 | D | surprised (medium) | eyes wide, mouths open | lean back from the cart | — | expression in the first frame |
| #10 | A | proud (medium) ★key | eyes half closed, small smile | stands still facing camera | — | expression in the first frame |

- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once
- **first frame + performance transfer**: The emotion is the point of the shot: get the expression right in the first frame; if that is not enough, act it once on camera and transfer the performance to the character (Runway Act-Two, Kling Motion Control, Wan Animate)
- **expression in the first frame**: Get the expression right in the first frame; the prompt only describes the motion and the change
