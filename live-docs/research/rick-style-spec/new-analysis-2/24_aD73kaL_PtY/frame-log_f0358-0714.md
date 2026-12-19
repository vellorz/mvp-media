# Frame log v3: 24_aD73kaL_PtY "The Instinct That Makes You Crash" (10,076,969 views), frames 358-714

- Video: 24_aD73kaL_PtY, 1080x1920, 30 fps, 1783 frames. Range: f358-f714 (t = 11.90 s to 23.77 s), 357 frames.
- **All 357 frames viewed** (every frame on the every-frame sheets; fast-motion passages also as single-frame strips and full-res crops).
- Sheets opened, in order: sheet_f0313-0336 (context before), 0337-0360, 0361-0384, 0385-0408, 0409-0432, 0433-0456, 0457-0480, 0481-0504, 0505-0528, 0529-0552, 0553-0576, 0577-0600, 0601-0624, 0625-0648, 0649-0672, 0673-0696, 0697-0720, 0721-0744 (context after). 18 sheets.
- Single-frame strips (my own PIL strips of consecutive frames from f/ and frames-1080/, in /root/work/zoom/): s_376 (f376-391), s_403 (f403-418), s_422 (f422-448 crop), s_457 (f457-464, f482-489), s_495 (f495-510), s_585 (f584-599), d2 (dissolve frames 360-370, 516-522, 657-663), c1_a (f366-391), c1_b (f392-469), c2_a (f385-462), c2_b (f410-427, 1080 crop), c2_c (f470-517), c3_a (f518-583), c3_b (f584-658), c3_c (f544-579, 1080 crop), c3_d (f597-636, 1080 head crop), c4_a (f659-688), m_a (f606-626), m_b (f606-613, 1080 crop with px grid). Full-res design crops: c1_372, c2_420, c3_575, c3_arm (f575), c4_680.
- Tools: python PIL / numpy / scipy / cv2 (blend-weight fit for joins, head-fill flood fill + scanlines for H and outline, colour masks for prop scale pops, k-means palettes, Laplacian patches, Farneback flow for parallax), camA.csv per-frame camera track with the v3.1 threshold (0.05 % W/frame) and template ease fit (my script /root/work/zoom/tools/moves.py), words.tsv for VO times. `rea-video tiles` was available but I used my own exact-frame strips instead (same purpose, frame numbers exact).
- rea-video VIDEO.md: **/root/work/out/24_aD73kaL_PtY/ does not exist**, so there are no rea-video shot boundaries to agree or disagree with.
- Frame/time: frame n = (n-1)/30 s. VO word frame = round(t*30)+1 (words.tsv has 0.1 s resolution, so VO frames are +/-2 f).
- Coordinates: px at 1080 W unless stated; % W = percent of frame width.

## Shot table

| shot | first f | last f | dur f / s | in-range part | join in | join out | content |
|---|---|---|---|---|---|---|---|
| S0 | before 337 (outside range, not verified) | 360 | n/a | 358-360 (3 f) | outside range | dissolve 361-369 | "DAYS SINCE LAST CRASH 0" sign, stacked tyres, slow push |
| S1 | 361 | 516 | 156 f / 5.20 s | complete | dissolve 361-369 (9 f), bridge "0" plate -> worker head | dissolve 517-522 (6 f) | one-take: ladder worker (C1) nails, orbit reveals hi-vis worker (C2), marquee arrow + "HIT THIS TREE" slam in, "DON'T" lowered, relight day->dusk, pull-out, two cars crash |
| S2 | 517 | 656 | 140 f / 4.67 s | complete | dissolve 517-522 | dissolve 657-662 (6 f), bridge sign -> sign | tow truck "TREE TOWING CASH ONLY"; tow guy (C3) hops out, sets lawn chair, orbit, gets paid by crashed driver (C5) |
| S3 | 657 | 687 | 31 f / 1.03 s | complete | dissolve 657-662 | hard cut 687/688 | sheriff (C4) asleep in patrol car, wakes |
| S4 | 688 | 732 (verified on sheet 0721-0744; outside range) | 45 f / 1.50 s | 688-714 (27 f) | hard cut at 688 | hard cut 732/733 (outside range) | follow cam behind white SHERIFF car driving into town, smoke column |

Joins in range: 3 dissolves + 1 hard cut.
Auto-join candidates in range (/root/work/joins/24_aD73kaL_PtY.auto.csv): 360/10 CONFIRMED (blend fit 361-369); 442/16 REJECTED (in-shot relight, same geometry, see S1); 515/6 CONFIRMED (517-522); 656/4 CONFIRMED but longer: 657-662 = 6 f; 685/4 CONFIRMED AS A HARD CUT at 688 (no blend; blend fit weight jumps 0.04 -> 0.93 between 687 and 688; diff to previous 67.6 vs 2.5-3.5 for neighbours). Missed by auto: none.

---

## S0 (f358-360 in range; shot continues from before the range)

0. SHOT TIMING: in range 358-360 = 3 f; out = dissolve, first blended frame 361, last 369, 9 f (blend weight of incoming: 361 .04, 362 .12, 363 .21, 364 .34, 365 .47, 366 .60, 367 .74, 368 .88, 369 .97; linear core about 13 %/f, no long shoulders), bridge object: the round "0" digit plate of the sign (x 50 %, y 46 %) is replaced by the round white head of C1 at the same spot (f364-366, d2 strip).
1. CAMERA: slow push continuing from before, camA scale 1.0006-1.0008 per f (0.03-0.04 speed, under the 0.05 visible threshold) -> hold by definition; sign locked centre. Hold 358-360.
2. CHARACTERS: none.
3. ACTIONS: none. Stacked tyres static.
4. FACE: n/a.
5. ASSETS: none moving (tiny leaf/pollen fleck drifting at x 15 %, y 40 %, f353-361, float [uncertain]).
6. GRAPHIC STYLE: palette #877d85 / #c4cdda / #273024 / #575648 / #c7cb85 (k-means f359); luma 0.55, p2 0.14, p98 0.94, sat 0.23. Sign in-world lettering: white condensed sans "DAYS SINCE LAST CRASH" on red, big white "0" flip digit on black.
7. CAPTIONS: "So" on 353 (outside), off 363.
8. SOUND/PICTURE: none new.
9. VISUAL CHANGES: caption only.

## S1 (f361-516, 156 f, one take)

0. SHOT TIMING: first 361, last 516; 156 f = 5.20 s. In: dissolve 361-369 (9 f, bridge "0" plate -> C1 head). Out: dissolve 517-522 (6 f; outgoing weight .03 .12 .30 .47 .65 .82 .91 .95 at 516-523; residual shows 523 still has a faint ghost, so 6-7 f). Bridge out: marquee arrow sign (upper left) -> "TREE TOWING" signboard (top centre); weak position match [uncertain]. Auto 442 is NOT a join: in-shot relight (see 6).

1. CAMERA AND TRACKING (camA, v3.1 threshold; every move confirmed on the strips)

