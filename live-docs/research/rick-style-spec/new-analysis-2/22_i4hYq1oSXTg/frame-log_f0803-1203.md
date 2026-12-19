# Frame log: 22_i4hYq1oSXTg "How One Cart Stopped an Entire Army" (9,235,908 views), frames 803 to 1203

- Range: f803 to f1203 (26.73 to 40.07 s), 401 frames. **All 401 frames were viewed**: on every-frame sheets, and as single frames or strips at every fast move.
- Sheets opened, in order: sheet_f0769-0792 (context before), 0793-0816, 0817-0840, 0841-0864, 0865-0888, 0889-0912, 0913-0936, 0937-0960, 0961-0984, 0985-1008, 1009-1032, 1033-1056, 1057-1080, 1081-1104, 1105-1128, 1129-1152, 1153-1176, 1177-1200, 1201-1224, 1225-1248 (context after). 20 sheets.
- Single frames and montages opened (540 px frames, crops): f801-812, f813-824, f864-869, f880-885, f909-920, f936-958 (every 2nd frame), f962-982 + f1076-1082, f1097-1102, f1110-1152 (selected), f1136-1141, f1168-1173. Full-res 1080 crops: f880, f895, f913, f933, f1060, f1195. rea-video strip: /root/work/zoom/22_tiles_1018_1.jpg (f1018-1023).
- Tools: camA.csv (camera track), Python PIL/numpy scripts (caption-band white-pixel diff for caption swaps; blend-weight fit for dissolves; row and column pixel scans for H, outline and limbs; k-means palette; grade statistics), OpenCV Farneback flow for layer speeds; rea-video tiles.
- rea-video VIDEO.md: **missing** (/root/work/out/22_i4hYq1oSXTg/ does not exist), so there are no boundaries of its to compare.
- Frame numbering: frame n is at time (n-1)/30 s. VO word frame = round(t*30)+1.

## Shot table
| shot | span incl. dissolves | clean frames | duration (clean) | in | out |
|---|---|---|---|---|---|
| S1 fort yard, day, commander on the grass mound | started before f769 to f875 | to f866 | in range f803-866 = 64 f (2.13 s); shot started earlier | (before range) | match dissolve f867-875 (9 f) |
| S2 night rain on the wall, cart (the "human umbrella") | f867-1110 | f876-1099 | 224 f (7.47 s); 244 f with the dissolves | match dissolve f867-875 | dissolve f1100-1110 (11 f) |
| S3 dawn on the wall, asleep on the cart, ladders | f1100-1177 | f1111-1170 | 60 f (2.00 s); 78 f with the dissolves | dissolve f1100-1110 | dissolve f1171-1177 (7 f) |
| S4 army charges through the field, general under a parasol | f1171 to past f1203 | f1178 to past f1203 (next dissolve starts about f1211/1212, outside the range) | at least 26 f in range | dissolve f1171-1177 | (after range) |

### Joins (blend-weight fit, 3 to 97 % rule, both shots moving so ±1 f)
| first blended frame | length | type | bridge | auto list |
|---|---|---|---|---|
| f867 (weights .22 at 867, .49 at 870, .91 at 875; first lantern ghost seen at f867-868) | 9 f | match dissolve | the commander in both shots, head at nearly the same screen spot; day to night | **missed by auto (added)** |
| f1100 (weights .12 at 1100, .54 at 1105, .93 at 1110; roof ghost first seen at f1100) | 11 f | dissolve (time change, night to dawn, on "next morning") | no positional bridge; same cart and same commander re-staged | auto 1104 len 12: **confirmed**, start corrected to 1100 (auto start is 4 f late) |
| f1171 (weights .14 at 1171, .64 at 1174, .96 at 1177) | 7 f | dissolve | no positional bridge; "human umbrella" leads into a real parasol | auto 1169 len 6: **confirmed**, start corrected to 1171 |
Rejected: none in range. Not a join: the 1-frame camera jolt at f1138 (in-shot) and the fast orbit at f1021-1028 (checked on the strip; continuous).

