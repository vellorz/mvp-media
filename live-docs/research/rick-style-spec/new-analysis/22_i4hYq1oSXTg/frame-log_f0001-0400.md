# Frame log: 22_i4hYq1oSXTg, "How One Cart Stopped an Entire Army" (9,235,908 views), frames 1-400

- Video: 1080x1920, 30 fps, 2005 frames. Range: f1-f400 = 0.000-13.300 s (t = (n-1)/30).
- Method: **all 400 frames viewed** on contact sheets sheet_f0001-0024 to sheet_f0385-0408 (17 sheets), plus sheet_f0409-0432 for context after the range (there is no sheet before f1). Single 540x960 frames were cropped and compared around every join (f138-152, f171-190, f233-243, f386-398) and at the drill withdrawal (f55-62).
- Tools:
  - `rea-video tiles` at 1/30 s steps over 0.75-2.65 s, 5.75-6.25 s, 7.75-8.1 s and 12.9-13.25 s (/root/work/zoom/22_i4hYq1oSXTg_tiles_[a-d]_*.jpg).
  - Python/PIL/numpy: frame-to-frame mean abs diff (diff22.txt), phase correlation over the top 300 rows at 270x480 for camera translation (pc22.txt, in px @1080), a scale+shift search for push/pull (sc22.py), a two-endpoint alpha fit for dissolves (fit22.py), and white-pixel change in the caption band for caption on/off (cap22.py).
  - Full-res frames extracted with ffmpeg (f1, 20, 46, 72, 80, 109, 130, 160, 200, 230, 250, 290, 300, 340, 378, 400). f1, 109, 290 and 400 were checked against the f/ JPEGs as the same frame. These were used for hex, luma, outline and caption pixel measures.
  - words.tsv for VO times.
- rea-video decompose package /root/work/out/22_i4hYq1oSXTg/ **did not exist** at start or at end of this work, so there are no agreement notes (see section "rea-video agreement").
- Units: px are @1080 width unless marked @540. "W" = frame width, "H" = frame height.

---
## 1. Shot table

| shot | first f | last f | start-end (s) | dur (f / s) | in | out | content | camera |
|---|---|---|---|---|---|---|---|---|
| S1 | 1 | 148 | 0.000-4.900 | 148 / 4.93 | (video start, no transition) | dissolve f140-148 (9 f) | hero cranks a brace drill into a big upright plank (MS) → CU drill → whip-crane up over the fort gatehouse → valley with marching army → push to general on palanquin-cart | one take in 6 moves: drift, crash push, CU hold, whip tilt/crane, forward push, slow drift |
| S2 | 140 | 186 | 4.633-6.167 | 47 / 1.57 | dissolve f140-148 | dissolve f174-186 | low side angle on general standing on red cart, soldier walking in FG, fort wall + gate BG, dust puff MG | slow push (scale 1.01 in 22 f), near-static |
| S3 | 174 | 241 | 5.767-8.000 | 68 / 2.27 | dissolve f174-186 | dissolve f236-241 | soldiers inside gateway at a grindstone (chain-mail pair, bearded green tunic); truck reveals blond blue-tunic soldier + kettle-helmet soldier | continuous truck left (content slides right 16-48 px/f), slight push at end |
| S4 | 236 | 394 | 7.833-13.100 | 159 / 5.30 | dissolve f236-241 | dissolve f389-394 | hero alone in a shady corner, still cranking at the plank; a sunbeam comes through the gate arch; commander enters frame left (f279), asks the quoted line (lip-sync); a curl of wood shaving lands on him; hero hides behind the plank | slow truck/push f241-292, pull-out reveal f293-299, static f305-371, arc/pull f372-394 |
| S5 | 389 | ≥427 (dissolve at auto f426, outside range) | 12.933-(13.300 range end) | 12 f in range | dissolve f389-394 | [outside range: auto f426 len 14] | new angle: red-cone tower BG, commander leaning in, hero holding up the plank now lit yellow with holes (reads as a cheese grater) | slow push (scale 1.04 f396-416) |

Joins in range: **4, all cross-dissolves** (9, 13, 6, 6 f). That is 3.0 joins per 10 s. Fast joins (≤3 f): 0. Hard cuts: 0. The whip move at f60-78 is **not** a join. The wall, banner and brick courses stay continuous through it (f61-67 on the sheet), and phase correlation tracks content moving down 84-216 px/f with no blend.

---
## 2. HOOK, first 3 s (f1-f90), frame by frame

| frames | picture | caption | VO (words.tsv) |
|---|---|---|---|
| **f1 (first image)** | MS, hero (round white head, brown spiky hair with white headband, crimson quilted tunic) on the left third, head x≈22-55 % W (head width 355 px = 33 % W, measured f20). He leans into a brace drill against a tall plank (yellow/black end posts) at x≈55-85 %. BG: grey stone fort wall with arch and a blue tiger banner. FG/MG: realistic 3D grass. Face: half-lid smug eyes, small "o" mouth with pink tongue. | "He" (on at f1) | "He" 0.00 s = f1 |
| **f2 (first motion)** | crank arm moves (diff 4.5); the camera sways ±4 px f3-14 | He | |
| f4 | — | "He" off | "drilled" 0.10 s = f4 |
| f5 | crank loop continues | "drilled" on | |
| f15 | — | "82" on (digits) | "82" 0.50 = f16 |
| f1-25 | **hook take A**: cranking loop, near-static camera (scale 1.01 over f1-24). No face change. | | |
| f26-46 | **first camera event**: eased crash push-in from MS to macro CU of the drill chuck. Speed ramps up to its peak at f35 (diff 41.8) and eases down by f46. The hero's head sweeps out frame-left f35-39 as a blurred FG wipe. | "holes" on f35 | "holes" 1.20 = f37 (peak of the push is 2 f before the noun) |
| f47-56 | CU hold on the chuck boring into the plank. Wood chips fall as particles. Camera static (phase corr 0, f47-56). | "into" f48, "the" f54, "wood" f56 | into f49, the f55, wood f58 |
| f57-60 | **prop FX**: the brace is yanked out to the left. The long spiral auger bit shows as a 3-4-copy smear (f58-59) and leaves a fresh hole. | wood | |
| f61-78 | **whip tilt-up + crane**: up the wall (f61-66), over the parapet with banners (f67-72), across the gatehouse pagoda roof (f73-77), cresting the tower (f78). Content moves 84-216 px/f, heavy motion blur, peak diff 52.4 at f70-71. | "because" f69 | because f70 |
| f79-90 | reveal: wide valley, patchwork fields, mountains, cloud sky. A long column of the army raises a dust plume at x 0-40 %, y 45 %; a tiny red umbrella marks the general. Forward push begins (content +12 px/f x). | "down" f78, "the" f87, "hill" f90 | down f79, the f88, hill f91 |
| **first cut/join** | **none in the first 3 s**. First join = dissolve at f140 (4.63 s). | | |

