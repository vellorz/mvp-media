# Frame log: 14_VS1Z_Q-Klt8, "The Ancient Jar That Warned an Empire" (35,154,460 views), frames 779-1167

- Video: 1080x1920, 30 fps, 1945 frames. Range: f779-f1167 (t 25.93-38.73 s), 389 frames. **All 389 frames viewed** on every-frame sheets; fast motion re-opened as single frames / per-frame strips.
- Template: `_agent-prompts/frame-by-frame_v3.md`; definitions: `definitions_v3_2026-11-20.md` (incl. amendment v3.1: moving threshold 0.05 % W/f, ease by template fit). Independent measurement: the older every-frame log in `../frame-logs/` was NOT read.
- Sheets opened, in order (19): sheet_f0745-0768 (context), f0769-0792, f0793-0816, f0817-0840, f0841-0864, f0865-0888, f0889-0912, f0913-0936, f0937-0960, f0961-0984, f0985-1008, f1009-1032, f1033-1056, f1057-1080, f1081-1104, f1105-1128, f1129-1152, f1153-1176, f1177-1200 (context).
- Single frames / strips opened (scratch `/root/work/zoom/14_f0779_*`): full-res crops f790 (emperor), f840 (peasants + inventor), f1000, f1060, f1090, f1105 (inventor), f897/f951 (S3), f1125 (S6), f1019, f1047 (balls); per-frame strips: emperor face 779-806, emperor arm 786-805, throw 809-833, gate doors 864-875, inventor face 830-889, peasants 826-853, S3 inventor 897-952, S4 inventor 955-994, S5 stand-up 1050-1061, S5 jump 1078-1105, S6 run 1125-1167; overview pairs 813/840/888/897/924/951 and 999-1114.
- Tools: python cv2/numpy. Blend weights: least-squares fit F_k = (1-w)A + wB on 270x480 frames, caption band masked (`14_f0779_blend.py`). Camera: `camA.csv` (tool A), segmented with the section-5 rules (`14_f0779_moves.py`, `14_f0779_sub.py`); template tracking for layers / falls (`14_f0779_trk*.py`); caption-band change detector + words.tsv (`14_f0779_cap.py`); head-fill component + outline scan (`14_f0779_head.py`); k-means palettes; metrics.csv for luma/sat/p2/p98.
- `/root/work/out/14_VS1Z_Q-Klt8/VIDEO.md` **does not exist** (only shots/ and stems/ folders) -> the shot-boundary comparison with VIDEO.md / timeline.md was skipped.
- Tracker sign convention used below: tx/ty = motion of background content in % of frame width per frame (ty < 0 = content moves up the screen = camera tilts down). scale < 1 per frame = background shrinks = pull-out.

## Shot table

| shot | first f (incl. blend in) | last f (incl. blend out) | clean frames | duration | content | in | out |
|---|---|---|---|---|---|---|---|
| S1 | (before 779) | 812 | 779-804 in range | 34 f in range (partial) | emperor at throne, MS, red/gold interior | (outside range) | J1 dissolve 805-812 |
| S2 | 805 | 896 | 813-887 | 92 f, 3.07 s | castle gate exterior, day; inventor thrown out, 2 peasants laugh, gate doors close | J1 | J2 |
| S3 | 888 | 961 | 897-951 | 74 f, 2.47 s | sunset hill, inventor drags jar on cart uphill | J2 | J3 |
| S4 | 952 | 998 | 962-989 | 47 f, 1.57 s | dusk camp outside the walls, inventor seated by fire, jar at right | J3 | J4 |
| S5 | 990 | 1124 | 999-1114 | 135 f, 4.50 s | night; CU sleeping inventor -> balls fall into frogs -> wide; startle jump | J4 | J5 |
| S6 | 1114 | (after 1167) | 1125-1167 in range | 54 f in range (partial; next auto candidate f1212) | night city gate seen through portcullis; inventor runs to camera | J5 | (outside range) |

## Joins (blend-fit weights; 3-97 % rule; endpoint shots move, so ±1 f [uncertain])

