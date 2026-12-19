# Frame log: #14 14_VS1Z_Q-Klt8, "The Ancient Jar That Warned an Empire" (35,154,460 views). Frames 390-778

- Video: 1080x1920, 30 fps, 1945 f. Range: f390-f778 = 389 frames (t 12.97-25.90 s). Template: frame-by-frame_v3. Definitions: definitions_v3_2026-11-20 (with amendments v3.1 and v3.2).
- **All 389 frames viewed.** Every frame was seen on the every-frame sheets. The fast parts were also checked one frame at a time on strips (listed below).
- **Sheets opened, in order (19):** sheet_f0361-0384 (context), f0385-0408, f0409-0432, f0433-0456, f0457-0480, f0481-0504, f0505-0528, f0529-0552, f0553-0576, f0577-0600, f0601-0624, f0625-0648, f0649-0672, f0673-0696, f0697-0720, f0721-0744, f0745-0768, f0769-0792, f0793-0816 (context).
- **Strips and single frames opened (all in /root/work/zoom/, prefix 14_f0390_):**
  - rea-video tiles 605-619 (3 files).
  - Strips: 531-544, 589-610, 558-581, 566-597 (face), 538-553 (time-lapse), 616-631 (fly), 641-680 (face), 694-717 (fall), 679-720, 721-778 (face).
  - Tracking crops of the emperor: 420-451, 452-491, 492-533. Gridded crops of S1: f412, f440, f465, f510.
  - Full-res crops: f565+f572, f744 (gridded), f585 (gridded), f690 (gridded), f540-552 (dragons), f574 arm (zoomed), f744 arm (zoomed), f680-695 (courtiers).
  - Head-crop mosaic 735-778.
- **Tools.** Python, cv2 and PIL. Per-frame difference with the caption band masked. Blend-weight fits for joins: least squares of F = A + a(B-A) on 135x240 blurred frames. camA.csv speed computed per definitions s.5 and amendment v3.1 (threshold 0.05 % W/f; ease = best template fit). Pyramidal LK per-layer flow. White-fill head boxes, which give H = width of the fill bounding box at 1080. Colour-run outline scans. HSV ball tracker for the fall fit. 9-patch Laplacian and Canny. k-means palette.
- `/root/work/out/14_VS1Z_Q-Klt8/VIDEO.md` **does not exist** (that folder has only shots/ and stems/). The shot-boundary comparison was skipped. breakdown.json was not read. The older frame log under ../frame-logs/ was not read.
- Narration words came from transcripts/txt/14_VS1Z_Q-Klt8.words.tsv. Note: the ASR has "mind." at 21.76 s, but the caption reads "wine." (f654). This is an ASR error, not a caption error. The bowl of wine is on screen.

## Shot table (shot = footage between joins; first/last frame include the blended frames of the joins)

| shot | frames | dur f / s | content | join in | join out |
|---|---|---|---|---|---|
| S0 | (<390)-410 | in range 21 f | jar with dragon heads and bronze frog statues; camera ends a crane/tilt down onto a frog | (before range) | J1 dissolve 404-410 |
| S1 | 404-540 | 137 f / 4.57 s | emperor on a sunny balcony; crane-over reveal of the massed army, then a return to the emperor | J1 | J2 dissolve 534-540 |
| S2 | 534-616 | 83 f / 2.77 s | hall, "Weeks later" time-lapse; official asleep by the jar; ball falls into a frog; he jolts awake; crash push to the frog | J2 | J3 match dissolve 612-616 |
| S3 | 612-680 | 69 f / 2.30 s | wine-bowl CU with the emperor's face reflected; fly lands; 9.6x pull-out to the emperor on his throne | J3 | J4 dissolve 674-680 |
| S4 | 674-726 | 53 f / 1.77 s | courtiers at a banquet table laughing; one falls off the bench backward | J4 | J5 match dissolve 721-726 |
| S5 | 721-(beyond 778) | in range 58 f | emperor on throne: cry-laugh, then stern, lean, mouths "the world's most expensive toy" | J5 | after range (dissolve starts ~806, sheet f0793-0816) |

### Joins (blend fit, 3-97 % weight rule)

| # | first-last blended | len f | type | weight curve (measured) | bridge | auto csv |
|---|---|---|---|---|---|---|
| J1 | 404-410 | 7 | dissolve | 404 .08, 405 .16, 406 .33, 407 .49, 408 .65, 409 .80, 410 .90, 411 .97 | none (frog/jar to emperor; no shape at the same spot) | 403/6: **confirmed** (start +1) |
| J2 | 534-540 | 7 | dissolve | 534 .10, 535 .20, 536 .37, 537 .55, 538 .71, 539 .86, 540 .93 (fit residual rises after 540 from time-lapse motion) | standing robed figure to standing robed figure (emperor x55 % W to official x30 % W, loose) | 535/4: **confirmed** (start -1, length 7 not 4) |
| J3 | 612-616 | 5 | match dissolve | by eye on the 605-619 tiles: 611 clean frog, 612 first bowl ghost, 616 last frog ghost, 617 clean. Fit unusable because the crash push runs through it. | frog's round open mouth with the gold ball, to the round wine bowl with the emperor's pink reflection; both centred ~50 % W, ~47 % H (same spot within ~5 %) | **missed by auto: added** |
| J4 | 674-680 | 7 | dissolve | 674 .04, 675 .11, 676 .27, 677 .44, 678 .64, 679 .81, 680 .94 | emperor's round white head to the row of round white courtier heads at a similar height (partial) | 676/8: **confirmed** (start -2) |
| J5 | 721-726 | 6 | match dissolve | 721 .12, 722 .25, 723 .44, 724 .63, 725 .81, 726 .94, 727 .97 | laughing courtier heads to the emperor's laughing head; the cry-laugh expression is carried across the join | 719/6: **confirmed** (start +2) |

