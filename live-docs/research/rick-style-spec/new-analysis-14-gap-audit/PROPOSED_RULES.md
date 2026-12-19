# Proposed rules from the Dec 6 gap audit (NOT in the rulebook: owner approves first)
Numbers are provisional (P1..). On approval they become 559+ (check RULES_CONSOLIDATED.md highest number first). Each rule names its gate, so a builder can prove it before the owner sees anything.

P1 Sets (G1, G2). Every set is built from stylised-realistic 3D: CC0 PBR or own-built surfaces, real 3D grass/trees where outdoors, an HDRI cloud sky, a warm sun. Near the lens use big calm shapes (slabs, asphalt, planks) with thin dark joints; photo-scan detail only on walls/roofs at distance. No procedural grit on top of PBR. Gate: style-frame texture (non-edge mean |Laplacian| at 540x960 after jpeg q60) 3.6-5.7 and edge density 0.047-0.093 (Rick p10-p90).
P2 Grade (G3, G4, G16). View transform Standard, look Medium High Contrast (not AgX), saturation 1.05-1.12; whites clip: sky/cloud and heads reach p98 luma >= 0.98. Gate per video: luma 0.51-0.69, p98 >= 0.98, colourfulness 54-84, p2 0.12-0.24.
P3 Head colour (G17). Face discs read near-white with a faint pink after grade, target (253, 244, 243), never grey or beige (skin-toned faces only where the character is drawn skin-toned). Gate: heads.py median within 8 per channel.
P4 Empty and dark frames (G5, G6). At most 5 % of frames below 0.02 edge density, at most 2 % below 0.25 luma; night scenes are deep saturated blue with warm windows, never murky.
P5 Cut rate (G7, G9). 2.5-3.5 joins per 10 s (dissolves included), median scene ~2.8 s, set by the narration: cut on a sentence onset (35 %), a key noun's onset (37 %) or a clause (16 %); a sentence under 2 s gets no cut; a sentence over 5 s gets one cut on its second noun. The owner's withdrawn scene-count floor stays withdrawn: this is a band, not a target.
P6 Camera energy (G8). Camera moving on 16-41 % of frames and fast (> 1.25 % frame width per frame) on 1-12 %; most shots a slow drift or push; 1-3 fast moves per video on story hits, each with a whoosh. Amends kinetic rules 384-396 where they ask for more. Gate: kineticcheck bands.
P7 Picture = narration (G9, G10). Beat table before any build: every VO phrase -> what is on screen. An abstract line is shown by one of four devices: a diegetic sign/prop with the words in the world (kit/signs.py), a cutaway diagram, a character reaction, or a POV shot.
P8 Captions (G11). Poppins Bold (OFL), white fill, crisp black stroke 0.0072 W, no halo, no box, no drop shadow; x-height 0.0205 H; centre y 0.703 H; one word per card, two only if <= 7 characters together. Module kit/captions_rick.py; gate captions.py + capxh.py on stills.
P9 Framing (G12). Over a video the biggest head per frame spans p50 ~0.22 W, p75 ~0.29 W, p90 ~0.35 W (Rick); head centres median ~0.44 H. Cameras sit low (lens 0.7-1.1 m, level or slightly up), so a quarter of frames are close or medium-close. Gate: heads.py distribution.
P10 Sound (G15, G19). On the demucs stem probe (scripts/audio_stats.py): voice 18-21 dB above the bed on speech frames; bed 50-67 % of energy below 250 Hz and 1-2 % above 4 kHz; bed tempo 100-135 BPM; 6.5-8 strong effect hits per 10 s; bed swing 8-14.5 dB; -14 LUFS with LRA <= 3.2 LU. Gate: audio_stats.py on the final mix before Gate 2.
P11 Shot mix (G18). Over a video, roughly: ~25 % face close-ups, ~20 % inserts with no character (the prop or place being named), ~25 % frames with readable in-world text (signs, labels, boards), the rest character mediums/wides; a top-down diagram or map where the narration explains a system. Gate: shot list tags counted before the build (beat table), heads.py on the animatic.

Amendment A1 (G20, 11:40Z): Rick's newest five (Nov 2026) are darker and denser than his 24-video median. Pending the owner's card: P2/P4/P5/P6 gate on the 24-video band but AIM at the newest-5 medians (luma ~0.53, colourfulness ~54, edges ~0.09, texture ~5.4, fast camera ~8 %, whites still >= 0.98). Joins: older Rick = ~8 f dissolves (4-16 f); newest = mostly hard cuts; choose per the card (recommended: mostly hard cuts on story beats, 8 f dissolves for time/place shifts).
P12 Depth of field (G21). Every shot with a character focuses on the speaker and softens the background to about a third of the subject's sharpness (top/centre sharpness ratio median 0.25-0.40 per video; guidance proxy).

DECIDED by owner 13:35Z Dec 6 (card): AIM at Rick's newest-five medians, GATE on the 24-video band. A1 applies to P2/P4/P5/P6 targets.

# PT1-PT3 (Dec 6 15:50Z, from Antigravity T012, see FINDINGS G28) - APPROVED 18:39Z Dec 6 = rules 582-585
- PT1 Size band: the main character's median height is 0.33-0.56 of frame height. About 1 shot in 5 may be a tiny scale beat under 0.15 H, but only briefly, and the next shot or a zoom lands at 0.35 or more. A narration beat about a person is never held below 0.15.
- PT2 Hands at the hip or higher while talking or idle. A hand on the thigh, knee or foot is a fault (probe4 HAND_LOW).
- PT3 A gesture lands on its meaning word (verb, noun or stressed word), within +-3 f of the word start.

