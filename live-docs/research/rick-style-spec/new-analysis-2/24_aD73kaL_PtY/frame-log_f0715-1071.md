# Frame log: #24 24_aD73kaL_PtY "The Instinct That Makes You Crash" (10,076,969 views), frames 715-1071

- Range: f715-f1071 (t 23.80-35.67 s), 357 frames. **All 357 frames viewed** (every frame on the every-frame sheets, plus every frame of the fast-motion runs in single-frame strips cut from the 1080 frames).
- Sheets opened, in order: sheet_f0673-0696 (context before), f0697-0720, f0721-0744, f0745-0768, f0769-0792, f0793-0816, f0817-0840, f0841-0864, f0865-0888, f0889-0912, f0913-0936, f0937-0960, f0961-0984, f0985-1008, f1009-1032, f1033-1056, f1057-1080, f1081-1104 (context after). 18 sheets.
- Single-frame strips (full-res 1080 crops, every frame unless noted), in /root/work/zoom/24/: walk1/walk2 (f733-764 pedestrian legs), ped745.png (f745 design crop), ped2/ped3 (f755-770), sh1/sh2 (f733-815 sheriff in car), eyes.jpg (f781-815, every 2nd), h752.png, push.jpg (f740/752/787), face770.png, sher786.png, sher880.png + sher880legs.png, crash.jpg (f816-835), climb.jpg (f861-892), step.jpg (f872-883), axe.jpg (f913-938), chop.jpg (f939-966), tow1040.png, face1040.png, towface.jpg (f1019-1069, head-tracked), capA/capB (caption swaps f939-952, f1008-1013).
- rea-video strips: /root/work/zoom/24_aD73kaL_PtY_tiles_730.jpg (24.30-24.47 s), _tiles_813.jpg (27.07-27.24 s). Note: rea-video's tile at 27.137 s already shows the next shot, about 1 f earlier than the frame files; frame files used as truth.
- rea-video VIDEO.md: /root/work/out/24_aD73kaL_PtY/ does not exist, so there was no shot list to compare with.
- Tools: Python cv2/numpy: pixel scans (getpixel-style hex), dark-run outline scans, frame-diff + blend fit at every join (weight 0..1 on 21 steps), phase correlation per depth band for parallax, caption-band IoU swap detector, k-means palette (5 colours), camA.csv sums per segment (speed_f, definitions §5 / v3.1 threshold 0.05).
- Words: transcripts/txt/24_aD73kaL_PtY.words.tsv (frame = t*30+1).

## Shot table

| # | first f | last f | dur f | dur s | in | out | content |
|---|---|---|---|---|---|---|---|
| S0 | (688) | 732 | 18 in range (45 total) | 0.60 in range | (dissolve/fast join at 685-688, outside range, not judged) | hard cut | sheriff's white cruiser drives away down Main St, rear view, smoke column on horizon |
| S1 | 733 | 815 | 83 | 2.77 | hard cut | hard cut | side view: cruiser crawls at 15 mph past a "YOUR SPEED 15" radar sign while an old pedestrian walks past it; push-in to the sheriff's sweating O-eyed face |
| S2 | 816 | 860 | 45 | 1.50 | hard cut | hard cut | roadside tree with a neon "DON'T HIT THIS TREE" arrow sign; cruiser rolls into it, pitches up, settles; ease-in push |
| S3 | 861 | 938 | 78 | 2.60 | hard cut | hard cut | low angle: sheriff climbs out angry, stomps (ground cracks), red glowing eyes + red zigzag rage FX, a spinning axe is delivered by a lightning bolt into his hand |
| S4 | 939 | 1069 | 131 | 4.37 | hard cut | hard cut | sheriff chops the tree (lightning smear), the tree is sucked into a sky vortex that opens to blue sky with god rays, tilt down to the tow-truck guy in a lawn chair, chair tips over |
| S5 | 1070 | (beyond 1071) | 2 in range | | hard cut | | wrecked cruiser in the garage, tow guy standing on a red ramp |

Joins in range: 5, **all hard cuts** (first new frame 733, 816, 861, 939, 1070). Blend fit: the frame before each cut fits weight 0.00-0.05 and the cut frame 0.95-1.00, so there is no blended frame (fit error 1.3-24, i.e. no dissolve). Bridge objects: 732→733 none (car → car side, same car, new angle); 815→816 none (sheriff face → tree); 860→861 match of subject (same tree, sign and car, a 180° reverse low angle); 938→939 same sheriff + tree (reverse angle); 1069→1070 tow guy → tow guy (same character, new place).
Auto candidates: 732 (len 2) = confirmed hard cut at 733. 813 (len 4) = **rejected as a dissolve**; there is a hard cut at 816 (the auto start is 3 f early; 813-815 is the drifting close-up). 938 (len 2) = confirmed hard cut at 939. 1069 (len 2) = confirmed hard cut at 1070. **Added (missed): hard cut at 861** (camA f861 inliers 4, frame diff 50.0; blend fit 0.05→0.95, so no blend).

---

