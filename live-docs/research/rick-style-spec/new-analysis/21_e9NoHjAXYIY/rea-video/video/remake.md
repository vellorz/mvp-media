---
videomd: 1
part: remake
tokens: 4435
---

## Remake plan

### Step by step

This is a 3D / animation. Do the steps in this order; the detail for each is in the matching subsection below.

1. **Write the content**: write yours in the same 14 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (UI screenshot) needs the original files, listed under “What to prepare”; one reference image per character, the same one in every shot: Hero scammer, Green-shirt victim, Insurance agent, Cop, Quiet driver
3. **AI shots**: 19 shots (62 s) to make with a video model. Pick the model first: tell the agent which one and it plans the stretches, inputs and prompts for it (`rea-video plan <folder> --model <model>`)
4. **Voice**: the original is TTS voice-over; record it yourself or use TTS; 13 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
5. **Edit**: follow the order and lengths in the shot list; the original has 19 shots at 3.3s each; 9 transitions under “Edit”
6. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
7. **Sound effects**: 29; place similar ones from a library at the times under “Sound”
8. **Put it together and compare**: hand the shots you made to the agent; `rea-video remake` places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**16 3D render shots + 3 2D animation shots → 5 generation units, 5 Seedance 2.0 calls**

### Generation units

- Grouping: consecutive shots share a call where they fit, ≤15s per call; a long stretch is cut at a scene change first
- Inputs: the source stretch, subtitles erased, is the reference video; the model follows its shots, camera and pacing
- Audio: the model can generate action sound effects and ambience along with the picture; voice-over is better done as separate TTS and mixed in, so copy and timing stay editable
- Packaging: the subtitle, sticker, text label, counter on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

| Unit | Shots | Time | Length | Feed | Prompt |
|---|---|---|---|---|---|
| G1 | #1–#6 | 0.0–12.9s | 12.9s | reference video | draft |
| G2 | #7, #8 | 12.9–27.7s | 14.8s | reference video | draft |
| G3 | #9–#12 | 27.7–38.7s | 11.0s | reference video | draft |
| G4 | #13–#15 | 38.7–50.1s | 11.4s | reference video | draft |
| G5 | #16–#19 | 50.1–62.2s | 12.2s | reference video | draft |

**G1 · shots #1–#6 · 12.9s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 0.0–12.9s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #1 (key): smug (medium) · eyes narrowed, brows angled down, gritted teeth at f19 then wide toothy smirk f24-36 (expression in the first frame, see “Acting and emotion”)
- Acting #3: shock (medium) · round O-eyes, small open mouth (expression in the first frame, see “Acting and emotion”)
- Acting #4: pain (faked) (light) · not readable at this size (expression in the first frame, see “Acting and emotion”)
- Acting #5 (key): faked agony (strong) · eyes squeezed shut as >< , open shouting mouth, sweat drop (first frame + performance transfer, see “Acting and emotion”)
- Acting #6: smug (light) · sunglasses-style narrowed eyes, small smile (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (wide lit-to-shadow ramp), cool (daylight / cool-white LED), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Shot 1: Camera pushes in on the driver, rolls slightly, then sweeps out through the door frame to the outside.Acting (moderate, not exaggerated): eyes narrowed, brows angled down, gritted teeth at f19 then wide toothy smirk f24-36; gripping wheel, one leg stiff on the brake pedal
Shot 2: Camera sweeps over the bonnet and pulls back as the car slows.
Shot 3: Camera drifts along the red car as debris falls.Acting (moderate, not exaggerated): round O-eyes, small open mouth; frozen behind the wheel
Shot 4: Slow push towards the red car.Acting (very subtle, barely visible): not readable at this size; hand to neck, limping
Shot 5: Slow push in on both characters.Acting (openly expressed, features stay natural): eyes squeezed shut as >< , open shouting mouth, sweat drop; slumped on the road against the red car, one hand at neck
Shot 6: Slow push-in.Acting (very subtle, barely visible): sunglasses-style narrowed eyes, small smile; leaning against the car
```

**G2 · shots #7, #8 · 14.8s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 12.9–27.7s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #7 (key): gleeful (strong) · wide toothy grin, hands up beside the head (first frame + performance transfer, see “Acting and emotion”)
- Acting #8: scheming (light) · tiny faces, hero smirk (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (wide lit-to-shadow ramp), cool (daylight / cool-white LED), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Shot 1: Camera pushes in while dollar bills rain down.Acting (openly expressed, features stay natural): wide toothy grin, hands up beside the head; lying back on the gurney, arms raised
Shot 2: Camera tracks backwards ahead of the red car while neighbouring cars drift in and out.Acting (very subtle, barely visible): tiny faces, hero smirk; seated, not readable
```

