---
videomd: 1
name: 24-ad73kal-pty
description: 'Made with (inferred): 3D render 81%, live action 19%'
source:
  file: 24_aD73kaL_PtY.mp4
  sha256: 9a213ab79e5eb43a0298b424e41cf1d88ab172f9a1dfbf5a2f1f5c71873460eb
  duration: 59.433
  size: 1080x1920
  fps: 30.0
  aspect: '9:16'
shots: 19
lang: en
made_mix:
  cg_3d: 0.8093
  live_action: 0.1907
confidence: 0.785
readers:
- tools
- agent
open_questions: 4
generator:
  name: rea-video
  version: 0.1.0
---

# 24_aD73kaL_PtY.mp4

**Verdict** (inferred): Mixed production: 3D render 81% + live action 19%; overlays: styled text, text labels, static graphics, subtitles, title (composited in code / an editor); real material used: live footage (11.3s); audio: voice + 31 sound effects; packaging: 44 subtitle lines, styled text ×2, text labels ×71, 24 sound effects land on text / sticker pops
**Narrative**: #01 grab attention → #02 show evidence → #03 add information → #04 show evidence → #05-06 set the scene → #07 add information → #08-10 turn → #11-12 set the scene → #13 turn → #14 deliver the conclusion → #15-16 add information → #17-19 deliver the conclusion
**Made with** (inferred, by duration): 3D render 81%, live action 19%
**Remake**: 16 3D render shots → 5 generation units, 5 Seedance 2.0 calls; live action 3 shots → 1 scene, 3 camera setups
**Real material to collect**: 3 shots (19% of the duration), list in `video/remake.md`

## Next steps

- Remake: `rea-video remake <this dir>` does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation run `rea-video remake-plan` + `remake-run --dry-run` (paid: ask the user first)

## Open questions

- Shot #3 (12.1–17.3s): Tools say live action, the image review says 3D render; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check…
- Shot #4 (17.3–21.9s): Tools say live action, the image review says 3D render; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check…
- Shot #8 (27.2–28.7s): Tools say live action, the image review says 3D render; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check…
- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separ…

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 1858 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 1177 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 681 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 774 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 989 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 1188 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 3971 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 4791 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/shots/*.md | 866 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 142916 | Full raw data · for programs; a model rarely needs it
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