## S0: f715-732 (shot runs from about f688; only the tail is in range)
0. SHOT TIMING: in range 715-732 (18 f, 0.60 s). Out: hard cut 732/733.
1. CAMERA: one move, 715-728. A slow push following the car (camA scale 1.020 over 18 f; speed 0.10 at f715, 0.06 at f720, 0.05 at f728) is the ease-out tail of an earlier push. Still 729-732 (4 f, speed < 0.05). The car is held centre-bottom and shrinks as it drives away (object-follow, the car runs ahead of the camera: car width about 170 px at f715 to 150 px at f729 [sheet estimate]). Locked in frame: the road vanishing point, at about 50 % W. Parallax: n/a (no pan ≥ 8 f). Lens: about 35 mm, eye level just behind the car, no DOF, mild aerial haze on the far buildings.
2. CHARACTERS: none visible (the sheriff is inside the car, not seen).
3. ACTIONS: none. HOLDS: n/a.
4. FACE: n/a.
5. ASSETS: cruiser = drive/ride 715-732, linear, receding; smoke column = stream/flow (slow billow, read on the sheets as continuous).
6. GRAPHIC STYLE: true 3D town street, glossy car paint with specular, painted brick facades, flat painted cloud cards; no set-edge lines visible at sheet scale; palette (f725 k-means) #9e9ea3 road 33 %, #6d9ed2 sky 30 %, #bcc1c7, #525966, #d9b363 (yellow lines); luma 0.61, sat 0.24. Key sun high front-left, soft car shadow. FX: smoke column (volumetric, grey).
7. CAPTIONS: "going" (712-720), "on." 721-729, "He goes" 730-739 (spans the cut).
8. SOUND-PICTURE: [picture only] car engine / drive ambience continuous.
9. CHANGES: camera stops at 729 (1); caption 721, 730 (2).
Vocabulary groups: same as S1 except no characters.