**G3 · shots #9–#12 · 11.0s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 27.7–38.7s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #9: cocky (light) · sunglasses, flat smirk (expression in the first frame, see “Acting and emotion”)
- Acting #10: gleeful (medium) · sunglasses, wide grin (expression in the first frame, see “Acting and emotion”)
- Acting #11 (key): suspicious (medium) · half-lidded eyes, flat mouth then open to speak, one hand holding a phone to the ear (voice first, then drive, see “Acting and emotion”)
- Acting #12 (key): fake innocence (medium) · eyes shut in a smile ^^, then sunglasses with an open mouth (voice first, then drive, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (wide lit-to-shadow ramp), cool (daylight / cool-white LED), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Shot 1: Slow push-in.Acting (very subtle, barely visible): sunglasses, flat smirk; standing straight, one hand pointing to the side
Shot 2: Camera pans slowly right across the pile to the crash.Acting (moderate, not exaggerated): sunglasses, wide grin; waving arms
Shot 3: Camera slowly pushes in on the agent.Acting (moderate, not exaggerated): half-lidded eyes, flat mouth then open to speak, one hand holding a phone to the ear; seated, upright, phone to the ear
Shot 4: Slow push-in on the hero.Acting (moderate, not exaggerated): eyes shut in a smile ^^, then sunglasses with an open mouth; phone to ear, standing in the pool
```

**G4 · shots #13–#15 · 11.4s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 38.7–50.1s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #13: stern (medium) · angry V brows, flat mouth (expression in the first frame, see “Acting and emotion”)
- Acting #14: deadpan (light) · half-lidded flat eyes, flat mouth, sips coffee (expression in the first frame, see “Acting and emotion”)
- Acting #15: faked agony (medium) · squeezed eyes, open mouth (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (wide lit-to-shadow ramp), cool (daylight / cool-white LED), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Shot 1: Slow push and drift right to reveal the victim.Acting (moderate, not exaggerated): angry V brows, flat mouth; standing stiffly with a clipboard
Shot 2: Camera drifts forward along the car.Acting (very subtle, barely visible): half-lidded flat eyes, flat mouth, sips coffee; holding a paper cup, still
Shot 3: Slow push; wipers sweep.Acting (moderate, not exaggerated): squeezed eyes, open mouth; hand at neck, hunched
```