- Auto candidates rejected: none in range. Added: J3 (f612).
- Not joins: the crash push 588-611 and the 1-frame jolt at f570 were checked frame by frame (589-610 and 558-581 strips). They are continuous footage.
- Join placement against words:
  - J1 at "But" (f401) / "the" (f405).
  - J2 at "Weeks" (f530), within 4 f.
  - J3 on "Not" (f610).
  - J4 on "Now" (f668) + 6 f.
  - J5 on "The" (f724).
- The caption stays on top at full opacity through all 5 dissolves ("But", "Weeks", "Not", "Now", "harder."/"The Emperor").

---
## S0 (in range 390-410). Tail of the jar shot
0. **Timing.** In range 390-403 clean, 404-410 blending out (J1). Shot started before f390 (complete_in_range false).
1. **Camera.**
   - One move: 390-403, compound tilt-down/crane-down tail with a slight pull-out. Size: ty -12.5 % W, scale 0.966.
   - Ease-out: camA speed 2.29 at f391, 0.80 at f396, 0.23 at f403 (% W/f). The move is still moving when the dissolve starts.
   - Locked: nothing. The jar slides up out of frame while the frog statue grows.
   - Hold frames 0, moving 21.
   - Parallax: n/a (tilt).
   - Lens: low camera, about frog height, wide feel. The frog is sharp. Far throne-room BG is soft.
2. **Characters.** None (frog statues are props).
3. **Actions.** None. Bronze frog statue static.
4. **Faces.** n/a.
5. **Assets.** None moving (statues static).
6. **Graphic style.**
   - True 3D set: CG jar (grey, soft spec), gold 3D dragon heads, 3D frog statues with soft AO.
   - Palette at f397: #403E4D 47 %, #1B1D34 29 %, #7F6957 12 %, #513424 10 %, #C2AD8E 3 %.
   - Grade at f397: luma 0.25, sat 0.35, p2 0.084, p98 0.65 (dark interior; below the v1.0 band, inside the m.4 dark-scene band).
   - Lighting: warm key from top left; navy carpet.
   - Set-edge lines: none seen on the jar or frog (3D props, no toon outline).
7. **Captions.**
   - "mouth." on 388 (VO "mouth." f388, offset 0), off 398, dwell 11.
   - "But" 399-404 (VO f401, offset -2), dwell 6.
   - Hard swaps, no pop.
8. **Picture events.** 404 ambience change into the dissolve [picture only].
9. **Visual change.** Camera continuous; caption swaps 399, 405.
- **Vocabulary:**
  - T/LM: see captions.
  - C: cool navy/grey + gold accent.
  - S: 3D props without ink.
  - CL: frog at centre-bottom, jar fills frame.
  - DL: soft BG, AO under frog.
  - CM: tilt/crane down, ease-out.
  - MD: ease-out into dissolve.
  - CH: none.
  - IA: true 3D hero props.
  - AV: dissolve on "But".

## S1 (404-540). Emperor on the balcony, army reveal and return
0. **Timing.** 404-540 = 137 f / 4.57 s. In: J1 dissolve 404-410 (7 f, no bridge). Out: J2 dissolve 534-540 (7 f, figure-to-figure loose bridge).
1. **Camera.**
   - **M1, 408-463, compound "crane up + tilt down" pivot reveal.**
     - Foreground and background move in **opposite** directions. The emperor's head-fill box goes from top y 779 (f410) to 1768 (f463), centre y 934 to 1822: **down 82 % W**. The head shrinks 333 px to 139 px (**0.42x**). The far city/mountains move **up** ~43-50 % W (LK on the top band: -25.4 % W 412-440, -17.7 % W 440-465; camA 420-463 ty -43.6 % W, scale 0.893).
     - Ease-in-out. Head steps per frame: 12, 16, 18, 20, 24, 27, 29, 32 px over 410-419 (accelerating). camA peak 1.35 % W/f at f436. Head steps at 455-463 are ≤1 px/f (decelerating).
     - The move starts inside the dissolve: J1 ends 410, motion visible from 408. camA 408-419 reads +ty because its majority features are the FG until f420. This is a layer switch in the tracker, not a camera reversal.
   - **Turnaround hold 463-465** (camA 0.034-0.097, head moves ≤1 px/f).
   - **M2, 466-522, crane down + tilt up back onto the emperor.** camA ty +34.1 % W, scale 1.155. Ease-in-out: template fit error 0.039, peak f494 (p = 0.49), speed at 10/50/90 % = 0.47 / 1.12 / 1.03. Head grows 141 px (f465) to 280 px (f530), ending at **85 % of the starting head size**: a slightly wider MS than the start.
   - **M3, 523-540, push-in drift into the dissolve.** Scale 1.034, ~0.15 % W/f, linear.
   - Locked: nothing.
   - Follow: M2 lands the emperor back at x 50-55 % W, head top y 896-904.
   - Hold frames 3 (f464, 523, 540), moving 134.
   - Depth layers 4: blurred FG banner and planter (left), balcony + emperor + statue, plaza + army, city + mountains + sky.
   - Parallax: |FG| 82 % W vs |BG| ~45 % W, ratio about 1.8, **opposite signs**. This is a crane/tilt, so the definition s.6 ratio is n/a (JSON null).
   - Lens: normal-wide.
   - DOF: FG banner heavily blurred (Laplacian at the 20/15 patch = 153); army and city sharp.
   - Slight aerial haze on the mountains.
2. **Character: EMP, emperor.** Full sheet at the end. In S1 the measure frame is f530: H = 280 px (26 % W, MS).
3. **Actions (EMP):**
   - **Point, 428-431, snap.** The arm swings out from the robe to his right toward the army, on "biggest" (word f429). Anticipation 0, travel 3, overshoot 0, settle 0. Elbow approx 120 degrees [uncertain]. Curved noodle arm with a dark round fist.
   - **Arm down, 467-470, snap**, with a face swap at 470.
   - **Fist to belt, 513-516, snap**, on "a jar." (f512).
   - Holds (body unchanged): 405-427 (23 f, face constant), 431-467 (37 f, smug face), 470-512 (43 f, face swap ~495 [uncertain]), 516-533 (18 f, face squint 522-523 [uncertain]).
   - No locomotion.
   - Squash/stretch: none. Smear: none.