| # | start_f | end_f | type | size | easing (steps at start/mid/end, % W per f) | locked / moving | follows |
|---|---|---|---|---|---|---|---|
| 1 | 362 | 377 | push-in (slow) | scale 1.011 over 368-377 (+ sub-threshold 362-367) | linear (0.05/0.06/0.06) | C1 on ladder locked right of centre | none |
| 2 | 378 | 379 | kick (shake) | scale +2.7 %, tilt 0.84 % W in 2 f | snap | whole frame jolts | on VO "nails" (379) |
| 3 | 380 | 389 | orbit (arc truck left round the tree + pull back) | tx +42.6 % W, affine scale 0.64 [uncertain: strong parallax]; C1 head shrinks about 14 % W -> 8 % W | ease-out with a 1-f ramp (1.38 / 6.48 / 0.22; peak 382 = 8.6 % W/f) | tree trunk travels from x 25 % to x 70 %; reveals C2 and the wire armature for the sign | none |
| 4 | 393 | 402 | kick (bump) on arrow landing | cumulative scale 1.000 -> 1.068 in 3 f (394-396), back to 1.011 by 402 | snap in 3 f, ease-out return 6 f | all | arrow slam 390-393 |
| 5 | 404 | 409 | kick | +2.5 % scale | snap | all | board slam 407 |
| 6 | 410 | 417 | kick + return | 1.37 % W at 410 | snap / ease-out | all | board landing 410 |
| 7 | 419 | 440 | tilt down (with small pan) | ty -5.7 % W, tx -2.9 % W, scale 1.031 | ease-out (0.27 / 0.36 / 0.04; fit err 0.105) | follows "DON'T" placard being lowered; placard held at y about 23-33 % H | object-follow: DON'T placard, lag about 2-4 f (placard leads, camera settles 440 after placard rests 433-440) |
| 8 | 446 | 451 | kick (small) | scale +1.4 % | snap | all | DON'T lands in slot 445-446 |
| 9 | 459 | 462 | kick | scale +5.2 %, ty -2.2 % W | snap | all | VO "miss" (460) + sparkle burst 460 |
| 10 | 463 | 499 | pull-out (crane up/back), interrupted by kick 483-486 | scale 0.59 (463-482) x 1.015 x 0.807 (487-499) = 0.48 total (2.07x wider); tx -19.7, ty -15.4 % W | 463-482 ease-in-out (0.87/2.06/0.02, peak 471-472 2.1 % W/f); 487-499 ease-out (1.54/1.85/0.02) | tree + sign drift up-left, road and cars enter bottom | reveals the road for the crashes |
| 11 | 483 | 486 | kick | 0.8-0.97 % W/f, rot +1 deg | snap | all | orange car hits tree 482-483 |
| 12 | 501 | 504 | kick | scale +2.3 %, ty -2.2 % W | snap | all | teal car rear-ends 500-501 (VO "double." 499) |
| 13 | 505 | 515 | drift / tilt up | ty +2.3 % W | ease-in-out (0.13/0.31/0.06) | all | carries into the dissolve |

Fixed-camera holds (speed < 0.05): 361-367 (sub-threshold push), 390-392 (3 f, arrow slam frames), 441-445 (5 f), 452-458 (7 f), 481-482, 498-499, 516. Hold frames 25 / moving 131 (hold share 0.16). Longest still run 7 f (452-458). Camera never holds more than 7 f; it is either drifting, moving or kicking.
Kick signature (moves 4, 9, 11, 12, measured on camA): f k: tx -0.4 to -1.0 % W; k+1: ty -0.8 to -1.25 % W and scale +2.5 to +3.5 %; k+2: ty -0.6 to -0.9, scale +1.6 to +2.4 %; k+3: tx +0.6 to +0.9, rot -0.3 to -0.95 deg; then 4 to 6 f of ease-out return (ty +0.4/f, scale -1.2 %/f). It reads as a short punch-in "thump" rather than a random shake. 7 kicks in this one shot.
Parallax: orbit 380-389 (10 f): Farneback median travel far field band (y 40-45 %) 38.1 % W, sky band 39.3 % W, foreground road band (y 85-95 %) 31.4 % W -> FG:BG 0.82 [uncertain: per-frame motion up to 8.6 % W is too large for reliable flow; visually the tree (MG) moves faster than the far fence]. Depth layers seen: FG grass/road, MG tree + sign + characters, BG field/fence/far tree line, sky with cloud cards = 4.
Lens feel: about 28-35 mm, camera at about eye height of C2 (horizon at y 40-45 % H early), later raised (crane) to about 2 m during the pull-out. DOF: background field slightly soft, characters and sign sharp; haze on far tree line after relight.

2. CHARACTER DESIGN SHEETS (first seen here: C1, C2; C5 see S2)
**C1 ladder worker** (first f364 in the dissolve; measured f372, crop x 540-1080, y 600-1500, file c1_372.jpg):
- Head: round; fill width H = 138-148 px (row at mid-height 138 px, bbox 148) -> H = 145 px = 13.4 % W (medium-wide). Head aspect about 0.95 (top hidden by hat) [uncertain]. Fill #d8d7e9 (white head in shade takes a lavender scene tint). Outline dark navy-black #121123 to #2a293b; width not clean (ladder rail behind left edge, collar under chin): 3 to 7 px [uncertain].
- Hair/hat: orange hard hat #c8762c dome with brim, dark outline; a dark hair tuft shows below the hat at the back (right side).
- Eyes: short dark dash eyes under straight brows (half-lid "determined" look); no pupils/highlights; spacing about 30 % H; at about 55 % of head height above chin [uncertain]. Nose none. Mouth small dark dash.
- Torso: green work shirt #30965a, button-front with breast pockets, belt with silver buckle, tool pouch on the hip (brown). Shirt y 1022-1166 = 144 px = 0.99 H tall, 141 px = 0.97 H wide (incl. pouch) [approximate].
- Arms: dark single line, bent at elbow holding the ladder / tool (curved noodle). Legs: thin dark lines bent at the knee on the ladder rungs (about 7 px) [approximate].
- Shading: head has a darker band on the shaded side; shirt soft gradient. Takes scene tint (head greys after the relight).
**C2 hi-vis road worker** (first f385; measured f420, crop x 0-500, y 1000-1900, file c2_420.jpg):
- Head: round; fill width H = 114-120 px (row 0.25: 116 px, row 0.5: 114 px) -> H = 118 px = 10.9 % W (wide). Fill #fcf7f4. Outline dark brown #2f1c0e, about 3-6 px (left edge 3-4 px; bottom 7 px merges with collar) = 3-5 % H [uncertain].
- Hat: white hard hat with dark brim and a centre ridge; grey hair at the side.
- Eyes: neutral = dot eyes + flat mouth; happy = "^^" closed arcs + small smile; shocked = round "o_o" with pupils.
- Torso: hi-vis vest #b4e03c with two grey reflective stripes and dark outline, collar + blue tie visible; vest about y 1250-1372 = 1.03 H tall, about 0.85 H wide (bean, round bottom).
- Arms: dark single lines with a round dark mitten hand (about 10-12 px ball = 9-10 % H), curved noodle with a soft elbow bend in the "present" pose (elbow about 140 deg, f422).
- Legs: two straight dark lines 7-8 px thick (6.4 % H), length about 168 px = 1.42 H, feet = short dark line ends turned outward (no shoe shape), foot about 15-20 px (13-17 % H) [approximate].
- Total height about 3.5 H (head top estimated as chin minus H because the hat hides it) [uncertain]. Fingers: none.
- Sits in set as a flat card facing camera; turns by redrawing (3/4 -> front, f414-417); contact shadow on the ground; takes scene tint (greyer after relight f455+).

3. ACTION TABLE (S1)

