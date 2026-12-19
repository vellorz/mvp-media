# FM2 face2: every face rebuilt from labelled parts, checked on the final card, moved like Rick
Dec 8 2026, faces thread. Grade: the drawing parts are Rick-traced (neutral brow and lid-dot eye) or drawn to Rick's types; the motion numbers are FM1 (27 shots, 9 videos) + G151 (GUIDANCE).

## 1. Why the owner saw doubled brows, missing brows, extra mouths, no face
The old cards (faces152 on top of auto-traced Rick faces) were traced from whole Rick frames, many of them angled, then patched in layers (raise, thicken, clear brows, hair16, glasses16). A trace has no idea which blob is a brow, an eye or a mouth, so:
- a raised brow plus a hair-edge fragment became "2 pairs of brows" (nervous, cheesy grin);
- a brow hidden by Rick's hat or hair in the source frame came out missing (blink, sad tilt);
- a chin line or a tear from the source frame came out as an "extra mouth" (sad tilt);
- a brow-clearing pass deleted most of a face whose brows sat where it expected hair (queasy, "no face").
The raw-trace parser (parse2.py) confirms it: 39 of the 76 traces fail the simple count "one brow per side, two eyes, one mouth, nothing stray".

## 2. face2 (gap-audit/kit/face2/face2.py)
Every expression is now BUILT from labelled parts, so the counts are right by construction:
- brows: browL, browR from Rick's traced neutral brow, bent/rotated per mood (flat, arch, high, raised, angry, sad, worried, lowflat, V; 'none' only where Rick draws none);
- eyes: eyeL, eyeR from Rick's lid-dot eye, or Rick's drawn types (dot, ring, happy arc, closed sag, squeeze chevron, star, spiral);
- mouth: the face's own Rick-traced mouth (largest dark part below the eyes, with touching pieces), or a drawn Rick mouth (tick, line, smile, small smile, frown, o, O, D, wavy).
A spec table (89 keys) says which parts each expression uses. Motion parameters on every part: open_ (half lids), look (x,y), bdy (brow dip/raise), brot, browL/browR, mouth size/offset, and a per-part mix (mouth of one face, brows of another) for Rick's staggered swaps.
Fixes decided on the whole face, after hair, hats and facial hair are on:
- clear_hair: a brow under the hair or a hat brim moves down (margin 16 px) as far as it has room above its eye;
- feat_drop: a character with a very low fringe (singer, bowl cut) has his whole feature group lowered ONE constant amount (worst raised-brow face), so raised brows show and the face never jumps between expressions;
- mouth_floor: a moustache always sits above the mouth, never on it (outfit moustaches and drawn ones);
- chin_clear: a mouth never touches the chin outline (lifted, then shrunk to at most 0.6).

## 3. The checker (qa.py), run on the FINAL cards
For every face of every character it renders the full card, a blank card with the same geometry (every part painted skin, so moustaches and ex tokens sit exactly where they do in the full card), and each part alone. It fails a face when:
- a part is EMPTY (a brow, eye or mouth that should be there is not);
- a part is hidden (brows < 60 % visible, eyes and mouth < 85 %) by hair, a hat, glasses or facial hair;
- anything stray (> 120 px of ink that belongs to no part: a second brow pair, an extra mouth, a leftover fragment);
- touch: the mouth touches an eye, or a brow touches its own eye;
- edge: any feature ink comes within 6 px of the head outline or the hair edge.
Its own false alarms were found and removed by looking at the failing cards (moustache placement moved with the mouth in the old blank card).

## 4. Results
Final-card check, Dec 8 ~06:15Z (code r31vd4 816f453):
- FRONT (@F), all 18 non-glasses characters, 1,148 faces: 0 real faults. Borderline, accepted: cry-laugh tear tips touch the squeezed eye on kidS/womanS (Rick's tears start at the eye corner), one tall grin on guestM 5 px under his moustache, emperor crazy-wink 1 px from the outline. Looked at full size: every character's front sheet (fm2/*.jpg) and the owner's named faces across 8 characters (fm2/owner_fixed_faces.jpg).
- 3/4 (@L2 / @R2): NOT READY. 18 of 18 L2 groups and 5 of 18 R2 groups checked; real faults (fm2/l2_faults.jpg): wide mouths (beam_open, cheesy_grin, grins) reach the head outline or the hair edge because the turned feature group slides sideways but mouths keep their front width; brows touch hair edges (the hairline is measured on the FRONT card only); side_eye's mouth breaks up at L2/R2 (21 % hidden) on every character; singerM proud and guestM smug grin mouths touch the eyes; crazy_wink mouth touches the wink eye. Fix next: run clear_hair / chin_clear / eye-gap with the turned card's own hairline and outline, and narrow mouths at turned angles (Rick's 3/4 mouths are narrower). L3/R3 not checked.
- Moustaches: emperor's drawn moustache now has room between eyes and mouth (mouth floor eye bottom + 150 - gap, moustache fit gap +20); recheck tsar (banned 'sideburns', 333b) and emperor at L2/R2.

## 5. Motion (gap-audit/kit/face2/facemotion.py)
facemotion.plan(beats, f0, f1, words) turns the builder's story beats (frame, expression) into a per-frame face (key + part parameters) plus a head channel:
- swaps 70 % blink-swap (lead part 1 f early, half, closed 1-2 f with the new mouth, new eyes half, new face), 20 % drawn morph over 5-10 f, 10 % pop on a stressed word; squint progressions into suspicious faces;
- lid closures about 0.95 per second all through a line (not only at line starts and ends), shape half 1 / closed 1-2 / half 1; brows dip on closed frames and ease back over 4 f;
- talking: a new mouth on 50-75 % of talk frames on ones and twos from 4-6 drawings, never A-B-A-B, a small closed mouth at phrase ends; brows rise 0.03-0.06 hw on stressed words;
- head: idle sway 0.005-0.02 hw per frame changing direction every 20-40 f, a small bob on stressed words.
Test clip (6 s, 2D cards on a plain floor, beside Rick #04 and #22): drawing changes on 61 % of the talker's frames (Rick talking about 50 %), 11 % of the listener's (Rick listeners 15-45 %), closures 1.0 and 0.67 per second (Rick 0.94). The listener is a little too still; raise listener blinks and add listener nods next.
Blink rate check (30 s plans, 6 seeds): talkers 0.93-0.97 closures/s, listeners 0.87 (factor 0.9). Not covered yet: the camera drift and push-ins that give Rick's faces 70 % of their on-screen motion are the builder's camera (rules 634 and the G148 easing), not this kit.

## 6. Proposed rule (sent to the gap thread, which owns RULES_CONSOLIDATED.md)
Approved by the owner as RULE 636 (05:20Z Dec 8; rulebook tkrtgf 2d70eeb, sha 8cb27b58). Text in RULES_CONSOLIDATED.md.
