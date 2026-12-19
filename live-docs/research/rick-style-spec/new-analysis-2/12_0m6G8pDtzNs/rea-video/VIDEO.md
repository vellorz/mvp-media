---
videomd: 1
name: 12-0m6g8pdtzns
description: 'Made with (inferred): 3D render 82%, live action 18%'
source:
  file: 12_0m6G8pDtzNs.mp4
  sha256: 99f6dec389dc2e772245ed6d0e0ddd09e6859561d414d48900f645fecf14716c
  duration: 60.499
  size: 1080x1920
  fps: 30.0
  aspect: '9:16'
shots: 20
lang: en
made_mix:
  cg_3d: 0.8204
  live_action: 0.1796
confidence: 0.388
readers:
- tools
open_questions: 21
generator:
  name: rea-video
  version: 0.1.0
---

# 12_0m6G8pDtzNs.mp4

**Verdict** (inferred): Mixed production: 3D render 82% + live action 18%; overlays: animated sticker / GIF, styled text, text labels, subtitles, title (composited in code / an editor); real material used: live footage (own footage or a film / drama clip, confirm by looking) (10.9s), UI screenshot (2.1s); audio: voice + 25 sound effects; packaging: styled text ×4, text labels ×285, stickers / GIFs ×2, 21 sound effects land on text / sticker pops
**Made with** (inferred, by duration): 3D render 82%, live action 18%
**Remake**: 19 3D render shots → 4 generation units, 4 Seedance 2.0 calls; live action 1 shot → 1 scene, 1 camera setup
**Real material to collect**: 2 shots (21% of the duration), list in `video/remake.md`

## Next steps

- No VLM ran: if you can see images, review first: `rea-video review <this dir>` → fill `review_answers.json` → `rea-video apply-review <this dir>`
- Remake: `rea-video remake <this dir>` does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation run `rea-video remake-plan` + `remake-run --dry-run` (paid: ask the user first)

## Open questions

- The VLM did not run (No VLM; live action / AI / 3D are told apart from pixel statistics only, so confidence is limited. An agent that can see images: run rea-vi…
- Shot #1 (0.0–1.3s): 3D render at only 41% confidence, runner-up live_action
- Shot #2 (1.3–2.1s): 3D render at only 49% confidence, runner-up code_render
- Shot #3 (2.1–9.5s): 3D render at only 31% confidence, runner-up live_action
- Shot #4 (9.5–13.8s): 3D render at only 41% confidence, runner-up live_action
- Shot #5 (13.8–16.1s): 3D render at only 49% confidence, runner-up code_render
- Shot #6 (16.1–17.5s): 3D render at only 49% confidence, runner-up live_action
- Shot #7 (17.5–19.2s): 3D render at only 59% confidence, runner-up code_render
- 13 more, see the `flag` lines in `video/timeline.md`

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 1307 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 684 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 49 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 651 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 923 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 725 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 4202 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 2035 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/shots/*.md | 494 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 140092 | Full raw data · for programs; a model rarely needs it
shots/ | - | contact sheet, first and last frame of each shot · checking by eye
storyboard.jpg | - | storyboard of the whole video · the whole video at a glance
stems/ | - | voice, music and effects stems · listening, remaking the sound
sfx/ | - | a clip of each sound effect · finding matching effects
packaging/ | - | subtitle files, packaging timeline, sticker frames · remaking subtitles and packaging
frames/ | - | picture scenes: full-size frames, the drawn layer cut out and sampled, measurements · remaking rendered pictures
audio.png | - | waveform and beat chart · seeing the rhythm
```

## How to read

- One shot per line: `#<n> start-end (s) | key value | …`. A key ending in `~` is the tools' inference; keys without it are visible on screen or measured directly.
- `story` job in the story and the point · `seen` what is on screen · `act` acting (emotion, strength, face) · `camera` camera move · `overlay` overlays · `made~` how it was made (inferred) · `material~` where the material came from (inferred) · `remake` remake route · `flag` needs a second look
- Full detail for a shot is in `video/shots/<n>.md` (e.g. `video/shots/07.md`).
- What is “seen” can be checked against the frames; what is “inferred” is the tools' and image readers' judgement, with the basis in each shot file. When they disagree, trust the frames.
