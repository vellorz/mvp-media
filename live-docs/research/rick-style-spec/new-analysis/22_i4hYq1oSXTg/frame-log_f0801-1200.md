# Frame log: 22_i4hYq1oSXTg "How One Cart Stopped an Entire Army" (9,235,908 views), frames 801-1200

- Video: 1080x1920, 30 fps, 2,005 frames. Range: f801-f1200 (t 26.667-39.967 s), 400 frames.
- Method: I viewed all 400 frames on contact sheets sheet_f0793-0816 to sheet_f1177-1200 (17 sheets), plus sheet_f0769-0792 (context before) and sheet_f1201-1224 (context after). I opened single 540x960 frames at every boundary (862-878, 1096-1114, 1136-1139, 1169-1177). I pulled full-res PNGs with ffmpeg for f820, 890, 960, 1060, 1120 and 1190 and measured them with PIL (getpixel, row/column profiles, luma/sat percentiles, 6-colour median-cut palette).
- Tools: `rea-video tiles` at every 1/30 s for 28.65-29.30 s, 30.00-30.45 s, 36.50-37.15 s, 37.75-38.05 s and 38.80-39.30 s (files /root/work/zoom/22_i4hYq1oSXTg_tiles_{862,901,1096,1134,1165}_*.jpg). I also ran my own per-frame metrics over f780-1214: mean abs diff, 32-bin luma-histogram diff and phase-correlation shift/peak on the top 330 rows at 270x480 (/root/work/zoom/22_diff.txt, 22_pc801.txt). Blend-alpha fit was tried, but camera motion on both sides spoiled it, so I took the dissolve edges from visual inspection. I used a scale-search match for slow push-ins.
- rea-video decompose package: /root/work/out/22_i4hYq1oSXTg/ did not exist at the start or at the end of this work, so I make no agreement call (see section R).
- Words: transcripts/txt/22_i4hYq1oSXTg.words.tsv. Word frame = round(t*30)+1.

## Answer to the brief's question: one long take or several shots?
**Several shots.** The auto detector found nothing between f440 and f1104, but there is a **10-frame cross-dissolve at f866-875 that it missed** (day castle → rainy night rampart, on "night,"). It is clearly visible on sheet_f0865-0888: the lantern and the cart wheel ghost in from f866, and the green stump and rope ghost out until f873-874. The detector probably missed it because both sides are mid-camera-move (diff 13-17 on every frame) and the luma ramps gradually from 0.42 to 0.25.
Inside 801-1200 I found **no hard cut, no whip and no jump cut**:
- The only isolated single-frame spike is **f1137→f1138**: diff 22.7 against neighbours of 2.3 and 8.3, phase-corr peak 0.82 → 0.06, shift (+9,+5) px @540. It is a **one-frame camera jolt/bump (screen-shake hit)**, 3 f after the VO word "slam" (37.80 s = f1135). Composition, set, character and pose all stay the same, so it is not a join.
- The f905 phase shift (−36 px) is the start of a fast eased pull-out/truck. It is continuous on the 1/30 s tiles (22_..._tiles_901_*).

Within the range there are 4 shots (A tail, B, C, D head) and 3 joins. All 3 are dissolves, 5-10 f long. Shot B (f874-1099) is a 7.5 s one-take with 7 camera beats.

## Shot table
| shot | frames (visible in range) | start-end s | dur | in | out | camera summary | complete |
|---|---|---|---|---|---|---|---|
| A | ≤769 (seen on context sheet; earlier start not verified, auto join at 426+14 suggests ~f440) - 865 (clean), blends out 866-874 | ≤25.600-28.833 | ≥97 f (3.23 s) seen | n/a (before range) | dissolve 866-875 | eased pull-out + crane-down from the slap (f781) settling f836-839 (3 f near-hold), then slow push-in f840-865 toward the general | false |
| B | 874 (first clean) - 1099 (last clean) | 29.100-36.600 | 226 f (7.53 s) | dissolve 866-875 | dissolve 1100-1109 | 7 beats: crash push-in 874-884, hold-creep 884-897, push 898-904, fast pull-out/truck 905-915, slow truck-left drift 916-977, hold-creep 978-1008 (+7.5 % scale), arc-right/push 1009-1033, hold-creep 1034-1081 (+4-6 %), creep 1082-1099 | true |
| C | 1110 - 1170 | 36.967-38.967 | 61 f (2.03 s) | dissolve 1100-1109 | dissolve 1171-1175 | near-static locked framing with very slow push (+2.5 % in 26 f, f1111-1137), 1-f camera jolt at f1138 on "slam", then creep (+1.5 % f1143-1170) | true |
| D | 1176 - 1200 (continues to ~1210, dissolve out 1211-1215 per sheet_f1201-1224, auto 1213/4) | 39.167-39.967 | 25 f in range (≈35 f total) | dissolve 1171-1175 | dissolve ~1211-1215 (outside range) | low dolly forward through grass with right truck. The umbrella general drifts from x 52 % to 78 % W (f1176→f1200). | false |

