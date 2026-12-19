---
videomd: 1
name: 04-mz72mupgngy
description: 'Made with (inferred): live action 78%, 3D render 22%'
source:
  file: 04_Mz72MuPgnGY.mp4
  sha256: 09a71c49ef5ba2d72585e6c0e476f798f574604cff8c55b32ab664a58135adad
  duration: 64.566
  size: 1080x1920
  fps: 30.0
  aspect: '9:16'
shots: 10
lang: en
made_mix:
  live_action: 0.7816
  cg_3d: 0.2184
confidence: 0.455
readers:
- tools
open_questions: 11
generator:
  name: rea-video
  version: 0.1.0
---

# 04_Mz72MuPgnGY.mp4

**Verdict** (inferred): Mixed production: live action 78% + 3D render 22% (78% of the duration is live action or AI, to confirm: the platform transcode erased the noise evidence, needs a VLM pass or a human look at the frames); overlays: styled text, text labels, static graphics, subtitles (composited in code / an editor); real material used: live footage (own footage or a film / drama clip, confirm by looking) (50.5s); audio: voice + 14 sound effects; packaging: styled text ×2, text labels ×138, 11 sound effects land on text / sticker pops
**Made with** (inferred, by duration): live action 78%, 3D render 22%
**Remake**: 4 3D render shots → 2 generation units, 2 Seedance 2.0 calls; live action 6 shots → 2 scenes, 3 camera setups
**Real material to collect**: 6 shots (78% of the duration), list in `video/remake.md`

## Next steps

- No VLM ran: if you can see images, review first: `rea-video review <this dir>` → fill `review_answers.json` → `rea-video apply-review <this dir>`
- Remake: `rea-video remake <this dir>` does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation run `rea-video remake-plan` + `remake-run --dry-run` (paid: ask the user first)

## Open questions

- The VLM did not run (No VLM; live action / AI / 3D are told apart from pixel statistics only, so confidence is limited. An agent that can see images: run rea-vi…
- Shot #1 (0.0–25.6s): live action at only 48% confidence, runner-up ai_video
- Shot #2 (25.6–26.7s): live action at only 52% confidence, runner-up ai_video
- Shot #3 (26.7–27.6s): 3D render at only 41% confidence, runner-up code_render
- Shot #4 (27.6–36.5s): live action at only 48% confidence, runner-up ai_video
- Shot #5 (36.5–39.4s): live action at only 37% confidence, runner-up cg_3d
- Shot #6 (39.4–40.7s): 3D render at only 39% confidence, runner-up code_render
- Shot #7 (40.7–49.9s): 3D render at only 35% confidence, runner-up live_action
- 3 more, see the `flag` lines in `video/timeline.md`

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 732 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 692 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 49 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 526 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 522 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 795 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 4171 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 1465 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/shots/*.md | 537 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 73202 | Full raw data · for programs; a model rarely needs it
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
