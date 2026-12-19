---
videomd: 1
name: 10-gm9uknz6jfw
description: 'Made with (inferred): 3D render 83%, 2D animation 17%'
source:
  file: 10_GM9UKnZ6JFw.mp4
  sha256: 4b0a505ca7509eb74f3594fc85d615c1cb382f3baeed01d2d05343d911854145
  duration: 59.5
  size: 1080x1920
  fps: 30.0
  aspect: '9:16'
shots: 11
lang: en
made_mix:
  cg_3d: 0.8342
  anim_2d: 0.1658
confidence: 0.744
readers:
- tools
- agent
open_questions: 3
generator:
  name: rea-video
  version: 0.1.0
---

# 10_GM9UKnZ6JFw.mp4

**Verdict** (inferred): Mixed production: 3D render 83% + 2D animation 17%; overlays: styled text, text labels, subtitles, title (composited in code / an editor); audio: voice + music 152.0BPM (to confirm, leaning stock library music) + 27 sound effects; packaging: styled text ×4, text labels ×209, 22 sound effects land on text / sticker pops
**Narrative**: #01 grab attention → #02 add information → #03-04 set the scene → #05 show evidence → #06 turn → #07 deliver the conclusion → #08-10 set the mood → #11 deliver the conclusion
**Made with** (inferred, by duration): 3D render 83%, 2D animation 17%
**Remake**: 10 3D render shots + 1 2D animation shot → 4 generation units, 5 Seedance 2.0 calls

## Next steps

- Remake: `rea-video remake <this dir>` does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation run `rea-video remake-plan` + `remake-run --dry-run` (paid: ask the user first)

## Open questions

- Shot #2 (3.3–13.2s): 2D animation rests on a single image reader (the tools cannot measure this class): 2D animation is easily confused with code-driven motion …
- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separ…
- music source to confirm: most likely stock library music (60%); how to check is under “Sound”

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 1229 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 962 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 476 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 1021 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 578 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 685 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 4107 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 3193 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/shots/*.md | 792 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 106337 | Full raw data · for programs; a model rarely needs it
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
