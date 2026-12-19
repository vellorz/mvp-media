---
videomd: 1
part: remake
tokens: 4379
---

## Remake plan

### Step by step

This is a tabletop / unboxing / product. Do the steps in this order; the detail for each is in the matching subsection below. 25% of the time is a 3D / animation; its steps are included.

1. **Write the content**: write yours in the same 14 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (live footage) needs the original files, listed under “What to prepare”; one reference image per character, the same one in every shot: the salter, the buddy, the rich guy, the expert, the assay clerk
3. **AI shots**: 8 shots (15 s) to make with a video model. Pick the model first: tell the agent which one and it plans the stretches, inputs and prompts for it (`rea-video plan <folder> --model <model>`)
4. **Shoot**: 4 scenes, shoot each scene in one go; phone held vertical, mostly medium close-up; light: soft frontal light (flat light) — a large source from the camera side, almost no shadow on the subject: facing a window, a ring light, or a big softbox behind the camera, one large soft light straight above the desk / behind the camera (or two, symmetrical at 45°); grade: vivid, high saturation (setups under “Shoot”)
5. **Voice**: the original is human recording; record it yourself or use TTS; 15 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
6. **Edit**: follow the order and lengths in the shot list; the original has 25 shots at 2.4s each; 3 transitions under “Edit”
7. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
8. **Sound effects**: 29; place similar ones from a library at the times under “Sound”
9. **Put it together and compare**: hand the shots you made to the agent; `rea-video remake` places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**8 3D render shots → 5 generation units, 5 Seedance 2.0 calls; live action 17 shots → 4 scenes, 6 camera setups**

### Generation units

- Grouping: consecutive shots share a call where they fit, ≤15s per call; a long stretch is cut at a scene change first
- Inputs: the source stretch, subtitles erased, is the reference video; the model follows its shots, camera and pacing
- Audio: the model can generate action sound effects and ambience along with the picture; the voice was recorded by a person: record it separately and mix it in rather than having the video model speak, so copy and timing stay editable
- Packaging: the subtitle, text label, counter, styled text on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

| Unit | Shots | Time | Length | Feed | Prompt |
|---|---|---|---|---|---|
| G1 | #1, #2 | 0.0–2.0s | 2.0s | reference video | draft |
| G2 | #5 | 9.2–10.7s | 1.5s | reference video | draft |
| G3 | #9 | 21.5–24.5s | 3.1s | reference video | draft |
| G4 | #20, #21 | 46.2–53.1s | 6.9s | reference video | draft |
| G5 | #23, #24 | 53.8–55.7s | 1.9s | reference video | draft |