## Joins (first blended frame inside range)
| # | first-last blended | len | type | bridge | auto | VO / phrase onset |
|---|---|---|---|---|---|---|
| J1 | 866-875 (ghost of the outgoing set visible to f873-874, ±1) | 10 f | cross-dissolve during motion + time/mood (day → rainy night) | **Position-matched character bridge**: the general (red coat) keeps his screen spot, head at x≈55 % W, y 35-45 % H, before and after. **Round→round**: rope coil bottom-left (x≈40 %, y≈66 %) dissolves into the cart wheel (x≈35 %, y≈78 %). | **missed** (added) | caption "night," (863-873); VO "night" 28.80 s = f865, so the dissolve starts 1 f after the word |
| J2 | 1100-1109 (faint roof ghost at f1099; clean by f1110) | 10 f (auto said 1104 / 12 f → first frame corrected by −4 f, same join) | time dissolve (rainy night → dawn), grade ramp inside the blend | Same cart and same general (now asleep on it). Not position-matched: the general's head moves from x 62 %, y 30 % to x 27 %, y 38 %. | confirmed (start corrected) | "The next morning": caption "next" (1097-1103) → "morning," (1104). The dissolve starts on "next" (36.60 s = f1099). |
| J3 | 1171-1175 (ghost of the sleeping head still at f1175; clean at f1176) | 5 f (auto 1169 / 6 f → confirmed within ±2) | cross-dissolve during motion, scene change (wall top → field army) | **Thematic bridge**: "human umbrella" → a general under a real parasol (round, top-centre-right). Not position-matched (head x 30 % vs parasol x 60 %). | confirmed | "and the army": dissolve on "and the" (1167-1173). The caption swaps to "army" at f1174, mid-blend. |
Rejected auto candidates in range: none. Both 1104 and 1169 are real, and 1104 starts 4 f earlier than reported.

---
## Shot A (tail, f801-865 + out-blend 866-875) - day castle courtyard, "slaps his hand so hard the whole fort hears it. That night,"

**0. Timing.** Seen from f769 (the shot continues from before the range; the f781 slap and red swoosh arc are inside it). Clean last frame f865 (28.800 s). In: n/a. Out: J1 dissolve 866-875, 10 f, bridge = general + rope coil→wheel. In-range duration 65 clean frames (2.17 s).

**1. Typography.** System caption: heavy grotesque sans of the Arial Black / Helvetica Black class (double-storey a, flat terminals), weight ~900, normal width, roman, lower case as spoken. Measured on f820 "the whole": white #FFFFFF; ascender/cap top y 1323, baseline y 1376 → cap/ascender height **54 px @1920 (2.8 % H)**; x-height 40 px (measured on f1120); baseline at **71.7 % H**; centred; box 355-721 px wide = 34 % W. Tracking ≈ 0 (default), kerning default, word space ≈ 24-26 px, single line (leading n/a), no ligatures, rag, widows or orphans. Outline black ~6 px (f1120 'l' stem: white 15 px with 6 px of #000000 on the left); drop shadow down-right, about 4-6 px dark, merging with the outline on the right. No glow, bevel, path or warp. Hard swap on one frame. In-world text: none legible (blue banners carry a white dragon emblem, no letters).

**2. Color (f820).** Luma 0.39, sat 0.40, p2 0.056, p98 0.873. Palette: #203f29 grass 28 %, #85857b stone 19 %, #515a51 17 %, #626e60 15 %, #c5b4af lilac-pink sky 12 %, #4e373c 9 %. Accents: red general coat (≈#a8304a, [uncertain] from the 540 frame), cobalt banners, terracotta tower roof. Warm-pink dusk sky against blue-grey stone = split-complementary. Corner/centre luma 0.66 (soft vignette from the dark FG grass).

**3. Composition.** The focal point is the general on a raised grass stump at centre, x 50-58 %, y 40-55 % (f855-865), with a crowd of 8-10 soldiers behind in an arc. FG blurred grass occupies the bottom 30-40 % (f817-848). MG is the stump and characters, BG the wall with banner, arched gate and red-roofed tower. The wall top runs diagonally from top-left to mid-right as a leading line. Headroom is large (top 45 % is wall and sky) in the wide part, f817-848. Density: about 14 props/figures counted on f830 (banners ×3, gate, pagoda balcony, tower, cart wheels, ropes, fence, stump, 8+ soldiers).