---
## S1 (f803-866 in range; dissolve out f867-875)
**0. Timing.** It runs from before the range; in the range f803-866 (64 f, 2.13 s). Out: match dissolve f867-875.
**1. Camera.** camA: (a) f<803 to 837 pull-out plus pan right with a crane-up feel: total scale 0.681, pan 19.4 % W, tilt 0.9 % W. Ease-out (speed 1.44, 0.84, 0.27 % W/f at 10/50/90 %; peak at the start). The wall, pagoda and red cone tower are revealed; the mound and characters shrink toward the frame centre. (b) f838: still (one frame, the reversal). (c) f839-866 push-in toward the commander: scale 1.888, tilt 5.1 % W; speed rises 0.71 to 1.45 (peak f858) and is still 1.2 % W/f as the dissolve starts, so the outgoing move runs through the join (guide rule b, confirmed). Hold frames 1, moving 63. Parallax: FG grass blades (bottom 30 %) slide much faster than the wall; ratio not measured (a pull-out, not a truck), so n/a. 3 layers: FG grass, MG mound and characters, BG wall and sky. Lens: wide, about 20-24 mm feel; camera low (grass in the lower third). DOF: FG grass soft. Haze: mild warm haze on the far hills.
**2. Characters.** C1 commander, C2 green guard and about 8 crowd soldiers, all first seen before the range (design sheets below).
**3. Actions.** C1 head turn back to front, snap at f806 to f807 (back-of-head drawing f801-806, front face f807). C1 knee lift f807-812 (one leg raised; knee about 90 deg [uncertain], wide shot), down by f813. Holds: C1 body f813-866 (face only). The crowd stays still; faces swap.
**4. Faces.** C1: f807 smug half-lid, f813 neutral dot eyes, f849 smug half-lid. C2: wide O-eyes and open mouth throughout, helmet back on at f820. No lip-sync.
**5. Assets.** The helmet knocked off by the slap (f778, before range) tumbles across the sky, about 28 deg/f (flat at f813 to vertical at f816 to upside-down at f818), and lands on the guard's head at f820 with no bounce. y samples at 1080 px: 813:648, 814:684, 815:732, 816:744, 817:786, 818:816, 819:868. Fit: g = 0.56 H/s², R² 0.989, linear R² 0.988, so it is **not clearly accelerating** (the camera pull-out contaminates it) [uncertain]. Dust debris specks float f803-815.
**6. Style.** True 3D set: stone fort wall with block masonry (dark joints, cracked plaster lines, painted mottling), blue dragon banners, wooden gate arch, red pagoda eaves, painted backdrop hills, real 3D grass. Thin dark lines on the wall cracks. Grade at f835: luma 0.40, p2 0.057, p98 0.87, sat 0.39. Palette #18301d (26 %), #8d8291 (25 %), #547649 (21 %), #4f3d4c (14 %), #d7c0c3 (13 %). Golden-hour pink-violet sky; warm key from the right; soft contact shadows; no vignette.
**7. Captions.** See the table below.
**8. Sound-picture events.** f820 helmet lands on the head.
**9. Visual changes.** Camera change at f838 (pull to push); C1 turn f807; knee f807 and f813; faces f807, f813, f849; asset: helmet lands f820; 6 caption swaps. The longest run with only caption and camera changes is f821-848 (28 f).
**VOCABULARY (S1).** T/LM: captions as in guide d (hard swap). C: listed above. S: monoline character ink, thin crack lines on the set. CL: centred subject, crowd in a band at 45-55 % H, lower 30 % grass. DL: warm key, haze, FG blur. CM: crane/pull-out, then push-in. MD: snap poses, no squash. CH: see the sheets. IA: 3D set, banners as in-world graphics. AV: helmet landing. EXTRA: the outgoing push runs through the join.

