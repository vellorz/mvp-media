---
videomd: 1
part: remake
tokens: 4780
---

## Remake plan

### Step by step

This is a 3D / animation. Do the steps in this order; the detail for each is in the matching subsection below.

1. **Write the content**: write yours in the same 12 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (live footage) needs the original files, listed under “What to prepare”; one reference image per character, the same one in every shot: the planter, the tow-truck guy / mechanic, the worker, the official, the sheriff, the power-walker
3. **AI shots**: 16 shots (48 s) to make with a video model. Pick the model first: tell the agent which one and it plans the stretches, inputs and prompts for it (`rea-video plan <folder> --model <model>`)
4. **Live shots**: 3 shots to film yourself; camera and light under “Shoot” below
5. **Voice**: the original is TTS voice-over; record it yourself or use TTS; 12 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
6. **Edit**: follow the order and lengths in the shot list; the original has 19 shots at 3.1s each; 2 transitions under “Edit”
7. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
8. **Sound effects**: 31; place similar ones from a library at the times under “Sound”
9. **Put it together and compare**: hand the shots you made to the agent; `rea-video remake` places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**16 3D render shots → 5 generation units, 5 Seedance 2.0 calls; live action 3 shots → 1 scene, 3 camera setups**

### Generation units

- Grouping: consecutive shots share a call where they fit, ≤15s per call; a long stretch is cut at a scene change first
- Inputs: the source stretch, subtitles erased, is the reference video; the model follows its shots, camera and pacing
- Audio: the model can generate action sound effects and ambience along with the picture; voice-over is better done as separate TTS and mixed in, so copy and timing stay editable
- Packaging: the subtitle, text label, styled text on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

| Unit | Shots | Time | Length | Feed | Prompt |
|---|---|---|---|---|---|
| G1 | #1, #2 | 0.0–12.1s | 12.1s | reference video | draft |
| G2 | #5–#7 | 21.9–27.2s | 5.2s | reference video | draft |
| G3 | #9–#13 | 28.7–43.5s | 14.9s | reference video | draft |
| G4 | #14–#17 | 43.5–54.6s | 11.1s | reference video | draft |
| G5 | #18, #19 | 54.6–59.4s | 4.8s | reference video | draft |

**G1 · shots #1, #2 · 12.1s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 0.0–12.1s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #1 (key): smug (medium) · half-lid smirk, then ^^ grin, then wide O-eyes looking up, wince, flat deadpan half-lid (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; outdoor soft light (overcast / open shade), soft light (almost no lit / shadow edge), warm (about 3000–4000K), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Shot 1: Medium-wide ground-level shot; the character plants a sapling, a full tree drops from above beside him and knocks him onto his back; camera pulls out and tilts up, a white SUV drives in and swerves into the trunk; camera pushes to ground level, then cranes up to a high aerial of a dead-straight road with one tree beside it, holds, and descends back to road level.Acting (moderate, not exaggerated): half-lid smirk; at 0.6s eyes go wide and look up as a tree lands; at 3.2s squeezes eyes shut; ends with flat half-lid stare
Shot 2: Camera pulls back and tilts down from the sign to a side view of the trunk; a blue van drives in from the right and hits the tree; a tyre rolls to the sign and falls flat; camera pushes back in and up as the flip digit turns to zero, then holds.
```

**G2 · shots #5–#7 · 5.2s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 21.9–27.2s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #5: annoyed (light) · eyes closed asleep, mustache droops, then flat half-lid stare (expression in the first frame, see “Acting and emotion”)
- Acting #7: tense (medium) · sheriff: fixed wide O-eyes behind round rings, mustache twitch; walker: neutral dot eyes (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; outdoor soft light (overcast / open shade), soft light (almost no lit / shadow edge), warm (about 3000–4000K), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Shot 1: Slow low-angle drift; letter Zs float up from the sleeping sheriff and fade; he lifts his head and opens his eyes half way.Acting (very subtle, barely visible): eyes closed with floating Zs; at 0.4s lifts head and stares with half-closed eyes
Shot 2: Low camera follows behind the SUV but slower than it, so the car pulls away down the centre line toward the smoke on the horizon.
Shot 3: Camera trucks left at walking pace with the car and walker; the speed sign lights 15; camera eases in to a close-up of the sheriff through the driver window, holding the wheel with wide eyes.Acting (moderate, not exaggerated): wide fixed eyes, both hands on the wheel, small mustache twitch
```