**4. Illustration and character.** Characters are flat 2D drawn cut-outs with dark monoline outlines. In the wide (f830) heads are about 5-7 % W [measured on the 540 sheet, ±1 %]; at f865 the general's head is about 13 % W. Bodies: the general is a long **tube coat that flares to the hem**, about 1.3× head width at the shoulder and 1.6× at the hem, with rounded corners; he has stick legs and stick arms. Soldiers are short bean/tube bodies of about 1.0-1.2× head width, with stick legs.
   - **Priority A (set):** the castle wall is 3D geometry with a **painted, drawn brick texture**. Each brick has a dark ink grout line and a hand-drawn **crack line** zig-zags down the wall (f845-865, x≈62 % W). The courtyard stump and turf are low-poly blocky shapes, with painted grass tufts and real 3D grass blades in the FG. Geometry is clean but chunky (stepped turf blocks f793-812).
   - Measured example from f1120, the same wall material at dawn: grout line **4-6 px @1080, #01001c-#000015**, slightly wobbly; stone fill mean #373454 with std 3 per channel (flat with faint blotches).
   - No gloss on the stone. The dark wall below the general (f855) is shading from 3D light, not painted.
   - **Priority B (bodies):** the general's arms are thin sticks, about 6-8 px @1080 in the wide. The slapping arm is bent at the elbow at f781-792 (out of range). In range, one pose change: the general turns his head (f800-806, back-of-head visible at f802) and then stands front-on, hands at his sides. The slapped soldier's helmet lands back on him at about f820, with a dazed face.
   - Faces in range: general f799 angry → f802 turning → f806 neutral front → f807 smug → f863 half-lid. The helmet soldier winks one eye at f855-865 (monocle-like squint).

**5. Lighting, 3D, camera.** Soft dusk key from the right/back (pink sky), warm bounce on the gate interior, AO under the stump, depth-of-field blur on the FG grass (f817-848, heavy) and a slight haze on the far mountains. Camera continues from the slap: an eased **pull-out + crane-down**. Per-frame diff falls from 14.4 (f801) to 1.2 (f838), so it settles to a near-hold at **f836-839 (3-4 f)**. A **push-in starts at f840** and ease-in accelerates it to diff 17 by f855-865. That push carries straight into J1 (the outgoing move is already running, as in guide §b step 1). Lens feels about 24 mm, perspective, low angle near grass level.

**6. Motion.** Pose-to-pose cut-out snaps. The helmet tumbles on an arc (f781-820, prop on ones). Camera eases out then eases in. No squash or stretch, no motion blur on characters.

**7. Tracking.** None. The caption is screen-locked.

**8. Cuts.** Out via J1 (missed by auto). No cut inside the in-range part.

**9. Overlays.** Captions only. The red slap swoosh arc (f778-782) sits just before the range.

**10. Audio.** VO: "so (26.60) hard (26.80) the whole (27.20-27.30) fort (27.60) hears (28.00) it. (28.30) That (28.60) night (28.80)". From picture only: the music bed continues; a slap/impact SFX probably sits around f778 [uncertain: picture only].

**11. Visual-change log (f801-865).**
- f801 camera-move in progress (pull-out/crane continuing)
- f802 character: general head turn (back view)
- f806 face: general front neutral
- f807 face: general smug
- f813-820 prop: helmet falls and lands on the soldier (≈f820)
- f836 camera-move change: settle/near-hold
- f840 camera-move start: push-in
- f855 face: helmet soldier wink
- f859 face: general eyes-side smug
- f863 face: general half-lid
- f866 join starts

Counts in range: camera 3 (801 ongoing, 836, 840); character 1; face 5; prop/FX 1. Longest run with only caption change: f836-839, 4 f.

Vocabulary extras: CM low ground-level lens, FG grass bokeh. IA: 3D set with painted textures plus 2D cut-out characters. AV: the push-in into the join lands on "night".

---
## Shot B (f874-1099) - rainy night rampart with the arrow cart, "it pours. So he throws his coat over the cart and lies on top of it like a human umbrella. One drop gets in there and we're all dead."

**0. Timing.** First clean frame f874 (29.100 s), last clean f1099 (36.600 s), **226 f = 7.53 s**. In: J1 dissolve 866-875 (10 f). Out: J2 time dissolve 1100-1109 (10 f), bridge = same cart and general.

**1. Typography.** Same caption system as shot A. f960 "lies on": ascender top y 1322, baseline 1376, box x 419-660 = 22 % W. 29 caption events (see list). In-world text: none legible. The general's "One drop gets in there and we're all dead" is a quoted line and gets **lip-sync** (see 4), but no speech bubble.