Hook facts:
- First word at t = 0.00 s.
- Sentence 1 runs 19 words and ends at "fort." 5.2 s.
- 11 words in the first 3.0 s (3.67 w/s).
- The first 3 s hold 3 camera moves (drift, crash push, whip crane).
- 11 caption swaps in 90 f, and 0 face changes.
- The strange act ("drilled 82 holes") is shown before it is explained.

---
## 3. Shot blocks

### S1: f1-148 (0.000-4.900 s), 148 f, one take with 6 camera beats
**0 Timing/transitions.** In: start of video. Out: cross-dissolve, first blended f140, last f148 (9 f).
- Alpha fit A=f136/B=f155: 0.11 (f140) .16 .25 .34 .45 .57 .67 .78 .85 (f148), soft shoulders.
- Bridge: same subject, the general on his cart with the red/yellow umbrella. The umbrella sits top-left in both: out x≈38-55 % y≈55 %, in x 0-35 % y 5-20 %. This is a subject match more than a shape match at the same x,y.
- The join falls between "straight" (f136) and "for" (f148), so the next phrase "for his fort." begins on the clean incoming frame (caption on f147).

Takes inside S1:
- T1 f1-25: drift.
- T2 f26-46: crash push.
- T3 f47-56: CU hold.
- T4 f57-60: prop withdrawal.
- T5 f61-78: whip tilt/crane over the fort.
- T6 f79-108: forward push and descent toward the army. Scale ≥1.10 over f85-109, content +12→0 px/f. The push arrives at f109 = "army" (3.60 s = f109): **camera hit on the noun, 0 f offset**.
- T7 f109-140: slow drift (scale 1.02). The army marches toward camera.

**1 Typography.** Global caption system (measured f290 "commander", f160 "for his fort.", f20 "82"):
- Typeface: heavy sans, Arial Black / Montserrat Black class. Double-story "a", round geometric "o".
- Weight 900, normal width, roman.
- x-height 40 px (rows 1336-1376 @f290); ascender/cap height 52-55 px (top 1321-1324). That is 2.8 % H.
- Baseline y = 1376 px = **71.7 % H** (f20, f160, f290 all bottom at 1376).
- White fill #FFFFFF (min channel >225). Black outside stroke ≈4 px (row 1355: 4-px dark run before the first W). Letter gaps read as 6-9 px dark = 2 strokes + ~0 tracking, so tracking ≈0 %. Kerning default.
- Drop shadow: soft dark band under the baseline, [uncertain: offset not separable from the stroke at this resolution].
- Single line, centred (f290 text x 320-≈760, centre ≈540). Word space ≈24 px: "for|his|fort." f160 segments 327-435 / 461-567 / 591-748 give gaps 26 and 24 px.
- Case as spoken. Numerals as digits ("82"). Punctuation kept ("fort.", "swords,", "cheese?").
- Hard swap, no animation.
- Widows, ligatures, glyph variants, glow, bevel, path, warp: none.
- In-world text in S1: none (banners carry a tiger pictogram, no letters).

**2 Colour.** f1: sky #4f75b8, wall #847a6f, grass #a0c050, tunic #ad304c, plank/wood #867d6b. Quantised palette #a5bb67 21 % / #7f8964 21 % / #5c514d 18 % / #a2a875 17 % / #a39071 15 % / #bad377 9 %.
- f1: luma 0.563, sat 0.395, p2 0.075, p98 0.944.
- f80 valley: sky haze #b2b8d9, fields #7aab35, hills #6ea832, road #826440; sat 0.489; p2 0.139 (aerial haze lifts blacks).
- f109: luma 0.565, p98 0.923.
- Temperature warm-neutral day. Harmony complementary (crimson tunic vs green grass, blue banner vs warm wood).
- Grade: bright, saturated, lifted blacks, no LUT tint.
- Accent: blue banner, gold chevrons, red umbrella.

**3 Composition.**
- T1: hero on the left third, plank on the right third, banner top-left at x 20-30 %, caption band clear (it sits over grass and the plank base).
- T3: drill chuck at the x 25-40 %, y 25-30 % third point; plank diagonal as a leading line.
- T6: road as an S leading line from bottom-left to the army.
- T7: general centred under the umbrella (symmetric authority, umbrella top at 22 % H), soldiers flanking.
- Depth: FG grass blurred, MG character/plank, BG wall/sky. Valley shows 4 layers (tower FG, fields, hills, mountains).
- Density: wide valley ≈ 200+ soldier figures plus fields and banners. MS T1 ≈ 8 props (plank, drill, wall, arch, banner, grass, stone, path).
- Headroom small (hero head top at 35 % H in T1).

