# Frame log: 03_7xS87iActkU "Why Perfect Railroads Don't Work" (30,365,777 views), frames 783-1173

- Video: 1080x1920, 30 fps, 1955 f. Range f783-1173 = 391 frames, t 26.07-39.07 s (t = (n-1)/30).
- **All 391 frames viewed.** Every frame was seen on the every-frame contact sheets, and fast motion was checked on single-frame strips (list below).
- Sheets opened, in order (19). Context: sheet_f0745-0768, sheet_f0769-0792, sheet_f0793-0816, sheet_f0817-0840, sheet_f0841-0864, sheet_f0865-0888, sheet_f0889-0912, sheet_f0913-0936, sheet_f0937-0960, sheet_f0961-0984, sheet_f0985-1008, sheet_f1009-1032, sheet_f1033-1056, sheet_f1057-1080, sheet_f1081-1104, sheet_f1105-1128, sheet_f1129-1152, sheet_f1153-1176, sheet_f1177-1200 (context after).
- Single frames and strips opened (scratch is in /root/work/zoom/03/):
  - s781 (f781-788), s789 (f789-796), s849 (f849-863 every 2nd frame), s931 (f931-945 every 2nd frame), s1078 (f1078-1092 every 2nd frame), s1113 (f1113-1120).
  - rea-video tiles f1147-1158 (/root/work/zoom/03_7xS87iActkU_tiles_1147_1/2.jpg).
  - Face and action strips at single-frame steps: a826 (f826-857), b872 (f872-903), b904 (f904-935), d1003 (f1003-1034), e1015 (f1015-1046), h1047 (f1047-1078).
  - Full-res crops: f815, f905, f1009, f1057, f1125. Gridded crops: f1018, f1063, f1125.
- Tools: python cv2/PIL.
  - cam.py: Shi-Tomasi + LK + RANSAC similarity per frame pair on the 540x960 frames, caption band masked. This is my own track (camB_775_1180.csv) because **/root/work/03_7xS87iActkU/camA.csv does not exist**.
  - blend.py: least-squares dissolve weight. It is contaminated by camera motion, so the visual read decides the boundaries.
  - head.py / ring.py / prof.py: head fill and outline profiles.
  - Farneback band flow for parallax. HSV ramp tracker for the rail FX. Patch Laplacian/Canny and k-means palette.
- /root/work/out/03_7xS87iActkU/VIDEO.md does not exist, so there is no shot-boundary comparison.
- Only one measuring tool was used for every number, so per the owner's standard nothing here is verified to 99 %. Values are single measurements.

## Shot table
| shot | first f (first blend in) | last f (last blend out) | dur f / s | in | out | complete in range |
|---|---|---|---|---|---|---|
| S1 crane/track-building platform (C1 with hammer) | ≤751 [outside range; cut at f750/751 seen on context sheet, not verified] | 791 | ≥41 f | n/a | J1 dissolve 785-791 | no (starts before range) |
| S2 Vandergold palace car: exterior push-in, through the window, to C1 sipping tea | 785 | 860 | 76 f / 2.53 s | J1 | J2 dissolve 852-860 | yes |
| S3 Red Canyon Short Line on trestle: push-in to C2 at the window, coffee spill, jolts | 852 | 942 | 91 f / 3.03 s | J2 | J3 match dissolve 934-942 | yes |
| S4 station concourse: C3 reads paper, tosses it, walks off; long pan to C5 "ALL ABOARD!" + tumbleweed | 934 | 1088 | 155 f / 5.17 s | J3 | J4 dissolve 1080-1088 | yes |
| S5 desert track: thermometer/calendar "MAY 1880", pull-out to C7, crane down onto the rail joint, rails glow | 1080 | ≥1200 (continues past range) | ≥121 f | J4 | n/a | no |

Joins in range (4). The first and last blended frames are visual reads (±1 f); blendfit weights were corrupted by camera motion.
| join | first blend f | len f | type | bridge | auto candidate |
|---|---|---|---|---|---|
| J1 | 785 | 7 (785-791) | dissolve, with a FG lamp post sweeping across the frame f789-792 (FG-wipe flavour) | same character: C1 at x≈33 %W outdoors → C1 in the window at x≈50 %W. Not the same spot | auto 784/4: confirmed. Start +1 f, length corrected 4→7 (f789 still shows the crane ghost; f792 clean) |
| J2 | 852 | 9 (852-860) | dissolve | loose: C1's head in the red window (x 50 %, y 40 %) → row of passenger heads in the car windows (x 50 %, y 42 %); red seat → red car | auto 847/10: confirmed, start corrected +5 f (f851 clean; w=0.06 at 852) |
| J3 | 934 | 9 (934-942) | match dissolve | bowler-hat head → bowler-hat head (C2 → C3), Δx ≈ 2 %W, Δy ≈ 12 %H (head centres f933 vs f943) | auto 935/8: confirmed (−1 f, +1 f) |
| J4 | 1080 | 9 (1080-1088) [±1] | dissolve | loose: "ALL ABOARD!" sign card (x 50 %, y 33 %) → calendar card (x 75 %, y 35 %) | auto 1080/4: confirmed start, length corrected 4→9 |

No join was missed. The window push-through f806-809 (S2) and the crane-down f1138-1157 (S5) are in-shot moves, not joins. The tiles at f1147-1158 show continuous motion.