# PO1 (Dec 6 18:05Z, FINDINGS G32) - APPROVED 18:39Z Dec 6 = rules 582-585
- PO1 Open space: about 3 shots in 4 show open space (sky >= 5 % of frame, or a horizon / vanishing lines); interiors about a quarter of shots and still show depth (window/doorway to outside, or the room seen corner to corner); no flat wall filling the frame behind a character except brief close-ups. Probe: scripts/skyshare.py (Rick frames-with-sky median .76, sky share .13).

# PA1, PC1, PN1 (Dec 6 18:30Z, FINDINGS G34 from Antigravity T011) - APPROVED 18:39Z Dec 6 = rules 582-585
- PA1 Reach: point/wave/present/reach arms extend to 0.90-1.05x the relaxed arm length (nearly straight, soft C kept); never past 1.10x (Rick max 1.09x). Ours max 0.78x in all 21 rvk4c shots.
- PC1 Pitch billboard: when the camera looks down/up > ~20 deg at a character, the card also tilts toward the lens so heads stay round (Rick H/W .88-.95 in 45-70 deg cranes).
- PN1 Long scenes: a scene > 5.5 s carries a continuous camera move and 2-4 action beats on its key words; mid-clause cuts onto the reveal word are allowed (36 % of Rick's cuts).

# PS1-PS3, PM1 (Dec 6 18:50Z, G35) - APPROVED 19:46Z = rules 586-589
- PS1 SFX density: 4-5.5 clear, nameable SFX per 10 s, each on a picture event (100 %), most also on the key word (~85 %); a join gets a whoosh only when the camera or a prop moves through it (Rick ~15 % of events on cuts). Replaces "a whoosh on every join" habits.
- PS2 Ambience bed: a continuous location ambience (wind, harbour, room tone, crowd) under the music in every scene, switching instantly at location/time cuts.
- PS3 Music swaps: switch to a new music cue instantly on a major tone/time cut (1-3 per video); full music silence only on a physical shock beat. 396a dips stay.
- PM1 Painted surfaces and sky: no photo PBR on ground/walls near the lens and no photo sky visible to the camera; skies are a two-tone gradient with painted clouds (HDRI may still light the scene). Our rickify v8 will do this automatically.
- PF2a (Dec 6 19:30Z, G37, T014 second measurer) - HELD: rule 574 swap weights -> ~1/2 under a blink, ~1/3 hard pop (shock/reaction swaps always pop), ~1/6-1/5 one in-between; blink band 0.5-0.8/s (busy beats high).
- PMu1, PMu2 (Dec 6 20:05Z, G39) - APPROVED 20:06Z = rules 590-591: PMu1 bed harmony 8-15 distinct chords per video (scripts/harm.py), changes ~every 1-2 s, no single 3-chord loop; PMu2 at least one music cue swap (new key/tempo/instrument set) per video, keyseg.py tempo-steady share <= 0.65 (Rick 0.05-0.65; ours 0.56-0.98).
- PX1 (Dec 6 20:35Z, G41, T015) - HELD: impact FX 3D volumetric/particles on ones; 2D flat only for emotion marks (pop 1 f, hold ~1 s on the temple); 1-3 FX per 10 s; emotion marks on ~1 featured face in 5; smears <= 1 per video (amends 422).

## 2026-12-06 20:34Z: outline card ("Follow the newest five") and PX1 APPROVED -> rules 592 (characters-only ink) and 593 (3D impact FX on ones; amends 422). Text RULES_592-593.md, tkrtgf 8de8103.

## PP1-PP3 (props round 2, G42; proposed 2026-12-06 ~20:55Z, guidance until T018)
PP1 HERO PROP AND INSERTS. Each video names one hero prop (the story's key object). It appears in about 35-50 % of shots, and about 1 shot in 6 (2-4 per video) is an INSERT on it or another narrated object: prop large and centred, no character or only a hand, designed graphics on it (label, numbers, screen), landing on the word that names it, held >= 1.0 s (rule 78). Beat table column "insert".
PP2 VISIBLE LIT PRACTICALS. About half of shots show a lit practical source (lantern, candle, lamp, fire, torch, tube fixture, glowing window/screen) that actually lights the scene: warm pool on nearby surfaces, slight bloom; interiors with windows get a light shaft. Extends 478(b) with a density. Probe: count shots with an emissive object in frame > 0.2 % of pixels.
PP3 2D DECALS ON 3D SURFACES. Impacts leave a 2D crack decal on the floor/wall; rooms carry a few hand-made marks (taped paper signs, sticky notes, tally marks, handwritten numbers) on about 1 shot in 5.

## 2026-12-06 20:50Z: PP1-PP3 APPROVED -> rules 594-596 (RULES_594-596.md).

## PV1 (G43; proposed 2026-12-06 ~21:00Z)
PV1 CONTINUOUS NARRATION. In the final VO, at most 4 silences of >= 250 ms per video (scripts/gaps.py, demucs vocals, 22 dB under p90; Rick 0-4, ours 7-29). Tighten pauses on the RAW take first (kit/votight.py: sentence ends ~0.22 s, others ~0.15 s), THEN time-stretch to length, so the tempo stays near 1.0-1.08 (no 1.19x speed-ups). Shock/punchline beats may keep one longer pause (counts toward the 4). Amends 453 (its dip-based breath count stays) and 339.

## 2026-12-06 20:53Z: PV1 APPROVED -> rule 597 (RULES_597.md).

## PV2 (G44; proposed 2026-12-06 ~21:00Z)
PV2 EVEN NARRATION LEVEL. The VO's voiced-frame level std is 2.5-3.8 dB (scripts/pitch.py on the final mix's demucs vocals; Rick 2.7-3.5, ours 5.2-7.0). Compress the tightened take (kit/votight.py --comp: thr -28 dB, ratio 6, 3/60 ms, +9 dB, limiter 0.9) before mixing; 571/586 mix levels then apply as before.

## 2026-12-06 20:54Z: PV2 APPROVED -> rule 598 (RULES_598.md).

## PC2 (G45; proposed 2026-12-06 ~21:15Z) -- APPROVED 22:16Z = RULE 603 (with addendum e-f)
PC2 CHARACTER INK, OUTLINE AND HAIR AT RENDER. (a) One character outline, 0.05-0.065 head width per side at render (Rick 0.057; ours 0.098): either the card outline or the compositor ring, never both stacked; (b) ink colour near-neutral warm dark, rendered (30-45, 22-30, 25-35) (Rick (36,25,30)): card K and comp ring set to sRGB (36,25,30); (c) hair is its own colour per character from Rick's frame (dark brown/black-brown default (51,38,41), range (41,34,35)-(68,51,48); blond/red/grey where his character has it) with a soft highlight, outlined in ink, never filled with ink; (d) head fill renders L 95-98, not clipped (Rick (253,244,243), G17). Gate: scripts/charmeas_side.py + hair.py on style stills.

## PK1-PK3 (G46; proposed 2026-12-06 ~21:20Z) -- APPROVED 21:21Z = RULES 599-601
PK1 COLOURFUL GROUND. Floors and ground carry colour like the rest of the frame: bottom-third median chroma within 6 of the top third (Rick 17-27 vs 18-28; ours 9-14 under 26-33). Ground materials: warm wood, dirt, grass, coloured tile or painted stone, never a grey slab (rickify slab keeps the set's own hue at chroma >= 15).
PK2 TOP FALLOFF. The top of the frame is 8-15 L darker than the band at 27-30 % height (Rick -9/-14): deeper sky at the zenith, ceilings and upper walls fall off. Grade: soft multiplicative top falloff ~20 % at the edge, gone by ~32 % H, when the set does not already do it. Upper-frame clutter (scripts/colstats topresid) <= 12.
PK3 SHADOW TINT. Shadows (L < 35) near neutral to cool: Lab a 3-14, b -7..+2 (Rick); never orange (ours a 16, b +7). Highlights stay warm (b +8..+11). Fill light slightly cool, key warm.

## PE1 (G48, Dec 6 21:30Z; guidance, one measurer) EXPRESSION MIX AND FLASH REACTIONS -- APPROVED 21:36Z = RULE 602
(a) Per video the main character shows 6-12 distinct faces (Rick 4-12, median 8.5); the library stays large (502's 30+ per featured character is the pool, not what one video shows).
(b) Over the main character's readable time aim near Rick's family mix: happy ~40 %, neutral/deadpan ~20 %, sad/worried ~18 %, angry/annoyed ~9 %, shock/scared ~9 %, "other" (thinking, determined, skeptical, sleepy) at most ~10 %. The story beat decides each face; the mix is checked after (faces_rick.mix_report on the build's faces() keys, printed at the shot list).
(c) About 1 change in 5 is a 3-8 f flash reaction (a shock or wince that snaps back); most changes happen inside a shot, about 1 in 5 on a cut.
(d) Amends 577: one or two holds per video may run to ~4.5 s (Rick median longest hold 2.65 s, max 4.7 s) while blinks and mouth stay live.
(e) Side characters react mid-shot in about 40 % of shots where their face reads.

## PC2 addendum (G49b, Dec 6 21:35Z)
(e) Faces are shaded cream, not paper white: head fill L 95-98 never clipped, with a soft ramp of about 7-9 L across the head from the lit side (Rick spread 8.6-9.4 L; ours rvk4c 4.3 with 85 % clipped). Kit rickify RK_HEADRAMP=1 (to be folded into lib.card_mat after the gapkit test). Probe scripts/headshade.py.
(f) Ground keeps a gentle light falloff (Rick only 20-23 % of bottom-third tiles are flat; calm slabs alone gave 46 %).

## PA2 (G52-G53, Dec 7 00:40Z; Antigravity T022 MEASURED) RICK'S BODY ANGLES AND ANGLED OUTFITS -- APPROVED 00:53Z = RULE 605
(a) About half of character screen time uses a 3/4 BODY (Rick 52 %) with the HEAD kept front (0-15 deg) on most of them (88 %); front bodies ~40 %; back/side rare.
(b) Every character has its own drawn 3/4 torso card (left; right = mirror unless asymmetric): same width as the front card (never narrowed), centre line at u ~0.28 / 0.72 (0.10-0.34), near panel 2-8x the far panel, far pockets gone, near details full size, belts straight with the buckle on the centre line, patterns flat and straight, back-side shading band 20-35 % of the width, convex chest/belly on the facing side. cast.py turn_top's cylinder warp is retired for 3/4 (kept only as a fallback for back views).
(c) Outfits are traced per view: the front card from a FRONT frame of that Rick character, the 3/4 card from his 3/4 frame; never paste details traced from an angled frame onto a front card (owner Dec 6 22:35Z). Re-trace office, oldrail, railman, glassesguy, bandana, suitguy, blondbun (G52).
(d) Feet on 3/4 point the facing way; body turns are a 1-2 f swap or a 3-4 f rotation on an action beat, not a camera move.
(e) Gate: a cast sheet with each character's front and 3/4 cards beside Rick frames of the same character and view; probe the centre line u and the width ratio.

## PB1 (Dec 7 02:05Z, G56, owner-reported) BACK OF HEAD ONLY ON A BACK BODY
A blank back-of-head card may show only while the character's torso is a back or 3/4-back card (Rick #04 f349). A front-facing body always shows a face: a look-away uses a 3/4 or profile face. Back cards are drawn from behind (hair mass lower, bun centred, hat from behind). Gate: kit/backhead.py BACKHEAD_GATE PASS (0 frames) on every built blend. Status: APPROVED 2026-12-07 02:01Z = RULE 606.

## PL1 (Dec 7 04:45Z, G59) LIMBS AND HANDS AT RICK'S WEIGHT
Arms and legs are one dark stroke 0.055-0.065 head width (Rick #13 t6.0: arm 0.054-0.060, legs 0.055-0.057; #05 legs 0.058); amends rule 551's 3.7 % arm stroke and enforces 438a on legs. Hands are solid dark mittens 0.09-0.12 HW; fingers only when gripping or presenting a prop, never an empty spiky claw. Gate: limb sheet at a 200 px head beside Rick #13 t6.0 / #03 t16.6. Status: APPROVED 2026-12-07 05:24Z = RULE 607.

## PM1 (Dec 7 05:50Z, G61) [APPROVED 05:48Z = RULE 608] HOLD STILL, THEN MOVE BIG
Between actions a character holds still (only the face, blinks and talk move). No continuous breath/sway noise, no idle fidget kicks and no pendulum arms (lib.alive off, or energy noise 0 and fidget False). Gate: charmotion.py on the animatic: still >= 15 % (Rick 15-43), slow <= 46 %, big >= 8 %.

## PM2 (G61) [APPROVED = RULE 609] ACT THE VERB WITH THE WHOLE BODY
Every narrated physical verb whose subject is on screen is acted literally by that subject on the word (start within -0.3..+0.7 s): a person with a whole-body pose (lean 25-75 deg about the hip, crouch, lunge, sneak, bend to the floor, sit, lie, dive, swing), a vehicle or prop by its own motion. The beat table gets a VERB column (word time, who, pose) and the animatic is checked against it. Target >= 90 % acted (Rick #25 16/17).

## PM3 (G61) [APPROVED = RULE 610] FULL-BODY POSE LIBRARY
Leg cards crouch, lunge, sneak, wide, squat, kneel, sit, lie (drawn like cast.run_legs, feet row lifted by D and the whole body lowered by D) plus torso lean up to 75 deg on the split rig, arms that reach the prop or the floor. Each pose shown beside a Rick frame before first use (rule 330).

## PL2 (Dec 7 06:35Z, G63) FEW PLACES, ONE HUB SET [APPROVED 05:58Z = RULE 611]
A video uses about 5-8 distinct places (Rick 5-10). One hub set carries 40-60 % of the runtime, shown from several angles (wide, close, over the shoulder, top, insert) and returned to at least twice. Inserts and flash-cuts (a year board, a map) don't count as places. The shot count stays near Rick's 4-4.5 per 10 s; the change is that most joins become angle cuts inside a place. Gate: the shot list names each shot's place; the hub share is >= 40 %, there are <= 8 places, and rickcheck palette-jump cuts are <= 2.6 per 10 s.

## PG1 (Dec 7 06:40Z, G64) FOUR ACTION MODES [APPROVED 06:45Z = RULE 612]
Every narrated physical verb in the beat table gets one of Rick's four modes and is built with that mode's recipe (motion/G64_ACTION_GRAMMAR.md):
- M1 SNAP+HOLD: the new pose or state appears in 1-3 f, hidden by a push or dissolve, then held dead still >= 0.5 s (sit, feet up, point, crept, coat off, dive-vanish, climbs out). Share 6/32.
- M2 PHRASED HIT/REACH: ~0.3 s wind-up or walk-in, contact, overshoot held 0.2-0.5 s, ~0.3 s recovery, still hold (grab, dig, slap, swing, smash, pick-up). Share 7/32.
- M3 TRAVEL: a continuous path or arc with the body tilted 15-40 deg along it, camera riding the mover or the prop (walk, rope swing, drag, push, thrown, slip, toss, fall). Share 11/32.
- M4 CAMERA/FX STAGED: bodies still, faces swap, the camera does the verb (crane to the target, pan along a point line, crash zoom), props pop on their nouns (point at, catch, look, choose). Share 8/32.
Abstract or generic verbs (choose, "you can pick", "is pushed in") are never acted by a body; show the new state. Amends 609's "literally" to "by its mode". Beat table: VERB column gets a MODE column.

## PG2 (G64) TIMING TO THE WORD [APPROVED = RULE 613]
Offsets are from the verb word's onset:
- Shot change: -0.3..+0.1 s.
- Snaps: -0.1..0 s.
- Hit/grab contact: 0..+0.4 s, median +0.25 s, with the wind-up starting 0.1-0.4 s before contact.
- Object/vehicle impacts: 0..+0.1 s.
- Face reactions: about +0.1 s.
- The held END pose lands on the word that names the end state ("over his HEAD"), not on the verb.
Gate: the beat table lists the contact/end frame per verb; a frame probe checks it within +-3 f.

## PG3 (G64) RICK BODY RECIPES [APPROVED = RULE 614]
- Lower through the knees, not the waist: lean 20-26 deg, knees fold forward, heels lift onto tip-toe, and the far knee goes to the floor for floor pick-ups.
- Effort against a load: push at 35-45 deg with straight arms; drag leaning back about 15 deg.
- Hit received: flinch back about 15 deg with squeezed eyes, held.
- Falls: rigid whole-body rotation about the contact point, about 0.3 s, accelerating, no anticipation. A thrown body is the same rotation in the air plus landing dust.
- Throws: the thrower faces the target. In small tosses only the prop flies.
- Startle: a 0.1-0.2 s hop. A dive is that hop plus vanishing behind cover, leaving a prop flying.
- Anger: stomp toward the lens with FX and a dutch roll.
- Point: a straight-arm snap, held, with no lean.
- Movers come toward or pass the lens on diagonals.
- Creep: long planted steps, hands clasped, a small bob, and a ~6 f startled hold before the first step.
New moves are inferred from the closest recipe and labelled.

## PG4 (G64) CAMERA COUPLED TO THE ACTION [APPROVED = RULE 615]
- A push-in starts 0.3-0.6 s before the verb.
- The big camera move goes to the AFTERMATH or payoff (follow the flying prop, crane after the slap, glide to the gag), not to the hit itself.
- A crash zoom takes about 4 f, on a punchline.
- Attention verbs (point, look): the camera travels along the line to the target.
- Travel verbs: the camera rides with the mover or the prop.

## Round G71-G72 (2026-12-07 ~11:15Z) -> RULES 616-621 [APPROVED 17:20Z, rulebook tkrtgf 65445fc]
- 616 (PT71a) HEAD TURN TO THE BACK: blink + dip 2 f, then 3 sphere in-betweens on ones (45/70/100 deg; the face slides to the far edge while the back of the head wipes in), then a snap to the back. The torso swaps on the last frame; the hat card does not turn. Kit turn71/sphere.py. Evidence #11 8.5 s, #13 0.7 s.
- 617 (PT71b) BACK OF HEAD SHOWS THE HAIR: haired characters seen from behind show the hair colour to a style line (crop ~45 %, full/bob/bun the whole back with a rounded nape, gloss arc, no ink on the edge). Bald or hatted = plain disc. Amends the cast.py round-6 note and rule 606's blank back head. Kit back71. Evidence #11, #12, #19, #01 vs #04, #23.
- 618 (PT71c) SIT AND STAND TIMING: sit/flop = face cue 1 f before, drop 2-3 f on ones, lean back 15-40 deg, settle 1-2 f, dead hold. Stand = 3-4 f when startled or eager (1 f overshoot), ~6 f calm (forward then up). The head keeps ~1/2 of the body lean. Kit sit71. Evidence #13 56.4 s, #02 48-50 s, #14 18.3 s, #13 17.0 s.
- 619 (PT71d) TOOL HIT: raise 4-5 f eased; a moving wind-up hold of at least 6 f with prop wobble and an anticipation face; ONE swing frame; contact on the verb word with the FX burst the same frame; lean 0-20 deg toward the target; hold at least 5 f, then the face goes deadpan. Evidence #05 0.0 s, #23 25.7 s.
- 620 WALKER ARMS AND HATS (owner 08:49-08:51Z, written as a rule): on a side or 3/4 walker the far arm is behind the torso and shows only its forearm/hand on the forward swing. Hats are separate cards on the head pivot, 1.1-1.4 D wide, band near the brows, with drag follow-through (omega 1.2, zeta 0.8) and a world tilt of ~+8 deg that ignores the body lean. Kits walk66, hatkit.
- 621 COPY OUTFITS EXACTLY (owner 08:50-08:51Z, written as a rule): every uniform, hat and worn accessory is traced from a Rick FRONT frame of the same role (kits outfits70, hatkit, acc72; rule 605 per-view). A role with no Rick reference is built from the G70 part vocabulary (peaked cap, gold button column, chest star, belt + buckle, pocket flaps, epaulettes, sash, lanyard, name badge) and labelled inferred.

## Round G75 (Dec 7 2026 ~10:10Z) - RULE 623 APPROVED 17:21Z
623 (PG5) GESTURE TIMING. An arm gesture rises on ones in 3 f (energetic) or 5-6 f (calm, showing a prop), starting within -3..+3 f of its word; the face swaps on the word or at the end of the rise. The end pose then holds, arms still, while the face keeps acting. Arms return in 2-3 f on the next phrase, or the cut takes the pose; no fixed-length auto-return (lib combos' final 'hang' moves to the next phrase start from the beat table). Contact gestures (hand to hat, take, give) run in 3 f blocks: reach, contact hold, act, result on the word. Startles keep their 1 f pops (614). Shrug = straight arms out-down, hands ~1 HW from centre at belt height. Evidence G75_GESTURES.md (6 Rick gestures traced at 30 fps, #06/#09/#13/#11/#08), clip characters/g75_shrug_v2_vs_rick.mp4.

## Round G78 (Dec 7 ~10:40Z, motion/G78_STARTLE_CELEBRATE.md) - RULES 624-625 APPROVED 17:24Z
- 624 (PS1) STARTLE: the face swaps 1-2 f before the body; the body pops with ONE in-between and lands on the word onset (+-1 f); then it freezes (no landing squash, no face cycling) until the cut, a dissolve or the next phrase; a sweat drop appears on the pose frame; a worn hat leaves the head on a big startle or a hit and flies off spinning ~11-15 deg/f, in frame ~10-17 f; group startles stagger 3-4 f; mild startles are face-only. Retunes the approved startle_recoil combo.
- 625 (PS2) CHEER/LAUGH: the face leads by 3-6 f, a 2 f dip, arms rise with one in-between, the end pose lands ~2 f before the payoff word and holds (seconds) with a small bounce every 3-4 f; no automatic return. Retunes victory_up.
Evidence: #03, #25 x2, #16, #05, #07, #15, #11, #23, #21. Test clip characters/g78_startle_v1_vs_rick.mp4.

## Candidates G85-G86 (not carded, Dec 7 ~11:30Z)
- PS3 strain_hold: effort verbs cut/dissolve onto the strained end pose and hold it; strain sold by camera push, FX on twos, face swap on the stressed word (G85, n=4).
- PS4 vehicle jolt: vehicles glide with a tracking camera; jolts only on sound/bump words, 2-3 f tilt 3-5 deg, riders rigid, props spill (G86, n=1, INFERRED).
- PS5 point timing (G87, n=2 + catalog): the point lands 3-4 f BEFORE the word it refers to, face 1 f ahead, held to the phrase end (no fixed return).
- PS6 tool_cycle (G88, n=1 + G71 hits): repeated tool verbs do 2 (max 3) strokes, period ~14 f, body rocks +-0.15 HW with each, FX on the stressed noun, then hold; never a loop for the whole shot.
- PS7 throw timing (G89, n=2): wind-up 1-3 f, release 2-3 f before the stressed word, arm holds the follow-through or snaps back in 2 f, face changes on release; comic hang time for the prop, contents land on the stressed word.
- PS8 pre-pose at the cut (G93, n=3 + G85): when a shot starts 20 f or less before its action word, the pose is already in place at the cut; the word gets a face/FX accent (blink, glint) instead of a move. Naming a held prop = glint on the noun; presenting a thing = camera push-in, not a point.

## Round G85-G93 (carded 2026-12-07 ~12:04Z) - RULES 626-627 APPROVED 17:25Z
- RULE 626 (from PS3 + PS8, n=8: G85 x4, G93 O1/O6, G91 #24, G85 #06). Effort verbs and pre-poses: push, pull, drag, rip and climb are never animated as a cycle. A cut or ~6 f dissolve lands on the strained end pose (push lean 30-45 deg, legs braced; pull 15-30 deg, knees bowed), and the body holds. The strain comes from a camera push or crane, FX on twos and a face swap on the stressed word. When a shot starts 20 f or less before its action word, the pose is already in place at the cut, and the word gets a face/FX accent (blink, glint) instead of a move.
- RULE 627 (from PS5 + PS7 + G91, n=13: points 3, throws 3, takes 3+G64, put-down/press 2, calm 1). Word timing of key poses: things that point at or send (point, re-aim, throw, flick, offer) land 2-4 f BEFORE their word, or the prop exits/lands ON the stressed word. Things that take or press land on the OBJECT noun, +0..+9 f. The face leads the body by 1-2 f, and every end pose is held to the end of the phrase. A tool verb does 2 strokes, then holds. Builders key moves with plan92/verbplan.py.
- PS9 listeners (G94, n=5): listener body frozen; face swaps every 6-10 f with eyes on the speaker; reacts +3..+5 f after the speaker's key noun; mirrors mood ~8 f later; acts on a command word at 0 f.
- PS10 groups (G95 + G78/G80, n=6): a group holds one shared state and face type; life comes from head-only motion out of phase (laugh bobs ~4-6 f); group reactions staggered 2-5 f, never on the same frame; one member breaks off on the next beat word to carry the story.
- PS11 walk in/out (G96, n=2): turn (3-4 f, one 3/4 in-between) or reveal on the verb, hold 10-16 f, travel starts on the next phrase (-2..-1 f) at brisk cadence (~5-6 f/step), scale change cheated fast (40-100 % in <1 s), one face held.
- PS12 bed top end (G97, Rick 11/11): no steady high-band beat audible under the VO; high shelf -8..-10 dB above 3 kHz on the bed (or no hats/shakers under narration); gate kit/sfx97/period.py on the final mix <= 0.05 (Rick 0.026-0.049, ours 0.12-0.19).
- PS13 low end (G98, Rick 11/11): bass share -13..-18 dB of 40-4000 Hz, no regular kick readable under the VO (kit/sfx97/low.py kick <= 0.10; Rick 0.04-0.10, ours 0.16-0.47). Conflicts with the Nov 26 'punchy bass' preference; rule 604 favours Rick: owner to confirm.

## Round G97-G98 (carded 2026-12-07 ~12:26Z) - RULE 628 APPROVED 17:26Z
- RULE 628 (from PS12 + PS13, Rick 11/11 videos): under narration the music bed must not carry a readable steady beat. Thin or drop eighth-note percussion (hats, shakers, bells, brushes) and shelve the bed top end. Keep the bass weight (40-120 Hz share -13..-18 dB of 40-4000 Hz), but no kick grid reads through the VO. Gates on the final mix: kit/sfx97/period.py <= 0.05 and low.py kick <= 0.10. This adjusts the Nov 26 "punchy bass" preference toward Rick (rule 604).

### PS14 candidate (G100-G102, 12:41Z Dec 7, not carded)
Held-prop / contact actions: show the hand contact in a close INSERT or have it already done at the cut (pre-pose, cut <= 30 f before the word); the narrated word gets a camera pull-back/push-in, a face swap +1..+5 f, or an FX on the stressed adjective, not a hand move. Exceptions: pronoun-object contact ('presses it') lands -2..-3 f before the verb; put-down lands on the sentence stress word. Evidence: 5/6 G102 cases, G93 O1/O6, G100 O7. Feed plan92/classpick.py the real shot plan (cut_gap, on_screen incl. receiver, stress).
PS14 carded 12:46Z Dec 7 as RULE 629 [APPROVED 17:26Z] (cmsg_01CEwvpumDh6Nv2CmkREMf9jQnuNHRyrKpoSEGgyh2cB12). Text: "Prop contact (stamp, lift, toss, press, hand over, open) is shown like Rick: the hand contact sits in an insert that opens tight on the prop (25-45 f; hand enters -1..-3 f before its phrase; contact ends on the stressed word) and then travels OUT to the actor with a continuous 6-16 f tilt/crane/pull-back or whip landing on the next phrase (G104) OR is already done when the shot opens (cut <= 30 f before the word); the narrated word gets a camera push/pull and a face swap +1..+5 f (or an FX on the stressed adjective). Hand-in-main-shot only for throws, grabs on the object noun, and pronoun-object presses (-2..-3 f before the verb). Plan with plan92 classpick + verbplan on the real shot plan."

### PS15 candidate (G109, Dec 7): sentence-onset HARD CUTS land -3..+4 f of the next sentence's first word; DISSOLVES start 3-7 f after it and are fully in on the first content noun (0..+5 f, 4-8 f long) (Rick median 0, IQR -3..+4, n=66); ours rvk4c median -3.5 (IQR -11..-2). Gate: kit plan92/btn_ours.py. Tightens 564. Note: rule 594 already has inserts (25-45 deg down, push-in, lands on the word); 629 adds the travel-out reveal.
PS15 carded 13:24Z Dec 7 as RULE 630 [APPROVED 17:26Z] (cmsg_01CEwvpumDh6Nv2CmkREMf9jFQhQDzjaWBfCDuCAap9P1x). Text: JOIN TIMING TO THE NEXT SENTENCE (G109; tightens 564; pointer under 655 if both approved). A hard cut at a sentence join lands -3..+4 f of the next sentence's first word. A dissolve starts 3-7 f after that word and is fully in on the sentence's first content noun (0..+5 f), 4-8 f long. Continuous camera moves may carry a sentence join with no cut. Gate: gap-audit/kit/plan92/btn_ours.py (hard cuts median -2..+2) + btn2.py.

### PS9 addendum (G110): in two-character exchanges BOTH the speaker and the listener look at each other with the pupils (head front), about 30 % of Rick's character-frames; a lens look returns on the punchline. Ours ~90 % lens. Add pupil-shift face variants by screen side.

## Round G115-G117 (Dec 7 14:43Z): head FX
PS16 -> RULE 631 (carded): Head FX follow Rick: (a) sweat = pale-blue filled drop with ink outline and white highlight on the head edge upper right (replaces the dark ink drop); (b) startle hair = ~8 thick ink strands rooted on the head outline, on the stress word with the hop top, held to the shot end (replaces detached ticks); a hat pop leaves one thin spring strand; (c) rage = whole head ramps to salmon red (Lab ~72/37/29) over 6 f from 1 f before the word, held, with steam; (d) blush = two pink cheek ovals popping in 1 f, 3-5 f before a laugh/stress word; (e) sleep Zs = dark bold Zs in a straight column from the head top, one every 7 f, 3 visible, tapering upward, stopping before the first eye opens. Evidence G115-G117; kits fx114, fx116, tint117.
PS16 carded 14:43Z Dec 7 as RULE 631 [APPROVED 17:26Z] (cmsg_01CEwvpumDh6Nv2CmkREMf9jBEerNNTVBPhRCFvW1s7en3).

## RULE 632 [APPROVED 17:27Z] (carded 2026-12-07 16:08Z; from G132 leans; amends the talk-lean part of 356-364)
Talk and shout lines get NO keyed torso lean. Sell them with the camera (push-in, or a cut to a close-up on the line's first word) and the face (mouth, tint, FX). A lean held through a phrase is pre-posed at the cut. In-shot body leans are quick accents only, for laughs and eager reactions: 4-5 f in to 20-25 deg, peak on the stressed word (0..+4 f), hold 2-3 f, then 4-5 f back, with the face swapping on the return. Verb-pose leans (crouch, reach, bow, push; G64/G85) are unchanged.
Evidence: G132, n=8 (2/8 in-shot body leans). rvk6t has ~10 talk-combo leans (3 f in to 12-18 deg, held 11-14 f) plus 3 snap-and-hold reaction leans. Fix = one switch in the verbs609 drop phase (Reykjavik thread). Guidance grade (small n), inferred.

### Note under RULE 630 (2026-12-07 17:07Z, G143, card unchanged)
16 out-of-sample turn-word joins: hard cuts landed 3-6 f BEFORE So/But/Then (4/5), and dissolves were fully in at a median +13 f after the turn word (IQR +10..+14). Anchoring "fully in" on the first content noun hit only 2/16. If 630 is approved, builders should use the +13 f number for turn-word dissolves.

## Round G151-G158 (Dec 7 ~21:55Z): RULE 633 RICK FACE DRAWINGS AND FACE LIFE (card posted in the gap-audit thread)
633 FACES LIKE RICK'S. (a) Drawings (G152/G154/G157, kit gap-audit/kit/faces154/faces152.py, faces152.apply(cast)): feature group raised so the eye line sits 0.47-0.48 W above the chin (Rick 0.479); brow, mouth and arc strokes ~0.041 W; closed eyes are a downward-sagging curve; ring pupils centred; smug faces front; side looks slide the whole eye+brow+mouth group 0.09 W (level 1) / 0.125 W (level 2), dots 0.13 lid width toward the look, mouth stays under the eyes. New cards: deadpan_tick (the resting face; Rick's most common), talk_lens/talk_D/talk_o/talk_teeth/talk_pursed, hmm_curly, grin_closed_teeth, laugh_squeeze, fired_up, dot_sweat, ring_zigzag, ring_blush_smile, crazy_wink, closed_O, blink_half; stern rebuilt. (b) Face life (G151/G158, kit face158): blinks 0.5-0.85/s drawn half 1 / closed 2 / half 1; ~0.5 expression changes/s per face, about half hidden under a blink, the rest drawn in-betweens or 1-frame pops; the mouth changes 1 f before the eyes; brows dip with each blink and ease back over 4-5 f; accents (blush, tears, mouth shrink) ramp over 3-6 f; holds 10-35 f kept alive by a slow head drift 0.1-0.65 px/f at 540 W and slow push-ins; listeners only blink and dart; never sibling flicks (577). Gate: sheet beside Rick + a 4 s clip check before regen.

## G171 (Dec 8 ~04:30Z): RULE 635 MOUTHS MOVE ONLY ON SPOKEN WORDS (card posted in the gap-audit thread; amends the Nov 21 rule 185 revision "mouths also move on narration", per 604)
635 MOUTHS ONLY ON SPOKEN WORDS. Rick's characters never lip-flap to narration (0/25 narrated sentences, 13 videos), nor to asides or inner thoughts (0/5), nor on the "...and says," tag (9/9 held shut). The speaking character mouths its own spoken line, quoted or not, plus reported-speech verbs ("yells that", "screaming"): 19/19 clear cases, mouth open a median +2 f after the first word, listeners shut (11/11). During narration faces hold 1-4 s with blinks and expression swaps only (633); a mouth may change SHAPE as part of an expression swap, which is likely what the Nov 21 rule 185 revision counted as 'mouths move on narration', but it never flaps per syllable. Talk on ones (575) applies only inside spoken lines. Doc faces/G171_WHEN_MOUTHS_MOVE.md. rvk4c printer at 49.6-50.3 s flaps on narration (inferred): fix.

APPROVED by the owner 2026-12-08 04:55Z (card tap). In the rulebook at tkrtgf 9af3816, sha eae4f259; prompts BI.26.

## FM2/G174 (Dec 8 05:25Z): RULE 636 FACE DRAWING + FACE LIFE (text from the faces thread; carded by the gap-audit thread; amends 633's blink band 0.5-0.85 to ~0.95 per FM1)
636 FACE DRAWING + FACE LIFE. (a) Every face card is built by face2 from labelled parts: one brow per side, both always visible and never under hair, a hat or glasses (a character with a low fringe gets ONE constant lower feature group); two eyes, or Rick's covering shades; one mouth; nothing else. A moustache sits above the mouth, never on it. No feature touches the head outline, the hair edge or another feature. (b) Before any render, face2/qa.py on the final cards (all costume layers on) at F, L2 and R2 for every cast member shows 0 faults, and the cast face sheet is looked at full size. (c) Faces move by facemotion.plan (FM1 + G151): about 0.95 lid closures per second all through lines; swaps 70 % under a blink, 20 % drawn morph over 5-10 f, 10 % pop on a stressed word; talk mouths only on spoken lines (635), on ones and twos, 4-6 drawings, no A-B-A-B; brows lift on stressed words; no drawing holds over 2 s without a blink or head drift. Grade: parts traced from Rick or drawn to his types; motion numbers GUIDANCE (FM1: 27 shots, 9 videos). Kit mvp-media r31vd4 8c3d16c gap-audit/kit/face2; rickpack face2=True (tkrtgf dd3de47).

APPROVED by the owner 2026-12-08 05:20Z (card tap). Rulebook tkrtgf 2d70eeb sha 8cb27b58; prompts BI.27.
