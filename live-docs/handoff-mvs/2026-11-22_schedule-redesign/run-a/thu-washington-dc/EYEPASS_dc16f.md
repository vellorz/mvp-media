# Owner's-eye pass (rule 378) on dc16f_2k.mp4 (69.6 s, 1440x2560, 30 fps)
Verifier: separate agent that did not build the video. Sources: the 24 contact sheets, 67 full-size 2K frames, and the detail crops and motion grids in `crops/`. Camera motion was measured with per-frame phase correlation.
Q1 nothing passes through anything · Q2 feet planted · Q3 travel takes steps · Q4 held objects can be named at a glance · Q5 tools used the way they work · Q6 structures planted and square · Q7 camera smooth · Q8 one steady shadow

| Shot | Time (s) | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 |
|---|---|---|---|---|---|---|---|---|---|
| S01 | 0.00-2.33 | yes | n/a | n/a | **NO** | **NO** | yes | yes | yes |
| S02 | 2.13-5.40 | yes | n/a | n/a | **NO** (minor) | yes | yes | yes | yes |
| S03 | 5.20-10.07 | yes | yes | n/a | n/a | n/a (reaching arm being re-rendered) | yes | yes | yes |
| S04 | 9.87-13.67 | yes | yes | yes (steps in at f303) | **NO** | yes | yes | yes | yes |
| S05 | 13.70-16.67 | yes | n/a | n/a | yes (letters) | yes | yes | yes | yes |
| S06 | 16.47-20.83 | yes | yes | yes (stride seen at f558, then hidden behind boxes) | yes (magazine) | yes | yes | yes | yes |
| S07 | 20.87-22.40 | yes | yes | **NO** | yes | **NO** (minor) | yes | yes | yes |
| S08 | 22.20-26.93 | yes | yes | n/a | yes (letter) | yes | yes | yes | yes |
| S09 | 26.73-29.73 | **NO** | yes | n/a | **NO** | yes | yes | yes | yes |
| S10 | 29.53-32.60 | yes | n/a | n/a | yes | **NO** | yes | yes | yes |
| S11 | 32.40-41.33 | yes | n/a | n/a | yes (letters, pipe) | yes | yes (the map tear is meant to happen) | yes (the whip-pan is fast but steady) | yes |
| S12 | 41.13-43.80 | yes | yes | yes (stride at f1248-1254, then behind the desk) | yes (letter, pie) | yes | yes | yes | yes |
| S13 | 43.60-46.33 | **NO** | n/a | n/a | **NO** | **NO** | yes | yes | **NO** |
| S14 | 46.37-47.93 | **NO** | n/a | n/a | **NO** | **NO** | yes | yes | n/a |
| S15 | 47.97-49.67 | yes | n/a | n/a | n/a | n/a | yes | yes | n/a |
| S16 | 49.47-53.27 | yes | yes | **NO** | **NO** | n/a | yes | yes | yes in this render (shadow blob being re-rendered) |
| S17 | 53.07-54.80 | yes | n/a | n/a | yes (envelope) | n/a | yes | yes | n/a |
| S18 | 54.60-57.73 | **NO** | n/a | n/a | **NO** | **NO** | yes | yes | yes |
| S19 | 57.53-63.07 | **NO** | yes | n/a | **NO** (minor) | yes | yes | yes | yes |
| S20 | 62.87-66.00 | yes | yes | n/a | **NO** (minor) | n/a | yes | yes | yes |
| S21 | 65.80-69.53 | yes | n/a | n/a | n/a | n/a | yes | yes (one small jump near f2022, can't see it by eye) | n/a |

## Every NO
| # | Time | Frame | Shot | Q | What is wrong | Fix |
|---|---|---|---|---|---|---|
| 1 | 0.5-2.0 s | f15-f60 | S01 | Q5 | Narration: "One woman wrote...". The quill stands upright in the inkwell and her hand floats beside the top of it. The tip never touches the paper and nothing moves along a line. This is the 18 s / 49 s complaint again. | re-render |
| 2 | 1.5 s | f45 | S01 | Q4 | The quill is a grey rod with a square white card taped round its middle. It reads as a stick with a flag, not a quill. | re-render (new quill prop) |
| 3 | 4.0-5.0 s | f120-f150 | S02 | Q4 | The thrown-away letters in the basket are drawn as white cloud puffs, not crumpled paper. Minor. | re-render |
| 4 | 10.5 s | f315 | S04 | Q4 | The mail carrier's right hand holds a beige egg or disc with a white dot. It can't be named (coin? potato?). The beige rock-shaped heap on the floor at 11-12 s is also unclear as mail. | re-render |
| 5 | 20.9-22.4 s | f630-f666 | S07 | Q3 | The sheep crosses the desk from left to right with all four legs rigid. It glides without stepping. | re-render (walk cycle) |
| 6 | 21-22 s | f630-f660 | S07 | Q5 (minor) | The narration says "wrote Mary Had a Little Lamb" but the quill sits untouched in the inkwell. | re-render, or accept as a cutaway |
| 7 | 27.0-29.5 s | f810-f880 | S09 | Q1 | The grey bed of the printing press overlaps the newsboy's torso. His legs show underneath it, so he seems to stand inside the press. | re-render (move him clear of the press) |
| 8 | 27.0 s | f810 | S09 | Q4 | The white object at the newsboy's hip (two small rectangles, like spectacles) can't be named. At 28-29 s (f840-f870) the woman holds a white cloud puff that also can't be named. | re-render |
| 9 | 30.0-32.0 s | f900-f960 | S10 | Q5 | The narration says "wrote it, wrote it again". Her hand rests on the top of a quill standing in the inkwell, and the tip is not on the paper. | re-render |
| 10 | 44.0-46.0 s | f1320-f1380 | S13 | Q1/Q8 | Her body card ends in a hard rectangle sitting on the desk top. Dark rectangular bands sit either side of the torso, which look like the flat card's own shadow or backing. At 45.0 s it reads as a sticker in a box. | re-render |
| 11 | 45.5-46.0 s | f1365-f1380 | S13 | Q5/Q4 | The narration says "Not her" while she holds the top of a quill standing in the inkwell, not writing. At f1380 her left arm stretches straight off-frame to the left over the paper stack. | re-render |
| 12 | 46.4-47.9 s | f1395-f1437 | S14 | Q4/Q5/Q1 | Close-up of "writing" with no hand: a floating grey rod. The white "feather" card comes loose from the shaft and crosses it in an X (f1398-f1404), then spins round it. At 47.0 s it looks like two pens. Nobody holds it. This is the same as the owner's 18 s / 49 s complaint. | re-render (hand-held quill with a real feather, tip tracking the lines) |
| 13 | 49.5-53.3 s | f1490-f1597 | S16 | Q3 | The soldier moves from far down the street to level with the woman, with straight legs in every sampled frame. He glides forward. | re-render (walk cycle) |
| 14 | 50.5-52.5 s | f1515-f1578 | S16 | Q4 | The soldier's right hand holds a beige blob, the same mystery prop as #4. | re-render |
| 15 | 55.0-56.0 s | f1650-f1680 | S18 | Q4/Q5/Q1 | Lincoln's right hand holds a short red-and-black stub (stamp? pen cap?) whose end sinks into the paper stack. The real pen stands in the inkwell untouched. This is the owner's 55 s "extension to his hand" complaint, still present. | re-render (proper pen, tip on paper, signing motion) |
| 16 | 58-62 s | f1740-f1860 | S19 | Q1 | The front soldier's left hand grips a white plate edge-on, down against the front face of the table. The plate cuts into the tablecloth side. | re-render |
| 17 | 57.5-63 s | f1740-f1860 | S19 | Q4 (minor) | The orange oval stack in the bottom-left foreground (leaves? bread?) can't be named. The back soldier's goatee reads as a brown stick or fork in his mouth. Around f1800 the second soldier briefly shows a blank white back-of-head as his card turns. | re-render, or crop/blur in post (foreground only) |
| 18 | 65.5 s | f1965 | S20 | Q4 (minor) | Small white stick (fork?) in the striped man's right hand. It is too small to read. | post: none practical; re-render |

## Notes
- S03 (re-render in progress): the right arm at 6.5-7.0 s (f195-f210) stretches very long to the left, reaching for nothing. It is still visible in this cut.
- S16 (re-render in progress): in this cut each character has one soft blob shadow. I saw no doubled or long lamp shadow.
- Feet: every visible foot rests on the floor. I found no hovering or sinking.
- Camera: no jitter in S01-S20. S11 has a deliberate fast whip-pan, about 20 px per frame at 270 px width, and it is steady. The S21 pan slows smoothly; there is one measured spike at f2022 that I could not see in the frames.
- The same root problem appears in 6 shots (S01, S07, S10, S13, S14, S18): writing is shown as a quill parked in the inkwell, or a floating pen. One reusable "hand writes with quill" rig would fix all of them. None of this can be fixed in post.