**G3 · shots #9–#13 · 14.9s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 28.7–43.5s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #9 (key): angry (strong) · V brows, gritted teeth under the mustache, eyes turn glowing red, upper face darkens (first frame + performance transfer, see “Acting and emotion”)
- Acting #10 (key): deadpan (medium) · tow guy: back of head looking up, turns to camera with small o mouth, then flat half-lid stare held through the fall (expression in the first frame, see “Acting and emotion”)
- Acting #11: pleased (medium) · smug side-glance smirk, closed-eye smile, toothy grin, cocky brows, ^^ content smile (expression in the first frame, see “Acting and emotion”)
- Acting #12: calm (light) · stern half-lid, unchanged (expression in the first frame, see “Acting and emotion”)
- Acting #13: surprised (medium) · dazed half-lid with stars circling the hat, then wide round O-eyes with raised brows (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; outdoor soft light (overcast / open shade), soft light (almost no lit / shadow edge), warm (about 3000–4000K), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Shot 1: Camera pushes in and cranes up low as the sheriff climbs out of the car and plants his feet; the asphalt cracks into shards, his eyes glow, the sky darkens; camera pulls back and orbits right with a slight roll; an axe spins in and lands in his raised hand with a lightning flash.Acting (openly expressed, features stay natural): brows angled down, teeth clenched; at 0.8s eyes glow red; trembling wide stance; at 2.2s raises an axe as lightning strikes
Shot 2: Camera trucks right as the sheriff swings an axe into the trunk; the tree shoots straight up and the camera tilts up and pulls back to follow it into a ring of white cloud that opens a bright blue hole with radial light rays; camera descends and cranes down to a seated man in a lawn chair who turns, stares, and tips over backwards.Acting (moderate, not exaggerated): axe swing with a white arc; tree flies up into a hole in the clouds; seated man turns with a small o mouth, then stares half-lidded and tips over backwards in his chair
Shot 3: Slow push-in; the mechanic works on the car, a small jump, the car is suddenly repaired and a lightbar drops onto the roof; he smiles with eyes closed.Acting (moderate, not exaggerated): rapid face changes from smirk to grin; leans over the hood; ends with closed-eye smile next to the repaired car
Shot 4: Camera tracks beside the car, then cranes up and pulls back into a high aerial following the car along a straight road; far ahead a small red sign and a stump appear.Acting (very subtle, barely visible): stern half-closed eyes, head bobbing slightly with the car
Shot 5: Locked wide; a patrol SUV enters from the right, hits the stump, flips up onto its nose and balances, then falls back; camera trucks right and pushes into the sheriff in the window, then rushes into his eye until the dark pupil fills the frame.Acting (moderate, not exaggerated): dazed with stars circling the hat; at 2.8s eyes snap wide open
```

**G4 · shots #14–#17 · 11.1s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 43.5–54.6s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #17 (key): hypnotised (strong) · stern squint, small dot eyes, then large O-rings with the arrow pattern inside, blush ovals; lids droop and rise once (first frame + performance transfer, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; outdoor soft light (overcast / open shade), soft light (almost no lit / shadow edge), warm (about 3000–4000K), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Shot 1: Constant slow forward travel at night in rain; a green overhead sign grows toward the top of frame and its two words light up one after the other; wipers sweep once.
Shot 2: Camera rises and settles behind the car as it drives toward the distant tree; a beam of light rotates from the tree and sweeps across the camera with a flare.
Shot 3: Constant forward travel; the neon arrow sign ignites and glows brighter as the car approaches; one wiper sweep.
Shot 4: Slow push-in through the windshield; a wiper crosses; the push speeds up; the sheriff's eyes become large rings with an arrow pattern inside; the surroundings darken until only his face is lit; his lids droop once and open.Acting (openly expressed, features stay natural): stern squint; at 1.2s eyes become large rings with an arrow pattern inside; at 2.3s lids droop slowly and rise
```