**4 Illustration/character.**
- Hero (f20 measured):
  - Head width 355 px = 33 % W (MS), fill #F5F0EB.
  - Outline 13 px dark violet-black #221526 (row 860, x 238-250), with a 1-2 px brighter rim just inside (luma 251-254 at x 252).
  - Tunic is not flat: crimson #ad304c with a quilted diamond pattern and a darker belt.
  - Legs: stick/noodle limbs 11-12 px (f20 rows 1550-1600). Both knees bent ≈130-150°, curved, crouched stance.
  - Body: pear/bean silhouette. Shoulder ≈0.9× head width, hip/hem ≈1.0×, fully rounded bottom (corner radius ≈ half the body width).
  - Arms are noodles that curve around the crank. Hands are small dark round mitts.
  - Line of action: the body leans forward ≈15° into the drill.
  - Poses in T1: 1 cranking pose, looped (arm cycle ≈ 8-10 f).
- General (T6-T7): bell-shaped dark lamellar armour (dotted texture), kabuto with gold horns, one arm raised holding a spear/sword, grimace with teeth. Head ≈13 % W at f120.
- FG soldier: tube body, yellow-gold quilted tunic, steel cap, angry brows. Head ≈11-15 % W, walking cycle on legs.
- Faces in S1: 0 changes (hero constant f1-38; general/soldier constant f97-140) [small faces: uncertain ±1].
- Asset types: 2D drawn characters on 3D sets. Characters are flat (no 3D shading on faces) but costumes carry pattern textures.
- **Priority A (sets), with measures:**
  - Stone wall bricks are true 3D blocks with **painted dark mortar lines 3-4 px** (f20 col x=150: luma dips to 13-17 over y 613-616 and 2 px at 746-748), each followed by a **2-3 px bright bevel highlight** (luma 188-211). This gives a drawn edge plus a painted lip.
  - Brick faces vary 150-190 luma inside one brick (painted mottling, not a flat tile). Bricks are slightly unequal in size.
  - The plank is a clean 3D box with a wood-grain texture and **no ink outline**, soft-lit, faint specular on the black end posts (T3 f47).
  - The drill is a glossy black 3D prop with specular highlights (f46-56).
  - The grass is **realistic dense 3D blade grass** with DOF, not painted.
  - The pagoda roof (f73) has dark ink lines on tile rows.
  - Valley ground is a painted terrain texture (patchwork fields with soft painted edges). Mountains are flat, low-detail painted shapes.
  - What keeps it from reading as clean CG: ink mortar lines + mottled painted faces on bricks, wonky brick sizes, painterly terrain. What reads as CG: plank, drill, grass.

**5 Lighting/camera.**
- Key: high sun from the upper right, soft shadows, contact shadow under the plank, no vignette (f1 corner/centre 0.98).
- DOF: FG grass blurred (f1 bottom 15 %).
- Haze on the far valley (p2 0.139 at f80).
- Lens feel: ≈28 mm in T1; macro in T3; wide ≈24 mm in the valley.
- Moves:
  - drift f1-25;
  - crash push f26-46, ease-in-out, peak f35;
  - hold f47-56;
  - whip tilt+crane f61-78, peak f70-71, motion blur;
  - push/descend f79-108, ease-out into f109;
  - slow push f109-140 (scale 1.02).
- No roll. No zoom.

**6 Motion.**
- Characters on ones (crank changes every frame, diff 3-5).
- Drill withdrawal is drawn as a **multi-image smear on the prop** (f58-59: 4 overlapping auger copies).
- Wood chips are particles falling with gravity f40-60.
- The army marches as a crowd loop; dust plume drifts.
- Anticipation: the push starts slow f26-29 (diff 6→14).
- No squash/stretch on characters.

**7 Tracking.** None. Captions are screen-locked. The camera move frames the subjects, nothing is pinned.

**8 Cuts.** See 0. The in-shot whip move acts as a scene change without a join (wall → valley).

**9 Overlays.** Captions only. No arrows, maps, counters or logo. Film grain: none visible.

**10 Audio.** VO: "He drilled 82 holes into the wood because down the hill an army is marching straight" (f1-f146).
- Music/SFX from the picture only [uncertain: picture only]: a crank/drill sound implied f1-56, a whoosh implied on the whip f61-78, a march/drums implied f79+.

**11 Visual-change log S1.**
- Camera: f1 drift start, f26 push start, f35 push peak, f46 settle, f61 whip start, f79 crest/reveal and push start, f109 arrival, f110 drift. **8 camera events.**
- Character: f1 crank loop; f35-39 hero head exits frame; f57 brace yanked out; f79 army column visible marching; f91 general readable; f101 FG soldier enters bottom. **6 events.**
- Face: **0.**
- Prop/FX: f40-60 chip particles; f57-60 auger smear + hole; f75-140 dust plume. **3 events.**
- Text pops: 16 caption swaps (He ... straight).
- Longest run with nothing changing but the caption: **≈0-2 f**. Every frame has crank, march or camera motion. The lowest diffs are 1.5-2.4 at f49-55, where chips still fall.
- Camera-static run: f47-56 = 10 f.

---
### S2: f140-186 (4.633-6.167 s), 47 f
**0** In: dissolve f140-148. Out: dissolve, first blended **f174** (faint face in the dust puff at f175, clear at f176), last f186 (a ghost scroll at the right edge until f186, clean f187), **13 f**.
- Alpha 0.09 (f174) → 0.88 (f191) [motion inflates the tail].
- Bridge: the **round dust puff (x≈65-85 % W, y≈45-55 % H) becomes the round head** of the green-headscarf soldier at the same spot. This is a shape-matched round→round dissolve, verified in the crop j2crop.jpg.
- Join on the phrase onset "And while" (f172) → "everyone" (f178).

**1** Captions: "for his fort." (3 words, 21 f), "And" (4 f), "while" (7 f). In-world text: none.

**2** f160: umbrella yellow/red, armour near-black, wall cream, path #6e6145; quantised #806e53 33 % / #564e46 20 % / #d6d5cc 14 % / #a3b6a2 14 % / #6f9393 13 %. Luma 0.513, sat 0.390, p2 0.083, p98 0.960. Corner/centre 0.76 (dark FG path at the bottom corners, not a lens vignette).

