# Frame log: #04 Mz72MuPgnGY "Why Sailors Carried Storm Oil" (16,853,441 views), frames 777-1164

- Range: f777-f1164 (t 25.87-38.77 s), 388 frames. **All 388 frames viewed** (every frame on the every-frame sheets; fast stretches re-opened as single frames / strips, listed below).
- Sheets opened, in order (19): sheet_f0745-0768 (context), f0769-0792, f0793-0816, f0817-0840, f0841-0864, f0865-0888, f0889-0912, f0913-0936, f0937-0960, f0961-0984, f0985-1008, f1009-1032, f1033-1056, f1057-1080, f1081-1104, f1105-1128, f1129-1152, f1153-1176, f1177-1200 (context).
- Single frames and strips opened (made with PIL from /root/work/04_Mz72MuPgnGY/f and frames-1080; scratch in /root/work/zoom/ and /root/work/zoom/04b/): strip f794-801 (crane over captain), f808-819 (dissolve 1), f894-901 + f920-927 (dissolves 2, 3), f926-929 + f1098-1109 (dissolve 4), f973-980 + f1152-1159 (checks for cuts at camA jumps), captain head strip f775-797, captain arm f785-789 (full res), yellow sailor strip f940-963, pirate swing strip f1124-1147; full-res crops f777 (grid), f780, f910, f946 (grid), f950, f1000, f1150.
- Tools: camA.csv (speed = sqrt(tx²+ty²+(50(s-1))²), moving ≥ 0.05, v3.1 ease templates; script /root/work/zoom/04b/cam.py); blend-weight least-squares fit for dissolves (A, B = clean frames either side, caption band masked); cv2 flood fill for head fill width + dark-blob eye/brow sizes (/root/work/zoom/04b/head.py); horizontal luma run scans for outline and limb widths; Farneback flow bands for parallax; cv2 template tracking (ship, pot, pirate head); per-frame luma series for flashes; k-means palette, Laplacian variance and Canny share on the fixed 3x3 patch grid (definitions §11).
- rea-video: **/root/work/out/04_Mz72MuPgnGY/VIDEO.md does not exist** (no out folder for #04), so there are no rea-video shot boundaries to agree or disagree with. breakdown.json not read.
- Words: transcripts/txt/04_Mz72MuPgnGY.words.tsv, frame = int(t·30)+1.

## Shot table

Convention: a shot starts at the first blended frame of its incoming dissolve and ends at the last blended frame of its outgoing dissolve; "clean" = frames with no blend.

| shot | frames | clean | dur (incl. blends) | in | out | content |
|---|---|---|---|---|---|---|
| S1 | (before 745)-819; in range 777-819 | -809 | n/a (starts before range) | n/a here | dissolve 810-819 (10 f) | sunny deck: captain (red coat, bicorne + plume), navigator with parrot, cannon; captain finishes quoted line, camera crashes past him over the rail out to sea |
| S2 | 810-899 | 820-895 | 90 f / 3.00 s (clean 76 f) | dissolve 810-819 | dissolve 896-899 (4 f) | night storm, broadside of the ship, wave wall rising behind, lightning |
| S3 | 896-928 | 900-922 | 33 f / 1.10 s (clean 23 f) | dissolve 896-899 | dissolve 923-928 (6 f) | wheel deck, high angle: blue officer and red-bandana sailor roped to the wheel post |
| S4 | 923-1105 | 929-1099 | 183 f / 6.10 s (clean 171 f) | dissolve 923-928 | dissolve 1100-1105 (6 f) | chef pours a pot of oil over the rail; yellow-coat sailor runs in and clings to him; camera orbits, holds, then cranes up to a top-down aerial with the oil slick trailing the ship |
| S5 | 1100-1174 | 1106-1167 | 75 f / 2.50 s (ends after B) | dissolve 1100-1105 | dissolve 1168-1174 (7 f, ends after B) | pirate ship at night; blue-bandana pirate swings on a rope toward camera; camera pushes in and pans with him |

Joins in range: 5 (J1 810, J2 896, J3 923, J4 1100, J5 1168). All dissolves; no hard cuts. Join rate in range: 5 per 12.9 s = 3.9 per 10 s.

Auto join candidates (/root/work/joins/04_Mz72MuPgnGY.auto.csv) in range:
- 774 len 8: **rejected**. f774-781 is one continuous shot, with caption swaps and lip-sync but no blend (strip f775-797).
- 802 len 20: **rejected as placed**. f797-803 is an in-shot crane over the captain's head, not a join. The true dissolve is 810-819 (blend fit 810 0.19 → 819 0.94 → 820 0.97). Counted as J1, auto_detected = true (position wrong by 8 f).
- 866 len 2: **rejected**. Lightning relight (sky luma 0.14 → 0.35 at f867), not a join.
- 896 len 4: **confirmed** (J2 896-899). By eye, f896 is the first frame with the wheel visible and f900 is clean.
- 1101 len 4: **confirmed, but longer**. J4 is 1100-1105, 6 f (fit 1100 0.21, 1101 0.32 ... 1105 0.87, 1106 0.95; masts visible faintly at f1100, oil trail faint to f1105).
- 1169 len 12: confirmed as J5, first blend f1168 (fit 0.23), last ~1174 (0.92-0.98). Only its start is in range.
- **Missed by auto: J3 923-928** (wheel deck → chef, 6 f; chef ghost first seen at f923, red-bandana ghost last seen at f928, fit 0.29 → 0.82).

---
## S1: deck, captain (in range f777-819)

**0. Timing.** In range: 777-819 (43 f, 1.43 s), clean to 809. Out: dissolve 810-819, 10 f (blend fit .19 .37 .50 .61 .70 .78 .83 .88 .91 .94, f810-819). Bridge: ship → ship. The distant ship at screen centre (x≈50 %, y≈20 % H) dissolves into the broadside ship of S2 (x≈50 %, y≈38 % H), so the same object sits about 18 % H apart, a partial match dissolve. The join lands on "Deeper" (VO f803) +7 f, i.e. inside the word, not on its onset.

**1. Camera.**
| start_f | end_f | type | size | easing (steps %W/f) | locked / moving | follows |
|---|---|---|---|---|---|---|
| (before)-783 | | slow push-in drift | scale 1.0019-1.0026 per f (~1.016 over 777-783) | linear (0.11, 0.13, 0.11) | captain held centre-left | n/a |
| 784 | 809 (continues to 816 inside the dissolve) | compound **crash push-in + crane up over the captain's head and rail, then glide toward the distant ship** | tool: scale ≈1.54, tilt ≈48 % W over 777-809 [uncertain: inliers fall to 75-101 at f794-799] | **ease-in**: 0.13 (784), 0.34 (787), 1.55 (791), 4.6 (794), 10.9 (797) %W/f, then constant ≈1.1-1.4 %W/f 798-815 | nothing locked: captain's head grows from 30 % W to beyond the frame (f799), cannon and rail slide out of the bottom f800-803, open sea and ship take the frame from f803 | passes through the subject ("push-through over the shoulder") |
Hold frames 0 / moving 33 (777-809). Parallax: 3 layers seen in the crane (captain + cannon FG, rail MG, sea/ship/lighthouse BG). The FG head travels about 900+ px against about 60 px of ship travel over f795-800 (> 10:1) [uncertain: push, not a pan, so definitions §6 gives n/a]. Lens feel ~28-35 mm, eye level rising to over-the-shoulder height. No DOF blur on the head; distant lighthouse soft from haze. In-shot grade change: the sky darkens and goes blue-violet over f803-812 (storm coming) before the dissolve.

**2. Characters.** Captain and navigator were first seen before this range; sheets below are for reference. Captain (measure f780 full res, flood fill): head fill width **H = 328 px (30.4 % W)**, visible fill height 261 px (aspect 0.80; the hat covers the crown, so the true aspect is [uncertain]), fill #FFFDFB, outline #2A131F, **8 px on the clean left scan at y700 (2.4 % H)**. Other scans run into dark background and cannot be read. Brows are thick dark tapered bars 62x24 and 54x30 px (19 % and 16.5 % H). Eyes are dark ovals 26x23 px (7.9 % H); one eye merges with the mustache blob in the auto measure. A curly black handlebar mustache sits over a dark oval open mouth with one gold tooth. No nose, no ears, no neck: the head sits straight on the torso. Navy bicorne with gold trim, a gold skull badge and a huge white feather plume (plume ≈ 1.1 H long). Torso (f777 grid): bean, **0.90 H tall, 0.88 H wide** (heavy build), red #B01224 with yellow vertical chevron stripes, gold fringe epaulette collar and a pale red belt band. A gloss band runs down the left side of the coat (soft cel highlight). **Legs 1.25 H**: straight black lines **20 px (6.1 % H)**, no knee visible, so "rigid card"; feet are tiny dots or short bars about 0.15-0.2 H. Arms: left on hip (akimbo, jointed 2-segment, elbow ≈ 90° [uncertain, partly hidden]); right raised with a **pointing hand with an index finger** (fingers: yes, 1). Total height ≈ 3.07 H. Shading: flat white head; costume flat colour plus one soft highlight stripe; soft contact shadow on the deck. The character is a flat card facing camera. Navigator (right, brown coat, green parrot on a brown tricorn, holds a staff): far smaller (H ≈ 105 px at f777) [estimate from sheet], round glasses face. Same construction.

**3. Actions.**
| char | class | start | end | ant | travel | over | settle | type | note |
|---|---|---|---|---|---|---|---|---|---|
| captain | point (hold) → arm drop | 788 | 788 | 0 | 1 | 0 | 0 | snap | raised pointing hand visible through f787 and gone at f788 (full-res f785-789); lowered or hidden behind the body [uncertain] |
| captain | talk-gesture (head) | 777 | 790 | 0 | 14 | 0 | 0 | redraw | only the face changes; the body stays rigid |
Holds: captain body 777-787 (11 f) and 788-809 (22 f, until he leaves the frame); navigator body 777-799 (whole visible span). Only the faces change in these holds.

**4. Faces.** Captain: 777 talk-open ("do"), 779 smaller mouth, 781 closed smirk ("it"), 783 open, 784 closed smirk ("for"), **785 squint-smug** (one eye narrowed), **787 wink-smirk**, **788 open O** ("free?", wink kept), 789 small open, **790 eyes-closed smug grin**, **791 wink-grin** held to the last visible frame (≈ 800). **Lip-sync run 777-790 (14 f, 8 mouth changes → ≈1.75 f per shape)** on the captain's quoted line "...do it for free?". Mouth shapes: open oval with tooth, small oval, closed smirk line, round O. No blinks. Navigator: one squint face held 777-799 (swap at f765, before range).

**5. Assets.** Feather plume rigid (moves only with the head card). Distant ship and lighthouse: static, haze-softened. Sea: flat painted surface with white foam streak cards; no visible animation during the crane. Cannon, cannonball pyramid, red-black powder kegs: static.

**6. Style.** Sunny afternoon deck: true 3D set (wood plank deck with dark plank-seam lines 2-4 px, red bulwark with dark top rail), sea as a flat painted plane with foam cards, lighthouse and cloud tower as painted cards. Palette f780: #E4B163 deck 34 %, #2E1626 dark 23 %, #4D4D6A storm sky 20 %, #D9DEF3 light 10 %, #B01224 red 10 %. Grade f780: luma 0.47, sat 0.55, p2 0.067, p98 0.99. Surface detail (Laplacian variance, fixed 3x3 grid median) 158; Canny 1.2 %. Soft key from upper right, soft contact shadows, no bloom, slight haze on the horizon. FX: diagonal white rain streak cards over the sky. Gloss on the captain's coat and the yellow cannon (toon-banded spec).

**7. Captions.** "do it" 777-783 (7 f; VO "do" 777, offset 0); "for" 784-787 (4 f; VO 784, 0); "free?" 788-801 (14 f; VO 788, 0); "Deeper" 802-814 (13 f; VO 803, −1 = caption 1 f early). All hard swaps. White heavy rounded sans, black outline, baseline y 1376 (71.7 % H), cap/ascender 54 px (measured f940, f1097). The captions continue unchanged across the dissolve.

**8. Picture events (sound).** f784-797 crash push accelerating (whoosh) [picture only]; f797-803 camera sweeps over the rail; f803-812 sky darkens (storm ambience starts) [picture only].

**9. Change log.** Camera start 784; camera change 798 (from push to glide); face swaps 777, 781, 783, 784, 785, 787, 788, 790, 791; pose 788; text 784, 788, 802; FX: grade darken 803-812. Counts: camera 2, pose 1, face 9, prop/FX 1, text 3.

---
## S2: storm broadside (810-899)

**0.** 810-899, 90 f (3.00 s); clean 820-895 (76 f). In: J1 dissolve 810-819. Out: J2 dissolve 896-899, 4 f (by eye 896 first, 900 clean; fit contaminated by the S3 push, .19 .30 .43 .59). Bridge for J2: none exact. The ship hull at centre gives way to the wheel post at centre (a vertical post replaces the mast at x≈40-50 %) [weak bridge]. J2 lands 3 f before "tying" (898), on "is".

**1. Camera.** One slow compound drift 820-895: total scale 1.010, pan −3.96 % W, tilt −3.64 % W, linear (steps 0.20, 0.13, 0.13 %W/f). By eye the camera floats with the ship and the ship stays centred (x 50 %, y 55 % H). Sub-parts: pull-out/pan-left 817-828 inside the dissolve (scale 0.982-0.996 per f) [uncertain: blend]; near hold 836-858 (0.06-0.15); small push 858-866 (scale 1.002-1.006 per f); pan left 871-882 at ≈0.2 %W/f. Hold 1 f / moving 75 f under the 0.05 rule, though the whole shot is a slow drift. Parallax n/a (no pan ≥ 8 f of size). Depth layers: 4 (FG wave swell at the bottom, the ship MG, the rising wave wall, the sky). Haze strong; the ship is slightly soft (no hard DOF).

**2. Characters.** Tiny crew on deck (heads ≈ 10-14 px). Not measurable.

**3. Actions.** Crew: hold through the shot (too small to read; no visible pose change). Hold 820-895.

**4. Faces.** n/a (too small).

**5. Assets.**
| object | class | start | end | easing | notes |
|---|---|---|---|---|---|
| wave wall behind the ship | rigid translate (rise) | 844 | 868 | **ease-out**: crest y 858 (f844), 774 (848), 710 (852), 660 (856), 632 (860), 618 (864), 604 (868) px @1920; −254 px in 24 f, steps 84 → 14 px/4 f | then holds 596-614 px to f892 |
| ship | float/bob | 820 | 895 | n/a | template track f829-844: ±8 px; tracking lost later behind spray [uncertain] |
| rain streaks | stream/flow (particle cards) | 810 | 899 | linear | diagonal white streaks, renewed every frame (on ones) |
| lightning | relight flash | 867 | 878 | snap on / ease-out decay | sky luma .14 → .35 (867-868), dip .21 (869), .33-.34 (870-871), decay .28 .25 .23 .21 .19 .16 .14 (872-878): **double strobe, 12 f** |
| lightning 2 | relight flash | 890 | 895+ | snap | .12 → .23 (890-891), .17 (892), .24 (893-894), runs into J2 |
| sky grade | in-shot relight (darken) | 829 | 831 | snap, 3 f | sky luma .27 → .16 |

**6. Style.** Night storm. True 3D ship model with a dark hull outline and fine rigging lines (1-2 px). The sea is a 3D swell with painted foam-cap streak cards; the wave wall is a toon-banded 3-tone sheet (dark violet / mid blue / light cyan crest) with white vertical spray streaks. Palette f860: #1E2BAD 30 %, #2A48D1 25 %, #16167A 22 %, #4365E1 15 %, #89A7F2 5 %. Grade f860: luma 0.27, sat 0.79, p2 0.094, p98 0.66; f868 (flash): 0.36 / 0.70 / 0.149 / 0.68. Laplacian median 549 (f860), 31 (f868, flash flattens). Canny 1.7 %. Monochrome blue-violet with the red-white striped sails as the only warm accent. Heavy haze; rain FX; no bloom.

**7. Captions.** "in" 815-824 (10 f; VO 815, 0); "the waves" 825-838 (14; VO "the" 826, −1); "get" 839-843 (5; 839, 0); "taller" 844-857 (14; 845, −1); "than" 858-862 (5; 859, −1); "the mast" 863-878 (16; 862, +1); "and" 879-882 (4; VO 883, −4); "the crew" 883-893 (11; 883, 0); "is" 894-897 (4; 893, +1). Note: **the wave wall starts rising on "taller" (caption 844, VO 845)**, a picture event on the word.

**8. Sound.** 810-819 storm ambience/rain in; 829 sky darkens; 844-868 wave swell rising (rumble), on "taller"; 867 lightning (thunder); 890 lightning 2.

**9. Change log.** Camera: drift (1 start 817, changes 836, 858, 871); FX: 829, 844 (wave start), 867, 890; text 9. Longest run with no change except caption and rain: 845-866 has only the wave rising and the drift, so none is fully static.

---
## S3: wheel deck (896-928)

**0.** 896-928, 33 f (1.10 s); clean 900-922 (23 f). Out: **J3 923-928, 6 f (auto missed)**, blend fit .29 .41 .52 .64 .74 .82 (923-928). Bridge: a character at screen left (blue officer at x≈20 %, y≈43 %) is replaced by the chef at x≈25 %, y≈45 %. A loose position match (head → head).

**1. Camera.** Push-in **897-925, scale 1.311 over 900-922 (≈1.012 per f), linear** (steps 0.55, 0.67, 0.60 %W/f; template fit error 0.021). It starts inside the incoming dissolve and runs into the outgoing one. Locked: wheel post at centre. High angle (≈45° down), 28 mm feel. Hold 0 / moving 23. Parallax n/a (push). Layers: 4 (FG grey bollard/post bottom right, MG characters and wheel, rail, BG mast + painted sky with a white spray plume).

**2. Characters (first seen f897).** Blue officer (f910 crop): H ≈ 134 px (12 % W) [eye estimate; the flood fill failed on the dark mustache]. Blue tricorn with a red/white cockade, brown handlebar mustache, angry slanted brows, navy coat with gold buttons and gold epaulette fringe, rope round the waist, stick legs. Red-bandana sailor (f910): **H = 193 px (17.9 % W)**, fill #FFFCFD; red bandana with white polka dots and a side knot; eyes closed as curved lines (blobs 36x9 and 30x9 px = 15.5-18.7 % H wide); mouth a gritted-teeth rectangle with a tooth grid (≈ 12 % H wide); teal-green shirt; rope round the waist tying him to the post. Outline around the head where readable: 15-18 px dark runs on the right side (f910 x≈846-861) [uncertain: includes the bandana knot / shadow side]; head-to-torso joint 15 px (double stroke).

**3. Actions.** Both characters are held for the whole visible span: holds 896-928 (officer, sailor). No body change. Only the camera moves.

**4. Faces.** No swaps in 897-928. Officer: angry frown. Sailor: eyes-closed grit (braced).

**5. Assets.** Rope coils and ropes static; lanterns static (emissive glow); white spray plume behind the rail, slow rise [uncertain]; rain streaks.

**6. Style.** Warm-lit 3D deck under the storm sky: wood planks with dark seam lines, a teal bulwark with a dark top line, a grey octagonal low-poly bollard (faceted). Two glowing lanterns. Palette f911: #374DCC 38 %, #D9846F 26 % lit deck, #201429 14 %, #88463D 14 %, #EBDAC6 6 %. Grade: luma 0.41, sat 0.63, p2 0.027, p98 0.95. **Laplacian median 1629, Canny 4.8 %** (plank texture: very detailed). Warm key from the lanterns / upper left, cool sky fill, soft contact shadows. The deck reads as a lit set; the sky is painted.

**7. Captions.** "tying" 898-908 (11; VO 898, 0); "themselves" 909-920 (12; 909, 0); "to" 921-924 (4; VO 922, −1); "anything" 925-939 (15; VO 928, −3).

**8. Sound.** 896 scene change (creak, wind) [picture only].

**9. Change log.** Camera start 897 (1); text 4; no pose or face change.

---
## S4: chef pours oil (923-1105)

**0.** 923-1105, 183 f (6.10 s); clean 929-1099 (171 f). Out: J4 1100-1105, 6 f (fit .21 .32 .47 .63 .75 .87). Bridge: ship → ship (the top-down own ship at right centre dissolves into the pirate ship hull across the lower frame). J4 sits on "Then" (VO 1097) +3 f.

**1. Camera.**
| start_f | end_f | type | size | easing (steps %W/f) | what is locked | follows |
|---|---|---|---|---|---|---|
| 926 | 959 | truck/arc right around the chef | pan ≈ +13 % W (0.36-0.64 %W/f), scale ≈1.00 | linear (0.36, 0.42, 0.51) | chef held at x≈28-35 % W, y≈40 % H | chef (orbit) |
| 960 | 986 | faster orbit with roll (Dutch tilt grows) | pan ≈ +21 % W over the move [uncertain: tracker jump at f977, inliers 51-103; strip f973-980 shows no cut] | ease-in-out, peak f967 (2.45 %W/f); steps 1.0 (960), 2.4 (967), 0.25 (986) | chef held at x≈40-55 %; the pot sweeps into the left FG | chef |
| 1005 | 1028 | near-still hold (drift < 0.06 %W/f) | — | — | chef, pot and oil stream locked | — |
| 1029 | 1099 (into dissolve) | **crane up + pull-out to a top-down aerial** | **scale 0.276 (3.6x out)**, pan 47 % W, tilt 38 % W, 71 f | fast ease-in 1029-1036 (0.09 → 2.9), peak 1036-1040 (3.2-3.4), long ease-out to 0.22 at 1100; template best fit **ease-out** (err 0.063) | the ship's rail line stays as a diagonal leading line from lower left to upper right; the oil slick comes into frame at left from f1039 | follows the oil (the camera rises to show the slick trailing the ship) |
Tool merge: 929-1004 = scale 0.939, pan 21.7 % W, ease-in-out (p 0.65). Hold 21 f / moving 150 f (0.05 rule); longest near-still run 1005-1028 = 24 f (0.8 s). Parallax: in the truck 930-946 the flow bands are top 3.3-5.3, mid 4.5-5.2, low 4.2-4.4 px/f → ratio ≈1.2 (deck, rail and chef nearly coplanar) [uncertain]; in the crane 1060-1064 the ship deck moves 19.2 px/f against the sea 1.6 px/f (≈12:1, crane not pan, so §6 gives n/a). Layers: 4 (pot FG, chef + rail MG, upper deck with the other crew BG, sea). Lens: wide (~24 mm) with strong perspective on the rail; Dutch angle ≈ 30-40° from f960. No DOF blur; rain streaks over everything.

**2. Characters (first seen in range).**
- **Chef** (measure f1000, crop x500-1080 y550-1650): **H = 245 px (22.7 % W)**, visible fill height 193 (toque covers the crown), fill #FFFCFD, outline #321B24; outline on a clean side scan ≈4-6 px [uncertain: dark background on both sides]; head-torso joint dark run 18 px. **Eyes: half-lid dark ellipses 49x32 and 48x31 px (20 % H wide, 13 % H tall), centre spacing 65 px = 26.5 % H, eye centre 57-60 % of head height above the chin.** Brows: flat bars 44-45x12-14 px (18 % H x 5 % H) at 81 %. Mouth: small dark dot 24x11 px (9.8 % H) at 36 %. No nose, ears or neck. Tall white pleated toque (pleats as 2-3 px grey lines, ≈0.8 H tall, tilted). Body: white apron bean with a pocket outline and a red neckerchief; torso ≈1.0 H tall, ≈0.75 H wide [estimate from crop]. Arms: straight black sticks from the shoulders to the pot handles, no elbow seen → **rigid card**. Legs short black sticks (≈0.5 H visible behind the rail). Shading flat. Casts a soft shadow on the rail and deck.
- **Yellow-coat sailor** (measure f950, crop x500-1080 y500-1500): **H = 255 px (23.6 % W)**, fill #FFFAFB, outline #442426, **outline 7-8 px on the clean left scan (f950 x≈697-704, y780-800) = 2.7-3.1 % H**. Yellow sou'wester hat with a cyan rim highlight. Eyes: open rings with dot pupils (≈ 0.18-0.20 H across, from the crop) [the auto blob merged them with the mustache]. Black handlebar mustache (83x34 px blob = 32 % H). Body: yellow raincoat bean with 3 brown toggle buttons, **torso 0.92 H tall x 0.71 H wide, legs ≈1.10 H**; leg lines ≈ 8-10 px (3.5 % H) [uncertain]; arms thin sticks with round dark mitten hands ≈ 10 % H; feet short horizontal bars ≈ 0.2 H; total ≈ 2.7 H.
- Upper-deck crew seen again in the BG (blue officer, red-bandana sailor, captain), small.

**3. Actions.**
| char | class | start | end | ant | travel | over | settle | type | note |
|---|---|---|---|---|---|---|---|---|---|
| yellow sailor | walk (enters from frame right toward the chef) | 941 | 952 | 0 | 12 | 0 | 0 | cycle | legs alternate; cadence ≈4 f per step, 2 leg drawings per step [uncertain: only ~3 steps, partly cut by the frame edge]; the body translates smoothly left ≈ 330 px in 12 f; lean ≈ 5-10° forward; stride and bob [uncertain] |
| yellow sailor | reach/grab (clings to the chef) | 953 | 953 | 0 | 1 | 0 | 0 | snap | new drawing at f953: arm wraps round the chef, body pressed behind him; eyes-closed grit face on the same frame |
| chef | hold (pot over the rail) | 929 | 1099 | — | — | — | — | none | **body held 171 f**; arms rigid; pot fixed in the hands |
Holds: chef 929-1099 (171 f); yellow sailor 953-≈975 (hidden behind the chef from about f966 on, gone from frame by f975 as the camera orbits).

**4. Faces.** Chef: one deadpan half-lid face with a dot mouth held 929-1099 (**no swap and no blink in 171 f, 5.7 s**). Yellow sailor: 946 worried (ring eyes, mustache frown) → **953 eyes-closed gritted-teeth grimace** held to ≈975.

**5. Assets.**
| object | class | start | end | easing | notes |
|---|---|---|---|---|---|
| oil stream from the pot | stream/flow | 974 (first faint frame; clear at 975) | 1099+ | n/a | thin wavy yellow line ≈ 6-8 px @1080, falls from the pot lip to the sea, its shape wobbles every frame (on ones); starts 2 f before "still" (VO 976) |
| oil slick on the sea | stream/flow (trail) | 1039 (enters frame) | 1105 | moves with the crane | glowing yellow-orange band ≈ 5 % W wide trailing behind the hull: the fact shown in-world |
| pot | hold | 929 | 1099 | — | tilted ≈ 40°; no wobble; template ±8 px f990-1004 (camera noise) |
| rain | particle stream | all | | | |
| relight ramp | in-shot relight | 1003 | 1032 | linear | whole-frame luma 0.25 → 0.37 over 30 f; pink-warm light washes the rail and deck [cause uncertain: no visible lightning bolt] |
| sea | loop/stream | 1039 | 1105 | | white foam patches drift on the top-down sea |

**6. Style.** 3D deck: brown plank wood with dark seams, red/maroon hull with a white stripe, lifebuoy (red-white), lantern, rope coil, grated hatch. Strong inked look on the rails (dark lines 3-5 px on rail edges, f1000 crop). Palette f1010: #200B1D 40 %, #27339C 21 %, #8B4537 17 %, #ECE8F4 10 %, #A99491 10 %; f1064 (aerial): #2534BC 46 %, #3271E1 21 %, #862F46 11 %, #C0BADB 10 %, #1C0620 10 %. Grade: f960 0.33 / 0.64 / 0.024 / 1.00; f1010 0.30 / 0.64 / 0.020 / 1.00; f1064 0.32 / 0.74 / 0.031 / 0.82. **Laplacian median 353 (f960), 2345 (f1010), 2059 (f1020), 150 (f1064 sea); Canny 2.9 / 8.4 / 8.7 / 2.5 %.** Lighting: cool moon-blue key from above, warm interior fill, gloss highlight on the copper pot rim and on the oil surface (bright yellow #F0E040-ish specular) [hex approximate]. FX: rain, wavy oil line (2D-looking stroke), glowing slick.

**7. Captions.** "bolted" 940-949 (10; VO 940, 0); "down." 950-961 (12; 951, −1); "But" 962-966 (5; 963, −1); "he's" 967-974 (8; 968, −1); "still" 975-987 (13; 976, −1); "pouring" 988-1004 (17; 987, +1); "a" 1005-1007 (3; 1005, 0); "little" 1008-1015 (8; 1006, +2); "at a" 1016-1019 (4; VO "at" 1014, +2); "time." 1020-1033 (14; 1019, +1); "Always" 1034-1045 (12; 1034, 0); "on" 1046-1049 (4; 1046, 0); "the side" 1050-1062 (13; 1048, +2); "the wind is" 1063-1076 (14; 1063, 0); "coming" 1077-1084 (8; 1076, +1); "from." 1085-1096 (12; 1084, +1). ("anything" 925-939 is logged in S3.) Picture on the word: **oil stream appears at f975 = caption "still" on-frame**; the crane-up starts at f1029, 5 f before "Always" (1034).

**8. Sound.** 941-952 footsteps (yellow sailor running in); 953 grab/cling; 960-970 fast orbit whoosh; **975 oil pour starts (glug/pour, continuous to 1099)**; 1003-1032 relight (distant lightning?) [uncertain]; 1029-1040 crane-up whoosh; 1039 slick reveal.

**9. Change log.** Camera starts 926, 960, 1029 (+ hold start 1005) = 4; pose 941, 953 = 2; faces 946 (first seen), 953 = 2; prop/FX 975, 1003, 1039 = 3; text 16. Longest stretch with only the caption, rain and oil stream changing: **1005-1028 (24 f)**, but the relight ramp is also running, so it is not fully static.

---
## S5: pirate ship (1100-1174; in range to 1164)

**0.** 1100-1174 (75 f); clean 1106-1167 (62 f). Out: J5 first blend f1168 (fit .23 .36 .48 .63 .75 .85 .92 for 1168-1174; 1175 .98). Bridge: the glowing green bow lantern and pirate head dissolve toward the two distant ships with a cyan glow at the same screen x≈45-55 % [weak bridge; outside range]. complete_in_range = false.

**1. Camera.**
| start_f | end_f | type | size | easing | follows |
|---|---|---|---|---|---|
| 1102 | 1161 | **push-in + pan left + tilt, tracking the swinging pirate** | scale **2.365**, pan −56 % W, tilt +24.5 % W | ease-in-out (template err 0.033), peak at f1141-1143 (≈3.0 %W/f); steps 0.33 (1110), 2.68 (1137), 0.25 (1158) | blue-bandana pirate; from f1141 on he is held at x≈40-55 % W, y≈50-60 % H; the camera peak follows his launch (1134-1145) by about 3-6 f [uncertain] |
| 1162 | 1170+ | pan right + tilt up, accelerating into J5 | tx 0.06 → 1.29 %W/f | ease-in | leaves the pirate (he slides left) |
Hold 0 / moving 62. Parallax in 1130-1134: rigging/masts (top band) 15.6 px/f against the sea (bottom band) 3.7 px/f → ≈4:1 [uncertain: push-in mixed with the pan]. Layers: 4 (FG rope, MG pirate + hull, rigging, sky/sea). Low angle looking up at the hull (camera at the waterline), ~24 mm.

**2. Characters (first seen in range).**
- **Blue-bandana pirate** (measure f1150, crop x500-1080 y700-1400): **H = 219 px (20.3 % W)**, head tilted ≈ 20°, fill #FFFAFD, outline #26142C; right-side dark runs 15-19 px against background luma 105-133 (6.8-8.7 % H) [uncertain: likely ink plus shadow-side band]; chin-to-torso joint 15 px. Blue bandana with white dots. Eyes: open rings with dot pupils, angry slanted brows, gritted-teeth rectangle mouth. Orange shirt bean torso (≈ 1.0 H tall x 0.75 H wide) [estimate], brown belt with a cream buckle. Legs: two thin lines dangling with a bend → jointed 2-segment, knee ≈ 120-140° [uncertain]. Hands on the rope above the frame. Shading: soft gradient on the orange shirt (lighter top-left), flat face.
- **Lookout pirate on the ratlines** (left, f1105-1133): black clothes, white bandana, H ≈ 45-60 px. Too small to measure.
- **Parrot pirate on a rope** (right, f1123-1170): brown coat, green parrot on the hat, H ≈ 60-70 px (f1150 crop shows head ≈ 75 px), angry grit face, legs dangling.

**3. Actions.**
| char | class | start | end | ant | travel | over | settle | type | note |
|---|---|---|---|---|---|---|---|---|---|
| blue pirate | hold (standing on deck) | 1104 | 1133 | | | | | none | 30 f hold |
| blue pirate | jump → ride (launch onto rope and swing toward camera) | 1134 | 1146 | 0 | 12 | 0 | 0 | **tween** | the torso rotates as a rigid card from ≈0° to ≈30-35° tilt over 1134-1146 while translating up-right; rope in hand from f1137; legs swing out behind |
| blue pirate | ride (swinging, pose held) | 1146 | 1170 | | | | | none | pose held while camera and rope carry him; legs dangle bent |
| lookout pirate | climb | 1105 | 1133 | 0 | 28 | 0 | 0 | tween | slides down and left along the ratlines, legs open 1126-1131, leaves the frame ≈1134 [small] |
| parrot pirate | ride (rope swing) | 1123 | 1170 | 0 | 47 | 0 | 0 | tween | pendulum arc from top right, pose held, legs dangling |
Holds: blue pirate 1104-1133 (30 f) and 1146-1164 (19 f, only the face changes).

**4. Faces.** Blue pirate: 1104-1131 wide-eyed neutral (small) → **≈1137 angry gritted teeth** (±2 f; small and moving) → **1161 alarmed small "o" mouth with worried brows** (VO "ahead" 1162, 1 f early) → **1164 alarmed open O** held past 1170. Parrot pirate: angry grit throughout. No blinks.

**5. Assets.**
| object | class | start | end | notes |
|---|---|---|---|---|
| swing rope | swing | 1137 | 1170+ | thick braided rope (≈ 12-16 px), diagonal from the upper left, moves with the pirate; pendulum |
| parrot pirate's rope | swing | 1123 | 1170 | |
| sea at the bow | stream/flow | 1106 | 1170 | white foam churn at the hull, animated on ones |
| bow lantern | emitter glow | all | | green glow with bloom halo (≈ 30 px) |
| rain | particle stream | all | | |

**6. Style.** Pirate ship: true 3D model with a near-black hull (#0C0125), red pennant, dense rigging lines (2-4 px, black), lit portholes (warm dots) and a green lantern with bloom. Palette f1135: #0C0125 42 %, #12187C 18 %, #4356D4 18 %, #2336B2 18 %, #CAB9C9 2 %. Grade f1135: **luma 0.17, sat 0.85, p2 0.012, p98 0.58** (the darkest shot in the range; the white face is the brightest object). Laplacian 65, Canny 2.4 %. Silhouette staging: dark hull against a mid-blue sky.

**7. Captions.** "Then" 1097-1106 (10; VO 1097, 0; spans J4); "the pirates" 1107-1122 (16; VO "the" 1106, +1); "swing" 1123-1133 (11; 1124, −1); "into" 1134-1140 (7; VO "in" 1133, +1); "board." 1141-1152 (12; 1141, 0); "And up" 1153-1161 (9; VO "and" 1155, −2); "ahead," 1162-1173 (12; VO "ahead" 1162, 0). **The swing launch starts on "into" (1134)** and the rope is gripped on "to" (1137).

**8. Sound.** 1100 scene change; 1123-1133 lookout scrambling; 1134 launch (rope creak/whoosh); 1141-1146 swing whoosh; 1161 alarm face (comic sting?) [picture only]; 1162 pan whoosh into J5.

**9. Change log.** Camera starts 1102, 1162 = 2; pose 1134, 1146 (+ background pirates 1105, 1123) = 4; face 1137, 1161, 1164 = 3; prop 1137 (rope) = 1; text 7.

---
## VOCABULARY groups not covered above (one line per shot)
- **T / LM (captions)**: S1-S5 all the same. Heavy rounded sans (Montserrat-Black class), white fill, black outer stroke, soft drop shadow, sentence case as spoken with punctuation kept, 54 px ascender, baseline 71.7 % H, centred, single line, tracking ≈0, hard-swap reveal, no motion, no easing, held over dissolves. In-world lettering: none in range.
- **C**: S1 warm day (deck ochre #E4B163 + red #B01224, cool sky); S2 blue-violet monochrome with the red-white sails as accent; S3 complementary warm deck #D9846F vs blue sky #374DCC; S4 maroon/brown wood + blue sea, one warm accent (yellow oil); S5 near-black hull + blue, cyan/green lantern accent. The palette flips day → storm inside S1 (803-812) and across J1.
- **S**: S1-S5: rounded bean characters with a monoline dark plum outline (no taper); sets carry dark seam and edge lines 2-5 px on wood and rails; low-poly faceted props (grey bollard S3, cannon S1); the sea uses toon bands plus white foam cards; no grain or paper texture.
- **CL**: S1 subject left-of-centre, look-room right; S2 ship centred, horizon at mid frame, rule of thirds vertical; S3 high-angle symmetric around the wheel post; S4 strong diagonal rail as leading line, subject at left third, then aerial diagonal; S5 low angle, rope as a diagonal leading line into the pirate. Lower 30 % kept calm for captions in S2, S4 (aerial) and S5; S3 has the bollard behind the caption.
- **DL**: S1 sun key upper right, soft shadows; S2 moonless storm, flat, heavy haze, lightning relights; S3 lanterns warm key, AO under props; S4 cool key + warm relight ramp, specular on pot and oil; S5 silhouette with green emitter bloom. No vignette measured; no DOF blur in any shot of the range.
- **CM**: see the camera tables (push, crane, orbit with Dutch tilt, aerial pull-out, tracking push-pan). No handheld, no zoom-blur, no whip.
- **MD**: dissolves 4-10 f; camera eases (ease-in crash, ease-out crane, ease-in-out track); character changes by snap (arm 788, grab 953) except one tween launch (1134-1146); no squash/stretch, no smear on characters.
- **CH**: see the character sheets; head:body ≈ 1:1.7-2.1 below the head; face swaps hard; lip-sync only on the quoted captain line.
- **IA**: 3D sets + 2D card characters; painted cards for the sky and lighthouse (S1); the oil stream reads as a 2D stroke; the oil slick is an in-world FX that carries the fact (S4).
- **AV**: picture events on words: wave on "taller" (844), oil on "still" (975), launch on "into" (1134), alarm face on "ahead" (1161). Joins: J1 inside "Deeper", J2 on "is", J3 on "anything" (−5 f to VO 928), J4 on "Then" (+3 f), J5 on "ahead" + 6 f. Per-event SFX fields are [uncertain] by definitions §9 amendment.
- **EXTRA**: Dutch tilt up to ≈30-40° during the S4 orbit; characters stay front-facing billboards while the camera orbits.

## Character design summary (measured)
| label | first f | measure f | H px (% W) | head aspect (visible) | outline | torso h/w (H) | legs (H) | total (H) | arms | legs | eyes | hands/feet |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| captain (red coat) | before 745 | 780 / 777 | 328 (30.4 %) | 0.80 (hat) | 8 px (2.4 %) #2A131F | 0.90 / 0.88 | 1.25 | 3.07 | jointed (akimbo) + pointing hand with finger | rigid sticks 20 px (6.1 %) | ovals 7.9 % H | feet 0.15-0.2 H |
| chef | 927 | 1000 | 245 (22.7 %) | 0.79 (toque) | 4-6 px [unc] #321B24 | ≈1.0 / 0.75 [est] | ≈0.5 visible | n/a | rigid sticks | rigid sticks | half-lid 20x13 % H, spacing 26.5 % | n/a |
| yellow-coat sailor | 941 | 950 / 946 | 255 (23.6 %) | 0.58 (hat) | 7-8 px (2.7-3.1 %) #442426 | 0.92 / 0.71 | 1.10 | 2.7 | rigid sticks, mitten hands 10 % H | sticks ≈3.5 % H | rings ≈18-20 % H | feet bars 0.2 H |
| red-bandana sailor | 897 | 910 | 193 (17.9 %) | 0.65 (bandana) | 15-18 px [unc] | n/a | n/a | n/a | hidden by the rope/wheel | sticks | closed arcs 15-19 % H wide | |
| blue officer | 897 | 910 | ≈134 (12 %) [est] | n/a | n/a | n/a | n/a | n/a | n/a | sticks | n/a | |
| blue-bandana pirate | 1104 | 1150 | 219 (20.3 %) | 0.73 (bandana) | 15-19 px [unc] | ≈1.0 / 0.75 [est] | n/a | n/a | hidden (up on the rope) | jointed, knee ≈120-140° [unc] | rings + pupils | |
All: flat white heads, no nose, no ears, no neck, monoline dark plum/brown outline, one costume cue (bicorne + plume, toque, sou'wester, bandana, tricorn). Every character is a flat card that faces camera and turns with the 3D camera only as a billboard (S4 orbit: the chef card stays front-on while the deck rotates around him, f929-986).

## Counts (range f777-1164)
- Shots touching the range: 5 (S1 partial, S2-S4 complete, S5 partial). Joins: 5 (all dissolves: 10, 4, 6, 6, 7 f; median 6). Camera moves: 10 rows (S1 2, S2 1, S3 1, S4 3 + 1 hold, S5 2) → 9 moves + 1 hold. Characters first seen in range: 6 new (officer, red-bandana sailor, chef, yellow sailor, blue pirate, + 2 tiny background pirates) plus captain and navigator carried over. Actions: 9 rows (+ holds). Assets: 15 rows. Caption events: 40 (777-1173). Face swaps logged: 18.
- Visual-change classes over the range: camera start/change 11, character pose 8, face swap 18, prop/FX 11, text 40.
- Caption offset (caption on − VO word frame), n = 40: −4 to +2 f, median 0; 14 early (−1 to −4), 16 on the frame, 10 late (+1/+2). Dwell 3-17 f, mean ≈ 9.7 f.

## NEW vs master guide (with evidence)
1. **Face-hold length**: the chef keeps one face for **171 f (5.7 s)** with no blink (S4 929-1099), and the S3 pair hold one face for the whole shot. Guide c / a11 says "a face change every 0.3-2 s". Rick lets a deadpan face hold for a whole 6 s take when the camera and a prop (oil stream) carry the change.
2. **Lip-sync speed** on the captain's quoted line: ≈1.75 f per mouth shape (14 f, 8 changes, f777-790). Guide c: 2-4 f.
3. **Crash push-over-the-shoulder into the next space** (f784-809): ease-in from 0.13 to 10.9 %W/f in 13 f, the camera flying over the speaking character's head and the rail to the next subject, followed by a 10 f dissolve. A variant of "in-shot move transition" that the guide does not list with numbers.
4. **Top-down crane reveal of the consequence**: 3.6x pull-out (scale 0.276) + 47 % W pan + 38 % W tilt in 71 f, ease-out with an 8 f ease-in, ending on the oil slick trailing the ship (S4 1029-1099). The guide notes pull-out reveals (up to 10x in 32 f), but not this slow, long-tail version.
5. **Lightning as a double-strobe relight**: on 2 f, dip 1 f, on 2 f, decay 7 f (f867-878), plus a 3 f in-shot grade darken (f829-831) and a 30 f warm relight ramp (f1003-1032). Not in m.5.
6. **Wave wall rise as a picture-on-word event**: ease-out rise of 254 px in 24 f starting on "taller" (f844). This fits guide l.8 but is a new example.
7. **Tween body rotation on a character**: the blue pirate's torso rotates ≈30° over 12 f as a rigid card (f1134-1146). Guide c says pose-to-pose with 1-4 f snaps; here a launch is tweened, not snapped.
8. **Fingers**: the captain's pointing hand has an index finger (f775-787). Guide m.2 says "dark round mittens"; mittens are still the default (yellow sailor f946).
9. **Plank-deck surface detail is far above the guide's target**: Laplacian median 1629-2345, Canny 4.8-8.7 % on the wheel-deck and chef frames (f911, f1010, f1020) against the m.1 target of ≥ 75. The storm-sea frames are low (31-150).
10. **Dark-scene grade confirmed**: pirate shot luma 0.17, p98 0.58, p2 0.012 (f1135) with the white face as the brightest object. This agrees with m.4's dark-scene amendment.
11. **Camera tracks a moving character with an ease-in-out push + pan** (S5 1102-1161, scale 2.37, pan 56 % W, peak 3.0 %W/f at f1141). This is a true tracking shot of a swinging character, not only the "follow objects" of guide e.
12. **Picture-on-word sync**: oil stream appears on the "still" caption frame (f975); swing launch on "into" (f1134); alarmed face 1 f before "ahead" (f1161). Consistent with guide a8 / l.8 (±3 f).
13. Dissolves 4-10 f, median 6 (guide 4-14, median 7-11): this range runs short. One join (J1) lands inside a word, not on a phrase onset.

## CLONE SPEC (from this range)
1. dissolve_len_f = 4-10, median 6 (J1-J5: 10, 4, 6, 6, 7; blend fits).
2. caption_offset_f = −4…+2 vs VO word start, median 0, n = 40; dwell 3-17 f, mean 9.7 f.
3. caption geometry = ascender/cap 54 px, baseline y 1376 px (71.7 % H), centred, 1-3 words, hard swap (f940, f1097).
4. crash_push_transition = ease-in 13 f from 0.13 to ≈11 %W/f, over the speaker's head, then dissolve 10 f (S1 784-819).
5. aerial_reveal = crane-up pull-out scale 0.276 (3.6x out) over 71 f, ease-in 8 f, peak 3.3 %W/f, long ease-out (S4 1029-1099).
6. tracking_push = scale 2.37 + pan 56 % W + tilt 24 % W over 60 f, ease-in-out, peak 3.0 %W/f, subject held x 40-55 % (S5 1102-1161).
7. slow_push_in = 1.2 % scale per f, linear, 23-29 f, starting inside the incoming dissolve (S3 897-925).
8. orbit_around_character = 0.4-0.6 %W/f linear truck 34 f, then a 27 f ease-in-out orbit with Dutch tilt (S4 926-986).
9. near_hold = up to 24 f with drift < 0.06 %W/f while a prop FX (oil stream) animates (S4 1005-1028).
10. lightning = double strobe 2 on / 1 dip / 2 on / 7 decay (12 f), sky luma ×2.5 (f867-878).
11. lipsync_quote = 1.75 f per mouth shape, 5 shapes (closed smirk, small o, open oval + tooth, round O, grin) (f777-790).
12. face_hold_max = 171 f deadpan with no blink while the camera moves (chef f929-1099).
13. head_H_px = 193-328 (18-30 % W) in medium shots; outline 7-8 px = 2.4-3.1 % H on clean scans (captain f780, yellow sailor f950).
14. body = torso 0.90-0.92 H tall, 0.71-0.88 H wide; legs 1.10-1.25 H; leg line 20 px (6.1 % H) on the captain; total 2.7-3.1 H.
15. eyes (chef) = 20 % H wide x 13 % H tall half-lids, spacing 26.5 % H, centre 57-60 % of head height above the chin; dot mouth 10 % H.
16. wave_rise = 254 px in 24 f, ease-out, on the word "taller" (f844-868).
17. grade_night = luma 0.17-0.36, sat 0.70-0.85, p98 0.58-0.68; warm-lit deck shots luma 0.30-0.41, p98 0.95-1.00.
18. deck_surface_detail = Laplacian median 1600-2350, Canny 4.8-8.7 % (plank texture with dark seams).

## Open [uncertain] items
- S1 crane totals (scale 1.54, tilt 48 % W): camA inliers 75-101 at f794-803.
- S4 orbit size 960-986 and roll per frame: camA tx jump at f977 and a rot column ≈1 °/f over f1000-1028 are not supported by the frames (no visible roll of that size); probably tracker error.
- Outline widths of the red-bandana sailor, pirate and chef: background too dark, or dark runs include hair/bandana/shadow.
- Yellow sailor walk cadence (≈4 f per step, 2 poses) and stride: only ~3 steps, cut by the frame edge.
- Blue officer H (≈134 px) is an eye estimate.
- Cause of the 1003-1032 relight ramp (no lightning bolt visible).
- Parallax ratios: none of the moves in range is a clean pan or truck of a rigid scene; the reported ratios are flow-band estimates only.
- Captain arm at f788: lowered or occluded.
