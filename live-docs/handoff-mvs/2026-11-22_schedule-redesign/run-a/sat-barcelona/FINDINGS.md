# Barcelona (sat-barcelona) FINDINGS
Builder notes for the coordinator (single writer of the rulebook, guide, gap report, RESUME and lessons log). Nothing here edits those docs.
Docs read from disk at start (hashes matched the last line of RESUME.md, 10:50 PM CT Nov 23): guide v1.34 a399538a, gap report Z.2 682e53ae, RULES_CONSOLIDATED through 379 + 367c/336b sha 2ca823ba.

## F1. Drew slows down in the last third, so the turn lands early on real audio (script gate / VO)
Script v3 passed the gate on the word-count estimate (turn 70.2 %), but take A/B audio put the turn at 67.9 % because Drew's pace in the last third ran ~8 % slower than in the first two thirds. Re-gated as v4 using the measured per-third pace from takes A/B; take C landed turn 71.9 %, reveal 84.8 %, raw 3.35 w/s, trimmed 3.53 w/s.
Proposed rule: gate estimates for Drew on eleven_v4 should scale the last third by ~0.92 words/sec (or re-gate on the first real take before building). [MEASURED on 3 takes of one script]

## F2. Whisper merges a misspelt name into one token
faster-whisper returned "KansKamper" as one word; beats/caption timing needs a manual split. Any deliberate misspelling or foreign name in a VO should be checked in the words json before beats and captions.

## F3. Rig base for this video
Cape Cod cast.py (thinner ink OUT 23, noodle arms, newspaper prop) + the d5lr4u round 8-10 drawing code (turned torsos, walk v2/v3 legs, front poses) spliced in; lib.py / motion.py / motion_combos.json taken whole from d5lr4u 94946ea (walks v3, rule 367a blob heights) with Cape Cod's skin-tinted neck. Every combo in motion_combos.json is MEASURED or APPROVED; no inferred move is used.

## F4. Props vs combo arms (rule 375)
Walk combos swap BOTH arm cards to walk-arm pose drawings, so a held prop (suitcase) vanishes during a walk. Combos with a 'near' arm use the arm on the `side` given. Builder rule used here: a prop sits in the arm the combo does not touch (near arm = side), or the character has no combo; nobody walks while holding a prop. Worth a lib check (combo() warns when it swaps a prop arm).

## New library items (rule 334)
- boater3d (straw boater, 3/4 tilt; refs Rick #23 f665, f690)
- kit1899 shirt cue (plain lace-up shirt, no badge/stripes/number)
- props: ball (1899 leather football), dumbbell, suitcase, newspaper redraw (masthead + columns)

## F5. d5lr4u cast.py writes only run phase 4 (jog/sprint would fail)
In the d5lr4u main loop the `run_legs(...)` save line sits inside the walk-style loop, so only `blegsrunR4/L4` are ever written; any jog or sprint combo then stops the build on a missing `blegsrunR1`. Fixed here (own `for _ph in 1..4` loop). Any video built from d5lr4u cast.py that uses jog/sprint needs the same fix.

## F6. Rule 336 rig fix was not in the motion-library rig
d5lr4u lib.py still had BSY 0.91 (sheet 0.88 / 1.12 / 3.00 H = short under 336(a)). Ported the DC fix (z0l0eh 09eca41: BSY 1.045, ARM_Q 0.91, GEO pivots, WK, hem narrower than the middle, LW 30, AW 50) and DC's rule 341 unlit ink in card_mat. One change of my own: lib._pose_card scales pose arms by ARM_Q too (DC scales them by BSY, so a pose arm would be 15 % longer than the same character's hanging arm). castcheck now uses the 336(a) build bands and measures from the head DISC centre (the Cape Cod copy measured from the face card centre, so a tall moustache pad made the clerk read 0.80 H torso).