| join | first blend f | last | len_f | weights (core) | type | bridge | auto candidate |
|---|---|---|---|---|---|---|---|
| J1 S1->S2 | 805 | 812 | 8 | .08 .22 .37 .56 .72 .82 .88 .91 | match dissolve | emperor's round white head dissolves into the round-topped gate-arch opening at the same screen area (f808-809 grin face sits inside the arch) [uncertain as intentional] | 799 len 10: **confirmed, start corrected** (799-804 weights 0.00-0.01, not blended) |
| J2 S2->S3 | 888 | 896 | 9 | .08 .13 .23 .35 .51 .67 .79 .90 .96 | match dissolve | jar on cart at screen left (grey) -> purple jar on cart at the same place (f893) | 890 len 4: confirmed, longer (9 f) |
| J3 S3->S4 | 952 | 961 | 10 | .07 .13 .21 .32 .43 .55 .68 .79 .88 .96 | dissolve | no clear shape match; sun glow -> sunset sky behind castle [uncertain] | 955 len 6: confirmed, longer |
| J4 S4->S5 | 990 | 998 | 9 | .07 .15 .25 .39 .53 .68 .79 .89 .94 | dissolve (time/mood: dusk -> blue night) | jar -> jar (partial), inventor -> inventor CU; palette flip warm -> blue in 9 f | 992 len 4: confirmed, longer |
| J5 S5->S6 | 1114 | 1124 | 11 | .05 .08 .19 .30 .46 .62 .74 .84 .89 .91 .94 | dissolve | centred inventor + arched jar silhouette -> arched portcullis, inventor near centre [uncertain] | 1111 len 10: confirmed |

No auto candidate rejected; none added (every visible join had a candidate). All five joins are dissolves during camera motion (both sides moving), placed on phrase onsets "threw"(808), "So he"(881-885), "and"/"lived"(951-957), "Then...one"(982-998), "He ran"/"to the"(1109-1124). Dissolve lengths 8-11 f (median 9).

---

## S1 (in range f779-812) emperor at the throne

0. SHOT TIMING: starts before range (prior join near f719-724 per auto list, not verified here). In-range clean 779-804, out = J1 dissolve 805-812 (8 f). 
1. CAMERA: camA speed 0.004-0.035 % W/f on every frame 779-804 -> by definition **still (26/26 frames)**; underneath is a sub-threshold slow pull-out drift (product scale 0.991 over 26 f, pan -0.23 % W). Locked on the emperor in a medium shot, throne centred behind him, left-of-centre subject. Depth layers: FG emperor, MG throne + goblet stand, BG wall/window (3). Parallax n/a (no pan). Eye-level, ~35 mm feel, everything sharp, no haze; warm interior vignette.
2. DESIGN: emperor (seen earlier in the video; measured here): see character sheet.
3. ACTIONS: goblet lift/toast 790-796 (anticipation 0, travel 3 f 790-793, overshoot 2 f 794-795 goblet slightly higher, settle 1 f 796), motion redraw (noodle arm redrawn bent), head tilts back with it. Holds: 779-789 (11 f; mouth and lids change), 797-805 (9 f; mouth purses 802-805).
4. FACE: 779 half-lid smug, mouth flapping (mouth dark-area changes at 776, 778, 780, 783, 786, 787, 788: ~2 f per shape, 775-789) while the narrator says "the world's most expensive" -> **mouth moves on narration, not on a quoted line** [uncertain: maybe meant as the emperor speaking]; 787 lids lower; 790 eyes closed content; 792 one-eye wink + raised brow (smug); 802 pursed mouth; 806 toothy grin (inside dissolve).
5. ASSETS: goblet (rigid translate with hand, 790-796, eased out, small overshoot).
6. STYLE: set = flat painted/drawn cards in a 2.5D room (fleur-de-lis wallpaper card, carved throne with dark brown 2-4 px ink on carvings, tufted red upholstery). Palette (k-means f790): #382024 46 %, #783D26 25 %, #C16C44 14 %, #7F7A76 9 %, #F2E9C9 4 %. Luma 0.316, sat 0.58, p2 0.09, p98 0.953. Warm key from left/front, soft. In-world: heraldic dragon shield on throne. No FX.
7. CAPTIONS: "expensive" (on 770, off 788), "toy" 789-801, "and" 802-807, "threw" 808-816 (spans J1, stays at full opacity over the dissolve).
8. PICTURE EVENTS: 790 goblet toast.
9. CHANGES: face 6, pose 1, camera 0.

