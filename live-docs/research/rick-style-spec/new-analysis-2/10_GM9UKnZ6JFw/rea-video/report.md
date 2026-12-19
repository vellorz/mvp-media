# How this video was made: 10_GM9UKnZ6JFw.mp4

**How it was made**: Mixed production: live action 95% + 3D render 5% (95% of the duration is live action or AI, to confirm: the platform transcode erased the noise evidence, needs a VLM pass or a human look at the frames)

- 0:59 · vertical 9:16 · 11 shots, 5.4s each on average
- Confidence 38%, based on: tool measurements
- ⚠️ **Nobody has looked at the picture yet**: live action / AI / 3D / code render come from pixel statistics only and are often wrong across the board after platform transcoding. Turn on a VLM or have an agent review the shots (`rea-video review`) before remaking from this report
- ⚠️ 14 points are uncertain, see “Open questions”

<!--mix-->

![storyboard](storyboard.jpg)

# Part one · Breakdown: how this video is built

## At a glance: picture, packaging, sound

Any short video splits into three layers: the picture, what is laid on top of it (subtitles, styled text, stickers), and the sound. Remake it one layer at a time.

| Layer | In this video | How to make it | Detail |
|---|---|---|---|
| **Picture** (base) | live action 9 shots, 3D render 2 shots | filmed in 4 scenes; AI in 2 generations | “Remake it yourself” |
| **Packaging** (on top) | subtitle, text, title, styled text | add in the editor: subtitles, styled text and stickers by the timeline | “Packaging layer” |
| **Sound** | voice（human recording）, music (152 BPM, to confirm), 12 distinct effects (23 hits) | voice: record it yourself; music: find a track with the same tempo and mood; effects: add from a library at the listed times | “Sound” |

## Content and structure

- No narrative line this time (what each shot is doing in the story needs AI image reading); the “Picture” column of the shot list is a start

**Script** (local speech recognition, unchecked; trust on-screen subtitles for names and homophones)

| Time | Who | Line | Delivery |
|---|---|---|---|
| 0.1–3.3s | narration | They buried a man alive with a bell tied to his finger you see, | measured: rate fast (4.4 words/s), wide pitch movement |
| 3.3–12.8s | narration | people were so scared of waking up in a coffin that graves came with a little bell on top tied by a string to the body's finger except when his bell starts ringing at two in the morning. | measured: rate fast (4.0 words/s), wide pitch movement, higher than this speaker's other lines |
| 12.9–16.8s | narration | The guy next door decides it's probably the wind, then it rings faster, | measured: rate normal (3.3 words/s), wide pitch movement |
| 16.8–21.6s | narration | and now the whole street is out on their porches going you go check, no, you go check, | measured: rate fast (3.7 words/s), wide pitch movement |
| 21.6–25.7s | narration | somebody drags the doctor out of bed and he goes, B's twitch, he's dead. | measured: rate fast (3.5 words/s), wide pitch movement |
| 25.7–28.9s | narration | I signed the paper myself, but his wife isn't on her porch, | measured: rate fast (3.8 words/s) |
| 28.9–34.4s | narration | she's sitting in the dark with a shovel by the door because she knows that ring three short, one long, | measured: rate fast (3.6 words/s), wide pitch movement, lower than this speaker's other lines |
| 34.4–39.9s | narration | the exact signal they practiced wait practiced Well he was never dead he owed money to half the town. | measured: rate fast (3.5 words/s), wide pitch movement |
| 40.0–44.7s | narration | So he faked his death and the second that bell rang, she was supposed to grab the shovel, | measured: rate fast (3.8 words/s), wide pitch movement, higher than this speaker's other lines |
| 44.7–50.5s | narration | dig him up and skip town with him instead she just sits there all night, listening to it ring fast, then slow, | measured: rate fast (3.8 words/s), wide pitch movement |
| 50.5–55.5s | narration | then once every few minutes until sunrise when it finally stops, you see with him in the ground. | measured: rate fast (3.6 words/s), wide pitch movement |
| 55.6–59.5s | narration | Every debt got buried right along with him and the house was all hers. | measured: rate fast (3.5 words/s), wide pitch movement, lower than this speaker's other lines |

## Shot list

Picture, Camera and Overlays are what is visible on screen; Made with and Material are the tools' inference, with the basis in the shot-by-shot appendix.