---
## S1 (in range f783-791 only)
0. TIMING: shot runs into range; out = J1 dissolve 785-791.
1. CAMERA: f783-788 drift. Content moves right 0.22 %W/f with a pull-out (scale 0.998 → 0.9998/f, ending). Steps 0.24/0.24/0.23 %W/f, so linear.
   - Total 1.3 %W, scale 0.997.
   - The crane tower and platform stay framed. No hold frames in range (9 moving).
   - Parallax: n/a (move < 8 f in range).
2. CHARACTER: C1 (first seen f753, before range).
   - Wide size: H = 104 px (9.6 %W) at f783, measured as the fill bbox width. Outline 6-7 px (scan at row y900).
   - Black frock coat with gold buttons, black top hat with gold band.
   - Full sheet under S2.
3. ACTIONS: C1 holds the hammer raised overhead f781-791 (hold 11 f, into the dissolve). Grin face. Two tiny bystanders at the far end are still.
4. FACE: C1 smug grin through 791.
5. ASSETS: a few orange sparks/embers left from the hammer strike f783-788, falling, flat 2D streaks (particle burst tail).
6. GRAPHIC: bridge deck set.
   - Planks: true 3D with painted wood grain.
   - Canyon backdrop: painted card.
   - Palette #835051 / #6a93dc / #4d313b / #5c77b1 / #b78e87. Luma 0.42, p2 0.14, p98 0.66, sat 0.45.
   - Iron cable stays carry dark lines. Bunting flags.
7. CAPTIONS: "Their" on 780 (word 25.92 s = f778.6, +1.4 f late), off 784. "trains" on 785.
8. SOUND: f789-792 FG pole whoosh through the dissolve [picture only].
9. CHANGES: camera drift continuous; dissolve start 785; FG pole 789.

## S2 f785-860 — palace car, push through the window
0. TIMING: 785-860, 76 f / 2.53 s. In J1 (7 f), out J2 (9 f).
1. CAMERA:
   - Push-in 789-848, ease-out. Peak speed at f794 (p = 0.04). Speed steps 3.63 → 0.92 → 0.12.
   - Scale per frame: 1.07-1.08 (f789-800, partly the FG pole), 1.044 (f801-805), 1.035 (f809), 1.02 (f819), 1.005 (f828), 1.003 (f840), 1.001 (f852).
   - Total scale ≈ 3-4.3x [uncertain: 4.28 from the product of per-frame scales; FG pole frames inflate it]. Head width f793 ≈ 24 px → f826 ≈ 178 px (at 1080) is an independent ≈ 7x, which includes the push-through.
   - Push-through: the camera passes through the window frame. The frame edges leave the picture at f806-809, then interior only. This is an in-shot transition, not a join.
   - Small tilt: content moves down 2.4 %W in total.
   - Locked: C1 held at frame centre x 50 %, head y ≈ 40-45 %H for the whole shot. He is the push target and stays centred.
   - Holds: f849-856 still (7 f below 0.10). 69 moving / 7 still.
   - Parallax: n/a (push, not a pan).
   - Lens: ≈ 28-35 mm feel, eye level to the window.
   - DOF: exterior car body sharp. Interior FG floor (dark blue carpet) defocused at the bottom of the frame, blur ≈ 6-10 px@540 on the lamps' bokeh discs f817-850.
2. CHARACTER C1, top-hat tycoon, interior costume (measured f815, crop x300-800 y300-1400):
   - Head: round, fill #fdf9f6. H = 178 px (16.5 %W). Head fill height visible below the hat ≈ 168 px, aspect ≈ 0.94 [uncertain: the hat hides the crown].
   - Outline: dark plum #462631, 3-4 px on the lit left edge and 8-11 px on the right (shaded) side. Rows y780/814; ≈ 2-6 % H [uncertain].
   - Hat: black top hat with gold band, 3D-shaded (specular gradient) with a toon outline. Hat height ≈ 0.65 H.
   - Eyes: ^^ arcs, each ≈ 12 % H wide, spacing ≈ 32 % H, at ≈ 55 % of head height above the chin. Brows: none in ^^. Nose: none. Mouth: small smile arc.
   - Ears: none. Neck: none (head sits on the torso).
   - Torso: purple bean, #6a4a8a range, with 3 dark buttons and pocket slits. Torso h ≈ 1.0 H, w ≈ 0.75 H. Shading: flat with a soft lower gradient [uncertain].
   - Arms: thin dark line arms (sleeve = same purple near the shoulder). Class curved noodle. Thickness ≈ 9 px (5 % H).
   - Hands: dark round mitten ≈ 10 % H, no fingers. The hand holds the cup and saucer.
   - Legs: two long thin dark lines, crossed, straight, no knee in any frame of the shot (rigid card). Length ≈ 1.5 H from the hem to the floor. Thickness ≈ 8 px. Feet ≈ 0.10 H dark ovals.
   - Total height ≈ 3.3 H [uncertain, seated].
   - Sits as a flat card facing camera on a true-3D red throne chair. Takes the warm interior tint. No visible cast shadow (seated).
   - Costume cue: top hat + teacup (rich man).
3. ACTIONS:
   - C1 hold f792-833 (42 f): body unchanged, face ^^ constant, only camera.
   - C1 lift (sip) 834-838: anticipation 0, travel 834-837 (4 f), overshoot 0, settle 1 (838). Forearm and hand rise with cup and saucer; upper arm and torso rigid. Elbow at the extreme ≈ 55° [estimated on the f838 crop]. Motion tween [uncertain: may be 2 redrawn arm drawings]. No squash/stretch, no smear.
   - C1 hold f838-853 (16 f, into the dissolve): face swaps at 840 and 850.