## S2 f805-896 castle gate (day) — inventor thrown out

0. TIMING: 805-896 = 92 f (3.07 s), clean 813-887. In J1 (8 f), out J2 (9 f).
1. CAMERA (two moves, the camera never stops; hold 0/75):
   - M1 808-840 pull-out + tilt: scale 0.768, pan -1.87 % W, tilt -7.40 % W; speed 0.38 (809) -> 0.65 peak (f821, the apex of the throw) -> 0.14 (840); ease-in-out (template err 0.080). Follows the thrown inventor: he flies up through the arch and toward camera; the pull-out keeps him in the arch then lets him land at frame centre (x≈0.50 W, y≈0.60 H).
   - M2 841-893 push-in: scale 1.184, tilt -3.42 % W; speed 0.12 -> 0.24 (f855) -> 0.07 (893, into J2); classed linear (err 0.063) with a slow decelerating tail. Ends framed on inventor + jar (rule of "camera arrives on the subject"). M1->M2 reversal at f840-841 happens with no hold (direction flip in 1 f).
   - Depth layers: FG peasants + market stalls + road, MG gate wall, BG town street seen through the arch (3). Parallax not measurable by definition (no pan/truck >= 8 f). Eye-level, slightly low, ~28-35 mm; all sharp; no haze.
2. DESIGN: two peasants first seen here (brown robe left, blue-grey robe right), 2 tiny townswomen in the arch background (red skirts, f809-830), inventor (first seen in this range at f809; earlier appearances not checked).
3. ACTIONS: inventor thrown 809-831 (class fall; rigid card, same body drawing, rotates a little; arc apex f821; lands 830-831 snapping to a standing pose). Landing: no squash, no bounce; a dust puff hides the feet. Holds: inventor 833-889 (face changes only), peasants 813-887 (body still, faces change).
4. FACE: inventor 811 wide-O (flight), 829 gritted + sweat, 831 wide-O dazed, 834 wide-O frown, 838 wince + sweat, 840 squint frown, 843 half-lid frown, 846 flat-lid deadpan (held 24 f), 870 one brow up, 873 annoyed half-lid. Brown peasant 816 wide-O, 829 + sweat drop, **837 laugh ^^ open grin**; blue peasant 817 half-lid, 819 wide-O, **841 laugh** -> reaction cascade staggered 4 f.
5. ASSETS: thrown inventor fall samples (head centre, y px @1080, read from 540 strips ±20 px): 811 1040, 813 940, 815 860, 817 790, 819 750, 821 740 (apex), 823 770, 825 810, 827 900, 829 1050, 831 1160; whole-arc quadratic g = 3.41 H/s² (R² 0.991), falling half g = 3.52 H/s² (R² 0.993) -> accelerating. Character grows ×~1.7 as he comes toward camera. Jar on cart **pops in between f830 and f831** (absent at 830, fully there at 831; no motion) [picture: heavy thud]. Dust cloud 830-872: particle burst, soft-edged painted puff, expands then thins, motion-blur-like softness. Gate doors 866-873: rigid rotate, right leaf first (866), left leaf visible from 870, shut at 873, accelerating (ease-in), no bounce. Chicken lower right walks/pecks (loop) 813-887.
6. STYLE: true-3D/2.5D set with painted textures: stone blocks with 2-3 px brown joints and lit lips, red banners with gold lozenges, heraldic shield, wooden stalls with pinned drawn notices (a crossed-out jar notice, fish, crown) = in-world joke props; road with tyre-rut lines and painted pebbles. Palette f850: #9F8360 28 %, #C1AA8B 28 %, #E4D6C2 20 %, #66453C 17 %, #659BCD 4 %. Luma 0.600, sat 0.341, p2 0.235, p98 0.941. Soft daylight from upper left, contact shadows under peasants, no bloom. Prop count > 20 (stalls, barrels, sacks, cat, chicken, torches, banners, carts).
7. CAPTIONS: "threw" 808-816, "the" 817-819, "inventor" 820-832, "out of" 833-841, "the city" 842-855, "jar" 856-868, "and" 869-872, "all." 873-880, "So he" 881-896 (spans J2).
8. PICTURE EVENTS: 809 throw whoosh, 830 landing thud, 831 jar clank, 837/841 laughs, 873 doors slam.
9. CHANGES: camera start 808, change 841; poses 3; faces 16; props/FX 5.