## S1: f733-815 (83 f, 2.77 s): the 15 mph joke
0. TIMING: 733-815; in = hard cut (VO "He goes" 24.40 s = f733, cut on the phrase onset); out = hard cut 815/816 (VO "and" 27.20 s = f817, cut 1 f before it).
1. CAMERA (camA plus my own phase correlation):
   - Move 1, f734-751 (18 f): **truck left with the cruiser** (tracking shot). The cruiser is nearly locked (it drifts left 1.8 px/f in frame); the radar sign and clouds slide right +5.5 px/f; the near road specks slide right +25 px/f (white specks f733 x 758 → f737 x 858). camA (dominant = the car) tx -3.13 % W in total. Speed 0.22, 0.19, 0.18 % W/f at the start, middle and end, so **linear** (constant truck).
   - Move 2, f752-787 (36 f): **push-in** on the sheriff in the driver's window, with a tilt down and a slight pan left. camA cumulative scale 4.98 (background); the sheriff's head fill grows from 130 px (f752) to about 500 px (f787) = 3.8×. Speed 0.22 (f752), 1.16, 2.73, 3.90, **3.95 (about f767)**, 3.61, 2.94, 1.85, 0.65 (f784): peak at p ≈ 0.43, so **ease-in-out**. The push starts on "miles" (f754-755) and lands on "with/both" (f775-781).
   - Move 3, f788-815 (28 f): **drift** (camA tx -1.62, ty -0.51, scale 1.021; speeds 0.12-0.37, never under 0.05). It never stops.
   - Hold frames 0 / moving 83. What stays locked: in move 1 the car; in moves 2 and 3 the sheriff's face, kept at about 55-75 % W, 35-45 % H.
   - Parallax (f734-751): 3 layers: near road (fastest, +25 px/f), car + characters (subject, -1.8 px/f), far layer = radar sign + clouds + field moving together (+5.5 px/f; clouds and sign the same speed, so the sky is a backdrop at the sign's depth or locked to it). **FG:BG ≈ 4.5** (25 / 5.5).
   - Lens about 35-50 mm, camera at car-door height (0.8 m), no DOF blur on the car, distant field sharp, sky clouds soft painted.
2. CHARACTER DESIGN (both first seen here):
   **Pedestrian "Visor walker"** (grey curly hair, teal visor, lilac tracksuit), measured on f745 (crop 560-960 × 880-1500): H = 128 px (fill x 708-835 at y 1150, 11.8 % W). Head: round [aspect uncertain, the top is hidden by hair and visor]. Fill #fbf7f4 lit, #ece0ea lilac-tinted shade band toward the back of the head. Outline #2a2620-#120f0a, 3-4 px on the lit left, 9-11 px on the shaded right (2.7-8 % H; thicker on the shaded side, as in m.6). Hair: grey-white cloud lumps with a painted circle pattern, cut by a 2 px line. Visor: flat teal card (#4ec7b0 range [uncertain hex]) with a dark outline. Eyes: half-lid (flat top-line lids), small dark pupils, about 6 % H, spacing about 30 % H [rough]; brows none; nose none; mouth small "o" (f745) → closed smile (f765-769). Neck none. Torso: lilac (#b094e1) rounded tube/bean, two white side stripes, height 0.94 H (y 1203-1323), width 0.67 H. Arms: **curved noodle**, dark #3a364f, about 7-8 px (6 % H), hand = dark round dot about 12 px (9 % H), no fingers. Legs: **curved noodle** (a smooth bend, no hard knee), about 7-8 px across, front leg 1.1 H, rear 1.4 H along the line; feet = short dark flat strokes about 0.12 H. Total height ≈ 2.9 H. Shading: flat colour + one shade band; soft contact shadow on the road (grey ellipse under the feet, f745). Flat card facing camera / three-quarter; takes no scene tint beyond the light shade.
   **Sheriff**: see the design sheet after S3 (measured f770 face, f880 full body).
3. ACTIONS:
   - Pedestrian walk (cycle) 733-771 (exits bottom-left at 770-771): walks left and toward camera. Wide-stance contacts at about f733-734, f744-746, f755-757 → **cadence ≈ 11-12 f per step** [uncertain ±1 because the two legs are identical drawings]. Leg drawing changes every frame (on ones), distinct poses ≈ 11 per step (motion_type: cycle, read as a rigged bend-tween because the line shapes morph smoothly). Arms counter-swing, the near hand dot pumps (f765-768). Head bob small (about 3-5 % H [uncertain]). Lean about 5° forward. Feet do not visibly slide (spot checks f743-747). She outpaces the 15 mph car: she moves left in frame about 10-20 px/f while the car moves -1.8 px/f.
   - Sheriff: no body action (seated, hands hidden). Body HOLD 733-815 (whole shot, 83 f); only the camera moves; the face is held too (see 4).
4. FACE LOG: sheriff = "wide O-eyes + gritted teeth under the moustache + sweat drop" (blue drop at upper left of the head, f752) **held 733-815 with no swap or blink** (eye strip f781-815: pupils fixed in the rings). Pedestrian: half-lid neutral with an "o" mouth 733-763 → swap to eyes-closed content smile at **f764 [±1, head partly out of the crop]**, held to 769. No lip-sync.
5. ASSETS: cruiser drive/ride 733-815 at a crawl, linear; wheels turn (rims visible). Radar sign "YOUR SPEED": the number pops on at **f742** (blank 733-741 → "15" hard swap in 1 f, amber 7-segment digits), hold to the end. Roof light bar static (no flashing seen). Smoke: none.
6. GRAPHIC STYLE: true 3D (glossy car with clear-coat reflections of the sky, rubber tyres with chrome rims), flat yellow field strip + fence, flat painted cumulus card. Set-edge lines: none on set or car (thin black trim lines are the car's modelled details). Palette f745: #8b8a8d road 34 %, #c8d0d9 car white 23 %, #73a2d0 sky 22 %, #3b4243 tyres/glass 14 %, #d6cb7a field 4 %; accent car green #2f6b3c [approx], lilac #b094e1. Luma 0.59, sat 0.21. Key: sun high front, hard-ish car shadow; no bloom; DOF none. In-world lettering: "YOUR SPEED" (black serif-less small caps on a white plate), "15" amber segment display, "SHERIFF" (dark green italic sans on the door), gold star decal. Gloss: strong on car.
7. CAPTIONS: "He goes" 730-739 (VO He 24.40 = f733, offset -3), "15" 740-754 (VO f742, -2), "miles" 755-763 (f754, +1), "an hour" 764-774 (an f763, +1), "with" 775-779 (f775, 0), "both" 780-788 (f781, -1), "hands" 789-796 (f790, -1), "on the" 797-801 (f799, -2), "wheel" 802-813 (f805, -3), "and" 814-818 (f817, -3; spans the cut). All hard swaps, no pop or scale (capB/capA strips). Digit cap height at f742 = 54 px, baseline y 1376 = 71.7 % H (matches d).
8. SOUND-PICTURE [picture only]: f742 radar display beeps on "15"; slow engine idle/crawl throughout; f752 push start (soft whoosh possible).
9. CHANGES: camera start/change 734, 752, 788 (3); prop event 742 (1); face swap 764 (pedestrian) (1); character exits 770 (1); captions 9. The longest run with no change except captions and the continuous camera: 788-815 (28 f; the drift continues).
Vocabulary: T/LM as section d (hard swap, 54 px cap, 1-2 words). C: cool daylight, low sat 0.21. S: monoline outline on characters only. CL: car low-third, face upper-middle after the push; caption on the door. DL: sun key, contact shadow under the pedestrian, no vignette. CM: truck + push-in + drift. MD: linear truck, ease-in-out push, walk cycle on ones. CH: as sheets. IA: 3D props + 2D characters. AV: push lands on "both/hands".

## S2: f816-860 (45 f, 1.50 s): the crash
0. TIMING: 816-860; in hard cut (2 f before VO "and" f817); out hard cut 860/861 (VO "He climbs" 28.70 s = f862, cut 1 f before).
1. CAMERA:
   - 816-824 (9 f): **pan following the car** (the car drives left into the tree), camA tx +3.89 % W, scale 0.967 (slight pull). Speed 1.05 (f817), 0.72 (f820), 0.26 (f823), 0.09 (f824): it enters the shot already moving, **ease-out**, and stops at impact.
   - 825-832 (8 f): **impact shake/jolt**: ty -1.26 % W at f826 then 0.84, 0.61, 0.43, 0.25, 0.12 (decay over 6 f), scale +1.3 % at f826. One jolt + decay, no alternating shake.
   - 833-840: near-hold (6 still frames 835-840; f833-834 at 0.05-0.06).
   - 841-860 (20 f): **push-in + tilt down** (scale 1.24, ty -15.3 % W, tx -3.6). Speed 0.13 (f841), 0.76 (f845), 1.10 (f849), 1.33 (f855), 1.42 (f860) → **ease-in, still accelerating at the cut** (speed-ramp into the join).
   - Hold frames 6, moving 39. Locked: tree trunk at x ≈ 30-40 % W. Parallax: [uncertain] (the foliage moves with the trunk; the near grass strip at the bottom is a separate layer, not measured). Lens about 35 mm, camera low (grass in FG at the bottom edge), roadside verge foreground.
2. CHARACTERS: the sheriff is inside the car (tiny, not measurable).
3. ACTIONS: none measurable (the sheriff is a speck in the cabin).
4. FACE: n/a.
5. ASSETS (crash.jpg):
   - Cruiser drive-in: rigid translate/drive 816-824, decelerating (nose to trunk gap closes about 55, 20, 35, 70... px with the camera following); contact at **f824/825**.
   - Cruiser impact recoil: **wobble/spring 825-834**: the rear lifts (pitch nose-down/rear-up, about 10-12° at peak f828-829 [estimate]), falls back 830-832, rear wheels down f833, settles 834 (overshoot yes: the rear dips about 1 f below rest at 833 [uncertain]). Bounce count 1. Rotation about 2-3°/f. No squash/stretch, no motion blur. On ones.
   - Grass/debris spray at the front wheels 826-832 (particle burst, small green specks).
   - Tree, neon sign and umbrella: static (no shake of the tree on impact).
6. GRAPHIC STYLE: hero tree = 3D trunk with painted bark strokes, foliage = clumped toon-shaded leaf masses (light #9ab037, dark #293322) with stylised blob cut-outs; grass FG = flat painted blade cards. Neon arrow sign: red #d7333b body, cream bulbs with a glow (emitters, slight bloom), lettering "DON'T HIT THIS TREE" in bold condensed slab/display caps, red on cream. Palette f838: #293322 28 %, #9ab037 21 %, #9f8e80 20 %, #5f6941 17 %, #b9bfcf 12 %. Luma 0.46, sat 0.41. No set-edge ink lines. Sky with painted clouds behind the foliage.
7. CAPTIONS: "and" (814-818), "slams" 819-832 (VO f823, -4), "right" 833-842 (f835, -2), "into" 843-851 (f844, -1), "it." 852-856 (f853, -1), "He" 857-861 (VO 28.70 = f862, -5; spans the cut).
8. SOUND-PICTURE: **f825 crash impact** (car into tree; the word "slams" is at f823, impact +2 f); f826-832 suspension creak/settle; f816-824 engine.
9. CHANGES: camera 816/825/841 (3), prop events 825 (impact), 833 (settle) (2), captions 6. Longest run with only captions changing: 833-840 (8 f).

## S3: f861-938 (78 f, 2.60 s): climbs out furious, gets the axe
0. TIMING: 861-938; in hard cut (reverse low angle on the same tree/sign/car); out hard cut 938/939 (VO "truck" f937; cut 2 f after the word).
1. CAMERA:
   - 862-888 (27 f): **push-in + tilt** (camA scale 1.50, ty -22 % W, tx +8; speed 1.37 (f862), 1.81 (f868), 1.88 (f870), 1.55 (f876), 1.11 (f880), 0.65 (f882), 0.23 (f885), 0.07 (f887)): it enters moving, peaks about f870 → ease-in-out (p ≈ 0.3, read as ease-out [uncertain between the two]). It frames the sheriff from the half body to the full body as he steps out; lands on the stomp (f880).
   - 889-890: still (2 f).
   - 891-914 (24 f): **orbit/arc + pull-out** around the sheriff (scale 0.646, tx +43 % W, ty +11): the background swings right to left behind him while he stays centred (x ≈ 45-50 % W). Speed 0.14 (f891), 2.64 (f894), 3.39 (f897), 3.36 (f900), 2.75 (f903), 1.88 (f906), 0.73 (f910), 0.01 (f914) → **ease-in-out**, peak f898 (p 0.31-0.4). On "grabs".
   - 916-926 (11 f): **push-in** (scale 1.22, tx +6.1, ty -6.5): 1.96 (f916), 2.81 (f917), 2.15 (f919), 1.17 (f921), 0.36 (f923), 0.07 (f925) → **ease-out snap**.
   - 927-928 still; 929-938 **jolt** on the lightning (ty -0.93 at f929, decaying 0.53, 0.36, 0.25), then a slow push drift (scale 1.05 in total).
   - Hold 6 f, moving 72. Locked: the sheriff (centre, head at 40-50 % H) in every move: a character-centred tracking shot. Parallax during the orbit (891-914): the tree and the tow truck move faster than the far trucks and sky [ratio not measured, uncertain]; at least 3 layers (truck + tree MG, parked trucks/field BG, sky). Lens: wide (about 24-28 mm), camera low (about knee height, looking up: the hat underside is visible), the road stretches in perspective.
2. CHARACTERS: Sheriff full body (design sheet below).
3. ACTIONS (climb.jpg, step.jpg, axe.jpg):
   | char | class | start | end | antic | travel | over | settle | type | notes |
   |---|---|---|---|---|---|---|---|---|---|
   | sheriff | other (climb out of the car) | 865 | 873 | 0 | 9 | 0 | 0 | tween | the door swings open 864-866; head and torso slide out and down from the cabin; legs hidden; upper body leans about 20° |
   | sheriff | jump (step down) | 874 | 880 | 0 | 3 (874-876, knee raised, other leg straight) | 2 (877-878, landing in a deep bow-legged squat) | 2 (879-880) | redraw/tween mix (a new leg drawing every frame) | knee interior angle at 875 about 70° [est]; landing knees bent outward about 140° |
   | sheriff | react (stomp / power stance) | 880 | 880 | 0 | 0 | 0 | 0 | snap | lands into a wide stance; arms out in curved bows, hands at hip level; ground cracks spawn at f879-880 |
   | sheriff | HOLD | 880 | 927 | | | | | | body still 48 f (the legs keep the stance); changes inside: face swap 884, rage FX, camera orbit |
   | sheriff | catch | 928 | 928 | 0 | 1 | 0 | 0 | snap | 927 arms down → 928 his right arm (screen left) raised holding the axe upright; no in-between; hold 928-938 (11 f) |
   Torso tilt in the stance about 0-3°; knees bowed (interior about 150-160° in the hold); elbow about 150° (curved). Squash/stretch none; smear none. Secondary: the hat does not lag.
4. FACE LOG: f865 first seen = **angry** (V-brows, gritted teeth under the moustache), held 865-883 → **f884 swap to "rage": red glowing eyes (#ff5a5a core with a bloom halo) + the top of the head darkened to grey-purple** (shade card), held 884-938 (55 f). No blink. No lip-sync (the narrator speaks).
5. ASSETS:
   - Car door: swing 864-866 (opens in about 3 f, snap-ish).
   - Ground cracks: white crack lines radiate from the feet f879-883 (flat 2D crack FX, 2-3 px lines), then **asphalt shatter f885-890**: slabs tilt up, gravel and chunks rise (particle burst), debris hovering/drifting through 938 (float/bob, slow drift on ones).
   - Red rage zigzags: flat 2D dark-red (#8b1a2a-#c0283a) lightning squiggles spawn around the legs and body from f888, flicker frame to frame (redraw on ones), 888-938.
   - Axe: appears small in the sky at upper left f916-918, **spins** about 45-90°/frame with a thin white motion trail 919-927 while hovering/approaching (not a gravity fall; screen y does not accelerate) → f928 a **white lightning bolt** (2D jagged white with a glow) strikes and the axe is in his hand; bolt 928-931 (4 f); orange spark burst 929-936 (particle burst, about 8 f). Fall samples: none (not a fall) [uncertain].
   - Background tow trucks (red/white), parked: static.
6. GRAPHIC STYLE: low-angle 3D roadside set: neon sign (bulbs glow), painted bark, toon foliage, flat painted cloud sky turning grey-overcast as the rage builds (f900-938 the sky goes grey #9e9189, a mood palette shift inside the shot); tow-yard sign "TREE TOWING / CASH ONLY" (hand-lettered red on white board) in BG. Palette f900: #6f5e54 36 %, #3c342d 29 %, #9e9189 21 %, #e1c9bf 7 %, #d74d52 5 %. Luma 0.41, sat 0.27. Bloom on eyes, bulbs and the lightning. FX: flat 2D crack lines, 2D rage zigzags, 3D-ish asphalt chunks, 2D lightning with glow, particle sparks.
7. CAPTIONS: "climbs" 862-873 (VO f862, 0), "out" 874-879 (f877, -3), "furious," 880-900 (f883, -3), "grabs" 901-912 (f904, -3), "an axe" 913-922 (an f913, 0), "off" 923-927 (f925, -2), "the tow" 928-936 (the f928, 0), "truck" 937-945 (f937, 0; spans the cut).
8. SOUND-PICTURE: f864 door open; **f880 stomp + ground crack**; f885 asphalt shatter/rumble; f888+ rage crackle; f918-927 axe whoosh/spin; **f928 lightning crack/thunder**; f929-936 sparks.
9. CHANGES: camera 862, 891, 916, 929 (4); character pose 865, 874, 877, 880, 928 (5); face swaps 865 (on), 884 (2); FX/prop 864, 879, 885, 888, 916, 928, 929 (7); captions 8. Longest run with only captions + continuous FX changing: none of the body; body hold 880-927.

## S4: f939-1069 (131 f, 4.37 s): the chop, the vortex, the chair
0. TIMING: 939-1069; in hard cut (reverse angle from behind the tree; the caption "truck" carries over); out hard cut 1069/1070 (VO "The" 35.60 s = f1069, cut 1 f after).
1. CAMERA:
   - 940-948 (9 f): **pan** (tx +4.46 % W): 0.78 (f940), 0.65 (f942), 0.50 (f944), 0.28 (f947), 0.05 (f949) → **ease-out**; still 949-950.
   - 951-953 (3 f): **crash punch-in on the chop** (scale ×1.295 in 3 f; speeds 3.85, 7.31, 3.52), centred on the axe impact (f953 smear frame).
   - 955-965 (11 f): pull-back (scale 0.742) with a **shake 958-961** (alternating, peak 6.9 speed at f958) on the 2nd lightning strike.
   - 966-986 (21 f): **object-follow tilt-up + push** (tx +36.9, ty +18.9, scale 1.46): the camera follows the uprooted tree up into the vortex; 1.90 (f966), 3.37 (f970), 4.42 (f972), 3.76 (f976), 1.81 (f978), 0.87 (f982), 0.26 (f986) → **ease-in-out**, peak f972 (p 0.29 → borderline ease-out).
   - 987-1000 (14 f): **slow push drift**, linear (speed 0.18-0.35, CV low; scale 1.069): the vortex hole/sky with god rays.
   - 1001-1040 (40 f): **tilt down + push-in** to the tow guy (ty -84 % W in total, scale ×4.35): 0.26 (f1001), 2.64 (f1009), 4.11 (f1016), 4.83 (f1021), 3.80 (f1026), 1.83 (f1033), 0.03 (f1040) → **ease-in-out**, peak f1021 (p 0.5). Lands on "business" (f1036).
   - 1041-1043: still (3 f) [camA]; 1042-1045 near-hold.
   - 1046-1058 (13 f): **object-follow** of the chair tipping (tx +19.3, ty -16.6, scale 1.095): 0.31, 1.53, 2.88, 3.32, 3.39, 1.76, 0.05 → ease-in-out, peak f1053.
   - 1059-1069 (11 f): settling tilt (ty -3.3), 0.86 → 0.17 ease-out, still drifting at the cut.
   - Hold 5 f, moving 126. Locked: the sheriff at the trunk base (939-965), the tree (966-972), the hole centre (973-1000), the tow guy (1036-1069). Parallax: [uncertain] (no clean single-direction pan ≥ 8 f with separable layers). Lens wide (about 24 mm), camera low at grass level (FG grass blades and dirt clods at the bottom). DOF: FG grass/dirt clods soft at f1009-1040.
2. CHARACTERS: Sheriff (same); **Tow-truck guy** (new, design sheet below), first seen f939 as a small figure in a lawn chair in the BG (left), measured f1040.
3. ACTIONS (chop.jpg, towface.jpg):
   | char | class | start | end | antic | travel | over | settle | type | notes |
   |---|---|---|---|---|---|---|---|---|---|
   | sheriff | walk (sidestep to the trunk) | 939 | 942 | 0 | 4 | 0 | 0 | redraw | seen from behind, faces left |
   | sheriff | turn | 943 | 944 | 0 | 2 | 0 | 0 | snap | head and body swap to face camera; angry face |
   | sheriff | strike/hit (axe chop) | 944 | 954 | 6 (946-951: axe raised back over the shoulder, lightning on the blade 948-951) | 2 (952-953 swing with a **2-frame white blade smear arc**) | 0 | 1 (954 hold at contact) | snap + smear | torso tilt into the swing about 25-30° at f953 [est]; elbow hidden by the smear |
   | sheriff | HOLD (axe in the trunk) | 954 | 1000 | | | | | | crouched at the trunk base; legs, rage zigzags and debris keep flickering; leaves frame at about 978-986 as the camera tilts up |
   | tow guy | HOLD (seated, facing away) | 1009 | 1033 | | | | | | only the camera moves |
   | tow guy | turn (head) | 1034 | 1036 | 0 | 2 (1034 three-quarter, 1035 front) | 0 | 1 (1036) | snap (1 in-between) | head only; body rigid in the chair |
   | tow guy | HOLD | 1036 | 1046 | | | | | | deadpan, nothing moves (11 f) |
   | tow guy | fall (chair tips over backward-left) | 1047 | 1057 | 0 | 9 | 1 (1058 rebound about 16 px) | 2 (1059-1060) | tween (rigid: body + chair rotate as one unit) | about 90° in 10 f ≈ 9°/f; arms and legs do not flail |
   | tow guy | HOLD (lying in the grass) | 1060 | 1069 | | | | | | deadpan face held through the fall |
   Squash/stretch: none on bodies. Smear: yes, 2 f on the axe (prop smear, 952-953).
4. FACE LOG: sheriff "rage red eyes" carried over (939-1000); at 943-945 angry face visible from the front. Tow guy: back of the head 1009-1033 → **f1034 three-quarter, eyes closed, mouth open ("sigh")** → **f1035 front, eyes closed, open "O" mouth** → **f1036 half-lid deadpan with a small "~" mouth**, held 1036-1069 (34 f), no blink. Lip-sync: none.
5. ASSETS:
   - Lightning on the axe 948-951 (2D white jagged bolts with a glow, redrawn every frame), **impact glow** at the cut point 954-961 (bloom, white-hot), lightning down the trunk 957-959, sparks at the sign 960-965.
   - Neon sign + arrow: **wobble/spring** 960-966 then ripped away with the tree.
   - **Tree uprooted**: rigid rotate + rise 963-972, flies up and shrinks into the vortex (968-972), gone at f972; FG chunk (bark/dirt) flies past the camera f963-964 (1-2 f FG wipe-like object).
   - **Vortex**: white torus cloud ring spins (968-972) then the hole opens: a clear blue sky disc with radial god rays expands 972-986 (scale pop, about ×6 in 14 f, ease-out), rim of soft grey-white cloud; then it holds over 987-1069 (sky disc + rays slowly rotating/shifting).
   - Umbrella (red/white beach umbrella): spins and tumbles in the air 973-1000 (rigid rotate, about 20-30°/f [est]), drifts left to right.
   - Debris particles: dark chips drifting upward (float, on ones) 966-1060.
   - Lawn chair: falls with the guy 1047-1057 (rotation about 9°/f), lands 1057, rebounds 1058, settles 1060; the chair legs wobble 1059-1062. Fall track (cap centre screen y; the camera tilts during it, not subtracted): f1053 962, f1054 962, f1055 985, f1056 1045, f1057 1138 (land), f1058 1185, f1059 1173. Quadratic fit 1053-1057 R² 0.999, g ≈ 14.9 screen-heights/s² (screen space) [uncertain: camera move included].
   - Cash bills/papers flutter (small grey flakes around the guy 1045-1069, float).
6. GRAPHIC STYLE: the tree base set is darker and overcast (palette f960: #332f20 30 %, #7f6f70 28 %, #5e503d 27 %, #d8bfb5 8 %, #b7172f 4 %; luma 0.36, sat 0.37), then **an in-shot relight**: after the vortex opens, bright clear day (f990: #a5ccf1 28 %, #e5d8c3, #68afe4, #423c35, #a5a77e; luma 0.65), f1040 luma 0.67. A palette/mood flip inside one take (storm → clear) without a join. Ground: 3D low-poly cracked earth slabs with painted grass tufts; field toon-banded yellow-green; fence posts with wire. FX: 2D lightning, bloom glow, god rays (volumetric beams), torus cloud. Set-edge lines: none seen. In-world text: none new.
7. CAPTIONS: "truck" 937-945, "and" 946-949 (f946, 0), "chops" 950-961 (f952, -2), "the thing" 962-971 (the f964, -2), "down." 972-981 (f973, -1), "While" 982-987 (f985, -3), "the tow" 988-996 (f988, 0), "truck" 997-1003 (f997, 0), "guy" 1004-1009 (f1003, +1), "watches" 1010-1020 (f1012, -2), "his" 1021-1024 (f1021, 0), "whole" 1025-1033 (f1027, -2), "business" 1034-1047 (f1036, -2), "fall" 1048-1055 (f1048, 0), "over." 1056-1067 (f1057, -1), "The" 1068-1071 (f1069, -1; spans the cut). Note: the head turn (f1034) lands on the caption "business" swap (f1034); the chair starts to tip (f1047) 1 f before "fall".
8. SOUND-PICTURE: f948 lightning crackle; **f952-954 axe chop impact**; f957-959 lightning strike + thunder; f960 sign rattle; **f963-966 tree rip/uproot**; f966-972 tornado whoosh; f972-986 sky-opening swell (choir-like?) [picture only]; f973+ umbrella flutter; f1034 sigh (character); **f1057 chair crash into the grass**; f1058-1062 chair rattle.
9. CHANGES: camera 940, 951, 955, 958, 966, 987, 1001, 1046, 1059 (9); character pose 939, 943, 946, 952, 954, 1034, 1036, 1047, 1057 (9); face 943, 1034, 1035, 1036 (4); FX/prop 948, 954, 957, 960, 963, 968, 972, 973, 1047 (9); captions 16. Longest run where only the caption changes: none (the camera always moves); the tow guy's body+face hold 1036-1046 (11 f) with the camera settling.

## S5: f1070-1071 (2 f in range)
Hard cut in at 1070. Garage interior (#8a716c / #6d5f5d / #373332, luma 0.44, sat 0.18), the wrecked cruiser with a cracked windscreen, the tow guy standing on a red ramp, smug face. Camera: slow push already moving (scale 1.009/f). Captions "The" (to 1071), "second" from 1072. Remaining blocks: see the log for f1072-1428.

---

## Character design sheets

### Sheriff (first full body f865; measures f770 face, f880 body)
- Crops: f770 x 380-900 y 550-1050 (face770.png); f880 x 280-820 y 380-1420 and x 250-850 y 1150-1650.
- H: f770 297 px (fill x 556-852 at y 882); f880 338 px (fill x 363-700 at y 860, 31 % W).
- Head: round circle [aspect ≈ 1.0, top hidden by the hat; uncertain]. Fill #fbf7f4 lit, #e7dae4 lilac shade band (lower right, 1 cel band); in the car a grey hat-shadow card with a jagged edge on the upper right of the head (f770-815).
- Outline: #330b03-#3c2e2b dark warm brown; f880 left side 7 px (2.1 % H); f770 right 4-5 px (1.5 % H). Monoline.
- Hat: campaign/ranger hat, brown #816041 with painted darker patches and a light highlight stroke, dark band, a white button rivet, 3-4 px dark outline; gold aviator sunglasses resting on the brim (specular streaks).
- Eyes (neutral/scared set, f770): open rings 64-70 px wide (21.5-23.6 % H), ring 7-8 px black, pupil dot 10 px (3.4 % H), spacing centre-to-centre 67 px (22.6 % H), rings touching; eye centre at about 57 % of the head height [uncertain, top hidden]. Angry set (f880): flat dark wedge eyes under V-brows (brows 38-44 px thick bars). Rage set (f884+): red glow eyes.
- Nose: none. Moustache: brown #613f24 bushy bar with hatched texture, about 45 % H wide; mouth: rectangular gritted teeth under the moustache.
- Neck: none (the head sits on the collar).
- Torso (f880): khaki shirt #bba772 with 2 flap pockets, 3 buttons, an epaulette bar, a gold star badge, a dark belt with a silver square buckle; bean shape, height 0.91 H (y 1023-1330), width about 0.83 H (x 385-665 at y 1200), rounded bottom.
- Arms: **curved noodle**, about 20 px (5.9 % H) dark #2a1d1f lines, hanging in bowed curves; hands dark round mittens about 25 px (7 % H); fingers none.
- Legs: **curved noodle** (bowed out, no hard knee), about 20-24 px thick, length 0.87 H (1330 → sole about 1625); feet small dark tips (≤ 0.12 H).
- Total height ≈ 2.82 H (head top about 676 → sole 1630).
- Shading: flat colour + one shade band on the head; clothing flat with outline details (pockets and buttons drawn as lines/discs), painted hat. Sits in the 3D set as a flat card facing camera; takes the scene tint (head greyer in the overcast f900+); no visible cast shadow at f880 (the cracks cover the ground) [uncertain]; no DOF blur on him.
- Costume cue: ranger hat + sunglasses + star badge.

### Pedestrian "Visor walker": in S1 above (f745).

### Tow-truck guy (first f939 small BG; measured f1040, crop x 300-1000 y 950-1800)
- H ≈ 250 px (outline about x 440-695 at y 1150-1180, incl. the brown side hair inside the outline) [±10 px].
- Head round; white fill; brown hair patches at the sides/back (#6b3d22 [approx]); trucker cap red #c8202a / white front panel with a dark outline.
- Outline about 5-9 px dark (2-3.5 % H) [rough scan: right edge 5-9 px runs].
- Eyes: half-lid deadpan (flat lids with a dark lower arc), small pupils; brows short dark arcs; mouth tiny "~" (cat-mouth).
- Torso: teal shirt (#1f9d8c range) with white piping and a pocket, bean, seated; arms **curved noodle** about 15-18 px, hand dark round mitten about 25 px (10 % H); legs seated **curved noodle** (thigh along the seat, shin down: one smooth bend, knee interior about 70-80° in the seat), feet small dark.
- Total height n/a (seated). Shading flat + soft grey shade on the head's shadow side. Sits in a 3D lawn chair (aluminium tubes + green/navy checked webbing), casts a soft shadow into the grass.

---

## Counts summary (f715-1071)
- Shots touching the range: 6 (S0 tail, S1-S4 complete, S5 head); complete in range: 4. Joins: 5, all hard cuts.
- Camera moves: 21 (S0 1; S1 3; S2 3; S3 5; S4 9). Still frames: 21 of 357 (5.9 %); longest still run 6 f (835-840).
- Characters: 3 (sheriff, pedestrian, tow guy).
- Actions: 10 rows (incl. 1 locomotion cycle) + 7 holds.
- Face events: 9 (incl. the held initial states). Lip-sync runs: 0.
- Assets: 22 rows.
- Caption events in range: 40 (incl. "going" ending at 720 and "The" running to 1071); offset to VO median -1 f (range -5 to +1); all hard swaps; 2.7-3.9 captions/s.
- Visual-change classes (S1-S4): camera 19, character pose 19, face 7, FX/prop 19, caption 39.

## NEW vs master guide (with evidence)
1. **Hard cuts only, no dissolves**: 5 of 5 joins in this range are hard cuts (blend weight 0 → 1 in one frame at 733, 816, 861, 939, 1070). The guide says about 85 % dissolves and ≤ 5 fast joins per video (a4, b). This 12 s action passage cuts hard every 1.5-4.4 s.
2. **Smear on a character action**: a 2-frame white blade smear on the axe swing (f952-953). Guide c: "no squash/stretch/smear on characters" (m.5 notes a 1-frame slap smear in #22 only).
3. **In-shot relight inside a take**: overcast storm (luma 0.36 f960) → clear god-ray sky (0.65 f990, 0.67 f1040) within S4, no join; the guide puts palette flips across joins (a15).
4. **Character-centred orbit + pull-out** (S3 891-914, scale 0.646, 43 % W swing, ease-in-out), not in the guide's move list (it lists orbit only in passing).
5. **Crash punch-in in 3 f** on the chop (951-953, ×1.29), shorter than the guide's 9 f crash push (a8); plus an impact jolt (one hit + 6 f decay) at 826 and 929, not alternating like #22's.
6. **Camera speed into a hard cut**: S2 accelerates into the cut (1.42 % W/f at f860) and S4 is still moving at f1069; the guide states this for dissolves only.
7. **Parallax 4.5:1** (road 25 px/f vs sign/clouds 5.5 px/f, f734-737), above the guide's "FG ≈ 2× BG" (e).
8. **Limbs are curved noodles** on all three characters (no hard elbow/knee in these frames), against m.2 "jointed, real elbow and knee". Thickness 5.9-6 % H fits the 5-7 % H rule.
9. **Faces held long, no blinks**: sheriff O-eyes 83 f (733-815), rage 55 f (884-938), tow guy deadpan 34 f (1036-1069); swaps 0.4-0.6/s in this range, at or under the low end of a11 (0.5-3.4/s).
10. **Head turn as a 2-frame snap with 1 in-between drawing** (tow guy 1034-1036), fitting m.3 "1-3 f" changes.
11. **Prop delivered by FX** (lightning delivers the axe f928) and a sky vortex scale pop (about ×6 in 14 f, 972-986): flat 2D FX + volumetric beams, more FX in 12 s than m.5's "1-3 uses per video".
12. **Pedestrian walk cycle on ones**, cadence ≈ 11-12 f per step [uncertain ±1], with characters walking toward camera and scaling up (H 128 → about 300 px).

## CLONE SPEC (most codable parameters from this range)
1. join_type_action_passage = hard cut (5/5), shot length 1.5-4.4 s (45, 78, 83, 131 f) [f733-1070].
2. caption_offset_f = median -1 f (range -5..+1), hard swap, cap height 54 px, baseline y 1376 (71.7 % H) [f742, 40 events].
3. push_in_on_character: 36 f, ease-in-out, peak at p 0.43, BG scale ×5.0 / head ×3.8 (130 → 500 px) [f752-787].
4. truck_with_vehicle: linear 0.18-0.22 % W/f for 18 f, subject locked ±1.8 px/f [f734-751].
5. parallax_FG_BG = 4.5 (road 25 px/f : BG 5.5 px/f), 3 layers [f734-737].
6. impact_jolt = 1 hit (ty 1.26 % W, +1.3 % scale) then 6 f decay, starting 1 f after contact [f825-831; f929-933].
7. crash_punch_in = ×1.29 in 3 f on the hit frame [f951-953].
8. ease_in_into_cut = speed rising 0.13 → 1.42 % W/f over 20 f, still accelerating on the cut frame [f841-860].
9. orbit_pullout = 24 f, scale 0.646, 43 % W swing, ease-in-out, subject centred [f891-914].
10. car_impact_recoil = rear pitch-up about 10-12° peak at +3-4 f, settle by +9 f, 1 bounce [f825-834].
11. outline = 2.1 % H (7 px at H 338) on the sheriff; 3-10 px on the walker (thicker on the shaded side) [f880, f745].
12. limbs = curved noodle, 5.9-6 % H thick, round dark mitten hands 7-10 % H, no fingers [f745, f880, f1040].
13. body_proportions_sheriff: torso 0.91 H, width 0.83 H, legs 0.87 H, total 2.82 H [f880].
14. eyes_O_set = rings 21.5-23.6 % H wide, ring 2.5 % H, pupil 3.4 % H, spacing 22.6 % H [f770].
15. face_hold = 34-83 f with no blink; swap = hard, 1 in-between max for a head turn [f733-815, f1034-1036].
16. walk_cadence ≈ 11-12 f per step, on ones [f733-757, uncertain ±1].
17. chair_tip_fall = rigid unit rotation about 9°/f over 10 f, land + 1 rebound (16 px), settle 2 f [f1047-1060].
18. smear = 2 f white arc on a fast prop swing [f952-953].
19. sky_reveal_scale_pop = about ×6 in 14 f, ease-out [f972-986].

## Open [uncertain] items
- Walk cadence ±1 f and poses per step (identical legs make left/right ambiguous).
- Head aspect for all three characters (hat, visor and cap hide the head top).
- Tow guy H ±10 px, outline width; pedestrian visor hex.
- Parallax in S2-S4 not measured (no clean pan with separable layers).
- S3 862-888 ease class (ease-in-out vs ease-out, p ≈ 0.3).
- Chair fall g is in screen space with the camera tilt not subtracted.
- Car pitch angle and the overshoot dip at f833 are estimates from the strip.
- Axe flight path (colour tracking was polluted by the red rage FX and the sign).
- The S0 in-join (about f685-688) is outside this range and was not judged.
