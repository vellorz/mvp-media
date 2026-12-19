---
videomd: 1
name: 22-i4hyq1osxtg
description: 'Made with (inferred): live action 65%, 3D render 35%'
source:
  file: 22_i4hYq1oSXTg.mp4
  sha256: 589d9a927ae63a5291511bbdaa03ca4c442717140d153ea9b5da2b310327f532
  duration: 66.833
  size: 1080x1920
  fps: 30.0
  aspect: '9:16'
shots: 10
lang: en
made_mix:
  live_action: 0.6469
  cg_3d: 0.3531
confidence: 0.732
readers:
- tools
- agent
open_questions: 6
generator:
  name: rea-video
  version: 0.1.0
---

# 22_i4hYq1oSXTg.mp4

**Verdict** (inferred): Mixed production: live action 65% + 3D render 35%; overlays: text labels, subtitles (composited in code / an editor); real material used: live footage (43.2s); audio: voice + 30 sound effects; packaging: 71 subtitle lines, text labels ×52, 24 sound effects land on text / sticker pops
**Narrative**: #01 grab attention → #02 set the scene → #03 turn → #04-07 add information → #08 turn → #09-10 deliver the conclusion
**Made with** (inferred, by duration): live action 65%, 3D render 35%
**Remake**: 5 3D render shots → 4 generation units, 4 Seedance 2.0 calls; live action 5 shots → 4 scenes, 4 camera setups
**Real material to collect**: 5 shots (65% of the duration), list in `video/remake.md`

## Next steps

- Remake: `rea-video remake <this dir>` does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation run `rea-video remake-plan` + `remake-run --dry-run` (paid: ask the user first)

## Open questions

- Shot #1 (0.0–4.8s): Tools say live action, the image review says 3D render; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check t…
- Shot #2 (4.8–36.9s): Tools say live action, the image review says 3D render; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check …
- Shot #4 (39.1–40.5s): Tools say live action, the image review says 3D render; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check…
- Shot #6 (43.4–45.1s): Tools say live action, the image review says 3D render; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check…
- Shot #7 (45.1–48.4s): Tools say live action, the image review says 3D render; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check…
- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separ…

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 1122 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 998 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 490 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 723 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 552 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 1090 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 4083 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 3315 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/shots/*.md | 890 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 87880 | Full raw data · for programs; a model rarely needs it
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
