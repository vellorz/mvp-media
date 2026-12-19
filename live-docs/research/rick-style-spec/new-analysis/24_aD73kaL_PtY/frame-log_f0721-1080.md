# Frame log — 24_aD73kaL_PtY "The Instinct That Makes You Crash" (10,076,969 views) — frames 721-1080

- Video: 1080x1920, 30 fps, 1,783 f. Range 721-1080 = 360 f = t 24.000-36.000 s (frame n = (n-1)/30 s).
- Method: all 360 frames viewed on contact sheets sheet_f0721-0744 … sheet_f1057-1080 (15 sheets), plus context sheets sheet_f0697-0720 and sheet_f1081-1104. Boundaries verified with a per-frame mean-abs-difference scan of /root/work/24_aD73kaL_PtY/f/ (540x960 greyscale, 135x240 resample; cut = one-frame spike, neighbours low) and `rea-video tiles` at 1-frame spacing around every join (/root/work/zoom/24_aD73kaL_PtY_tiles_j733/j816/j861/j939/j1070.jpg) plus 0.1 s tiles over the chop/sky move (…_tiles_951_1-3.jpg). Pixel measures on full-res PNG grabs (ffmpeg -ss, frames 725 740 760 790 805 830 850 870 882 900 935 945 955 1000 1040 1060 1075 in /root/work/zoom/) with PIL getpixel / run-length scans; palettes = 6-colour median-cut on 270x480 resample; grade = Rec.709 luma mean/p2/p98 and HSV saturation mean. Words: transcripts/txt/24_aD73kaL_PtY.words.tsv. Joins: /root/work/joins/24_aD73kaL_PtY.auto.csv.
- Tools used: contact sheets, single frames, ffmpeg, python PIL/numpy, rea-video tiles. rea-video decompose package /root/work/out/24_aD73kaL_PtY/ did NOT exist at start or at the end of this work (checked twice), so no rea-video shot agreement can be given (see §rea-video).

## Shot table

| shot | frames | timecode (s) | dur f / s | in | out | camera (summary) | content |
|---|---|---|---|---|---|---|---|
| S0 (partial) | 688-732 (in range 721-732) | 22.900-24.400 | 45 / 1.500 (12 f in range) | hard cut f688 (context) | hard cut 732/733 | low chase behind car, car slowly recedes | white SUV "SHERIFF" driving away down main street, smoke plume BG |
| S1 | 733-815 | 24.400-27.167 | 83 / 2.767 | hard | hard | truck left with walker 733-754 → ease-in-out push-in 755-785 to driver CU → slow float 786-815 | power-walking granny keeps pace with crawling sheriff car; "YOUR SPEED" sign lights "15"; push to sheriff's face |
| S2 | 816-860 | 27.167-28.633 | 45 / 1.500 | hard | hard | incoming move easing out 816-823; static-ish 824-841; ease-in push/truck 842-860 into cut | side wide: car creeps into tree with "DON'T HIT THIS TREE" neon arrow sign, impact + rear bounce |
| S3 | 861-938 | 28.667-31.267 | 78 / 2.600 | hard | hard | low-angle push/crane up 861-879, settle 880-891, pull-back + orbit right with slight roll 892-912, slow drift 913-938 | sheriff climbs out angry; ground cracks, red glowing eyes, anger squiggles, sky turns storm-grey; axe flies into his hand, lightning |
| S4 | 939-1069 | 31.267-35.633 | 131 / 4.367 | hard | hard | reverse angle slow truck right 939-950 → fast push 951-955 on the chop → whip-fast tilt-up + pull 966-985 following the tree into a sky hole → slow descend 986-1009 → ease-in-out crane-down/push 1010-1037 to tow guy → settle 1038-1047 → slight drift 1048-1069 | the chop, tree launched into the sky (cloud ring + blue hole + god rays), tow-truck guy deadpan in lawn chair, chair tips over |
| S5 (partial) | 1070-1102 [context] (in range 1070-1080) | 35.633- | 11 f in range | hard | (out of range, change at f1103 per diff spike 12.1) | slow push-in | garage: tow guy on red step stool beside wrecked cruiser |

Joins with first incoming frame inside 721-1080: **5, all hard cuts (0-frame)**: f733, f816, f861, f939, f1070. Join rate in range: 5 per 12.0 s = 4.2 per 10 s. Mean complete-shot length (S1-S4) 84 f = 2.81 s.