4. **Faces (EMP):**
   - 405 stern half-lid frown.
   - 428 smug closed eyes.
   - 470 stern open eyes.
   - 495 skeptical raised brow [uncertain].
   - 522 squint [uncertain].
   - 524 stern half-lid.
   - No blink measured. No lip-sync.
5. **Assets.**
   - Army crowd: static in every sheet. In the camera's near-still frames 463-466 the plaza diff (7.9-10.2 levels) is the same size as the balcony diff, so no crowd cycle is shown [uncertain].
   - Banners and flags: no own motion seen.
   - Statue: static.
6. **Graphic style.**
   - Painted 2.5D/3D set: balustrade with drawn stone joints; huge army of tiny drawn soldiers in blocks; castle with red banners; mountains as painted cards; flat cartoon clouds on a gradient sky.
   - Palette at f470: #D6DBE3 31 %, #BCB5B9 27 %, #724B53 18 %, #92838B 13 %, #442B2E 10 %.
   - Grade at f470: luma 0.62, sat 0.19, p2 0.147, p98 0.93 (bright, desaturated day).
   - Surface detail: Laplacian median 1596 over the 9 grid patches (crowd and city texture dominate), Canny 5-34 %.
   - Set lines: thin dark lines on the balustrade and stone (~2-3 px) [visual].
   - Lighting: soft daylight, no hard shadows.
   - Bloom/haze: light haze on far peaks.
   - In-world lettering: none.
   - FX: none.
7. **Captions** (on-off, dwell, VO frame, offset):
   - "the emperor" 405-420 (16, VO 405, 0)
   - "had the" 421-427 (7, 421, 0)
   - "biggest" 428-442 (15, 429, -1)
   - "army" 443-450 (8, 443, 0)
   - "in the world," 451-469 (19, 449, +2)
   - "and" 470-475 (6, 472, -2)
   - "he wasn't" 476-487 (12, 476, 0)
   - "about" 488-496 (9, 488, 0)
   - "to run" 497-506 (10, 497, 0)
   - "from" 507-512 (6, 507, 0)
   - "a jar." 513-529 (17, 512, +1)
   - "Weeks" 530-539 (10, 530, 0)
   - All hard swaps, single line, centred. Measured at f760 in S5: baseline y 1376 (71.67 % H), ascender height 53 px. This matches the guide.
8. **Picture events:** 420 army reveal accelerates (whoosh/crowd); 466 swing back [picture only].
9. **Change log:**
   - camera: 408 start, 463 end, 466 start, 522/523 change.
   - pose: 428, 467, 513.
   - face: 428, 470, 495, 522, 524.
   - text: 12.
- **Vocabulary:**
  - T: caption only.
  - C: pastel day, red/purple accents.
  - S: thin set lines, monoline characters.
  - CL: emperor centre-right; army leading line (red carpet) to the gate on the centre axis.
  - DL: FG blur, haze.
  - CM: crane-over pivot and return.
  - MD: ease-in-out both ways, 2-3 f turnaround.
  - CH: emperor stern/smug.
  - IA: crowd as a painted texture.
  - AV: reveal on "biggest army".

## S2 (534-616). "Weeks later": official asleep, ball drop, wake, crash push
0. **Timing.** 534-616 = 83 f / 2.77 s. In: J2 (534-540). Out: J3 match dissolve 612-616, 5 f, bridge frog mouth + ball to wine bowl.
1. **Camera:**
   - **542-569: push-in drift**, scale 1.036, pan tx -1.5 % W, 0.05-0.14 % W/f, linear. The servant at right is revealed by the drift, not by walking in.
   - **570-576: impact jolt.** camA scale **1.034 on the single frame f570** (speed 1.79), then 0.993, 0.994, 0.995, 0.996, 0.997, 0.998 back over 571-576. A 1-frame punch-in with a 6-f ease-back, exactly on the ball impact.
   - **577-587: still**, 11 f (camA < 0.05 at 578-587). Longest camera hold in the range: 10 f, f578-587.
   - **588-616: crash push-in + crane down to the frog.** Scale 4.87 over 588-611, ty -78.6 % W. Speed 0.08 (588), 0.77 (592), 2.65 (596), 5.17 (600), **10.5 peak f604-605**, 7.86 (608), 4.44 (611), 1.3-2.2 (614-616). Ease-in to the peak, then decelerates into the match dissolve, so the whole move is ease-in-out. It starts 7 f before "happened." (f595) and lands on the frog with the ball as "Not" starts (f610).
   - Follows: the gold ball / frog mouth, held at ~50 % W.
   - Hold 12 f, moving 71.
   - Depth: 3 layers (FG frog statues and official, MG jar and servant, BG hall, throne and pillars). Parallax n/a (no pan ≥ 8 f).
   - DOF: BG slightly soft; at the push end the frog is sharp and the jar soft.
2. **New characters:**
   - OFF, the sleeping official (sheet below; measure f585, H = 266 px, 25 % W, MS).
   - SRV, green-robed servant with a red headband (BG, H 118 px).
   - A tiny helmeted guard peeking over the top-right of the jar (BG, ~40 px head, f539+).