## F7. Prop drawings can be sliced by the arm card's bottom edge
The arm canvas is 900 px tall and noodle() rotates the hand + prop by BEND about a point 330 px down, so a prop drawn below ~860 px, or a wide one tilted by BEND, gets cut flat at the card edge (ball and suitcase were cut in the first pass; the newspaper's lower corner too). Fixed: smaller page, ball/suitcase inside the canvas, suitcase BEND 0 (hangs plumb), and a check that no non-pose arm texture has alpha in its outer 2-3 px rows/columns. Suggest adding that edge check to castcheck.

## F8. Grazing-angle crowd cards read as grey stripes
Crowd cards laid on the stadium tier slope (tilted 36-42 deg) rendered as flat grey bands from pitch level. Upright cards stepped up the tiers + brighter emission + a closer S18 camera (heads stay readable, stands behind) read better; still judged on the next stills.

## F9 (Nov 24, cast gate r3b): head-edge cuts and sky dome edge
- headedge_cc.py on the first full build: 324 sampled frames with a head cut by the frame edge while the body was on screen. Two headnudge passes (x1.15, Cape Cod r5 method) brought it to 36; the second pass only moved standing characters, because a walk-in that starts off frame always trips the probe for a few frames. Open: S09_engA is flagged across 676-780 (9 samples), recheck on the render frames.
- Domes of radius 130-160 m and height 100-110 m show their top edge as a curved line when a low camera looks up (S18). Height 200-230 m pushes the cap out of view.
- A street lamp planted between the S09 camera and the arriving group hid one of them; check structures against every camera path, not only the shot they were placed for.

## F10 (Nov 24, gate review): rendered skin too warm for rule 355, and the grade tint recoloured skin
- Raw rendered face medians (skinprobe_bcn.py + skinraw_bcn.py, head-disc boxes, rule-355 hue/sat/value filter): day exteriors 0.92 / 0.82, interiors 0.86-0.88 / 0.73-0.78, night lamp-lit street and newsroom 0.80-0.82 / 0.65-0.67 (target 0.92 / 0.86). The 255,214,178 texture that hit 0.91/0.84 in Cape Cod does not transfer to warm lamp light.
- The per-shot grade TINT multiplies skin too (DAY 1.03/1.0/0.95 took S03 B/R from 0.75 to 0.70 with sat gain already capped at 1.0). post_bcn.py apply(): skin-mask pixels now skip the tint.
- Fix at render: every head-texture material multiplies its colour by the object's own "skb" colour (Attribute node, Object type). scene_bcn sets skb per shot (SKB_DEFAULT), so one material serves every set; frame keys would not work because dissolve overlaps render the same frame for two shots. Through AgX the first pass reached about half the predicted change ((target/raw)^2.4); pass 2 uses exponent 4.5 on what is left.
- Side effect: the multiplier also tints hats and hair on the head card a little per shot (like a white balance on the head). Ink is untouched (the rule-341 ink mask reads the raw texture).
- Result after pass 2 (S01 pass 4): raw and graded face medians within 0.04 of 0.92 / 0.86 on all 16 shots with faces (REFERENCE_SHEETS/skin_check.jpg, skin_ratios.json). The grade's skin mask now uses the rule-355 definition (hue 2-42 deg, sat < 0.40) down to value 0.25 so dim night faces are covered; the old mask (sat > 0.14) dropped the balanced, paler faces.

## F11 (Nov 24): the grade lifted the unlit ink to bright violet
- With rule 341 unlit ink (INK_RGB 62,36,72) the rendered lines are about 32,12,43. The grade's tone curve scales each pixel by y2/y, which is large for very dark pixels, and the sat gain adds more: graded lines came out 103,10,146 (bright violet, not Rick's dull plum). floor_ only pulled red-crimson lines.
- post_bcn.py apply(): ink pixels (luma under 0.17, B well above 0.75 R) are set to plum 52,32,60 instead of being stretched; graded lines now ~54,20,62.
- The painted ground-shadow blob was plum (40,28,44); the grade turned it into a pink stain on wood floors. Repainted near-neutral 30,25,27 (old file kept in src/cc_orig/).
- Lesson for every video: probe ink and shadow colours on GRADED frames, not only skin.

## F12 (Nov 24, r1 verifiers): what the five-slice check caught that the cast gate and my probes did not
Round 1 (PC render bcn1) failed with render-level criticals, so round 2 is the one re-render rule 365 allows. Reports: /root/bcn/verify/r1/ (audio, text, shots).
- The F11 ink fix was too broad: "dark and B >= 0.75 R" also caught dark greens, so the S19/S20 green kiosk turned into plum/black blobs (10-21 % of the frame). The ink mask now also needs a purple hue (R > G and B > G). Lesson: test a grade change on every set's darkest colours, not only on the colour it targets.
- Bed level std 2.04-2.19 dB (needs 2.3-4.0): the MAP swings were right on paper but the tanh bus and 0.7 s smoothing flatten them. Swing x1.3 gives 2.40-2.61 dB, gap 16.3 dB, ducking r -0.01.
- The Cape Cod stop-time (bed -12 dB for the payoff ding) measured as a 16-18 dB dip and breaks rule 342 [C] (the bed is never lowered for an effect). Removed; do not copy it from music_cc.py.
- Captions: ASR punctuation leaked into cards (rule 212), "two" stayed a word (R11), and "One to nothing" became "1-0." under a board reading 0-1 (reads as a win). Captions now take vo_text punctuation and digits, and the score reads 0-1.
- A crane pull-back (S18) lifts the runners' faces into the caption band. Post fix: a top-anchored 2D push 1.00 -> 1.14 over 1420-1470 keeps faces below the band. Check capprobe on every crane/pull-back shot, not only static ones.
- Two shadow systems (rule 367c): this build still had the character cards casting sun/lamp shadows beside the blobs. scene_bcn now switches visible_shadow off on every mesh in a CHR_ collection before saving (15,392 objects). Belongs in lib.finish for every video.
- Faces covered by nearer heads: 498 frames on headover (S03 pair walking in line, S04 hero over the gym man, S09 arrivals, S10/S12 back row straight behind the front row, S19). A back row only reads when it stands in the gaps AND higher (riser +0.3 m), with front spacing >= 2 head widths. Run headover_cc.py and occprobe.py at the stills stage, not only after render.
- Jog/walk roots keyed to the shot end while the last cycle ended 28 f earlier = slide (rule 373). Loop combos while f < shot end, not while f + cycle <= end.
- Signs cut by the frame edge (rules 64/197/206 [C]): new probe src/signcut_bcn.py (bbox corners of every sign/board card through the shot camera). A medium shot in portrait cannot keep a wide facade sign whole; either the shot is wide enough for the whole sign group (signs compacted to a 4.6 m span) or the action moves away from the signs (S01 moved to the next lamp).
- Props: a small dark rectangle reads as an ID card, not a newspaper; balls on a bar read as dots, not a dumbbell. Redrawn as a folded broadsheet hanging by its top edge and an iron bar with stacked grey plates.
- A 6-frame camera move between two framings (S15 1220-1226) is a whip pan; key the old framing to f-1 so it is a clean hard cut.

