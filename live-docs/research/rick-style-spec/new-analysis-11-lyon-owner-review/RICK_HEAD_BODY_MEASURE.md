# Rick head, face and body measurements (Dec 5 2026, after owner 08:32Z "head shape does not look like Rick at all")

Measurer: Claude (cloud), one measurer, on full-resolution frames of Rick's own videos in research/rick-style-spec/videos/.
Independent cross-check: Antigravity task T008 (12 characters, 8+ videos) is queued through mvp-bridge; its table is appended
below as section 6 when it lands. Until then every number here is [one measurer]; where it agrees with the earlier two-measurer
guide blocks (v1.3, m.2) that is said.

Unit: W = head width at its widest row, outer ink included. "down" = share of head height from crown (skull, not hair/hat) to chin.

## 1. Why v1 failed
The rule 543 "egg" (v1) was drawn by eye: broad crown tapering to the chin. Rick's head is the opposite: near round, with the LOWER
half fuller than a circle. The faces were also placed by the old r9 spec ("eyes ~69 % up", i.e. 31 % down), which no frame below
supports: Rick's eyes sit just BELOW the middle of the head.

## 2. Head outline (ink-outline row scans + gridded reads)
| frame | H/W | width at 20 % | 70 % | 80 % | 88 % | 94 % |
|---|---|---|---|---|---|---|
| #08 t18 standing man | 1.04 | 0.80 | 0.955 | 0.85 | 0.72 | 0.55 |
| #01 t6 boy (lower half) | - | - | 0.95 | 0.86 | - | - |
| #17 t28 smith (hat) | 0.98 | - | - | - | - | - |
| circle, for comparison | 1.00 | 0.80 | 0.917 | 0.80 | 0.65 | 0.48 |