4. FACE (C1): ^^ happy smile 792-839; 840 content closed flat eyes (sipping); 850 half-lid smug side glance (on "without a sound"). No blink, no lip-sync.
5. ASSETS:
   - FG lamp post sweeps right→left through the frame f789-792 (camera-driven, rigid translate, motion blur).
   - Interior pendant lamps: static glow with bloom.
   - The train itself is static relative to the camera (no wheel motion visible) [uncertain].
6. GRAPHIC:
   - Car exterior: navy body #141a41 with gold "VANDERGOLD PA…" serif lettering, embossed, gold pinstripe, orange trim, winged crest. True 3D with gloss.
   - Interior: orange plank ceiling with beams, red velvet seats, pendant globe lamps with bloom, side tables. Windows show the painted canyon.
   - Palette #141a41 (34 %) / #4b1d24 / #910e1d / #bd3c28 / #e1e0e2. Luma 0.22, p2 0.09, p98 0.98, sat 0.74 (dark, saturated, warm interior + blue floor).
   - Set lines: thin dark lines on trim edges (≈ 2 px). Lamps bloom. Vignette: dark FG floor.
   - Laplacian/Canny on the grid patches at f826: 7/1.0, 3/0, 4/0, 802/2.4, 2836/7.8, 1832/3.5, 977/7.1, 135/4.4, 3/0 (smooth floor and ceiling, detailed mid).
7. CAPTIONS:
   - trains 785-795 (word f790.6, −5.6 f), glide 796-808 (−6.6), across 809-818 (−3.2), the 819-820 (−0.4; dwell 2 f), canyon 821-831 (−5.6), "without a sound" 832-857 (3 words, −4.2; dwell 26 f).
   - All hard swaps, no pop.
8. SOUND [picture only]: 792 interior ambience change; 834-838 cup lift / sip, porcelain clink; lamps hum [uncertain].
9. CHANGES: camera start 789 (push); push-through 806-809; pose 834; face 840, 850; captions ×6; dissolve 852. Longest run with only the caption changing: f792-833 (42 f; the camera moves, so strictly the camera changes too).

## S3 f852-942 — trestle exterior → push to C2 at the window; coffee spill; jolts
0. TIMING: 852-942, 91 f / 3.03 s. In J2 (9 f), out J3 (9 f, match dissolve).
1. CAMERA:
   - f852-862: pan inside the dissolve. Content moves right ≈ 1.9 %W/f with scale 1.03/f [uncertain: blend-contaminated].
   - f863-878: **push-in with a lateral track**. Content moves left 21.8 %W in total. Scale ≈ 4.6-6.3x [uncertain; head width ≈ 25 px@540 → 115 px@540 visually = 4.6x]. Ease-in-out: peak f871, p = 0.53. Speed steps 4.5 / 7.6 / 4.8 %W/f.
   - f879-897: **shake 1 (train jolts)**. Alternating translation ±1.5-5 %W/f and roll ±0.5-1.7°/f, single-frame kicks at 879-880, 883-884, 887, 890, 892, then decays 893-897.
   - f898-912: calm, near hold (6 still frames: 902, 905-909).
   - f913-931: **shake 2**. Kicks at 913-914, 916-918, 920-922, 924, 926 (roll up to 2.5° at f921), decaying 927-931.
   - Locked: C2's window stays centred, x ≈ 50 %, head y ≈ 55-62 %H.
   - Shake amplitude: 3-5 %W peak per frame, 1-2.5° roll, a kick every 2-4 f, bursts of 19 f. **NEW** (see list).
   - Holds: 16 still / 75 moving.
   - Parallax: f863-878 trestle FG beams vs car: n/a (move is a push).
   - Lens ≈ 35-50 mm feel at the end. Camera at window height. DOF: none noticeable. Haze: none.
2. CHARACTER C2, bowler-hat passenger (first seen f857 in a car window, small). Measured f905, crop x150-950 y300-1300:
   - Head: round, fill #fffbff. H ≈ 445-450 px (≈ 41 %W, close-up) by eye on the crop (the profile run was broken by the face features). Aspect: n/a (crown under the hat, chin under the caption).
   - Hair: black flat-colour shape on the right side of the head with a torn/zig-zag edge and white highlight specks (shaded hair patch).
   - Hat: dark grey bowler #3a3a40 range, 3D-shaded with a specular highlight and a toon outline ≈ 8-12 px.
   - Eyes: circles with a dark ring and dot pupil (worried "O-eyes" version). Each ≈ 13 % H, spacing ≈ 22 % H, at ≈ 55 % of head height.
   - Brows: dark arcs ≈ 3 % H thick. Nose: none.
   - Mouth: black handlebar-moustache wave plus a small brown chin tuft (the coffee stain stays from f894).
   - Sweat drop: pale blue teardrop with outline, at the upper left of the head from f874.
   - Body: only the yellow coat collar, #c9a227 range. Arms hidden (class hidden).
   - Outline: dark #372b2f, ≈ 10-14 px [uncertain, hair/hat contamination].
   - Shading: flat head; the hat and hair carry highlights.
   - Sits behind the window as a flat card in a 3D wooden car. Takes scene tint (pink on the white at the left edge). No shadow.
   - Costume cue: bowler + moustache.
3. ACTIONS:
   - C2 body hold f861-942 (82 f): only face, sweat drop, coffee and camera change.
   - No body action [the f913-926 head tilt is camera roll: the whole window rotates with it].
