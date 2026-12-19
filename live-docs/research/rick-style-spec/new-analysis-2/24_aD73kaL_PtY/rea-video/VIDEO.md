---
videomd: 1
name: 24-ad73kal-pty
description: 'Made with (inferred): live action 60%, 3D render 40%'
source:
  file: 24_aD73kaL_PtY.mp4
  sha256: 0afb3df9167c80115650144bcfd1a3e8323f18be3cc6134a07798df7b37a3cbf
  duration: 59.433
  size: 1080x1920
  fps: 30.0
  aspect: '9:16'
shots: 19
lang: en
made_mix:
  live_action: 0.6029
  cg_3d: 0.3971
confidence: 0.543
readers:
- tools
open_questions: 16
generator:
  name: rea-video
  version: 0.1.0
---

# 24_aD73kaL_PtY.mp4

**Verdict** (inferred): Mixed production: live action 60% + 3D render 40% (41% of the duration is live action or AI, to confirm: the platform transcode erased the noise evidence, needs a VLM pass or a human look at the frames); overlays: animated sticker / GIF, styled text, text labels, static graphics, subtitles, title (composited in code / an editor); real material used: live footage (own footage or a film / drama clip, confirm by looking) (24.5s), live footage (11.3s); audio: voice + 31 sound effects; packaging: styled text ×7, text labels ×172, stickers / GIFs ×2, 27 sound effects land on text / sticker pops
**Made with** (inferred, by duration): live action 60%, 3D render 40%
**Remake**: 10 3D render shots → 4 generation units, 4 Seedance 2.0 calls; live action 9 shots → 2 scenes, 3 camera setups
**Real material to collect**: 9 shots (60% of the duration), list in `video/remake.md`

## Next steps

- No VLM ran: if you can see images, review first: `rea-video review <this dir>` → fill `review_answers.json` → `rea-video apply-review <this dir>`
- Remake: `rea-video remake <this dir>` does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation run `rea-video remake-plan` + `remake-run --dry-run` (paid: ask the user first)

## Open questions

- The VLM did not run (No VLM; live action / AI / 3D are told apart from pixel statistics only, so confidence is limited. An agent that can see images: run rea-vi…
- Shot #1 (0.0–9.4s): live action at only 55% confidence, runner-up ai_video
- Shot #2 (9.4–12.1s): live action at only 58% confidence, runner-up ai_video
- Shot #5 (21.9–22.9s): 3D render at only 39% confidence, runner-up live_action
- Shot #6 (22.9–24.4s): 3D render at only 40% confidence, runner-up live_action
- Shot #7 (24.4–27.2s): 3D render at only 35% confidence, runner-up live_action
- Shot #9 (28.7–31.3s): live action at only 58% confidence, runner-up ai_video
- Shot #10 (31.3–35.6s): live action at only 50% confidence, runner-up ai_video
- 8 more, see the `flag` lines in `video/timeline.md`

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 1218 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 653 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 51 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 788 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 989 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 738 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 4384 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 2129 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/shots/*.md | 528 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 112355 | Full raw data · for programs; a model rarely needs it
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