## S2 (f867-1110; clean f876-1099)
**0. Timing.** 224 clean frames (7.47 s). In: match dissolve f867-875. Out: dissolve f1100-1110.
**1. Camera.** It never stops: 12 still frames out of 224 (all in the slow drift at f1035-1099; longest still run 5 f, f1045-1049). Moves, from camA and confirmed by eye:
| start | end | type | size | ease (how known) | follows |
|---|---|---|---|---|---|
| 873 | 893 | push-in | x1.447, tilt 3.9 % W | ease-out (1.84 / 0.55 / 0.16 % W/f) | commander, head kept central |
| 882 | 883 | **snap push inside the ease** | x1.145 in 2 f (8.5 %, then 5.6 % per f) | snap | head on "pours." (caption f882) |
| 894 | 901 | drift, pull-out begins | x0.972 | ease-in | none |
| 902 | 933 | pull-out + pan | x0.612, pan 28.7 % W | linear fit (1.60 / 1.46 / 0.67) | commander during the coat throw |
| 934 | 954 | orbit/pan round the cart | pan 24.9 % W, x0.905 | ease-out | commander climbing |
| 955 | 983 | orbit/pan | pan 18.1 % W | ease-in-out (0.54 / 0.85 / 0.27) | commander lying down |
| 984 | 1008 | push-in | x1.114 | linear (0.13 / 0.29 / 0.23) | commander |
| 1009 | 1034 | **orbit round the cart** + push | 45.8 % W, x1.342, peak 4.03 % W/f at f1022 | ease-in-out | commander kept right of centre; guard swings into frame from the left at f1028 |
| 1035 | 1099 | slow drift push | x1.073 (0.04-0.15 % W/f) | linear | none |
Parallax at f1022-1026 (Farneback, % W per frame): far rain sky 0.0, railing behind the cart 3.0, cart in front 1.4. The background moves faster than the subject, so this is an **orbit with the cart as pivot**; MG to FG ratio 2.1 (inverted, orbit). 3 layers. At f940: top 1.47, middle 1.0, cart wheel 0.21 (same orbit pattern). Lens: wide; camera at eye level in the CU, low near the cart. DOF: far wall soft; rain streaks sharp. Haze: dense rain haze; the background goes misty after f1021.
**2. Characters.** C1 commander in a medium close-up, H = 372 px at f880 (34 % W) and about 530 px at f895 (CU, 49 % W). The costume swaps to a beige undershirt at f916. C2 green guard (H about 360 px at f1060). Two small background guards (green and blue coats) at f949+.
**3. Actions.**
| char | class | start | end | ant | travel | over | settle | type | angles | note |
|---|---|---|---|---|---|---|---|---|---|---|
| C1 | throw | 911 | 921 | 0 | 5 | 0 | 0 | snap | elbow about 170 (straight line arm) | arm reaches out left f911-915; **the coat is removed by a 1-frame costume swap at f916** (red to beige) and becomes a cloth prop |
| C1 | climb | 939 | 958 | 0 | 19 | 0 | 0 | tween | arms straight onto the cart top; torso tilt about 40 | the rigid body slides up and rotates forward; no limb redraws |
| C1 | lie down | 959 | 982 | 0 | 20 | 0 | 0 | tween | torso horizontal | arms and legs splay out as thin dark lines (spider-like) |
| C1 | talk-gesture | 1077 | 1084 | 0 | 5 | 0 | 0 | snap | elbow about 90 [uncertain] | arm raised beside the head on "dead." |
Holds: C1 f873-910 (face, drop and mouth change), f922-938, f983-1076 (lip-sync only); C2 f1035-1099 (face only, blink f1058-1059). No squash, stretch or smear on any character.
**4. Faces / lip-sync.** C1: f880 eyes shut, f881 smug half-lid, f886 wide O-eyes (raindrop), f898 O-eyes looking up, f907 eyes closed with mouth open, f909 half-lid, f936 eyes closed, f938 O-eyes, f979-980 eyes closed, f981 half-lid, f1082 wide O-eyes with gritted teeth, f1095 half-lid. C2: f1029 worried O-eyes, blink f1058-1059 (2 f), f1096 half-lid. **Lip-sync C1 f1024-1092 on the quoted line "One drop gets in there and we're all dead."** It starts exactly on the VO word "One" (34.1 s = f1024). The mouth patch changes on 28 of 57 frames between f1035 and f1092, so **about 2 f per mouth shape (on twos)**, with closed-mouth pauses f1051-1059 and f1070-1072. Shapes: closed, small o, open, wide open, toothy grin, teeth clenched. The narrator line is not lip-synced (f882-1020).
**5. Assets.** Rain: streaks plus ripple rings on the ground (decals), constant f867-1110. Single raindrop: falls from the top of the frame onto the forehead (y 880:551, 881:577, 882:599, 883:648, 884:706, 885:778; g about 6.3 H/s², R² 0.999; the snap push at f882-883 contaminates it [uncertain]); it hits at f886 and drips down the cheek f886-899. Coat: cloth flap f916-933, rises over the head (f918-920), arcs left and drapes over the cart by about f931-933, no bounce. Lanterns: static warm emitters with bloom.
**6. Style.** True 3D night set: wall walk with wooden pagoda gatehouse, crenellations, lanterns, a wooden cart with a 3D spoked wheel, and a grid-like wire-rack load. Grade f990: luma 0.24, p2 0.047, p98 0.84, sat 0.39. Palette #474767 (36 %), #1a1526 (29 %), #362d40 (21 %), #7e6c7e (9 %), #eadacd (3 %, faces). Blue-violet night with warm lantern accents (complementary). Face still the brightest thing. Rain haze; bloom on the lanterns.
**8. Sound-picture events.** f867 rain ambience in; f882 snap push; f886 drop hits; f916-931 coat whoosh; f931 coat lands; f939-958 climb creak; f1009-1034 fast orbit whoosh; f1024-1092 quoted line.
**9. Visual changes.** Camera starts or changes at 873, 882, 894, 902, 934, 955, 984, 1009, 1035 (9); pose changes at 911, 916, 939, 959, 1077 (5); face swaps 13 (C1 11, C2 2) plus the lip-sync run; props: drop f886, coat f916-933; 26 caption swaps. Longest run with only caption changes (and the threshold drift): f985-1008 (24 f, C1 lying, face held).
**VOCABULARY (S2).** C: night blue-violet against warm lanterns. DL: lantern bloom, rain haze, no vignette measured. CM: the snap push, orbit and push. MD: costume swap as a 1-frame redraw; tween body slides for climbing. CH: lip-sync only on the quoted line. IA: 3D cart, rain FX. AV: the drop hit on "pours.". EXTRA: a camera orbit carries a 7.5 s scene with only 4 body poses.

