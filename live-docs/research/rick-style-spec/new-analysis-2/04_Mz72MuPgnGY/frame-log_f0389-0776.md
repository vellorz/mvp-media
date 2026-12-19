# Frame log — #04 Mz72MuPgnGY "Why Sailors Carried Storm Oil" (16,853,441 views) — frames 389-776

- Video: 1080x1920, 30 fps, 1937 f. Range f389-776 (12.93-25.83 s) = 388 frames. **All 388 frames viewed** (every frame on the every-frame sheets; fast motion and every face/action re-opened on single-frame full-res strips).
- Sheets opened (in order, 19): sheet_f0361-0384 (context before), 0385-0408, 0409-0432, 0433-0456, 0457-0480, 0481-0504, 0505-0528, 0529-0552, 0553-0576, 0577-0600, 0601-0624, 0625-0648, 0649-0672, 0673-0696, 0697-0720, 0721-0744, 0745-0768, 0769-0792, 0793-0816 (context after).
- Single full-res frames opened: f400, f520, f576, f650, f700, f705, f745 (plus crops). Consecutive-frame strips made from frames-1080 (own PIL/cv2 strip tool instead of `rea-video tiles`, same purpose): /root/work/zoom/04_s575, 04_s583, 04_s559, 04_s568 (join/fast motion), 04_cap403, 04_s2a (389-402), 04_s2b (420-438), 04_s2c (439-456), 04_s2d (476-494), 04_s3a (520-555), 04_s4a (566-580), 04_s4b (590-612), 04_s4c (629-664), 04_s4d (665-682), 04_s4e (630-641), 04_s5a (692-718), 04_s5b (719-748), 04_s5c (749-776), crops 04_c400cap/chef, 04_c520(b), 04_c650(legs), 04_c700, 04_c745, 04_c576.
- Tools: python cv2 4.14 / PIL: flood-fill head boxes, luminance run profiles (outline/limb px), template tracking (parallax), least-squares blend weight per frame (dissolves, caption band masked), caption-band change detector, camA.csv (tool A camera track) with the v3.1 move rules (speed >= 0.05, runs >= 4, gaps <= 2 bridged, 4-template ease fit).
- rea-video VIDEO.md: **/root/work/out/04_Mz72MuPgnGY/VIDEO.md does not exist** — no comparison possible.
- Narration words: transcripts/txt/04_Mz72MuPgnGY.words.tsv (word frame = t*30+1).

## Shot table

| shot | first f | last f | dur (blend-to-blend) | dur (join-mid to join-mid) | in | out | content |
|---|---|---|---|---|---|---|---|
| S1 (tail) | <361 | 391 | — | — | — | dissolve 380-391 | wide: ship deck, captain + chef pointing at clouds (only 389-391 in range, blended) |
| S2 | 380 | 501 | 122 f / 4.07 s | 386→495 = 109 f / 3.63 s | dissolve 380-391 | dissolve 490-501 | MCU captain + chef at rail; "Steer into the storm", captain yells |
| S3 | 490 | 573 | 84 f / 2.80 s | 495→568 = 73 f / 2.43 s | dissolve 490-501 | dissolve 563-573 | chef pours oil from copper pot; camera follows the stream down to the sea |
| S4 | 563 | 692 | 130 f / 4.33 s | 568→684 = 116 f / 3.87 s | dissolve 563-573 | match dissolve 677-692 | ONE continuous take: pirate swings hook → pan past pirate hull → fly over Gravy Boat stern following the hook → hook clangs off rail by chef → 21-f pull-out to captain at wheel → slow push |
| S5 (head) | 677 | >776 | — | — | match dissolve 677-692 | (beyond range; push-through ~f793-803) | pirate deck: two pirates toast, dolly through them to pirate captain ("Why waste a cannonball…") |

Joins in range (3-97 % blend-weight rule, caption band masked; by-eye range in brackets):
| # | first blend f | last f | len | type | bridge | auto csv |
|---|---|---|---|---|---|---|
| J1 | 380 | 391 | 12 (eye 381-391) | dissolve | same captain+chef pair, wide → MCU; no exact position match [uncertain] | 387/len 4: **confirmed as a join, start/length corrected** (weights 0.06 @380 … 0.94 @391) |
| J2 | 490 | 501 | 12 (eye 492-500) | dissolve | same pair MCU → wider; not position-matched | 483/len 16: **confirmed join, start corrected** (f483-489 show no ghost; weight ≤ 0.035 until f490) |
| J3 | 563 | 573 | 11 (by eye; weights unusable, residual 52-89 because both shots move fast) | dissolve during motion | none; outgoing camera tilting down at up to 8.4 % W/f, incoming panning | **missed by auto — added** |
| J4 | 677 | 692 | 16 (eye 679-690 = 12) | match dissolve | head→head: captain head (x≈12 % W, y≈60 % H) becomes bandana pirate head (x≈17 % W, y≈60 % H) | **missed by auto — added** |
| — | 774 | — | — | rejected | — | 774/len 8: **rejected** — no ghost on f770-784, blend residual ≤ 12 (just the continuing push-in on the pirate captain + face swaps) |
| — | 577-580, 588-590 | — | — | not joins (checked frame by frame, 04_s575/04_s583) | in-shot FG pass of the dark pirate hull and fly-over of the stern inside one camera move | — |