**3**
- Low-angle 3/4 view. General on the left third (head x 15-35 %, y 55-62 %), umbrella fills the top-left. Fort wall diagonal from mid-left to the top-right gate = leading line to the destination.
- FG soldier at x 40-55 %. Caption band over the dirt path.
- Layers: FG soldier + cart, MG general, BG wall/tower/sky.
- Density ≈10 props (umbrella, cart rails, red cushion, spears, banner pole, wall crenels, tower, gate, dust, grass).

**4**
- General: head ≈18 % W. Bell body with flared hem, width ≈1.6× head at the hem, ≈1.0× at the shoulder. Arm a curved noodle holding the sword up at ≈45°.
- Soldier: tube body, steel cap with neck flap, legs bend in a walk cycle (2 poses visible, about every 6-8 f).
- **Face change f152**: general goes from a frown "o" mouth (f147-151) to a black-moustache grimace with teeth (f152-176).
- Sets (Priority A): the wall is a long 3D model with brick-course lines drawn in thin dark strokes (≈2 px), crenels rounded and slightly irregular, tower cylinder with drawn brick rows. Sky clouds painted. Dust puff is a soft painted billboard. Grass/terrain painted green with brush clumps. The cart has a red lacquer rail with drawn dark outlines.

**5** Sun from the upper left, soft. Slow push (scale 1.01 f150-172, phase corr 0). Lens ≈28 mm, low angle. DOF: none notable.

**6** Soldier walk cycle on ones/twos [uncertain]. General static pose. Dust drifts.

**7** None. **8** Dissolve in/out. **9** Captions only.

**10** VO "for his fort. And while" (f148-f177). [picture only: march continues.]

**11**
- Camera: f141 slow push start, **1 event**.
- Character: f147 soldier walk visible, f160 walk pose 2, **2 events**.
- Face: f152, **1 event**.
- Prop/FX: dust drift, **1 event**.
- Text pops: 3.
- Longest nothing-but-caption run: ≈0 f (walk cycle). Camera-static (by phase corr) f141-182 ≈ 42 f, with a slow scale push underneath.

---
### S3: f174-241 (5.767-8.000 s), 68 f
**0** In: dissolve f174-186. Out: dissolve, first blended f236 (ghost banner f236), last f241, **6 f**.
- Alpha 0.56 (f236) → 0.87 (f241).
- Bridge: heads at about the same place. Outgoing kettle-helmet head x 25-50 %, y 45-55 %; incoming hero head x 35-55 %, y 45-50 %. Both have a blue banner at the top of frame. This is an approximate match.
- Join on "the corner," (VO f235, caption f236).

**1** Captions: "everyone" (12 f), "else" (5), "sharpens" (12), "swords," (18), "he's in" (10). In-world text: none.

**2** f200: wall #62676d, door #c5a266, painted backdrop hills #477671; quantised #5b5d5c 20 % / #32363f 19 % / #707574 18 % / #504139 17 % / #574b45 17 % / #a9a6a1 9 %.
- f200: luma 0.354, sat 0.265, p2 0.048, p98 0.931.
- f230: luma 0.371, p2 0.061.
- Cooler and greyer than S1/S2. **Palette flips across J2** from warm sunny green to cool grey stone (luma 0.513 → 0.354).
- Corner/centre 0.59-0.61: dark corners from shaded wall/ground. Reads as a vignette in a daylight courtyard [uncertain whether lens vignette or set lighting].

**3**
- Group of 3 at eye level. The arch frames the painted valley (frame within frame).
- Characters fill y 40-70 %. Grindstone at x 30-60 %, y 60-70 %.
- Truck makes a moving left-to-right reveal. Ends on a 2-shot MS (blond and helmet, heads 31 % W each at f229).
- Grindstone sparks are a joke detail.
- Layers: FG grass tufts (blurred), MG characters, BG wall/arch/backdrop. Density ≈12 props.

**4**
- Characters:
  - Two chain-mail hood soldiers: bell/pear silhouette with hood and body as one shape, scale-pattern chainmail texture, angry brow / laughing open mouth.
  - Bearded soldier: green tunic with vertical pleat lines, flat cap, orange beard.
  - Blond soldier: blue tunic.
  - Kettle-helmet soldier: green tunic.
- Heads 22-26 % W (f190) → 31 % W (f229).
- Limbs: noodles ≈8-10 px [estimated @540 ×2]. Arms bent at elbows ≈90-120° holding swords. Legs straight sticks while standing.
- Bodies: rounded rectangles/tubes, hem ≈1.0-1.1× head width, corner radius ≈30 % of width.
- Face changes:
  - f193 bearded turns to profile (head turn, a new drawing);
  - f198 bearded neutral half-lid;
  - f213 bearded half-smile;
  - f215 bearded wink;
  - f217 bearded grin;
  - f220 blond wink;
  - f222 blond open smile;
  - f228-229 helmet soldier blink/closed eyes (2 f);
  - f232 blond brows up.
  - **9 changes in 68 f (4.0/s).**
- Priority A (sets, f200/f250 crops):
  - Wall blocks have dark ink mortar lines 2-4 px, plus **hand-drawn black crack strokes** across bricks (thin, tapered, broken).
  - Arch voussoirs are drawn with uneven widths. Door planks are painted wood with nails.
  - The vault inside the arch has ink rib lines.
  - The view through the arch is a **flat painted backdrop** (soft painterly hills, no geometry).
  - Floor: cobbles painted on the dirt.
  - Banner: flat cloth with fringe, gold border.
  - No gloss on stone. Faint specular only on the helmets.

**5** Soft overcast-like key from the upper left. The gate opening is a bright rim. Truck left at 16-48 px/f (f187-236), mild ease-out after f224. DOF light: FG grass blurred. Lens ≈35 mm.

