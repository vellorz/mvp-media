---
videomd: 1
name: 21-e9nohjaxyiy
description: 'Made with (inferred): 3D render 90%, 2D animation 10%'
source:
  file: 21_e9NoHjAXYIY.mp4
  sha256: 046ea1e7d35bbe35b4b5b51ada80eb5b58979ed854a8d3afa83135221fd81567
  duration: 62.233
  size: 1080x1920
  fps: 30.0
  aspect: '9:16'
shots: 19
lang: en
made_mix:
  cg_3d: 0.902
  anim_2d: 0.098
confidence: 0.748
readers:
- tools
- agent
open_questions: 5
generator:
  name: rea-video
  version: 0.1.0
---

# 21_e9NoHjAXYIY.mp4

**Verdict** (inferred): Mixed production: 3D render 90% + 2D animation 10%; overlays: text labels, static sticker, subtitles, title (composited in code / an editor); real material used: UI screenshot (2.1s); audio: voice + 29 sound effects; packaging: 56 subtitle lines, text labels ×91, stickers / GIFs ×1, 20 sound effects land on text / sticker pops
**Narrative**: #01-03 grab attention → #04 set the scene → #05-06 add information → #07 show evidence → #08 add information → #09-10 show evidence → #11-12 turn → #13 set the scene → #14 turn → #15 show evidence → #16 turn → #17 deliver the conclusion → #18 show evidence → #19 deliver the conclusion
**Made with** (inferred, by duration): 3D render 90%, 2D animation 10%
**Remake**: 16 3D render shots + 3 2D animation shots → 5 generation units, 5 Seedance 2.0 calls
**Real material to collect**: 1 shots (3% of the duration), list in `video/remake.md`

## Next steps

- Remake: `rea-video remake <this dir>` does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation run `rea-video remake-plan` + `remake-run --dry-run` (paid: ask the user first)

## Open questions

- Shot #4 (4.8–7.0s): 3D render at only 55% confidence, runner-up anim_2d
- Shot #5 (7.0–10.3s): 2D animation rests on a single image reader (the tools cannot measure this class): 2D animation is easily confused with code-driven motion …
- Shot #9 (27.7–29.5s): 2D animation rests on a single image reader (the tools cannot measure this class): 2D animation is easily confused with code-driven motion…
- Shot #17 (55.2–56.3s): 2D animation rests on a single image reader (the tools cannot measure this class): 2D animation is easily confused with code-driven motio…
- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separ…

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 2046 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 1312 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 433 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 645 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 971 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 883 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 4321 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 4447 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/shots/*.md | 729 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 133778 | Full raw data · for programs; a model rarely needs it
shots/ | - | contact sheet, first and last frame of each shot · checking by eye
storyboard.jpg | - | storyboard of the whole video · the whole video at a glance
stems/ | - | voice, music and effects stems · listening, remaking the sound
sfx/ | - | a clip of each sound effect · finding matching effects
packaging/ | - | subtitle files, packaging timeline, sticker frames · remaking subtitles and packaging
audio.png | - | waveform and beat chart · seeing the rhythm
```

## How to read

- One shot per line: `#<n> start-end (s) | key value | …`. A key ending in `~` is the tools' inference; keys without it are visible on screen or measured directly.
- `story` job in the story and the point · `seen` what is on screen · `act` acting (emotion, strength, face) · `camera` camera move · `overlay` overlays · `made~` how it was made (inferred) · `material~` where the material came from (inferred) · `remake` remake route · `flag` needs a second look
- Full detail for a shot is in `video/shots/<n>.md` (e.g. `video/shots/07.md`).
- What is “seen” can be checked against the frames; what is “inferred” is the tools' and image readers' judgement, with the basis in each shot file. When they disagree, trust the frames.