4. FACE (C2):
   - 861 annoyed frown (angled brows, flat lids, small mouth); 874 sweat drop on.
   - **878 O-eyes + wavy mouth for 1 frame**, then 879 back to frown (1-frame startle flash on the jolt).
   - 884 O-eyes worried; 889 small "o" mouth as the coffee hits; 892 coffee lands as a moustache shape (wavy brown).
   - 901-902 eyes closed (flat lines), 903 half-open → blink 3 f.
   - 904 O-eyes worried; 916 squint (one eye smaller); 917-918 eyes closed wince (2 f); 919 squint; 920 O-eyes worried to 942.
   - Count: 9 swaps + 2 blinks in 82 f.
   - Lip-sync: none.
5. ASSETS:
   - Train on trestle (S3 opening f852-878): the "RED CANYON SHORT LINE" coach rides. The camera tracks it, so the car is near-locked while the trestle slides (drive/ride).
   - Coffee splash f884-896:
     - Liquid rises out of the blue enamel mug at the lower left as a brown flat-colour blob column (f884-887).
     - Arcs onto the face (888-891) and forms a moustache (892-894).
     - Drips and a stain remain from 894.
     - Flat 2D FX, on ones (new drawing every frame 884-894). No blur.
     - Stream/flow, 11 f.
   - Mug: jumps with the jolts (rigid translate following the shake) [uncertain whether independent of the camera].
6. GRAPHIC:
   - Coach: red-brown plank siding with dark gaps, green letter board with cream serif "RED CANYON SHORT LINE" outlined in red. Arched windows with dark frames. Trestle: true-3D timber beams.
   - Canyon below: painted orange/magenta striped strata. Sky: painted card with clouds.
   - Palette at f905: #642420 (46 %) / #391f24 / #644249 / #f7f1f2 / #787fa1. Luma 0.24, p2 0.10, p98 0.98, sat 0.58.
   - Set lines: plank gaps 2-3 px dark brown.
   - FX: flat 2D coffee.
7. CAPTIONS:
   - while 858-864 (word f862.6, −4.6), "his go" 865-880 (−4.8), clickety 881-893 (transcript "clicketity", f884.2, −3.2; the caption spells it "clickety"), clack 894-902 (−4.6), over 903-909 (−5.2), "every gap." 910-934 (−5.4).
   - Hard swaps.
8. SOUND [picture only]: 857 train rumble on the trestle; jolts/clacks at 879, 883, 887, 890, 892, 913, 917, 921, 924, 926; coffee slosh 884-887; splash on face 889; drip 894.
9. CHANGES: camera start 863; shake bursts 879-897 and 913-931; faces ×9; blinks ×2; FX 884-896; captions ×6; dissolve 934.

## S4 f934-1088 — station concourse, one long take
0. TIMING: 934-1088, 155 f / 5.17 s. In J3 (match dissolve, 9 f), out J4 (9 f).
1. CAMERA:
   - f936-954: slow drift. Content moves right 1.9 %W, scale 1.010. Speed 0.07-0.16, with 8 still frames.
   - f955-982: **orbit/arc around C3**. Content moves right 20.8 %W, ease-in-out (peak f971, p = 0.59; steps 0.22 / 1.19 / 0.20 %W/f).
     - Evidence of an orbit: the FG floor near C3 is almost still (median flow 0.0-0.6 px/f@540 at f966-974) while the BG building moves 4.9-6.4 px/f.
     - C3 is held at x ≈ 50 %.
   - f983-994: push-in, scale 1.051 in total (≈ 1.004/f), linear (cv 0.08).
   - f995-1075: **long left pan/truck with orbit (follow-and-reveal)**.
     - Content moves right 231.5 %W in total, ty +6.6 %W, scale 0.71 (slight pull-out f1018-1022).
     - Ease-out: accelerates from 0.3 to 11.5 %W/f in f995-1015 (≈ 20 f ramp), peak f1014-1015 (p = 0.24), then decays over 60 f: 7.5 (1019), 3.0 (1027), 1.6 (1040), 1.9 (1048), 0.9 (1062), 0.3 (1069), 0.05 (1075).
     - Not a simple object-follow: C3 walks right and leaves the frame at the right edge ≈ f1041. The pan then reveals the crowd and C5, who enters from the left at f1050 and is held at x ≈ 25-35 %W from f1057.
   - f1075-1088: near hold (speed < 0.17) into the dissolve.
   - Holds: 16 still / 139 moving.
   - Parallax in the f995-1075 move:
     - 3 layers: BG building/arcade roof, MG floor + crowd, FG floor planks.
     - Band flow at f1040/1045/1048: BG 8.1/9.4/9.7 px/f; FG floor 23.7/26.2/28.7 px/f (diagonal).
     - FG:BG ≈ 2.9 / 2.8 / 3.0, median **2.9**.
   - Lens ≈ 24-28 mm feel (strong floor-plank convergence). Camera height ≈ chest of the characters.
   - Haze: strong atmospheric haze toward the back wall from f1027 (backlit dusty air, sun shafts through the glass roof).
   - DOF: background slightly soft at f1040+ (grid of the glass roof soft) [uncertain].