**6** Characters pop between poses (bearded walks out of frame f193-197, blond enters f208). Grindstone sparks particles f181-206. Swords glint f211-216.

**7** None. **8** Dissolves both ends. **9** Captions only.

**10** VO "everyone else sharpens swords, he's in" (f178-f235). [picture only: grinding and sparks implied.]

**11**
- Camera: f187 truck speed-up, f203 faster, f224 ease-down, **3 events**.
- Character: f193 bearded turns/exits, f208 blond enters, f213 helmet soldier enters, f217 bearded re-enters frame right, **4 events**.
- Face: **9**.
- Prop/FX: sparks f181-206, sword glints f211-216, **2 events**.
- Text pops: 5.
- Longest nothing-but-caption run: 0 f (continuous truck). Camera-static: 0 f.

---
### S4: f236-394 (7.833-13.100 s), 159 f
**0** In: dissolve f236-241. Out: dissolve, first blended f389, last f394, **6 f**.
- Alpha 0.28 (f389) → 0.75 (f394).
- Bridge: same character, the commander's head stays on the left third (out x 5-35 %, y 25-35 %; in x 0-35 %, y 25-35 %). Continuity bridge.
- Join on "it gets" (VO f391, caption f389).

Takes:
- T1 f241-292: slow truck left + push (scale 1.05 over f241-270, content +4-8 px/f).
- T2 f293-299: quick pull-out/truck (+12-28 px/f, scale 0.91 over f270-292) to fit the commander entering frame left (first visible f279).
- T3 f305-371: **locked camera, 67 f = 2.23 s** (phase corr 0 in x and y, scale 1.00 f305-365).
- T4 f372-394: arc/pull (scale 0.90 f372-388, content up 4 px/f) while the hero ducks behind the plank.

**1** Captions (11): "the corner," (17 f), "still" (13), "drilling." (15), "His" (5), "commander" (13), "asks," (14), "Are we" (8), "fighting" (13), "them or" (14), "grating" (13), "cheese?" (19), "But" (9).
- The quoted line is captioned with **no quote marks**. "Are" is capitalised for the question start. No colour or style change for the quote.

**2** f250/300/340: wall #504b54, dark grass shadow #384d23, armour #1e1d28; quantised f300 #1c262d 26 % / #404d3c 19 % / #625651 18 % / #493439 15 % / #bfb9b1 11 % / #737a7e 10 %.
- f250: luma 0.322, sat 0.349, **p2 0.021**, p98 0.924.
- f300: luma 0.325, p2 0.024, p98 0.977.
- f340: luma 0.325, p2 0.021, p98 0.980.
- **Blacks crushed below the guide's p2 ≥ 0.05; luma below 0.33.**
- Strong corner darkening 0.57-0.64.
- Warm sunbeam (cream-gold) from the arch against cool deep-shadow stone. Complementary warm/cool.

**3**
- T1: hero small on the left-centre (head 18 % W), sunbeam behind his head = a natural spotlight on the focal point.
- Diagonal shadow stripes on the grass lead in from the bottom-left.
- T3: two-shot. Commander on the left third (head 28-31 % W, measured 330 px at f300), hero on the right of centre (18 % W), plank on the right edge. Banner top-centre.
- Look-room: commander faces right toward the hero.
- Caption sits over the commander's skirt/grass (y 71.7 %).
- Layers: FG grass (DOF blurred, bottom 20 %), MG characters/plank/cart wheel, BG wall/arch/pagoda rail.
- Density ≈12 props (cart wheel, cart bed, plank, drill, banners ×3, arch, beam, rail, grass, fence).

**4**
- Commander:
  - Round head with dark hair at the back, steel dome helmet with gold rivet band and a red crest. Outline ≈6-10 px (head edge rows 700-760 dark runs 5-8 px on the lit side).
  - Navy studded armour coat (dotted texture pattern), red pleated skirt hem.
  - Body: tall rounded rectangle / barrel. Shoulder ≈1.1× head width, hem ≈1.2× with flare. Corners rounded ≈25 % of width.
  - Legs: straight sticks, ≈10 px. Arms: noodles bent at the elbow, one hand to the chin f349-362.
- Hero: crouched, legs bent ≈120°, arms crank in a loop.
- **Lip-sync on the quoted line** (commander, f313-361): mouth shapes swap every 2-4 f. Visemes seen: closed line, small o, open oval, wide open with tongue, gritted teeth, open teeth = 6.
- Commander face list:
  - f279 stern frown (entering)
  - f301 neutral raised brow
  - f304 smirk
  - f314 mouth open (start of quote)
  - f315-317 wide open
  - f319-320 o
  - f321-322 teeth
  - f323-324 squint-angry closed
  - f325 open
  - f326 teeth
  - f327 open
  - f328-336 teeth/open alternation (≈4 swaps)
  - f338 open
  - f340 small
  - f343 o
  - f345 open
  - f348 closed line
  - f349-360 teeth/open (≈5 swaps)
  - f361-384 gritted teeth with the shaving on his face
  - f385 wide-eye neutral
  - f389 frown
- Hero face: half-lid constant except a blink/squint f368-370. Then his head is hidden behind the plank f376-388.
- **Faces: ≈32 changes in 159 f (6.0/s), lip-sync driven.**
- Priority A (sets):
  - Wall: dark grey bricks with ink mortar lines ≈3 px and painted slab variation; big unequal blocks on the upper wall.
  - Wooden cart and plank: soft-lit 3D, no outlines.
  - The sunbeam is a painted/volumetric glow shape (soft cone, cream).
  - Grass is realistic 3D blades with hard sun/shadow stripes, the most CG-looking element.
  - Pagoda rail top: red lacquer with dark lines.
  - Specular: faint on the helmet dome (painted white highlight band) and the plank's black end post.

