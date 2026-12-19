---
videomd: 1
name: 22-i4hyq1osxtg
description: 'Made with (inferred): live action 100%'
source:
  file: 22_i4hYq1oSXTg.mp4
  sha256: 764c968f9feaac1c675742600b90913178e1cd433e7f67f9e2bafb1e8e950e2d
  duration: 66.833
  size: 1080x1920
  fps: 30.0
  aspect: '9:16'
shots: 10
lang: en
made_mix:
  live_action: 1.0
confidence: 0.695
readers:
- tools
open_questions: 5
generator:
  name: rea-video
  version: 0.1.0
---

# 22_i4hYq1oSXTg.mp4

**Verdict** (inferred): Mixed production: live action 100% (35% of the duration is live action or AI, to confirm: the platform transcode erased the noise evidence, needs a VLM pass or a human look at the frames); overlays: animated sticker / GIF, text labels, subtitles (composited in code / an editor); real material used: live footage (59.3s), live footage (own footage or a film / drama clip, confirm by looking) (7.5s); audio: voice + 30 sound effects; packaging: text labels ×132, stickers / GIFs ×1, 24 sound effects land on text / sticker pops
**Made with** (inferred, by duration): live action 100%
**Remake**: live action 10 shots → 2 scenes, 2 camera setups
**Real material to collect**: 10 shots (100% of the duration), list in `video/remake.md`

## Next steps

- No VLM ran: if you can see images, review first: `rea-video review <this dir>` → fill `review_answers.json` → `rea-video apply-review <this dir>`
- Remake: `rea-video remake <this dir>` does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again

## Open questions

- The VLM did not run (No VLM; live action / AI / 3D are told apart from pixel statistics only, so confidence is limited. An agent that can see images: run rea-vi…
- Shot #3 (36.9–39.1s): live action at only 48% confidence, runner-up ai_video
- Shot #5 (40.5–43.4s): live action at only 55% confidence, runner-up ai_video
- Shot #8 (48.4–50.8s): live action at only 54% confidence, runner-up ai_video
- No AI listened to the soundtrack: real voice versus TTS is inferred from the waveform; the effects were found on the separated effects track and their types are…

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 721 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 644 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 49 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 732 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 552 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 794 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 4169 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 677 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/shots/*.md | 533 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 71983 | Full raw data · for programs; a model rarely needs it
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