2. CHARACTERS:
   - **C3 newsreader** (first f935). Measured f1009 (close) and f1018 (full body, gridded crop x500-1080 y600-1920):
     - Head: round, fill #fcf8f5. H = 425 px at f1009 (39 %W, close-up); H ≈ 315 px at f1018. Aspect ≈ 0.95 [uncertain, hat].
     - Outline: #3d2a26, clean left edge 5 px at f1018 (1.6 % H) and ≈ 9-10 px at f1009 (2.2 % H); hair side reads 20-30 px (hair contamination).
     - Hair: brown flat shape with a side part. Hat: light-grey bowler, 3D-shaded with a specular highlight and toon outline.
     - Eyes: black ovals ≈ 9 % H high, spacing ≈ 27 % H, at ≈ 50 % head height. Brows: thick dark bars, angled when angry. Mouth: small dash. Nose: none. Neck: none.
     - Torso: brown suit bean, #6b5442 range, widest in the middle, lapels + dark tie. h ≈ 0.87 H, w ≈ 0.71 H.
     - Arms: thin dark lines, ≈ 11 px (3.5 % H), 2-segment with an elbow ≈ 150° when holding the paper (jointed 2-segment) [uncertain].
     - Hands: dark round mitts ≈ 9 % H, no fingers.
     - Legs: thin dark lines ≈ 10 px with a knee bend while walking (jointed 2-segment). Length ≈ 1.19 H. Feet: small dark ovals ≈ 14 % H.
     - Total ≈ 3.0 H.
     - Shading: flat suit with a soft darker lower half. Casts a **soft card shadow on the floor** (dark parallelogram, visible f937-1000 lower right).
     - Takes the pink-red light on the newspaper (the paper turns pink in the station light f1013+).
   - **C4 boater-hat bystander** (f940-1000, BG right):
     - Wide size: H ≈ 75 px (7 %W). Straw boater, black suit with blue tie. Half-lid neutral face. Stands still (hold 940-1003). Same construction.
   - **C5 conductor** (first f1049; gridded f1063):
     - Head: H ≈ 215 px (20 %W, MS); fill #fbf7f4 at f1057 (fill bbox 240 px at f1057). Aspect ≈ 0.95 [hat].
     - Outline: 7-8 px on the clean right edge (3.3 % H).
     - Hat: black bowler. Mouth: big toothy grin (white teeth, black mouth).
     - Torso: yellow vest #c9a227 range, dotted texture, gold buttons + watch chain, white shirt collar + black bow tie. h ≈ 0.91 H, w ≈ 0.95 H (heavy).
     - Legs: two long straight dark lines, no knee in the shot (rigid card). ≈ 10 px (4.7 % H), length ≈ 1.30 H. Feet: dark ovals ≈ 18 % H.
     - Arm: raised arm holding the sign pole, curved noodle. Hand ≈ 12 % H.
     - Total ≈ 3.2 H.
     - Sign: "ALL ABOARD!" in red slab-serif caps on a cream card with nails, "RED CANYON SHORT LINE" small caps, on a wooden pole.
     - Casts a floor shadow.
   - **C6 crowd extras** (f1041-1088): woman with a white bonnet (green dress with a purple sash, yellow handbag), a purple-dress woman, a red-coat man, straw boaters.
     - Heads ≈ 50-90 px. Same flat construction. Small idle/face changes (e.g. green-dress woman squints at f1069).
   - **C8 walker** (f1064-1088): small cap, brown coat, newspaper at the hip, walks left to right in front of the crowd. Possibly a second instance of C3 [uncertain].
3. ACTIONS:
   - C3 hold (reading) f938-1004: 67 f, body unchanged; blink 988-990 only.
   - C3 other (lower newspaper) 1005-1009: anticipation 0, travel 5, overshoot 0, settle 0, tween. The paper card slides down and tilts ≈ 15°; forearms move, torso rigid.
   - C3 turn 1014-1016 (body turns to 3/4 right): 3 f snap.
   - C3 walk 1016-1041 (exits right):
     - Legs redrawn on ones (redraw); contacts ≈ 1017, 1021, 1025, 1029, 1033, 1036, 1040 → cadence ≈ 3.8 f/step [uncertain ±1].
     - Poses per step ≈ 4 [uncertain]. Lean ≈ 5° forward.
     - Stride: not measurable (camera orbit) [uncertain].
     - Body translates smoothly. The arms stay with the paper.
   - C3 throw (toss paper over the shoulder) 1020-1027: anticipation 0, travel 1020-1025 (6 f, paper raised from the hip to above and behind the head), release ≈ 1026-1027, tween.
   - C5 wave (pumps the sign) 1050-1068: the sign card rocks ±5-8° each 2-3 f [uncertain loop ≈ 5 f], tween.
   - C5 drop (lowers the sign) 1069-1080: the sign moves down-right toward his head, tween, together with the face swap to deadpan at 1069.
   - C5 legs: hold 1050-1088.
   - C8 walk 1064-1088: cadence [uncertain], redraw.
4. FACE:
   - C3: 938 neutral dot eyes (reading); 988-990 blink (closed 988-989, half 990); 1006 neutral + sweat drop (paper lowered); 1010 O-eyes alarm; 1015 angry brows; 1020 eyes-closed scowl ("hmph"); 1027+ back of head (walking away).
   - C5: 1050 ^^ toothy grin; **1069 deadpan flat** (as the tumbleweed passes, on "trains.").
   - C4 neutral throughout.