**G1 · shots #1, #2 · 2.0s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 0.0–2.0s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #1 (key): smug (light) · half-lidded eyes, flat brow, one corner of mouth up; head turns slightly toward camera (expression in the first frame, see “Acting and emotion”)
- Acting #2 (key): deadpan then wink (light) · one eye closes at the shot (wink), brows flat (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (wide lit-to-shadow ramp), neutral (about 5000K), background slightly soft. No subtitles, captions or watermarks in the picture.
Shot 1: Vertical medium shot: the salter (brown wide-brim hat with headlamp, red plaid shirt, suspenders) stands centred on mine rails under a ceiling spotlight cone holding a double-barrel shotgun; camera pushes in from full figure to head and gun (frame 1-26) in a continuous move.Acting (very subtle, barely visible): half-lidded eyes, flat brow, one corner of mouth up; head turns slightly toward camera; holds shotgun diagonally across the body; slight lean
Shot 2: Macro camera drops to the gun: nugget sits in the barrel mouth, then the view returns to the salter aiming at camera under the spotlight and the muzzle flares white-gold at frame 59-60. NOTE: rea-video split this from shot 1 at 0.867 s; every-frame check shows one continuous take (frames 1-60, no jo. Acting (very subtle, barely visible): one eye closes at the shot (wink), brows flat; squares up to camera, raises barrels
```

**G2 · shots #5 · 1.5s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 9.2–10.7s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #5: smug (light) · smile, wink at f315 (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (wide lit-to-shadow ramp), neutral (about 5000K), background slightly soft. No subtitles, captions or watermarks in the picture.
Wide tunnel, the salter small in the centre on rails with shotgun, hanging lantern, camera pushes in from wide to medium; he winks at 'salting'.Acting (very subtle, barely visible): smile, wink at f315; shotgun on the rails, shoulder shrug
```

**G3 · shots #9 · 3.1s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 21.5–24.5s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #9 (key): pain then wince (medium) · eyes squeezed, tongue out, then startled (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (wide lit-to-shadow ramp), neutral (about 5000K), background slightly soft. No subtitles, captions or watermarks in the picture.
Mine mouth 'SURE THING MINE EST. 1899' with rails as leading lines; rich man steps in and bangs his head on a beam (hat knocks off at f545-560), then miners and the expert (bowler hat, glasses) line up; push-in on the expert.Acting (moderate, not exaggerated): eyes squeezed, tongue out, then startled; hand to head, stumbles
```

**G4 · shots #20, #21 · 6.9s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 46.2–53.1s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #20 (key): smug (medium) · closed arc eyes, curled mustache, smile (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (wide lit-to-shadow ramp), neutral (about 5000K), background slightly soft. No subtitles, captions or watermarks in the picture.
Shot 1: Rich man alone, centred in front of a plank wall; he opens his coat to show dynamite sticks lined in the red lining, pulls one out and holds it near his head (f1420-1440); slow push-in to an extreme close-up (head 34% to 54% W).Acting (moderate, not exaggerated): closed arc eyes, curled mustache, smile; opens coat, raises dynamite
Shot 2: Macro of the dynamite stick next to a timber post, match flame and sparks (f1537-1555), fast camera swing (3.1 px/f); at f1556 the wipe behind the foreground pole starts the next picture (rea shot continues into rich man tossing). SPLIT: contains the f1556 join.
```

**G5 · shots #23, #24 · 1.9s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 53.8–55.7s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #23 (key): panicked (strong) · wink then wide pupils, jaw drops (first frame + performance transfer, see “Acting and emotion”)
- Acting #24: shocked (strong) · round eyes, small mouth (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (wide lit-to-shadow ramp), neutral (about 5000K), background slightly soft. No subtitles, captions or watermarks in the picture.
Shot 1: Rich man in a framed tunnel entrance winks, eyes widen, crash push-in (head 2x in 4 f), hard cut to an empty tunnel (f1641-1642 insert), cut to the mine exterior at f1643. SPLIT: contains the f1641 and f1643 joins.Acting (openly expressed, features stay natural): wink then wide pupils, jaw drops; raises hand to hat, leans back
Shot 2: Mine exterior, tiny rich man at the doorway; explosion flare f1651-1657 blows him out; he lands in rubble, dust cloud rolls over frame.Acting (openly expressed, features stay natural): round eyes, small mouth; flung out, lands on side
```

### Shooting scenes

Shoot every shot of one scene before moving to the next; within a scene, shoot the wider sizes first and the close-ups last so the lighting is set only once. Leave about 1s of handle at both ends of every take.

**S1**: shots #3, #4, #10–#18, #22 (28.63s on screen); inside the mine, spotlit tunnel, warm orange rock, rails, lanterns
- Lighting: coloured ambient light (RGB lights / neon), key light frontal, warm (about 3000–4000K)
- Setup medium shot · moving camera (gimbal / handheld pan) · push-in: shots #13, #17, 9.97s on screen, shoot about 14.0s
- Setup medium close-up · moving camera (gimbal / handheld pan) · pull-out/push-in/static: shots #3, #4, #10–#12, #14–#16, #18, #22, 18.66s on screen, shoot about 38.7s

**S2**: shots #6, #8, #19 (8.77s on screen); mine exterior and town, blue sky, red cliffs, pines, 'SURE THING MINE'
- Lighting: backlit / background brighter than subject, key light frontal, warm (about 3000–4000K)
- Setup medium shot · moving camera (gimbal / handheld pan) · push-in: shots #19, 0.9s on screen, shoot about 2.9s
- Setup medium close-up · moving camera (gimbal / handheld pan) · pull-out/push-in: shots #6, #8, 7.87s on screen, shoot about 11.9s

**S3**: shots #7 (2.9s on screen); assay office, wood counter, tin ceiling
- Lighting: coloured ambient light (RGB lights / neon), key light frontal, warm (about 3000–4000K)
- Setup medium close-up · moving camera (gimbal / handheld pan) · push-in: shots #7, 2.9s on screen, shoot about 4.9s

**S4**: shots #25 (5.37s on screen); gold vein tunnel, gold-lit cave, ruler on floor, chalk 10 FT
- Lighting: coloured ambient light (RGB lights / neon), key light frontal, warm (about 3000–4000K)
- Setup medium shot · moving camera (gimbal / handheld pan) · push-in: shots #25, 5.37s on screen, shoot about 7.4s

### Real material in the picture (the original files are needed)

17 shots, 45.67s (75%) contain real material (screen recordings, screenshots, photos, embedded video); a model cannot stand in for them:

- **live footage** (whole frame): shots #3, #4, #6–#8, #10–#19, #22, #25, 45.7s in all

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

**all 20 shots**

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #1 | salter | smug (light) ★key | half-lidded eyes, flat brow, one corner of mouth up; head turns slightly toward camera | holds shotgun diagonally across the body; slight lean | — | expression in the first frame |
| #2 | salter | deadpan then wink (light) ★key | one eye closes at the shot (wink), brows flat | squares up to camera, raises barrels | — | expression in the first frame |
| #3 | buddy | deadpan, chewing (light) | half-lidded eyes, flat mouth, chews sandwich | sits on a log, sandwich in both hands | — | actor plays it |
| #4 | buddy | puzzled (medium) ★key | brows up, eyes round then half-lid, mouth shapes open/teeth | leans toward camera, holds sandwich up | Quoted question: fast, rising, brief | actor plays it |
| #5 | salter | smug (light) | smile, wink at f315 | shotgun on the rails, shoulder shrug | — | expression in the first frame |
| #6 | salter and buddy | hopeful then alarmed (medium) | eyes wide O, then grin; newspaper held up | hold newspaper, lean in | — | actor plays it |
| #7 | salter | sly (light) | half-lid eyes, mouth line, mustache-like drawn creases | points at counter | — | actor plays it |
| #8 | rich man | cheerful (medium) | closed arc eyes, wide smile, curled mustache | arms out, hops out of car | — | actor plays it |
| #9 | rich man | pain then wince (medium) ★key | eyes squeezed, tongue out, then startled | hand to head, stumbles | — | expression in the first frame |
| #10 | expert | deadpan (light) | narrowed eyes behind glasses, flat mouth | swings pick overhead | — | actor plays it |
| #11 | expert | focused (light) | glasses, narrowed eyes | holds pan with both hands, flick | — | actor plays it |
| #13 | expert | triumphant (medium) | glasses, eyebrow raised | raises magnifier, pushes face to lens | — | actor plays it |
| #16 | expert | accusing (medium) ★key | open mouth teeth, brows low, glasses | points at the wall hole, hand up | Accusation, clipped, falling end | actor plays it |
| #17 | rich man, buddy | amused then sheepish (medium) ★key | rich man: closed arc eyes, open laugh; buddy: teeth-grid grimace, smile | hands on hips; heads nod | Mocking laugh; deadpan 'completely insane' | actor plays it |
| #18 | rich man, miners | smug / greedy (medium) | closed arc eyes smile; wide eyes | hands over cash; miners grab | — | actor plays it |
| #19 | buddy and partner | gleeful (strong) | wide round eyes, toothy grin | run, arms swinging, cash on head | — | actor plays it |
| #20 | rich man | smug (medium) ★key | closed arc eyes, curled mustache, smile | opens coat, raises dynamite | — | expression in the first frame |
| #23 | rich man | panicked (strong) ★key | wink then wide pupils, jaw drops | raises hand to hat, leans back | — | first frame + performance transfer |
| #24 | rich man | shocked (strong) | round eyes, small mouth | flung out, lands on side | — | expression in the first frame |
| #25 | rich man | proud (medium) ★key | dazed O eyes, tongue out, then closed arc eyes with smile | hand on lapel, hand on hip, lean | — | actor plays it |

- **expression in the first frame**: Get the expression right in the first frame; the prompt only describes the motion and the change
- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once
- **first frame + performance transfer**: The emotion is the point of the shot: get the expression right in the first frame; if that is not enough, act it once on camera and transfer the performance to the character (Runway Act-Two, Kling Motion Control, Wan Animate)