## S3 (f1100-1177; clean f1111-1170)
**0. Timing.** 60 clean frames (2.00 s). In: dissolve f1100-1110. Out: dissolve f1171-1177.
**1. Camera.** Slow drift push-in f1111-1137 (x1.027, about 0.10 %/f scale, linear). **1-frame jolt at f1138** (scale +6.0 %, tilt 0.98 % W in one frame) on "slam" (VO 37.8 s = f1135; the jolt is 3 f after the word). Return over f1139-1147 (x0.953, ease-out: 0.58, 0.26, 0.06). Then drift push f1148-1170 (x1.024). Hold frames 13 of 60 (speed at the threshold). The camera sits high on the wall walk; 3 layers: cart and commander, wall and ladders, painted dawn hills (strong haze).
**2. Characters.** C1, small (about 15 % W), asleep on the cart; the head reads with squiggle sleep lids.
**3. Actions.** C1 stand-up (rises from lying to half-sit) f1148-1152, tween, 4 f. Holds: C1 f1111-1147 (face only), f1153-1170.
**4. Faces.** f1111 asleep (squiggle lids), f1139 dot eye, f1140 wide O-eyes (woken by the slam), f1151 smug half-lid.
**5. Assets.** Siege ladders appear against the outer wall in the background: first at f1113-1114, more by f1124-1126, about 4-5 visible by f1146. Each appears between sheet frames (rigid rotate or pop) [uncertain: too small to time].
**6. Style.** Dawn: grade f1140 luma 0.40, p2 0.024, p98 0.98, sat 0.30. Palette #50424d (44 %), #efd9cf (20 %), #2b171f (17 %), #a07a72 (15 %), #2a1c7a (1 %). Peach-pink sun haze, low-contrast painted hills, red-lacquer posts as the accent. Night to dawn palette flip across the join (guide rule 15 confirmed).
**8. Sound-picture events.** f1100 ambience change; f1114 first ladder hits; f1138 jolt/impact; f1140 wake.
**9. Visual changes.** Camera events f1138, f1139, f1148 (3); pose f1148 (1); faces f1139, f1140, f1151 (3); ladder appearances 3+; 5 caption swaps. Longest quiet run: f1115-1137 (23 f).
**VOCABULARY (S3).** CM: the jolt as the impact. C: peach dawn. EXTRA: the impact is shown off-screen (ladders far away) and sold by the camera jolt and the wake reaction.