5. ASSETS:
   - Newspaper "The Red Mesa Herald / THE CLICKETY CLACK LINE!" with a hand-drawn locomotive engraving:
     - Raised 1020-1025; airborne and hanging/drifting 1026-1033 (slow left drift, near-constant height).
     - Then tumbles: rotation ≈ −8 to −12°/f f1034-1038.
     - Flutters down; lands flat on the floor f1042 (shadow appears under it from f1038).
     - Class: fall with flutter. Not ballistic: it hangs 8 f first.
     - Fall samples [approximate, read from the e1015 strip, y at 1080 scale, camera ty ≈ 0]: (1031, 900), (1034, 900), (1035, 950), (1036, 1000), (1037, 1016), (1038, 1066) [uncertain ±25 px; perspective; no fit attempted].
   - Tumbleweed: enters at the right edge f1054, rolls left/toward the camera to x ≈ 70 %W by 1088.
     - Visible rotation (twigs change every frame, on ones). Casts a dappled shadow.
     - Moves ≈ 0.4-0.8 %W/f after camera compensation [uncertain]. Roll, no bounce seen.
     - Comic "tumbleweed = nobody here" gag.
   - Crowd idle cycle (C6), f1041-1088.
   - Floor sun shafts and haze: static.
6. GRAPHIC:
   - Station: true-3D brick building (red brick with white-arched windows, garlands, a big clock face), glass-and-iron arched roof.
   - Floor: wooden planks with painted grain + dark joints 2-3 px.
   - Blue/white checker platform, red carpet stripe, steam locomotives at the platform (gloss).
   - Palette at f1040: #926952 / #5b3234 / #ac8b7a / #6a5056 / #b8b1cd. Luma 0.44, p2 0.17, p98 0.76, sat 0.38 (hazy, lifted).
   - Patches at f1040, Laplacian/Canny: 1417/13.7, 1128/7.2, 360/5.9, 12/0, 105/5.1, 126/4.5, 2860/19.5, 2943/19.9, 4893/28.1 (planks very detailed).
   - Lighting: low warm key from the right through the glass roof, hard roof-truss shadows on the floor. Rim: none.
   - In-world lettering: newspaper (serif masthead + slab headline + engraving), sign (red slab serif "ALL ABOARD!"), "RED CANYON SHORT LINE".
7. CAPTIONS:
   - The 935-937 (word f937, −2), newspapers 938-953 (−3.8), start 954-960 (−4.6), "calling it" 961-973 (−4.8), the 974-977 (−3.8), clickety 978-990 (−4.6), clack 991-1000 (−6), line 1001-1009 (−5.6), and 1010-1016 (−3.8), everyone 1017-1031 (−6.4), switches 1032-1044 (−3.4), to 1045-1046 (0; dwell 2 f), "the quiet" 1047-1060 (−2.8), "trains." 1061-1075 (−5.6), Then 1076-1086 (−7.4).
   - The captions sit **over the newspaper and over C3's body** (f961-1016).
   - Caption measure at f965 "calling it": text rows y1322-1389, ascender ≈ 54 px, baseline ≈ 1376 (71.7 %H), centred at 49.7 %W; matches guide d.
8. SOUND [picture only]: 938 station ambience/crowd; 1005-1009 paper rustle; 1020-1027 paper toss whoosh; 1034-1042 paper flutter + land; footsteps ≈ every 4 f 1017-1040; 1054-1088 tumbleweed roll (desert-wind gag); 1050 "ALL ABOARD" crowd/bell [uncertain].
9. CHANGES: camera changes at 955, 983, 995, 1015 (peak), 1075 (stop); poses 1005, 1014, 1016, 1020, 1050, 1069; faces C3 ×6, C5 ×2; blink ×1; FX/props 1026, 1034, 1042, 1054; captions ×15; dissolve 1080. Longest run with only the caption changing: f938-987 (50 f), except a sub-threshold camera drift.

## S5 f1080-1173 (continues past range)
0. TIMING: 1080 to ≥1200, in J4.
1. CAMERA:
   - 1086-1093: pull-out (scale 0.794, ≈ 0.97/f) with content moving left 6.3 %W. Ease-in, linear (cv 0.06).
   - 1094-1118: **big compound reveal**. Pull-out + pan (content moves right 88 %W, down 30 %W). Ease-out, peak f1100.
     - Reveals the canyon wall, the ground and C7 entering from the left f1108.
     - Low feature count (21-140 inliers), so totals are [uncertain]. Scale total 0.15 is not trusted. Visual ≈ 4-5x wider.
   - f1118→1119: abrupt stop (scale/frame 0.958 → 0.995 in 1 f) = snap-stop, no settle.
   - 1121-1136: slow push-in, 1.003 → 1.010/f, total 1.14x, ease-in-out (cv 0.23 ≈ linear). C7 held at x ≈ 30 %W.
   - 1138-1157: **crane down + push to the rail joint**. Content moves up 23.6 %W and left 15.6 %W, scale ≈ 3.7x. Ease-in-out, peak f1149 (p = 0.58), steps 0.56 / 8.05 / 1.16. C7 leaves at the left edge 1141-1149. The FG sleeper with chalk "3ftT"-style marks slides out at the bottom-left.
   - 1158-1167: hold (10 still).
   - 1168-1173: slow drift/push 1.002-1.004/f.
   - Holds: 15 still / 79 moving in range.
   - Parallax: n/a for clean measures (compound moves).
   - Lens: wide at the reveal; macro feel at the rail joint (≈ 50 mm+, ground pebbles big). DOF: the canyon wall is a soft card behind.