## S3 f888-961 sunset hill — dragging the jar

0. TIMING: 888-961 = 74 f (2.47 s), clean 897-951.
1. CAMERA: one move 894-955, tracker type tilt +41.1 % W with scale 0.917 and pan -2.4 % W, ease-in-out (err 0.057), speed 0.18 -> 1.01 peak (f927-931) -> 0.49. Feature tracks show what it is: **sky card and clouds locked (0 px over 54 f)**, sun moves ~+60 px (saturated, [uncertain]), the hill + cart + inventor layer slides **down 350-440 px** (jar knob y 665->1057, ground rock 945->1292). Read as a crane/pedestal rise that keeps the infinitely far sky fixed, while following the cart (inventor held at x≈0.70-0.75 W). Parallax ratio FG:sky = inf (sky 0 px) -> reported null. Layers: hill/cart FG, pink mountain MG, sun + sky card BG (3). Low camera, backlit; strong haze/bloom around the sun.
3. ACTIONS: inventor pull/walk uphill 897-951, cycle under a robe (legs hidden). Head bob vs ground: rel. y extremes at f918/933/945 (low) and 926/939/951 (high) -> period 12-15 f; bob 20-28 px = ~30-40 % H (H = 70 px at f930) [uncertain: includes body rocking]; ground travel 3.1 px/f -> stride ≈ 40 px ≈ 0.57 H per 13 f [uncertain]; strong forward lean (~30-40°, eyeballed) [uncertain]. No hold.
4. FACE: strain set cycling: 897 squint, 903 wide eyes, 908 squint, 911 gritted, 917 eyes up, 931 wince, 937 strain, 947 gritted wince (~8 swaps in 55 f) [±1 f].
5. ASSETS: cart drive/ride uphill (wheels turn, whole cart rigid), bird flock enters 917 top right and drifts left to 955 (flap loop, tiny 2D V-shapes).
6. STYLE: flat painted sky card with cloud cards (lit bottom edge), radial god-ray fan behind a bloom sun, toon-banded pink mountain with stipple spots, purple hill with painted grass strokes. Palette f925: #FDC098 28 %, #270B22 27 %, #E87F83 21 %, #71343F 12 %, #FEF4CF 9 %. Luma 0.527, sat 0.495, p2 0.055, p98 0.98; lowest edge density in range (0.123) = soft painterly shot. Backlight, rim on jar, characters silhouetted but face still bright.
7. CAPTIONS: "So he" (881-896), "dragged it" 897-909, "up" 910-913, "a hill" 914-922, "outside" 923-935, "the walls" 936-950, "and" 951-956.
8. EVENTS: cart creak loop 897-951, birds 917.
9. CHANGES: camera 1, pose 1 (cycle), faces 8, FX 1.

## S4 f952-998 camp at dusk