**5** Key: low warm sun through the arch from behind (backlight/rim on the hero and grass tips), cast shadows across the grass, deep shadow fill. FG DOF blur. Moves as T1-T4. Lens ≈30 mm, slightly low.

**6**
- Shaving gag: a curled yellow wood shaving (ribbon) appears by the commander's hand f338, rises to his mouth/chin f349-367, flips up past the banner f370-372, falls f373-374 and lands on his helmet f375-386. Path animation with gravity arc, on ones.
- Hero turns the plank toward camera f376-388 (showing the hole grid).
- Crank loop throughout T1-T3.
- Commander has no body movement in T3 except the hand-to-chin pose f349.

**7** None. **8** Dissolves both ends. **9** Captions only.

**10** VO "the corner, still drilling. His commander asks, are we fighting them or grating cheese? But" (f235-f388). Quote lip-synced. [picture only: drill creak loop; comic pop on the shaving landing f375.]

**11**
- Camera: f241 truck start, f293 pull-out speed-up, f299 settle, f305 lock, f372 arc start, **5 events**.
- Character: f279 commander enters, f349 hand to chin, f372 hero ducks, f376 plank turned to camera, f385 commander straightens, **5 events**.
- Face: **≈32**.
- Prop/FX: f338 shaving appears, f349 shaving at mouth, f370 shaving flips up, f375 shaving lands on helmet, **4 events**.
- Text pops: 12.
- **Longest camera-static run: f305-371 = 67 f (2.23 s).** Within it the picture never fully freezes: frame diff 1.7-3.5, lip-sync every 2-4 f and the crank loop.
- Longest nothing-but-caption run: ≈3 f (f332-335, diff 1.7-2.6) [estimate].

---
### S5: f389-400 in range (continues to the dissolve at ≈f426, outside range)
**0** In: dissolve f389-394. Out: outside range (auto candidate f426 len 14, seen on the context sheet as a dissolve to the gate set, f427-432).

**1** Captions: "it gets" (f389-398, 10 f), "weirder." (f399-417, 19 f). Next "He" f418, "bolts" f423 (context).

**2** f400: luma 0.405, sat 0.443, p2 0.062, p98 0.979.
- Plank/grater lit #fef09c, fence #3f2b1e, red cone roof, blue sky.
- Brighter than S4 (palette lift across J4: luma 0.325 → 0.405).

**3**
- Commander on the left third, leaning into frame (head 24 % W). Hero right of centre behind the plank, plank face-on at x 55-90 %, y 45-60 %.
- Tower centred top (symmetric BG). Fence rail as a horizontal leading line at y 75 %.
- Layers: FG grass/fence, MG characters, BG palisade/tower/sky.

**4**
- Commander now leans ≈20° (body bent, line of action diagonal), hand on the plank, "o" mouth, neutral-curious brows. Faces: f397 neutral "o", f403 eyes down "-", f409 brows up (context).
- Hero: half-lid smirk peeking over the plank.
- Bodies: as S4.
- Priority A: palisade of vertical painted logs with dark gaps; tower a cylinder with a red cone roof, plank-line strokes, a slight toon outline at the roof edge [uncertain px].

**5** Slow push (scale 1.04 f396-416). Sun from the front-left, bright.

**6** The plank's hole grid catches the light (yellow emissive look, f394-417).

**7** None. **9** Captions only. **10** VO "it gets weirder." (f391-f400+).

**11** In range (f395-400):
- Camera: push start f395, **1 event**.
- Character: commander lean pose f395, **1 event**.
- Face: f397, **1 event**.
- Prop/FX: plank lit, **1 event**.
- Text pops: 1 (weirder. f399).

---
## 4. Caption event list (37 events with "on" ≤ f400)
Offset = caption-on frame minus VO word frame; negative = early.

| # | on | off | text | dwell f | VO word t (s) → f | offset f |
|---|---|---|---|---|---|---|
| 1 | 1 | 4 | He | 4 | 0.00 → 1 | 0 |
| 2 | 5 | 14 | drilled | 10 | 0.10 → 4 | +1 |
| 3 | 15 | 34 | 82 | 20 | 0.50 → 16 | −1 |
| 4 | 35 | 47 | holes | 13 | 1.20 → 37 | −2 |
| 5 | 48 | 53 | into | 6 | 1.60 → 49 | −1 |
| 6 | 54 | 55 | the | 2 | 1.80 → 55 | −1 |
| 7 | 56 | 68 | wood | 13 | 1.90 → 58 | −2 |
| 8 | 69 | 77 | because | 9 | 2.30 → 70 | −1 |
| 9 | 78 | 86 | down | 9 | 2.60 → 79 | −1 |
| 10 | 87 | 89 | the | 3 | 2.90 → 88 | −1 |
| 11 | 90 | 100 | hill | 11 | 3.00 → 91 | −1 |
| 12 | 101 | 119 | an army | 19 | 3.40 → 103 | −2 |
| 13 | 120 | 123 | is | 4 | 4.00 → 121 | −1 |
| 14 | 124 | 134 | marching | 11 | 4.10 → 124 | 0 |
| 15 | 135 | 146 | straight | 12 | 4.50 → 136 | −1 |
| 16 | 147 | 167 | for his fort. | 21 | 4.90 → 148 | −1 |
| 17 | 168 | 171 | And | 4 | 5.70 → 172 | −4 |
| 18 | 172 | 178 | while | 7 | 5.70 → 172 | 0 |
| 19 | 179 | 190 | everyone | 12 | 5.90 → 178 | +1 |
| 20 | 191 | 195 | else | 5 | 6.30 → 190 | +1 |
| 21 | 196 | 207 | sharpens | 12 | 6.50 → 196 | 0 |
| 22 | 208 | 225 | swords, | 18 | 7.00 → 211 | −3 |
| 23 | 226 | 235 | he's in | 10 | 7.60 → 229 | −3 |
| 24 | 236 | 252 | the corner, | 17 | 7.80 → 235 | +1 |
| 25 | 253 | 265 | still | 13 | 8.50 → 256 | −3 |
| 26 | 266 | 280 | drilling. | 15 | 8.80 → 265 | +1 |
| 27 | 281 | 285 | His | 5 | 9.40 → 283 | −2 |
| 28 | 286 | 298 | commander | 13 | 9.50 → 286 | 0 |
| 29 | 299 | 312 | asks, | 14 | 10.00 → 301 | −2 |
| 30 | 313 | 320 | Are we | 8 | 10.50 → 316 | −3 |
| 31 | 321 | 333 | fighting | 13 | 10.70 → 322 | −1 |
| 32 | 334 | 347 | them or | 14 | 11.20 → 337 | −3 |
| 33 | 348 | 360 | grating | 13 | 11.60 → 349 | −1 |
| 34 | 361 | 379 | cheese? | 19 | 12.00 → 361 | 0 |
| 35 | 380 | 388 | But | 9 | 12.80 → 385 | −5 |
| 36 | 389 | 398 | it gets | 10 | 13.00 → 391 | −2 |
| 37 | 399 | 417 | weirder. | 19 | 13.30 → 400 | −1 |
| (ctx) | 418 | 422 | He | 5 | 14.00 → 421 | −3 |
| (ctx) | 423 | — | bolts | — | 14.10 → 424 | −1 |

