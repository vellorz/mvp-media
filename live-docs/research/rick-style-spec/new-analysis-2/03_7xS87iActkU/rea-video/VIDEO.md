---
videomd: 1
name: 03-7xs87iactku
description: 'Made with (inferred): live action 92%, 3D render 8%'
source:
  file: 03_7xS87iActkU.mp4
  sha256: 179969684864a034cce7a8cce455a6a86a7b5b8116762d48dcbb7a9af84aef7c
  duration: 65.167
  size: 1080x1920
  fps: 30.0
  aspect: '9:16'
shots: 15
lang: en
made_mix:
  live_action: 0.9176
  cg_3d: 0.0824
confidence: 0.591
readers:
- tools
open_questions: 12
generator:
  name: rea-video
  version: 0.1.0
---

# 03_7xS87iActkU.mp4

**Verdict** (inferred): Mixed production: live action 92% + 3D render 8% (66% of the duration is live action or AI, to confirm: the platform transcode erased the noise evidence, needs a VLM pass or a human look at the frames); overlays: styled text, text labels, subtitles, title (composited in code / an editor); real material used: live footage (own footage or a film / drama clip, confirm by looking) (34.0s), live footage (25.8s); audio: voice + 22 sound effects; packaging: styled text ×5, text labels ×152, 17 sound effects land on text / sticker pops
**Made with** (inferred, by duration): live action 92%, 3D render 8%
**Remake**: 4 3D render shots → 2 generation units, 2 Seedance 2.0 calls; live action 11 shots → 4 scenes, 4 camera setups
**Real material to collect**: 11 shots (92% of the duration), list in `video/remake.md`

## Next steps

- No VLM ran: if you can see images, review first: `rea-video review <this dir>` → fill `review_answers.json` → `rea-video apply-review <this dir>`
- Remake: `rea-video remake <this dir>` does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation run `rea-video remake-plan` + `remake-run --dry-run` (paid: ask the user first)

## Open questions

- The VLM did not run (No VLM; live action / AI / 3D are told apart from pixel statistics only, so confidence is limited. An agent that can see images: run rea-vi…
- Shot #1 (0.0–3.7s): live action at only 60% confidence, runner-up ai_video
- Shot #2 (3.7–7.6s): live action at only 42% confidence, runner-up ai_video
- Shot #4 (8.5–9.2s): 3D render at only 57% confidence, runner-up code_render
- Shot #5 (9.2–11.7s): 3D render at only 35% confidence, runner-up live_action
- Shot #7 (28.4–31.2s): live action at only 38% confidence, runner-up cg_3d
- Shot #8 (31.2–44.0s): live action at only 59% confidence, runner-up ai_video
- Shot #10 (48.0–54.4s): live action at only 54% confidence, runner-up ai_video
- 4 more, see the `flag` lines in `video/timeline.md`

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 1009 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 614 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 49 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 660 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 749 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 729 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 4159 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 1600 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/shots/*.md | 537 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 93778 | Full raw data · for programs; a model rarely needs it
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