3. **Actions:**
   - **OFF doze slump, 540-546, tween.** Head box top y 1061 to 1090. Eyes swap to asleep at 540. Part of the time-lapse.
   - **OFF hold asleep, 546-569** (24 f; nothing changes on the body, stubble already in).
   - **OFF react (body), 570-581.** Anticipation 0, **travel 5 f (570-575), overshoot 1 f (f575, head top 942 px = 46 px = 0.17 H above the final 988), settle 6 f (576-581)**, tween. Head box h/w goes 0.71 to 0.84 at 579-582, then back to 0.74 at f584: a possible stretch, axis ratio ~1.18 [uncertain].
   - **OFF emote (arms), 572-577, snap.** A curved stick arm pops up at 572-573, held to 576, gone at 577. Arm 14 px thick (5.3 % H; vertical run 16 px at x370 where the slope is ~25 degrees). Dark round fist 30 px wide (11 % H) with a white spec dot. Elbow ~120 degrees [uncertain].
   - **OFF hold 581-591** (10 f, face keeps swapping).
   - SRV hold 559-600, face only.
   - Smear: none on the characters.
   - Secondary motion: none.
4. **Faces:**
   - OFF: 538 awake half-lid smile; 540 asleep "= =" eyes with a small "o" mouth; 545 stubble fades in (545-547); 570 startle O mouth; 571 wide O eyes; 573 half-lid with gritted teeth; 575 dot eyes; 577 flat eyes; 579 dot eyes; 581 flat; 583 squint; 584 wide ring eyes with gritted teeth; 592-593 blink (2 f); 594 ring eyes; 597 deadpan side glance.
   - That is **12 swaps in 28 f (570-597) = 12.9 per second**: a shock burst. It matches guide c (12 in 14 f) in kind.
   - SRV: 571 wide O eyes; 572 adds a sweat drop.
5. **Assets:**
   - **Time-lapse ghosts, 538-544.** Motion-blurred streaks of passers-by at the right, over the right dragon (blur yes).
   - **Time-lapse fade-ins**, each over 2-3 f: cobweb at jar left 544-546, pigeon on the jar 546-548 (ghost at 546, solid at 548), stubble 545-547, diagonal light/dust streaks ~549-551. Visible to 569; mostly gone after f570 [uncertain whether they are knocked off].
   - **Gold ball fall, 559-569.** Released from the dragon mouth at f558-559. Centre y at 1080 width, by frame:

     | frame | 559 | 560 | 561 | 562 | 563 | 564 | 565 | 566 | 567 |
     |---|---|---|---|---|---|---|---|---|---|
     | y px | 1022 | 1037 | 1057 | 1078 | 1105 | 1139 | 1175 | 1216 | ~1265 (partly hidden) |

     - Steps: 15, 20, 21, 27, 34, 36, 41 px/f.
     - Quadratic fit over 559-566: **g = 4018 px/s² = 2.09 screen heights/s², R² 0.9998**. Linear fit R² 0.974. So it accelerates.
     - Motion-blur streak above the ball (f565 crop). On ones.
     - Enters the frog mouth at ~568-569. No bounce.
   - **Impact burst, 570-576.** Flat 2D white teardrop ticks in a half-ring plus a 4-point sparkle star, around the frog mouth. Full size on f570 (0-frame pop), held until f576.
   - **Pigeon take-off, 570-584.** Flat outlined 2D card. Wings change pose every 1-2 f [uncertain]. Leaves frame top-left by f584. Linear.
   - **White flecks (feathers/dust), 571-592**, drifting down in front of the jar.
   - Candle flames in BG: flicker [uncertain loop].
6. **Graphic style.**
   - True 3D hall: grey CG jar with spec highlights; gold metallic dragons with spec; 3D frog statues; stone pillars with drawn joints; red/gold throne at the back; candelabra; navy carpet with a red diamond border.
   - Palette at f580: #352A3B 34 %, #5F515B 29 %, #8D7C7B 20 %, #BDACA3 11 %, #F3E9CD 6 %.
   - Grade: luma 0.39, sat 0.31, p2 0.124, p98 0.965.
   - Laplacian median 836, Canny 2-27 %.
   - Lighting: warm candle key, cool fill, soft AO under the statues.
   - FX: flat 2D impact burst and sparkle; 2D sweat drop.
   - Characters are flat 2D cards inside 3D. They take the scene tint: the official's face reads #ECECED in the cool light.
7. **Captions:**
   - "later," 540-552 (13, VO 539, +1)
   - "a ball" 553-566 (14, 554, -1)
   - "fell," 567-576 (10, 567, 0)
   - "but" 577-582 (6, 579, -2)
   - "nothing" 583-594 (12, 584, -1)
   - "happened." 595-608 (14, 595, 0)
   - "Not" 609-614 (6, 610, -1)
   - The impact (f570) comes 3 f after the word "fell," (f567).
8. **Picture events:** 538 time-lapse whoosh; 559 ball release; **570 impact + jolt + pigeon take-off**; 571 startle; 588 crash push whoosh [picture only].
9. **Change log:**
   - camera: 542, 570, 576/577, 588, 604 (peak), 611.
   - pose: 540, 570, 572, 575, 577, 581.
   - face: ~17.
   - FX/prop: 538, 544, 545, 546, 549, 559, 569, 570 (x2), 571.
   - text: 7.
- **Vocabulary:**
  - C: cool violet stone + gold accent + blue robe.
  - S: 2D monoline characters over 3D props.
  - CL: official left third, jar centre, servant right third.
  - DL: candle key, AO.
  - CM: drift, then jolt, then still, then crash push.
  - MD: overshoot-settle, ease-in crash.
  - CH: asleep / startle burst.
  - IA: true 3D props + 2D FX.
  - AV: impact on "fell," +3 f; crash push on "happened."