## F13. Round 3 (bcn3, Nov 25) and the fix package bcn3s
- r2 criticals fixed in r3 and confirmed by verifiers: black boxes fixed at the source (press block iron lighter, kiosk interior wall card), S12 bars out of the walkway, kiosk green kept (floor_ green protect), camera moving share 82.7 -> 87.2 %.
- Rule 345 [C] is concrete, and a three-quarter restage alone does not meet it: a group shot needs one character within about 2 m (head 28-36 % W) and the rest 1 m+ behind; a frontal table becomes a high three-quarter view (about 2.4 m up, 35-40 deg off axis) with the speaker in front. Read the rule's numbers before restaging. In portrait at eye level all heads sit on the horizon line, so a row in depth still reads as a line-up; raising the camera is what separates near and far heads vertically.
- Keep the foreground head under the caption band (baseline 0.717 H from the top): with a high camera and the front character about 1.3-1.7 m away, the head centre lands at v 0.13-0.20 from the bottom. Probe: tmp/headuv.py (head u, v and width per character per frame).
- A slow 0.02 % W/f drift reads as a still camera (K1/318). A camera arcing around a near foreground character gives clear parallax at a small move.
- S15 had a critical no verifier saw in r1/r2: seen from beside the goal, the ball landed on the keeper's arm and rested in front of him. The goal never went in. Check the payoff of every action beat (ball in the net, door shut, etc.) frame by frame from the shot camera; a side-on camera to a goal line cannot show "in".
- Post, rule 369: the r6 "deep crimson fill to plum" branch (from Cape Cod) turned a dark red kiosk roof plum, and the darks-to-plum floor needs a saturated-warm exception as well as the green one. A garment can still pass the colour-move check yet be 50 % hot orange after the grade, so warm pixels over sat 0.72 are capped (hotcap).
- A scripted edit put a comment before the rest of a list and the build failed (rule 348). Run ast.parse after every edit and read the build log for "Error" before trusting stills.
- Using the r2 test frames, the probes missed a lamp bulb sitting on sign lettering; signcut only checks the frame edge. Look at every sign on the stills.

## F14 (Nov 25, r3s -> r3t package)
- The shared CONSTANT-keys helper `onone()` (from Cape Cod scene_cc.py) set CONSTANT interpolation on curves keyed only at a few frames, so props moved in steps (S15 ball). The fix bakes every frame from the curve first, then sets CONSTANT. Trace any keyed prop's screen path frame by frame (tmp/ballt.py) before packing.
- A per-shot skin balance can't fix one character: the S10/S12 hero sat off band while the group was in band. Give the hero their own per-object `skb`.
- A garment that is too hot after the grade is cheaper to fix in the source (HueSaturation 0.84 on the S19 vest) than with more grade branches. Check that the garment still reads as the same outfit in every shot where it appears.
- In a high three-quarter view, standing characters placed over a bench stand "inside" it. Hide the bench for that span (rule 372).
- If you move a camera closer to raise head size, check the whole animation: the cheering hero's chin went under the frame bottom at the end of S12. A tilt down timed with the cheer fixed it. headuv.py gives head u/v/w per frame.
- The low-res stills script shows pale blocks behind the S12 group, both in the r3s stills and in the r3t stills. The real PC render of r3s had none, so it is a preview artefact. Compare against a real clip before you chase it.