Caption summary:
- Mean dwell 11.3 f (range 2-21). 2.78 captions/s. No gaps between captions; captions span all 4 dissolves at full opacity.
- 30 one-word, 6 two-word, 1 three-word captions.
- Mean offset −1.2 f (range −5…+1). The words.tsv has 0.1 s quantisation (±3 f).
- On/off frames were found by white-pixel change in the caption band (cap22.py) and checked on the sheets. "hill" f90 was found visually.

---
## 5. Visual-change log, counts summary (f1-400)

| shot | frames | camera | character | face | prop/FX | caption pops | camera-static max | nothing-but-caption max |
|---|---|---|---|---|---|---|---|---|
| S1 | 1-148 | 8 | 6 | 0 | 3 | 16 | 10 f (f47-56) | ≈0-2 f |
| S2 | 140-186 | 1 | 2 | 1 | 1 | 3 | ≈42 f by translation, but a slow scale push runs | ≈0 f |
| S3 | 174-241 | 3 | 4 | 9 | 2 | 5 | 0 | 0 |
| S4 | 236-394 | 5 | 5 | ≈32 | 4 | 12 | **67 f (f305-371)** | ≈3 f |
| S5 | 389-400 | 1 | 1 | 1 | 1 | 1 | — | — |

- Total in range: camera 18, character 18, face ≈43, prop/FX 11, caption pops 37.
- A visible non-caption change happens on average every ≈4.4 f.

---
## 6. Joins (auto-candidate check)

| first blend f | len f | type | bridge | auto | verdict |
|---|---|---|---|---|---|
| 140 | 9 | cross-dissolve | general+umbrella subject continuity | 141/10 | **confirmed** (start within 1 f) |
| 174 | 13 | cross-dissolve | round dust puff → round soldier head, same x,y | 171/12 | **confirmed**, boundary corrected (auto 3 f early; first visible ghost f175, j2crop.jpg) |
| 236 | 6 | cross-dissolve | head → head approx, banner top | 238/2 | **confirmed**, length corrected 2 → 6 f (ghost banners f236-241) |
| 389 | 6 | cross-dissolve | commander head → commander head | 391/4 | **confirmed**, length corrected 4 → 6 f |

- Rejected: none. Added (missed by auto): none.
- The in-shot whip f61-78 is correctly not flagged as a join.

---
## 7. rea-video agreement
/root/work/out/22_i4hYq1oSXTg/VIDEO.md (and video/timeline.md, video/shots/) **did not exist** when I checked at the start and again at the end of this work. No agreement calls can be made.
- At the end, the decompose was still running: only shots/shot_001-010 first/last JPGs, stems/ and packaging/ had been written. There were no shot boundaries or class calls in text to compare against. Re-check once VIDEO.md appears.
- `rea-video tiles` was used as the boundary tool. Its 1/30 s tiles at 5.75-6.25 s confirmed the J2 face-in-puff bridge starting ≈5.80 s (f175).

---
## 8. NEW or DIFFERENT vs master guide

1. **Hook take with no join for 4.6 s, built from 6 camera beats.** The first join is at f140. The scene change from the hero to the army is done by a **whip tilt + crane over the fort wall** (f61-78, content up to 216 px/f, heavy motion blur). Guide §b says "never whip pans as a default". Here a whip-crane is the hook's main scene transition.
2. **Camera hit exactly on the noun:** the push arrives at f109 = "army" (0 f). The crash push peaks at f35, 2 f before "holes" (f37). Fits guide rule 8; new instance.
3. **Prop smear:** the drill auger withdrawal is drawn as a 3-4-copy smear (f58-59). Guide: "smear/motion blur: camera only".
4. **Locked camera for 67 f (2.23 s), f305-371,** during the lip-synced quoted line. This breaks guide rule 7 ("no static hold > 1.5 s"). Lip-sync swaps every 2-4 f, the crank loop and the shaving gag keep the picture alive.
5. **Crushed blacks in S4:** p2 0.021-0.024 and luma 0.322-0.325 (f250, f300, f340). Guide rule 14 needs p2 ≥ 0.05 and luma ≥ 0.33. p98 stays high (0.92-0.98).
6. **Daylight courtyard with strong corner darkening** (corner/centre 0.57-0.64, S3-S4). Guide: vignette only in interiors. [uncertain: set lighting vs lens vignette]
7. **Costumes are textured, not flat colour blocks:**
   - quilted diamond pattern on the hero's tunic (f20);
   - chainmail scale texture (S3);
   - studded dots on the commander's coat;
   - pleat lines on tunics.
   Guide §c: "one flat costume colour block".