---
## S0 (context + frames 721-732)
0. Timing: 688-732, 22.900-24.400 s, 45 f / 1.500 s (only 721-732 in range). In: hard cut at f688 (diff 69.7 at 688, 7.3 at 689; auto candidate 685 len 4 is the same event, offset). Out: hard cut 732→733 (diff 48.3; 731→732 and 733→734 <6; tiles_j733 show no mixed frame). Bridge: none (rear of white SUV → side of green/white SUV: same subject "the sheriff's car", different model).
1. Typography: captions "on." 721-729, "He goes" 730-739 (spans the join). Same system as master guide §d (see caption list).
2. Colour (f725): #aca9aa road 31 %, #7da6d0 sky 22 %, #606d85 15 %, #7b99bd 13 %, #aab4be 11 %, #ccd0c3 9 %. Luma 0.61, p2 0.183, p98 0.902, sat 0.25. Cool, low-saturation daylight; accent = yellow centre line, red brick shopfronts right, red tail-lights. Harmony analogous cool + red accent.
3. Composition: one-point perspective, vanishing point at frame centre ~x 50 %, y 32 %; double yellow centre line = leading line from bottom centre to car; car at x 50 %, y ≈ 62 % (sheet f721); buildings flank both edges (symmetry); smoke plume upper-left third = story clue ("what's going on"). FG road / MG car / BG town + plume. Caption sits on the car.
4. Illustration / set (Priority A): this town reads as **clean game-engine CG**: flat-coloured box buildings, no ink lines on set edges, clean road texture with crisp painted lane lines, volumetric smoke sim plume (#?? grey, soft render). Measured: road #a8a6a7 at (540,1700) f725 — uniform, no brush texture. In-world sign "STRAIGHTAWAY" on the tower (crop set725.png). No characters visible (driver hidden). Priority B: n/a (no body visible).
5. Light/camera: sun key from front-left, hard car shadow on road (sheet f721), no vignette, mild aerial haze at horizon. Camera low (~1 m), behind car, ~35 mm feel, moving forward slower than the car so it recedes (car width shrinks from ≈ 42 % W at f697 to ≈ 28 % W at f721 to ≈ 25 % W at f732, sheets).
6. Motion: steady, linear; diff outside caption band 1.3 median in 721-732.
7. Tracking: camera follows car (no graphic tracking).
8. Cuts: see 0.
9. Overlays: caption only.
10. Audio: "…what's going on." (24.00 on.) "He goes" (24.40). Music/SFX [uncertain: picture only].
11. Change log (in range): text pop 730 ("He goes"). Camera: continuous, no change in range. Character 0, face 0, prop 0. Longest run with nothing changing but caption: 9 f (724-732, masked diff <1.5) — only the slow recession continues.

## S1 — 733-815 (complete)
0. Timing: first 733, last 815; 24.400-27.167 s; 83 f / 2.767 s. In: hard cut (auto 732/len 2 → confirmed as hard cut at 733, no blend frame). Out: hard cut 815→816 (diff 75.1 at 816; 813-815 diffs 3.4-3.9 = no blend; tiles_j816). Auto candidate 813/len 4 = same event, mis-measured as a blend → reclassified hard. Bridge: none (driver CU → side wide of tree).
1. Typography: captions "He goes"(cont.) "15" "miles" "an hour" "with" "both" "hands" "on the" "wheel" "and"(starts 814). Measured caption geometry (f1040 "business", full-res): ascender top y 1322, baseline y ≈ 1374-1375 (71.6 % H), x-height ≈ 36 px, ascender/cap ≈ 53 px (2.8 % H), black outer stroke ≈ 4-8 px, word width 344 px (32 % W), centred. Identical to master guide (heavy rounded sans, white #FFFFFF, black stroke, soft shadow, sentence case, digits "15"). Tracking default 0 %, kerning default, one line, no reveal animation (hard swap). In-world text: "YOUR SPEED" plate on radar sign (whole shot), LED digits "15" in amber appear at **f742 = VO "15" (24.70 s → f742.0), 0 f offset**; dwell 742-~768 (leaves frame top as camera pushes); "SHERIFF" livery on car door; star decal.
2. Colour (f760): #828a96 27 %, #3a4042 22 %, #7a9abe 15 %, #cbcbbf 13 %, #ebe4c5 13 %, #93b5d6 9 %; luma 0.57, p2 0.144, p98 0.970, sat 0.23. f790 (CU): #3c3631 25 %, #b0b5b3 17 %, #856d57 16 %, #f5f2ef 16 %, #dddbcb 15 %, #47574f 11 %. Sampled: hat #a06f44 (f882 (450,700)), face #fbf6f1, car green #2c4f36 (f790 (500,1800)), star decal #715519, sunglasses amber. Warm/cool balanced daylight; accents amber LED, purple tracksuit, teal visor.
3. Composition: 733-754 side-on, car fills lower-middle band (y 55-70 %), sign upper-left third (x 19→33 %), walker right third (x ~80 % → 50 %) walking into look-room on the left; cornfield horizon y ≈ 56 %. Push ends with sheriff head right of centre (x 47-100 %), star decal lower-left, caption on the white door panel. Layers: FG walker / MG car + driver / BG sign, cornfield, sky + clouds. Prop count ≈ 6 (sign, car, light bar, turtle toy on dash, steering wheel, sunglasses). Headroom tight in CU (hat crops top at f790).
4. Illustration (characters): flat 2D drawn characters composited into 3D. Sheriff CU f790: head width ≥ 575 px (≥ 53 % W, cropped by right edge) = CU band; outline near-black #030e09, head outline 20-24 px in CU (f790 run at row 950 x 493 = 20 px); mustache brown, ring glasses-like eyes (O-eyes, thick outline), brown hat with highlight streaks (painted gloss), amber aviators on hat. In the wide (f760) sheriff head ≈ 165 px (15 % W), walker head ≈ 200 px (18.5 % W, crop c760).
   - Faces: sheriff wide O-eyes constant; pupil direction shift ≈ f775 [uncertain, sheet]; mustache twitch/shape change f797-801 (strip_sheriff.png). Walker: neutral dot eyes 733-763; reads content/eyes-closed at f765-768 [uncertain, motion-blurred pass].
   - Priority A (set): car is a true 3D vehicle model with glossy clearcoat specular (white door #f3f1ef with soft reflections, f790) — reads clean CG; cornfield BG is a painted-looking soft-focus band of yellow/green stripes; road asphalt flat grey with crisp painted yellow lines; no ink lines on any set edge (crop c760). The only "drawn" layer is the characters. Measured: door white #f3f1ef (f790 (800,1300)) smooth gradient, no texture.
   - Priority B (bodies): walker (f760 crop): head 200 px; body = **tube/bean** in purple tracksuit with two white stripes, shoulder ≈ 55 % head width, hem ≈ 55 %, corners fully round (capsule); legs noodles 12-15 px thick (f760 rows 1500/1600), knees bend ≈ 120-150° in stride, curved not straight; feet small rounded points; arms thin noodles, one swings with stride; line of action leans forward ≈ 10° (power-walk). Walk cycle on ones (leg pose different every frame, sheet 733-760), ≈ 6 f per step [uncertain]. Sheriff only head/shoulders visible.
5. Light/camera: sun key front-left, car casts sharp shadow, contact shadow under walker's feet; specular on car body; slight DOF (cornfield soft). Camera: 733-754 lateral truck left at walking pace (sign slides from x 19 % to 33 %), lens ≈ 35 mm; 755-785 push-in toward driver window with slight descend (sign exits top at f766-769): scale of sheriff head 165 px → ≥575 px (≈ 3.5x in 30 f), diff curve 6.8 (755) → 28.7 peak (769) → 8.8 (785) = ease-in-out, symmetric; 786-815 slow float (masked diffs 3.2-7.2, no static frame).
6. Motion: eased S-curve push; walker continuous cycle; car creeping; no squash/stretch.
7. Tracking: camera tracks walker/car laterally; no graphic tracking (captions screen-locked).
8. Cuts: hard in/out (see 0).
9. Overlays: captions only; in-world LED number carries the fact.
10. Audio: "He goes 15 miles an hour with both hands on the wheel and" (24.40-27.20). [uncertain: picture only] — LED blink could carry a beep.
11. Change log: camera — 733 truck-left start, 755 push-in start, 786 float; character — 769 walker exits frame left; face — 765 walker [uncertain], ≈775 sheriff pupils [uncertain], 797 sheriff mustache twitch; prop/FX — 742 LED "15" lights; text pops — 740, 755, 764, 775, 780, 789, 797, 802, 814 (9). Counts: camera 3, character 1, face 3 (2 uncertain), prop 1, text 9. Longest run with no change except caption: **0 f** (camera always moving, min masked diff 3.2).

## S2 — 816-860 (complete)
0. Timing: 816-860; 27.167-28.633 s; 45 f / 1.500 s. In: hard (see S1). Out: hard 860→861 (diff 50.1 at 861; 859-860 diffs 19.7-19.8 = camera already moving, no mix; tiles_j861). **Missed by the auto detector.** Bridge: loose position match — neon arrow sign is at upper-left in both (x ≈ 15 % → 35 %), not a true match.
1. Typography: captions "and" (814-818) "slams" "right" "into" "it." "He" (857-861). In-world: neon sign "DON'T HIT THIS TREE" (red/white, bulb border, slab/display serif-ish caps), readable from f841 when it turns.
2. Colour (f830): #1f281c 27 % (shadow foliage), #939662 22 %, #a5b379 15 %, #856c53 13 %, #cdd397 12 %, #3c462e 12 %; luma 0.45, p2 0.113, p98 0.949, sat 0.42 (most saturated shot). Grass #a7b227. Accents: sign red, car green/white.
3. Composition: tree trunk at x ≈ 30 %, canopy fills top 70 %, road band y 75-80 %, grass strip FG y 85-100 %; car enters from right (x 80 % → 45 %) toward trunk; sign hugs trunk left. Strong top-heavy frame, horizon low (≈ 73 %). Layers: FG grass blades (blurred) / MG tree, car, road / BG sky, field. Prop count ≈ 5.
4. Set (Priority A): tree canopy = clumped leaf masses with lime-yellow lit tops #cdd397 and near-black green shadows #1f281c — toon-like two-tone lighting with painted dapple, reads more "painted" than the town; trunk with drawn bark grooves (see S3 measure); FG grass are flat blade cards with painted gradient. Road clean. No ink outlines on silhouettes. Priority B: sheriff barely visible in car (head ≈ 4 % W) — n/a.
5. Light/camera: sun high front, hard leaf shadows; DOF: FG grass soft. Camera: 816-823 incoming ease-out drift (diffs 20.7 → 8.4), 824-841 near-hold with slight drift, 842-860 ease-in push + truck right (diffs 6.5 → 20.0) that runs into the cut (matches guide "outgoing move starts 10-30 f before join": 19 f).
6. Motion: car creeps in, **impact f825** (diff jump 15.2/24.0 at 825-826), rear wheels lift 826-831 and drop 832 (bounce, ≈ 7 f), settle; no squash.
7. Tracking: none.
8. Cuts: hard in/out.
9. Overlays: captions only.
10. Audio: "slams right into it. He" (27.40-28.70); impact at 825 vs "slams" 27.40 s = f823 → hit 2 f after the word onset. SFX [uncertain: picture only].
11. Change log: camera — 816 (incoming move), 842 ease-in push; character — none visible; prop/FX — 816 car rolling in, 825 impact, 826 rear lift, 832 drop/settle, 842 sign/tree jolt + small debris at base [uncertain]; text pops 819, 833, 843, 852, 857 (5). Counts: camera 2, character 0, face 0, prop 5, text 5. Longest static run: 0 f (min masked diff > 1.5 throughout; 824-841 has the car bounce).

## S3 — 861-938 (complete)
0. Timing: 861-938; 28.667-31.267 s; 78 f / 2.600 s. In: hard (missed by auto). Out: hard 938→939 (diff 40.3 at 939; auto 938/len 2 → confirmed hard, no mixed frame in tiles_j939). Bridge: none (front low angle → reverse angle behind tree; tree + sign present in both).
1. Typography: captions "climbs" "out" "furious," "grabs" "an axe" "off" "the tow" "truck"(937-945). In-world: "DON'T HIT THIS TREE" neon (whole shot), "TREE TOWING / CASH ONLY" A-frame sign (f882 crop c882, hand-lettered serif feel, red on cream), "SHERIFF" livery.
2. Colour: f870 #8c7c6b 27 %, #2c2f24 24 %, #60554a 17 %, #aca693 14 %, #e4ddc4 11 %, #9c615a 7 %; luma 0.46, p2 0.118, p98 0.967. f900 #544743 26 %, #2e2a23 22 %, #9c9390 18 %, #846d5e 18 %, #d1c4af 9 %, #8a4844 7 %; luma 0.40, p2 0.099, p98 0.931. **In-shot weather/grade ramp**: sky #7aa5db (f870) → #8b8a93 (f900) → #9a8183 (f935), i.e. blue sky turns violet-grey storm over ≈ 892-905 (≈ 14 f) as he gets "furious". Sheriff: shirt #b9a26d, hat #a06f44, outline #030e09, face #ffffff. Accents: neon red, glowing red eyes, red anger squiggles.
3. Composition: low angle (camera ~knee height), neon sign upper-left/centre as a halo behind his head (sign's ring frames the head — strong focal device f877-912), sheriff centred x 50 %, road white edge line = leading diagonal from lower-left; tow trucks BG left; car door/wreck right. Symmetric hero framing once he stands (f877+). Headroom: hat top ≈ 22 % H at f882. Prop count ≈ 10 (sign, tree, car, door, 2 tow trucks, A-frame sign, road studs, debris, axe).
4. Characters: sheriff full body f882 (crop c882): head ≈ 378 px = 35 % W (MS band); outline 6-7 px on head (row 830/880 x 357-359) = 1.8 % head width; limb strokes 19-24 px (arms row 1200), legs 22 px (row 1500).
   - Faces: f866 first visible = angry (V brows, gritted teeth under mustache); f884 face swap to **red glowing eyes with bloom**; f886 upper face darkens (shadow overlay) — held to end of shot; mouth gritted constant. 3 face states.
   - Priority A (set): tree trunk (f882 crop set882_trunk.png): painted bark of long vertical grooves in 3 tones #43352a / #a38d75 / #c7bab1 plus scattered **short dark ink dashes ≈ 4-5 px wide, 15-25 px long, near-black #070000** (darkest px at (822,479)); white rope bands around trunk; no silhouette outline. Neon sign: true 3D with emissive bulbs (#eec3ae-ish) and glossy red. Road: flat asphalt that **cracks into low-poly shards** (880+) with flat-shaded facets, no ink. Tow trucks: clean CG with DOF blur. Overall: characters drawn, set = stylised CG with painted textures only on the tree.
   - Priority B (body, f882): **capsule/rounded-rectangle torso** (shirt with pockets, buttons, belt), shoulder width ≈ 295 px ≈ 78 % head width, hip/hem ≈ 305 px ≈ 81 % head width (slight pear), bottom corners radius ≈ 60 px, shoulders rounded; neck none (head sits on torso). Arms = noodles 19-24 px, hang in a gentle outward curve, elbows soft (≈ 160°), ball hands ≈ 40-45 px diameter. Legs = noodles 22 px, **bowed outward, knees bent ≈ 150-160°**, wide stance, feet are rounded stubs. Line of action vertical (rigid anger stance); legs tremble 913-927 [sheet]. Poses: 866 head pokes out of door, 869 leg out, 872 step down, 874 standing on road, 877 square front stance (held 877-927 with tremble), 928 right arm raised gripping axe = 6 poses, 3-14 f per pose in the climb, 51 f hold. No follow-through on limbs beyond the tremble.
5. Light/camera: daylight key front-left until ≈ 892, then flat overcast storm light, lightning flashes 928-931 (bloom, luma spike). Red eye glow emissive with bloom halo. DOF: BG trucks soft. Camera: 861-879 push-in + crane up (sign grows; diffs 16-24 steady), 880-891 settle (diffs 15.6 → 6.6, ease-out), 892-912 pull-back + orbit right with slight Dutch roll (diffs 11 → 26.5 peak 898 → 8.8; horizon tilts, est. ≤ 10° [uncertain: not measured]), 913-938 slow drift. Lens wide ≈ 24 mm feel (strong perspective on road line).
6. Motion: climb-out pose-to-pose on ones; axe flies in from upper-left on an arc 916-927 (spinning, motion-blurred), snaps to hand at 928 coincident with lightning; debris rocks float/levitate 886-938 (loop-like drift); anger squiggles jitter frame to frame (boiling).
7. Tracking: none (FX are in-world; captions screen-locked).
8. Cuts: hard in/out.
9. Overlays: none besides captions; anger squiggles are 2D FX placed in world space (move with parallax) [uncertain].
10. Audio: "He climbs out furious, grabs an axe off the tow truck" (28.70-31.20). The axe arrives on "the tow" (f928 vs "the" 30.90 = f928): 0 f. Ground crack f880 on "furious," (29.40 = f883): 3 f early. Red eyes f884: 1 f after "furious,". [SFX uncertain: picture only].
11. Change log: camera — 861 push/crane, 880 settle, 892 pull-back/orbit/roll, 913 drift (4); character — 866, 869, 872, 874, 877, 928 (6); face — 866 angry, 884 red eyes, 886 darkened (3); prop/FX — 864 car door open, 880 road cracks, 886 debris levitates, 889 red anger squiggles, 892-905 sky to storm grey, 916 axe flies in, 928 lightning strike, 929 sparks (8); text pops 862, 874, 880, 901, 913, 923, 928, 937 (8). Longest static run: 0 f.

## S4 — 939-1069 (complete)
0. Timing: 939-1069; 31.267-35.633 s; 131 f / 4.367 s (longest shot in range; a one-take with 6 camera beats). In: hard (auto 938). Out: hard 1069→1070 (diff 80.1; auto 1069/len 2 → confirmed hard; tiles_j1070). Bridge: none (lying tow guy → standing tow guy in garage: same character, time jump).
1. Typography: captions "truck"(cont.) "and" "chops" "the thing" "down." "While" "the tow" "truck" "guy" "watches" "his" "whole" "business" "fall" "over." "The"(1068-1071). Measured on f1040 (see S1 §1). In-world: blank back of the neon sign (white panel, red frame) 939-965.
2. Colour: f945 #3b2e20 26 %, #55472d 22 %, #262117 18 %, #706365 17 %, #8c7b76 10 %, #562926 7 %; **luma 0.27, p2 0.076, p98 0.584** (darkest, storm). f1000 sky hole #97c5ed 31 %, #57a4e2 22 %, #53595d 19 %, #eee4c5 13 %, #cbceba 12 %; luma 0.65, p98 0.933. f1040 #a0c4e1 37 %, #686765 25 %, #c6d1a1 14 %, #98afa3 12 %, #e2e9a5 11 %; luma 0.67, p2 0.170, p98 0.952. Storm band #6e6a79; tow shirt teal #2d9386, cap red #991c21, grass #97af4f. Palette flips **inside the shot** from dark storm brown-violet to bright sky blue/lime when the hole opens (f972-984, 13 f).
3. Composition: 939-965 trunk centre (x 50 %) dividing frame, sheriff left of trunk, tow guy small in BG left (x 20 %, head ≈ 4 % W), umbrella BG; 966-985 frame climbs into sky: cloud ring and hole centred, sheriff pushed to right edge; 986-1009 upper 55 % = sky hole with radial god rays converging on a white sun-dot (x 50 %, y 45 %) — radial leading lines; horizon ≈ 70 %; 1010-1047 tow guy rises into lower-centre, head ≈ 257 px = 24 % W at f1040 (crop c1040); fence posts receding = leading line right. Depth: FG cracked turf / MG characters / BG field, dust wall, storm band, sky.
4. Characters: sheriff (≈ 15 % W) from behind/side; face angry until 951, then face mostly hidden. Tow guy: round head, red/white trucker cap, teal bowling-style shirt, seated in folding lawn chair (3D prop). Faces: 1021-1033 back of head (looking up at the sky), **1034 turns to camera, open "o" mouth** (1034-1035, 2 f), **1036 deadpan half-lid** (held 1036-1069 incl. through the fall), sideways glance ≈ 1039 [uncertain]. Outline ≈ 6 px on head at 24 % W [estimate from crop c1040, not run-measured].
   - Priority A (set): ground = low-poly turf shards (f945 crop set945_ground.png) — flat-shaded facets #393416 / #4d2e1e with exposed soil cracks #925a50, flat grass blade cards, flying clods are simple faceted rocks; no ink lines. Tree in this angle: dense painted bark grooves (same treatment as S3). Sky hole: soft white cloud ring with painted ragged edge and radial light streaks (2D-feeling god-ray card). Lawn chair: clean 3D tubes with webbing texture. Verdict: mostly stylised CG; painterly feel comes from the bark, the cloud ring and grade, not from line work.
   - Priority B (bodies): sheriff swing poses — arms noodle-bend into a big overhead arc (940-945 axe overhead, elbows ≈ 90-120°), wind-up back-lean 946-951 (line of action C-curve back), follow-through forward lunge 952-955 with front knee bent ≈ 110° and back leg straight; 961-985 stands, body turns (back view). Tow guy: bean torso tilted back ≈ 25° in the chair, arm noodle resting on chair arm bent ≈ 100°, legs bent over chair edge ≈ 90°; during the fall (1048-1056) body rotates with the chair as one rigid unit (no squash), lands on back with legs/chair legs up (1057+).
5. Light/camera: storm ambient + lightning (948-951, 957-960) and a hot bloom glow at the cut point (954-961, emissive white-yellow); after hole opens, bright top light + volumetric god rays (radial streaks); dust wall haze at horizon; FG turf blurred. Camera beats: 939-950 slow truck right (diffs ≈ 9); 951-955 fast push on the swing (diffs 19.9-26.7); 956-965 hold-ish with flashes; **966-985 fast tilt-up + pull-back** following the launched tree (diffs 27-41, peak f968 = 44.1 masked) — reads like a whip but is eased (diffs ramp down 30 → 10 over 975-984); 986-1009 slow descend (diffs 4-7); 1010-1037 crane down + push to tow guy, ease-in-out (diffs 6.8 → 13.9 peak f1034 → 2.4 by f1040); 1040-1044 near-hold (masked diff 1.8-2.0); 1045-1069 follow the tipping chair then drift (diffs 4-18).
6. Motion: axe smear — **white arc smear frames f952-953** on the swing (motion trail drawn as a solid crescent); tree launched straight up and shrinks to a dot in ≈ 6 f (966-971); cloud ring expands 967-984; umbrella tumbles across 973-996 (spinning); chair tip 1048-1056 = 9 f eased rotation ≈ 90° then 1-f settle; debris specks drift through sky on ones.
7. Tracking: camera follows tree (966-971) and then the umbrella/tow guy; no graphic tracking.
8. Cuts: hard in/out.
9. Overlays: captions only (FX all in-world).
10. Audio: "and chops the thing down. While the tow truck guy watches his whole business fall over. The" (31.50-35.60). Sync: smear/impact 952-954 vs "chops" 31.70 (f952) = 0 f; tree launch 966 vs "the thing" 32.10 (f964) = +2 f; sky hole opens 972 on "down." 32.40 (f973) = -1 f; tow guy head-turn 1034 vs "business" 34.50 (f1036) = -2 f; chair tips 1048 on "fall" 34.90 (f1048) = 0 f; lands 1057 on "over." 35.20 (f1057) = 0 f. Strong action-to-word lock (6 hits within ±2 f).
11. Change log: camera — 939 truck right, 951 push, 966 tilt-up/pull, 986 slow descend, 1010 crane-down push, 1045 follow/drift (6); character — 940 axe overhead, 946 wind-up, 952 swing, 961 stands/turns, 1048 chair tips, 1057 lands (6); face — 1034 head turn "o", 1036 deadpan, 1039 glance [uncertain] (3); prop/FX — 948 lightning crackle, 952 smear arc, 954 glow at cut, 957 lightning up trunk, 959 sparks, 962 sign flips, 964 wood chunk at lens, 966 tree launch, 967 cloud ring, 972 sky hole + god rays, 973 umbrella blows away (11); text pops 946, 950, 962, 972, 982, 988, 997, 1004, 1010, 1021, 1025, 1034, 1048, 1056, 1068 (15). Longest run with nothing but caption changing: **5 f** (1040-1044, masked diff 1.8-2.0; only sky specks drift).

## S5 (partial) — 1070-1080 (shot continues to ≈ 1102)
0. Timing: in range 1070-1080, 35.633-36.000 s, 11 f. In: hard (auto 1069). Out: beyond range (next change f1103, diff 12.1 — angle change [context only]).
1. Typography: "The" (1068-1071), "second" (1072-1083).
2. Colour (f1075): #383333 23 %, #785c59 20 %, #8b756d 19 %, #7b6c67 17 %, #e7d9c6 11 %, #98887b 10 %; luma 0.44, p2 0.129, p98 0.932, sat 0.20. Garage wall #84766e, floor #7d6665; accents red trim, teal shirt, red stool. Warm-neutral interior after the bright exterior = palette flip across the join.
3. Composition: wrecked cruiser fills left/centre (x 5-70 %), tow guy standing on red step stool right of centre (x 72 %), ceiling joists as leading lines to back wall; caption on car bumper.
4. Set (Priority A): cinder-block walls with realistic block texture (#706361-#5e534f, mortar #5e534f), black ceiling joists, fluorescent fixtures — reads as **clean CG / near-photoreal**, no ink, no painted texture (crop set1075.png). Car: damaged 3D model with crumpled hood and cracked windscreen decal. Priority B: tow guy standing — bean/tube torso teal, noodle legs straight-ish, one arm on hip [sheet]; smug half-lid face (1070-1080).
5. Camera: slow push-in (diffs 4.2-4.6), overhead practical light, soft shadows, slight vignette [uncertain].
6-9. No motion beyond push; no tracking; captions only.
10. Audio: "The second his cruiser's…" (35.60-).
11. Change log (in range): camera 1070 push; text pops 1072. Longest static: 0 f.

---
## Caption event list (frames; VO frame = round(t·30)+1; offset = caption-on − VO frame, negative = early)
| on | off | text | dwell f | VO word t (s) | VO frame | offset f |
|---|---|---|---|---|---|---|
| ≤721 (721) | 729 | on. | 9 (in range) | 24.00 | 721 | 0 [on-frame at/before 721; "going" at 720] |
| 730 | 739 | He goes | 10 | 24.40 | 733 | −3 |
| 740 | 754 | 15 | 15 | 24.70 | 742 | −2 |
| 755 | 763 | miles | 9 | 25.10 | 754 | +1 |
| 764 | 774 | an hour | 11 | 25.40 | 763 | +1 |
| 775 | 779 | with | 5 | 25.80 | 775 | 0 |
| 780 | 788 | both | 9 | 26.00 | 781 | −1 |
| 789 | 796 | hands | 8 | 26.30 | 790 | −1 |
| 797 | 801 | on the | 5 | 26.60 | 799 | −2 |
| 802 | 813 | wheel | 12 | 26.80 | 805 | −3 |
| 814 | 818 | and | 5 | 27.20 | 817 | −3 |
| 819 | 832 | slams | 14 | 27.40 | 823 | −4 |
| 833 | 842 | right | 10 | 27.80 | 835 | −2 |
| 843 | 851 | into | 9 | 28.10 | 844 | −1 |
| 852 | 856 | it. | 5 | 28.40 | 853 | −1 |
| 857 | 861 | He | 5 | 28.70 | 862 | −5 |
| 862 | 873 | climbs | 12 | 28.70 | 862 | 0 |
| 874 | 879 | out | 6 | 29.20 | 877 | −3 |
| 880 | 900 | furious, | 21 | 29.40 | 883 | −3 |
| 901 | 912 | grabs | 12 | 30.10 | 904 | −3 |
| 913 | 922 | an axe | 10 | 30.40 | 913 | 0 |
| 923 | 927 | off | 5 | 30.80 | 925 | −2 |
| 928 | 936 | the tow | 9 | 30.90 | 928 | 0 |
| 937 | 945 | truck | 9 | 31.20 | 937 | 0 |
| 946 | 949 | and | 4 | 31.50 | 946 | 0 |
| 950 | 961 | chops | 12 | 31.70 | 952 | −2 |
| 962 | 971 | the thing | 10 | 32.10 | 964 | −2 |
| 972 | 981 | down. | 10 | 32.40 | 973 | −1 |
| 982 | 987 | While | 6 | 32.80 | 985 | −3 |
| 988 | 996 | the tow | 9 | 32.90 | 988 | 0 |
| 997 | 1003 | truck | 7 | 33.20 | 997 | 0 |
| 1004 | 1009 | guy | 6 | 33.40 | 1003 | +1 |
| 1010 | 1020 | watches | 11 | 33.70 | 1012 | −2 |
| 1021 | 1024 | his | 4 | 34.00 | 1021 | 0 |
| 1025 | 1033 | whole | 9 | 34.20 | 1027 | −2 |
| 1034 | 1047 | business | 14 | 34.50 | 1036 | −2 |
| 1048 | 1055 | fall | 8 | 34.90 | 1048 | 0 |
| 1056 | 1067 | over. | 12 | 35.20 | 1057 | −1 |
| 1068 | 1071 | The | 4 | 35.60 | 1069 | −1 |
| 1072 | 1083 (beyond range) | second | 12 | 35.70 | 1072 | 0 |
Stats (40 events): 1-2 words each (multi-word: "He goes", "an hour", "on the", "the tow"×2, "an axe", "the thing" — 7), hard swaps, no gaps, dwell 4-21 f (mean ≈ 9.2 f), offsets −5…+1 (median −1, mean −1.3). Captions span all 5 joins without fading (730-739 over 733; 814-818 over 816; 857-861 over 861; 937-945 over 939; 1068-1071 over 1070) — matches guide.
In-world text events: "YOUR SPEED" plate 733-~769; LED "15" 742-~768 (lit on the word); "SHERIFF" livery 733-815, 816-860, 861-~880; "DON'T HIT THIS TREE" neon 816-938 (readable from 841); "TREE TOWING / CASH ONLY" A-frame 861-~912 (small, BG); "STRAIGHTAWAY" tower 721-732.

## Visual-change log summary (frame → class)
- S0: 730 text.
- S1: 733 cam; 740 text; 742 prop (LED 15); 755 cam (push); 755/764 text; 765 face [unc]; 769 char (walker exits); 775 face [unc]; 775/780/789/797/802/814 text; 786 cam (float); 797 face (mustache).
- S2: 816 cam; 816 prop (car rolling in); 819 text; 825 prop (impact); 826 prop (rear lift); 832 prop (drop); 833/843/852/857 text; 842 cam (ease-in push) + prop (sign jolt [unc]).
- S3: 861 cam; 862 text; 864 prop (door); 866 char + face (angry); 869/872/874/877 char; 874/880 text; 880 cam (settle) + prop (cracks); 884 face (red eyes); 886 face (dark) + prop (debris); 889 prop (squiggles); 892 cam (pull/orbit/roll) + prop (storm grade ramp to 905); 901/913/923/928/937 text; 913 cam (drift); 916 prop (axe flies); 928 char (arm up w/ axe) + prop (lightning); 929 prop (sparks).
- S4: 939 cam; 940/946/952 char; 946/950/962/972/982/988/997/1004/1010/1021/1025/1034/1048/1056/1068 text; 948 prop (lightning); 951 cam (push); 952 prop (smear); 954 prop (glow); 957 prop (trunk lightning); 959 prop (sparks); 961 char; 962 prop (sign flips); 964 prop (chunk); 966 cam (tilt-up) + prop (tree launch); 967 prop (cloud ring); 972 prop (sky hole); 973 prop (umbrella); 986 cam; 1010 cam; 1034 face; 1036 face; 1039 face [unc]; 1045 cam; 1048 char (chair tips); 1057 char (lands).
- S5: 1070 cam; 1072 text.

## Counts summary (frames 721-1080, 360 f, 12.0 s)
| shot | f in range | camera | character | face | prop/FX | text pops | longest static run (f) |
|---|---|---|---|---|---|---|---|
| S0 | 12 | 0 | 0 | 0 | 0 | 1 | 9 |
| S1 | 83 | 3 | 1 | 3 | 1 | 9 | 0 |
| S2 | 45 | 2 | 0 | 0 | 5 | 5 | 0 |
| S3 | 78 | 4 | 6 | 3 | 8 | 8 | 0 |
| S4 | 131 | 6 | 6 | 3 | 11 | 15 | 5 |
| S5 | 11 | 1 | 0 | 0 | 0 | 1 | 0 |
| total | 360 | 16 | 13 | 9 | 25 | 39 | — |
Non-text visual events: 63 in 12.0 s = **5.3 per second** (one every 5.7 f); prop/FX events alone 2.1/s. Face swaps 9 in 12 s = 0.75/s (inside the guide's 0.5-3.4/s band but near its floor; faces mostly hold one strong expression per shot and let FX do the acting). Joins 5 (all hard). Camera never stops: longest masked near-static run anywhere = 9 f (S0, slow recession) and 5 f (S4).

## rea-video agreement notes
/root/work/out/24_aD73kaL_PtY/ was absent at the start; at the end of the work it held only shots/ (shot_NNN_first/last.jpg thumbnails) and stems/ — VIDEO.md, video/timeline.md and video/shots/*.md were still not written (decompose still generating), so there are no rea-video shot boundaries or class calls to agree or disagree with (breakdown.json not read, per brief). `rea-video tiles` was used for all boundary checks (files listed in the header). [open item]

## Auto join candidates in range (/root/work/joins/24_aD73kaL_PtY.auto.csv)
| auto start,len | verdict | evidence |
|---|---|---|
| 732, 2 | CONFIRMED as join, reclassified **hard cut at 733** (not a 2-f blend) | diff 731→732 <6, 732→733 = 48.3, 733→734 <6; tiles_j733 shows f732 pure outgoing, f733 pure incoming |
| 813, 4 | CONFIRMED event, **reclassified hard cut at 816** (offset 3 f, no blend) | diffs 813-815 = 3.4-3.9 (camera float), 816 = 75.1; tiles_j816 |
| 938, 2 | CONFIRMED, **hard cut at 939** | diff 939 = 40.3; neighbours ≤ 9.5; tiles_j939 |
| 1069, 2 | CONFIRMED, **hard cut at 1070** | diff 1070 = 80.1; tiles_j1070 |
| — | **ADDED (missed): hard cut at 861** | diff 861 = 50.1 vs 19.8/16.0 neighbours; tiles_j861 |
No candidate rejected outright; all four were real cuts but none were blends.

## NEW vs master guide (with evidence)
1. **Joins are all hard cuts** in this range: 5/5 (f733, 816, 861, 939, 1070), 0 dissolves; guide says dissolves ~85 % and hard cuts 0-2 per video. The detector's "len 2-4" are hard cuts. Join rate 4.2/10 s (top of guide band).
2. **No bridge objects** across any of the 5 joins; continuity carried by subject (sheriff/car/tree) and VO instead.
3. **In-shot palette/weather ramp** for mood: blue sky #7aa5db (f870) → storm #8b8a93 (f900) → #9a8183 (f935) inside S3 (≈ f892-905), and storm → bright sky-hole blue #56abeb inside S4 (f972-984). Guide only lists palette flips across joins.
4. **Grade outside guide band**: day shots luma 0.56-0.67 (f725 0.61, f1000 0.65, f1040 0.67 > guide max 0.56); storm f945 luma 0.27, p98 0.584 (< guide p98 ≥ 0.84). Saturation low in town/sheriff shots (0.20-0.25 < guide 0.37).
5. **Character FX vocabulary not in guide**: red glowing emissive eyes with bloom (f884+), upper-face darkening (f886), red 2D zigzag anger squiggles orbiting the body (f889-1000), ground cracking into low-poly shards under the feet (f880+), levitating debris (886-938), telekinetic prop arrival (axe flies in 916-928) with lightning strike.
6. **Smear frames exist** (on a prop swing): white crescent smear f952-953; guide says no smear on characters.
7. **Sky-hole reveal**: cloud ring + ragged blue hole + radial god rays (967-1009) — a large in-shot VFX "beat" replacing a join; 131-f one-take with 6 camera beats (S4) incl. a fast eased tilt-up (diff peak 44 at f968) that functions like a whip without a cut.
8. **In-world number lands on the spoken number at 0 f**: LED "15" lights at f742 = "15" at 24.70 s. Action-to-word locks within ±2 f: impact 825 (+2), axe-in-hand 928 (0), smear 952 (0), sky hole 972 (−1), chair tip 1048 (0), landing 1057 (0).
9. **Sets read as clean/stylised CG** more than in #10/#14: town (S0), car bodies (glossy specular), garage (realistic cinder-block, S5) have no ink and little paint; only the tree bark carries hand-drawn ink dashes (4-5 px, #070000) and the cloud ring is painterly. This is relevant to Priority A: Rick's own video here would NOT pass a "no clean CG" test — the drawn look comes almost entirely from characters + FX.
10. **Asset continuity break**: the sheriff car is a white SUV with red stripe in S0 (f697-732) and a green/white "SHERIFF" SUV from S1 on (f733) — Rick tolerates model swaps across a hard cut.
11. Faces: only 9 face changes in 12 s (0.75/s) and each shot holds one dominant expression (angry 866-1000, deadpan 1036-1080) — the acting load moves to FX and camera (25 prop/FX events).
12. Head outline in MS 6-7 px at head 378 px (1.8 % of head width; guide 2-2.5 %); limbs much thicker than outline: 19-24 px noodles in MS (f882), 12-15 px in the walker wide (f760).

## Open [uncertain] items
- rea-video decompose package absent → no shot agreement possible.
- Roll angle in S3 892-912 not measured (visual only, est. ≤ 10°).
- Sheriff pupil change ≈ f775 and walker eyes-closed face ≈ f765 (motion blur, sheet resolution).
- Tow guy sideways glance ≈ f1039.
- Sign/tree jolt + debris at f842 (S2).
- S5 end frame (≈ 1102) and vignette in garage — outside range.
- Audio (music/SFX) not assessed — picture only.
- Walker step period ≈ 6 f (sheet estimate).

## VOCABULARY.md coverage (per shot; "same" = same as previous shot)
- **T Typography (all shots)**: heavy rounded geometric sans (Montserrat-Black class), sans, weight 800-900, normal width, roman, sentence case + digits ("15"), single level; ascender/cap ≈ 53 px @1920 (2.8 % H), x-height ≈ 36 px; tracking ≈ 0 %, no animation; kerning default; leading n/a (one line); word space ≈ 20-26 px [sheet]; baseline y ≈ 1375 (71.6 % H), no shift; centred; 1-2 words, width 5-32 % W; rag/orphans/widows/ligatures/glyph variants n/a; stroke ≈ 4-8 px black outside; fill #FFFFFF; no gradient, no glow; drop shadow soft dark below-right (visible as dark halo) [offset not measured]; no bevel/extrusion/path/warp/mask; no word emphasis.
- **LM Lettering motion**: hard swap, 0 f in/out, no easing/overshoot/stagger; hold 4-21 f (mean 9.2); sync −5…+1 f (median −1); placement x 50 %, y 71.6 %; reading ≈ 0.3 s/word (VO-led).
- **C Colour**: per shot above (S0 cool grey-blue; S1 neutral daylight + amber accent; S2 saturated greens 0.42; S3 neutral → storm violet-grey; S4 dark storm 0.27 → sky blue 0.65-0.67; S5 warm-neutral interior 0.44). Harmony: analogous greens/blues with red accents (sign, cap, eyes); contrast high (p2 0.08-0.18, p98 0.58-0.97); gradients: sky top-to-horizon, cloud ring radial.
- **S Shape+line**: characters round/capsule, monoline near-black outline 6-7 px MS / 20-24 px CU, no taper, corner radius large; sets: no outlines, bark ink dashes 4-5 px; low-poly shards for cracks; texture: painted bark, flat grass cards, no grain/halftone/hatching.
- **CL Composition**: S0 one-point symmetric; S1 lateral thirds → CU right-weighted; S2 top-heavy canopy, low horizon; S3 centred hero with neon ring halo; S4 trunk-split → radial sky → thirds on tow guy; S5 diagonal joists. Caption band kept clear of faces except S1 CU (caption on door below face). Safe area respected.
- **DL Depth+lighting**: sun key front-left (S0-S3), storm ambient + lightning (S3-S4), volumetric god rays (S4), fluorescent overhead (S5); contact shadows under feet/cars; specular on cars, neon bulbs; bloom on eyes, glow, lightning; vignette none outdoors; DOF on FG grass and BG trucks; haze/dust wall S4; parallax FG grass > BG; film grain none.
- **CM Camera**: see each §5; lens ≈ 24-35 mm; moves: truck, push (eased), crane, orbit with roll, fast tilt-up; no handheld shake, no zoom, no speed-ramp graphics; punch-in style push at 951-955 (5 f).
- **MD Motion design**: eased pushes (S-curve, ≈ 30 f), pose-to-pose characters on ones, smear 2 f (952-953), bounce 7 f (826-832), chair tip 9 f, axe arc 12 f (916-927), FX loops (squiggles, debris) on ones; no dissolves/wipes/morphs; hard cuts only.
- **CH Character**: head:body ≈ 1:1.5 (sheriff f882 head 378 px, torso+legs ≈ 600 px [estimate]); round heads; eyes O-rings (sheriff), dots/half-lids (others); brows angled for anger; mouth gritted/o/flat; face-swap cadence 0.75/s; no blinks seen in range; costume colour-blocking: sheriff khaki + brown hat, walker purple tracksuit + teal visor, tow guy teal shirt + red cap; props oversized (axe ≈ 1.3 × head height, f935).
- **IA Imagery**: all 3D sets (game-engine style) + 2D drawn characters + 2D/3D VFX; in-world signs carry facts ("YOUR SPEED 15", "DON'T HIT THIS TREE", "TREE TOWING CASH ONLY"); no maps/icons/logos/overlays.
- **AV sync**: action hits on words within ±2 f (6 hits listed S4 §10, plus LED 0 f, impact +2 f); music/SFX [uncertain: picture only].
- **EXTRA**: in-shot weather ramp as emotion; telekinetic prop gag; asset swap across cut; tree launched into a sky hole as a comic exaggeration of "chops the thing down".