| # | Frames | Time | Length | Picture | Camera | Overlays | Made with (inferred) | Material (inferred) |
|---|---|---|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 | 3.3s | — | smooth move | subtitle | live action 58% | live footage (own footage or a film / drama clip, confirm by looking) |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:03.3 | 9.9s | — | smooth move | subtitle, text, title | live action 36% | live footage (own footage or a film / drama clip, confirm by looking) |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:13.2 | 8.8s | — | smooth move | subtitle, text | live action 39% | live footage (own footage or a film / drama clip, confirm by looking) |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:22.0 | 1.7s | — | smooth move | subtitle, styled text | 3D render 42% | rendered by the creator |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:23.7 | 3.5s | — | smooth move | subtitle, text | live action 33% | live footage (own footage or a film / drama clip, confirm by looking) |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:27.2 | 19.2s | — | smooth move | subtitle | live action 35% | live footage (own footage or a film / drama clip, confirm by looking) |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:46.4 | 1.4s | — | smooth move | subtitle | 3D render 44% | rendered by the creator |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:47.8 | 1.1s | — | smooth move | subtitle | live action 38% | live footage (own footage or a film / drama clip, confirm by looking) |
| 9 | ![#9](shots/shot_009_first.jpg) | 0:49.0 | 2.3s | — | smooth move | subtitle | live action 46% | live footage (own footage or a film / drama clip, confirm by looking) |
| 10 | ![#10](shots/shot_010_first.jpg) | 0:51.3 | 1.3s | — | smooth move | subtitle, text | live action 44% | live footage (own footage or a film / drama clip, confirm by looking) |
| 11 | ![#11](shots/shot_011_first.jpg) | 0:52.6 | 6.9s | — | smooth move | subtitle, text, styled text | live action 30% | live footage (own footage or a film / drama clip, confirm by looking) |

## Cast, scenes and props

- No cast extracted this time (needs AI image reading); shots where the face detector saw a face (person or character): #8, #9

## Camera and lighting

- Framing: shot size medium close-up 82%, close-up 18%; subject is the in-focus region (no face; shot size is an estimate)
- Camera: moving camera (gimbal / handheld pan) 100%; typical move push-in
- Lighting: soft frontal light (flat light). Key light frontal (from the camera side; both sides of the subject about equally bright), at subject height; lighting ratio about 1.1:1 (0.2 stops); medium-soft; colour temperature cool (daylight / cool-white LED); subject and background differ in colour temperature: mixed sources (e.g. warm lamp + cool window light / screen); background clearly blurred (shallow depth of field / portrait mode)
- Grade: natural (close to the original colours); high saturation, normal contrast, normal blacks, overall cool
- Format: handheld product shots (unboxing / selling / POV) (face as subject 0%, objects / hands as subject 100%, handheld 100%)

<details class="ref"><summary>Per-item measurements and image readings (6)</summary>

| Aspect | Item | Verdict | Sources |
|---|---|---|---|
| Framing | shot size | medium close-up | measured |
| Camera | camera support | moving camera (gimbal / handheld pan) | measured |
| Lighting | soft / hard | medium-soft | measured |
| Lighting | colour temperature | cool (daylight / cool-white LED) | measured |
| Grade | colour grade | natural (close to the original colours) | measured |
| Format | video format | handheld product shots (unboxing / selling / POV) | measured |

</details>

- Note: lighting ratio, soft / hard, colour temperature and shot size are measured on the subject's pixels (the face when there is one, otherwise the in-focus region, which is an estimate); platform transcodes crush the shadows, so hardness and fill read conservative; camera angle, light source, catchlight and rim light follow the image readers. Where measurement and readers disagree, both are listed.

## Packaging layer (subtitles / styled text / stickers / sound-effect hits)

- styled text ×4 (blue fill, multi-colour / gradient, tilted, orange fill): "S.HOLT 1849 - ", "PHYSIC TEETH", "MARYELLEN", "SELOVED"
- text label ×209 (1 of them follow an object): "buried", "a man", "alive", "a bell", "tied to", "S.HOLT 1849-18" …
- SFX hits on: text label in ×21, styled text in ×1
- Exports: `packaging/overlays.ass`, `packaging/timeline.json` (SRT is the subtitle timeline; ASS carries colour, outline, position and entrance animation, swap in the original font; timeline.json is the full timeline)

<details class="ref"><summary>text timeline (120 rows)</summary>

| Time | Kind | Text | Style | In / out | SFX |
|---|---|---|---|---|---|
| 0.00–0.10s | text label | buried | white text, black outline, line height 4.8% (about 93px) | hard out | — |
| 0.50–0.60s | text label | a man | white text, black outline, line height 4.8% (about 92px) | hard in / hard out | pop |
| 1.00–1.10s | text label | alive | white text, black outline, line height 5.1% (about 98px) | hard in / hard out | — |
| 1.40–1.60s | text label | a bell | white text, black outline, line height 4.9% (about 94px) | hard in / hard out | — |
| 2.00–2.10s | text label | tied to | white text, black outline, line height 5.5% (about 105px) | hard in / hard out | — |
| 2.50–2.60s | text label | S.HOLT ⏎ 1849-1894 | orange text, line height 2.8% (about 53px) | hard in / hard out | — |
| 2.50–2.60s | text label | finger. | white text, black outline, line height 6.7% (about 129px) | hard in / hard out | — |
| 3.00–3.60s | text label | S.HOLT | orange text, line height 3.1% (about 60px) | hard in / fade out | ding |
| 3.00–3.60s | text label | 1849-1894 | brown text, line height 3.0% (about 57px) | hard in / shrink out | — |
| 3.00–3.20s | text label | 'ee | white text, black outline, keywords highlighted in orange, line height 6.0% (about 116px) | hard in / hard out | — |
| 3.30–3.80s | text label | people | white text, black outline, line height 6.1% (about 117px) | type-on / hard out | — |
| 3.80–4.20s | text label | were so | white text, black outline, line height 3.8% (about 74px) | hard out | — |
| 4.00–4.10s | text label | S.HOLT ⏎ 1840-1894 | orange text, orange box, line height 1.3% (about 26px) | hard in / hard out | — |
| 4.50–5.10s | text label | S.HOLT | orange text, orange outline, orange box, line height 1.1% (about 22px) | hard in / fade out | — |
| 4.50–4.60s | text label | scared | white text, black outline, line height 5.6% (about 108px) | hard in / hard out | — |
| 4.80–5.20s | text label | upina | orange text, keywords highlighted in black, line height 8.8% (about 168px) | fade in / hard out | — |
| 5.40–6.00s | text label | coffin | black text, white outline, line height 5.9% (about 113px) | hard in / hard out | — |
| 6.00–6.10s | text label | Graves | white text, black outline, line height 4.8% (about 92px) | hard in / hard out | — |
| 6.10–6.60s | text label | came | white text, black outline, line height 4.5% (about 85px) | hard out | — |
| 6.80–7.30s | text label | bell | white text, black outline, line height 4.8% (about 93px) | fade out | — |
| 7.00–8.10s | text label | S. HOLT | orange text, line height 1.1% (about 21px) | fade in / hard out | — |
| 7.50–8.00s | text label | on top, | white text, black outline, line height 5.5% (about 107px) | hard in / fade out | — |
| 8.00–8.10s | text label | tied by | white text, black outline, line height 5.8% (about 111px) | hard in / hard out | — |
| 8.50–8.60s | text label | S.HOLT ⏎ 1849 ·1894 | blue text, line height 1.3% (about 26px) | hard in / hard out | — |
| 8.50–8.60s | text label | string | white text, black outline, line height 6.1% (about 117px) | hard in / hard out | — |
| 9.00–9.10s | text label | thed ies | white text, black outline, line height 5.2% (about 100px) | hard in / hard out | — |
| 9.50–10.00s | text label | finger. | white text, black outline, line height 5.9% (about 114px) | hard in | — |
| 10.00–10.10s | styled text | S.HOLT ⏎ 1849 - 1894 | blue text, keywords highlighted in blue, line height 3.8% (about 72px) | hard in / hard out | ding |
| 10.00–10.10s | text label | J.DOYLE | blue text, keywords highlighted in blue, line height 1.2% (about 22px) | hard in / hard out | — |
| 10.00–10.10s | text label | MARY ELLEN | blue text, line height 1.1% (about 21px) | hard in / hard out | — |
| 10.00–10.20s | text label | Except | white text, black outline, line height 5.9% (about 113px) | hard in / hard out | — |
| 10.50–10.60s | text label | S.HOLT | blue text, line height 2.6% (about 50px) | hard in / hard out | — |
| 10.50–10.60s | text label | MARYELLEN | blue text, keywords highlighted in blue, line height 1.0% (about 20px) | hard in / hard out | — |
| 10.50–10.60s | text label | J.DOYLE | blue text, line height 1.1% (about 21px) | hard in / hard out | — |
| 10.50–10.60s | text label | R.J.P. | blue text, line height 0.9% (about 17px) | hard in / hard out | — |
| 10.50–10.60s | text label | 1849 - 1894 | blue text, keywords highlighted in blue, line height 2.0% (about 39px) | hard in / hard out | — |
| 10.50–10.60s | text label | his | white text, black outline, line height 5.2% (about 100px) | hard in / hard out | — |
| 10.80–11.10s | text label | starts | white text, black outline, line height 5.1% (about 98px) | hard in / hard out | — |
| 11.00–11.60s | text label | MARY ELLE | blue text, keywords highlighted in blue, line height 1.0% (about 20px) | — | — |
| 11.00–12.10s | text label | S.HOLT ⏎ 1849 - 1894 | blue text, line height 2.3% (about 44px) | hard in / hard out (bounces / changes colour midway) | — |
| 11.40–11.70s | text label | attwo | white text, black outline, line height 5.4% (about 103px) | hard in / hard out | — |
| 11.50–11.60s | text label | BELOVED | blue text, line height 0.7% (about 13px) | hard in / hard out | — |
| 12.00–12.10s | text label | DOYLR | blue text, line height 1.1% (about 21px) | hard in / hard out | — |
| 12.00–12.10s | text label | MARYELLEN | blue text, keywords highlighted in blue, line height 1.0% (about 20px) | hard in / hard out | — |
| 12.00–12.10s | text label | BULOTED | blue text, keywords highlighted in blue, line height 0.8% (about 15px) | hard in / hard out | — |
| 12.00–12.10s | text label | the morning. | white text, black outline, blue box, line height 5.8% (about 111px) | hard in / hard out | — |
| 12.10–12.70s | text label | The guy | white text, black outline, blue box, line height 6.3% (about 122px) | hard in / hard out | — |
| 12.50–12.60s | text label | OLT ⏎ 1894 | blue text, blue outline, keywords highlighted in blue, line height 1.9% (about 36px) | hard in / hard out | ding |
| 12.70–13.10s | text label | next | white text, black outline, line height 5.1% (about 98px) | hard in / hard out | — |
| 12.90–13.20s | text label | LT | blue text, line height 1.8% (about 35px) | hard in / slide out | — |
| 12.90–13.20s | text label | 894 | blue text, line height 1.2% (about 24px) | hard in / fade out | — |
| 13.50–13.60s | text label | decdes | white text, black outline, orange box, line height 5.5% (about 107px) | hard in / hard out | — |
| 14.00–14.20s | text label | probably | white text, black outline, line height 6.0% (about 116px) | hard in | — |
| 14.50–15.20s | text label | Then it | white text, black outline, orange box, keywords highlighted in red, line height 5.3% (about 103px) | hard in / hard out | — |
| 15.40–15.70s | text label | rings | white text, black outline, line height 6.8% (about 131px) | hard in / hard out | — |
| 16.00–16.10s | text label | faster, | white text, black outline, line height 5.7% (about 109px) | hard in / hard out | — |
| 16.50–16.60s | text label | and | white text, black outline, line height 4.5% (about 85px) | hard in / hard out | — |
| 17.00–17.10s | text label | whole | white text, black outline, line height 5.2% (about 99px) | hard in / hard out | — |
| 17.50–18.00s | text label | street | white text, black outline, line height 5.1% (about 98px) | hard in / hard out | — |
| 18.00–18.10s | text label | n | blue text, bold, line height 0.8% (about 15px) | hard in / hard out | — |
| 18.00–18.20s | text label | on | white text, black outline, line height 4.1% (about 78px) | hard in / hard out | — |
| 18.40–19.00s | text label | porches | white text, black outline, line height 5.9% (about 114px) | hard in | — |
| 19.00–19.10s | text label | going. | white text, black outline, keywords highlighted in orange, line height 5.9% (about 113px) | hard in / hard out | — |
| 19.50–20.60s | text label | Yougo | white text, black outline, keywords highlighted in orange, line height 6.1% (about 117px) | fade in / fade out | — |
| 21.00–21.10s | text label | check. | white text, black outline, line height 5.0% (about 96px) | hard in / hard out | — |
| 21.50–21.60s | text label | Somebody | white text, black outline, red box, line height 6.2% (about 120px) | hard in / hard out | — |
| 22.00–22.10s | text label | A. H | brown text, orange outline, line height 3.5% (about 68px) | hard in / hard out | — |
| 22.00–22.10s | styled text | PHYSIC ⏎ TEETH | orange text, line height 2.5% (about 47px) | hard in / hard out | — |
| 22.00–22.10s | text label | drags | white text, black outline, line height 5.9% (about 113px) | hard in / hard out | — |
| 22.40–22.70s | text label | the doctor | white text, black outline, line height 5.2% (about 99px) | hard in / hard out | — |
| 22.80–23.50s | text label | out of bed | white text, black outline, keywords highlighted in blue, line height 5.0% (about 96px) | — | — |
| 23.50–24.10s | text label | goes, | black text, white outline, line height 5.0% (about 95px) | hard out | — |
| 24.20–24.90s | text label | twitch. | white text, black outline, line height 4.8% (about 92px) | fade in / hard out | — |
| 25.00–25.10s | text label | He's | white text, black outline, line height 5.5% (about 105px) | hard in / hard out | — |
| 25.50–25.60s | text label | 天 | grey text, orange outline, bold, line height 4.5% (about 87px) | hard in / hard out | pop |
| 25.50–25.60s | text label | I signed | white text, black outline, line height 5.8% (about 111px) | hard in / hard out | — |
| 26.00–26.60s | text label | CERTIFICATE | pink text, line height 1.8% (about 34px) | fade in | — |
| 26.00–26.60s | text label | I hereby certify the death of | red text, keywords highlighted in pink, line height 1.3% (about 25px) | type-on | — |
| 26.00–26.10s | text label | paper | white text, black outline, line height 5.3% (about 102px) | hard in / hard out | — |
| 26.30–26.90s | text label | myself, | white text, black outline, line height 6.6% (about 127px) | fade in | — |
| 26.40–26.60s | text label | S.HOLT | grey text, line height 2.3% (about 45px) | fade in / hard out | — |
| 26.50–26.60s | text label | OF DEATH | red text, bold, line height 1.3% (about 26px) | hard in / hard out | — |
| 26.50–26.60s | text label | Oct. 21, 1894 ⏎ A. Hale | red text, keywords highlighted in pink, line height 2.0% (about 38px) | hard in / hard out | — |
| 26.50–26.60s | text label | Dunning, Colorado | grey text, keywords highlighted in grey, line height 1.4% (about 27px) | hard in / hard out | — |
| 26.50–26.60s | text label | A. Hale, M.D. Coroner | red text, line height 1.6% (about 30px) | hard in / hard out | — |
| 26.50–26.60s | text label | TWENTYDOLLARS | grey text, line height 1.1% (about 21px) | hard in / hard out | — |
| 26.50–26.60s | text label | 20 | orange text, line height 1.7% (about 33px) | hard in / hard out | — |
| 26.50–26.60s | text label | ATES | orange text, line height 1.1% (about 21px) | hard in / hard out | — |
| 26.90–27.20s | text label | his wife | white text, black outline, orange box, line height 5.0% (about 96px) | hard in / hard out | — |
| 27.00–27.10s | text label | CERTIFICATE | white text, bold, line height 1.2% (about 24px) | hard in / hard out | — |
| 27.00–27.10s | text label | OFDEATH ⏎ S.HOLT | blue text, bold, line height 1.7% (about 33px) | hard in / hard out | — |
| 27.00–27.10s | text label | I hereby certify the deae | blue text, line height 1.0% (about 20px) | hard in / hard out | — |
| 27.00–27.10s | text label | Oct. 21, 1894 | white text, line height 1.6% (about 30px) | hard in / hard out | — |
| 27.50–27.60s | text label | NOTICN | blue text, line height 1.9% (about 36px) | hard in / hard out | ding |
| 27.50–27.60s | text label | $1,140 | blue text, blue box, line height 1.2% (about 24px) | hard in / hard out | — |
| 27.50–27.60s | text label | isn't | white text, black outline, line height 5.0% (about 96px) | hard in / hard out | — |
| 28.00–28.10s | text label | NOTICE | blue text, keywords highlighted in blue, line height 1.1% (about 21px) | hard in / hard out | — |
| 28.00–28.10s | text label | OFLIEN | blue text, keywords highlighted in blue, line height 1.1% (about 21px) | hard in / hard out | — |
| 28.00–28.10s | text label | $1,140 | blue text, keywords highlighted in blue, line height 1.5% (about 28px) | hard in / hard out | — |
| 28.00–28.10s | text label | DUNNING | blue text, keywords highlighted in blue, line height 0.8% (about 15px) | hard in / hard out | — |
| 28.00–28.10s | text label | SAVINGS BANK | blue text, keywords highlighted in blue, line height 1.2% (about 22px) | hard in / hard out | — |
| 28.00–28.60s | text label | porch. | white text, black outline, keywords highlighted in blue, line height 5.8% (about 111px) | fade in / fade out | — |
| 29.00–29.20s | text label | sitting | white text, black outline, keywords highlighted in purple, line height 5.9% (about 113px) | hard in / fade out | ding |
| 29.50–29.60s | text label | the dark | white text, black outline, line height 5.0% (about 96px) | hard in / hard out | — |
| 29.90–30.10s | text label | shovel | white text, black outline, line height 4.8% (about 92px) | hard out | — |
| 30.00–30.10s | text label | H | blue text, white outline, bold, line height 2.0% (about 39px) | hard in / hard out | — |
| 30.50–30.70s | text label | by the door | white text, black outline, line height 5.2% (about 99px) | hard in | — |
| 30.60–31.10s | text label | because | white text, black outline, line height 4.6% (about 89px) | hard out | — |
| 31.20–32.00s | text label | she knows | white text, black outline, line height 5.0% (about 96px) | fade in / hard out | — |
| 32.00–32.20s | text label | ring. | white text, black outline, line height 6.2% (about 120px) | hard in | ding |
| 32.50–32.60s | text label | Thre | white text, black outline, line height 6.6% (about 126px) | hard in / hard out | — |
| 32.90–33.20s | text label | short, | white text, black outline, line height 6.6% (about 126px) | hard in / hard out | — |
| 33.30–33.90s | text label | long. | white text, black outline, line height 6.8% (about 131px) | fade out | — |
| 34.00–34.10s | text label | exact | white text, black outline, line height 4.6% (about 89px) | hard in / hard out | — |
| 34.30–34.70s | text label | signal | white text, black outline, line height 5.7% (about 109px) | slide in | — |
| 35.00–36.60s | text label · follows an object | Practiced? | white text, black outline, keywords highlighted in blue, line height 5.0% (about 97px) | slide out | — |
| 35.50–35.60s | text label | Aug | blue text, line height 1.9% (about 36px) | hard in / hard out | — |
| 35.50–36.10s | text label | 28- | blue text, line height 2.0% (about 38px) | hard in / fade out | — |
| 35.50–35.60s | text label | 30- | blue text, line height 1.7% (about 33px) | hard in / hard out | — |
| 35.50–35.60s | text label | Jun 23- | blue text, line height 1.9% (about 37px) | hard in / hard out | — |

</details>

Remake: burn subtitles and styled text in with `packaging/overlays.ass` (ffmpeg -vf ass=overlays.ass), or rebuild them from timeline.json in CapCut / Remotion; stickers and GIFs need matching assets (meme / GIF libraries), crops are under packaging/.

## Sound

![audio](audio.png)

- loudness -17.0 dBFS, peak -2.1 dBFS; sound runs across cuts, laid in post as one bed (background changes 5.4dB at cuts vs 6.4dB within shots)
- Sources: Video type: live footage (location sound + music added in post) → voice: human recording; music: stock library music (leaning, to confirm); SFX: location sound

**Voice**

- 71% of the duration; pitch about 176.4Hz (gender unclear)
- Source: human recording (human recording 73%, TTS voice-over 20%, native dialogue from the AI video model 7%)
  - 95% of the picture is live footage: the voice is most likely location sound or a human voice-over
- Remake: record it yourself: phone or lavalier mic close to the mouth, in a quiet room; rewrite the lines from the script table
- Lines are in the script table under “Content and structure”

**Music**

- Tempo: 152.0 BPM (or 76.0/304.0); key A minor (confidence 0.825); 28% of the duration (0.0–57.5s); section changes at 28.5s, 35.5s, 49.0s, 53.0s; ending: ends_early
- Cuts vs beat: 0% of cuts land on a beat (chance: about 10%)
- Source: to confirm (stock library music 60%, AI-generated music 20%, well-known song 20%)
  - The music is a bed under the picture: in a regular video the bed usually comes from a stock library (prior)
  - The voice is speech / narration, not singing (sustained-pitch ratio 0.09): a regular "voice-over + music bed" video
  - Nothing about this track beyond the format prior and weak cues like the ending (no source heard, no platform music tag): source to confirm; an AI-generated bed cannot be told from a library bed here
  - How to confirm: Check the music tag on the original Douyin / Xiaohongshu / TikTok post: a song title → existing track; "original sound - @creator" → uploaded by the creator (for music videos, usually an AI song)
  - How to confirm: Run it through Shazam / ACRCloud or another song-ID service: a hit means an existing song
- Remake: The original track leans stock library music: search a library by BPM / mood / key for a similar track, or generate a royalty-free track in a similar style with AI

**Sound effects** (23 hits, 12 distinct sounds)

| Sound | Listen | Type | Times used | At | On screen |
|---|---|---|---|---|---|
| F1 | [listen](sfx/sfx_01.wav) | pop | 1 | 0.6s | text label "a man" appears |
| F2 | [listen](sfx/sfx_02.wav) | ding | 9 | 3.1s, 12.3s, 25.5s, 27.4s, 47.9s, 48.8s, 51.4s, 55.3s, 58.3s | text label "S.HOLT" appears; text label "OLT 1894" appears; text label "天" appears |
| F3 | [listen](sfx/sfx_03.wav) | ding | 4 | 9.9s, 28.8s, 46.0s, 52.5s | styled text "S.HOLT 1849 - 18" appears; text label "sitting" appears; text label "instead." appears |
| F4 | [listen](sfx/sfx_04.wav) | ding | 1 | 32.0s | text label "ring." appears |
| F5 | [listen](sfx/sfx_05.wav) | ding | 1 | 36.5s | text label "28" appears |
| F6 | [listen](sfx/sfx_06.wav) | pop | 1 | 37.1s | text label "hpo=" appears |
| F7 | [listen](sfx/sfx_07.wav) | ding | 1 | 38.4s | text label "NOTOE" appears |
| F8 | [listen](sfx/sfx_08.wav) | ding | 1 | 40.4s | text label "I hereby" appears |
| F9 | [listen](sfx/sfx_09.wav) | ding | 1 | 42.3s | text label "she was supposed" appears |
| F10 | [listen](sfx/sfx_10.wav) | pop | 1 | 44.3s | text label "and" appears |
| F11 | [listen](sfx/sfx_11.wav) | pop | 1 | 47.0s | — |
| F12 | [listen](sfx/sfx_12.wav) | click | 1 | 54.1s | text label "S. HOLT" appears |

- Remake: play each sound first (separated out, without voice or music), find one similar effect in the editor's library, and place it at every time listed under “At”

- Separated stems: `stems/original.wav` (original), `stems/vocals.wav` (dry voice), `stems/music.wav` (music + ambience), `stems/effects.wav` (effects track)
<!--stems-->

## Open questions

- The VLM did not run (No VLM; live action / AI / 3D are told apart from pixel statistics only, so confidence is limited. An agent that can see images: run rea-video review, look at each shot and merge with apply-review; otherwise configure a VLM (any OpenAI-compatible multimodal model, e.g. Gemini / GPT-4o / Doubao / Qwen-VL): set REA_VLM_BASE_URL, REA_VLM_API_KEY and REA_VLM_MODEL (several models comma-separated as fallbacks), then rerun with --vlm): live action / AI / 3D is decided by signal forensics alone; configure a multimodal model and rerun with --vlm, or have an agent review the frames
- Shot #1 (0.0–3.3s): live action at only 58% confidence, runner-up ai_video
- Shot #2 (3.3–13.2s): live action at only 36% confidence, runner-up ai_video
- Shot #3 (13.2–22.0s): live action at only 39% confidence, runner-up cg_3d
- Shot #4 (22.0–23.7s): 3D render at only 42% confidence, runner-up live_action
- Shot #5 (23.7–27.2s): live action at only 33% confidence, runner-up ai_video
- Shot #6 (27.2–46.4s): live action at only 35% confidence, runner-up cg_3d
- Shot #7 (46.4–47.8s): 3D render at only 44% confidence, runner-up live_action
- Shot #8 (47.8–49.0s): live action at only 38% confidence, runner-up ai_video
- Shot #9 (49.0–51.3s): live action at only 46% confidence, runner-up ai_video
- Shot #10 (51.3–52.6s): live action at only 44% confidence, runner-up cg_3d
- Shot #11 (52.6–59.5s): live action at only 30% confidence, runner-up ai_video
- No AI listened to the soundtrack: real voice versus TTS is inferred from the waveform; the effects were found on the separated effects track and their types are estimated from the sound. Play the stems and each effect under “Sound” to check
- music source to confirm: most likely stock library music (60%); how to check is under “Sound”

# Part two · Remake plan

> No video model chosen yet. How the AI shots are grouped, how long one call can be, whether the source can be fed as a reference and how prompts are written all differ by model, so this part is planned for the model you will use: tell the agent which model or platform (Seedance, Kling, Veo, Hailuo…); it looks the model up and runs `rea-video plan <folder> --model <model>` to fill this in.

## Remake it yourself: do it in this order

Copy the method and the rhythm, not the pictures: keep what each part does and fill it with your own content and material.

This is a tabletop / unboxing / product. Do the steps in this order; the detail for each is in the matching subsection below.

1. **Write the content**: replace the original's 12 lines with your own (script table under “Sound”); pictures follow the shot list
2. **Shoot**: 4 scenes, shoot each scene in one go; phone held vertical, mostly medium close-up; light: soft frontal light (flat light) — a large source from the camera side, almost no shadow on the subject: facing a window, a ring light, or a big softbox behind the camera, one large soft light straight above the desk / behind the camera (or two, symmetrical at 45°); grade: natural (close to the original colours) (setups under “Shoot”)
3. **AI shots**: 2 shots (3 s) to make with a video model. Pick the model first: tell the agent which one and it plans the stretches, inputs and prompts for it (`rea-video plan <folder> --model <model>`)
4. **Voice**: the original is human recording; record it yourself or use TTS; 12 lines with their pace in the script table under “Sound”
5. **Edit**: follow the order and lengths in the shot list; the original has 11 shots at 5.4s each; 9 transitions under “Edit”
6. **Subtitles and styled text**: timing and style under “Packaging layer”
7. **Music**: find a track at the same tempo and mood (source: to confirm, about 152 BPM, A minor)
8. **Sound effects**: 23; place similar ones from a library at the times under “Sound”
9. **Put it together and compare**: hand the shots you made to the agent; `rea-video remake` places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

### Shoot

Shoot every shot of one scene before moving to the next; within a scene, shoot the wider sizes first and the close-ups last so the lighting is set only once. Leave about 1s of handle at both ends of every take.

**S1**: shots #1, #2 (13.2s on screen)
- Lighting: soft frontal light (flat light), key light frontal, neutral (about 5000K)
- Setup medium close-up · moving camera (gimbal / handheld pan) · push-in: shots #1, 3.33s on screen, shoot about 5.3s
- Setup close-up · moving camera (gimbal / handheld pan) · push-in: shots #2, 9.87s on screen, shoot about 11.9s

**S2**: shots #3, #5, #6 (31.47s on screen)
- Lighting: soft frontal light (flat light), key light frontal, cool (daylight / cool-white LED)
- Setup medium close-up · moving camera (gimbal / handheld pan) · push-in: shots #3, #5, #6, 31.47s on screen, shoot about 37.5s

**S3**: shots #8–#10 (4.77s on screen)
- Lighting: soft frontal light (flat light), key light frontal, cool (daylight / cool-white LED)
- Setup medium close-up · moving camera (gimbal / handheld pan) · push-in: shots #8–#10, 4.77s on screen, shoot about 10.8s

**S4**: shots #11 (6.9s on screen)
- Lighting: high key (bright overall, almost no shadows), key light frontal, warm (about 3000–4000K)
- Setup medium close-up · moving camera (gimbal / handheld pan) · pull-out: shots #11, 6.9s on screen, shoot about 8.9s

Gear (inferred from the measured light):
- one large soft light straight above the desk / behind the camera (or two, symmetrical at 45°)
- white desk or white cards to bounce; shadows go lighter

### Edit

- Cut in the order and lengths of the shot list
- Rhythm: 10.1 cuts per minute, 6.26s average live-action shot; 4 camera set-up(s) / location(s); 1 jump cut(s) and 1 punch-in(s) within the same set-up; inserts (screenshots / screen recordings / cards / stock) take 5%; 33% of cuts land in pauses of the speech; transitions cut×1, dissolve×6, wipe×1, zoom transition×2

**Transitions**

| Time | Into shot | Transition |
|---|---|---|
| 3.2–3.5s | #2 | dissolve, 0.3s |
| 11.8–14.6s | #3 | zoom transition, 2.8s |
| 21.1–22.9s | #4 | wipe, 1.8s |
| 23.6–24.0s | #5 | dissolve, 0.4s |
| 25.8–28.7s | #6 | zoom transition, 2.8s |
| 47.8–48.1s | #8 | dissolve, 0.2s |
| 48.5–49.5s | #9 | dissolve, 1.0s |
| 51.1–51.5s | #10 | dissolve, 0.4s |
| 52.4–52.8s | #11 | dissolve, 0.4s |

## Appendix

### Shot by shot

Each shot has two parts: what is visible on screen, and how the tools infer it was made (with the basis); remake prompts last. Folded by default.

<details class="ref"><summary>#1 00:00.000–00:03.333 · live action + code / editor overlays (subtitles); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_001](shots/shot_001.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.2 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/bottom): buried / a man / alive / a bell
- Text track (subtitle/middle): S.HOLT / 1849-1894
- Text track (subtitle/middle): S.HOLT / 1841-148914

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 58%, AI-generated video 25%, 3D render 7% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.23, 145 colours, 11% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (95% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Temporal noise 2.04, 10% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

<details class="ref"><summary>#2 00:03.333–00:13.200 · live action + code / editor overlays (subtitles, text labels, title); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_002](shots/shot_002.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.0:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text on objects in the scene (not subtitles): S.HOLT, 1849-1894, J.DOYLE, S. HOLT
- Text track (subtitle/bottom): people / were so / scared / upina
- Text track (subtitle/middle): S.HOLT / 1849-1894 / J.DOYLE / MARYELLEN
- Text track (subtitle/middle): S.HOLT / 1840-1894
- Text track (subtitle/middle): S.HOLT / S. HOLT / J.DOYLE / MARY ELLEN

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 36%, AI-generated video 26%, screen recording / screenshot 12% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - OCR reads 5 lines of small text: the frame holds a UI / document screenshot
  - Photographic texture: noise σ=0.26, 223 colours, 10% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (95% of the duration): typical of straight-from-phone footage, generators mostly output 24fps

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

<details class="ref"><summary>#3 00:13.200–00:22.000 · live action + code / editor overlays (subtitles, text labels); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_003](shots/shot_003.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/bottom): decdes / probably / the wind. / Then it
- Text track (text/middle): n

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 39%, 3D render 26%, AI-generated video 19% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.17, 252 colours, 14% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (95% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Temporal noise 1.27, 27% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

<details class="ref"><summary>#4 00:22.000–00:23.733 · 3D render + code / editor overlays (subtitles, styled text)</summary>

![shot_004](shots/shot_004.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.3 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/bottom): drags / the doctor / out of bed / goes,
- Text track (subtitle/middle): PHYSIC / TEETH
- Text track (title/top): A. H

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 42%, live action 24%, AI-generated video 16% (deterministic)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (95% of the duration): typical of straight-from-phone footage, generators mostly output 24fps

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#5 00:23.733–00:27.200 · live action + code / editor overlays (subtitles, text labels); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_005](shots/shot_005.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.2 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/bottom): Bodies / twitch. / He's / I signed
- Text track (text/middle): 天
- Text track (subtitle/middle): CERTIFICATE / OF DEATH / I hereby certify the death of / S.HOLT
- Text track (subtitle/middle): Oct. 21, 1894 / Dunning, Colorado / A. Hale / A. Hale, M.D. Coroner

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 33%, AI-generated video 27%, 3D render 23% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.20, 272 colours, 12% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (95% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Platform transcode (YouTube) has compressed the sensor noise away, but the file and this shot are native 30fps with no 24fps-source duplicate frames: counted as phone footage

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

<details class="ref"><summary>#6 00:27.200–00:46.400 · live action + code / editor overlays (subtitles); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_006](shots/shot_006.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.3 stops); medium-soft
- Text on objects in the scene (not subtitles): Jun 23-, 30, 23, A. Hale, M.D. Coroner, DUNNING, COLO
- Text track (subtitle/bottom): isn't / porch. / sitting / the dark
- Text track (subtitle/bottom): Jun 23- / 30 / 23 / Oct. 21, 1894
- Text track (subtitle/bottom): A. Hale, M.D. Coroner / DUNNING / COLO / TWENTYDOLLARS
- Text track (subtitle/bottom): 20 / UNITED STATE

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 35%, 3D render 28%, AI-generated video 17% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (95% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Temporal noise 1.21, 27% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

<details class="ref"><summary>#7 00:46.400–00:47.833 · 3D render + code / editor overlays (subtitles)</summary>

![shot_007](shots/shot_007.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.3:1 (0.4 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/bottom): just / there / all night

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 44%, live action 26%, AI-generated video 13% (deterministic)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (95% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Temporal noise 1.33, 27% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#8 00:47.833–00:48.967 · live action + code / editor overlays (subtitles); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_008](shots/shot_008.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.3:1 (0.3 stops); medium-soft
- Text track (subtitle/bottom): listening / ring

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 39%, AI-generated video 28%, 3D render 21% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.18, 194 colours, 14% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (95% of the duration): typical of straight-from-phone footage, generators mostly output 24fps

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

<details class="ref"><summary>#9 00:48.967–00:51.300 · live action + code / editor overlays (subtitles); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_009](shots/shot_009.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.3:1 (0.3 stops); medium-soft
- Text track (subtitle/bottom): fast / slow / then / every

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 46%, AI-generated video 34%, 3D render 10% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.20, 129 colours, 11% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (95% of the duration): typical of straight-from-phone footage, generators mostly output 24fps

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

<details class="ref"><summary>#10 00:51.300–00:52.600 · live action + code / editor overlays (subtitles, text labels); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_010](shots/shot_010.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 2.1:1 (1.1 stops); hard light (sharp shadow edge)
- Text track (subtitle/bottom): until / sunrise / when it / S. HOLT
- Text track (text/middle): H
- Text track (text/middle): MARY ELI

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 44%, 3D render 23%, AI-generated video 20% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.16, 98 colours, 18% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (95% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Temporal noise 1.78, 15% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

<details class="ref"><summary>#11 00:52.600–00:59.500 · live action + code / editor overlays (subtitles, text labels, styled text); brings in real material (live footage (own footage or a film / drama clip, confirm by looking))</summary>

![shot_011](shots/shot_011.jpg)

**Visible on screen** (check against the frames)
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); high key (bright overall, almost no shadows); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); medium-soft
- Text track (subtitle/bottom): finally / S. HOLT / 1849 - 1894 / 'toops
- Text track (text/bottom): AEITA TRA
- Text track (subtitle/middle): RY ELLEN / BELOVED / RYBLLEN / BRLOVAD
- Text track (subtitle/middle): S. HOLT / 1849-1894 / LO.U. / .DOYL

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 30%, AI-generated video 19%, screen recording / screenshot 18% (deterministic)
- Material: the user's real material (own footage or a film / drama clip, confirm by looking): live footage (own footage or a film / drama clip, confirm by looking)
- Basis (tool measurements, not necessarily visible to the eye):
  - OCR reads 5 lines of small text: the frame holds a UI / document screenshot
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (95% of the duration): typical of straight-from-phone footage, generators mostly output 24fps
  - Temporal noise 0.93, 38% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); only fall back to AI image-to-video (first frame as reference) when a shoot is not possible; real material the user must supply: live footage (own footage or a film / drama clip, confirm by looking) (whole frame)

</details>

### Metadata clues

- Encoder: `Lavf63.1.102`
- platform: YouTube

### Notes

- Deterministic forensics is reliable on motion, whole-frame pan/zoom, rendered texture and 24→30 fps conversion; telling live action from AI from 3D needs image reading (a VLM or an AI assistant's review), and a look at the frames yourself.
- Platform transcoding usually strips metadata; missing metadata proves nothing.
- The full data is in `breakdown.json`; the package for models starts at `VIDEO.md`.
