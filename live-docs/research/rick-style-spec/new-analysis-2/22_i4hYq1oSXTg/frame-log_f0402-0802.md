# Frame log: 22_i4hYq1oSXTg, "How One Cart Stopped an Entire Army" (9,235,908 views), frames 402-802

- Video: 1080x1920, 30 fps, 2005 frames. Range f402-f802 (13.37-26.70 s) = 401 frames. **All 401 frames viewed** (every-frame sheets, plus single-frame strips through every fast-motion stretch).
- Sheets opened, in order: sheet_f0361-0384 (context before), f0385-0408, f0409-0432, f0433-0456, f0457-0480, f0481-0504, f0505-0528, f0529-0552, f0553-0576, f0577-0600, f0601-0624, f0625-0648, f0649-0672, f0673-0696, f0697-0720, f0721-0744, f0745-0768, f0769-0792, f0793-0816, f0817-0840 (context after). 20 sheets.
- Single-frame strips (consecutive frames, own montage script on /root/work/22_i4hYq1oSXTg/f and frames-1080; files in /root/work/zoom/22a/): s_385 (f385-400), a1 (f402-425 guard), a2 (f410-427 craftsman + board), s_423 (f422-437 dissolve), b1 (f433-474 craftsman at cart), r1 (f477-492 first rocket), t1 (f617-652 twisting), w1 (f653-700), w2 (f658-697 legs), s1 (f766-789 slap), keyframes (44 move-boundary frames). Full-res crops: f420 guard, f655 craftsman + blue soldier, f727 group (two crops). One rea-video tiles call (f423-436, its output came back as three _1/_2/_3 files, not used; own strips used instead).
- Tools: python cv2/PIL (frame diff, histogram diff, blend-weight fit, row/column luma scans for head width and outline, Farneback flow for parallax), camA.csv (camera hint, speed per definitions s.5 + v3.1 threshold 0.05), words.tsv, joins auto.csv.
- rea-video VIDEO.md: **missing** (/root/work/out/22_i4hYq1oSXTg/ does not exist), so there is no shot-boundary comparison.
- Sign convention of camA confirmed by eye: tx > 0 = scene moves right in frame (camera pans/trucks left), checked on f784-802; ty > 0 = scene moves down (camera tilts up), checked on f402 vs f424 (the tower tip drops about 4 % H).

## Shot table

| shot | first f | last f | dur | in | out | note |
|---|---|---|---|---|---|---|
| A (guard + craftsman at board, blue sky) | 390 (first blend; first clean f395) | 432 (last blend) | 43 f / 1.43 s (clean 395-424 = 30 f) | dissolve f390-394 (5 f; auto 391/4) [before range] | dissolve f425-432 | only f402-432 in range |
| B (cart build, rockets, strings, crowd, slap, ground drop) | 425 (first blend; first clean f433) | continues past f802, next join about f866-875 (histogram scan f800-1110: spikes 866-875, then 1102-1109) | in range 378 f / 12.6 s; whole take about 441 f / 14.7 s [end frame uncertain, outside range] | dissolve f425-432 | outside range | **one continuous take with about 17 eased camera moves; no hidden cut found** |

Joins in range: 1 (f425-432, dissolve, 8 f). Auto candidate 426/len 14 is **confirmed as a join, but its length is rejected**: by eye, the first ghost of the incoming arch appears at f425 and the last ghost of the guard at f432, and f433 is clean (strip s_423). The global blend-fit gives weights .23/.30/.38/.47/.57/.67/.77/.85 for f425-432 (both shots moving, so the fit only roughly follows the linear core). No other auto candidates fall in the range. **Missed joins: none.** I checked every histogram-diff spike over 0.09: f489 (0.135) is a lighting pop on the grass under the cart, f549-550 (0.14) is a rocket passing the lens, and f778-787 (0.13-0.21) is the shockwave and ground collapse. All three are continuous footage, not joins.

---
## Shot A (in range f402-432)

**0. Timing.** In range f402-432 (31 f). Out: dissolve f425-432, 8 f. Bridge object: the perforated wooden board. Outgoing, the board is in flight up-left at x 55-75 % W, y 22-30 % H. Incoming, the same board sits on the cart at x 15-45 %, y 34-42 %. Same object, offset about 25 % W, so this is a loose match dissolve. The incoming board carries a gold glow edge from f428 (see FX). Join on the phrase "bolts / the wood" (dissolve begins on "bolts", f424, and ends on "the", f433).

**1. Camera.** One move, f<402 (it starts before the range, about f395) to f430: push-in plus tilt up. Scale ratio 1.083 over 402-430, tilt 8.5 % W of scene drop (ty sum), pan 0.1. Speed per frame 0.20 (f402), 0.36 (f416), 0.24 (f430), peak position 0.82, template fit "linear" (err 0.042). It runs straight into the dissolve with no stop, as guide b says. Nothing is locked: the whole set drifts down and grows. It does not follow a character. Holds: 0 frames. Hold frames 0, moving frames 23 (f402-424). Parallax: n/a (push, no truck). Lens: normal, about 30-35 mm feel, eye level of the characters. DOF: background wall and tower sharp; the grass FG at the bottom edge is slightly soft. Haze: none.