## S3 (612-680). Wine bowl to emperor on the throne
0. **Timing.** 612-680 = 69 f / 2.30 s. In: J3 (match, 5 f). Out: J4 (674-680, 7 f).
1. **Camera:**
   - **617-622: push-in** carried through the dissolve. Scale 1.27 over the bracket 613-622 (camA in the dissolve is uncertain). Decelerating.
   - **623-659: pull-out + crane up and right.** Scale **0.104 (9.6x)**, tx -38.5 % W, ty +92.4 % W. Speeds: 1.52 (625), 6.92 (629), **12.25 peak f633**, 9.31 (637), 5.87 (641), 2.29 (645), 1.04 (649), 0.43 (653), 0.14 (657). **Ease-out**: template error 0.087, p = 0.27.
   - Includes a **rack focus**: the bowl is sharp and the emperor's body a blurred bokeh at 625-635; the emperor is sharp from ~f641 (sheet f625-648).
   - The bowl ends at ~9 % W in his hand. Bowl width ~91 % W at f617 to ~9 % W at f659, a 10x size cross-check.
   - **661-680: slow push-in** into J4. Scale 1.112, ease-in-out ramp.
   - Hold 3 f (659, 660, 680), moving 66.
   - Depth: 3 layers (bowl/hand, emperor, tufted throne back). Parallax n/a.
2. **Characters.** EMP again (measure here f650: H = 477 px = 44 % W, a CU-MS). Fly: a 2D insect prop.
3. **Actions.**
   - EMP hold 645-675 (31 f). Body and cup arm do not move. Only blinks change.
   - The reflection face in the wine is drawn pink #F8DDC9-ish with the same stern face, matched to the real head.
4. **Faces (EMP):**
   - 637 stern half-lid deadpan.
   - **Blinks 656-657 and 667-668** (2 f closed each, preceded by 1 f half-lid at 655 and 666). Interval 11 f.
5. **Assets.**
   - **Fly, 618-624.** Enters top-right, descends and lands on the wine surface beside the reflection's mustache at f624 (ease-out). Stays on through the pull-out.
   - No ripple drawn ("not even a ripple").