## S4 (f1171 onward; clean f1178-1203 in range)
**0. Timing.** In: dissolve f1171-1177. Out: after the range (a ghost is visible at about f1211-1212).
**1. Camera.** Push-in with a tilt up and a small pan f1178-1203: x1.351, pan 5.1 % W, tilt -6.1 % W, linear (0.68, 0.83, 0.63 % W/f), centred on the general under the parasol. Layers: FG grass (fast, soft), the soldier rows, the general and a dust cloud, painted hills and sky (4). At f1190 the flow is BG 0.19 and FG -0.76 % W/f (a push spreads the frame). Low camera at grass level; wide lens.
**2. Characters.** C3 samurai general (new) and C4 yellow spearmen (new): see the sheets.
**3. Actions.** No limb cycle is visible: the soldiers hold their poses and the "charge" is carried by the camera push and the dust [uncertain]. Hold: C3 f1178-1203 (mouth fixed open).
**4. Faces.** C3 shouting with an open mouth throughout; the soldiers have angry brows; no swaps seen.
**5. Assets.** A parasol on a pole over the general rides with him (no motion of its own visible); a dust cloud band behind the army; spears and yellow banners.
**6. Style.** Day field: grade f1195 luma 0.46, p2 0.051, p98 0.95, sat 0.43. Palette #1c2e16 (27 %), #585d3a (24 %), #d3c9db (20 %), #8489be (18 %), #e0bd70 (9 %). Real 3D grass, painted cloud sky, toon-banded green hills, warm golden dust light.
**8. Sound-picture events.** f1171 onward: charge roar, war drums, general's shout.

## Captions (all in range; caption-band detector and sheets agree)
Hard swap on one frame, no pop. Every caption is 1 or 2 words. The caption floats over the dissolves at full opacity.
| on | off | text | dwell f | VO word frame | offset (on - VO) |
|---|---|---|---|---|---|
| (794) 803 | 813 | so hard | 20 (from 794) | 799 | -5 |
| 814 | 826 | the whole | 13 | 817 | -3 |
| 827 | 839 | fort | 13 | 829 | -2 |
| 840 | 848 | hears | 9 | 841 | -1 |
| 849 | 854 | it. | 6 | 850 | -1 |
| 855 | 862 | That | 8 | 859 | -4 |
| 863 | 873 | night, | 11 | 865 | -2 |
| 874 | 881 | it | 8 | 877 | -3 |
| 882 | 900 | pours. | 19 | 883 | -1 |
| 901 | 909 | So he | 9 | 904 | -3 |
| 910 | 918 | throws | 9 | 910 | +0 |
| 919 | 922 | his | 4 | 919 | +0 |
| 923 | 931 | coat | 9 | 925 | -2 |
| 932 | 938 | over | 7 | 934 | -2 |
| 939 | 952 | the cart | 14 | 940 | -1 |
| 953 | 957 | and | 5 | 955 | -2 |
| 958 | 972 | lies on | 15 | 961 | -3 |
| 973 | 980 | top | 8 | 973 | +0 |
| 981 | 986 | of it | 6 | 982 | -1 |
| 987 | 993 | like a | 7 | 988 | -1 |
| 994 | 1004 | human | 11 | 994 | +0 |
| 1005 | 1020 | umbrella. | 16 | 1006 | -1 |
| 1021 | 1028 | One | 8 | 1024 | -3 |
| 1029 | 1035 | drop | 7 | 1030 | -1 |
| 1036 | 1044 | gets | 9 | 1039 | -3 |
| 1045 | 1056 | in there | 12 | 1045 | +0 |
| 1057 | 1062 | and | 6 | 1060 | -3 |
| 1063 | 1069 | we're | 7 | 1063 | +0 |
| 1070 | 1079 | all | 10 | 1072 | -2 |
| 1080 | 1092 | dead. | 13 | 1081 | -1 |
| 1093 | 1096 | The | 4 | 1096 | -3 |
| 1097 | 1103 | next | 7 | 1099 | -2 |
| 1104 | 1116 | morning, | 13 | 1105 | -1 |
| 1117 | 1130 | ladders | 14 | 1120 | -3 |
| 1131 | 1144 | slam | 14 | 1135 | -4 |
| 1145 | 1152 | against | 8 | 1144 | +1 |
| 1153 | 1166 | the walls | 14 | 1153 | +0 |
| 1167 | 1173 | and the | 7 | 1168 | -1 |
| 1174 | 1184 | army | 11 | 1177 | -3 |
| 1185 | 1204 | charges. | 20 | 1186 | -1 |
Offset range -4 to +1 f; median -1.5 f (about 1 to 3 f before the word, matching guide d). Mean dwell 10.0 f. The last caption, "charges.", runs f1185-1204 (20 f).