**G5 · shots #16–#19 · 12.2s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 50.1–62.2s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |
- Acting #16 (key): unimpressed (light) · half-lidded eyes, flat mouth (expression in the first frame, see “Acting and emotion”)
- Acting #17 (key): dread (strong) · wide round eyes, small wavy frown, sweat drop (first frame + performance transfer, see “Acting and emotion”)
- Acting #18: n/a (light) · n/a (expression in the first frame, see “Acting and emotion”)
- Acting #19 (key): smug (medium) · half-lidded eyes, one corner of the mouth pulled up from f1849 (expression in the first frame, see “Acting and emotion”)

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (wide lit-to-shadow ramp), cool (daylight / cool-white LED), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Shot 1: Camera slowly pushes toward the windscreen.Acting (very subtle, barely visible): half-lidded eyes, flat mouth; sits rigid hands on the wheel, slight lean
Shot 2: Static camera; a slow fade to the empty road.Acting (openly expressed, features stay natural): wide round eyes, small wavy frown, sweat drop; hands raised in claws at the sides
Shot 3: Static dashcam view; the car ahead slows to a stop.Acting (very subtle, barely visible): n/a; n/a
Shot 4: Slow push-in; smirk appears in the last second.Acting (moderate, not exaggerated): half-lidded eyes, one corner of the mouth pulled up from f1849; sits still, slight lean
```

### Real material in the picture (the original files are needed)

1 shots, 2.13s (3%) contain real material (screen recordings, screenshots, photos, embedded video); a model cannot stand in for them:

- **UI screenshot** (part of the frame x0% y16% w100% h84%): shots #4, 2.1s in all

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

**all 18 shots**

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #1 | Hero scammer (yellow shirt) | smug (medium) ★key | eyes narrowed, brows angled down, gritted teeth at f19 then wide toothy smirk f24-36 | gripping wheel, one leg stiff on the brake pedal; 0.0s gritted teeth; 0.8s wide toothy smirk | — | expression in the first frame |
| #3 | Other driver (brown hair) | shock (medium) | round O-eyes, small open mouth | frozen behind the wheel | — | expression in the first frame |
| #4 | Hero (tiny, far) | pain (faked) (light) | not readable at this size | hand to neck, limping | — | expression in the first frame |
| #5 | Hero (yellow) | faked agony (strong) ★key | eyes squeezed shut as >< , open shouting mouth, sweat drop | slumped on the road against the red car, one hand at neck; 0.0s eyes squeezed, mouth open | — | first frame + performance transfer |
| #6 | Hero | smug (light) | sunglasses-style narrowed eyes, small smile | leaning against the car | — | expression in the first frame |
| #7 | Hero | gleeful (strong) ★key | wide toothy grin, hands up beside the head | lying back on the gurney, arms raised; 0.0s smug; 2.5s gleeful grin in the cash storm | — | first frame + performance transfer |
| #8 | Hero in the red car and the vi | scheming (light) | tiny faces, hero smirk | seated, not readable | — | expression in the first frame |
| #9 | Hero | cocky (light) | sunglasses, flat smirk | standing straight, one hand pointing to the side | — | expression in the first frame |
| #10 | Hero | gleeful (medium) | sunglasses, wide grin | waving arms | — | expression in the first frame |
| #11 | Insurance agent (black hair, s | suspicious (medium) ★key | half-lidded eyes, flat mouth then open to speak, one hand holding a phone to the ear | seated, upright, phone to the ear; 0.0s flat mouth; 3.6s speaking, brow lifted | quoted line 'Sir, this is your fifth neck injury this year' read in a dry character voice by the nar | voice first, then drive |
| #12 | Hero | fake innocence (medium) ★key | eyes shut in a smile ^^, then sunglasses with an open mouth | phone to ear, standing in the pool; 0.0s open mouth (talking); 1.6s eyes-closed smile | quoted line read in a whiny 'weak' voice | voice first, then drive |
| #13 | Cop (ranger hat) | stern (medium) | angry V brows, flat mouth | standing stiffly with a clipboard; 0.0s stern; 3.0s hearing the victim | — | expression in the first frame |
| #14 | Quiet driver | deadpan (light) | half-lidded flat eyes, flat mouth, sips coffee | holding a paper cup, still; 0.0s deadpan; 2.2s sips coffee | — | expression in the first frame |
| #15 | Hero (tiny) | faked agony (medium) | squeezed eyes, open mouth | hand at neck, hunched | — | expression in the first frame |
| #16 | Quiet driver | unimpressed (light) ★key | half-lidded eyes, flat mouth | sits rigid hands on the wheel, slight lean; 0.0s deadpan; 3.0s smug side-eye | — | expression in the first frame |
| #17 | Hero | dread (strong) ★key | wide round eyes, small wavy frown, sweat drop | hands raised in claws at the sides; 0.0s wide ring eyes; 0.2s frown, sweat drop | — | first frame + performance transfer |
| #18 | Hero's car (off-screen) | n/a (light) | n/a | n/a | — | expression in the first frame |
| #19 | Quiet driver | smug (medium) ★key | half-lidded eyes, one corner of the mouth pulled up from f1849 | sits still, slight lean; 0.0s deadpan; 1.5s smirk | — | expression in the first frame |

- **expression in the first frame**: Get the expression right in the first frame; the prompt only describes the motion and the change
- **first frame + performance transfer**: The emotion is the point of the shot: get the expression right in the first frame; if that is not enough, act it once on camera and transfer the performance to the character (Runway Act-Two, Kling Motion Control, Wan Animate)
- **voice first, then drive**: Speaking: make the voice with its delivery first (TTS with tone tags only where the emotion turns, or a real recording), then drive mouth and face from that audio (Kling Avatar, OmniHuman); with a video model that makes sound itself, put the line and its delivery in the prompt together