| character | class | start_f | end_f | antic | travel | overshoot | settle | motion_type | parts moving / rigid | joint angles at extreme | squash | smear | secondary | evidence |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 | other (fires nail gun) | 378 | 384 | 0 | 0 | 0 | 0 | none (FX only: sparks 379-383) | body rigid; only spark FX and camera kick | n/a | none | none | none | s_376 |
| C1 | reach/grab (raises tool overhead to the hook) | 426 | 431 | 0 | 2 (426-427) | 0 | 4 | snap + hold | arm + tool rotate up, head tilts about 15 deg at 427; torso rigid | elbow about 120 [uncertain] | none | none | none | c1_b |
| C1 | turn (head back to upright) | 437 | 439 | 0 | 2 | 0 | 0 | snap | head | n/a | none | none | none | c1_b |
| C2 | pull (lever on roadside control box) | 410 | 413 | 0 | 2 (412-413) | 0 | 0 | snap | forearm + hand with red lever handle; body rigid | n/a | none | none | box interior lights up 417 | c2_b |
| C2 | turn (3/4 -> front) | 414 | 417 | 0 | 4 | 0 | 0 | redraw (one drawing per frame) | head, body, arm | n/a | none | none | none | c2_b |
| C2 | point / present (raises right arm toward the arrow) | 418 | 424 | 0 | 4 (418-421) | 0 | 3 (422-424) | tween | upper arm + forearm rotate as one curved line; hand mitten | elbow about 140, arm about 45 deg above horizontal | none | none | none | c2_b |
| C2 | other (lowers arm) | 463 | 466 | 0 | 3 | 0 | 0 | snap [uncertain, camera moving] | arm | n/a | none | none | none | sheet 0457-0480 |
| C2 | react (body) to crash | 484 | 488 | 0 | 2 | 1 | 1 | snap | head pops up about 5 % H, face swaps | n/a | none | none | none | c2_c [uncertain: pull-out moving] |

Locomotion: none in S1.
HOLDS (6+ f, body unchanged): C1 369-377 (9 f, face constant); C1 385-425 (41 f, only spark FX 404-410 and face swaps 418/419); C1 432-459 (28 f; face changes 438, 446-447, 450); C2 386-409 (24 f; face 406 squint, 409 back); C2 425-462 (38 f; face constant "^^"); C2 467-483 (17 f, face "^^"); C2 489-516 (28 f; face "o_o" shocked, small mouth changes).

4. FACE LOG (S1)
- C1: 364-417 "determined" half-lid frown, looking left (54 f); 418 eyes-closed in-between, 419 "^^" happy (snap); 419-437 happy; 438 neutral eyes open looking down; 446-447 eyes closed (blink, 2 f) [uncertain: small head]; 448-459 grumpy flat frown; 460 transitional, 461-469 "^^" happy (on "miss" 460). Eye direction: left (at work) until 417, front from 419.
- C2: 385-405 neutral (dot eyes, flat mouth) looking right; 406-408 one-brow-raised squint; 409-413 neutral; 414 smirk turning; 415-416 wink-smirk (one eye closed); 417 "^^" happy (snap with the turn); 417-483 "^^"; 484 squint/wince (1 f) ; 485 wide "o_o" + open mouth; 487-516 wide "o_o" shocked with small mouth (impact at 482-483 -> face reacts 2 f later).
- Blinks: C1 446-447 (2 f) [uncertain]. Lip-sync: none (narrator only).

5. ASSET PHYSICS (S1)

| object | class | start_f | end_f | easing | overshoot | bounces | rot deg/f | squash | blur | on twos | loop | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| nail-gun sparks | particle burst | 379 | 383 | ease-out | no | 0 | n/a | no | no | ones | n/a | yellow-orange glowing points, 3D-ish, about 15-40 px |
| marquee arrow sign | scale pop ("slam in") | 390 | 393 | ease-out | no (comes in oversize, shrinks) | 0 | 0 | no | no | ones | n/a | 0 f to visible (389 absent, 390 full); width 595 -> 572 -> 535 -> 491 px (121 % -> 100 % in 3 f); camera kick starts 393 |
| arrow bulbs | loop cycle (chase / flash) | 401 | 516+ | n/a | n/a | n/a | n/a | n/a | n/a | ones | [uncertain] | bulbs flash white 401-403 then glow; bloom grows after relight |
| "HIT THIS TREE" board | scale pop (slam in) | 407 | 410 | ease-out | no | 0 | 0 | no | no | ones | n/a | width 255 -> 247 -> 231 -> 211 px (121 % -> 100 %), kick 410 |
| control-box light | other (switch on) | 417 | 417 | snap | no | 0 | n/a | no | no | n/a | n/a | interior goes from grey to warm lit in 1 f after lever pull 413 |
| "DON'T" placard on rope | fall (lowered, decelerating) + 1 rebound | 423 | 446 | ease-out | yes, 1 small rebound 431-432 (7 px) | 1 | 0 | no | no | ones | n/a | y (px at 1920 H, screen): 423 51, 424 140, 425 224, 426 286, 427 343, 428 390, 429 433, 430 454, 431 467, 432 460, 433 470; quadratic fit R2 0.999 with negative g (-5.0 H/s2) = decelerating lowering, not gravity. Second drop 444-446 into the board slot (y 679 -> 734), kick 446. 426-428 read by eye (+/-10 px), others by colour mask |
| sparkle burst at DON'T | particle burst | 460 | 463 | ease-out | no | 0 | n/a | no | no | ones | n/a | on VO "miss" |
| orange hatchback | drive/ride then crash | 478 | 497 | linear in, then rest | yes: nose rears up after impact | 1 (rear-up and drop) | about 2-3 (pitch) [uncertain] | no | no | ones | n/a | enters right edge 478, hits tree 482-483 (4-5 f, no ease-in), body pitches nose-up 486-491, drops back 492-496 |
| teal sedan | drive/ride then crash | 491 | 505 | linear in, hard stop | no | 1 small rock 501-504 | n/a | no | no | ones | n/a | enters bottom right 491-492, rear-ends orange car 500-501 |
| leaves / debris | particle burst | 483 | 515 | float | no | 0 | n/a | no | no | ones | n/a | small leaves and bits drift down from the tree after each impact |

