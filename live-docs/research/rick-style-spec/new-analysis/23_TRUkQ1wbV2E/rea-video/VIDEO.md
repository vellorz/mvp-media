---
videomd: 1
name: 23-trukq1wbv2e
description: 'Made with (inferred): live action 75%, 3D render 25%'
source:
  file: 23_TRUkQ1wbV2E.mp4
  sha256: b1a3d820df25ff2323352ab528e412c93ad2442d4046d00c9d5af8760665170b
  duration: 61.067
  size: 1080x1920
  fps: 30.0
  aspect: '9:16'
shots: 25
lang: en
made_mix:
  live_action: 0.7478
  cg_3d: 0.2522
confidence: 0.73
readers:
- tools
- agent
open_questions: 18
generator:
  name: rea-video
  version: 0.1.0
---

# 23_TRUkQ1wbV2E.mp4

**Verdict** (inferred): Mixed production: live action 75% + 3D render 25%; overlays: styled text, text labels, subtitles, title (composited in code / an editor); real material used: live footage (45.7s); audio: voice + 29 sound effects; packaging: 30 subtitle lines, styled text ×6, text labels ×126, 22 sound effects land on text / sticker pops
**Narrative**: #01-03 grab attention → #04 turn → #05 set the scene → #06-07 add information → #08 set the scene → #09-10 add information → #11-12 show evidence → #13-17 turn → #18 deliver the conclusion → #19 set the mood → #20 turn → #21 show evidence → #22-23 set the mood → #24-25 deliver the conclusion
**Made with** (inferred, by duration): live action 75%, 3D render 25%
**Remake**: 8 3D render shots → 5 generation units, 5 Seedance 2.0 calls; live action 17 shots → 4 scenes, 6 camera setups
**Real material to collect**: 17 shots (75% of the duration), list in `video/remake.md`

## Next steps

- Remake: `rea-video remake <this dir>` does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation run `rea-video remake-plan` + `remake-run --dry-run` (paid: ask the user first)

## Open questions

- Shot #3 (2.0–7.9s): Tools say live action, the image review says 3D render; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check t…
- Shot #4 (7.9–9.2s): Tools say live action, the image review says 3D render; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check t…
- Shot #6 (10.7–16.1s): Tools say live action, the image review says 3D render; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check…
- Shot #7 (16.1–19.0s): Tools say live action, the image review says 3D render; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check…
- Shot #8 (19.0–21.5s): Tools say live action, the image review says 3D render; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check…
- Shot #10 (24.5–27.5s): Tools say live action, the image review says 3D render; on the AI / live-action axis the fusion follows the tools (eval-calibrated): chec…
- Shot #11 (27.5–28.9s): Tools say live action, the image review says 3D render; on the AI / live-action axis the fusion follows the tools (eval-calibrated): chec…
- Shot #12 (28.9–31.0s): Tools say live action, the image review says 3D render; on the AI / live-action axis the fusion follows the tools (eval-calibrated): chec…
- 10 more, see the `flag` lines in `video/timeline.md`

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 2503 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 1314 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 543 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 759 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 1030 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 1001 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 4258 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 4391 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/shots/*.md | 853 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 168014 | Full raw data · for programs; a model rarely needs it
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