6. **Graphic style.**
   - Glossy CG bowl with a strong white spec band.
   - Bokeh balls in the BG (soft round highlights, ~20-40 px) at 616-640.
   - Tufted red throne with drawn diamond quilting and gold studs.
   - Palette at f650: #37212C 32 %, #683527 27 %, #9E553F 25 %, #DB9657 9 %, #F8DDC9 8 %.
   - Grade: luma 0.33, sat 0.56, p2 0.087, p98 0.904. Warm, saturated interior.
   - Laplacian median 448.
   - Lighting: warm key from the left; the head fill takes a pink tint (#F9DBD3 at f650 vs #F9F9DF at f744).
7. **Captions:**
   - "even a" 615-622 (8, 615, 0)
   - "ripple" 623-635 (13, 623, 0): the pull-out starts on "ripple".
   - "in the" 636-640 (5, 635, +1)
   - "emperor's" 641-653 (13, 641, 0)
   - "wine." 654-666 (13; ASR "mind" f653, +1)
   - "Now" 667-678 (12, 668, -1)
8. **Picture events:** 619 fly buzz, lands 624; 623 pull-out whoosh [picture only].
9. **Change log:**
   - camera: 617, 623, 633 (peak), 659, 661.
   - face: 656, 658, 667, 669.
   - prop: 619, 624.
   - text: 6.
- **Vocabulary:**
  - C: warm reds/golds, complementary violet robe.
  - DL: rack focus, bokeh.
  - CM: push then huge pull-out (reveal).
  - MD: ease-out pull.
  - CH: blink 2+1 f.
  - IA: CG goblet.
  - AV: pull on "ripple".

## S4 (674-726). The court laughs
0. **Timing.** 674-726 = 53 f / 1.77 s. In: J4. Out: J5 match dissolve 721-726 (6 f).
1. **Camera:**
   - **682-720: truck + slight pull-out.** Content moves right: tx +6.9 % W, scale 0.912. Ease-in-out: error 0.034, peak f704.
   - Parallax (LK, 685-715): FG bench/floor bottom-left 20.2 % W vs BG throne dais 7.8 % W, so **FG:BG ~2.6** [uncertain: the scale change is mixed in]. The MG pillar/banner reads 3.7 % W, also mixed by scale.
   - Depth layers 3.
   - Hold 2 f.
2. **New characters** (H at f690):
   - CL, courtier left: purple robe, tall black hat with a red band, H 213 px.
   - GD, guard: grey helmet with a red plume, pink blush, scale armour, H ~120 px.
   - CM, middle courtier: small white face with a sweat drop, H ~112 px.
   - CR, courtier right: yellow face #E6D7AA, black hat with a gold band, green robe #3C4B44, blush #EBB09E, H ~190 px.
   - A tiny emperor laughing on the far throne (~56 px head).
3. **Actions:**
   - **CR react (body), 687-695, tween.** Head rocks back into the laugh after shock faces 679-684.
   - **CL fall, 697-708.** Tips backward off the bench. The whole body card rotates about 75 degrees over 697-702 (~15 degrees/f, from crops). The legs are redrawn kicked up at 701-702. Then it sinks 703-708 (settle 6 f) and lies laughing (hold 708-726). Anticipation 0, overshoot 0.
   - Laugh bobs on the others: [uncertain] (no bob cycle measured).
4. **Faces:**
   - CR: 679 shock O eyes + blush; **685 and 686 in-between drawings** (half-closed, then flat); 687 laugh ^^ with open grin; ~709 cry-laugh tears [uncertain frame].
   - CL: 679 laugh; 701 cry-laugh.
   - GD and CM laugh throughout.
5. **Assets.** Brazier fire and candles flicker at the left and back (loop cycle, loop length [uncertain]).
6. **Graphic style.**
   - Warm candle-lit banquet: CG table with a long white cloth and red stripe, roast bird, goblets, candles with bloom; drawn stone hall; red banner with a gold dragon.
   - Palette at f700: #4B393E 33 %, #76584B 23 %, #372021 20 %, #AC896B 14 %, #F1DEB1 10 %.
   - Grade: luma 0.36, sat 0.37, p2 0.101, p98 0.961.
   - Laplacian median 915.
   - Bloom on the candle flames.
7. **Captions:**
   - "they laughed" 679-693 (15, 677, +2)
   - "even" 694-704 (11, 695, -1)
   - "harder." 705-722 (18, 705, 0)
   - The fall (697) lands on "even ... harder."
8. **Picture events:** 679 laughter ambience; 702 fall thud [picture only].
9. **Change log:**
   - camera: 682, 704 (peak), 720.
   - pose: 687, 697, 702, 708.
   - face: 679, 685, 686, 687, 701, 709.
   - text: 3.
- **Vocabulary:**
  - C: warm analogous.
  - CL: diagonal table as a leading line to the throne.
  - DL: candle bloom.
  - CM: truck.
  - MD: rotation fall.
  - CH: cascade shock to laugh (in-betweens).
  - AV: laugh on "laughed".

## S5 (721-778, continues past the range). Emperor on the throne
0. **Timing.** In: J5 (721-726, match on the laugh expression). In range 58 f. The out-join is after the range.
1. **Camera:**
   - **724-772: push-in**, scale 1.347, tx +4.9 % W, ty +3.4 % W. **Ease-out**: speeds 0.40 (725), 0.56 peak (737), 0.39 (748), 0.17 (760), 0.07 (770).
   - **773-778: still** (6 f).
   - Follows the emperor, centred. The head box grows 289 px (f738) to 347 px (f772): 1.20x.
   - Symmetric throne framing on the centre axis.
2. **Character.** EMP. **Measure frame f744** (full sheet below).
3. **Actions:**
   - Hold 723-744. The body is unchanged while the face changes.
   - **Lean, 745-750, tween.** Head-to-hem axis tilt 3 degrees (f744) to 9 degrees (f760) toward screen-left; the hat tilts with the head.
   - Hold 750-778, body. Only lip-sync and the face change.
4. **Faces:**
   - 723 cry-laugh (tear chains, open grin).
   - **736-737: the tears cross-fade out over 2 f** (not a hard swap).
   - 738 closed arched eyes with a frown; 741 closed flat eyes; 742 stern half-lid; 751 flat (blink-like).
   - **Lip-sync 752-778+**: about 15 mouth changes in 26 f, ~1.8 f per shape [uncertain ±0.5]. Shapes: closed, open dark oval, small o, wide. The narrator's line is reported speech ("The emperor called it the world's most expensive toy"), not a quote.
5. **Assets.** Goblet in hand static.
6. **Graphic style.**
   - Gothic throne: drawn gold carving, tufted red back with drawn quilting; blue heraldic shield with a gold dragon (in-world emblem); fleur-de-lis wallpaper; navy carpet with a red border and a medallion.
   - Palette at f760: #481F16 38 %, #8F4A36 27 %, #2B2940 18 %, #B38C69 12 %, #F5EFD5 4 %.
   - Grade: luma 0.29, sat 0.57, p2 0.078, p98 0.97.
   - Laplacian median 499.
   - The emperor's robe has a thin white rim highlight on its left edge.
7. **Captions:**
   - "The Emperor" 723-738 (16, 724, -1)
   - "called" 739-746 (8, 739, 0)
   - "it" 747-748 (**2 f**, 746, +1)
   - "the world's" 749-762 (14, 749, 0)
   - "most" 763-769 (7, 763, 0)
   - "expensive" 770-788 (19, 769, +1; ends after the range)
8. **Picture events:** 723 emperor laughing; 752 emperor mouths words [picture only].
9. **Change log:**
   - camera: 724, 737 (peak), 772.
   - pose: 745.
   - face: 723, 736, 738, 741, 742, 751, plus ~15 mouth shapes.
   - text: 6.
- **Vocabulary:**
  - C: warm saturated red/gold vs navy.
  - CL: symmetric centre axis (authority).
  - CM: ease-out push.
  - MD: tween lean.
  - CH: cry-laugh to stern, lip-sync.
  - IA: heraldic in-world emblem.
  - AV: push on "The Emperor".

---
## Character design sheets (measured at 1080 width; H = head-fill bounding-box width)

### EMP, emperor. Measure f744, crop (200,450)-(900,1800); also f530 (H 280) and f650 (H 477)
- **Head:**
  - Round head, slightly wider than tall. Visible fill below the hat: 318 x 226 px, aspect 0.71 (the hat covers the top).
  - Fill #F9F9DF at f744. Takes scene tint: #F9DBD3 at f650 under warm light, #FFFCFA at f530 in daylight.
- **Outline:**
  - Monoline dark warm brown #452C25 to #4A2F28 (#46353F at f530, #4A2626 at f650).
  - Width by colour-run scan:

    | frame | H px | left | right | mean % H |
    |---|---|---|---|---|
    | f744 | 318 | 18-19 px | 21-23 px | ~6.4 % |
    | f530 | 280 | 6 px | 20 px | ~4.6 % |
    | f650 | 477 | 18 px | 28 px | ~4.8 % |

  - **Strongly thicker on the screen-right side.** [uncertain per m.6]
- **Hat:** black mortarboard-like crown with gold bands and red/green/white bead tassels on both sides (costume cue). Wider than the head (~1.15 H).
- **Eyes:** half-lid lines with dot pupils. Each ~50 px wide x ~18 px tall (**~6 % H tall, 16 % H wide**). Spacing centre-to-centre ~80 px (**25 % H**). They sit about 61 % of the visible fill height above the chin [uncertain, hat covers the top].
- **Brows:** single thick dark strokes, one raised on the skeptical face.
- **Nose:** none.
- **Mouth:** a small line under a dark **handlebar mustache** (the mustache is the main mouth shape). Shapes seen: frown line, open dark oval (lip-sync), wide grin with teeth (cry-laugh).
- **Ears:** none. **Neck:** none (head sits on the robe).
- **Torso:**
  - One long robe column from the head bottom (y 942) to the hem (y ~1600) = **2.07 H**.
  - Width 196 px at chest, 227 px mid = **0.62-0.71 H**. Hem ~280 px (0.88 H).
  - Rounded top corners, slight A-line.
- **Legs:** hidden (robe to the floor; no feet visible). Total height head to hem **~2.8 H** (hat excluded).
- **Arm:**
  - **Curved noodle**: one dark curved line from the shoulder down the robe front to the goblet, **13-15 px thick (~4.4 % H)**.
  - Hand: not separately drawn when gripping the cup. A dark round fist is used at f513-516. No fingers.
- **Clothing:**
  - Flat blocks: robe deep violet #2B1D36 with a lit edge #523D5E; thin gold trim stripes; bright red belt band #D62F2B; red and orange crossed collar/sash "X" with yellow inner blocks; dark red hem #7A192B.
  - No folds. Soft gradient shading. **Thin white rim highlight on the robe's left edge.**
- **In the 3D set:** a flat card facing camera. Takes scene tint. Soft contact shadow on the carpet (f744) [visual]. DOF applies (blurred bokeh at f625-635). Turns only by redrawing (lean = tilt of the card).
- **Costume cue:** imperial hat with tassels + the "X" sash.

### OFF, sleeping official. Measure f585 (gridded), arm at f574
- **Head:** round. Fill 266 x 197 px (aspect 0.74, the topknot covers the top). Fill #ECECED (cool scene tint).
- **Outline:** #42353E. Left 9 px, right 14 px (**~4.3 % H**) [uncertain].
- **Hair:** dark topknot bun #523E43 on top. Gold hairpin bar with a green bead at the left end.
- **Stubble:** stipple dots (~3-4 px) on the lower face, appearing in the time-lapse.
- **Eyes:** shock ring eyes, each ~50 px wide (**19 % H**), spacing ~71 px (**27 % H**), dot pupils. Asleep: "= =" double lines.
- **Mouth:** small "o" (snore); gritted teeth as a rectangle with a grid. Nose none, ears none, neck none.
- **Torso:**
  - Rounded capsule upper body, 171 px wide (**0.64 H**), with a gold belt #D1A44D.
  - Flares to a bell skirt 293 px (**1.10 H**) at the hem.
  - Neck to hem 520 px = **1.95 H**.
  - Total height **2.70 H** to the fill top (**2.98 H** with the bun).
  - Robe blue #2A458A, white crossed collar lines.
- **Legs:** hidden.
- **Arm:** curved noodle stick, **14 px (5.3 % H)**, bending up at ~120 degrees (f574). Dark round fist mitten **30 px = 11 % H** with a white spec dot. No fingers.
- **Shading:** flat, with a soft gradient on the robe.
- **In the 3D set:** card in front of the 3D jar. Takes the cool tint. No visible cast shadow [uncertain].
- **Costume cue:** topknot and hairpin.

### SRV, servant (BG)
- Head ~118 px. Fill #F9F8E9. Red headband. Green robe #55755D.
- Dot eyes, which become wide O + sweat drop at 571-572.
- Small, so most fields are [uncertain].

### CL / GD / CM / CR, courtiers (f690, warm candle tint)
- CL: H 213. Fill #F7F7EB. Tall black hat #403132 with a red band. Purple-brown robe #422625. Noodle arm.
- GD: helmet #868896 with a red plume, pink blush ovals, scale armour #8B4F42.
- CM: white face #F8FAE0 with a sweat drop.
- CR: **yellow face fill #E6D7AA** (the only non-white head fill in the range), hat #534239 with a pale gold band #FBEDB5, green-grey robe #3C4B44, blush #EBB09E.
- All are flat 2D with monoline outlines, standing behind a CG table.

---
## Counts summary (f390-778)

| item | count |
|---|---|
| shots touching the range | 6 (S1-S4 complete; S0 and S5 partial) |
| joins in range | 5 (4 auto-confirmed, 1 added), all dissolves 5-7 f (5, 6, 7, 7, 7; median 7), 2 typed match dissolve |
| camera moves | 12 |
| camera still frames | 26 of 389 (6.7 %), longest 10 f (578-587) |
| characters | 7 labelled (+ 2 tiny BG extras: guard on the jar, far emperor) |
| actions | 9 |
| holds ≥ 6 f | 11 |
| face events | 42 logged + 1 lip-sync run |
| assets | 8 |
| caption events overlapping the range | 36 (35 starting in range) |
| picture/sound events | 15 |

- **Caption facts:**
  - Captions on screen 100 % of frames, no gaps.
  - **Dwell mean 11.1 f** (min 2 "it", max 19).
  - 35 swaps in 389 f = **2.7 swaps/s**.
  - Offset to the VO word: −2 to +2 f, mean −0.1 f. 20 of 35 at 0, 8 early, 7 late.
- **Visual-change classes:**
  - camera start/change ~22
  - pose 13
  - face ~58 + ~15 lip shapes
  - prop/FX 14
  - text 35
  - joins 5
- **Longest run where only the caption changes:** none longer than 4 f (584-587: camera still, official's face held). The camera never stops for more than 10 f, and each still stretch carries face swaps.

## NEW vs master guide (with evidence)
1. **Crane-over pivot reveal and return.**
   - S1, f408-463 and f466-522.
   - FG and BG move in opposite directions: FG down 82 % W, BG up ~45 % W.
   - The FG head shrinks to 0.42x, then returns to 0.85x. Turnaround hold 2-3 f.
   - Both legs ease-in-out, 56 and 57 f.
   - Not in guide b/e as a pattern ("there-and-back" crane).
2. **Time-lapse grammar for "Weeks later"** (S2 f538-551):
   - Motion-blurred ghost passers-by for 7 f.
   - Props fade in over 2-3 f each (cobweb 544-546, pigeon 546-548, stubble 545-547, light streaks ~549).
   - The character slumps (tween 540-546).
   - Not in the guide.
3. **Impact jolt in #14.** A 1-frame 3.4 % scale punch-in at f570 with a 6-f ease-back, plus a 0-frame flat 2D burst. The guide (m.5) lists shake only for the newest videos.
4. **Character overshoot and settle.** OFF startle 570-581: travel 5 f, overshoot 0.17 H, settle 6 f. The guide c says "settle 1 f, no squash/stretch". A possible stretch of h/w 1.18 [uncertain].
5. **Face transitions are not always hard swaps:**
   - Tears cross-fade over 2 f (f736-737).
   - CR shock-to-laugh uses two in-between drawings (f685-686).
   - The guide says "hard swaps, no in-betweens".
6. **Lip-sync on reported speech.** EMP 752-778+ mouths "the world's most expensive toy" (narration is not a quote). The guide says lips move only on quoted lines.
7. **Head outline thicker than the v1.1 range.**
   - Emperor 4.6-6.4 % H mean, with 6 px on the light (screen-left) side and 20-28 px on the right.
   - The guide m.6 clean range is 2-3.5 %.
   - Asymmetry confirmed on 3 frames (f530, f650, f744) [uncertain overall].
8. **Gravity number.** Ball fall g = 2.09 screen heights/s² (R² 0.9998), with a motion-blur streak. The guide has no fall constant.
9. **Rack focus inside a pull-out.** S3 f625-641, during a 9.6x pull-out (37 f, ease-out, peak 12.25 % W/f at f633). This is a measured instance of the guide's "pull-out reveal up to 10x".
10. **Bridge position matches measured.**
    - J3 frog-mouth/ball to bowl at the same spot (~50 % W, 47 % H).
    - J5 carries the expression (cry-laugh to cry-laugh), a bridge type the guide does not list.
    - The guide's J3 frames "f609-617" are refined here: blended frames 612-616 (5 f).
11. **Camera stillness.** 26 still frames of 389 (6.7 %), longest 10 f. This confirms guide a7 (no hold > 1.5 s), and here far tighter.

## CLONE SPEC (most codable parameters from this range)

| # | parameter | value | evidence |
|---|---|---|---|
| 1 | dissolve_len_f | 5-7 (median 7) | J1-J5 blend fits |
| 2 | dissolve_curve | 0.08, 0.16-0.25, 0.33-0.44, 0.49-0.63, 0.65-0.81, 0.80-0.94, 0.90-0.97 per frame | J1, J4, J5 fits |
| 3 | camera_still_share | ≤ 7 %; longest hold ≤ 10 f | camA 390-778 |
| 4 | crane_reveal | 56 f ease-in-out out + 2-3 f turn + 57 f back; FG travel 82 % W down / BG ~45 % W up; FG scale 0.42x | S1 408-522 |
| 5 | crash_push | 24 f, scale 4.9x, peak 10.5 % W/f at 70 % of the move, decelerate into a 5 f match dissolve | S2 588-616 |
| 6 | pullout_reveal | 37 f, 9.6x, ease-out, peak 12.25 % W/f at 27 % of the move; rack focus ~10 f mid-move | S3 623-659 |
| 7 | push_in_closing | 49 f, 1.35x, ease-out, peak at 27 % | S5 724-772 |
| 8 | impact_jolt | 1 f scale +3.4 %, ease back over 6 f, on the impact frame (word + 3 f) | f570 |
| 9 | gravity_fall | g = 2.09 H/s² (= 4018 px/s² at 1920 H); per-frame steps 15 to 41 px; motion-blur streak | f559-567 |
| 10 | startle_rise | travel 5 f, overshoot 0.17 H (1 f), settle 6 f | OFF 570-581 |
| 11 | arm_snap | 3 f, no anticipation, held 37 f | EMP 428-431 |
| 12 | fall_back_gag | ~15 deg/f rotation for 5 f + 6 f sink | CL 697-708 |
| 13 | shock_face_burst | 12 swaps in 28 f (~13 /s) after an impact | OFF 570-597 |
| 14 | blink | 2 f closed + 1 f half-lid lead-in | EMP 655-657, 666-668 |
| 15 | lip_shapes | ~1.8 f per shape | EMP 752-778 [uncertain] |
| 16 | caption_timing | hard swap, offset −2 to +2 f (mean −0.1), dwell mean 11 f, 2.7 swaps/s, baseline 71.67 % H, ascender 53 px | 36 captions |
| 17 | body_proportions_robed | torso (neck to hem) 1.95-2.07 H; width 0.64-0.71 H (hem 0.88-1.10 H); total 2.7-2.8 H; legs hidden | EMP f744, OFF f585 |
| 18 | limb_thickness | noodle arms 13-15 px = 4.4-5.3 % H; fist 11 % H | f744, f574 |
| 19 | time_lapse_cue | 7 f blurred ghosts + 2-3 f prop fade-ins + slump tween | f538-551 |

## Open [uncertain] items
- Outline widths (asymmetric; the m.6 caveat applies). Eye height position (hat covers the head top).
- Army crowd animation: none seen, but not provable while the camera moves.
- Laugh head-bob cadence in S4 and S5. Fire/candle loop length. Pigeon wing-flap period (~1-2 f).
- Emperor face swaps at 495 and 522. The exact CR cry-laugh onset (~709).
- Lip-sync frames per shape (1.8 ± 0.5). The automatic mouth-area measure was too noisy to use.
- camA values inside dissolves (408-419, 612-622) mix two shots, and the layer switch at f420 flips sign. Move starts there were set by eye and head tracking.
- S1 and S4 parallax: S1 is a crane/tilt (definition n/a). The S4 ratio 2.6 includes a 0.91 scale change.
- Characters' cast shadows (soft, visual only). Light/dust streaks in S2: lighting or debris.
- Whether the emperor appears before f390 was not checked. His sheet is given in full anyway.
- SFX: all per-event audio fields stay [uncertain] per amendment v3.2. Picture events are listed for matching only.