**G5 · shots #18, #19 · 4.8s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 54.6–59.4s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; outdoor soft light (overcast / open shade), soft light (almost no lit / shadow edge), warm (about 3000–4000K), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Shot 1: Forward drift; the hands rotate the wheel and the view yaws toward the glowing sign; a wiper blade sweeps across the glass and behind it the tree is replaced by a stump with an unlit tilted sign; the camera rushes toward it.
Shot 2: Locked camera; the SUV drives in from the right into the stump, the rear lifts and bounces, a hubcap pops off and rolls left, the headlight beam points up at the sign, steam rises, and the frame holds.
```

### Shooting scenes

Shoot every shot of one scene before moving to the next; within a scene, shoot the wider sizes first and the close-ups last so the lighting is set only once. Leave about 1s of handle at both ends of every take.

**S1**: shots #3, #4, #8 (11.33s on screen); straight rural two-lane road with a lone roadside oak, fence and wheat fields, bright stylised CG, painted bark, two-tone leaf masses
- Lighting: sun key ramped down, bulbs as key at dusk
- Setup close-up · moving camera (gimbal / handheld pan) · pan / track: shots #4, 4.67s on screen, shoot about 6.7s
- Setup wide · handheld · push-in: shots #3, 5.17s on screen, shoot about 7.2s
- Setup wide · moving camera (gimbal / handheld pan) · push-in: shots #8, 1.5s on screen, shoot about 3.5s

### Real material in the picture (the original files are needed)

3 shots, 11.33s (19%) contain real material (screen recordings, screenshots, photos, embedded video); a model cannot stand in for them:

- **live footage** (whole frame): shots #3, #4, #8, 11.3s in all

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #1 | A (planter) | smug (medium) ★key | half-lid smirk, then ^^ grin, then wide O-eyes looking up, wince, flat deadpan half-lid | bends to plant, knocked back to sitting, stands up hands on hips; 0.0s smirk holding sapling; 0.6s 5 face swaps in 5 frames as the tree lands, O-eyes; 3.2s wince then angry brows as car hits; 3.7s deadpan half-lid | — | expression in the first frame |
| #3 | C (worker) and D (hi-vis offic | proud (medium) | official: sceptical half-lid, then ^^ closed-eye grin, then round O-eyes; worker: deadpan, frown, ^^ grin | official spreads arms in presenting pose, recoils at the crash; worker hammers on the ladder; 1.8s official arms out, ^^ grin; 4.1s official O-eyes as cars crash | — | actor plays it |
| #4 | B (tow-truck guy) | smug (strong) ★key | smug half-lid smile, squint grin, ^^, round eyes with o mouth, sunglasses wide toothy grin | climbs out, hops down, hands on hips, pops into seated pose, tosses money; 0.0s smug in cab; 2.7s hands on hips; 2.8s seated in chair; 3.6s sunglasses toothy grin with money | — | actor plays it |
| #5 | E (sheriff) | annoyed (light) | eyes closed asleep, mustache droops, then flat half-lid stare | head lifts; 0.4s wakes, half-lid | — | expression in the first frame |
| #7 | E (sheriff), F (power-walker) | tense (medium) | sheriff: fixed wide O-eyes behind round rings, mustache twitch; walker: neutral dot eyes | both hands on wheel; walker strides; 2.1s mustache twitch in close-up | — | expression in the first frame |
| #9 | E (sheriff) | angry (strong) ★key | V brows, gritted teeth under the mustache, eyes turn glowing red, upper face darkens | climbs down, square wide stance, legs tremble, right arm raised gripping the axe; 0.2s angry brows; 0.8s red glowing eyes; 2.2s axe lands in raised hand with lightning | — | first frame + performance transfer |
| #10 | E (sheriff), B (tow-truck guy) | deadpan (medium) ★key | tow guy: back of head looking up, turns to camera with small o mouth, then flat half-lid stare held through the fall | sheriff wind-up, overhead swing, lunge; tow guy reclined in chair, tips over backwards rigidly; 0.4s axe swing; 3.2s tow guy turns, o mouth; 3.6s deadpan half-lid; 3.6s chair tips back and lands | — | expression in the first frame |
| #11 | B (tow-truck guy as mechanic) | pleased (medium) | smug side-glance smirk, closed-eye smile, toothy grin, cocky brows, ^^ content smile | arm up on the roof, leans over the hood, upright with lightbar; 0.0s smirk; 1.1s leans over hood; 1.4s ^^ content | — | expression in the first frame |
| #12 | E (sheriff) | calm (light) | stern half-lid, unchanged | idle head bob with the car | — | expression in the first frame |
| #13 | E (sheriff) | surprised (medium) | dazed half-lid with stars circling the hat, then wide round O-eyes with raised brows | seated in car; 2.5s stars circling hat; 2.8s O-eyes | — | expression in the first frame |
| #17 | E (sheriff) | hypnotised (strong) ★key | stern squint, small dot eyes, then large O-rings with the arrow pattern inside, blush ovals; lids droop and rise once | still, upright; 1.2s O-rings with arrow pattern; 2.3s lids droop; 2.5s lids open | — | first frame + performance transfer |

- **expression in the first frame**: Get the expression right in the first frame; the prompt only describes the motion and the change
- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once
- **first frame + performance transfer**: The emotion is the point of the shot: get the expression right in the first frame; if that is not enough, act it once on camera and transfer the performance to the character (Runway Act-Two, Kling Motion Control, Wan Animate)
