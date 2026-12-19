---
videomd: 1
name: 14-vs1z-q-klt8
description: 'Made with (inferred): live action 95%, 3D render 5%'
source:
  file: 14_VS1Z_Q-Klt8.mp4
  sha256: 084b7cf770a79fd01bd01cace22185df41c7dc3221745740777876193eac50cf
  duration: 64.833
  size: 1080x1920
  fps: 30.0
  aspect: '9:16'
shots: 22
lang: en
made_mix:
  live_action: 0.9537
  cg_3d: 0.0463
confidence: 0.494
readers:
- tools
open_questions: 22
generator:
  name: rea-video
  version: 0.1.0
---

# 14_VS1Z_Q-Klt8.mp4

**Verdict** (inferred): Mixed production: live action 95% + 3D render 5% (93% of the duration is live action or AI, to confirm: the platform transcode erased the noise evidence, needs a VLM pass or a human look at the frames); overlays: styled text, text labels, subtitles (composited in code / an editor); real material used: live footage (own footage or a film / drama clip, confirm by looking) (55.1s), live footage (6.7s); audio: voice + music 139.7BPM (to confirm, leaning stock library music) + 24 sound effects; packaging: styled text ×4, text labels ×132, 17 sound effects land on text / sticker pops
**Made with** (inferred, by duration): live action 95%, 3D render 5%
**Remake**: 1 3D render shot → 1 generation unit, 1 Seedance 2.0 call; live action 21 shots → 6 scenes, 8 camera setups
**Real material to collect**: 21 shots (95% of the duration), list in `video/remake.md`

## Next steps

- No VLM ran: if you can see images, review first: `rea-video review <this dir>` → fill `review_answers.json` → `rea-video apply-review <this dir>`
- Remake: `rea-video remake <this dir>` does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation run `rea-video remake-plan` + `remake-run --dry-run` (paid: ask the user first)

## Open questions

- The VLM did not run (No VLM; live action / AI / 3D are told apart from pixel statistics only, so confidence is limited. An agent that can see images: run rea-vi…
- Shot #1 (0.0–0.9s): live action at only 47% confidence, runner-up ai_video
- Shot #2 (0.9–3.1s): live action at only 50% confidence, runner-up ai_video
- Shot #3 (3.1–3.4s): live action at only 43% confidence, runner-up ai_video
- Shot #4 (3.4–4.0s): live action at only 50% confidence, runner-up ai_video
- Shot #5 (4.0–7.4s): live action at only 53% confidence, runner-up ai_video
- Shot #6 (7.4–13.5s): live action at only 54% confidence, runner-up ai_video
- Shot #9 (19.0–22.6s): live action at only 54% confidence, runner-up ai_video
- 14 more, see the `flag` lines in `video/timeline.md`

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 1421 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 685 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 50 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 924 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 1071 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 747 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 4105 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 1575 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/shots/*.md | 559 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 105732 | Full raw data · for programs; a model rarely needs it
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