2. CHARACTER **C7 rail worker** (first f1108; measured f1125, crop x100-700 y550-1450):
   - Head: H = 220-229 px (21 %W), fill #fcf8f5, aspect ≈ 0.95 [cap]. Outline #392435, 9-11 px on the clean edges (4.4 % H).
   - Hair: brown side tufts. Cap: blue/white striped engineer cap with a button (flat stripes + light shading).
   - Eyes: half-lid ovals with lids ≈ 10 % H, spacing ≈ 30 % H. Brows: thick dark arcs. Mouth: wavy moustache line. Sweat drop at the upper right.
   - Neckerchief: red with white polka dots.
   - Torso: teal-green vest #2fa38a range with dashed stitch lines, yellow-buckled braces/straps, a chest pocket, two buttons; brown trousers. Torso h ≈ 0.92 H, w ≈ 0.68 H, bean.
   - Arms: curved noodle, ≈ 15 px (6.5 % H). The raised arm holds a red polka-dot handkerchief at the brow.
   - Hands: dark round mitts ≈ 13 % H (raised hand with cloth ≈ 20 % H). No fingers.
   - Legs: kneeling, thigh + shin, jointed 2-segment, knee ≈ 45°, ≈ 15 px thick.
   - Total (kneeling) ≈ 2.2 H.
   - Shading: flat + a darker lower vest band. Flat card. No cast shadow seen (kneeling on gravel).
   - Takes the warm desert tint.
3. ACTIONS:
   - C7 other (wipe brow with handkerchief) 1111-1113: snap, 3 f, arm up.
   - C7 hold 1113-1137 (25 f): the hand stays at the brow, face swap at 1135.
   - C7 exits frame left 1141-1149: camera-driven. A small leg change at f1143-1145 [uncertain whether he moves].