---
## S2 — f380-501 (MCU captain + chef at the rail)

**0. Timing.** First blended f380, pure f392-489, last blended f501. 122 f (4.07 s). In: dissolve 380-391 (12 f). Out: dissolve 490-501 (12 f). Only f389-391 of the incoming dissolve are in my range.

**1. Camera.** One move: f392-482 **push-in**, scale 1.135, drift pan 6.4 % W (background and characters drift right → camera pans left), tilt −2.8 % W, ease **in-out** (cosine fit err 0.047), peak f444; steps 0.107 / 0.234 / 0.081 % W per frame at 10/50/90 %. Locked: nothing; slow creep. Not following anyone; frames the pair, captain left third, chef centre-right, pot right edge. Near-hold f483-489 (speed 0.035-0.08; still frames 483-487), then dissolve. Still frames (<0.05) in 392-489: 10 (f394, 429, 471, 476, 480, 483-487); moving 88. Parallax (template tracking f430→445): captain hat +44 px, mast +37 px, clouds +1 px → the sky is a far card/dome that hardly moves; FG:BG ratio ≫10 [uncertain, sky only]. Depth layers 3: FG rail (bottom 30 %, soft) + pot; MG characters + mast; BG storm sky with painted clouds, distant island. Lens: medium-tele feel (~50 mm), eye height slightly below heads; rail in FG slightly soft; no haze in MG.

**2. Characters** — C1 captain and C2 chef first seen here (design sheets below).

**3. Actions.**
| char | class | start | end | ant | travel | over | settle | type | notes |
|---|---|---|---|---|---|---|---|---|---|
| C1 | turn | 394 | 395 | 0 | 1 | 0 | 0 | snap | f389-393 we see the back of his head (blank white disc under the hat, no face); f394 a front face with O-eyes, sweat drop, blush is simply there. 1-frame redraw, no in-between. |
| C2 | point | 405 | 425 | 0 | 2 | 0 | 0 | snap | straight one-line arm (rigid card, elbow 180) + dot hand rises behind captain's hat on "the storm" (f404). Hand dot only f405, arm f406; held f406-423; down f424 (dot), gone f425. |
| C2 | react (body) | 431 | 434 | 0 | 3 | 0 | 0 | snap | smug "lean back" carried only by the toque: rotates ~0→15→35→40° clockwise f431-433, held f434-490, snaps upright on f491 (1 f). Head and torso do not move. [angle visual ±10°] |
Holds: C1 body f394-488 (95 f; only face/mouth/sweat change); C2 body f392-404 (13 f, mouth), f425-430 (6 f), f434-490 (57 f, eyes closed, mouth small). No squash/stretch, no smear.

**4. Face log.** C1: 394 worried O-eyes + sweat + pink blush; 415 eyes up/squint; **blink 416-417 (2 f, "= =")**; 418 O-eyes; 424 grimace mouth; 425 wavy frown; 426 eyes squeezed; 427 angry brows/eyes shut; 428 angry yell open mouth; lip-sync yell **428-488** (shapes change every 1-3 f, ≈2 f/shape: open, wide, round, small, teeth); 489 sweat drop back; 490 mouth small; 491-494 dejected closed eyes (into dissolve). C2: 390 half-lid side-eye flat mouth; **lip-sync 393-419** on the quoted line "Steer into the storm" (≈2 f/shape: open f393-395, small 396-397, open 398-400 …); 420 half-lid flat; 429 lids lower; 430 smug eyes closed; 434-490 closed "– –" smug; 492 half-lid side-eye.
NOTE: the captain's mouth moves on reported speech ("The captain yells that they'll never survive it") — not a quote.

**5. Assets.** Sweat drop on C1 (pops on f394 with the turn, stays to f488, re-drawn larger f489) — scale pop 0 f. Toque rotation 431-433 (~13°/f). Sails/flag static. No particles.

**6. Graphic style.** True-3D lit ship set (mast with dark binding bands, yellow-brown rail with dark plank lines 2-4 px, ochre wood with painted grain), FG rail big and soft. Sky: painted navy storm card #38437c with light cumulus at top left (f400), very low detail (Laplacian var 0-3 on sky patches). Palette (k-means f445): #38437c 37 %, #de9541 18 %, #f7f3f0 17 %, #331a1b 14 %, #be391b 12 %. Grade f445: luma 0.450, p2 0.078, p98 0.996, sat 0.547. Key: soft daylight from upper left on rail; characters flat; captain coat has a white specular rim streak on its left edge. No vignette, no bloom. In-world text: none. FX: sweat drop (flat cyan 2D). Copper pot: glossy CG with yellow outline rim.

