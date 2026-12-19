# How this video was made: 14_VS1Z_Q-Klt8.mp4

**How it was made**: Mixed production: live action 95% + 3D render 5% (93% of the duration is live action or AI, to confirm: the platform transcode erased the noise evidence, needs a VLM pass or a human look at the frames)

- 1:04 · vertical 9:16 · 22 shots, 3.0s each on average
- Confidence 49%, based on: tool measurements
- ⚠️ **Nobody has looked at the picture yet**: live action / AI / 3D / code render come from pixel statistics only and are often wrong across the board after platform transcoding. Turn on a VLM or have an agent review the shots (`rea-video review`) before remaking from this report
- ⚠️ 22 points are uncertain, see “Open questions”

<!--mix-->

![storyboard](storyboard.jpg)

# Part one · Breakdown: how this video is built

## At a glance: picture, packaging, sound

Any short video splits into three layers: the picture, what is laid on top of it (subtitles, styled text, stickers), and the sound. Remake it one layer at a time.

| Layer | In this video | How to make it | Detail |
|---|---|---|---|
| **Picture** (base) | live action 21 shots, 3D render 1 shot | filmed in 6 scenes; AI in 1 generation | “Remake it yourself” |
| **Packaging** (on top) | subtitle, text, styled text | add in the editor: subtitles, styled text and stickers by the timeline | “Packaging layer” |
| **Sound** | voice（human recording）, music (140 BPM, to confirm), 10 distinct effects (24 hits) | voice: record it yourself; music: find a track with the same tempo and mood; effects: add from a library at the listed times | “Sound” |

## Content and structure

- No narrative line this time (what each shot is doing in the story needs AI image reading); the “Picture” column of the shot list is a start

**Script** (local speech recognition, unchecked; trust on-screen subtitles for names and homophones)

| Time | Who | Line | Delivery |
|---|---|---|---|
| 0.1–6.9s | narration | He put a bronze ball in a dragon's mouth and told the emperor if this ever falls out run the whole court burst out laughing. | measured: rate fast (3.7 words/s), wide pitch movement |
| 6.9–14.4s | narration | You see, there were eight dragons coiled around a giant bronze jar, each holding a ball over a frog's open mouth, but the emperor had the, | measured: rate fast (3.5 words/s), wide pitch movement |
| 14.5–20.3s | narration | Bgest army in the world and he wasn't about to run from a jar weeks later, a ball fell, but nothing happened, | measured: rate fast (3.8 words/s), wide pitch movement |
| 20.3–23.9s | narration | not even a ripple in the emperor's wine Now they laughed even harder, | measured: rate fast (3.6 words/s), wide pitch movement |
| 23.9–29.3s | narration | The emperor called it the world's most expensive toy and threw the inventor out of the cityja and all. | measured: rate fast (3.5 words/s), wide pitch movement, higher than this speaker's other lines |
| 29.8–34.9s | narration | He dragged it up a hill outside the walls and lived there alone then one night a ball dropped, | measured: rate fast (3.7 words/s), wide pitch movement |
| 34.9–40.2s | narration | then another then all ate at once he ran to the city gates screaming for everyone to get out Hey, | measured: rate fast (3.8 words/s), wide pitch movement, higher than this speaker's other lines |
| 40.2–46.6s | narration | it's the toy guy Did your frogs get hungry again The guards laughed him all the way back up the hill the next morning. | measured: rate fast (3.7 words/s), wide pitch movement, higher than this speaker's other lines |
| 46.8–52.1s | narration | Palace was a pile of rubble inside the jar hung a heavy pendulum with a rod pointing at each dragon, | measured: rate fast (3.8 words/s), wide pitch movement, lower than this speaker's other lines |
| 52.1–55.0s | narration | the slightest nudge and the pendulum swung into a rod, | measured: rate fast (3.5 words/s), wide pitch movement, higher than this speaker's other lines |
| 55.0–64.9s | narration | the rod snapped the dragon's jaw open and the ball dropped One ball meant a nudge from far away All eight meant the biggest earthquake the empire had ever seen was right underneath them. | measured: rate fast (3.4 words/s), wide pitch movement |

## Shot list

Picture, Camera and Overlays are what is visible on screen; Made with and Material are the tools' inference, with the basis in the shot-by-shot appendix.