**2. Characters.** Guard (first seen before the range; design sheet below). Craftsman (design sheet below).

**3. Actions.**

| char | class | start | end | ant | travel | over | settle | type | parts | notes |
|---|---|---|---|---|---|---|---|---|---|---|
| guard | other (lean-in held) | <402 | 411 | - | - | - | - | none (held) | whole body rigid, tilted toward the craftsman | torso tilt about 25-30 deg (head-centre to hem-centre axis, a1 f405) |
| guard | stand-up (straighten) | 412 | 415 | 0 | 3 | 0 | 0 | tween (rigid whole-body rotation about the feet; tilt 25 -> 20 -> 10 -> 0 deg on f411-414) | whole body as one card; the limbs do not change | 3-frame rotation, no overshoot |
| craftsman | hold (board in front) | <402 | 412 | | | | | none | | holes in the board glow yellow-white f402-412 (backlit / emissive) |
| craftsman | lift (board tilt) | 413 | 420 | 0 | 7 | 0 | 0 | tween (board rotates about 15 deg on f413, then sinks a further 20 deg on f414-420) | board only; body hidden | holes go dark on f413 |
| craftsman | other (re-stage: craftsman snaps in front of the board, board jumps behind his head) | 421 | 421 | 0 | 1 | 0 | 0 | snap (1 f, no in-between) | body replaced | f421: full crimson body next to the wheel |

Holds (6 f or more): guard f402-411 (body held, face changes f404, f406, f408); guard f415-424 (body held, mouth "o"); craftsman f421-424+ (body held, face held).

**4. Face log.** Guard: f402-403 half-lid + small "o" mouth; f404 one brow up / squint; f406-407 eyes closed into lines (smug blink-like squint, 2 f); f408-411 half-lid + "o"; f414 neutral half-lid; f418-424 half-lid + "o". Craftsman: f402-412 smug half-lid smirk; f413 eyes down + small mouth; f421 half-lid + tongue-tip mouth. No lip-sync (narrator only).

**5. Assets.** The board flies f421-427+: rigid translate + rotate up-left toward the cart, about 9 deg/f, on ones, no blur, no squash; it goes out through the dissolve. Its earlier tilt is logged as an action above.