Fall samples (DON'T placard, screen y px): [[423,51],[424,140],[425,224],[426,286],[427,343],[428,390],[429,433],[430,454],[431,467],[432,460],[433,470]].

6. GRAPHIC STYLE (S1)
- Set: true 3D (tree with painted bark texture, deep grooves; real geometry; road with painted lines), cloud cards and a flat painted field.
- Set-edge lines: none seen on tree, road or field (same as master guide m.1 for #24). Props (marquee arrow, board, DON'T placard) carry thin dark-red outlines 2-4 px.
- Painted detail: bark grooves (dark vertical strokes 4-8 px wide x 40-150 px long), field rows; Laplacian 100x100 patches on the fixed grid at f420: 529-2693 (several patches include the sign or characters; not clean).
- Palette f420 (day): #8b7e5e 28 %, #d3a275 26 %, #353426 23 %, #e3dad0 14 %, #88a4cd 7 %; luma 0.54, p2 0.13, p98 0.96, sat 0.35. Palette f500 (dusk): #252320 61 %, #484540 24 %, #904929 5 %, #8d7d71 5 %, #ebc696 2 %; luma 0.22, p2 0.09, p98 0.69, sat 0.23.
- In-shot RELIGHT (not a join): mean luma 434 0.543 -> 440 0.503 -> 445 0.418 -> 450 0.326 -> 454 0.298, flat 454-459, then 0.26 (470) -> 0.22 (500) during the pull-out. Ramp about 436-454 = 18 f, on VO "nobody" (439) to "can" (454). Sky goes from blue-grey to grey dusk; marquee bulbs become the key light (warm #ebc696 pools on grass and road). p98 stays 0.82 or more at the bulbs.
- Lighting: day key sun from upper left with dappled leaf shadows on the field (f370); after relight warm practical light from the sign + headlights, bloom on bulbs and headlights (f492-495 headlight flare on road).
- Haze: far tree line slightly hazed after relight. DOF: mild, BG field soft at f372.
- Depth: FG grass/road, MG tree/sign/characters/cars, BG field + fence, sky = 4 layers.
- In-world lettering: "HIT THIS TREE" in a serif/slab circus poster face, cream on red-brown, outlined; "DON'T" red slab on a hanging placard; final read "DON'T HIT THIS TREE". Marquee arrow = red with cream inner band and white bulbs.
- FX: sparks (glowing particles), sparkle burst, bloom; no flat 2D FX in this shot.
- Gloss: car paint has real specular highlights; sign bulbs emissive.
- Vignette: none measurable.

7. CAPTIONS (S1) - all hard swaps, no pop/scale; white fill, black outline, cap height 53 px, baseline y 1376 (71.7 % H) measured f474 and f515.

| on | off | text | dwell f | VO word f | offset f (on - VO) |
|---|---|---|---|---|---|
| 364 | 375 | the town | 12 | 364 | 0 |
| 376 | 387 | nails a | 12 | 379 | -3 |
| 388 | 402 | giant | 15 | 388 | 0 |
| 403 | 414 | flashing | 12 | 406 | -3 |
| 415 | 423 | arrow | 9 | 418 | -3 |
| 424 | 432 | to it | 9 | 424 | 0 |
| 433 | 439 | so | 7 | 436 | -3 |
| 440 | 453 | nobody | 14 | 439 | +1 |
| 454 | 458 | can | 5 | 454 | 0 |
| 459 | 465 | miss | 7 | 460 | -1 |
| 466 | 470 | it. | 5 | 466 | 0 |
| 471 | 477 | Yet | 7 | 475 | -4 |
| 478 | 496 | the crashes | 19 | 478 | 0 |
| 497 | 511 | double. | 15 | 499 | -2 |
| 512 | 521 | The tow | 10 | 514 | -2 |

8. PICTURE EVENTS FOR SOUND [picture only]: 379-383 nail-gun sparks (on "nails"); 380-389 fast orbit (whoosh); 390 arrow slams in + 393 kick (thud); 401-403 bulbs flash on; 407 board slams + 410 kick; 410-413 lever pull (clunk); 417 control box lights up; 423-433 placard lowered on a rope (pulley); 445-446 placard drops into slot + 446 kick; 436-454 dusk falls (ambience change); 460 sparkle burst + kick ("miss"); 478 orange car enters (engine); 482-483 car hits tree (crash) + 483 kick; 486-491 car rears up; 491 teal car enters; 500-501 rear-end crash + 501 kick; 483-515 leaves and debris falling.

9. VISUAL-CHANGE LOG (S1)
- camera start/change: 362, 368, 378, 380, 390 (stop), 393, 404, 410, 419, 441 (stop), 446, 452 (stop), 459, 463, 483, 487, 501, 505 = 18
- character pose: 384 (C2 revealed), 410, 413, 414, 417, 418, 422, 426, 427, 437, 463, 484, 486 = 13
- face swap: C1 418, 419, 438, 446, 448, 461; C2 406, 409, 414, 415, 417, 484, 485 = 13
- prop/FX: 379 sparks, 390 arrow, 401 bulbs, 407 board, 417 box light, 423 placard, 436 relight start, 445 placard lands, 460 sparkle, 478 car 1, 482 impact, 491 car 2, 500 impact = 13
- text: 15 caption swaps (table above)
- Longest run with nothing changing except the caption: none; the camera is never still more than 7 f and something moves in every 7 f window. Longest window without a pose/face/prop change: 467-477 (11 f), but the camera pulls out through it.

VOCABULARY lines (S1): T as master guide d (heavy rounded sans, white, black stroke, cap 53 px, baseline 71.7 %); LM hard swap, on -4..+1 f vs VO, dwell 5-19 f; C day warm-green then dusk brown-grey with warm emitter (palette per beat flips INSIDE the shot by relight, not across a join); S characters monoline dark outline, props outlined 2-4 px, set no ink; CL centre-left focal (sign) with workers on thirds; lower 30 % mostly road/grass behind the caption; DL sun key -> practical key, bloom, contact shadows; CM 13 moves incl. 7 kicks, 1 orbit, 1 follow tilt, 1 long pull-out; MD slam-in pops 121 % -> 100 % in 3 f, kicks of 3 f + 4-6 f return; CH see sheets; IA true 3D set + hand-lettered/serif in-world signs; AV kicks land on impacts and on emphasis words ("nails", "miss").

---

## S2 (f517-656, 140 f)

0. SHOT TIMING: first 517 (first blended frame), last 656; 140 f = 4.67 s. In: dissolve 517-522 (6 f). Out: dissolve 657-662 (6 f; incoming weights 657 .05, 658 .15, 659 .39, 660 .62, 661 .82, 662 .92); bridge: the marquee arrow sign (upper right, x 65-80 %, y 15-35 %) sits under the incoming "SHERIFF'S OFFICE" sign at the same place (f659-660) = sign -> sign position match.

1. CAMERA AND TRACKING

| # | start_f | end_f | type | size | easing (steps) | locked / moving | follows |
|---|---|---|---|---|---|---|---|
| 1 | 523 | 527 | swing kick (pan/tilt + roll) | tx -5.5 % W, ty +4.0 % W, roll -3.5 deg | ease-in-out (0.60/1.95/0.98) | all | on VO "truck" (523) |
| 2 | 528 | 551 | pull-out + pan right + tilt | scale 0.443 (2.26x wider), tx +19.8 % W, ty -10.4 % W | ease-in-out (0.35/2.71/0.11; peak 536 3.6 % W/f) | truck held mid-frame, reveals wheel, road, tree | none |
| 3 | 552 | 560 | drift | 0.07-0.08 % W/f (just over threshold) | linear | C3 in doorway centred | none |
| 4 | 561 | 614 | orbit round C3 (camera arcs from his front-left to his right, slightly lowering) + roll | tx +79.6 % W total, ty -24.6 % W; horizon tilt about 0 deg at 575 -> about 9 deg at 620 (by eye on the 540 frame, +/-3 deg; camA rot sum 19.5 deg overstates because of parallax) | 561-566 ease-in (0.10/0.37/0.63); 567-591 linear (about 3.0 % W/f, steady: 1.67/3.12/2.90); 592-614 ease-out (1.73/0.95/0.04) | C3 held at x 45-60 %, y 45-60 %; BG wheels around him | object-follow: C3, lag about 0 (pivot on him) |
| 5 | 616 | 646 | slow drift (pan left + tilt) | tx -2.8, ty +2.8 % W, scale 1.02 | ease-in-out (0.05/0.20/0.05) | C3 held | none |

Holds: 517-522 (in dissolve), 647-656 (10 f, longest). Hold frames 19 / moving 121 (hold share 0.14).
Parallax (orbit 567-591): far horizon band (y 27-32 %) travels 54.3 % W, ground under C3 (y 85-95 %) about 0 % W -> the camera pivots on the character; FG:BG ratio not defined (n/a). Layers: FG grass/road shoulder, MG C3 + chair + truck, BG tree + crashed blue car + sign, far field + sky = 4.
Lens: about 24-28 mm (strong perspective on the truck at f530), low camera (about knee/hip height of C3, looking slightly up at the truck), DOF mild (far field soft).

2. CHARACTER DESIGN SHEETS
**C3 tow-truck guy** (first f520 in the cab; measured f575 standing, crop x 200-900, y 700-1920, c3_575.jpg; arm crop c3_arm.jpg):
- Head: round, fill width H = 242 px (row y 1028: fill x 437-678) = 22.4 % W (medium shot). Head height (cap top 865 to chin 1100) 235 px -> aspect about 0.97 (circle) [cap hides the top]. Fill #fcf7f3 / #fef6f4.
- Shading on head: flat CEL BAND on the shaded (right) side: #e4d8e6 over about 40 px (17 % H), soft edge about 10 px (#f4eeee -> #ebe2e5 -> #e4d8e2 at x 632-644), not a gradient.
- Outline: dark maroon-brown #201212 to #3d3835; left edge 5-6 px at y 1050-1062 = 2.3-2.5 % H; right side reads 17-20 px because dark hair (#4b2524) sits along the edge; bottom 12 px merges with the collar.
- Hair: dark brown-maroon #4b2524 side hair below the cap on both sides. Cap: white crown with seam, red band #f24d54 / brim, outlined, red button on top.
- Eyes: short dark dash eyes with straight brows (half-lid smug) at about 45 % of head height above chin; spacing about 32 % H; eye height about 6 % H [approximate]; no pupils/highlights. Nose: none. Mouth: small curved line (smirk); other shapes seen: open grin, "o", toothy grin (f631), closed "^^" smile.
- Neck: none (head overlaps torso).
- Torso: bean, widest in the middle, round bottom; teal shirt #27b198 (fill y 1103-1311 = 208 px = 0.86 H tall; x 483-628 = 145 px = 0.60 H wide; about 0.65 H with outline); collar V lines, 4 white buttons, breast pocket with two pens, two dark smudge stains (dirt). Outline about 5-6 px.
- Arms: one dark line each, 13-14 px thick (5.4-5.8 % H), curved noodle (left arm a smooth bow; right arm a rounded bend at the elbow holding the chair, elbow about 100 deg). Hands: dark round mitten balls about 20-24 px (8-10 % H); no fingers.
- Legs: two straight dark lines 14 px thick (5.8 % H), hem 1311 to sole 1527 = 216 px = 0.89 H; feet: no shoe shape, line ends only (foot size n/a, < 6 % H).
- Total height: head top (estimated chin - H = 858) to sole 1527 = 669 px = 2.76 H.
- Palette: head #fcf7f3, outline #201212, hair #4b2524, cap red #f24d54 + white, shirt #27b198, legs/arms #1a1414 (near black brown).
- Shading: head cel band; shirt soft darker teal on the right edge; contact shadow on the gravel; takes scene light (warm side light, shadow side lilac). Flat card facing camera; during the orbit it stays a front-facing card (no 3D turn) while the set wheels around it (f571-614).
- Costume cue: trucker cap + work shirt with pens.
**C5 crashed driver** (in the blue car, first seen in range f590; measured n/a, head only about 25-35 px wide at f606-626 (2-3 % W)): round white head with dark outline, smug grin, behind the side window; arm (dark line) throws bundles out of the window. Body hidden. [Probably the same driver as in the crash before f358; not checked outside range.]

3. ACTION TABLE (S2)

| character | class | start_f | end_f | antic | travel | overshoot | settle | motion_type | parts | joint angles | squash | smear | secondary | evidence |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C3 | other (exits cab: door swings, he pops onto the step) | 547 | 552 | 0 | 4 (548-551) | 0 | 1 | snap with 1 in-between (551 = body rotated mid-swing) | whole body replaced, door rotates | n/a | none | none | door swing 547-551 | c3_c |
| C3 | reach/grab (raises arm, lawn chair appears in hand) | 562 | 566 | 0 | 3 | 0 | 1 | snap | arm; chair pops in at 564-565 | elbow about 110 [uncertain] | none | none | chair | c3_c |
| C3 | jump (hops down from cab step to ground) | 567 | 571 | 0 | 3 (567-569) | 0 | 2 (570-571) | snap / tween mix (body translates down-right, legs redrawn) | whole body + chair | knee bent at landing [uncertain] | none | none | chair swings | c3_c |
| C3 | sit (into the lawn chair) | 586 | 590 | 0 | 3 (586-589) | 1 (589 head 4 % H lower than 590) | 1 | tween (body slides down) + leg redraw 589 | torso + head translate down about 0.25 H; legs redrawn bent | knee about 100 (seated) | none | none | none | s_585 |
| C3 | catch (reaches up, catches a cash bundle) | 612 | 613 | 0 | 2 | 0 | 0 | snap | arm up, hand holds bundle | elbow about 120 | none | none | bundle | m_b |
| C3 | hold (holds fanned bills up) | 642 | 656 | 0 | 2 | 0 | 0 | snap then hold | arm | elbow about 90 | none | none | bills fan | c3_b |
| C5 | throw (cash bundles out of the window, repeated) | 606 | 626 | 0 | 2-3 per throw | 0 | 0 | cycle [uncertain] | arm only | n/a | none | none | bundles | m_a |

Locomotion: none (the hop is a single jump).
HOLDS: C3 544-546 (in cab, behind glass; too short); C3 553-561 (9 f; face swaps 553, 555, 558); C3 572-585 (14 f standing; blink 578; camera orbiting); C3 590-611 (22 f seated; faces 590, 599); C3 614-641 (28 f seated holding a bill; faces 623, 625, 626, 631; money pile grows on his lap); C3 643-656 (14 f; face constant toothy grin with shades).

4. FACE LOG (S2) - C3
- 521-546 in cab: half-lid smug, looking left (behind window glass).
- 548-552 neutral smirk (pops into doorway).
- 553-554 "^^" smug closed-eye grin; 555-557 grin eyes open; 558-561 grin, eyes to the side; 562-566 smug half-lid smirk (arm up); 569-570 open grin; 571 half-lid smug; 572-577 deadpan half-lid; 578 eyes closed = BLINK 1 f; 579-588 half-lid smug.
- 590 "^^" happy (snap, with the sit); 590-598 happy.
- 599-611 blank: dot eyes + small "o" mouth, looking left at the car (on "never").
- 612-622 wide round O-eyes (spectacle-like rings) + open mouth, surprise (on "made", the catch).
- 623-624 wide eyes + closed smile.
- 625 one in-between: sunglasses half down; 626 black sunglasses on + smile (snap; gag accessory) on "money" (622).
- 631-656 sunglasses + big toothy grin (on "in his" 631).
- Swaps in S2: 15 (incl. 1 blink) in 140 f = 3.2 swaps/s while visible (C3 visible about 4.0 s): consistent with guide 0.5-3.4/s, top end.
- C5: constant smug grin 590-656.
- Lip-sync: none (mouth open shapes 612-617 are not timed to VO).

5. ASSET PHYSICS (S2)

| object | class | start_f | end_f | easing | overshoot | bounces | rot | squash | blur | twos | loop | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tow truck | none (parked) | 517 | 656 | n/a | n/a | 0 | 0 | no | no | n/a | n/a | the camera moves, not the truck |
| truck door | swing | 547 | 551 | ease-out [uncertain] | no | 0 | about 20 deg/f [uncertain] | no | no | ones | n/a | |
| lawn chair (folded -> open) | other (pops in, unfolds) | 564 | 588 | snap | no | 0 | n/a | no | no | ones | n/a | appears in hand 564-565, carried 567-571, stands open behind C3 from 579 |
| cash bundle (one tracked) | fall (thrown, accelerating) | 606 | 613 | accelerating | no | 0 | about 5-10 (tumbles) | no | no | ones | n/a | samples (x,y px): 607 (560,825), 608 (570,835), 609 (590,865), 610 (595,885), 611 (605,940), 612 (610,1000); quadratic fit R2 0.995, g about 5.9 screen-heights/s2 (positions by eye on a px grid, +/-10 px) |
| cash bundles (stream) | particle burst / stream | 606 | 626 | n/a | no | 0 | tumble | no | no | ones | [uncertain] | several bundles thrown one after another from the car window to C3 |
| money pile on lap | other (grows) | 626 | 656 | step-wise | no | 0 | n/a | no | no | ones | n/a | pile of green bills grows on C3's lap |
| loose bills | particle burst (falling, fluttering) | 632 | 656 | float/fall | no | 0 | flutter | no | yes (soft motion blur on near bills) | ones | n/a | bills drop from the pile onto the gravel |
| steam from crashed car hood | stream/flow | 590 | 656 | n/a | no | 0 | n/a | no | soft | ones | [uncertain] | white wispy steam rising, semi-transparent |

Fall samples (bundle): [[607,825],[608,835],[609,865],[610,885],[611,940],[612,1000]].

6. GRAPHIC STYLE (S2)
- Set: true 3D (truck with real geometry, gloss and chrome hubcap, gravel shoulder with displaced texture, grass blades), cloud cards, painted sky.
- Set-edge lines: none on truck, road, tree. Truck sign "TREE TOWING / $ CASH ONLY $" is a hand-lettered painted board (red rough serif + dark-green-on-cream with green $), slight distress texture.
- Painted detail: gravel shoulder strongly textured (dark speckles 2-4 px), grass blades; Laplacian grid f590: 182-13462 (mixed patches).
- Palette f590: #323326 28 %, #6a6a56 27 %, #a49d87 21 %, #d3cfcd 17 %, #df5c5e 5 % (truck red accent); luma 0.47, p2 0.13, p98 0.92, sat 0.30. Warm late-afternoon sun from the back left, long shadows; lens flare/glare at f575-600 top left.
- In-world lettering on truck door: "TOWING 24 HR" white condensed sans + yellow.
- FX: steam; money particles; sunglasses gag. Gloss on truck paint, chrome wheels.
- DOF: far field soft, C3 sharp.

7. CAPTIONS (S2)

| on | off | text | dwell f | VO f | offset f |
|---|---|---|---|---|---|
| 522 | 528 | truck | 7 | 523 | -1 |
| 529 | 534 | guy | 6 | 529 | 0 |
| 535 | 543 | starts | 9 | 535 | 0 |
| 544 | 555 | parking | 12 | 544 | 0 |
| 556 | 559 | out | 4 | 556 | 0 |
| 560 | 564 | there | 5 | 559 | +1 |
| 565 | 569 | with a | 5 | 565 | 0 |
| 570 | 578 | lawn | 9 | 571 | -1 |
| 579 | 589 | chair | 11 | 580 | -1 |
| 590 | 594 | and | 5 | 592 | -2 |
| 595 | 598 | he's | 4 | 595 | 0 |
| 599 | 611 | never | 13 | 601 | -2 |
| 612 | 617 | made | 6 | 613 | -1 |
| 618 | 621 | more | 4 | 619 | -1 |
| 622 | 630 | money | 9 | 622 | 0 |
| 631 | 637 | in his | 7 | 631 | 0 |
| 638 | 652 | life. | 15 | 640 | -2 |
| 653 | 672 | Eventually, | 20 | 655 | -2 |

("The tow" 512-521 spans the join, logged under S1.) Caption face swaps line up with captions: sit + happy face on "and" (590), shock face on "made" (612), shades on "money", toothy grin on "in his" (631) = every face swap in 590-631 lands on a caption swap (+/-0 f).

8. PICTURE EVENTS FOR SOUND [picture only]: 523 camera swing (whoosh); 547-551 truck door opens; 564 chair grabbed; 567-570 hop down, landing 569-570 (thud); 586-589 sits in chair (creak); 590-656 steam hiss loop; 606-626 cash bundles thrown (whoosh each); 612-613 catch (slap); 625-626 sunglasses on (bling); 632-656 bills falling (rustle).

9. VISUAL-CHANGE LOG (S2)
- camera: 523, 528, 552, 561, 567, 592, 616, 647 (stop) = 8
- character pose: 547, 548, 551, 552, 562, 564, 567, 571, 586, 589, 606 (C5), 612, 642 = 13
- face: 553, 555, 558, 562, 569, 571, 572, 578, 579, 590, 599, 612, 623, 625, 626, 631 = 16
- prop/FX: 547 door, 564 chair, 579 chair open, 590 steam visible, 606 bundles, 626 pile, 632 falling bills = 7
- text: 18
- Longest run with only the caption changing: 647-652 (6 f; camera still, C3 holds; bills still falling, so not fully static).

VOCABULARY (S2): T, LM same as S1; C warm day, red accent (truck) vs teal (shirt) complementary; S same; CL C3 centred on the vertical axis during the orbit, horizon tilts; DL low sun backlight + flare; CM pull-out reveal then 54-f orbit with roll; MD sit 3-f tween, accessory gag in 1 in-between; CH C3 sheet above; IA hand-lettered truck board; AV face swaps on caption swaps.

---

## S3 (f657-687, 31 f)

0. SHOT TIMING: 657-687, 31 f = 1.03 s. In: dissolve 657-662 (6 f), bridge sign -> sign. Out: HARD CUT 687/688 (no blended frame), cut on VO "drives" (688, offset 0).
1. CAMERA: push-in 661-676, scale 1.107, ease-out (0.74/0.26/0.05; peak at 662, i.e. the move starts at speed during the dissolve); then hold 677-687 (11 f). Hold frames 15 / moving 16. Low camera looking up at the car door and the "SHERIFF'S OFFICE" sign (worm's-eye about 20 deg up); lens about 28 mm. Parallax n/a (push only).
2. CHARACTER: **C4 sheriff** (first f659; measured f680, crop x 0-700, y 800-1500, c4_680.jpg): head only (body hidden by the car door). Head fill width H = 286-295 px = 26.5-27.3 % W (medium-close). Fill #d2d3e5 (white head in the car's shade takes a blue-grey tint). Outline dark #2d2534 (merges with the dark car interior; width not measurable). Brown cowboy/campaign hat with darker band, outlined; gold aviator sunglasses #caa162 pushed up on the hat; heavy brown mustache with outline; half-lid dash eyes under straight brows; a white toothpick at the right mouth corner. Arms/legs/torso n/a. Shading: tint only; sits inside the 3D car as a card.
3. ACTIONS: C4 react (body) = wakes up: head lifts and rotates up about 25 deg, 667-673 (antic 0, travel 667-669 = 3 f, overshoot 0, settle 670-673 = 4 f, tween) [uncertain on exact angles]. HOLDS: C4 659-666 (8 f asleep, Z FX moving); C4 673-687 (15 f, deadpan, nothing changes).
4. FACE: 659-666 asleep, hat brim over eyes, closed "= =" eyes; 667 eyes open (wake, snap); 669-672 half-lid squint with mustache twitch; 673-687 deadpan half-lid. Blinks none. Lip-sync none.
5. ASSETS: "Z" sleep FX: flat 2D black letter Z with white outline, 2 letters (large Z at 659-661 near x 70 %, y 40 %; small z 662-663), rising and fading, each visible about 3 f; loop not long enough to measure. Patrol car: static.
6. GRAPHIC STYLE: true 3D car (green/white sheriff livery, gold star decal, light bar), true 3D brick facades with painted sign "SHOULDER ..." and window frames; flat painted blue sky with a cloud card. Palette f675: #2a3d31 39 %, #699dd2 25 %, #4c6463 19 %, #d2d5d8 9 %, #caa162 5 %; luma 0.43, p2 0.12, p98 0.88, sat 0.37. Sign "SHERIFF'S OFFICE" green board, yellow serif lettering with a star, outlined frame. No set-edge lines.
7. CAPTIONS: "Eventually," 653-672 (logged in S2); "the" 673-675 (3 f; VO 676, -3); "sheriff" 676-685 (10 f; VO 679, -3); "drives" 686-695 (10 f, spans the hard cut; VO 688, -2).
8. SOUND/PICTURE: 659-666 snoring (Z); 667 wakes [picture only].
9. VISUAL CHANGES: camera 661, 677 (stop) = 2; pose 667, 673 = 2; face 667, 669, 673 = 3; FX 659 Z = 1; text 3. Longest run with only the caption changing: **677-687 (11 f)**, camera still and C4 held; the caption swaps at 686.

VOCABULARY (S3): C cool blue-green + gold accent; CM push-in ease-out from a dissolve; CH tinted head, accessory cues (hat, aviators, mustache, toothpick); others same as S1.

---

## S4 (f688-714 in range; shot runs to 732)

0. SHOT TIMING: 688-732 (45 f = 1.50 s); in range 688-714 (27 f). In: hard cut at 688 on "drives". Out: hard cut 732/733 (outside range, seen on sheet 0721-0744).
1. CAMERA: (a) 689-692 bump: ty +1.7, +2.2 % W at 691-692 (the camera dips as if over a road crack) [picture only]; (b) 693-714 (continues) follow dolly forward behind the car: background scale 1.372 over 22 f (1.0198/f falling to 1.0027/f) = ease-out, BG tilt ty -2.8 % W. The car pulls away faster than the camera: car width about 72 % W (688) -> 65 % (700) -> 44 % (714) (by eye on the sheets, +/-3 % W), car held at x 50 % (centre) and sinking from y about 62 % to 75 % H. Type: object-follow / truck forward. Hold frames 0 / moving 27. Lens about 24 mm (strong road convergence), camera at about car-roof height. Parallax: shop facades (MG) stream outward faster than the far smoke column/tower (BG) [ratio not measured; follow-dolly, not a pan].
2. CHARACTERS: none visible (sheriff inside the car).
3. ACTIONS: none.
4. FACE: n/a.
5. ASSETS: sheriff SUV: drive/ride 688-714+, accelerating away (screen width shrinking faster each frame) [ease-in]; black smoke column from a far tower: stream/flow, slow drift, static in frame apart from camera.
6. GRAPHIC STYLE: true 3D town (brick and painted facades with signage, lamp posts), stylised road with saturated yellow double line, cloud cards and a huge soft 3D smoke plume. Palette f705: #6e9ed3 39 % (sky), #a59f9c 26 % (road), #636f7f 12 %, #cad1d8 11 %, #2f3139 11 %; luma 0.57, p2 0.16, p98 0.90, sat 0.28. Gloss on the car, contact shadow under it. No set-edge lines.
7. CAPTIONS: "out" 696-699 (4 f; VO 697, -1); "to see" 700-707 (8 f; VO 700, 0); "what's" 708-711 (4 f; VO 709, -1); "going" 712-720 (9 f; VO 712, 0).
8. SOUND/PICTURE: 688 car drives off (engine); 691-692 bump [picture only].
9. VISUAL CHANGES: camera 689, 693 = 2; prop: car recedes (continuous) = 1; text 4 in range. No hold.

---

## Character design sheets (summary)

| label | first f | measure f | H px (% W) | head aspect | outline px (% H) | torso h x w (H) | legs (H) | total (H) | arms / legs class | limb px (% H) | hand / foot % H | palette |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 ladder worker | 364 | 372 | 145 (13.4) | about 0.95 [unc.] | 3-7 [unc.] | 0.99 x 0.97 [approx] | n/a (on ladder, bent) | n/a | curved noodle / curved noodle (bent on rungs) | about 7 (4.8) | n/a | head #d8d7e9 (tinted), hat #c8762c, shirt #30965a, outline #121123 |
| C2 hi-vis worker | 385 | 420 | 118 (10.9) | n/a (hat) | 3-6 (3-5) [unc.] | 1.03 x 0.85 | 1.42 | about 3.5 [unc.] | curved noodle / straight lines (no visible knee in stance) | legs 7-8 (6.4) | hand 9-10 / foot 13-17 [approx] | head #fcf7f4, vest #b4e03c, outline #2f1c0e |
| C3 tow guy | 520 | 575 | 242 (22.4) | about 0.97 | 5-6 (2.3-2.5) | 0.86 x 0.60 | 0.89 | 2.76 | curved noodle / straight lines, bent when seated | arms 13-14 (5.4-5.8), legs 14 (5.8) | hand 8-10 / foot < 6 | head #fcf7f3 (cel band #e4d8e6), cap #f24d54, shirt #27b198, hair #4b2524, outline #201212 |
| C4 sheriff | 659 | 680 | 290 (26.9) | n/a (hat, door) | n/a (merges) | n/a | n/a | n/a | hidden | n/a | n/a | head #d2d3e5 (tinted), hat brown, aviators #caa162 |
| C5 crashed driver | 590 | n/a (head 25-35 px) | about 30 (2.8) | n/a | n/a | hidden | hidden | n/a | arm: line | n/a | n/a | head white |

## Counts summary (range 358-714)
- Frames viewed 357 of 357. Shots touched 5 (S0 tail, S1, S2, S3, S4 head); complete in range 3 (S1 156 f, S2 140 f, S3 31 f).
- Joins 4 (3 dissolves of 9, 6, 6 f; 1 hard cut). Auto: 4 confirmed (one as a hard cut), 1 rejected (442 = relight), 0 missed.
- Camera moves 21 (S1 13, S2 5, S3 1, S4 2; the sub-threshold push of S0 is not counted). 10 of them are kicks or bumps (8 in S1 counting the "nails" jolt, 1 swing kick in S2, 1 bump in S4).
- Characters 5 (C1-C5). Actions 16. Assets 20 (JSON rows; the S0 pollen fleck and the parked truck are not counted). Caption events 41 (incl. "So" tail and "going" running past 714). Face swaps 35 (+2 blinks).
- Visual-change classes (all shots): camera 30, character pose 28, face 32, prop/FX 22, text 41.

## NEW vs master guide (with frame evidence)
1. **Camera kicks on landings, impacts and emphasis words, many per shot.** S1 has 7 short punch-in kicks (393, 404, 410, 446, 459, 483, 501) plus one on "nails" (378-379); each = +2.5 to +6.8 % scale and -0.8 to -1.25 % W tilt in 2-3 f, then a 4-6 f ease-out return (camA 393-402: cumulative scale 1.000, 1.035, 1.059, 1.068, 1.062, 1.049, 1.035, 1.021, 1.012, 1.011). Guide m.5 has shake on impact 1-3 per VIDEO; here it is a regular device (8 in 5.2 s) and also used on non-impact emphasis words ("miss" 460).
2. **Slam-in prop pops at 121 % -> 100 % in 3 f with no pre-frames**: arrow 390-393 (595 -> 491 px), board 407-410 (255 -> 211 px); the camera kick starts on the frame the prop reaches 100 %. Not in the guide as numbers.
3. **Relight inside a take instead of a join**: day -> dusk over 18 f (436-454), mean luma 0.54 -> 0.30, marquee bulbs become the key; the auto-join detector flags it (442/16) and it must be rejected. Guide b mentions in-shot ramps (18 f) for #10; this confirms the 18 f length and shows the palette-per-beat flip can happen inside one take.
4. **156-frame one-take (S1) with 13 camera moves**, including a 10-f orbit (380-389, peak 8.6 % W/f) and a 2.07x pull-out (463-499) to reveal the crash; supports "takes, not cuts".
5. **Orbit round a seated character with Dutch roll**: 561-614, linear core 3.0 % W/f for 25 f, horizon rolls to about 9 deg and stays tilted while he gets rich (601-656). Guide e says "no roll except a slight roll on dives"; here a roll of about 9 deg is used on a comic "winning" beat.
6. **Head cel band**: C3 head has a flat shadow band #e4d8e6 on the shaded side, about 17 % of H wide with a 10 px soft edge (f575). Heads also take scene tint: C1 #d8d7e9 in leaf shade (f372), C4 #d2d3e5 inside the car (f680). Guide c says "take scene tint" but gives no band.
7. **Face-swap-on-caption**: in 590-631 every C3 face swap lands on a caption swap frame (590 "and", 599 "never", 612 "made", 626 shades during "money", 631 "in his").
8. **Accessory gag with one in-between**: sunglasses half-down at 625, on at 626.
9. **Sit as a 3-f tween** (586-589) with a 1-f overshoot and a leg redraw; jump-down 567-571 in 3 + 2 f. Matches guide "1-4 f snaps" but adds the tween variant.
10. **Hard cut on the verb** "drives" (688, offset 0) from a held 11-f still close-up (677-687) into a moving follow shot.
11. Dissolve curves here are nearly linear (about 13-17 %/f) without the long soft shoulders of guide b (.08 .17 .32 ...).
12. Caption offsets in range: 41 events, on-frame minus VO word frame from -4 to +1 f, median -1 f (guide 0-3 f before: agrees).

## CLONE SPEC (most codable parameters from this range)
1. camera_kick = punch-in +3 % scale/f for 2 f (+6 % peak), tilt -1 % W/f for 2 f, then 5 f ease-out return; trigger on prop landing frame or emphasis word (+/-1 f). Evidence f393-402, f459-462, f483-486, f501-504.
2. kicks_per_shot = up to 7-8 in a 5 s take (S1).
3. prop_slam_in = appear at 120 % scale on frame 0, 100 % at frame 3, linear-to-ease-out, no blur; kick starts frame 3. Evidence arrow f390-393, board f407-410.
4. orbit_whip = 10 f, ramp 1 f to 8.6 % W/f, ease-out over 7 f, total 42 % W (f380-389).
5. orbit_character = 54 f: 6 f ease-in, 25 f linear at 3.0 % W/f, 23 f ease-out; roll to 9 deg; pivot on the character (ground under him ~0 travel). Evidence f561-614.
6. pull_out_reveal = scale 0.48 over 37 f (ease-in-out then ease-out) to reveal the crash (f463-499); 0.44 over 24 f to reveal the truck (f528-551).
7. in_shot_relight = 18 f linear ramp, luma 0.54 -> 0.30, then emitters take over (f436-454).
8. dissolve_len = 6-9 f, near-linear 13-17 %/f; bridge = matching sign/plate at the same screen spot (f361-369 "0" -> head; f657-662 sign -> sign).
9. hard_cut = on the action verb, offset 0 f (f688 "drives").
10. caption = cap 53 px, baseline 1376 px (71.7 % H), hard swap, on -4..+1 f vs VO (median -1), dwell 3-20 f (median 9).
11. head_H medium = 22-27 % W (C3 242 px, C4 290 px); wide 11-13 % W (C1, C2).
12. outline = 5-6 px on a 242 px head (2.3-2.5 % H), maroon-brown #201212, not black.
13. body (C3) = torso 0.86 x 0.60 H bean, legs 0.89 H, total 2.76 H; limbs 13-14 px (5.4-5.8 % H) single dark lines, mitten hands 8-10 % H, no feet shapes, no fingers.
14. head_shading = flat cel band, 17 % H wide, about 10 % darker (#e4d8e6 on #fcf7f3), 10 px soft edge, on the side away from the key.
15. face_swap_rate = 3.2 swaps/s on a featured character (C3 S2), blink 1 f (578), swaps on caption frames.
16. character_pose = hold 9-41 f, change in 1-4 f (snap or tween), at most one in-between (551, 625).
17. cash_throw = thrown bundle accelerates with g about 5.9 screen-heights/s2 (R2 0.995), lands in hand in 6 f (f607-612).
18. lowered_placard = decelerating descent (fit g -5.0 H/s2, R2 0.999), 1 rebound of 7 px (f423-433), drop into slot 444-446 + kick.
19. hold_share = 0.14-0.16 in long takes (S1, S2); longest still run 7-10 f; only a short close-up (S3) holds 11 f.

## Open [uncertain] items
- C1, C2 outline width (contaminated by ladder, collar, hair); C4 outline (merges with dark interior).
- C1/C2 head aspect and total height (hats hide the head top; C2 total 3.5 H is an estimate).
- Joint angles are by eye on 1080 crops (+/-15 deg), not measured with line fits.
- Orbit 380-389 scale (0.64) and parallax ratio (0.82) are unreliable (per-frame motion up to 8.6 % W, strong parallax).
- Horizon roll in S2 (about 9 deg) is by eye; camA rot sum (19.5 deg) disagrees.
- Car pitch angles and the teal car's exact entry frame (491 vs 492).
- C5 cash-throw cadence (stream of several bundles; spacing not resolved).
- Marquee bulb loop period not measured.
- C1 blink at 446-447 (small head; could be a look-down).
- Sheet-read caption frames 529 "guy", 535 "starts", 673 "the", 676 "sheriff", 686 "drives" were not confirmed by the white-pixel change detector (captions over white truck/car parts); read by eye on the every-frame sheets.
- Leg/foot numbers for C2 are from scanlines on one frame only.