| # | Frames | Time | Length | Picture | Camera | Overlays | Made with (inferred) | Material (inferred) |
|---|---|---|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 | 0.9s | — | smooth move | subtitle | live action 47% | live footage (own footage or a film / drama clip, confirm by looking) |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:00.9 | 2.2s | — | smooth move | subtitle | live action 50% | live footage (own footage or a film / drama clip, confirm by looking) |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:03.1 | 0.4s | — | smooth move | text | live action 43% | live footage (own footage or a film / drama clip, confirm by looking) |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:03.4 | 0.5s | — | smooth move | text | live action 50% | live footage (own footage or a film / drama clip, confirm by looking) |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:04.0 | 3.4s | — | smooth move | subtitle, text | live action 53% | live footage (own footage or a film / drama clip, confirm by looking) |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:07.4 | 6.1s | — | smooth move | subtitle | live action 54% | live footage (own footage or a film / drama clip, confirm by looking) |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:13.5 | 4.3s | — | smooth move | subtitle, text | live action 61% | live footage |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:17.8 | 1.1s | — | smooth move | subtitle | live action 64% | live footage |
| 9 | ![#9](shots/shot_009_first.jpg) | 0:19.0 | 3.6s | — | smooth move | subtitle, text | live action 54% | live footage (own footage or a film / drama clip, confirm by looking) |
| 10 | ![#10](shots/shot_010_first.jpg) | 0:22.6 | 1.4s | — | smooth move | subtitle, styled text | live action 48% | live footage (own footage or a film / drama clip, confirm by looking) |
| 11 | ![#11](shots/shot_011_first.jpg) | 0:24.0 | 2.8s | — | smooth move | subtitle | live action 48% | live footage (own footage or a film / drama clip, confirm by looking) |
| 12 | ![#12](shots/shot_012_first.jpg) | 0:26.9 | 2.8s | — | smooth move | subtitle | live action 48% | live footage (own footage or a film / drama clip, confirm by looking) |
| 13 | ![#13](shots/shot_013_first.jpg) | 0:29.7 | 2.1s | — | smooth move | subtitle | live action 31% | live footage (own footage or a film / drama clip, confirm by looking) |
| 14 | ![#14](shots/shot_014_first.jpg) | 0:31.8 | 1.2s | — | smooth move | subtitle, text | live action 72% | live footage |
| 15 | ![#15](shots/shot_015_first.jpg) | 0:33.1 | 4.1s | — | smooth move | styled text | live action 49% | live footage (own footage or a film / drama clip, confirm by looking) |
| 16 | ![#16](shots/shot_016_first.jpg) | 0:37.2 | 3.3s | — | smooth move | subtitle, text, styled text | live action 48% | live footage (own footage or a film / drama clip, confirm by looking) |
| 17 | ![#17](shots/shot_017_first.jpg) | 0:40.5 | 3.1s | — | smooth move | subtitle | live action 31% | live footage (own footage or a film / drama clip, confirm by looking) |
| 18 | ![#18](shots/shot_018_first.jpg) | 0:43.6 | 2.4s | — | smooth move | subtitle | live action 36% | live footage (own footage or a film / drama clip, confirm by looking) |
| 19 | ![#19](shots/shot_019_first.jpg) | 0:46.1 | 2.6s | — | smooth move | subtitle | live action 55% | live footage (own footage or a film / drama clip, confirm by looking) |
| 20 | ![#20](shots/shot_020_first.jpg) | 0:48.7 | 6.7s | — | smooth move | subtitle, text | live action 45% | live footage (own footage or a film / drama clip, confirm by looking) |
| 21 | ![#21](shots/shot_021_first.jpg) | 0:55.4 | 3.0s | — | smooth move | subtitle | 3D render 34% | rendered by the creator |
| 22 | ![#22](shots/shot_022_first.jpg) | 0:58.4 | 6.4s | — | smooth move | subtitle | live action 58% | live footage (own footage or a film / drama clip, confirm by looking) |

## Cast, scenes and props

- No cast extracted this time (needs AI image reading); shots where the face detector saw a face (person or character): #3, #12

## Camera and lighting

- Framing: shot size medium close-up 92%, medium shot 5%, close-up 4%; subject is the in-focus region (no face; shot size is an estimate)
- Camera: moving camera (gimbal / handheld pan) 100%; typical move push-in
- Lighting: soft frontal light (flat light). Key light frontal (from the camera side; both sides of the subject about equally bright), at subject height; lighting ratio about 1.2:1 (0.3 stops); soft light (wide lit-to-shadow ramp); colour temperature neutral (about 5000K); background clearly blurred (shallow depth of field / portrait mode)
- Grade: natural (close to the original colours); normal saturation, normal contrast, lifted blacks (greyish shadows), overall neutral
- Format: handheld product shots (unboxing / selling / POV) (face as subject 0%, objects / hands as subject 100%, handheld 100%)

<details class="ref"><summary>Per-item measurements and image readings (6)</summary>

| Aspect | Item | Verdict | Sources |
|---|---|---|---|
| Framing | shot size | medium close-up | measured |
| Camera | camera support | moving camera (gimbal / handheld pan) | measured |
| Lighting | soft / hard | soft light (wide lit-to-shadow ramp) | measured |
| Lighting | colour temperature | neutral (about 5000K) | measured |
| Grade | colour grade | natural (close to the original colours) | measured |
| Format | video format | handheld product shots (unboxing / selling / POV) | measured |

</details>

- Note: lighting ratio, soft / hard, colour temperature and shot size are measured on the subject's pixels (the face when there is one, otherwise the in-focus region, which is an estimate); platform transcodes crush the shadows, so hardness and fill read conservative; camera angle, light source, catchlight and rim light follow the image readers. Where measurement and readers disagree, both are listed.

## Packaging layer (subtitles / styled text / stickers / sound-effect hits)

- styled text ×4 (tilted, orange fill, multi-colour / gradient, large size, purple fill, blue fill): "口", "LB", "Z", "U"
- text label ×132 (2 of them follow an object): "puta", "bronze", "and", "the emperor,", "if", "00" …
- SFX hits on: text label in ×14, styled text in ×3, cut ×1
- Exports: `packaging/overlays.ass`, `packaging/timeline.json` (SRT is the subtitle timeline; ASS carries colour, outline, position and entrance animation, swap in the original font; timeline.json is the full timeline)

<details class="ref"><summary>text timeline (120 rows)</summary>

| Time | Kind | Text | Style | In / out | SFX |
|---|---|---|---|---|---|
| 0.00–0.20s | text label | puta | white text, black outline, line height 5.2% (about 99px) | slide out | — |
| 0.50–1.70s | text label | bronze | white text, black outline, line height 5.4% (about 103px) | type-on / slide out (bounces / changes colour midway) | ding |
| 2.00–2.10s | text label | and | white text, black outline, line height 5.1% (about 98px) | hard in / hard out | — |
| 2.50–2.60s | text label | the emperor, | white text, black outline, line height 5.5% (about 105px) | hard in / hard out | — |
| 2.60–3.20s | text label | if | white text, black outline, line height 4.8% (about 93px) | hard in / fade out | — |
| 3.40–3.90s | text label | this ever | white text, black outline, line height 4.9% (about 94px) | hard in | — |
| 3.50–3.60s | text label | 00 | grey text, grey outline, bold, line height 5.0% (about 96px) | hard in / hard out | ding |
| 3.90–4.20s | text label | out | white text, black outline, line height 5.5% (about 105px) | — | — |
| 4.50–4.60s | text label | 二 | grey text, white box, line height 9.6% (about 185px) | hard in / hard out | — |
| 4.50–4.70s | text label | run. | white text, black outline, line height 4.1% (about 79px) | hard in / hard out | — |
| 5.00–5.70s | text label | The whole court | white text, black outline, keywords highlighted in red, line height 4.8% (about 93px) | fade in | — |
| 5.50–5.60s | text label | X | yellow text, red outline, black box, line height 8.9% (about 171px) | hard in / hard out | — |
| 6.00–6.10s | text label | burst | white text, black outline, line height 4.5% (about 87px) | hard in / hard out | — |
| 6.50–6.60s | text label | laughing. | white text, black outline, line height 5.9% (about 113px) | hard in / hard out | — |
| 6.60–7.40s | text label | You | white text, black outline, line height 5.4% (about 103px) | fade out | — |
| 7.50–7.60s | text label | there | white text, black outline, line height 5.0% (about 96px) | hard in / hard out | — |
| 8.00–8.20s | text label | eight | white text, black outline, line height 5.7% (about 109px) | hard in / hard out | — |
| 8.40–8.70s | text label | dragons | white text, black outline, line height 5.9% (about 113px) | hard in / hard out | — |
| 9.00–9.10s | text label | around | white text, black outline, line height 4.7% (about 90px) | hard in / hard out | — |
| 9.50–9.90s | text label | a giant | white text, black outline, line height 5.7% (about 109px) | hard in | — |
| 10.00–10.40s | text label | bronze | white text, black outline, line height 4.8% (about 93px) | hard in | — |
| 10.40–10.80s | text label | jar, | white text, black outline, line height 6.4% (about 123px) | hard in / hard out | — |
| 10.90–11.10s | text label | holding | white text, black outline, line height 5.9% (about 114px) | hard out | — |
| 11.40–11.90s | text label | a ball | white text, black outline, line height 5.1% (about 98px) | hard in / hard out | — |
| 11.90–12.10s | text label | a frog's | white text, black outline, line height 5.9% (about 113px) | hard in / hard out | — |
| 12.10–12.60s | text label | open | white text, black outline, line height 5.0% (about 96px) | hard in / hard out | — |
| 13.00–13.10s | text label | mouth. | white text, black outline, grey box, line height 5.1% (about 98px) | hard in / hard out | — |
| 13.50–13.70s | text label | the emperor | white text, black outline, black box, line height 4.5% (about 87px) | hard in / fade out | ding |
| 14.00–14.10s | text label | biggest | black text, white outline, line height 5.5% (about 105px) | hard in / hard out | — |
| 14.50–14.60s | text label | army | white text, black outline, line height 3.5% (about 68px) | hard in / hard out | — |
| 14.50–14.60s | text label | X | orange text, red outline, purple box, line height 3.7% (about 70px) | hard in / hard out | — |
| 15.00–15.10s | text label | in the world, | white text, black outline, line height 4.6% (about 89px) | hard in / hard out | — |
| 15.00–15.10s | styled text | 口 | orange text, keywords highlighted in red, line height 3.2% (about 61px) | hard in / hard out | — |
| 15.20–15.60s | text label | and | white text, black outline, white box, line height 3.8% (about 74px) | hard in / hard out | — |
| 16.00–16.10s | text label | about | white text, black outline, red box, line height 4.5% (about 87px) | hard in / hard out | — |
| 16.50–16.60s | text label | torun | white text, black outline, line height 6.6% (about 126px) | hard in / hard out | — |
| 17.00–17.10s | text label | ajar. | white text, black outline, line height 5.5% (about 107px) | hard in / hard out | — |
| 17.30–17.80s | text label | Weeks | white text, black outline, line height 4.8% (about 92px) | hard in / hard out | — |
| 18.00–18.10s | text label | later, | white text, black outline, line height 5.4% (about 103px) | hard in / hard out | ding |
| 18.40–18.70s | text label | a ball | white text, black outline, blue box, line height 5.7% (about 109px) | hard in / fade out | — |
| 19.00–19.20s | text label | but | white text, black outline, line height 5.0% (about 96px) | hard in / fade out | — |
| 19.40–19.80s | text label | nothing | white text, black outline, line height 5.5% (about 105px) | hard in / hard out | — |
| 20.00–20.10s | text label | happened. | white text, black outline, line height 5.8% (about 111px) | hard in / hard out | ding |
| 20.40–20.70s | text label | ripple | white text, black outline, line height 7.2% (about 138px) | hard in / hard out | — |
| 21.00–21.10s | text label | in the | white text, black outline, line height 5.1% (about 98px) | hard in / hard out | — |
| 21.50–21.60s | text label | emperor's | white text, black outline, line height 5.0% (about 96px) | hard in / hard out | — |
| 21.80–22.20s | text label | Now | white text, black outline, line height 4.8% (about 93px) | hard out | — |
| 22.50–22.60s | text label | 00 | yellow text, yellow outline, line height 3.8% (about 74px) | hard in / hard out | — |
| 22.50–22.60s | text label | they laughed | white text, black outline, line height 5.7% (about 109px) | hard in / hard out | — |
| 22.60–23.10s | text label | even | white text, black outline, line height 3.8% (about 72px) | hard out | — |
| 23.00–23.10s | styled text | LB | orange text, brown outline, keywords highlighted in yellow, line height 19.4% (about 372px) | hard in / hard out | ding |
| 23.50–23.70s | text label | harder. | white text, black outline, line height 5.1% (about 98px) | hard in / hard out | — |
| 23.80–24.10s | text label | The Emperor | white text, black box, line height 5.4% (about 103px) | fade in / hard out | — |
| 24.10–24.60s | text label | called | white text, black outline, line height 4.5% (about 87px) | hard out | — |
| 24.50–24.60s | text label | X | orange text, orange outline, keywords highlighted in grey, line height 7.9% (about 151px) | hard in / hard out | — |
| 25.00–25.20s | text label | the world's | white text, black outline, line height 4.6% (about 89px) | hard in | — |
| 25.50–26.30s | text label | expensive | white text, black outline, line height 5.1% (about 98px) | hard out | — |
| 26.30–26.90s | text label | X | yellow text, red outline, line height 7.4% (about 142px) | hard in / hard out | ding |
| 26.30–26.90s | text label | and | white text, black outline, line height 4.5% (about 85px) | hard in / hard out | — |
| 27.00–27.10s | text label | the | white text, black outline, line height 5.4% (about 103px) | hard in / hard out | — |
| 27.50–27.60s | text label | outof | white text, black outline, line height 5.2% (about 99px) | hard in / hard out | — |
| 27.90–28.30s | text label | the city | white text, black outline, keywords highlighted in orange, line height 6.4% (about 123px) | fade in / fade out | — |
| 28.50–28.80s | text label | jar | white text, black outline, line height 6.1% (about 117px) | hard in / slide out | — |
| 28.90–29.20s | text label | all. | black text, white outline, line height 5.0% (about 96px) | hard in / fade out | — |
| 29.30–29.80s | text label | So he | white text, black outline, line height 5.4% (about 103px) | hard in / hard out | pop |
| 29.90–30.30s | text label | dragged it | white text, black outline, line height 5.5% (about 107px) | hard in / hard out | ding |
| 30.40–30.70s | text label | ousstide | white text, black outline, line height 5.8% (about 111px) | hard in | — |
| 30.90–31.10s | text label | the walls | white text, black outline, line height 5.8% (about 111px) | hard in / hard out | — |
| 31.50–31.70s | text label | and | white text, black outline, line height 6.2% (about 120px) | hard in / hard out | pop |
| 31.90–32.70s | text label | there | white text, black outline, line height 4.9% (about 93px) | hard in / hard out | — |
| 32.70–33.10s | text label | one | white text, black outline, line height 3.8% (about 74px) | hard out | — |
| 33.00–34.10s | styled text | Z | purple text, purple outline, line height 7.9% (about 151px) | fade in | ding |
| 33.00–33.60s | text label · follows an object | Z ⏎ Z | purple text, purple outline, line height 6.4% (about 122px) | fade in | — |
| 33.40–33.70s | text label | night, | white text, black outline, line height 6.2% (about 118px) | slide in / hard out | — |
| 33.50–33.60s | text label | Z | grey text, black outline, line height 5.9% (about 114px) | hard in / hard out | — |
| 33.80–34.30s | text label | a ball | white text, black outline, line height 5.3% (about 102px) | — | — |
| 34.00–34.10s | text label | Z | grey text, black outline, line height 3.9% (about 75px) | hard in / hard out | — |
| 34.30–34.70s | text label | then | white text, black outline, line height 4.6% (about 89px) | hard out | — |
| 35.00–36.10s | text label · follows an object | all eight. | white text, black outline, keywords highlighted in purple, line height 5.7% (about 109px) | fade in / hard out | — |
| 36.40–36.70s | text label | once. | white text, black outline, line height 4.2% (about 81px) | hard in / fade out | ding |
| 36.90–37.20s | text label | He ran | white text, black outline, line height 4.9% (about 94px) | hard in / hard out | — |
| 37.40–37.60s | text label | city | white text, black outline, line height 5.6% (about 108px) | hard in / hard out | — |
| 37.50–37.60s | styled text | U | blue text, blue box, line height 8.8% (about 170px) | hard in / hard out | pop |
| 38.00–38.60s | text label | screaming | white text, black outline, line height 4.9% (about 95px) | fade in / hard out | — |
| 39.00–40.50s | text label | everyone | white text, black outline, blue box, line height 5.5% (about 107px) | hard in | — |
| 40.50–41.10s | text label | Hey, | white text, black outline, keywords highlighted in blue, line height 5.9% (about 114px) | hard in / hard out | — |
| 41.50–41.60s | text label | guy. | white text, black outline, line height 5.9% (about 113px) | hard in / hard out | — |
| 42.00–42.10s | text label | your frogs | white text, black outline, keywords highlighted in blue, line height 5.4% (about 103px) | hard in / hard out | — |
| 42.40–42.70s | text label | hungry | white text, black outline, line height 6.0% (about 116px) | hard in / fade out | — |
| 42.90–43.40s | text label | again? | white text, black outline, keywords highlighted in blue, line height 5.5% (about 105px) | fade in | — |
| 43.40–43.60s | text label | Theguards | white text, black outline, line height 6.2% (about 120px) | hard in / hard out | ding |
| 43.80–44.20s | text label | him all | white text, black outline, line height 5.9% (about 113px) | hard in / hard out | — |
| 44.30–44.80s | text label | the way | white text, black outline, line height 5.5% (about 107px) | fade in | — |
| 44.90–45.30s | text label | back up | white text, black outline, line height 5.5% (about 105px) | fade in | — |
| 45.50–46.10s | text label | The next morning, | white text, black outline, line height 5.5% (about 105px) | fade in | — |
| 46.40–46.60s | text label | the palace | white text, black outline, line height 5.3% (about 102px) | fade in / hard out | — |
| 46.90–47.20s | text label | was a | white text, black outline, line height 4.5% (about 87px) | hard in / hard out | — |
| 47.50–47.70s | text label | pile of | white text, black outline, keywords highlighted in orange, line height 5.9% (about 113px) | hard in / hard out | — |
| 48.00–48.10s | text label | 0 | orange text, bold, line height 1.3% (about 26px) | hard in / hard out | — |
| 48.00–48.10s | text label | D | orange text, line height 1.0% (about 20px) | hard in / hard out | — |
| 48.00–48.10s | text label | rubble | white text, black outline, line height 5.1% (about 98px) | hard in / hard out | — |
| 48.40–48.90s | text label | inside | white text, black outline, line height 5.2% (about 99px) | hard in | — |
| 48.90–49.20s | text label | thejar | white text, black outline, keywords highlighted in orange, line height 7.0% (about 135px) | hard out | — |
| 49.40–49.90s | text label | a heavy | white text, black outline, line height 6.5% (about 124px) | hard in / fade out | — |
| 50.00–50.10s | text label | pendulum | white text, black outline, line height 6.1% (about 117px) | hard in / hard out | — |
| 50.50–50.60s | text label | a rod | white text, black outline, line height 4.8% (about 92px) | hard in / hard out | — |
| 50.90–51.30s | text label | pointing | white text, black outline, line height 6.0% (about 116px) | hard in / fade out | — |
| 51.50–51.70s | text label | at each | white text, black outline, line height 5.2% (about 99px) | hard in / hard out | — |
| 52.00–52.10s | text label | dragon, | white text, black outline, line height 5.6% (about 108px) | hard in / hard out | — |
| 52.50–52.60s | text label | the slightest | white text, black outline, line height 6.4% (about 123px) | hard in / hard out | — |
| 53.00–53.10s | text label | 00 | white text, line height 1.5% (about 28px) | hard in / hard out | — |
| 53.00–53.10s | text label | nudge | white text, black outline, line height 7.7% (about 148px) | hard in / hard out | — |
| 53.30–53.70s | text label | pendulum | white text, black outline, line height 6.2% (about 120px) | hard in | pop |
| 53.80–54.10s | text label | swung | white text, black outline, blue box, line height 5.6% (about 108px) | hard in / hard out | — |
| 54.50–55.10s | text label | The rod | white text, black outline, line height 5.4% (about 104px) | hard in / fade out | — |
| 55.30–55.60s | text label | snapped | white text, black outline, line height 6.2% (about 118px) | hard in / hard out | — |
| 55.80–56.40s | text label | dragons | white text, black outline, line height 6.3% (about 122px) | pop / hard out | — |
| 56.40–56.70s | text label | open | white text, black outline, line height 5.5% (about 105px) | hard in / hard out | — |
| 57.00–57.30s | text label | and the | white text, black outline, line height 5.5% (about 107px) | hard in | — |
| 57.50–57.60s | text label | dpdpdodp | white text, black outline, line height 6.0% (about 116px) | hard in / hard out | — |

</details>

Remake: burn subtitles and styled text in with `packaging/overlays.ass` (ffmpeg -vf ass=overlays.ass), or rebuild them from timeline.json in CapCut / Remotion; stickers and GIFs need matching assets (meme / GIF libraries), crops are under packaging/.

## Sound

![audio](audio.png)

- loudness -16.8 dBFS, peak -2.5 dBFS; sound runs across cuts, laid in post as one bed (background changes 7.3dB at cuts vs 7.6dB within shots)
- Sources: Video type: live footage (location sound + music added in post) → voice: human recording; music: stock library music (leaning, to confirm); SFX: location sound

**Voice**

- 64% of the duration; pitch about 201.4Hz (female-leaning)
- Source: human recording (human recording 73%, TTS voice-over 20%, native dialogue from the AI video model 7%)
  - 95% of the picture is live footage: the voice is most likely location sound or a human voice-over
- Remake: record it yourself: phone or lavalier mic close to the mouth, in a quiet room; rewrite the lines from the script table
- Lines are in the script table under “Content and structure”

**Music**

- Tempo: 139.7 BPM (or 69.8/279.3); key F major (confidence 0.766); 26% of the duration (8.5–58.5s); section changes at 4.5s, 8.5s, 15.5s, 27.0s, 31.0s, 36.0s, 40.0s, 52.5s; ending: ends_early
- Cuts vs beat: 0% of cuts land on a beat (chance: about 9%)
- Source: to confirm (stock library music 60%, AI-generated music 20%, well-known song 20%)
  - The music is a bed under the picture: in a regular video the bed usually comes from a stock library (prior)
  - The voice is speech / narration, not singing (sustained-pitch ratio 0.03): a regular "voice-over + music bed" video
  - Nothing about this track beyond the format prior and weak cues like the ending (no source heard, no platform music tag): source to confirm; an AI-generated bed cannot be told from a library bed here
  - How to confirm: Check the music tag on the original Douyin / Xiaohongshu / TikTok post: a song title → existing track; "original sound - @creator" → uploaded by the creator (for music videos, usually an AI song)
  - How to confirm: Run it through Shazam / ACRCloud or another song-ID service: a hit means an existing song
- Remake: The original track leans stock library music: search a library by BPM / mood / key for a similar track, or generate a royalty-free track in a similar style with AI

**Sound effects** (24 hits, 10 distinct sounds)

| Sound | Listen | Type | Times used | At | On screen |
|---|---|---|---|---|---|
| F1 | [listen](sfx/sfx_01.wav) | ding | 7 | 0.6s, 4.7s, 12.3s, 19.9s, 22.9s, 30.0s, 31.6s | text label "bronze" appears; text label "happened." appears; styled text "LB" appears |
| F2 | [listen](sfx/sfx_02.wav) | ding | 4 | 1.7s, 21.3s, 33.0s, 36.5s | styled text "Z" appears; text label "once." appears |
| F3 | [listen](sfx/sfx_03.wav) | ding | 2 | 3.5s, 43.6s | text label "00" appears; text label "Theguards" appears |
| F4 | [listen](sfx/sfx_04.wav) | ding | 3 | 7.2s, 13.6s, 17.8s | text label "the emperor" appears; text label "later," appears |
| F5 | [listen](sfx/sfx_05.wav) | ding | 2 | 26.4s, 58.3s | text label "X" appears; text label "ball" appears |
| F6 | [listen](sfx/sfx_06.wav) | pop | 1 | 29.2s | text label "So he" appears |
| F7 | [listen](sfx/sfx_07.wav) | pop | 1 | 37.5s | styled text "U" appears |
| F8 | [listen](sfx/sfx_08.wav) | ding | 1 | 45.9s | cut |
| F9 | [listen](sfx/sfx_09.wav) | ding | 2 | 53.2s, 54.7s | text label "pendulum" appears |
| F10 | [listen](sfx/sfx_10.wav) | ding | 1 | 61.7s | text label "earthquake" appears |

- Remake: play each sound first (separated out, without voice or music), find one similar effect in the editor's library, and place it at every time listed under “At”

- Separated stems: `stems/original.wav` (original), `stems/vocals.wav` (dry voice), `stems/music.wav` (music + ambience), `stems/effects.wav` (effects track)
<!--stems-->

## Open questions

- The VLM did not run (No VLM; live action / AI / 3D are told apart from pixel statistics only, so confidence is limited. An agent that can see images: run rea-video review, look at each shot and merge with apply-review; otherwise configure a VLM (any OpenAI-compatible multimodal model, e.g. Gemini / GPT-4o / Doubao / Qwen-VL): set REA_VLM_BASE_URL, REA_VLM_API_KEY and REA_VLM_MODEL (several models comma-separated as fallbacks), then rerun with --vlm): live action / AI / 3D is decided by signal forensics alone; configure a multimodal model and rerun with --vlm, or have an agent review the frames
- Shot #1 (0.0–0.9s): live action at only 47% confidence, runner-up ai_video
- Shot #2 (0.9–3.1s): live action at only 50% confidence, runner-up ai_video
- Shot #3 (3.1–3.4s): live action at only 43% confidence, runner-up ai_video
- Shot #4 (3.4–4.0s): live action at only 50% confidence, runner-up ai_video
- Shot #5 (4.0–7.4s): live action at only 53% confidence, runner-up ai_video
- Shot #6 (7.4–13.5s): live action at only 54% confidence, runner-up ai_video
- Shot #9 (19.0–22.6s): live action at only 54% confidence, runner-up ai_video
- Shot #10 (22.6–24.0s): live action at only 48% confidence, runner-up ai_video
- Shot #11 (24.0–26.9s): live action at only 48% confidence, runner-up ai_video
- Shot #12 (26.9–29.7s): live action at only 48% confidence, runner-up cg_3d
- Shot #13 (29.7–31.8s): live action at only 31% confidence, runner-up cg_3d
- Shot #15 (33.1–37.2s): live action at only 49% confidence, runner-up ai_video
- Shot #16 (37.2–40.5s): live action at only 48% confidence, runner-up cg_3d
- Shot #17 (40.5–43.6s): live action at only 31% confidence, runner-up cg_3d
- Shot #18 (43.6–46.1s): live action at only 36% confidence, runner-up ai_video
- Shot #19 (46.1–48.7s): live action at only 55% confidence, runner-up ai_video
- Shot #20 (48.7–55.4s): live action at only 45% confidence, runner-up cg_3d
- Shot #21 (55.4–58.4s): 3D render at only 34% confidence, runner-up live_action
- Shot #22 (58.4–64.8s): live action at only 58% confidence, runner-up ai_video
- No AI listened to the soundtrack: real voice versus TTS is inferred from the waveform; the effects were found on the separated effects track and their types are estimated from the sound. Play the stems and each effect under “Sound” to check
- music source to confirm: most likely stock library music (60%); how to check is under “Sound”

# Part two · Remake plan

> No video model chosen yet. How the AI shots are grouped, how long one call can be, whether the source can be fed as a reference and how prompts are written all differ by model, so this part is planned for the model you will use: tell the agent which model or platform (Seedance, Kling, Veo, Hailuo…); it looks the model up and runs `rea-video plan <folder> --model <model>` to fill this in.

## Remake it yourself: do it in this order

Copy the method and the rhythm, not the pictures: keep what each part does and fill it with your own content and material.

This is a tabletop / unboxing / product. Do the steps in this order; the detail for each is in the matching subsection below.

1. **Write the content**: replace the original's 11 lines with your own (script table under “Sound”); pictures follow the shot list
2. **Shoot**: 6 scenes, shoot each scene in one go; phone held vertical, mostly medium close-up; light: soft frontal light (flat light) — a large source from the camera side, almost no shadow on the subject: facing a window, a ring light, or a big softbox behind the camera, one large soft light straight above the desk / behind the camera (or two, symmetrical at 45°); grade: natural (close to the original colours) (setups under “Shoot”)
3. **AI shots**: 1 shots (3 s) to make with a video model. Pick the model first: tell the agent which one and it plans the stretches, inputs and prompts for it (`rea-video plan <folder> --model <model>`)
4. **Voice**: the original is human recording; record it yourself or use TTS; 11 lines with their pace in the script table under “Sound”
5. **Edit**: follow the order and lengths in the shot list; the original has 22 shots at 3.0s each; 14 transitions under “Edit”
6. **Subtitles and styled text**: timing and style under “Packaging layer”
7. **Music**: find a track at the same tempo and mood (source: to confirm, about 140 BPM, F major)
8. **Sound effects**: 24; place similar ones from a library at the times under “Sound”
9. **Put it together and compare**: hand the shots you made to the agent; `rea-video remake` places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

### Shoot

Shoot every shot of one scene before moving to the next; within a scene, shoot the wider sizes first and the close-ups last so the lighting is set only once. Leave about 1s of handle at both ends of every take.

**S1**: shots #1–#6, #8–#12, #14 (26.6s on screen)
- Lighting: three-quarter key + fill (standard set-up), key light frame left, three-quarter front, cool (daylight / cool-white LED)
- Setup medium shot · moving camera (gimbal / handheld pan) · push-in: shots #11, 2.83s on screen, shoot about 4.8s
- Setup medium close-up · moving camera (gimbal / handheld pan) · pan / track/pull-out/push-in/static: shots #1, #3–#6, #8–#10, #12, #14, 21.57s on screen, shoot about 41.6s
- Setup close-up · moving camera (gimbal / handheld pan) · pan / track: shots #2, 2.2s on screen, shoot about 4.2s

**S2**: shots #7 (4.33s on screen)
- Lighting: backlit / background brighter than subject, key light frontal, neutral (about 5000K)
- Setup medium close-up · moving camera (gimbal / handheld pan) · push-in: shots #7, 4.33s on screen, shoot about 6.3s

**S3**: shots #13 (2.13s on screen)
- Lighting: backlit / background brighter than subject, key light frame right, three-quarter front, neutral (about 5000K)
- Setup medium close-up · moving camera (gimbal / handheld pan) · pull-out: shots #13, 2.13s on screen, shoot about 4.1s

**S4**: shots #15–#18 (13.0s on screen)
- Lighting: soft frontal light (flat light), key light frontal, cool (daylight / cool-white LED)
- Setup medium close-up · moving camera (gimbal / handheld pan) · pull-out/push-in: shots #15–#18, 13.0s on screen, shoot about 21.0s

**S5**: shots #19, #20 (9.33s on screen)
- Lighting: backlit / background brighter than subject, key light frontal, warm (about 3000–4000K)
- Setup medium close-up · moving camera (gimbal / handheld pan) · push-in: shots #19, #20, 9.33s on screen, shoot about 13.3s

**S6**: shots #22 (6.43s on screen)
- Lighting: three-quarter key + fill (standard set-up), key light frame right, three-quarter front, warm (about 3000–4000K)
- Setup medium close-up · moving camera (gimbal / handheld pan) · pull-out: shots #22, 6.43s on screen, shoot about 8.4s

Gear (inferred from the measured light):
- one large soft light straight above the desk / behind the camera (or two, symmetrical at 45°)
- white desk or white cards to bounce; shadows go lighter

### Edit

- Cut in the order and lengths of the shot list
- Rhythm: 19.4 cuts per minute, 2.94s average live-action shot; 3 camera set-up(s) / location(s); 0 jump cut(s) and 1 punch-in(s) within the same set-up; inserts (screenshots / screen recordings / cards / stock) take 5%; 32% of cuts land in pauses of the speech; transitions cut×7, dissolve×10, jump cut×1, wipe×1, zoom transition×2

**Transitions**

<details class="ref"><summary>all 13</summary>

| Time | Into shot | Transition |
|---|---|---|
| 3.3–3.6s | #4 | dissolve, 0.2s |
| 3.7–4.2s | #5 | wipe, 0.6s |
| 7.2–7.7s | #6 | dissolve, 0.5s |
| 17.3–18.3s | #8 | dissolve, 1.0s |
| 22.6–22.6s | #10 | dissolve |
| 23.1–25.0s | #11 | dissolve, 1.9s |
| 31.7–32.0s | #14 | dissolve, 0.3s |
| 32.9–33.2s | #15 | dissolve, 0.4s |
| 37.2–37.2s | #16 | dissolve |
| 40.4–40.6s | #17 | dissolve, 0.2s |
| 43.5–43.7s | #18 | dissolve, 0.2s |
| 47.8–49.5s | #20 | zoom transition, 1.7s |
| 54.8–55.7s | #21 | zoom transition, 0.9s |

</details>

## Appendix

### Shot by shot

Each shot has two parts: what is visible on screen, and how the tools infer it was made (with the basis); remake prompts last. Folded by default.

<details class="ref"><summary>#1 00:00.000–00:00.867 · live action + code / editor overlays (subtitles); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_001](shots/shot_001.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame left, three-quarter front; lighting ratio about 1.4:1 (0.5 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/bottom): puta / bronze

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 47%, AI-generated video 30%, 3D render 13% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.20, 234 colours, 13% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (96% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Temporal noise 0.95, 42% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

<details class="ref"><summary>#2 00:00.867–00:03.067 · live action + code / editor overlays (subtitles); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_002](shots/shot_002.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/bottom): adragon's / a dragon's / and / the emperor,

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 50%, AI-generated video 29%, 3D render 11% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.22, 160 colours, 14% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (96% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Temporal noise 1.01, 42% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

<details class="ref"><summary>#3 00:03.067–00:03.433 · live action + code / editor overlays (text labels); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_003](shots/shot_003.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.2 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/bottom): the emperor,
- Text track (text/middle): N

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 43%, AI-generated video 35%, 3D render 11% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.21, 192 colours, 11% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (96% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Platform transcode (YouTube) has compressed the sensor noise away, but the file and this shot are native 30fps with no 24fps-source duplicate frames: counted as phone footage

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

<details class="ref"><summary>#4 00:03.433–00:03.967 · live action + code / editor overlays (text labels); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_004](shots/shot_004.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.0:1 (0.0 stops); soft light (almost no lit / shadow edge)
- Text track (text/bottom): this ever
- Text track (text/middle): 00

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 50%, AI-generated video 29%, 3D render 11% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.19, 121 colours, 12% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (96% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Temporal noise 1.04, 39% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

<details class="ref"><summary>#5 00:03.967–00:07.400 · live action + code / editor overlays (subtitles, text labels); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_005](shots/shot_005.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame left, three-quarter front; lighting ratio about 1.4:1 (0.4 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/bottom): out / run. / The whole court / burst
- Text track (text/middle): 二
- Text track (text/middle): X

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 53%, AI-generated video 24%, 3D render 13% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.27, 235 colours, 9% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (96% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Temporal noise 1.42, 22% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

<details class="ref"><summary>#6 00:07.400–00:13.500 · live action + code / editor overlays (subtitles); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_006](shots/shot_006.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.3:1 (0.4 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/bottom): there / eight / dragons / around

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 54%, AI-generated video 24%, 3D render 12% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.37, 192 colours, 14% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (96% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Temporal noise 1.26, 25% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

<details class="ref"><summary>#7 00:13.500–00:17.833 · live action + code / editor overlays (subtitles, text labels); brings in real material (live footage)</summary>

![shot_007](shots/shot_007.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); backlit / background brighter than subject; key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.2 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/bottom): the emperor / biggest / army / in the world,
- Text track (text/bottom): X
- Text track (text/bottom): 口

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 61%, AI-generated video 22%, 3D render 8% (deterministic)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.55, 207 colours, 10% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (96% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Temporal noise 1.51, 15% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#8 00:17.833–00:18.967 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_008](shots/shot_008.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.2 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/bottom): later, / a ball

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 64%, AI-generated video 23%, 3D render 3% (deterministic)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.66, 250 colours, 5% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (96% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Temporal noise 1.07, 33% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#9 00:18.967–00:22.600 · live action + code / editor overlays (subtitles, text labels); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_009](shots/shot_009.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.2 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/bottom): but / nothing / happened. / ripple
- Text track (text/middle): 00

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 54%, AI-generated video 23%, 3D render 12% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.33, 198 colours, 10% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (96% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Temporal noise 1.51, 19% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

<details class="ref"><summary>#10 00:22.600–00:24.033 · live action + code / editor overlays (subtitles, styled text); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_010](shots/shot_010.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.4:1 (0.5 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/bottom): even / harder. / The Emperor
- Text track (text/middle): LB

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 48%, AI-generated video 23%, 3D render 17% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.33, 253 colours, 10% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (96% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Temporal noise 1.14, 31% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

<details class="ref"><summary>#11 00:24.033–00:26.867 · live action + code / editor overlays (subtitles); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_011](shots/shot_011.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium shot; moving camera (gimbal / handheld pan); coloured ambient light (RGB lights / neon); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.3 stops); medium-soft
- Text track (subtitle/bottom): called / the world's / expensive / and
- Text track (text/middle): X

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 48%, AI-generated video 26%, 3D render 15% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.49, 237 colours, 8% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (96% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Temporal noise 0.95, 40% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

<details class="ref"><summary>#12 00:26.867–00:29.700 · live action + code / editor overlays (subtitles); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_012](shots/shot_012.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.2 stops); medium-soft
- Text track (subtitle/bottom): the / outof / the city / jar

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 48%, 3D render 19%, AI-generated video 19% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.49, 256 colours, 4% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (96% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Temporal noise 1.46, 21% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

<details class="ref"><summary>#13 00:29.700–00:31.833 · live action + code / editor overlays (subtitles); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_013](shots/shot_013.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); backlit / background brighter than subject; key light frame right, three-quarter front; lighting ratio about 1.7:1 (0.8 stops); hard light (sharp shadow edge)
- Text track (subtitle/bottom): dragged it / ousstide / the walls / and

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 31%, 3D render 29%, AI-generated video 26% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.12, 99 colours, 22% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (96% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Platform transcode (YouTube) has compressed the sensor noise away, but the file and this shot are native 30fps with no 24fps-source duplicate frames: counted as phone footage

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

<details class="ref"><summary>#14 00:31.833–00:33.066 · live action + code / editor overlays (subtitles, text labels); brings in real material (live footage)</summary>

![shot_014](shots/shot_014.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); coloured ambient light (RGB lights / neon); key light frame left, three-quarter front; lighting ratio about 1.4:1 (0.4 stops); unclear
- Text track (subtitle/bottom): there / Then / one
- Text track (text/middle): Z
- Text track (text/middle): Z
- Text track (text/middle): Z

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 14%, 3D render 5% (deterministic)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.85, 260 colours, 6% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (96% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Temporal noise 1.24, 30% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#15 00:33.066–00:37.166 · live action + code / editor overlays (styled text); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_015](shots/shot_015.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.3 stops); soft light (almost no lit / shadow edge)
- Text on objects in the scene (not subtitles): night,, a ball, then
- Text track (subtitle/bottom): night, / a ball / then / another.
- Text track (text/middle): Z
- Text track (text/middle): Z
- Text track (text/middle): Z

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 49%, AI-generated video 26%, 3D render 13% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.20, 228 colours, 15% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (96% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Temporal noise 1.07, 33% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

<details class="ref"><summary>#16 00:37.166–00:40.500 · live action + code / editor overlays (subtitles, text labels, styled text); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_016](shots/shot_016.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.3:1 (0.4 stops); hard light (sharp shadow edge)
- Text track (subtitle/bottom): city / screaming / everyone / et out'.
- Text track (text/bottom): U

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 48%, 3D render 20%, AI-generated video 17% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.57, 263 colours, 4% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (96% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Temporal noise 1.37, 26% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

<details class="ref"><summary>#17 00:40.500–00:43.633 · live action + code / editor overlays (subtitles); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_017](shots/shot_017.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.3:1 (0.4 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/bottom): Hey, / the toy / guy. / your frogs

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 31%, 3D render 28%, AI-generated video 25% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.32, 225 colours, 14% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (96% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Platform transcode (YouTube) has compressed the sensor noise away, but the file and this shot are native 30fps with no 24fps-source duplicate frames: counted as phone footage

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

<details class="ref"><summary>#18 00:43.633–00:46.066 · live action + code / editor overlays (subtitles); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_018](shots/shot_018.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.3:1 (0.4 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/bottom): him all / the way / back up / The next morning,

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 36%, AI-generated video 29%, 3D render 21% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.31, 275 colours, 10% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (96% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Platform transcode (YouTube) has compressed the sensor noise away, but the file and this shot are native 30fps with no 24fps-source duplicate frames: counted as phone footage

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

<details class="ref"><summary>#19 00:46.066–00:48.700 · live action + code / editor overlays (subtitles); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_019](shots/shot_019.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); backlit / background brighter than subject; key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.2 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/bottom): the palace / was a / pile of / rubble
- Text track (subtitle/middle): 0 / D

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 55%, AI-generated video 25%, 3D render 10% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.28, 165 colours, 12% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (96% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Temporal noise 1.25, 26% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

<details class="ref"><summary>#20 00:48.700–00:55.400 · live action + code / editor overlays (subtitles, text labels); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_020](shots/shot_020.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.2 stops); medium-soft
- Text track (subtitle/bottom): thejar / a heavy / pendulum / a rod
- Text track (text/middle): 00

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 45%, 3D render 21%, AI-generated video 21% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.18, 115 colours, 19% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (96% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Temporal noise 1.37, 23% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

<details class="ref"><summary>#21 00:55.400–00:58.400 · 3D render + code / editor overlays (subtitles)</summary>

![shot_021](shots/shot_021.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.2 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/bottom): snapped / dragons / open / and the

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 34%, live action 28%, AI-generated video 23% (deterministic)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (96% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Platform transcode (YouTube) has compressed the sensor noise away, but the file and this shot are native 30fps with no 24fps-source duplicate frames: counted as phone footage

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#22 00:58.400–01:04.833 · live action + code / editor overlays (subtitles); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_022](shots/shot_022.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.4:1 (0.5 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/bottom): ball / a nudge / far / All
- Text track (subtitle/middle): 1 / 一

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 58%, AI-generated video 25%, 3D render 7% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.35, 233 colours, 10% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (96% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Temporal noise 1.38, 22% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

### Metadata clues

- Encoder: `Lavf63.1.102`
- platform: YouTube

### Notes

- Deterministic forensics is reliable on motion, whole-frame pan/zoom, rendered texture and 24→30 fps conversion; telling live action from AI from 3D needs image reading (a VLM or an AI assistant's review), and a look at the frames yourself.
- Platform transcoding usually strips metadata; missing metadata proves nothing.
- The full data is in `breakdown.json`; the package for models starts at `VIDEO.md`.