Build (cast.py v2b): circle crown + superellipse (n 2.4) jaw, H/W 1.02. Fit: 0.952 / 0.866 / 0.738 / 0.574 at 70/80/88/94 %.
Ink 3.75 % of W (Rick #08: 13 px / 344 = 3.8 %). Skin near-white: (252,247,244) daylight, (255,237,205) warm light.

## 3. Face placement and size (share of head height down / of head width)
| frame | eyes (centre) | brows | mouth | eye size W x H | eye spacing | nose |
|---|---|---|---|---|---|---|
| #08 t18 man | 59-62 % | ~47 % | 72-78 % | 9 % x 13 % | ~22 % | none |
| #01 t6 boy (grin) | 55 % | 30 % (raised) | 74 % | 9 % x 12.8 % | 26 % | none |
| #17 t28 smith | ~62 % | lids | (moustache) | lids | - | none |
| #05 t6 man (centre) | 59 % | 41 % | 76 % | lids | - | none |
| #05 t6 old man (left) | 47 % | ~38 % | (moustache) | - | - | none |
| median | ~59 % | ~41-43 % | ~75 % | 9 % x 13 % | 22-27 % | none |
| OURS before (Dec 4 cast) | 35 % | 21 % | 59 % | 12 % x 17 % (x1.4 scale) | 27 % | small arc |
| OURS v2b | 57 % | ~43 % | ~73 % | 8.7 % x 13 % | 27 % | none |

Brows: dot-eyed calm faces show thick brow bars in #01 t6, #05 t6, #08 t18, #08 t38 (bar ~16 % W long, 3.6 % W thick, shallow
arch, ~16 % of head height above the eye centre). The expression library had 'none' brows on neutral/smile/grin; now 'Lflat'.
Lidded faces (#12 t48, #17 t28) show heavy lids instead of separate brows; those library faces keep 'none'.
RICK_SCALE changed from (1.4, 1.6, 1.3) to (1.05, 1.2, 1.0): the x1.4 eyes were 17 % W tall against Rick's 13 %.

## 4. Body (head-width units, straight-on frames)
| source | torso height | legs | total | torso width | limb width |
|---|---|---|---|---|---|
| #08 t18 slim man (this pass) | 0.79 | 1.19 | 3.01 | 0.57 | ~4.8 % |
| #17 t28 stocky smith (this pass) | - | - | - | 0.93 | - |
| guide v1.3, two measurers, ~77 characters | 1.00 | 1.25-1.28 | 3.22-3.34 | - | - |
| guide m.2 / rule 336a | - | - | - | 0.6-0.85 (heavy 0.9-1.2) | 5-7 % incl. outline |
| rule 412 tall build (#21-#25, Antigravity) | 0.8-1.3 | 1.3-2.1 | 3.2-4.0 | - | - |

Body types seen: slim (torso width ~0.57-0.7 W), average (0.75-0.85), stocky/heavy (0.9-1.2), kids (shorter legs, same head).
Torso: rounded bean/capsule widest in the middle, round bottom (guide m.2, 6 of 6).

## 5. Sheets
- heads_v4: handoff/2026-11-29_sunday-run/wed-reykjavik/REFERENCE_SHEETS/heads_v4_rick_vs_ours.png (Rick crops top, ours below); measurement grids grid_A-E in the same folder
- full-body cast sheet: added after the cast regeneration (castcheck numbers in section 4b)

## 6. Antigravity T008 cross-check
(pending)

## 6. Antigravity T008 cross-check (landed 09:0xZ; tegld4 render-test/rvk3/RICK_HEAD_BODY_MEASURE.md, commit 799f7b4)
12 characters, 11 videos (02 04 05 06x2 07 12 16 25 28 31 33). Medians: head H/W 0.93 (n=7); widest row 0.48; widths 0.78/0.90/0.88/0.73/0.54
at 20/30/70/80/90 %; head W / torso W 1.54 (1.07-2.08); head H / total 0.31; torso 1.00 head H, legs 1.27 head H; arm stroke 3.5 % W,
leg stroke 4.4 % W; ink 3.2 % W; mitten 10.4 % W; elbow at rest 163 deg (129-173, 5 soft bends, 1 straight); body types average 5, slim 3,
stocky 2, kid 2. CONFLICT with section 2: my #08 jaw widths (0.955/0.85) were too full (one frame, leaky scan) -> superseded.

## 7. Owner 09:06-09:07Z: "Can you not just copy his exact shape?" / "I want everything copied" (expressions, arm movement)
- HEAD v4 (cast.py _TRACE): traced silhouettes, outer ink included, symmetric half-widths, 51 samples. Mean of PC median (n=3: #25 t28,
  #07 t34, #05 t60; tegld4 RICK_HEAD_TEMPLATE.json commit 34a7709) and the cloud #07 trace; notch-free envelope. H/W 0.965.
  70/80/90 % = 0.905 / 0.772 / 0.567. Ink 3.4 % W.
- EXPRESSIONS: 40 faces traced from Rick frames (expression-library ref crops located in the full-res source frames by multi-scale
  template match, features = ink inside the head, holes keep their own colour: eye whites, teeth, mouth interior), normalised to head
  width and chin. File: expression-library/rick_face_traces_dec5.json (cast copy /root/cc/src/rick_face_traces.json). cast.head uses
  a trace whenever the face name has one; characters with glasses keep the drawn faces. Not traced (moustache or occlusion on every
  ref): shout, startle, wink, stunned, sleepy, sigh, wince, sad_tears. Sheet: REFERENCE_SHEETS/expressions_traced_rick_vs_ours.jpg.
- ARMS: Antigravity T009 (expression catalogue, shoulder/elbow angles every 0.2 s on 6 clips, head tilt/squash) pending.

## 8. Body and arms v2 (Dec 5 ~10:30Z, after the owner's 09:52Z gate note)
BODY (castcheck on the real rig, head-width units W; head H = 0.965 W):
| | before (rule 412 tall build) | now | Rick T008 median |
|---|---|---|---|
| legs | 1.63 W (1.69 HH) | 1.22 W (1.26 HH) | 1.27 HH |
| torso | 1.03 W | 1.03 W (1.07 HH) | 1.00 HH |
| total / head H share | 3.61 W / 0.27 | 3.26 W / 0.30 | 0.31 |
| head W / torso W | 1.28 | average 1.54 | 1.54 (1.07-2.08) |
- cast.py LEGX 150 -> -50, lib.LEGX the same. castcheck band now Rick T008 (legs 1.1-1.5 W, total 2.9-3.6 W); rule 412's tall band is superseded by the owner's "copy everything" (flag at review).
- Types (T008 counts average 5, slim 3, stocky 2, kid 2): 'tall' = average (WK 0.645), 'short' = slim (0.56), 'round' = stocky (0.80); shoulder pivots follow (lib.GEO x 0.125/0.112/0.179); new 'kid' build (BSY 0.82, arms scaled with it) for kidS, girl, boyF, girlF. Kid lengths are INFERRED (T008 measured no kid lengths).
ARMS (ARM2 rig: one ink noodle per arm, shoulder + elbow, mitten hand card):
- T009 angle lists for clips 07, 05, 09, 29 replayed at 0.2 s steps; side-by-sides in REFERENCE_SHEETS/arm_motion/.
- Fix found on the side-by-side: T009 elbow angles carry no side; a raised arm folded its forearm DOWN. lib._fold_for() now folds the
  hand toward the head for bends under 120 deg; soft bends keep the inward rest fold. Clip 07 (hand up by the head) now matches.

## 9. Facial hair vs expressions (owner 10:33Z: "make sure facial hair doesn't affect how a facial expression is interpreted")
- cast._fh_fit (all faces, traced and drawn): finds the face's real mouth first. A moustache (first block of the facial-hair layer) sits
  22 px above the mouth's top edge, centred on the mouth (follows off-centre smiles, max 70 px), squashed to fit below the eyes over its
  own span (height >= 0.35, width >= 0.8), and is left off when there is under 14 px of room (most grins). Droop/curled/walrus keep
  their ends beside the mouth (anchor 45-80 %), never on it. Stubble, beards and goatee spikes stay but are cleared 15 px around the mouth.
- Sheets REFERENCE_SHEETS/facial_hair_vs_expressions_BEFORE.jpg and facial_hair_vs_expressions.jpg (8 moustached kinds x 12 faces).

## 10. Where Rick's arms attach (owner 13:45Z: "the limb seems to go through his body and connect ... to the very middle point of his head and its intersection of the body ... adjusts relative to the different actions")
Method: 1 fps frames of Rick videos 01, 03, 04, 05, 06, 08, 12, 14, 17, 22, 24, 25 (1080x1920); 220 character crops from head detection; 52 upper-body crops with a visible arm or arm slot read by eye (ONE measurer, guidance grade, not a two-measurer rule). Crops: REFERENCE_SHEETS/arm_root/rick_upper_body_crops_0-4.jpg (labels = crop id : video_second).
Root classes: EDGE = top corner of the torso, just under the head; CENTRE = neck, under the chin, the line drawn over the torso; MID = torso side at chest height.

| View | Action | EDGE | CENTRE | MID |
|---|---|---|---|---|
| front | hand outside the body (idle at side, akimbo, wave, raise, arms out, hold out) | 16 | 0 | 0 |
| front | hands working in front (spear across, cup, box, clasped, pouring, near the chin) | 1 | 10 | 1 |
| 3/4 or side | walk, turned to someone, reach forward, hold in front | 4 (all raised or waving) | 14 | 1 |
| unreadable | back view / arms hidden | 5 | | |

Findings: (a) the root is ALWAYS just under the head, hidden by the head's lower edge (50/52; 2 MID). (b) Its x slides with the action: hand outside the body = torso edge; hand in front of the torso = neck centre, both arms can share the point and cross the torso. (c) Turned body (3/4, side, walks) = near arm from the neck centre 14/19; the exceptions are arms raised above the shoulder. (d) No fixed rule beyond this: the hand goes where the action needs it and the line is drawn from the root to it.
Rig (lib.py, Dec 5 ~14:15Z): ap pivot x = edge x * u (u 1 edge, 0 neck centre), lifted ROOT_DZ 0.035 m * (1-u) to tuck under the chin; aroot(ch,sx,f,u) keys it; root_for/_u_for_hand pick u (hand inward of the edge -> ramps to 0.15 by 0.6 * shoulder x; ch['view'] '3q'/'side' -> <= 0.2 unless raised); rarm re-solves 2-bone IK so the hand stays on its target; NEW rhand(ch,sx,f,hx,hz) places the hand directly (metres from the edge shoulder, + inward / up) and draws the arm from the right root. ROOT_AUTO=True by default when ARM2 is on.
Sheets: REFERENCE_SHEETS/arm_root/arm_root_sheet.jpg (Rick 17_004, 25_042, 03_038, 25_034, 25_001 vs ours before/now), root_clip.mp4 + clip_strip.jpg (idle -> hands together, root slides in -> wave, root slides out -> turn 3/4 and swing, root at the neck).

## 11. Faces round 3 (owner 13:45Z: moustache must follow the face angle; the smile frame is off-centre)
- Rick's 'smile' trace (smile_A_12_00382) is a 3/4 face. Renamed smile_3q (side L), used for @L2/L3/R2/R3 (mirrored as needed). 'smile' @F = composed front face: eyes grin_B_03_01349, brows content_A_04_01349, mouth from smile_A_12_00382 centred.
- _fh_fit: moustache rotated by the eye-line tilt (+-25 deg), centred on the mouth centroid, narrowed by eye spacing / front spacing (min 0.7); eye-line height interpolated above it.
- NEW mouth room (cast.head, ~14:35Z): on moustached faces (not jaw-hair kinds) the traced mouth slides down up to 70 px (chin limit 850) so a moustache fits at >= 75 % height, instead of squashing to a sliver (Rick moustached faces 17_004, 22_005, 04_007 carry the mouth lower). Big open laughs with no room still drop the moustache.
- Ring-eye pupils scaled to ~40 % of eye width (9 faces).
Sheets: REFERENCE_SHEETS/fh_smile_before_now.jpg, facial_hair_turned_faces_r3.jpg.

## 12. Antigravity T010 cross-check (tegld4 render-test/rvk3/RICK_ARM_ROOT_FACIAL_HAIR_MEASURE.md, c048752; MEASURED, 20 chars / 15 videos)
- AGREES: turned + active -> near arm root on the torso, drawn over it (11/12). ADDS: front/back 10/10 edge; 3/4 IDLE 5/5 edge; FAR arm stays at the edge or hidden; near root usually CHEST centre / mid-torso front (6+4), neck base only on a high reach (1); turn slide 0.6-0.8 s from +-0.47 TW to 0.00-0.06 TW; steady 3/4 walk holds 0.12-0.27 TW (u ~0.4).
- My s10 front hands-in-front -> neck (10/12) was not sampled by T010 (two 3/4 counter-cases: 05@6.0 talk, 19@22.0 idle clasp). Stays GUIDANCE.
- Rig v2 (lib.py ~15:00Z): _u_for_hand(ch,hx,hz,sx) -> (u,dz): 3q/side uses ch['near'] (default +1), ch['idle'], ch['walk3q'] flags; far arm u 1; near active u 0.08 at ROOT_CHEST -0.05 m, high reach u 0.05 at the neck; walk u 0.4. aroot transition = 4 f + 14 f per full edge-to-centre move.
- Facial hair (8/8 angled faces): moustache X tracks mouth X (|dX| <= 0.04 HW), tilt follows the mouth tilt, gap 0.00-0.05 HH. Ours: gap 22 px (~0.03 HH), centred on the mouth centroid, eye-line tilt (within ~2-4 deg of the mouth tilt on our traces). Consistent.

## 13. Arm MOTION rebuilt (owner 17:16Z: "your arms move way too robotic ... understand how his arms move and apply that")
Frame-by-frame (30 fps) of Rick 07 wave f1-30 vs our ARM2 sbs07 (REFERENCE_SHEETS/arm_motion/rick07_wave_frames.jpg, ours_before_wave_frames.jpg), plus 22 reach. One reader, by eye (guidance), consistent with T009/T010.
- ARM2 faults: FK hinge elbow -> sharp corner, forearm dangles; shoulder+elbow rotate at even speed; holds freeze; hand a dot.
- Rick: one smooth curve root->hand (no corner); HAND-LED (line drawn to wherever the hand goes, stretches to reach, bows when close); hand travels on an ARC about the root (07: out sideways f7-8, up f9-13); timing table per frame f5-16 = 0,.10,.30,.45,.60,.70,.80,.87,.92,.96,.98,1 (fast middle, long settle, small overshoot on big moves); MOVING holds (hand drifts/waggles); open spread hand on the wave; head turns/tilts with the gesture.
- ARM3 (lib.py, opt-in L.ARM3=True): 3-point order-3 NURBS hooked to root/bend/hand empties (cannot corner); apose(ch,sx,f,hx,hz,dur,overshoot,hand,bend) keys the hand; baked per frame on ones at finish(): polar arc path (straight + sag when the hand is in front of the body), _EASE3 table, overshoot 7 % on moves > 0.25 m, bow from arc-length conservation (0.6 x, min 0.08 L0 when raised; hanging arm bows toward the body, rule 544), 1-frame drag, moving hold (+-4 mm, open hand +-10 mm), hand card aimed along the end tangent, 'hand_open' textures (arm3_tex.py). Roots from _u_for_hand (s10/s12).
- Clips: REFERENCE_SHEETS/arm_motion/sbs3_07.mp4 (Rick | ours before | ours now), arm3_demo.mp4 (point, chin, shrug, rest).

## 14. ALIVE whole-body layer (owner 18:14-18:15Z: motion is asynchronous across the body, invented per situation, NOT rule-bound; do not re-measure)
STANDING PRINCIPLE (owner): Rick's mannerisms (listener bounce etc.) are made for each moment and rarely reused. We do not copy or tabulate them. Every character in every shot gets secondary motion invented from its intent, varied per character/take, plus hand-placed beats where a joke needs one.
lib.alive(ch,talk=[(f0,f1)],listen=bool,energy,seed,mood) + alive_kick(ch,f,dip,lean,nod); baked in finish() on ones. Rig: root -> sway (lean about the feet) -> body cards + upper (dip) -> head/arms; body cards squash about the feet so knees take the dip and feet stay planted; head = own lagging spring (delta transforms, script keys untouched). Parts = separate damped springs with per-character random stiffness/damping (legs firm, head loose/late) -> asynchronous arrival/overshoot. Drivers: ARM3 gestures (anticipation sink, lift, lean to the working side, late head tilt, free arm answers 2-6 f later with its own small shift), speech beats at random 5-13 f gaps, listening/idle random bounces/weight shifts/nods every 10-48 f, unrelated-frequency breath/sway noise. Scale check on the test: talker dip +-30 mm (~7 % HW), lean +-2 deg, tilt +-4 deg; listener smaller. Test clips REFERENCE_SHEETS/arm_motion/alive_sbs.mp4, alive_takes.mp4 (two seeds).
Note: very dark garments (sailor navy) hide black arm lines drawn over the torso; pick lighter outfits for characters whose hands work in front, or lighten the garment.