## Character design sheets
**C1 commander** (first seen before the range; measured at f933 full res, crop x250-850 y400-1500, and at f880, f895, f1060). Round head with a hair cap of brown curls and a cream headband. H = 230 px at f933, 372 px at f880. Head aspect (headband top to chin) 0.92 at f895 and 0.79 at f933 [uncertain: the hair cap hides the top]. Fill #f9e0cc. Outline #140d1d to #1e1d25, **8 px at f1060 (H about 300, 2.7 % H)** (scan row y760, x560-567). The chin line reads about 16 px at f880 but merges with the collar [uncertain]. Eyes: O-ring with a dot pupil when surprised (23 % H tall, centres 28 % H apart, eye centre about 55 % of head height above the chin, f895); a short dark bar for half-lid; no highlight. Brows: short thick arcs. No nose, no ears (hair covers the sides), no neck (the head overlaps the torso). Mouth shapes seen: small o, open D with a pink tongue, toothy grin, gritted teeth, closed line. Torso (undershirt): bean, 1.06 H tall, 0.58 H wide, round bottom. Red coat: long quilted robe to mid-shin, with a printed diamond quilt texture #ab3950 / #910d34, a dark sash, a belt with a gold buckle, pouch and hammer. Arms: one dark line each, jointed (straight upper and lower), about 12 px (5 % H); mitten hands are dark balls of about 10 % H (f913). No fingers. Legs: two dark lines of 11-12 px (5 % H), 0.91 H long; feet are small stubs. Total height 2.85 H. Shading: flat colour, takes the scene tint (blue at night, peach at dawn), contact shadow on the cart. Costume cue: headband plus quilted red coat.
**C2 green guard** (first seen before the range; f1060). Grey brimmed kettle hat with rivets, round glasses-like O-eyes, brown hair under the brim, green vertical-striped coat with a chain trim, and a lantern held low. H about 360 px. Outline is not separable from the hair at f1060 [uncertain]. Same build language as C1.
**C3 samurai general** (new, f1172; measured at f1195, crop x250-1080 y200-1700 at 0.5 scale). H = 140 px (13 % W). Kabuto helmet with gold horns. A bell-shaped lamellar armour body, 1.5 H tall and 1.76 H wide at the hem, #2b2b30 with a red band. Arms and legs hidden. The parasol is 2.9 H in diameter, ochre #e0bd70-like with red tassels.
**C4 yellow spearman** (new, f1172; f1195). H = 140 px. Grey iron cap helmet, angry brows, yellow tabard (about #e0bd70) with a black emblem, 1.47 H tall and 1.0 H wide, legs partly hidden in the grass. A spear is held; the hands are hidden [uncertain].

## Counts summary (f803-1203)
Shots 4 (2 complete). Joins 3 (all dissolves, 7-11 f). Camera moves 16. Characters 4 (2 new). Actions 9. Holds 8. Face swaps 25 logged (plus lip-sync 1 run). Assets 8. Caption events 40. Sound-picture events 13. Still frames by camA: 26 of 374 clean frames (7 %); the longest still run is 5 f.

## NEW vs master guide
1. **Snap push inside an eased push**: S2 f882-883, scale x1.145 in 2 f, placed on the word "pours." (VO f883) inside an 18 f ease-out push. The guide has "crash push 9 f"; this is a 2 f crash.
2. **1-frame camera jolt confirmed at f1138** (the guide's m.5 mentions it): scale +6 % in 1 f, then a 9 f ease-out return (f1139-1147). It lands 3 f after the VO word "slam" (f1135) and 7 f after the caption.
3. **Lip-sync on twos**: about 2.0 f per mouth shape (f1035-1092), starting on the exact VO frame of the quoted line. The guide says every 2-4 f; this run sits at the fast end.
4. **The costume change is a 1-frame swap** (f916): the red coat is replaced by an undershirt drawing while a separate cloth prop flies off. No in-between.
5. **Orbit with the subject as pivot** (f1009-1034, 45.8 % W; layers: railing 3.0, cart 1.4, sky 0.0 % W/f). The guide lists orbit but gives no numbers; here it is the move that changes the composition mid-shot instead of a cut. (The guard enters by camera, not by walking.)
6. **Body moves are rigid tween slides** (climb f939-958, lie down f959-982, sit up f1148-1152), not pose snaps. The guide m.3 says Rick holds and snaps: here 3 of 9 actions are 4-20 f tweens of an undrawn body card.
7. **A 7.5 s shot (S2, 224 clean frames)** is held together by 9 camera moves and the lip-sync. That is longer than the guide's "shots 1.5-8.5 s" typical, but inside it.
8. Auto join list: the day-to-night match dissolve at f867 was missed; the auto start frames for 1104 and 1169 are 4 f and 2 f off.
9. The outgoing push in S1 is still at 1.2 % W/f when the dissolve starts (confirms guide b, rule 1, with numbers).
10. Night grade at f990 (luma 0.24, p2 0.047) is within the guide's m.4 dark-scene band; the face highlights are kept.

## CLONE SPEC (codable, from this range)
1. dissolve_len = 7 to 11 f (f867 9, f1100 11, f1171 7)
2. outgoing_push_speed_at_join = 1.2 to 1.4 % W/f (f866-871)
3. snap_push = x1.145 over 2 f inside an 18 f ease-out push of x1.447 (f873-893)
4. impact_jolt = +6 % scale and +1 % W tilt in 1 f, return over 9 f ease-out (f1138-1147)
5. orbit_move = 26 f, 46 % W, ease-in-out, peak 4.0 % W/f, subject held right of centre (f1009-1034)
6. pull_out_reveal = x0.61 to x0.68 over 32 to 35 f, ease-out or linear (f803-837, f902-933)
7. drift_between_moves = 0.04 to 0.15 % W/f (scale +0.1 %/f); at most 5 still frames in a row
8. lipsync_rate = 2.0 f per mouth shape, start on the VO frame of the quoted word (f1024)
9. caption_offset = -4 to +1 f (median -1.5 f); dwell 4 to 20 f (mean 10.0); 1 or 2 words
10. head_H_MCU = 34 % W (f880), CU = 49 % W (f895), wide = 13 % W (f1195)
11. outline = 8 px at H 300 (2.7 % H) (f1060)
12. limbs = one dark line, 11 to 12 px (5 % H), jointed; mitten hand 10 % H (f913, f933)
13. body = torso 1.06 H tall, 0.58 H wide (bean); legs 0.91 H; total 2.85 H (f933)
14. eye_O = 23 % H tall, spacing 28 % H, dot pupil (f895)
15. costume_change = 1-frame swap plus a flying cloth prop that takes 17 f to drape over its target (f916-933)
16. body_slide_tween = 4 to 20 f rigid slide/rotate for climb, lie and sit (f939-958, f959-982, f1148-1152)
17. night_grade = luma 0.24, p2 0.047, p98 0.84; dawn luma 0.40, p98 0.98; day field luma 0.46, sat 0.43

## Open [uncertain] items
- Helmet and raindrop gravity fits are contaminated by camera moves.
- Head aspect (the hair cap hides the top).
- C2 outline (merges with hair).
- Ladder timing (too small to time).
- Army leg cycle (none visible).
- Elbow angle at f1077-1084.
- C1 knee angle at f807-812.
- Lantern and parasol micro-motion.
- camA inliers fall to 67-200 in rain f873-930 and in the orbit, so the move sizes there are approximate (within the rule: confirmed by eye, sizes ±).