8. **Realistic 3D blade grass** with DOF and sun/shadow stripes (S1, S4, S5) next to drawn characters. This is the most CG-looking surface; Rick accepts it. Guide §e says sets are painted.
9. **Set ink-line recipe, measured:**
   - brick mortar = 3-4 px dark ink line (luma 13-17) + 2-3 px bright bevel highlight under it (f20 x=150, y 613-619);
   - brick faces mottled 150-190 luma;
   - hand-drawn black crack strokes on bricks (S3/S4);
   - arch voussoirs uneven;
   - painted flat backdrop seen through the arch (f200).
   Props (plank, drill, cart) have **no outline** and are clean 3D.
10. **Character outline 13 px at MS (hero head 33 % W) with a 1-2 px bright inner rim** just inside the dark outline (f20 row 860). Outline colour #221526. Guide says 6-10 px at MS; this is thicker. The inner rim is not in the guide.
11. **Shape-matched dissolve with a soft FX element as the bridge:** dust puff → round head (J2). A new bridge-object type.
12. **Quoted line captioned with no quote marks and no style change;** a capital letter starts the quote ("Are we").
13. **Sight gag as a path-animated prop:** a curled wood shaving (cheese-like) lands on the commander's helmet during "grating cheese?" (f338-386).
14. Face-swap rate in the dialogue shot ≈6.0/s (lip-sync). This is above the guide's 0.5-3.4/s, but the guide counts lip-sync separately.
15. Character head width in the opening MS is 33 % W (in the guide's range).

---
## 9. Open [uncertain] items
- Exact caption drop-shadow offset (not separable from the 4 px stroke at this resolution).
- Small-face changes in S1 T7 (heads 11-13 % W): counted 0 (±1).
- S4 corner darkening: lens vignette or set lighting.
- Exact frame-level boundaries ±1 f on the soft dissolve shoulders (J2 start f174 vs f175; J4 start f389 vs f390).
- Walk-cycle frame rate (ones vs twos) for the soldiers in S2.
- Commander outline width: 5-8 px measured on the lit side only.
- Audio statements are picture-only inferences.

---
## VOCABULARY coverage (per shot; "same as" = checked, same value)
**S1**
- T: as §1 (heavy rounded sans, 900, normal width, roman, sentence case, cap 52-55 px = 2.8 % H, tracking ≈0 %, kerning default, leading n/a, word space 24-26 px, baseline 71.7 %, no shift, centred, 1-3 words, rag/orphans/widows/ligatures/glyph variants none, stroke ≈4 px #000, fill #FFF, gradient/glow/bevel/extrusion/path/warp/mask none, emphasis none).
- LM: hard swap 1 f in/out, no easing/overshoot/stagger, hold 2-21 f, sync −5…+1 f, x 50 % y 71.7 %, ≈0.27 s/word.
- C: as §2 S1.
- S: round heads, bean bodies; outline 13 px char / 3-4 px set mortar; dark violet #221526; no taper; rounded corners; clear silhouette; lower 30 % calm; texture = painted mottling on bricks, real 3D grass, quilt pattern on cloth; no grain/halftone.
- CL: 9:16, thirds, caption band clear, focal = hero → drill → general, depth FG/MG/BG, framing by tower/roof during the crane, leading lines road + plank diagonal, bleed on all edges, small headroom.
- DL: sun key upper right, soft shadows, contact shadows yes, AO light, specular on the drill, no bloom, no vignette, DOF FG blur, haze on the valley, parallax tower vs valley ≈3×, no grain.
- CM: eye-level → crane high → descend; push-in ×2; tilt-up whip; crane; no orbit/handheld/roll/zoom; punch-in f26-46.
- MD: ease-in-out pushes, anticipation 3-4 f, chips follow-through, no overshoot/squash, prop smear f58-59, crank loop, stagger n/a, no mask/wipe/morph.
- CH: head:body 1:1.5 hero MS; round face; dot eyes ~1 eye apart; single-stroke brows; "o" mouth; no face swaps; pose-to-pose; costume pattern-blocked; oversized plank prop.
- IA: 3D sets + 2D characters, painted valley terrain, pictogram banners (tiger), no maps/logos/docs.
- AV: camera hit on "army" f109, push peak near "holes"; silence none [picture only].

**S2**
- T/LM: same as S1.
- C: §2 S2.
- S: same.
- CL: low angle, wall diagonal leading line, umbrella top-left framing.
- DL: sun upper left, no DOF.
- CM: slow push.
- MD: walk cycle.
- CH: 1 face swap f152.
- IA: dust billboard.
- AV: join on "And while".

**S3**
- T/LM: same.
- C: §2 S3 (palette flip cool grey).
- S: chainmail texture, crack strokes.
- CL: arch frame-in-frame, group of 3.
- DL: soft key, gate rim, corner darkening.
- CM: truck left.
- MD: sparks, glints.
- CH: 9 swaps, wink/grin set.
- IA: painted backdrop through the arch.
- AV: join on "the corner".

**S4**
- T: quote without quote marks.
- LM: same.
- C: §2 S4 (crushed blacks).
- S: same + glow-cone beam.
- CL: two-shot, look-room right.
- DL: backlit sunbeam, cast stripe shadows, FG DOF.
- CM: truck → pull-out reveal → lock 67 f → arc.
- MD: shaving path gag, plank turn.
- CH: lip-sync 6 visemes, every 2-4 f.
- IA: grater-plank as the in-world fact object.
- AV: lip-sync on the quote.

**S5**
- T/LM: same.
- C: brighter (luma 0.405).
- CL: symmetric tower BG, fence leading line.
- DL: front sun.
- CM: slow push.
- CH: commander leaning line of action.
- Rest same as S4.

**EXTRA:** in-shot whip-crane as the hook scene change; FX-puff bridge object; textured costumes; realistic grass.