**2. Color (f890, f960, f1060).**
- f890: luma 0.28, sat 0.44, p2 0.070, p98 0.898. Palette #1e1b2e 23 %, #42476c 21 %, #46547d 21 %, #2a243a 16 %, #bdaeb1 9 %, #5e2c3f 9 %. Sky #444f79.
- f960: luma **0.21** (below the guide's 0.33 floor), sat 0.42, p2 0.032 (below the 0.05 floor), p98 0.749 (below 0.84). Palette #16162a 26 %, #2a2438 23 %, #454869 22 %, #323653 13 %, #403c56 9 %, #766e80 7 %.
- f1060: luma 0.37, sat 0.32, p2 0.068, p98 0.936. Palette #675d6f 22 %, #474b69 21 %, #3c2d38 17 %, #674f54 16 %, #7d6c74 15 %, #c6ae9b 9 %.
- Night blue-violet with **warm lantern emitters** (4-6 square paper lanterns, bloom). Harmony is complementary blue-violet vs amber, as in the guide's night rule. Faces are cream #fde1cc-#ffe1cd (f890 row 860-900), not white; that is the general's skin. Red coat until f915, then a beige tunic.
- Corner/centre luma 0.25 on f890 (strong vignette in the CU), 0.74 on f960, 0.49 on f1060. Rain streaks are thin blue-white lines.

**3. Composition.**
- f874-904 CU single: the general's head 43-50 % W (f890: head x≈140-410 of 540 = **50 % W**), centred slightly left, body to the bottom edge, caption over his chest.
- f916-1008 MS/wide: the cart is the hero object, lower-left to centre, wheel in the bottom-left quadrant. The general on top sits at x 40-60 %, y 30-40 %. A pagoda roof fills the top 35 %. Two soldier onlookers enter at left from f949 (x 5-15 %, y 45-50 %).
- f1034-1081 two-shot: the soldier (helmet, green coat, lantern) at FG left, head ≈30 % W (f1060). The general lies on the cart at MG right, head ≈31 % W, about 20 % of frame height higher. The diagonal between their heads is the look line.
- Density on f960: about 18 (pagoda, 6 lanterns, banner poles ×2, railing, cart, wheel ×2, arrow bundle, coat, rope coil, 2 soldiers, steps, crenellations).

**4. Illustration and character.**
- **Priority A (set):**
  - Rampart floor tiles are big painted slabs with dark ink joints and a mottled painted fill (f1120 tile fill #473e4e, std 3-4).
  - At night every hard edge of the cart, wheel, steps and railing carries a **thin bright blue-white rim/edge line, about 2-3 px** (f960 crop 22_set960.jpg: wheel rim, rope, steps). It reads like a drawn highlight stroke or toon rim light, not a soft specular, and is a big part of why the 3D looks drawn.
  - The cart is true 3D (wheels turn with the parallax). Its arrow bundle is a dense hatch of thin straight lines that reads as cross-hatching (f1060 grid of shafts).
  - The pagoda roof is 3D with painted tile rows. The distant mountain ridge is a flat silhouette card (f874-882).
  - The wet floor gets **painted ring-splash decals** (small ellipses) rather than real reflections (f960 bottom-left).
  - No gloss except a faint wet sheen on the floor.
- **Priority B (bodies):**
  - The general in his coat (f874-915) is a **long tube/bean coat**: shoulder ≈1.0× head width, hip ≈1.05×, hem ≈1.1×, corners fully rounded. Diamond-quilt pattern lines, belt with pouch and sword hilt. Stick legs about 10 px @1080 in MS.
  - Out of the coat (f916+) his body is a **beige bean/pear**: narrow shoulders (≈0.7× head) to a round belly (≈0.9× head), rounded hem, two leather straps.
  - Arms are thin black sticks (≈8-10 px @1080 in MS) that **do bend**:
    - climbing f949-960: forearm bent ≈90°, arm reaching forward to the cart top
    - lying f961-1008: both arms bent down over the cart edge at ≈100-120°
    - f1082-1086: one arm raised and bent in a wave gesture, the other bent back
    - legs bend while climbing (f957-960, knee ≈100°)
  - The soldier is a **tall tube coat** (≈1.1× head width, constant, rounded hem), chevron trim down the front, stick arms. One bent arm holds the lantern by its handle (f1036-1099), the other hangs straight. The helmet is a broad-brimmed metal kettle hat about 1.6× head width.
  - Distinct body poses: general 6 (stand front 874-915; turn and walk 937-948; climb 949-960; lie 961-1081; wave-gesture 1082-1088; lie-settle 1089-1099), about 37 f per pose on average. Soldier 2 (stand, lantern lift 1037).
  - Overlap: the coat flutters and drapes (prop cloth sim, 916-936). Body squash: none.
- Faces (hard swaps):
  - general: 874 smug half-lid; 886 O-eyes open mouth (drop hits head); 898 eyes up; 905 O-mouth; 907 eyes shut; 909 smug half-lid; 935 eyes shut, open mouth; 937 wide eyes; 958 alarmed; 979 eyes shut; 981 deadpan half-lid
  - lip-sync f1024-1081: about 30 mouth swaps in 58 f (every ≈2 f), visemes closed / o / open / wide-teeth / grin
  - general after the line: 1082 wide-eyes grin; 1090 wide eyes, mouth shut; 1095 deadpan
  - soldier: 1029 enters wide-eyed; 1058 squint; 1060 wide eyes; 1095 half-lid
  - Total ≈18 face swaps plus about 30 visemes.
- Outline: general head in CU (f890 row 900) has a dark #221418-#261928 band about 9-12 px @1080 (≈3.5 % of head width). Line colour is dark warm violet-brown, not pure black.

**5. Lighting, 3D, camera.**
- Lighting: cool moon/ambient key from top-left, warm lantern fills with bloom, contact shadows of the cart and wheels on the tiles (hard-edged, f960), AO under the cart. DOF: soft BG at f1034-1081 (blurred towers in the rain). Haze/rain fog fills the BG.
- Camera beats (from the phase-corr and diff series):
  1. **crash push-in** f874-884, ease-out, diff 14 → 6; head grows from 12 % to 43 % W in 10 f, landing on "pours." (f882-883)
  2. hold-creep f884-897 (corr 0.5-0.66, +1.5 % scale in 7 f)
  3. small push f898-904
  4. **fast pull-out/truck-left** f905-915; the lantern enters frame at left on f906
  5. slow truck-left drift f916-977 at about 2-4 px/f @540
  6. hold-creep f978-1008: +7.5 % scale over 24 f (scale-search f984→1008), i.e. a slow push
  7. **arc-right + push-in** f1009-1033 (shift −5 px/f, diff up to 18.9), landing as "One" starts
  8. hold-creep f1034-1081: +6 % over 47 f
  9. creep f1082-1099 into J2
- The camera never fully stops: the minimum per-frame diff is ≈1.9 at f1071, from rain and lip motion, and scale creep continues.

**6. Motion.** Character snaps on 2s-3s. The coat throw is a smooth cloth/prop arc (on ones) of 21 f (916-936). Raindrops are an FX layer on ones. The drop on the forehead bounces at f885-900. Lip-sync is on 2s. Camera easing is in-out.

**7. Tracking.** None. The caption is screen-locked. The FX raindrop is attached to the general's face (moves with the head as one layer), a parented layer rather than a tracked one.

**8. Cuts.** In J1 (missed by auto), out J2. No cut inside the shot. f905 is a camera move, not a cut (verified on 1/30 s tiles).

**9. Overlays.** Captions only. Rain streak FX layer over everything except the caption.

**10. Audio.** VO "it (29.20) pours (29.40) So (30.10) he throws (30.20-30.30) his coat over the cart (30.60-31.40) and lies on top of it like a human umbrella (31.80-33.50) One drop gets in there and we're all dead (34.10-36.00)". The transcript has a "[music]" tag at 30.13. From picture only: a rain bed and a drip "plink" around f885 [uncertain: picture only]. The quoted line is character-voiced (it is lip-synced).

**11. Visual-change log (f874-1099).**
- f874 camera start (crash push)
- f884 camera change (hold-creep)
- f885 prop/FX: drop hits head
- f886 face O-eyes
- f889-900 prop: drop slides down
- f898 camera push; face eyes up
- f905 camera fast pull-out; face O-mouth
- f907 face shut
- f909 face smug
- f916 prop/character: coat comes off, beige body revealed
- f916 camera drift
- f916-936 prop: coat flies, drapes over the cart
- f935 face
- f937 face wide; character turns and walks
- f949 character climb; 2 soldiers enter left
- f958 face
- f961 character lies down
- f978 camera hold-creep
- f979 face shut
- f981 face deadpan
- f1009 camera arc/push
- f1024 lip-sync starts (counted as 1 face event per word group: 1024, 1029, 1036, 1045, 1057, 1063, 1070, 1077)
- f1029 soldier enters FG left
- f1034 camera hold-creep
- f1037 character: soldier lifts lantern
- f1058 face soldier squint
- f1060 face soldier wide
- f1082 character: general wave gesture; face grin
- f1090 face
- f1095 faces deadpan (both)
- f1100 join

Counts: camera 9; character 7; face ≈26 (18 swaps + 8 lip-sync groups; about 30 individual visemes); prop/FX 4. Longest run with nothing but caption change: **≈10 f** (f1049-1056 and f1063-1069 hold only lip-sync and creep). With lip-sync counted as change, there is no run longer than 4 f.

Vocabulary extras: S rim/edge highlight strokes 2-3 px, cool white. DL hard contact shadows, lantern bloom, rain fog. CH viseme set 5. AV crash push lands on "pours.", arc lands on "One".

---
## Shot C (f1110-1170) - dawn on the rampart, general asleep on the cart, "morning, ladders slam against the walls and the"

**0. Timing.** f1110-1170 (36.967-38.967 s), **61 f = 2.03 s**. In: J2 (1100-1109, 10 f, time dissolve). Out: J3 (1171-1175, 5 f).

**1. Typography.** f1120 "ladders": ascender top y 1323, x-height top y 1337 (x-height **40 px**), baseline y 1376, box x 402-695 (27 % W). 'l' stem 15 px white with 6 px black outline. Shadow 4-6 px down-right, merged with the outline. 6 caption events.

**2. Color (f1120).** Luma 0.40, sat 0.30, p2 **0.023** (below the guide floor), p98 0.973. Palette #4e3c44 29 %, #302638 19 %, #5e4d53 15 %, **#f7e5d8 dawn sky 15 %** (sample #f5e0d6), #86635a 13 %, #c9a49b 8 %. Peach/mauve dawn: a warm sky against blue-violet stone. Corner/centre 1.09 (bright sky corners, no vignette). Accents: cobalt banner and vermilion pagoda columns.

**3. Composition.** The cart is at the left-centre third (x 10-70 %, y 35-65 %). The general's head is small (≈12 % W, x 27 %, y 38 %). Ladders appear on the parapet at right (x 70-90 %). Sunlit sky and ridge take the top-right 40 %. Long cast shadows of the cart legs fall diagonally toward the bottom-right (f1153-1170) as leading lines. Density ≈12.

**4. Illustration and character.**
- **Priority A (set):** stone parapet bricks with ink grout lines **4-6 px #01001c** and a slightly uneven hand-set grid (f1120 rows 820-850). Fill #373454 has a faint blotch texture (std 3). Floor slabs are painted with mottled fill and dark joints. The far ridge is a painted backdrop card with a soft sun-glow gradient. The cart has drawn wood-grain lines. No gloss; small specular sparkles on the wheel hubs only.
- **Priority B (bodies):**
  - The general lies on his side, then stands up. The beige bean body is about 0.9× head width.
  - Legs: bent knee ≈90° while lying (f1110-1149), straight when standing (f1150+). Arms: one bent arm on the cart edge.
  - Poses: 2 (asleep 1110-1149, stand-up 1150-1170). The stand-up is a 3-frame snap, f1150-1152 (pose-to-pose).
- Faces: 1110-1137 asleep with sweat-line eyes; 1138 one eye open; 1140 wide O-eyes; 1151 half-lid smug; 1155 deadpan.

**5. Lighting, 3D, camera.**
- Lighting: low warm sun key from the back-right, long cast shadows, rim on the cart edges, sun glow/bloom on the horizon, aerial haze on the ridge.
- Camera is **near-static**: phase-corr peak 0.81-0.92 and zero shift every frame from f1110-1137, with scale creep +2.5 % over 26 f, i.e. ≈0.1 %/frame, a very slow push.
- f1138: **1-frame camera jolt** (+9/+5 px @540, peak 0.06) 3 f after "slam" (f1135). After it, creep resumes (+1.5 % f1143-1170).
- This is the slowest camera in the range: a near-static hold of **28 f (0.93 s)**. It stays within the guide's "no static hold > 1.5 s", but it is a deliberate calm beat before the impact.

**6. Motion.** The impact is sold with a single-frame camera bump, not with squash. Ladders appear by hard pop: one at f1115, more at f1141, with no slide-in (they are simply there on the next frame).

**7. Tracking.** None.

**8. Cuts.** In J2, out J3. f1138 is a jolt, not a cut.

**9. Overlays.** Captions only.

**10. Audio.** VO "morning (36.80) ladders (37.30) slam (37.80) against (38.10) the walls (38.40-38.50) and the (38.90-39.00)". From picture only: a ladder impact SFX probably at f1138-1141 [uncertain: picture only].

**11. Visual-change log.**
- f1110 camera creep
- f1115 prop: ladder 1 pops in (5 f before "ladders" at f1120)
- f1138 camera jolt (screen-shake hit); face one eye open
- f1140 face wide
- f1141 prop: more ladders pop onto the parapet
- f1150 character stands up
- f1151 face smug
- f1155 face deadpan
- f1171 join

Counts: camera 2 (creep start, jolt); character 1; face 4; prop/FX 2. Longest run with nothing but caption (and sub-pixel creep): **f1116-1137 = 22 f (0.73 s)**.

---
## Shot D (f1176-1200 of ≈1176-1210) - enemy army charging across grass, "army charges."

**0. Timing.** First clean frame f1176 (39.167 s). In range to f1200 = 25 f (0.83 s). The shot runs to about f1210 and then dissolves 1211-1215 into the courtyard group (sheet_f1201-1224; auto 1213/4). In: J3 (5 f).

**1. Typography.** "army" (1174-1184), "charges." (1185-1204, spans the range end). f1190: baseline y 1376 (white text bbox polluted by white faces, so the box was measured on the text rows 1323-1376 only).

**2. Color (f1190).** Luma 0.45, sat 0.44, p2 0.039, p98 0.956. Palette #1f361d grass 25 %, #878597 16 %, #555c3e 16 %, #c3b0ad 16 %, #4f4229 14 %, #ecdac9 12 %. Sky #b9acca to #6277d0 (lavender to cobalt gradient). Accents: saturated **yellow army livery/shields** (≈#e8b820 [uncertain, from the 540 frame]) and a gold dust cloud. Palette flips across J3 from dawn peach to bright day: cobalt, green and yellow (guide rule 15).

**3. Composition.** The umbrella general is the focal point, high at centre-right (parasol x 55-80 % W, y 25-35 %; head ≈8 % W). FG has blurry grass, MG ranks of 15-20 soldiers with heads ≈5-12 % W, BG a dust cloud, banners and mountains. Dense: about 30 figures plus 6 banners. Low eye-level from the grass.

**4. Illustration and character.**
- **Priority A (set):** the field is real 3D grass with painted-looking blades, a volumetric dust cloud, and painted mountains with soft-edged forms. It is not inked, so this set looks the most "3D rendered" in the range. The drawn feel comes from the characters and the flat-painted banners.
- **Priority B (bodies):** soldiers are **short tube/bean bodies** (≈1.0-1.1× head width, rounded hems) with big chevron shields, almost no visible limbs, and bobbing in a walk loop. The general is a tall bell-shaped lamellar coat (hem ≈1.6× head width) with horned helmet and parasol.
- Faces: the general shouts, mouth open throughout. Soldiers have angry brows. About 2 face swaps visible (f1188 soldier, f1197).

**5. Camera.** Low **dolly forward + truck right** through the grass (diff 11-18 every frame, shift −1 to −2 px/f); continuous. Haze, DOF on the FG grass, bright daylight, cloud sky.

**6. Motion.** Army bob loop on 2s; parasol sway.

**7. Tracking.** None.

**8. Cuts.** In J3. Out ≈1211 (outside range).

**9. Overlays.** Captions.

**10. Audio.** VO "army (39.20) charges (39.50)". From picture only: a charge/roar is implied [uncertain: picture only].

**11. Visual-change log (in range).**
- f1176 camera dolly
- f1176-1200 army walk loop (character)
- f1188 face
- f1197 face
- f1200 range end

Counts: camera 1; character 1 (loop); face 2; prop 0. Longest static run: 0 (continuous dolly).

---
## Caption event list (on, off, text, dwell, VO word frame, offset = on − word frame)
| on | off | text | dwell f | VO t (word f) | offset f |
|---|---|---|---|---|---|
| 794 | 813 | so hard | 20 | 26.60 (799) | −5 |
| 814 | 826 | the whole | 13 | 27.20 (817) | −3 |
| 827 | 839 | fort | 13 | 27.60 (829) | −2 |
| 840 | 848 | hears | 9 | 28.00 (841) | −1 |
| 849 | 854 | it. | 6 | 28.30 (850) | −1 |
| 855 | 862 | That | 8 | 28.60 (859) | −4 |
| 863 | 873 | night, | 11 | 28.80 (865) | −2 |
| 874 | 881 | it | 8 | 29.20 (877) | −3 |
| 882 | 900 | pours. | 19 | 29.40 (883) | −1 |
| 901 | 909 | So he | 9 | 30.10 (904) | −3 |
| 910 | 918 | throws | 9 | 30.30 (910) | 0 |
| 919 | 922 | his | 4 | 30.60 (919) | 0 |
| 923 | 931 | coat | 9 | 30.80 (925) | −2 |
| 932 | 938 | over | 7 | 31.10 (934) | −2 |
| 939 | 952 | the cart | 14 | 31.30 (940) | −1 |
| 953 | 957 | and | 5 | 31.80 (955) | −2 |
| 958 | 972 | lies on | 15 | 32.00 (961) | −3 |
| 973 | 980 | top | 8 | 32.40 (973) | 0 |
| 981 | 986 | of it | 6 | 32.70 (982) | −1 |
| 987 | 993 | like a | 7 | 32.90 (988) | −1 |
| 994 | 1004 | human | 11 | 33.10 (994) | 0 |
| 1005 | 1020 | umbrella. | 16 | 33.50 (1006) | −1 |
| 1021 | 1028 | One | 8 | 34.10 (1024) | −3 |
| 1029 | 1035 | drop | 7 | 34.30 (1030) | −1 |
| 1036 | 1044 | gets | 9 | 34.60 (1039) | −3 |
| 1045 | 1056 | in there | 12 | 34.80 (1045) | 0 |
| 1057 | 1062 | and | 6 | 35.30 (1060) | −3 |
| 1063 | 1069 | we're | 7 | 35.40 (1063) | 0 |
| 1070 | 1079 | all | 10 | 35.70 (1072) | −2 |
| 1080 | 1092 | dead. | 13 | 36.00 (1081) | −1 |
| 1093 | 1096 | The | 4 | 36.50 (1096) | −3 |
| 1097 | 1103 | next | 7 | 36.60 (1099) | −2 |
| 1104 | 1116 | morning, | 13 | 36.80 (1105) | −1 |
| 1117 | 1130 | ladders | 14 | 37.30 (1120) | −3 |
| 1131 | 1144 | slam | 14 | 37.80 (1135) | −4 |
| 1145 | 1152 | against | 8 | 38.10 (1144) | +1 |
| 1153 | 1166 | the walls | 14 | 38.40 (1153) | 0 |
| 1167 | 1173 | and the | 7 | 38.90 (1168) | −1 |
| 1174 | 1184 | army | 11 | 39.20 (1177) | −3 |
| 1185 | 1204 | charges. | 20 | 39.50 (1186) | −1 |

40 events overlap the range: 38 lie fully inside it, and "so hard" and "charges." straddle its edges. Dwell median 9 f, mean 10.0 f, range 4-20 f. Offset median −1.5 f, range −5…+1. There are no gaps between captions. 1-2 words per caption, never 3 here. Every caption is a hard swap, screen-locked, at full opacity over all three dissolves ("night," spans J1; "next"→"morning," spans J2; "and the"→"army" swaps mid-J3 at f1174).

## Visual-change log summary (range)
| shot | frames in range | camera | character | face | prop/FX | longest caption-only run |
|---|---|---|---|---|---|---|
| A | 801-865 (65) | 3 | 1 | 5 | 1 | 4 f (836-839) |
| B | 874-1099 (226) | 9 | 7 | ≈26 (+≈30 visemes) | 4 | ≈10 f (f1049-1056 and f1063-1069 hold only lip-sync and creep) |
| C | 1110-1170 (61) | 2 | 1 | 4 | 2 | **22 f** (1116-1137) |
| D | 1176-1200 (25) | 1 | 1 | 2 | 0 | 0 |
Total visible events ≈ 69 (excluding visemes) in 400 f, which is ≈5.2 events/s, or about 1 every 5.8 f.

## R. rea-video agreement notes
/root/work/out/22_i4hYq1oSXTg/VIDEO.md did not exist at the start or at the end of this work. At the end the folder held only shots/ (shot_001-010 first/last JPGs, with no timings) and stems/; there was no VIDEO.md, timeline.md or shots/*.md., so there is no shot list to agree or disagree with. When it appears, check that it has a boundary at about f866 (29.0 s). Like the blend detector, it may have merged shots A and B into one.

## Counts summary
- Shots touching range: 4 (2 complete: B 226 f, C 61 f; A and D partial).
- Joins with first blend in range: 3, all dissolves: 10 f, 10 f, 5 f (mean 8.3 f). Rate 3 per 13.3 s = **2.25 per 10 s**.
- 1 auto miss added (866); 2 auto confirmed (1104 corrected to start 1100; 1169 ≈1171). 0 rejected.
- Hard cuts 0, whips 0, jump cuts 0. One 1-frame camera jolt (f1138).
- Camera moves: 15 distinct beats in 400 f. Longest near-static hold 28 f (f1110-1137).
- Captions: 40, mean dwell 10.0 f, 3.0 captions/s.
- Face events ≈37 swaps (≈5.6/s on screen) plus ≈30 lip-sync visemes in 58 f.

## NEW vs master guide
1. **Night grade below the guide's floors**: f960 luma 0.21, p2 0.032, p98 0.749 (guide: luma ≥ 0.33, p2 ≥ 0.05, p98 ≥ 0.84). Dawn f1120 also has p2 0.023. Rick lets a rainy night go darker and crush the blacks.
2. **One-frame camera jolt as an impact hit** (f1138, 3 f after "slam"). The guide lists screen shake only as a vocabulary word, with no Rick example; here it is a single displaced frame (+9/+5 px @540), not an oscillating shake.
3. **Near-static hold of 28 f** (f1110-1137, +2.5 % creep) as a calm "asleep" beat before an impact. It is within rule 7 but has a much lower motion median than the guide's ≥ 4.5 (diff ≈1.5-2.6 per frame).
4. **Thematic (non-positional) bridge**: "human umbrella" → a real parasol across J3. The guide's bridge rule is about matching position; this one matches only the idea.
5. **Night edge-highlight strokes**: thin 2-3 px bright blue-white lines on the edges of the cart, wheel, steps and rope (f960). This is a strong drawn-look device that the guide's look spec does not mention. **Highly relevant to owner Priority A.**
6. **Painted rain-splash decals** (ellipse rings) on the floor instead of reflections (f960).
7. **Wall crack drawn as an ink zig-zag** on the brick wall (f845-865). Combined with 4-6 px grout lines, that is thicker than the guide's "set lines 2-4 px".
8. **Costume change by prop throw**: the coat flies off as cloth (21 f) and lands as a set dressing that the plot uses (the cart cover). It makes the body underneath visible as a bean shape.
9. **Ladders pop in on hard frames** (f1115, f1141), with no animated entrance.
10. **The detector misses a 10-f dissolve** when both sides are in strong motion with a big grade change (f866). Every dissolve in this channel is worth checking visually.
11. **Character skin is cream #fde1cc-#ffe1cd** for the general but white for the soldiers: colour coding of the hero (the guide mentions cream only for the #14 emperor).
12. **Lip-sync at ≈2 f per viseme** (f1024-1081), faster than the guide's 2-4 f range lower bound suggests as typical.

## Open [uncertain] items
- The start frame of shot A (before f769) was not verified. Auto 426/14 suggests about f440, but my detector work only covered f780-1214.
- J1 last blended frame: 873, 874 or 875 (a faint green ghost may survive at f874). Length is 8-10 f; the JSON says 10.
- Exact hexes of the red coat, the yellow livery and the lantern core were read from 540 frames and not sampled at full res.
- SFX and music: from picture only.
- rea-video comparison is pending because the package was absent.