0. TIMING: 952-998 = 47 f (1.57 s), clean 962-989.
1. CAMERA: one slow push-in 952-998, scale 1.123, linear (err 0.041), speed 0.13-0.16 % W/f throughout (constant creep); moving 28/28 clean frames. Static composition: inventor right-of-centre (x≈0.55 W), jar right, castle skyline BG. Layers: FG grass/vegetable bed/path, MG camp (fire, laundry, cauldron, jar), BG castle city + sunset sky (3); BG softly blurred/hazed.
3. ACTIONS: none; inventor seated hold 957-990.
4. FACE: 955 half-lid look left, 964 eyes closed content (5 f), 969 half-lid look right, 978-979 blink (2 f), 984 half-lid look right, 991 neutral.
5. ASSETS: campfire flame loop 957-990.
6. STYLE: dense set (cauldron on tripod, laundry line with the inventor's blue robe, cabbages in a raised bed, lantern post, watering can, path) = joke details. Palette f975: #8C5D45 30 %, #59432C 22 %, #C1785F 21 %, #EE9C7C 19 %, #FCDEB9 6 %. Luma 0.505, sat 0.522, p2 0.22, p98 0.929. Warm golden rim, haze on the far castle.
7. CAPTIONS: "lived" 957-963, "there" 964-969, "alone." 970-981, "Then" 982-995 (spans J4).
8. EVENTS: campfire crackle 957-990.

## S5 f990-1124 night: balls drop

0. TIMING: 990-1124 = 135 f (4.50 s), clean 999-1114. The longest shot in range; one continuous take with 4 eased beats.
1. CAMERA (overall scale 0.30 = a ×3.3 pull-out reveal; hold 11/116, longest still run 11 f at 1102-1113):
   - 1002-1033 tilt-down + pull-out, **object-follow of ball #1**: tilt -44.1 % W, scale 0.670, ease-in (err 0.114), speed 0.14 -> 2.81 peak (f1023) -> 1.17. The ball stays in frame centre-right while the CU inventor slides up.
   - 1034-1058 pan + pull-out: pan +12.1 % W, scale 0.761, linear, speed 0.93 -> 0.52 (follows ball #2 on the left [uncertain]).
   - 1059-1076 pull-out + tilt-up: scale 0.689, tilt +10.5 % W, linear, peak 1.64 % W/f at f1069.
   - 1077-1101 pull-out, scale 0.860, **ease-out** (err 0.028), 0.92 -> 0.06.
   - Hold 1102-1113 on the wide (jar centred, inventor centred).
   - Parallax: moon/sky nearly locked (moon moves < ~15 % W while the jar shrinks ×3.3) -> layers FG frogs, MG jar + inventor + dragons, BG landscape/castle + sky/moon (3+); ratio not computed (no clean pan segment) [uncertain].
2. DESIGN: inventor CU (head off left edge at f1000), MS f1060 (H 275 px), full figure f1105 (H 164 px). Dragons and frogs are **true-3D sculpted props with no outline**, glossy bronze balls with specular highlight.
3. ACTIONS: stand-up 1054-1055 (snap, 1 in-between 1054); startle **jump 1083-1089** (up 2 f 1083-1084, hang 3 f 1085-1087 with hair spikes, down 2 f 1088-1089; rise ≈ 1.1-1.2 H [uncertain]; no squash/stretch); arms flung out 1089-1100 (noodle arms, dot hands, elbows sharply bent), redrawn down 1101-1104, hidden 1105. Holds 999-1053 (asleep), 1056-1082, 1090-1100, 1105-1114.
4. FACE: 999 asleep (closed lids, o snore mouth), 1036 one eye opens, 1049 + sweat drop, 1055 startle (one big round eye), 1059 wide-O frown, 1067 wince, 1071 wide-O worried, 1081 squint > <, 1083 eyes shut gritted, 1084 wide-O gritted + hair spikes, 1097-1099 blink (3 f), 1100 wide-O gritted.
5. ASSETS (falls; y = ball centre px @1080, screen space):
   - Ball #1 1019-1031: 1021 956, 1022 972, 1023 998, 1024 1034, 1025 1080, 1026 1136, 1027 1200, 1028 1274, 1029 1358, 1030 1450 -> g = **4.47 H/s² on screen (R² 1.000; straight line R² 0.954) = accelerating**; relative to the jar (dragon snout) g = 3.15 H/s² (R² 1.000). Into frog mouth f1031; no bounce, no squash, no blur; ball ≈ 90 px.
   - Ball #2 1043-1051: 796, 834, 880, 934, 994, 1058, 1130, 1206, 1288 -> g = 2.85 H/s² (R² 1.000).
   - All remaining balls drop together 1071-1080 (small, at wide scale).
   - Z letters 996-1035 float up from the sleeping head (2D flat letters with dark outline, drifting/fading); bat flock bursts from the tree 1083-1111 on the jump (2D silhouettes).
6. STYLE: blue night grade, one cool moon emitter, rim light on the jar, flat painted sky with cloud strips, 3D frogs/dragons. Palette f1060: #3D4486 29 %, #232850 26 %, #2251C2 25 %, #7F75BE 15 %, #E6D4F1 4 %; luma 0.32, sat 0.63, p2 0.118, p98 0.894; f1100 luma 0.305, sat 0.692, p98 0.694 (wide night: highlights dimmer, face stays brightest). Character head fill takes the night tint (#F2D7F7).
7. CAPTIONS: "one" 996-1004, "night," 1005-1015, "a ball" 1016-1028, "dropped," 1029-1042, "then" 1043-1048, "another." 1049-1061, "Then" 1062-1070, "all eight." 1071-1090, "At" 1091-1093, "once." 1094-1108, "He ran" 1109-1123.
   - Picture-on-word: ball #1 lands 1031 vs "dropped," word f1028 (+3 f); ball #2 drops 1043 on "then" (1043, 0 f), lands 1051 on "another." (1048, +3 f); all balls drop 1071 on "all" (1071, 0 f).
8. EVENTS: 999 snore, 1019/1031 ball #1, 1043/1051 ball #2, 1055 startle, 1071-1080 clank cascade, 1083 jump sting, 1084 bats.
9. CHANGES: camera 5 (start + 3 beat changes + stop), poses 4, faces 12, FX 6.

## S6 f1114-1167 (partial) the portcullis

0. TIMING: starts 1114 (J5 1114-1124), continues past the range (sheet to f1200 shows the same shot).
1. CAMERA: 1119-1167+ pull-out + pan: scale 0.829, pan -10.5 % W, tilt -3.5 % W, linear (err 0.057), speed 0.19-0.40 % W/f. **Parallax measured**: torch on the gate (FG) moves 187 px left in 42 f; far hut chimney (BG) 38 px; moon 74 px -> FG:BG ≈ 4.9 (torch:hut) / 2.5 (torch:moon) [uncertain layer assignment of the moon]. Layers: portcullis + stone arch (FG), village + path (MG), mountain/sky/moon (BG) = 3. The camera does NOT follow the runner: he comes straight at the lens.
3. ACTIONS: run toward camera 1119-1167+ (cycle; head width grows ~32 px -> ~270 px, ×8.5 in 42 f, accelerating; lantern swings; cadence not measurable through the bars [uncertain]).
4. FACE: 1148 screaming grin, wide eyes; 1159 wide eyes toothy + sweat drop (no lip-sync; "screaming" is narration).
5. ASSETS: torches flicker loop; lantern swing.
6. STYLE: wooden bars with drawn wood-grain knots and bolts, stone arch with 2-3 px dark joints, warm torch bloom against blue night (complementary). Palette f1145: #4F4565 32 %, #2C2540 26 %, #5E6BAF 23 %, #916A6E 14 %, #D2B7C2 4 %; luma 0.341, sat 0.431, p98 0.729.
7. CAPTIONS: "to the" 1124-1129, "city" 1130-1136, "gates," 1137-1147, "screaming" 1148-1167 (off at 1167; "for" on at 1168).
8. EVENTS: footsteps + lantern rattle 1125-1167, scream 1148.

---

## Character design sheets

**Emperor** (seen before the range; measured f790, crop x0-700 y250-1450). Head fill width **H = 349 px (32 % W, medium shot)**; visible fill height 282 (top under the hat) -> aspect ≥ 0.81; fill #F7F9E5; outline #3D2A1A, **19-21 px left/right at three rows = 5.5-6 % H** (thick; may include anti-alias, cf. guide m.6 thick group) [uncertain]. Hat: navy officer/pillbox cap (#4B343B) with two gold bands and strings of coloured jewels. Eyes: half-lid lines with flat dark brows; no pupils in this pose; mouth = dark drooping moustache-shaped frown. Body: long navy-purple robe tube #3F2B47 with red/gold crossed sash (#D62D2A) and red belt band; arm = dark noodle line, hand hidden behind goblet (#B27F33); legs hidden. Shading flat, takes warm room tint. Costume cue: cap + sash.

**Inventor** (first seen in range f809). Measured f1105 (wide) H = 164 px; f1060 (MS) H = 275 px (25 % W), outline 7-10 px left = ~3.3 % H, colour #230B2A at night; f930 H = 70 px; S2 f840 H ≈ 97 px. Head: near circle, hair = dark brown (#5C3E40) striped bun cap with a gold hairpin ending in a teal bead (cue). Fill #FFFBF7 day, #F2D7F7 night (scene tint). Eyes: dots / circles with dark rings (wide-O), half-lid lines, closed lines; brows short dark strokes; no nose; mouth shapes: small o, frown, gritted rectangle of teeth, open grin. Body (f1105): blue robe tube #2941A8, white crossed collar, gold sash (#C99152) at 0.68 of torso; neck-to-hem **2.04 H**, width 0.64 H; head top-to-sole **2.87 H**; legs hidden (robe). Arms: dark curved noodle ~7 px (≈ 4 % H) with sharp bends, **dot hands ≈ 12 % H**, no fingers. Flat fill, no cel band; contact shadow on the ground in S2.

**Peasant (brown robe)** (first f809; measured f840): H = 125 px, fill #FFF7EB, outline 2-7 px (#44332C), conical black cap, brown robe #86653F with green belt, robe neck-to-hem ≈ 2.1 H, width ≈ 0.85 H, total ≈ 3.3 H, small dark shoes, arms folded/hidden. Flat.

**Peasant (blue-grey robe)** (first f809; measured f840): H = 113 px, fill #FFF9EE, outline 2-6 px (#3A281C), black conical cap, robe #5B7983 with rust belt #C0664A, robe ≈ 2.2 H, width ≈ 0.87 H, total ≈ 3.3 H, one noodle arm folded across the chest.

Background townswomen (f809-830, through the arch): tiny (H ≈ 40 px), red skirts, plaid tops, same head construction.

## Counts summary
- Frames viewed 389 / 389. Shots 6 (4 complete, 2 partial). Joins 5 (all dissolves, 8-11 f; 2 shape-matched). Camera moves 9 (S1 drift is sub-threshold). Characters 4 sheets (+ background women). Actions 7. Assets 17. Caption events 37 (36 start in range + "expensive" carried in). Face swaps logged 50, blinks 2 (2 f and 3 f). Holds 10.
- Visual-change classes (approx.): camera start/change 10; character pose 9; face swap ~50; prop/FX 17; text 37. Longest run with nothing but caption changing: none ≥ 12 f (camera or face moves in every 10-f window; S1 779-789 has mouth flaps) [uncertain].
- Hold share by definition: S1 1.00 (sub-threshold drift), S2 0.00, S3 0.00, S4 0.00, S5 0.09, S6 0.00.
- Caption timing: 37 events, dwell 3-20 f (median 13 f); onset vs word -4 to +2 f (median 0).

## NEW vs master guide
1. **Dissolves are 8-11 f in this range (median 9)**, all five; guide #14 median 7. Auto candidates under-measured 4 of 5 (len 4-6).
2. **Camera direction reversal without a hold** (S2: pull-out ends f840, push-in starts f841).
3. **Crane-rise with a locked sky card** (S3): sky/clouds 0 px while hill+cart slide 350-440 px; a cheap 2-layer way to sell "going uphill".
4. **Object-follow tilt on a falling prop** with a 103-f compound pull-out ×3.3 reveal (S5 1002-1101) ending in a 25-f ease-out and an 11-f hold: four beats in one take.
5. **Gravity on screen**: falls accelerate (quadratic R² 1.000): ball 4.47 H/s² (camera-assisted), 2.85 H/s²; thrown character 3.4-3.5 H/s². No bounce, no squash, no blur on landings; the receiving frog catches it.
6. **Prop pop-in**: jar on cart appears in one frame (f830->831) with no motion, hidden by the landing dust.
7. **Mouth flaps on narration** (emperor 775-789, ~2 f per shape) — the guide says lips move only on quoted lines [uncertain].
8. **Startle jump**: 6 f total (2 up, 3 hang, 2 down... landing on f1089) with hair-spike secondary; bats burst on the same frame.
9. **Character runs straight at the lens** (×8.5 head growth in 42 f) while the camera pulls out and pans the other way: FG:BG parallax 4.9 through bars.
10. Inventor robe body: neck-to-hem 2.0-2.2 H, total 2.9-3.3 H, legs hidden — robes, not the "short torso on long legs" of m.2 (costume-driven exception).
11. Emperor head outline 19-21 px at H 349 (5.5-6 % H), above the guide's 2-3.5 % clean band [uncertain].
12. Picture events land on the word: ball drops/landings 0 to +3 f after the word.

## CLONE SPEC (codable, from this range)
1. dissolve_len = 8-11 f (median 9), linear core, during camera motion on both sides (J1-J5).
2. dissolve_bridge = match the hero object position (jar->jar f888-896; head->arch f805-812).
3. camera_moving_share = 0.91-1.00 per shot (S2-S6); max hold 11 f after an ease-out (S5 1102-1113).
4. ease_out_landing = final beat 25 f, speed 0.92 -> 0.06 % W/f (S5 1077-1101).
5. reveal_pullout = ×3.3 over 103 f in 4 beats (S5 1002-1101).
6. slow_push_in = scale 1.12-1.18 over 47-53 f, linear, 0.13-0.24 % W/f (S4, S2 M2).
7. object_follow = tilt with the falling prop, peak 2.8 % W/f at mid-fall (S5 f1023).
8. fall_gravity_screen = 2.9-4.5 H/s², quadratic, no bounce/squash/blur (balls, thrown inventor).
9. dissolve_count / take length: shots 1.6-4.5 s (47-135 f).
10. face_swap_rate = ~50 swaps in 389 f ≈ 3.9 swaps/s across characters; hard swaps, no in-betweens.
11. reaction_cascade = second character reacts 4 f after the first (peasant laughs 837 / 841).
12. snap_stand = 2 f with 1 in-between (1054-1055); jump = 2 up / 3 hang / 2 down f (1083-1089).
13. blink = 2-3 f (978-979, 1097-1099).
14. caption = 1-3 words, dwell 3-20 f (median 13), onset -4..+2 f of the word (median 0), hard swap, spans dissolves.
15. inventor build = head-top-to-sole 2.9 H, robe 2.0 H, width 0.64 H, noodle arms ~4 % H, dot hands 12 % H, outline ~3.3 % H.
16. sky_card_lock = far sky 0 px while FG moves 350-440 px in a rise (S3).
17. parallax_FG:BG = 4.9 in a pull-out+pan (S6, torch vs village).
18. grade: day ext luma 0.60 / sat 0.34; sunset 0.53 / 0.50; dusk 0.51 / 0.52; night 0.31-0.34 / 0.43-0.69 with p98 0.69-0.89.

## VOCABULARY groups (one line per shot)
- T / LM: captions as guide d (white heavy rounded sans, black stroke, centred at the 71.7 % baseline), hard swap, no animation, span dissolves (808, 881-896, 982-995, 1109-1123) — all shots.
- C: S1 warm red/gold interior; S2 sandy day neutrals + blue sky; S3 peach/pink/purple sunset (analogous warm, high bloom); S4 golden dusk; S5 blue/violet night with warm bronze accents; S6 blue night + orange torch (complementary).
- S: monoline dark outlines on 2D characters (4-21 px by size), set ink 2-4 px in surface dark colour on masonry/wood; 3D props (dragons, frogs, balls) unoutlined.
- CL: S1 subject left of centre with throne frame; S2 symmetric gate frame, subject centred; S3 diagonal slope leading line to sun; S4 thirds, subject right-centre; S5 centred jar/inventor symmetric; S6 frame-in-frame through bars.
- DL: S1 soft warm key, vignette; S2 soft day sun, contact shadows; S3 backlight, bloom, god rays, haze; S4 warm rim, BG haze; S5 cool moon key, jar rim; S6 torch bloom, cool fill.
- CM: see camera rows; no handheld, no roll, no whip.
- MD: falls ease-in, camera beats eased, pose changes snap/redraw, no smears, hair-spike secondary 1084-1088.
- CH: round heads, dot/ring eyes, robe bodies, noodle arms with dot hands; ≈4 swaps/s; blinks 2-3 f.
- IA: painted cards + 3D props; in-world drawn notices on stalls (S2), heraldry (S1, S2).
- AV: picture events on words 0..+3 f; sounds listed in section 8 are [picture only].
- EXTRA: prop pop-in under dust (f831); mouth flaps on narration (S1).

## Open [uncertain] items
- Join first/last frames ±1 f (both sides move during every dissolve); J3/J5 bridges.
- S3 tracker "tilt" is really a layer slide (sky locked); type label = interpretation.
- Inventor walk cadence, stride and bob in S3 (legs hidden; head-bob based).
- Run cadence in S6 (occluded by bars).
- Emperor outline 19-21 px (may include anti-alias/hat shadow); emperor mouth flaps: meant as speech or not.
- Thrown-inventor fall samples are hand-read from 540 strips (±20 px).
- Eye size/spacing % H not measured (faces change pose every few frames).
- Whether the inventor/peasants appear before f779 (not checked; older log not read by rule).