**6. Graphic style.** True 3D set: timber palisade wall (vertical planks with painted grain), round timber tower with a red conical roof (#d23a2a family), stone wall behind, cartoon green tree blob at the left, painted clouds on a blue sky (#6f8fd6 family). Set-edge lines: thin dark line under the tower eave, about 3 px; none on the planks. Palette: sky #7d96d8, roof #d0412d, plank brown #5a3b2a, grass #4d8a2a, board ochre #d9a43a. Lighting: warm sun key from the upper left; soft shadows; the backlit board holes glow. Depth layers: FG grass/fence, MG characters/board, BG wall + tower + sky (3). About 8 props. No lettering. FX: the guard's gold curling ribbon streamers (props carried in from the previous beat). No vignette.

**7. Captions.** See the caption table at the end. In shot A: "weirder." (on f399, carried in) off f417; "He" f418-422; "bolts" f423-432 (spans the dissolve at full opacity, hard swaps).

**8. Picture events (picture only).** f413 board tilt / light change; f421 board snaps up; f421-427 board whoosh into the dissolve.

**9. Visual-change log (shot A, in range).** Camera move continuous 402-430 (1). Character pose: f412-415 guard straighten, f413 board tilt, f421 snap (3). Face swaps: f404, f406, f408, f413, f414, f418, f421 (7). FX/prop: f413 holes darken, f421 board flight (2). Text: f418, f423 (2). Longest run with only the caption changing: none (the camera always moves).

Vocabulary, shot A: T/LM same as the caption table; C warm day, complementary blue sky vs orange-red roof; S flat 2D characters with a dark plum monoline, round heads; CL guard on the left third, craftsman on the right, board as the focal point; DL sun key, soft contact shadows, slight FG blur; CM push-in + tilt; MD pose-to-pose with tweens; CH see sheets; IA 3D set + 2D cards; AV n/a; EXTRA: board holes glow as an attention cue.

---
## Shot B (in range f425-802; continues to about f866)

**0. Timing.** Start f425 (first blend), first clean f433. In range to f802 (378 f, 12.6 s). In: dissolve f425-432 (8 f, bridge = board, as above). Out: outside the range (about f866-875) [uncertain].

**1. Camera.** Moves (camA segments, split where scale or pan reverses or speed hits a minimum, then confirmed on the keyframes montage):

| # | start | end | type (by eye) | scale | pan %W | tilt %W | speed start/mid/end | ease (template fit) | locked / follows |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 433 | 439 | hold (speed 0.035-0.053) | 1.005 | 0 | 0 | 0.04/0.04/0.04 | - | holds on board + craftsman at the cart, framed mid-left |
| 2 | 440 | 458 | slow creep push-in | 1.043 | -0.4 | 0.3 | 0.09/0.08/0.32 | ease-in | nothing locked |
| 3 | 459 | 496 | push-in onto the board + pan (scene moves right) | 3.21 | +20.8 | 1.6 | 0.39/2.45/0.23 | ease-in-out, peak p=0.68 | board kept centre-left while growing to fill the frame; craftsman exits right f487-490 |
| 4 | 497 | 519 | pull-out + slight pan, crane up (craftsman's head rises above the board) | 0.70 | -5.2 | -0.7 | 0.18/1.15/0.46 | ease-in-out | the board face stays square to the lens; rockets fly in |
| 5 | 520 | 557 | push-in / dive toward the board face and a rocket | 2.94 | +9.7 | +20.2 | 0.69/1.48/1.41 | ease-in (p=0.81) | object-follow on arriving rockets (one rocket held near the centre f548-557) |
| 6 | 558 | 585 | pull-out + crane over / orbit to look along the hanging sticks | 0.57 | +2.8 | -31.2 | 1.05/1.99/4.89 | linear-to-accelerating (track unreliable: 30-150 inliers on repeating sticks) | ends face-on to the board with the stick forest |
| 7 | 586 | 605 | tilt down following the falling glowing string end to the grass | 0.74 | -6.6 | -13.6 (sign flips f586/f598 = tracker aliasing) | 3.02/1.23/2.53 | [uncertain] | **object-follow**: the string's ring end is held at about x 25-45 %, y 60-75 % H (f593-601) |
| 8 | 606 | 640 | truck right + pull-out (reveals the craftsman at the crank) | about 0.42 | -66 | +14 | 2.33/2.9/0.82 | ease-out | stick bundle exits left; craftsman arrives at about 60 % W |
| 9 | 641 | 678 | pull-out + arc (orbit) back as the crowd enters from the right | about 0.36 | -56 | -26 | 0.79/3.6/1.55 | ease-in-out | craftsman held at about 40-60 % W, head at about 28-35 % H: **tracking shot** |
| 10 | 679 | 711 | slow pull back (retreat) as the craftsman walks toward camera | 0.82 | -15.0 | +4.9 | 1.33/0.46/1.09 | linear | craftsman held centre (x 45-55 %): tracking, lag about 0 |
| 11 | 712 | 721 | orbit right around the group (FG flow +5.7 px/f vs BG -5.9 px/f at 540 = opposite directions) | 0.88 | -14.3 | +9.9 | 1.79/1.93/1.73 | linear (err 0.009) | pivot on the crowd |
| 12 | 722 | 734 | drift settle | 0.92 | -3.0 | +2.4 | 0.70/0.50/0.21 | ease-out | group |
| 13 | 736 | 746 | push-in onto the reaching soldier | 1.30 | -3.0 | -7.0 | 0.45/2.00/0.44 | ease-in-out | soldier + craftsman pair centred |
| - | 747 | 747 | 1-frame stop (speed 0.04; frame diff 5.8) | | | | | | beat before the rage |
| 14 | 748 | 760 | push-in + tilt up as the rage FX starts | 1.10 | +5.0 | +25.5 | 0.39/3.75/0.68 | ease-in-out (err 0.009) | craftsman's head |
| 15 | 761 | 773 | pull-out | 0.90 | +3.3 | -4.2 | 0.12/1.15/0.10 | ease-in-out | pair |
| 16 | 774 | 776 | **crash push** (scale 1.094 in one frame at f775) | 1.14 | -0.4 | +0.3 | 0.55/4.70/1.60 | snap | on "slaps" (VO f772) |
| - | 777 | 777 | 1-frame freeze (diff 7.8) right before the hit | | | | | | |
| 17 | 778 | 783 | **shake**: alternating translations (tx -1.4, +2.0, +0.9, -0.9, +0.1, +3.4 %W/f) + scale 0.97/0.96/0.96/0.98 | 0.85 | +4.1 | -2.4 | 2.87/1.71/3.69 | snap / alternating | 6 f; ground collapse in the same frames |
| 18 | 784 | 802 | truck/pan (scene moves right) + slow pull-out, continues past f802 | 0.92 | +31.0 | -8.3 | 0.73/2.08/1.72 | linear (err 0.011) | craftsman on his turf pillar, x 55-65 % |

Totals in range: 17 moves (rows 2-18) + 1 hold (row 1, f433-439) + 2 one-frame stops (f747, f777). **Hold frames 10 (f431-434, 436-439, 443, 747; f777 reads 0.106 on camA but its frame diff is 7.8, a near-freeze), moving frames 368**. Longest still run: 4 f. There is no fixed-camera hold of 6 f or more anywhere in the shot.

Parallax: f612-622 (truck) FG sticks -13.7 px/f vs BG wall -12.2 px/f at 540 W, ratio 1.13. That is the median of the whole bands, and it is contaminated because the sticks fill the frame [uncertain]. f712-721 is an orbit (FG and BG move in opposite directions), so a ratio is n/a. Depth layers counted by eye: FG grass/rubble, MG characters + cart, mid-BG wall/gate, far BG towers + hills + sky = 4. Lens: wide feel (about 24-28 mm) on the close cart push (f480-560: strong convergence of the cart rails) and about 35 mm on the crowd. Camera height mostly at character chest height, dropping to grass level f586-610. DOF: the grass in the lower 15 % is often soft (f700-760, a strong blurred FG grass card at the bottom); the rockets near the lens are sharp. Haze: slight on the far hills from f709.

**2. Characters first seen in the range** (sheets below): blue-tunic soldier (f645), green-tunic helmeted soldier (f657), white-robe turban soldier (f667), dark-cap orange-collar soldier (f681), a second guard (f679, same as the guard). The craftsman is the same as shot A.

**3. Action table.**

| char | class | start | end | ant | trav | over | settle | type | parts moving / rigid | angles etc. |
|---|---|---|---|---|---|---|---|---|---|---|
| craftsman | hold (hand on board) | 433 | 440 | | | | | none | | body lean back about 15 deg |
| craftsman | stand-up | 441 | 442 | 0 | 2 | 0 | 0 | snap | torso + legs replaced | upright, hand on board edge |
| craftsman | reach/grab (arm out to the wheel) | 450 | 452 | 0 | 2 | 0 | 0 | snap | arm (noodle line, mitten-dot hands), torso lean | arm straight, about 180 deg |
| craftsman | push (wheel onto axle) | 453 | 459 | 0 | 6 | 0 | 0 | redraw (2 drawings) | arm + leg | wheel glows gold f455-459 on "cart" |
| craftsman | stand | 460 | 460 | 0 | 1 | 0 | 0 | snap | whole body | straight legs |
| craftsman | turn (to back view) | 469 | 470 | 0 | 2 | 0 | 0 | snap (one 3/4 in-between, f469) | head + torso swap to the back drawing (headband knot) | |
| craftsman | other (walks out right behind the board) | 471 | 490 | | | | | [uncertain] (legs mostly hidden) | | |
| craftsman | other (head peeks over the board, seen from behind) | 510 | 577 | | | | | none (held; camera moves) | eyes only | |
| craftsman | other (crank / twist strings) | 620 | 652 | 0 | | | | snap head poses: f624 head down (1 f), f632 head up angry (1 f); arms on the crank [rotation uncertain] | head swaps; arms stay on the crank | lean about 20 deg toward the cart f624-631 |
| craftsman | walk (toward camera) | 658 | 688 | 0 | 30 | 0 | 0 | cycle | thin dark stick legs alternate under the rigid tunic; torso rigid | cadence about 5 f/step [uncertain, legs often in grass], 2 leg drawings per step, stride about 0.3 H, head bob under 3 % H, lean 0-5 deg, feet slide slightly; body translates smoothly |
| craftsman | strike/hit (foot scrape/kick backward, dirt clump) | 689 | 697 | 0 | 8 | 0 | 0 | redraw | one leg swings back to about 45 deg from vertical; torso leans forward about 15 deg | dark dirt/hole decal grows f691-700 |
| craftsman | hold | 698 | 753 | | | | | none | face changes | |
| green soldier | walk | 728 | 740 | 0 | 12 | 0 | 0 | cycle | stick legs, knees bent (about 130 deg), torso rigid | cadence about 4 f [uncertain] |
| green soldier | reach/grab (bends toward the rope) | 741 | 746 | 0 | 5 | 0 | 0 | tween + redraw | torso tilts forward about 35 deg, arm out | camera pushes in on it (move 13) |
| green soldier | hold (bent) | 746 | 766 | | | | | none | eyes swap | |
| craftsman | emote (rage build) | 754 | 777 | 0 | | | | FX-driven; body held | red veins + dark aura (see assets) | |
| craftsman | strike/hit (slap) | 770 | 779 | 7 (f770-776 arm pulled back, wind-up) | 2 (f777 arm cocked -> f778 sweep with a red smear arc) | 0 | 1 (f779 follow-through) | snap + 1-frame smear | arm only; torso rigid | smear f778 = red arc about 0.9 H long |
| green soldier | recoil | 778 | 784 | 0 | 6 | 0 | 0 | redraw | whole body pushed back/up, then sinks with the ground | shocked face f775+ |
| crowd (6+) | react (body) | 779 | 795 | | | | | snap | arms up (f787-795: stick arms raised to about 120 deg) | staggered about 2-6 f between characters |
| blue / green / white soldiers | walk-in (enter right) | 645 | 668 | | | | | cycle / slide | | enter while the camera arcs; legs mostly static (body slides) [uncertain] |

Holds (6 f or more): craftsman 433-440, 442-449, 460-468, 470-486 (back view), 510-577 (head peek), 624-631, 632-652 (body), 698-753; guard-2 / white / blue crowd 670-760 (bodies held, only eye swaps); green soldier 746-766. In every hold, faces still swap.

**4. Face log.** Craftsman: f433 smug half-lid; f447 brows up; f452 squint; f461 half-lid smirk; f467 eyes left; f632 angry squint ("> <"-like) with "o" mouth; f636, f641, f645 alternating angry-squint / "o"; f660 neutral half-lid; f676 smug; f683 one-eye-squint; f689-700 angry (V brows, gritted line); f703 angry "o"; f712 squint shut; f722 half-lid smug; f752 angry V brows; f761 rage teeth; f771 eyes shut + open mouth (wind-up shout); f778 squint snarl; f784 smug closed eyes; f795 half-lid. Green soldier: f657 O-eyes; f733 neutral dot eyes; f753 O-eyes worried; f775 shocked O-mouth; f781 dazed spiral-less wide eyes. Blue soldier: O-eyes + "o" throughout. Crowd: from f787 wide O-eyes + open mouths. Blinks: none clearly seen (no 1-3 f eye-closed frames) [uncertain]. Lip-sync: none (narrator only). Face-swap rate for the craftsman in f620-802: about 17 swaps / 6.1 s = 2.8 swaps/s.

**5. Asset physics.**

| object | class | start | end | easing | over | bounces | rot deg/f | s&s | blur | ones/twos | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| wheel (onto axle) | rigid translate | 451 | 458 | ease-out | no | 0 | about 0 | no | no | ones | gold glow highlight f455-459 on "cart" (VO f454) |
| board gold edge glow | scale pop / glow | 428 | 445 | - | - | - | - | - | - | - | emphasis glow on "the wood" (VO f439) |
| rocket #1 (paper-wrapped tube on a bamboo stick) | rigid translate | 479 | 492 | ease-out: screen y steps 170, 123, 87, 65, 38, 15 px@540 per frame (f479-485, includes the push-in) | no | 0 | 0 | no | no (glint star at the tip, 1-2 f) | ones | slides into the hole and stops |
| rocket volley (about 60 rockets) | stream/flow | 498 | 580 | each about 3-5 f in flight then a 4-10 f ease-out slide | no | 0 | 0 | no | no | ones | arrivals staggered about 1-3 f; tip glints f514, 518, 522, 528 |
| string end (glowing ring) | fall | 581 | 602 | linear with the camera following (screen y held 60-75 % H) | no | 0 | - | no | no | ones | gravity fit not valid (object-follow) |
| strings converge / twist | swing (bundle twist) | 606 | 624 | ease-in-out | no | 0 | - | - | no | ones | vertical strings pull together into one bundle |
| rope coil | rigid translate (appears) | 665 | 673 | ease-out | no | 0 | - | - | - | - | coil slides into the FG lower right |
| dirt clump / hole decal | particle burst (small) | 691 | 700 | - | - | - | - | - | - | - | under the kicking foot |
| rage veins (red flat 2D) | loop cycle | 754 | 778 | - | - | - | - | - | - | twos [uncertain] | flat red branching lines at feet/head |
| rubble stones rising | particle burst / float | 757 | 783 | float up then out | no | 0 | about 5-10 | no | no | ones | grey-violet 3D pebbles levitate around the craftsman |
| dark aura | other (darkening vignette around the body) | 762 | 777 | ease-in | - | - | - | - | soft | - | radial dark glow behind the craftsman |
| shockwave ring (magenta) | scale pop | 779 | 782 | ease-out: ring radius about 0.35 W (f779) -> 0.6 (f780) -> 0.75 (f781) -> off-frame (f782) | no | 0 | - | - | soft edge | ones | flat 2D |
| slap smear | other (1-frame smear) | 778 | 778 | - | - | - | - | - | yes | - | red arc |
| helmet (knocked off) | fall (tumble) | 779 | 810+ | up, then a slow tumble down past the wall | no | 0 | about 25-40 | no | no | ones | screen samples (1080 W, y px, camera also moving): f781 560, f782 320, f783 300, f784 240, f785 280, f786 200, f787 120, f788 80; gravity fit invalid (camera move + perspective) |
| ground collapse | shatter / fall | 778 | 790 | ease-in drop | no | 0 | - | - | dust | ones | every bit of ground except a turf pillar under the craftsman drops about 0.5-1 H; dust burst f778-781 |
| dust burst | particle burst | 778 | 782 | ease-out | - | - | - | - | soft | ones | brown-orange |

**6. Graphic style.** True 3D set: grey stone curtain wall with a dark-mortar brick pattern (joints about 3-4 px, dark #3a3538), stone arch gate with a warm interior glow (#e0a54a), blue banners with a white dragon (#2c3e9a / #f0f0f0) and a gold chevron, rough wooden cart (#6b4632), perforated ochre board (#c58a2e), bamboo sticks (#d8c27a), paper rockets (#f2eee6 with pink/maroon lettering bands), dense 3D grass (#3f7a22 to #8db53a), from f709 lilac dusk sky (#b9a3c8) with green hills. Set-edge lines: thin dark mortar lines on masonry and dark edges on banners (about 2-3 px); none on cart wood or grass. Painted detail: mottled wall faces, wood grain. Lighting: warm low sun, strong long shadows of characters on the grass (f650-680: character shadow cards cast to the lower left), AO under the cart, bloom on the gate interior and the rocket glints. The palette flips **inside the take** from blue day (f433-705) to lilac dusk (f709+) as the camera orbits to face the other way. That is a mood/palette shift without a join (sky direction, not a relight). Haze on the far hills. Blur: soft FG grass. Props in view: 15-30. In-world lettering: rocket wrapper glyphs (unreadable pseudo-script), banner emblems. FX: flat 2D (veins, ring, smear) + 3D particles (stones, dust), gold glow highlights on the nouns. Gloss: helmet steel specular. Vignette: only the rage aura f762-777.

**7. Captions.** See the table below.

**8. Picture events (picture only).** f421 board flip whoosh; f441 bolt/hammer contact [uncertain]; f451-458 wheel roll on; f455 glow chime; f479, 482, 492 first rocket whoosh and thunk; f498-580 rocket volley thunks (about 1 per 2-3 f); f489 light pop; f549 rocket fly-by at the lens; f581-602 string drop; f606-624 strings twisting creak; f665 rope drop; f689-697 foot scrape + dirt; f747 freeze beat; f754 rage veins sizzle; f757-777 stones levitate rumble; f775 crash push; f778 SLAP; f779-782 shockwave boom; f778-790 ground collapse rumble/crack; f781-810 helmet tumble clang; f787 crowd gasp.

**9. Visual-change log (shot B, in range).** Camera start/change: 17 moves + 3 stops (20 events). Character pose changes: 16 (listed above). Face swaps: about 30 (craftsman 17, others about 13). Prop/FX events: about 16 (wheel, glow x2, rocket arrivals (counted as 1 volley + 1 hero), string, strings twist, rope, dirt, veins, stones, aura, smear, ring, helmet, ground, dust). Text: 38 swaps. **Longest run where nothing changes except the caption: 0 f.** The camera never stops for more than 4 f.

Vocabulary, shot B: T/LM per the caption table; C day blue -> dusk lilac inside the take, gold highlight accents, a red/magenta FX accent at the climax; S characters' dark plum monoline 3-7 % H, set lines 2-3 px on masonry only; CL focal object always centred by the moving camera (board -> rocket -> string -> craftsman -> soldier); DL sun key, long cast shadows, bloom, rage vignette; CM one-take with push / pull / orbit / object-follow / crash push / shake; MD eased camera, snap poses, smear 1 f, scale-pop ring 4 f; CH see sheets; IA 3D set, flat 2D characters + 2D FX; AV crash push + slap on "slaps"; EXTRA: in-take palette change, 1-frame freeze before the impact (f777), and before the rage (f747).

---
## Character design sheets (H = head fill width, px at 1080 W)

**Craftsman** (first seen before the range; measured f655 for the head, f727 for proportions). Head: circle; fill width H = 261 (row scan, luma > 185, at y 681) to 274 (flood fill). H used = 268 at f655. At f727, H = 196. Head aspect about 0.94 (fill top hidden under the hair; 508-768 px over 274) [uncertain]. Fill #fffafa, shaded cheek #e9dee6. Outline #271926 (dark plum-black). Left 9 px (3.4 % H), right 18 px (6.7 % H, shaded side), chin about 21 px (merges with the collar). Hair: brown curly cap drawn with a texture (#5b3a26), white headband with a knot tail. Eyes: black ovals about 9 % H tall, spacing about 35 % H, at about 45 % of head height above the chin; half-lid lids; no highlight. Brows: short thick dashes. Nose: none. Mouth: small dash / "o" / tongue / teeth. Ears: none. Neck: none. Torso: tall rounded bean tunic, crimson #a1174a with a diamond quilt pattern (drawn texture), wrap collar with a white stitch line, brown belt #7a5230 with a grey buckle, pouch, tucked hammer. At f727 the torso is 1.02 H tall (chin 780 -> hem 980) and about 0.85 H wide. Legs: thin black stick lines (f655) with dark oval feet; in some 3/4 drawings one crimson tapered leg (f716-735) [uncertain]. Legs 1.09 H (hem 980 -> sole 1193). Total height 3.09 H (587 -> 1193). Arms: curved noodle lines about 10-12 px (about 4-5 % H) with dark dot/mitten hands about 8 % H; no fingers. Arm class: curved noodle; leg class: rigid card / stick (no knee seen) [uncertain]. Shading: flat fill + drawn texture, slight darker side; casts a cast-shadow card on the grass (f650-680); takes scene tint (lilac at dusk). The character is a flat card facing the camera and swaps drawings for 3/4, profile and back views. Costume cue: headband + hammer.

**Guard** (measured f420, crop 0-700 x 350-1350). Head round-oval, fill width H = 268 (row scan, x 18-285, y 904). Fill white #fbf6f7. Outline #312225, left about 18 px [hair/beard contaminated, uncertain]. Grey steel dome helmet with a gold rivet band and a red fan plume. Brown textured beard below the face. Eyes black ovals with thick black brows; "o" mouth. Blue brigandine (#2d3a7a) with gold studs (#e3c04a), brown belt, red skirt hem (#c23038). Gold curling ribbons draped on him (prop). Legs: thin black sticks. Total height about 2.6 H [uncertain: legs cut by the frame]. Same design reappears small as guard-2 in the crowd (H = 112 at f727).

**Green helmeted soldier** (first f657; measured f727). H = 166 (row scan y 764, x 202-367). Outline about 4-8 px (2.4-4.8 % H). Wide-brim steel kettle hat with a rivet band. Dot eyes, a small mustache mark. Green tunic (#7f9a5a) with vertical pleat lines and white cross-lacing at the chest, brown belt, quiver strap. Stick legs with bent knees (about 130 deg when walking). Torso about 1.24 H (chin 827 -> hem 1033). Curved noodle arms, about 4 % H.

**Blue-tunic soldier** (first f645; f655 crop). Round head with ginger hair edge, big round O-eyes with pupils (about 15 % H each), small red "o" mouth. Blue tunic (#4f7fb9) with brown belt and strap; stick legs. H about 112-130 [uncertain, cut at the frame edge at f727].

**White-robe turban soldier** (first f667). H = 104 at f727. Blue/white striped turban with a plume; O-eyes; white robe with vertical pleat stripes (#efece8) and a brown belt.

**Dark-cap orange-collar soldier** (first f681). Small, background only; dark cap, orange collar, green tunic. Not measurable (head under 60 px) [uncertain].

All characters share: white round heads with no nose, ears or neck; dark plum monoline; flat colour blocks with drawn surface texture (quilt, pleats, studs); stick/noodle limbs; dot/mitten hands; and flat cards in a 3D set with cast shadows.

---
## Caption table (on = first frame visible, off = last frame; VO frame = int(t*30)+1 from words.tsv)

| on | off | text | dwell f | VO f | offset |
|---|---|---|---|---|---|
| 399 | 417 | weirder. | 19 | 400 | -1 |
| 418 | 422 | He | 5 | 421 | -3 |
| 423 | 432 | bolts | 10 | 424 | -1 |
| 433 | 443 | the wood | 11 | 433 | 0 |
| 444 | 451 | onto | 8 | 445 | -1 |
| 452 | 465 | a cart | 14 | 454 | -2 |
| 466 | 470 | and | 5 | 469 | -3 |
| 471 | 477 | into | 7 | 472 | -1 |
| 478 | 490 | every | 13 | 481 | -3 |
| 491 | 499 | hole | 9 | 493 | -2 |
| 500 | 505 | goes | 6 | 499 | +1 |
| 506 | 515 | something | 10 | 505 | +1 |
| 516 | 529 | long | 14 | 517 | -1 |
| 530 | 533 | and | 4 | 532 | -2 |
| 534 | 547 | thin. | 14 | 538 | -4 |
| 548 | 557 | Wrapped | 10 | 553 | -5 |
| 558 | 560 | in | 3 | 559 | -1 |
| 561 | 575 | paper, | 15 | 562 | -1 |
| 576 | 584 | each | 9 | 580 | -4 |
| 585 | 605 | with a string. | 21 | 586 | -1 |
| 606 | 616 | Then | 11 | 610 | -4 |
| 617 | 633 | he twists | 17 | 619 | -2 |
| 634 | 641 | all | 8 | 637 | -3 |
| 642 | 657 | the strings | 16 | 643 | -1 |
| 658 | 663 | into | 6 | 658 | 0 |
| 664 | 673 | one | 10 | 667 | -3 |
| 674 | 682 | rope | 9 | 676 | -2 |
| 683 | 700 | nobody's | 18 | 685 | -2 |
| 701 | 708 | allowed | 8 | 700 | +1 |
| 709 | 711 | to | 3 | 709 | 0 |
| 712 | 723 | touch. | 12 | 712 | 0 |
| 724 | 731 | One | 8 | 727 | -3 |
| 732 | 741 | soldier | 10 | 733 | -1 |
| 742 | 754 | reaches | 13 | 745 | -3 |
| 755 | 764 | for it | 10 | 754 | +1 |
| 765 | 769 | and he | 5 | 766 | -1 |
| 770 | 783 | slaps | 14 | 772 | -2 |
| 784 | 786 | his | 3 | 784 | 0 |
| 787 | 793 | hand | 7 | 787 | 0 |
| 794 | 813 | so hard | 20 | 799 | -5 |

Method: white-pixel change in the caption band (y 1300-1430 at 1080) plus a sheet check. 40 caption events (39 start inside the range). Every entry and exit is a hard swap on one frame, with no pop or scale, and the captions stay on top through the dissolve f425-432. Gaps: none. Mean dwell 10.4 f. Offset median -1.5 f (range -5 to +1). Words: 1 to 3. Single line, centred. The VO times have 0.1 s resolution (±3 f).

---
## Counts summary (range f402-802)
- Shots touching the range: 2 (A partial, B partial). Joins in range: 1 (dissolve 8 f).
- Camera moves: 18 (shot A 1, shot B 17) + 1 hold + 2 one-frame stops.
- Characters logged: 7 (craftsman, guard, guard-2 = same design, green soldier, blue soldier, white turban soldier, dark-cap soldier). New in range: 5.
- Actions: 25 rows (shot A 5, shot B 20). Holds of 6 f or more: 14.
- Assets: 16. Caption events: 40. Picture/sound events: 24.

## NEW vs master guide (with evidence)
1. **One take of about 441 f (14.7 s; 378 f inside this range) with 17 camera moves and no join** (f425-about 866). Guide b/a5 says shots 1.5-8.5 s and in-shot move transitions 10-35 f. Here the camera itself moves from cart -> board -> rocket -> string -> crank -> crowd -> slap with no cut (histogram diff never over 0.21 outside the dissolve).
2. **Palette change inside a take**: blue day sky to lilac dusk sky as the camera orbits (f705-712), with no join and no relight ramp. The guide puts palette flips across joins (a15).
3. **Object-follow camera on tiny props**: the camera dives onto a single arriving rocket (f540-557) and tilts down following a falling string end (f586-602). Guide e mentions following objects; this adds a cut-free use of it as a bridge between beats.
4. **Gold glow highlight on the spoken noun**: the board edge glows f428-445 ("the wood", VO f439) and the wheel glows f455-459 ("cart", VO f454). This is an emphasis device not in the guide.
5. **1-frame camera freeze right before an impact** (f747 before the rage, f777 before the slap), then a 1-frame crash push (scale 1.094 at f775) and a 6-frame shake (f778-783). Refines m.5 (shake f776-781): the measured shake is **f778-783**, and the crash push precedes it.
6. **Ground-collapse FX**: all ground except a turf pillar under the hero drops f778-790. New FX class.
7. Rage FX here has three layers: flat red veins (f754-778), levitating 3D pebbles (f757-783) and a dark radial aura (f762-777). The guide's m.5 lists veins f754-777 only; the ring is confirmed at **f779-782** and the smear at **f778**.
8. Craftsman outline 9 px lit side vs 18 px shaded side at H 268 (3.4 % vs 6.7 % H). This supports the "thicker on the shaded side" tendency in m.6 [uncertain].
9. Caption swaps lead the VO by a median of 1.5 f and up to 5 f ("Wrapped", "so hard"). This is inside the guide's -3...+4 range except 3 events at -4/-5.
10. Craftsman total height 3.09 H with torso 1.02 H and legs 1.09 H (f727): inside the m.2 targets. The tunic is a tall bean, widest at the middle-low.

## CLONE SPEC (most codable parameters from this range)
1. take_length_max = 441 f (14.7 s) one continuous take with 17 moves in range (f425-about 866).
2. camera_still_run_max = 4 f; hold share in a long take = 10/378 = 2.6 % (camA, threshold 0.05).
3. push_in_hero = scale 3.2x over 38 f, ease-in-out, peak at 0.68 of the move (f459-496).
4. crash_push = scale 1.094 in 1 f (f775), total 1.14 over 3 f, on the action verb ("slaps", VO f772).
5. pre_impact_freeze = 1 f (f777; also f747).
6. impact_shake = 6 f, alternating ±1-3.4 % W per frame, with scale dips 0.96-0.98 (f778-783).
7. shockwave_ring = flat magenta ring, 4 f, radius 0.35 -> 0.75 W (f779-782); slap smear 1 f (f778).
8. pose_change = snap 1-2 f (f441-442, f450-452, f469-470, f624, f632); straighten tween 3 f (f412-415).
9. slap timing = anticipation 7 f, travel 2 f, settle 1 f (f770-779).
10. orbit_pan = linear, 10 f, 1.9 % W/f, FG and BG moving in opposite directions (f712-721).
11. dissolve = 8 f (f425-432), placed on "bolts", with the bridge object (board) 25 % W apart.
12. caption_dwell = mean 10.4 f (3-21), on at median -1.5 f before the VO word, hard swap, 40 events in 13.4 s (3.0/s).
13. head_outline = 9 px lit / 18 px shaded at H 268 (3.4-6.7 %); fill #fffafa; outline #271926.
14. body_proportions (craftsman f727) = torso 1.02 H, legs 1.09 H, total 3.09 H.
15. emphasis_glow = gold edge glow on the noun's object for 5-18 f, starting 0-11 f before the word.
16. rocket_arrival = 3-5 f flight + 4-10 f ease-out slide, staggered 1-3 f, glint star 1-2 f.

## Open [uncertain] items
- Shot B end frame (about f866-875, outside the range; seen only by histogram scan).
- Walk cadence (about 5 f/step craftsman, about 4 f green soldier): legs are often hidden by the grass.
- Camera track f558-605: few inliers on the repeating sticks, and the sign flips at f586/f598 are aliasing. Moves 6-7 are described by eye.
- Parallax ratio: no clean truck; 1.13 at f612-622 is contaminated.
- Outline widths (hair/beard contamination on the guard; chin merges with the collar).
- Blinks: none positively identified.
- Crank arm rotation f620-652 not resolved.
- Helmet fall: gravity cannot be fitted (camera moving).
- Cause of the grass lighting pop at f489 (shadow cascade?).