4. FACE (C7): 1108 tired half-lid + wavy mouth + sweat; **1135 O-eyes worried** (on "weird"). No blink seen.
5. ASSETS:
   - Thermometer on the green tool box: the tube reads low; it **does not rise** in range [checked f1087-1092].
   - Calendar "CALLNDAR for the Year 1880 / MAY" (typo "CALLNDAR" in-world).
   - Blue flag on a pole: cloth flap f1111-1173. Shape redrawn every 1-2 f; loop [uncertain].
   - **Rail heat-glow FX (NEW)**:
     - Purple tint appears at the rail joint f1153 (1.5 % of frame pixels) and spreads along the rails to 10 % by f1161 (9 f spread).
     - Then the hue ramps linearly 264° → 300° by f1173 (≈ 1.7-3 °/f; #4f218f → #c831c3). It continues to pink/orange by f1200 (context sheet).
     - Flat colour, no glow, no particles. Class: colour ramp (not in the closed list).
     - Meaning: heat on the rails, diagrammatic colour code.
   - Rail-joint gap visible between rail ends at the bolted fishplate: the subject of the next beat ("gaps start shrinking", f1188+).
   - Small dark speck crossing the top of the frame f1111-1136 (bird or stone) [uncertain].
6. GRAPHIC:
   - Canyon wall: a big painted card with faceted low-poly orange/red bands and soft painted dark shadows.
   - Gravel ballast: true 3D, multicoloured pebbles (grey/terracotta/cream).
   - Rails: rusty brown with bolts, sleepers grey timber with white chalk marks. Green corrugated tool box.
   - Palette at f1128: #c3371f / #ea8642 / #9b7b73 / #cfbbb6 / #551f20. Luma 0.49, p2 0.10, p98 0.95, sat 0.58. Hot analogous orange.
   - Patches at f1128: 2/0, 248/5.8, 73/2.8, 657/2.4, 9/0.4, 59/3.3, 1732/4.3, 2134/6.6, 1493/6.9 (ground dense, wall smooth).
   - Hard sun from the upper left: a pole shadow is cast on the canyon wall card. No vignette.
7. CAPTIONS: summer 1087-1098 (word f1093, −6), comes 1099-1114 (−6), and 1115-1121 (−2), something 1122-1134 (−4.6), weird 1135-1144 (−3.6), happens. 1145-1159 (−5.6), His 1160-1166 (−5), gaps 1167-1178 (−5.2).
8. SOUND [picture only]: 1087 desert wind/heat ambience; 1094-1103 whoosh on the fast reveal; 1111-1113 brow wipe; 1138-1157 whoosh-down; **1153 sizzle/heat-glow onset on the rails**.
9. CHANGES: camera starts/changes at 1086, 1094, 1119 (stop), 1121, 1138, 1158 (hold), 1168; pose 1111; face 1135; FX 1153; captions ×8.

---
## Counts summary (f783-1173)
- Shots touching range: 5 (3 complete).
- Joins: 4.
- Camera moves logged: 17 (rows in JSON, including holds and shakes).
- Characters: 8 labels (C1-C8).
- Action rows: 14.
- Asset rows: 11.
- Caption events: 36.
- Picture-sound events: 34.
- Face swaps:
  - C1: 2 in range (+1 continuing).
  - C2: 9 + 2 blinks.
  - C3: 6 + 1 blink.
  - C5: 1.
  - C7: 1.
  - In total ≈ 19 swaps in 13.0 s = 1.46/s.
- Hold share by my track (speed < 0.10 %W/f): S2 9 %, S3 18 %, S4 10 %, S5 16 %. Longest still run: f1158-1167 (10 f).

## NEW vs master guide
1. **Caption timing leads the word by ≈ 4.6 f** (median of 36 events: on-frame − word-start frame = −4.6 f; range −7.4 to +1.4). The guide says 0-3 f before. Possibly an aligner offset in words.tsv [uncertain], but it is consistent across 36 events.
2. **Two-word and three-word captions with very short holds**: "the" 2 f (f819-820), "to" 2 f (f1045-1046). The guide's hold minimum is 3 f.
3. **Captions laid over a hero prop and a body**: the caption sits over the newspaper and over C3's torso, f961-1016. The guide keeps the caption band clear.
4. **Train-jolt camera shake used as rhythm**: two 19-frame bursts. Kicks every 2-4 f, 3-5 %W translation and 1-2.5° roll per kick, decay over ≈ 5 f (f879-897, f913-931). The guide m.5 has only impact shakes.
5. **1-frame expression flash**: C2 shows O-eyes for exactly 1 frame (f878) on a jolt, then returns to the old face.
6. **Coffee splash forms a moustache**: a flat 2D liquid FX on ones, 11 f, used as a gag (f884-894).
7. **Diagrammatic heat colour ramp on 3D rails**: purple spreads from the joint in 9 f, then the hue ramps ≈ 2-3 °/f toward magenta/pink (f1153-1173+).
8. **Push-through-window without a join**: a 20-f ease-out push from the car exterior into the interior (f789-809), 3-4x scale. The guide b lists push-through as a join type.
9. **Very long follow-and-reveal pan**: 231 %W, 81 f, ease-out with a 20 f ramp, FG:BG parallax 2.9 (f995-1075). Parallax is above the guide's ≈ 2x.
10. **Orbit pivoting at the subject's feet**: floor near the subject still, BG moving 6 px/f (f955-982).
11. **Hats are 3D-shaded props on flat heads**: bowlers and the top hat carry a specular highlight and gradient plus a toon outline, while head fills are flat.
12. **Snap-stop of a fast camera pull-out**: from 4 %/f scale to 0 in 1 f, no settle (f1118→1119).
13. **In-world typo**: "CALLNDAR" (f1083-1098).
14. **Tumbleweed as a visual "empty" gag** on the quiet line (f1054-1088), plus a face swap to deadpan on the gag (f1069).
15. Join lengths 7-9 f are inside the guide's 4-14 f. The auto detector under-reads lengths (4 f) on 2 of 4 joins.

## CLONE SPEC (single measurements, not verified to 99 %)
1. dissolve_len = 7-9 f (J1 7, J2 9, J3 9, J4 9); first/last blend by eye ±1 f.
2. match_dissolve_hat_to_hat = bowler head → bowler head, Δx ≤ 2 %W (J3 f934-942).
3. push_in_ease_out = per-frame scale 1.07 → 1.044 → 1.02 → 1.003 over 60 f, peak in the first 10 % (S2 f789-848).
4. push_through_window = in-shot, frame edges leave the picture over 4 f (f806-809), no join.
5. long_reveal_pan = 20 f accelerate to 11.5 %W/f, 60 f decay to 0.05 %W/f; total ≈ 230 %W; FG:BG parallax 2.9 (S4 f995-1075).
6. orbit_around_subject = 28 f ease-in-out, BG 6 px/f@540, subject-plane floor still (f955-982).
7. jolt_shake = kicks every 2-4 f, 3-5 %W + 1-2.5° roll, 19 f bursts (f879-897, f913-931).
8. caption_lead = caption appears 4-5 f before the word start (median −4.6 f, n = 36).
9. caption_baseline = 1376 px @1920 (71.7 %H), ascender ≈ 54 px, centred 49.7 %W (f965).
10. face_swap_rate ≈ 1.5 swaps/s across visible characters; 1-frame flash allowed (f878); blink 2-3 f (f901-903, f988-990).
11. hold_then_snap = body holds 25-82 f (C2 82 f, C3 67 f, C7 25 f) with only the face changing; pose changes 3-6 f.
12. walk_cadence ≈ 3.8 f/step, redrawn on ones, lean ≈ 5° (C3 f1016-1041) [uncertain].
13. head_size: CU 39-41 %W (C2 f905 ≈ 445 px, C3 f1009 425 px); MS 16-21 %W (C1 178 px, C5 215 px, C7 225 px); wide 9.6 %W (C1 f783 104 px).
14. body: torso 0.87-1.0 H, w 0.68-0.95 H, legs 1.19-1.30 H, total 3.0-3.2 H standing (C3, C5); thin line limbs 3.5-6.5 % H; mitten hands 9-13 % H; feet 14-18 % H.
15. outline: clean head edges 5-11 px (1.6-4.4 % H) [uncertain per guide m.6].
16. heat_FX_ramp = flat tint spreads 9 f from the joint, hue +2-3 °/f (f1153-1173).
17. paper_toss = raise 6 f, hang 8 f, tumble 8-12 °/f, land at +16 f (f1020-1042).
18. grade per scene: interior luma 0.22 / sat 0.74; trestle car CU 0.24/0.58; hazy station 0.44/0.38 (p2 0.17); desert 0.49/0.58.

## Open [uncertain] items
- S1 start frame (≤751) not verified; outside range.
- Camera totals for S2 push (3-4.3x), S3 push (4.6-6.3x) and the S5 reveal (scale 0.15) are inflated or unreliable (blend frames, low feature counts). No second tool was run; camA.csv is missing.
- Outline widths (hair/hat/shadow contamination); head aspects (hats hide the crowns).
- C1 sip motion_type (tween vs 2 drawings); C5 sign rock loop period; walk cadence and poses per step; whether C7 moves himself at f1141-1149.
- Newspaper fall samples are approximate (strip read, ±25 px). No gravity fit made.
- Whether C8 is C3 again.
- Caption lead −4.6 f may partly be an aligner offset in words.tsv.