**7. Captions.** steer 383-396 (word f386, on −3), into 397-403 (f398, −1), the storm. 404-423 (f404, 0), The captain 424-437 (f424, 0), yells 438-448 (f439, −1), that 449-452 (f449, 0), they'll 453-457 (f453, 0), never 458-468 (f458, 0), survive 469-484 (f470, −1), it, and 485-493 (f484, +1), all 494-497 (f495, −1). All hard swaps, no pop/scale; caption sits across the characters' chests (f400 "into" over chef's apron/rail). Quoted word printed lower-case with no quote marks ("steer").

**8. Picture events (audio).** 394 snap turn + sweat pop; 405 arm up; 428 yell starts; 431 toque tilt; 491 toque snaps back [all picture only].

**9. Visual-change log.** camera start 392; camera change (ease peak) 444, near-stop 483; character pose 394, 405, 406, 424, 431-433, 491; face swaps ≈ 18 + lip-sync runs; text 12 swaps. Counts: camera 3, pose 6, face ≈ 18 discrete + 2 lip runs, FX 2, text 12. Longest run with only the caption changing: none (lip-sync or camera always moving); longest run without a body pose change: f434-490 (57 f) carried by the yell lip-sync + push-in.

## S3 — f490-573 (chef pours the oil)

**0.** 84 f / 2.80 s. In J2 (490-501), out J3 (563-573).

**1. Camera.** M1 f501-546 **push-in** scale 1.322, tilt 4.6 % W, pan 1.6 % W, ease **out** (fit 0.071), peak f507 (0.52 % W/f), steps 0.495 / 0.332 / 0.096. Follows chef: he is brought from x≈40 % to centre-left and held at head y≈33 % H while the captain leaves frame left by the camera move (f505-517, no walk). Still f547-548 (2 f). M2 f549-562 (continuing to 567 inside the dissolve) **tilt down + pull-out following the oil stream** to the sea (object-follow): scale 0.78, pan −24.8 % W, tilt −56.1 % W (to 567: −82 % W), ease **in** (fit 0.033), speed 0.18 → 5.6 → 8.35 % W/f at 10/50/90 % — the fastest motion lands in the dissolve. Hold 2, moving 82. Parallax: n/a (no measurable pan of ≥ 8 f with two clean layers before blending). Layers 3 (deck+chef+pot / rail and hull / sea). Lens feel ~35 mm, camera above eye level looking down on deck.

**3. Actions.** No body action: C2 body hold f501-562 (62 f) — face only; pot held steady at ~45° tilt, stream pours continuously. Captain exits frame left via camera only.

**4. Faces.** C2: 501-523 half-lid smug (521 small "o" mouth); **524-525 wink/one-eye squint (2 f)**; 526-528 smirk; **lip-sync 529-551 on the quoted "Trust the oil"** (≈1.8 f/shape: flat, smile-open, small, open, big open …); 552-562 smug closed mouth. C1 (until he leaves, 499-512): frown + sweat drop.

**5. Assets.** Oil stream (thin yellow line with darker dashes, flat 2D-looking, wiggling) f496-573, stream/flow; splash ring (dotted white circle) on the sea f557-568, small 2D loop. Copper pot static.

**6. Style.** Deck: 3D planks with painted grain, plank seams 2-4 px dark brown (#310900 darkest), rail teal panels; hull red/cream bands with dark outline. Sea: bright blue animated texture with white caustic web. Palette f530: #d39943 41 %, #292827 24 %, #eaf4f2 14 %, #95532a 11 %, #8ebfee 7 %. Grade f530: luma 0.537, p2 0.059, p98 0.996, sat 0.578. Sun from upper left, soft deck shadows; contact shadow under chef. Gloss on pot.

**7. Captions.** he gets 498-506 (word "he" f499, −1), back is 507-525 (f507, 0), trust 526-539 (f526, 0), the oil. 540-556 (f541, −1), But 557-560 (f557, 0), then a 561-573 (f562, −1). Hard swaps; "trust" lower case, no quote marks.

**8. Picture events.** 549 fast tilt starts (whoosh); 557 oil hits water (splash).

**9. Changes.** camera start 501, peak 507, stop 547, start 549, peak 561; pose 0; face ≈ 6 + lip run; FX 2; text 6. Longest run where nothing but the caption/camera changes: f501-520 (20 f, chef face static, push-in).

## S4 — f563-692 (one take: hook throw → fly-over → clang → reveal captain)

**0.** 130 f / 4.33 s. In J3 (563-573), out J4 (677-692, match dissolve head→head).

**1. Camera (deep).**
| move | start | end | type | size | ease (how) | follows |
|---|---|---|---|---|---|---|
| M1 | 574 | 602 | compound: pan right past the dark pirate hull (FG wipe f577-580), then fly forward over the Gravy Boat stern (f586-590) and along its deck | tracker scale 8.1 (3D fly-through, not a zoom), pan −50 % W, tilt −28 % W | **linear** (fit 0.043): 4.6 / 5.6 / 5.3 % W per f — near constant speed | the thrown hook: held in upper-left (x 5-35 % W, y 25-35 % H) from f580 to f598 — a tracking shot on a prop |
| M2 | 603 | 610 | swing back right/up | scale 1.13, pan +13 % W, tilt +7 % W | ease-in-out, peak 606 (3.9 % W/f), ends 0.36 at f610 | hook recoiling off the railing |
| M3 | 611 | 631 | **pull-out + pan** (reveal) | scale 0.236 (≈ 4.2× wider), pan 86 % W, tilt 16 % W | ease-in-out, peak f618 (8.2 % W/f); steps 5.4 / 7.3 / 2.3; ends 1.47 @630 → 0.50 @631 → 0.01 @632 = a short braked stop | none (reveals captain at the wheel, chef small at the rail far right) |
| hold | 632 | 638 | 7 f static | — | — | captain steps to wheel |
| M4 | 639 | 685 | slow push-in into the dissolve | scale 1.30 | ease-in (639-677, fit 0.086), peak 665 (0.48 % W/f) | captain at wheel |
Hold 7 f, moving 123. Parallax (template tracking f575→577): FG pirate/hull 75-123 px/f vs BG Gravy Boat sails 54 px/f → FG:BG ≈ 2.5 (1.4-3.6) [uncertain; pirate also moves]. Layers 3: pirate ship hull + pirate (FG), Gravy Boat (MG), sea + storm sky + waterspouts (BG). Lens: wide (~24 mm) in the fly-over (strong perspective on deck), camera high (crane height) looking down. Rotation small (≤ 0.7°/f) — no roll.

**3. Actions.**
| char | class | start | end | ant | travel | over | settle | type | notes |
|---|---|---|---|---|---|---|---|---|---|
| P1 | throw | 569 | 578 | 7 | 2 | 0 | 0 | cycle (wind-up) + snap release | hook circled overhead, straight one-line arm (elbow 180), white 2D speed-arc lines f569-575 (smear substitute), release f576-577; leaves frame 578-579 by the pan. Parrot on hat is rigid (no secondary). |
| C1 | walk (step) | 635 | 638 | 0 | 4 | 0 | 0 | tween | small step/slide toward the wheel during the camera hold [uncertain] |
Holds: C2 at rail f595-630 (36 f, deadpan; the hook clangs beside him and he does not react); C1 f639-682 (44 f; only face swap at 646, wheel turns in front of him; hands hidden behind the wheel).

**4. Faces.** P1: 566-573 angry squint + gritted teeth; 574 sly one-eye squint; 575 grin; 576-577 wide-eyed grin. C2: half-lid deadpan 599-630. C1: 629-645 dazed O-eyes + sweat; 646 gritted-teeth fear grin, held to 682. No blinks.

**5. Assets.** Hook swing f569-575 (rotation, speed lines 7 f); hook flight f576-601 (rigid translate, rope trailing back to the pirate; camera-followed so screen speed is low while world speed is high); **impact sparks f602-607** (2D white/yellow star burst at the rail, 6 f); hook recoil/bounce off f603-612 (1 bounce); ship's wheel rotating f649-682 (rigid rotate, rate [uncertain]); sea texture loop throughout (loop length [uncertain]); oil stream still pouring by the chef f599-630.

**6. Style.** Two 3D CG ships with black toon outlines on hull edges and rigging; striped red/white sails; "GRAVY BOAT" serif lettering on the stern nameboard (in-world text, cream on teal, f583-590). Sharp rigging shadows on the deck (f625-680). Storm sky navy #1c1629 with grey fog bank and waterspouts on the horizon (haze on far layer). Palette f600: #bfe1f7 32 %, #ca9249 24 %, #3e2f20 17 %, #73bdf4 15 %, #5d7a86 10 %; f660: #1c1629 33 %, #854e28 27 %, #c2dbeb 16 %, #585e7d 11 %, #d0954d 11 %. Grade f600 luma 0.611 / p2 0.086 / p98 0.973 / sat 0.465; f660 luma 0.385 / p2 0.043 / p98 0.953 / sat 0.568.

**7. Captions.** grappling 574-590 (f574, 0), hook 591-595 (f591, 0), clangs 596-609 (f597, −1), off 610-613 (f610, 0), the railing. 614-630 (f614, 0), So 631-634 (f631, 0), the captain 635-648 (f634, +1), turns 649-657 (f649, 0), the 658-660 (f658, 0), wheel. 661-670 (f661, 0), And the 671-676 (f671, 0), pirates 677-690 (f677, 0).

**8. Picture events.** 569 whirl; 576 throw; 579 hull FG pass whoosh; 588 fly-over stern; **602 clang + sparks (VO "clangs" f597 → picture +5 f)**; 604 scrape-off; 611 pull-out whoosh; 649 wheel creak.

**9. Changes.** camera: starts 574, 603, 611, 639; stops 610/631. pose 3 (569, 576, 635); face 6; FX/prop 6 (swing, flight, sparks 602, recoil 603, wheel 649, oil); text 12. Longest run with only caption changing: f639-645 (7 f; camera creeping, nothing else).

## S5 — f677-776 in range (pirate deck)

**0.** In J4 (677-692). Continues past f776 (exits around f793-803 by a push-through over the pirate captain's head, outside range).

**1. Camera.** M1 f691-704 push-in scale 1.19, tilt −5.3 % W, ease-in (peak 703, 1.39 % W/f). M2 f705-728 **dolly forward between the two FG pirates** (they slide out of frame bottom-left / right = FG pass), scale 1.80, pan 10 % W, tilt 15 % W, ease-in-out, peak f718 (3.19 % W/f), steps 1.50 / 3.16 / 1.17. M3 f729-776 (continues) slow push-in on pirate captain, scale 1.284, tilt 5.9 % W, ease-out (fit 0.046), peak 730, steps 0.505 / 0.221 / 0.119. Still frames: 0 of 100. Parallax: FG P3 head vs BG ship (template, f705→709): FG +44/−29 px, BG −48/−75 px (opposite directions = dolly expansion, not a truck) → ratio [uncertain]. Layers 3: FG P2/P3 + gold rail pegs; MG P4, P1, cannon, cannonball stack; BG red bulwark, Gravy Boat on the sea, waterspouts, storm sky. Camera low, ~35 mm.

**3. Actions.**
| char | class | start | end | ant | travel | over | settle | type | notes |
|---|---|---|---|---|---|---|---|---|---|
| P2 | lift (toast) | 702 | 711 | 0 | 8 | 0 | 0 | tween | mug from waist to centre; clink ≈ f710; other arm akimbo, elbow ≈140° (visual, f700) |
| P3 | lift (toast) | 703 | 710 | 0 | 7 | 0 | 0 | tween | mug to centre; other hand on hip |
| P1 | lift | 743 | 745 | 0 | 2 | 0 | 0 | snap | raises hook pole in front of face |
| P1 | point | 764 | 766 | 0 | 2 | 0 | 0 | snap | hand/pole up + frown swap, held to 776 |
Holds: P2 686-701 (16 f), P3 686-702 (17 f) — laughing faces only; P4 719-776 (58 f, akimbo, only face/mouth); P1 746-763 (18 f).

**4. Faces.** P2/P3 laugh "^ ^" open mouth 686-717. P4: 719 smug one-brow smirk; 723 grin; 724-725 closed-eye smirk; 726 smile; **lip-sync 727-776 on the quoted "Why waste a cannonball…"** (mouth changes almost every frame: 41 changes > threshold in 49 frame pairs by tracked mouth-box difference → ≈1.2-2 f/shape [uncertain, tracker noise]); expression layer over the lip-sync: 727-738 smug half-lid, 739-754 eyes closed, 755-758 half-closed, 759-764 raised brow, 765 closed, 766-776 raised-brow smirk. P1: 720 wink smile; 723-726 grin; 727-763 blank wide O-eyes; 765-776 frown squint.

**5. Assets.** Mugs (rigid translate with hands); **beer foam splash f711-716** (white 2D cartoon puffs/circles, particle burst, 6 f); cannon fuse smoke wisp f728-748 (thin white curl, float); sea loop.

**6. Style.** Pirate ship deck: lighter, desaturated planks with long character cast shadows (sun low, behind-left); red bulwark #b11126 with dark rim; gold pegs; cannon gold (#fcfc60) faceted low-poly look with toon outline; cannonball stack dark #44353a. Far layer hazed (Gravy Boat and waterspouts paler). Palette f740: #d7a354 36 %, #2c1628 26 %, #51506b 18 %, #dbe2f5 10 %, #b11126 8 %. Grade luma 0.447, p2 0.071, p98 0.992, sat 0.572.

**7. Captions.** couldn't 691-701 (f692, −1), be happier. 702-722 (f703, −1), Why waste 723-736 (f724, −1), a cannonball 737-756 (f737, 0), when the storm 757-773 (f758, −1), will 774-(776) (f773, +1). Caption cap/ascender top y 1323, baseline y 1376 (71.7 % H) at f745, centred (x 300-777).

**8. Picture events.** 710 clink; 711 foam splash; 728 fuse smoke.

**9. Changes.** camera 691, 705 (dolly), 718 peak, 729; pose 4; faces ≈ 16 + lip run; FX 2; text 6. Longest run with only caption + camera: none ≥ 6 f (P4 mouth always moving after 727).

---
## Character design sheets (H = head fill width at 1080 W)

**C1 — Gravy Boat captain** (measure f400 crop x 30-400, y 950-1220; body f650 crop x 200-420, y 1300-1700)
- Head: round disc, fill #fffefb, H = 332 px at f400 (31 % W; MCU), 146 px at f650 (wide). Head aspect ≈ 0.99 (estimated as 2×(chin − widest row)/width; top hidden by hat). Outline near-black #0f0000, ≈ 8 px at H 332 (2.4 % H) on the left edge (right edge merges with dark coat/sky) [uncertain].
- Hat: navy bicorne, half-lens shape with thin gold-yellow trim line, red/white roundel cockade; hat ≈ 1.3 H wide. Sweat drop cyan (2D).
- Eyes: big white ovals with 9 px dark ring and dot pupil, touching each other; height 64 px = 19 % H, spacing 70 px = 21 % H, eye centre 51 % of head height above chin. Brows: none in neutral; angry brows drawn as dark wedges. Nose: none. Mouth: hidden by brown mustache (#7a4a2a-ish, ribbed strokes); visemes when yelling (open, wide, round, teeth). Blush pink oval on cheek. Ears none. Neck none (head sits on torso, gold fringe collar).
- Torso: rounded bean, widest low, 0.96 H tall × 0.97 H wide (f650: 140 × 141 px vs H 146), navy-blue #2a4bbe, red belt band, 4 yellow buttons, gold fringe epaulette line, white specular rim streak on left edge (glossy). 
- Arms: hidden in every frame of the range (inside costume / behind wheel) → "hidden".
- Legs: two thin dark lines (#2c0f00), slightly curved (curved noodle), 9 px thick = 6.2 % H, length 1.27 H; foot: one short toe flick ≈ 0.24 H (35 px) [uncertain]. Total height ≈ 3.2 H (head top estimated).
- Shading: flat fills + specular rim; casts shadow on deck (f650); takes scene tint; flat card that "turns" only by redraw (back view f389-393 → front f394).
- Costume cue: bicorne + mustache + epaulettes.

**C2 — chef** (f400 crop x 460-830, y 840-1110; body f520 crop x 250-800, y 300-1300)
- Head: circle, fill #fffdfb, H = 349 px at f400 (32 % W), 286 px at f520. Aspect ≈ 0.98. Outline #0e0000 ≈ 9 px (left edge, 2.6 % H) [uncertain, dark background].
- Toque: tall white pleated hat (thin grey pleat lines), puffed top, ≈ 1.2 H wide, ≈ 1.0 H tall; hat rotates as an acting device.
- Eyes: black half-ovals under a lid line ("half-lid"), dark part 23 px wide, eye+lid 44 px tall = 12.6 % H; spacing 90 px = 26 % H; eye centre 46 % of head height above chin. Brows: thin arcs, one raised (side-eye). Nose none. Mouth: small dark shapes; visemes open, big open, small, flat, smile-open. 
- Torso: white tube with apron (apron pocket rectangle, waist line), red neckerchief triangle, 0.97 H tall × 0.64 H wide (f520: 277 × 183 px).
- Arms: one straight dark line to the pot handle / pointing up, elbow never bent in range → rigid card; hand = dark dot.
- Legs: two straight dark lines, hidden by caption at feet in every full-body frame → leg length [uncertain].
- Shading: flat white, faint grey; contact shadow on deck.

**P1 — hook pirate with parrot** (f576 full frame; f745 BG)
- H 219 px (f576), head aspect ≈ 0.9 (hat-occluded, low confidence). Brown tricorn-ish round hat #895e4b with a green parrot (#20d041, red crest) sitting on it. Brown coat #8f5844, blue tie #3ccef3, gold belt buckle. Torso 1.0 H × 0.64 H, legs 1.32 H (thin straight lines, 13 px at H 156 on f745 ≈ 8 % — H underestimated there). Arms: throwing arm straight; other arm bent at elbow onto belly → jointed 2-segment. Faces: gritted angry, sly squint, grin, blank O-eyes, frown.

**P2 — bandana pirate** (f700, crop y 500-1920)
- H 261 px, aspect ≈ 0.98; blue bandana #244bca with white polka dots, knot on side; laugh "^ ^" eyes; orange shirt #ff9428 with glossy highlight, dark belt #391b11 with gold buckle. Torso 1.0 × 1.0 H (heavy bean), legs 1.34 H, leg thickness 17 px = 6.5 % H, total ≈ 3.3 H. Arms: one-line jointed limbs, akimbo arm elbow ≈ 140° (visual), dark round mitten hand ≈ 10 % H. Long cast shadow on deck.

**P3 — eyepatch pirate** (f700)
- H ≈ 295 px (visual; flood fill leaked), black skullcap #1d0c1f, eyepatch strap, gold earring ring; black suit #210a24 with white shirt V. Torso 0.95 H × 0.56 H (tall thin bean), legs 1.19 H, 17-18 px thick. Jointed arms, hand on hip.

**P4 — pirate captain** (f745, crop y 400-1700)
- H 289 px, aspect ≈ 0.98; dark purple bicorne #250030 with gold trim, gold skull badge, big white feather; curly black mustache; red coat #c6002c with yellow vertical piping, glossy specular band, gold fringe collar, white jabot. Torso 1.0 H × 0.87 H, legs 1.33 H, 18 px thick = 6.2 % H. One arm akimbo (jointed), other hand on cannon.

Common construction (all 6): white disc head with monoline near-black outline; costume = one flat colour block + 1-2 cue props (hat, mustache, parrot, eyepatch); bean torso ≈ 1.0 H; stick legs 1.2-1.35 H at ≈ 6-6.5 % H thickness; no fingers; hands are dark dots/mittens; feet are line ends or tiny toe flicks; glossy specular streaks on costumes (new vs flat).

---
## Counts summary (range f389-776)
- Shots touched: 5 (S1 tail, S2, S3, S4, S5 head); complete in range: 2 (S3, S4). Joins in range: 4 (3 dissolve, 1 match dissolve); 2 confirmed from the auto list, 2 added (missed), 1 auto candidate rejected (774).
- Camera moves: 10 (+ 1 hold of 7 f). Characters: 6 (C1, C2, P1, P2, P3, P4) + parrot prop. Actions: 9 (+ 10 holds). Faces: 43 logged swaps + 4 lip-sync runs. Assets: 12. Caption events: 35. Sound-picture events: 18.
- Dissolve lengths in range: 12, 12, 11, 16 (eye 11-12) f.
- Caption on vs word start: offsets −3, −1, 0, 0, −1, 0, 0, 0, −1, +1, −1, −1, 0, 0, −1, 0, −1, 0, 0, −1, 0, 0, 0, +1, 0, 0, 0, 0, 0, −1, −1, −1, 0, −1, +1 → median 0, range −3…+1 (n = 35).

## NEW vs master guide (with evidence)
1. **Lips move on reported speech**, not only on quotes: captain lip-syncs f428-488 under "The captain yells that they'll never survive it" (guide c: "lip-sync only when the narrator quotes"). Quotes are also lip-synced (chef f393-419, f529-551; P4 f727-776).
2. **Long single take with prop-follow**: S4 is one 130-f take whose camera follows a thrown hook across two ships (M1 linear ≈ 5 % W/f for 29 f), with an FG hull pass f577-580 and fly-over f586-590 instead of joins. The guide's "in-shot move transition" is 10-35 f; here the whole beat ("then a grappling hook clangs off the railing") is one camera move.
3. **Fast reveal pull-out with braked stop**: f611-631, scale 0.236 (≈ 4.2× wider) in 21 f, ease-in-out, speed falls 1.47 → 0.50 → 0.01 % W/f in 2 frames, then a 7-f dead hold (632-638). Guide says "camera never stops"; here it stops for 7 f (0.23 s) right after the reveal.
4. **Dissolve during the fastest motion**: J3 sits on the peak of an ease-in tilt (8.4 % W/f); no bridge object.
5. **Head→head match dissolve** J4 (captain head → pirate head at the same left-middle spot) 16 f by weights.
6. **Captions drop quote marks and lower-case the quoted word** ("steer", "trust"); caption on-time median 0 f to the word (range −3…+1), tighter than guide d's "0-3 f before".
7. **Back-of-head drawing**: a character seen from behind is a blank white disc under the hat (f389-393), turned to front by a 1-f redraw (f394).
8. **Hat as the acting part**: the chef's smug lean is only the toque rotating ~40° in 3 f (431-433), held 57 f, 1-f snap back (491).
9. **2D FX vocabulary**: white speed-arc lines on a swing (7 f, f569-575), star-spark burst on metal impact (6 f, f602-607), cartoon foam puffs on a toast (6 f, f711-716), dotted splash ring on water, fuse smoke wisp. Guide m.5 lists shake/shockwave/smear but not these.
10. **Glossy specular streaks on character costumes** (captain coat rim, P2 shirt, P4 coat) — characters are not fully flat.
11. **Sky is a near-static far card**: in the S2 push the sky moves 1 px while the mast moves 37 px over 15 f.
12. **Impact picture 5 f after the VO word** ("clangs" f597, sparks f602) — opposite of "picture event on the word".
13. Body proportions: torso ≈ 0.95-1.0 H (top of guide range 0.72-1.05), heavy torsos up to 1.0 H wide (P2); legs 1.19-1.34 H; limb thickness 6.2-6.5 % H (guide 5-7 %, confirmed).
14. Auto join detector missed 2 of 4 real dissolves in this range (J3, J4) and raised 1 false alarm (774).

## CLONE SPEC (most codable parameters from this range)
1. dissolve_len_f = 11-16 (12, 12, 11, 16 by 3-97 % weights; S2/S3/S4 ends) — J1, J2, J3, J4.
2. match_dissolve = head→head at same x ±5 % W, y ±2 % H — J4 f677-692.
3. slow push-in (dialogue MCU) = scale 1.13-1.30 over 39-91 f, peak 0.23-0.52 % W/f, ease-in-out or ease-out — S2 392-482, S3 501-546, S4 639-685, S5 729-776.
4. prop-follow fly move = linear ≈ 5 % W/f for ~29 f with the prop held in the upper-left third — S4 574-602.
5. reveal pull-out = 0.24× scale in 21 f, ease-in-out, peak 8.2 % W/f, stop in ≤ 3 f then hold 7 f — S4 611-638.
6. follow-the-stream tilt = ease-in to 8.4 % W/f over 14 f, join placed at peak — S3 549-567.
7. caption_on_offset_f = 0 (median; range −3…+1, n = 35); 1-3 words; hard swap; no quote marks.
8. lip-sync frames_per_shape ≈ 2 (C1, C2), ≈ 1.2-2 (P4) [uncertain] — on quotes AND reported speech.
9. blink = 2 f ("= =") — C1 f416-417; only 1 blink in 388 f on 6 characters.
10. snap pose change = 1-3 f, no in-between beyond 1-2 (turn 1 f f394; point 2 f; hat tilt 3 f; return 1 f) — S2.
11. body hold length = 36-95 f with face/mouth still changing (C1 394-488, C2 501-562, P4 719-776).
12. head H in MCU = 31-32 % W (f400: 332, 349 px); in medium-wide 20-27 % W (P1 219, P4 289, P2 261 px).
13. torso_h = 0.95-1.0 H; torso_w = 0.56-1.0 H; leg_len = 1.19-1.34 H; total ≈ 3.2-3.3 H — C1, P2, P3, P4.
14. limb thickness = 17-18 px at H 261-289 = 6.2-6.5 % H; arms jointed 2-segment, elbow ≈ 140° akimbo; hands = dark dots/mittens ≈ 10 % H, no fingers.
15. head outline ≈ 8-9 px at H 332-349 (2.4-2.6 % H), near-black #0e0000-#0f0000 [uncertain, dark surround].
16. 2D impact FX duration = 6 f (sparks f602-607; foam f711-716); swing speed lines 7 f.
17. caption geometry: ascender top y 1323, baseline y 1376 (71.7 % H), centred, ≈ 54 px ascender — f745.
18. grade per shot: luma 0.39-0.61, p2 0.04-0.09, p98 0.95-1.00, sat 0.47-0.58 (f445, 530, 600, 660, 740).

## Open [uncertain] items
- J1-J4 exact lengths ±2 f (camera motion inside the blends; J3 weights unusable, eye only).
- Head aspect for all characters (tops hidden by hats); outline width (dark sky/coat surround); P3 head width (flood fill leaked; visual 295 px); P1 head aspect.
- Chef leg length/feet (always behind the caption); captain foot size.
- Parallax ratios (S4 ≈ 2.5 with a moving FG character; S5 dolly is expansion, not truck).
- Wheel rotation rate and sea loop length.
- P4 lip-sync frames per shape (tracker-based 1.2; visual ≈ 2).
- Captain step f635-638 (slide vs step).
- Laplacian set-detail patches were not filtered for characters at these frames (values 0-8032), so no set-detail figure is given; skies measure 0-3 (flat painted).

## VOCABULARY groups (one line per shot; "same as" allowed)
- **T / LM** — S2-S5: heavy rounded sans, white fill, black outer stroke, single centred line, baseline 71.7 % H, ≈54 px ascender, tracking default; hard-swap reveal, on at median 0 f to the word, 1-3 words, hold 3-21 f; quote marks dropped. In-world lettering only in S4 ("GRAVY BOAT" serif nameboard, cream on teal).
- **C** — S2 navy storm sky + warm ochre/red rail (complementary blue/orange); S3 ochre deck + bright cyan sea (warm/cool); S4 bright sea → dark storm sky; S5 red bulwark + pale deck + grey-navy sky. Grades listed per shot.
- **S** — monoline near-black outline on characters (≈2.5 % H), 2-4 px dark-brown plank lines on sets, toon outlines on CG props (pot rim yellow, cannon dark); round/bean shapes, no texture grain.
- **CL** — S2 two-shot, captain left third, chef centre-right, FG rail across bottom 30 % (caption sits on it); S3 single, chef centre-left, pot right; S4 hero ship centred, hook upper-left look-room; S5 FG pair framing MG pirate captain centred (symmetric), then single.
- **DL** — S2 soft sun from upper left, sky card static; S3 sun upper left, contact shadows; S4 sharp rigging shadows, far haze/fog bank; S5 low sun, long character shadows, far layer hazed; no vignette, no bloom; specular gloss on pot, cannon and costumes.
- **CM** — see camera tables; dolly only (no zoom read), no roll, no handheld; one prop-follow tracking move; one braked stop.
- **MD** — snap poses (1-3 f), long holds with face acting, 2D speed lines/sparks/foam (6-7 f), dissolves 11-16 f, ease-in into joins (S3), linear fly (S4).
- **CH** — head:body ≈ 1:2.2-2.3 (total 3.2-3.3 H); face swaps every 2-15 f; blink 2 f; lip-sync ≈ 2 f/shape; costume colour blocks; props (pot, hook, mugs, cannon) ≈ 0.5-1.2 H.
- **IA** — 3D CG ships, sea and props with toon outlines; painted sky card with waterspouts; 2D characters as cards inside the 3D set.
- **AV** — picture events listed per shot; hook impact 5 f after "clangs"; camera moves start on phrase onsets ("But" f557 → tilt f549; "So" f631 → hold).
- **EXTRA** — back-of-head blank disc for rear view; hat used as acting part; glossy costume specular; captions over characters' bodies are accepted (S2-S5).
