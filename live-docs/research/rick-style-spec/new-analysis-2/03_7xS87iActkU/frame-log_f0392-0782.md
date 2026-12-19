# Frame log: 03_7xS87iActkU "Why Perfect Railroads Don't Work" (30,365,777 views), frames 392-782

- Video 1080x1920, 30 fps, 1955 f. Range f392-f782 (13.03-26.03 s) = 391 frames. **All 391 frames viewed** (every-frame sheets plus single-frame montages at 1080).
- Sheets opened, in order: sheet_f0361-0384 (context), f0385-0408, f0409-0432, f0433-0456, f0457-0480, f0481-0504, f0505-0528, f0529-0552, f0553-0576, f0577-0600, f0601-0624, f0625-0648, f0649-0672, f0673-0696, f0697-0720, f0721-0744, f0745-0768, f0769-0792, f0793-0816 (context).
- Single-frame montages from frames-1080 (scratch /root/work/zoom/v03r/): f390-405 (shot A faces), f402-415 (join 1), f644-663 (join 2), f419-436 (lean), f462-479 (stand-up), f495-512 (turn/face), f531-548 (cane/lip-sync), f544-591 (lip-sync), f584-613 (turn/hand-over/purple drain), f622-640 (throw), f684-723 (navy worker/marble), f756-785 (mallet/sparks). Full-res crops f413, f485, f615, f706, f754. rea-video strip /root/work/zoom/03_7xS87iActkU_tiles_402_*.jpg (13.36-13.79 s).
- Tools: own per-frame camera track (Shi-Tomasi + LK + RANSAC similarity, same method as camA.py, run on f380-800 because /root/work/03_7xS87iActkU/camA.csv **does not exist**); blend-weight least-squares fit; caption-band white+outline mask change detector; LK feature-speed k-means for parallax; PIL row/column pixel scans and connected-component head segmentation for character measures; Laplacian/kmeans for look.
- /root/work/out/03_7xS87iActkU/VIDEO.md does not exist, so there are no rea shot boundaries to agree or disagree with.
- Frame n = time (n-1)/30 s. "%W" = percent of frame width. H = head fill width at 1080 W.

## Shot table

| shot | frames (first blend in to last blend out) | duration (join mid to join mid) | in | out | content |
|---|---|---|---|---|---|
| A (tail) | starts before f392 (prior range) to f411 | n/a in range (20 f in range) | (prior range) | dissolve f404-411 | four workers sitting on a beam over the striped canyon |
| B | f404-f657 | f407.5-f653.5 = **246 f = 8.20 s** | dissolve f404-411 | dissolve f650-657 | boss on the track: one take, 7 camera moves |
| C | f650 to ~f794 (out of range) | f653.5 to ~f789 = ~135 f = ~4.5 s [end outside range] | dissolve f650-657 | dissolve f784-794 (outside range) | rival company's trestle bridge: navy worker, marble, top-hat tycoon striking a spike |

## Joins (auto candidates checked)

| auto candidate | verdict | by eye (first/last blended frame, length) | type | bridge |
|---|---|---|---|---|
| 402, len 4 | **confirmed, start corrected** | f404 (faint cliff top right) to f411 (faint wall stripes top left); **8 f**. Blendfit (3-97 % rule) gives f403-414, but A and B both move, which inflates it | dissolve | round heads: the boss head fades in at y 0.40H among the row of seated heads; join 3 f before "And"/"when" phrase; both shots moving |
| 653, len 4 | **confirmed, start and length corrected** | f650 (crane clearly visible; f649 marginal) to f657 (ballast ghost bottom left); **8 f** [+/-1] | dissolve | horizontal band: orange ballast shoulder line (y 0.35-0.40H) becomes the bridge deck edge; outgoing whip pan still moving; on the phrase onset "The" (f651.4) |
| 784, len 4 | outside range (starts f784 > f782); noted only. Blendfit f784-794, 11 f | dissolve | — |
| missed joins | **none**: frame-difference curve f385-800 has no single-frame spike that is not a camera move; the 1-f drawing swaps (f500/501, f587, f610) are pose swaps, not cuts | | |

---

## Shot A (tail, f392-411)

**0. Timing.** In range f392-f411 (20 f). Out: dissolve f404-411, 8 f, bridge = heads row.
**1. Camera.** One drift: f392-403, slow pan right, total +1.9 %W, scale 0.998, speed 0.30 → 0.23 → 0.04 %W/f at f393/398/402 (tool flags f397, f399, f400, f402 as < 0.10 = "still", so ease-out to drift). Locked: nothing; the whole set drifts. No follow. Hold frames 4 (tool), moving 16. Parallax not measured (no pan of 8 f or more). Lens wide, eye level slightly low, horizon tilted (Dutch ~15°) from the start of the shot. No DOF.
**2. Characters.** Engineer and seated workers were first seen before f392 (see the previous range's log). The engineer is measured in shot B.
**3. Actions.** Bearded worker: sandwich lowered from his mouth f391→f392, 1-f snap. Everything else is held f392-404 (hold, see below).
Holds: seated workers' bodies f392-404 (13 f); faces still change.
**4. Faces.** f393 engineer: grin → wide O-eyes grin (hard swap). f393 green worker: squint; f394 eyes closed. f394 bearded worker: eyes-closed smile. No lip-sync, no blink.
**5. Assets.** none moving in range.
**6. Graphic style.** Painted striped canyon wall (magenta/orange bands with fine streaks), flat sky with cloud card, wooden beam with grain. Palette (k-means f398): #ae2648 30 %, #c87d66 23 %, #4b81d2 20 %, #41265e 20 %, #dddce6 5 %. Luma 0.42, p2 0.145, p98 0.96, sat 0.70 (very saturated). Lighting is flat and even; no visible cast shadows.
**7. Captions.** "on the job." f382-400; "And" f401-404 (see the caption table).
**8. Picture events.** f404 dissolve start.
**9. Change log.** camera 1, pose 1, face 4, text 1.

## Shot B (f404-657): boss on the track, one take

**0. Timing.** f404-657; 246 f = 8.20 s between join midpoints, which is close to the top of the guide's 1.5-8.5 s. In: dissolve f404-411 (8 f). Out: dissolve f650-657 (8 f).

**1. Camera and tracking.** Rows from my LK/RANSAC track; "speeds" are %W per frame; pan and tilt totals are apparent screen motion of the background (3D set, so the numbers include parallax).

| # | start_f | end_f | type | size | easing (speed at 10 %/50 %/90 %) | follows / locked |
|---|---|---|---|---|---|---|
| B1 | 405 | 409 | drift | 0.5 %W | slow, 0.10/0.09/0.17 | — |
| B2 | 410 | 447 | push-in + crane down to rail level + roll (compound) | scale 2.62, apparent tilt −105 %W, pan +61 %W | ease-in-out, 0.77 / 8.66 (peak f425-429) / 1.18 | follows the boss as he bends; his head stays at x 0.45-0.6 W and ends large (H ~ 45 % W at f440) |
| B3 | 448 | 478 | crane up + pull back (compound) | scale 0.99, pan −65, tilt +61 | ease-in, 0.98 / 4.32 / 2.65; peak f464-469 | rises with the boss as he stands up |
| B4 | 479 | 494 | push-in | scale 1.12 | linear (CV 0.20) | boss held at frame centre |
| B5 | 495 | 533 | orbit around the boss (the cliff wall swings in from the right) + push | scale 1.44, pan −76 %W, roll ~−1°/f | ease-in-out, 1.85 / 3.01 / 0.96; peak f509-516 | boss locked at x ~0.5 W |
| — | 534 | 534 | 1-f reversal (speed 0.09) | | | |
| B6 | 535 | 622 | reverse orbit + pull-out to a two-shot | scale 0.50, pan +150 %W | ease-out, 2.22 / 2.48 / 0.29; peak f560-566 (3.7 %W/f) | boss, then boss + engineer |
| hold | 623 | 630 | fixed (speed < 0.10, frame diff 1.6-3.2) | | | two-shot: engineer left, boss right |
| B7 | 631 | 657 | object-follow whip pan + push-in, into the dissolve | pan +98 %W, scale 1.53 | ease-out, 1.63 / 9.7 (peak f637-640, 10.7 %W/f) / 4.29 | follows the thrown object to the ballast |

- Hold frames 9 (f534, f623-630) and moving frames 245 (hold share 0.035). Longest hold 8 f = 0.27 s.
- Parallax (B7, f633-643): LK feature speeds form a continuum, not discrete layers (the set is true 3D). k=3 clusters at 21.3 / 32.5 / 43.6 px/f @540, so FG:BG ≈ **2.0**, layers 3 [gap statistic not run: uncertain]. In the B5 orbit (f505-525) the cliff wall moves −16 to −19 px/f and the near ballast −5.5 px/f, with the pivot at the boss.
- Lens is wide (strong rail convergence; a ~20-24 mm feel). The camera starts at eye level, goes down to rail height (f433-460, the rail sits in the bottom third), then comes back to a low angle looking up (f481-533 show the sun disc and bloom top left). Roll of about 10-20° in B2/B3 [uncertain: perspective-confounded]. DOF: none visible on the characters; the far canyon has haze (lavender, low contrast).

**2. Character design: boss** (first frame f404; measured on f413 eye-level wide and f485 low angle; crops /root/work/zoom/v03r/b413*.jpg, b485.jpg)
- Head: circle. Fill width H = 246 px at f413 (CC bbox 238, row scan 246; 23 % W) and 249-258 px at f485 (row scans y817-829: 397-654). Ellipse fit of the lower contour 228x244 → aspect ≈1.07 (the hat hides the top). Fill #fcf8f5 (warm white).
- Outline: dark plum-brown **#372a3b** (not black); **7 px on the lit left side, 13 px on the shaded right** at y810 f485 (2.8 % / 5.1 % H; mean 10 px = 3.9 %).
- Hat: black bowler, 3D-looking gloss highlight band (#453f4b with a light rim), brim wider than the head (1.2 H). Hair: dark grey side-patch at the right temple, seen only in 3/4 view (f501+).
- Eyes: black dot pupils under thick angular brows; no highlights. Mouth: small curved stroke; gritted-teeth box (f507+) with a white tooth grid. No nose, no ears, no neck (the head sits on a collar with a black bow tie and a white shirt V).
- Torso: rounded bean, mustard waistcoat #cfa52f (shadow side #aa7e1f, flat cel band), gold buttons, a watch chain of gold beads, two welt pockets, a fine dot pattern texture on the cloth (visible at 1080). Torso height head-bottom to hem = 0.83 H (f413; 1.06 H incl. trouser seat at f485, low angle); width 0.95 H (f413) / 1.08 H (f485): a heavy character.
- Arms: dark single lines, jointed 2-segment; right arm akimbo with **elbow ≈75°** (f485: shoulder (645,920), elbow (710,960), hand (635,1030)). Thickness ≈19 px perpendicular (7.7 % H). Hands are dark round mittens ≈30 px (12 % H), no fingers.
- Legs: two dark lines, no visible knee in this range (rigid card), 20 px thick (8 % H), length 1.28 H (f413). Feet are only slight line ends (≤0.08 H). Total height 3.1 H (f413). At the low angle of f485 it reads 3.7 H, so camera height changes the apparent proportions by about 20 %.
- Prop: gold cane (#c9a03a, round knob), as long as the legs.
- In the 3D set: a flat card, which turns by drawing swaps (front → 3/4 at f501, back view at f587). It takes the scene tint: in the cliff light it warms (#d1a42f vs #cba12b). No visible contact shadow on the ballast [uncertain]. No DOF.
- Costume cue: bowler + cane + watch chain = the boss.

**2b. Engineer** (first seen before range; measured f615, crop e615.jpg): H ≈262-273 px (row 960: 232-493; CC bbox 273). Outline 12-13 px (#3a2d34; 4.6 %). Striped blue/white railroad cap (stripes #4d5f9a/#ffffff), brown hair tuft on the left, red neckerchief with white dots, teal vest #2fb59a with a pocket flap and a dark belt, dark-brown trousers. Torso 0.98 H, legs 1.37 H, total 3.36 H (camera low: [uncertain] by +15 %). Arms jointed lines, mitten hands. Same construction as the boss.

**3. Action table (boss and engineer)**

| char | class | start | end | antic | travel | over | settle | type | parts / rigid | joint at extreme | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| boss | other: lean down to inspect | 424 | 431 | 0 | 7 | 0 | 0 | tween | whole body + head rotate as one card about the feet; legs bend | torso tilt ≈50° [uncertain, camera roll] | starts 1 f after the surprise face (f423) |
| boss | stand-up | 465 | 474 | 0 | 9 | 0 | 0 | tween | whole body rotates back | tilt ≈5° | on the word "every" (473.8) |
| boss | other: hand to hip | 466 | 471 | 0 | 5 | 0 | 0 | snap | right arm | elbow ≈75° | |
| boss | turn | 500 | 501 | 0 | 1 | 0 | 0 | snap | drawing swap front → 3/4; arm moves from hip to belly | — | |
| boss | emote: cane raise | 535 | 542 | 0 | 7 | 0 | 0 | tween | cane rotates about the hand ≈80° (≈11°/f), body rigid | — | held horizontal f542-586 |
| boss | turn (head to back view) | 587 | 587 | 0 | 1 | 0 | 0 | snap | head drawing | — | on "But" caption |
| boss | reach/grab | 593 | 597 | 0 | 4 | 0 | 0 | snap | arm out | — | hand-over f597-605 |
| engineer | reach/grab | 595 | 598 | 0 | 3 | 0 | 0 | snap | arm | — | 2 f behind the boss (stagger) |
| boss | turn (to front) | 610 | 610 | 0 | 1 | 0 | 0 | snap | head and body drawing | — | |
| engineer | throw | 625 | 629 | 2 | 2 | 0 | 0 | snap | arm back (625-627), forward (628-629) | — | object leaves frame left at f631; camera whips after it |

No squash/stretch, smear or motion blur on characters. No secondary motion on clothing. The cane and object are props (see 5).
**Holds (6 f or more):** boss f412-423 (12 f; face changes at 421, 423); boss f474-499 (26 f, frown); boss f502-534 (33 f; face swaps f505-507, purple fill 515-521, steam); boss f543-586 (44 f; lip-sync, steam); boss f611-631 (21 f; face swap 632 just after); engineer f569-594 (26 f, smug face); engineer f606-624 (19 f).

**4. Face log.** f412 frown; f421 skeptical brow; **f423 wide O-eyes** (VO "sees" 423.4); f433-434 flat closed eyes; f435 suspicious brow; f451 angrier squint; f469 one-eye squint; f471 angry frown; f505 frown; **f506 clenched >< eyes + wavy mouth**; **f507 gritted teeth** (caption "face" on); **f515-521 purple fill rises** bottom-up through the head (7 f, VO "goes purple" 521-531); f524 steam on; **lip-sync f544-586** ("You're wrecking my railroad", quoted line) at ≈2.5 f per mouth shape [uncertain ±0.5] with shapes flat / small / open / O / wide-teeth; f587 back of head; **f601-610 purple drains** top-down over 10 f; f610 gritted teeth (white); **f632 wide O-eyes shock**, f634 O-mouth. Engineer: f569 smug half-lid; blink f595-596 (2 f); f597 smirk. Eye direction: boss looks down at the rail f433-460, frontal otherwise.

**5. Asset physics.**

| object | class | start | end | easing | notes |
|---|---|---|---|---|---|
| purple face fill | stream/flow (fill-level wipe) | 515 | 521 | linear | level rises ~1/7 of the head per frame, a flat 2D colour #8a3fd0-ish with small bubble dots; stays to f600 |
| steam puffs at the ears | scale pop then loop | 524 | 606 | pop 524-528 (4 f, 0 → full) | 3 white cloud puffs per side with grey outlines, pulsing/drifting; loop period [uncertain]; shrink and fade f600-606 |
| cane | rigid rotate | 535 | 542 | ease-out | ≈11°/f, no blur |
| purple drain | stream/flow | 601 | 610 | linear | 10 f |
| thrown object (spike-like, dark) | rigid translate | 628 | 647 | [uncertain] | camera follows it; lands among the ballast ~f644-646 (small dark object on the orange shoulder f644-648). Fall samples not usable (camera whip) |
| birds | float/bob | 409 | 640 | linear | 1-2 tiny silhouettes, wings flap |

**6. Graphic style.** True 3D set: rails with bevelled steel heads (specular highlight line), wooden sleepers, **3D-modelled ballast stones** (rounded, individually shaded, red/blue-grey mix), a red layered canyon cliff with painted horizontal strata (orange/red/maroon bands) and small cacti, a lavender far canyon with haze, a far trestle bridge with railing. Sky gradient with a sun disc and bloom (f481-500), soft clouds. Set-edge lines: none on the cliff or ballast; thin dark lines on the far railing only [not measured]. Palettes (k-means): f450 #322337 32 %, #d9d7e6 19 %, #7d585b 16 %, #6590de 16 %, #a5887a 15 %; f530 #dd7336 33 %, #4e2532 22 %, #cc331d 21 %, #8f5f84 17 %; f600 #bbc6e3 40 %, #594a78 18 %, #3a2835 17 %. Grade: luma 0.48-0.54, p2 0.08-0.14, p98 0.89-0.98, sat 0.28-0.33 (sky shots) to 0.75 (cliff shots). Lighting: warm sun from upper left, soft shadows under sleepers, AO in the ballast. Laplacian variance (fixed grid) on set patches: 93-7067 [uncertain: patches not screened for characters/caption]. FX: flat 2D (purple fill, steam puffs). Gloss on the bowler and rails. No vignette.
**7. Captions.** f401-647, 25 events (table below).
**8. Picture events.** f421 crash push/crane down; f423 surprise; f465 crane up; f507 rage; f515 purple boil; f524 steam pop; f535 cane swish; f587 turn; f601 purple drain; f627 throw; f632 whip; f645 landing.
**9. Change log (shot B).** Camera starts/changes 8; character pose 10; face swaps 20 + lip-sync run; prop/FX 6; text 25. The longest run where only the caption changes is 2 f (f623-624). The camera moves on 245 of 254 frames.

## Shot C (f650-782 in range): rival's trestle bridge

**0. Timing.** Starts with the dissolve f650-657; continues past f782 (out: dissolve f784-794, outside range). In range 133 f.
**1. Camera.**

| # | start_f | end_f | type | size | easing (10/50/90 %) | follows |
|---|---|---|---|---|---|---|
| C1 | 654 | 672 | slow push-in | scale 1.15 | ease-out 0.59/0.27/0.65 | — |
| C2 | 673 | 688 | truck/pan + push toward the navy worker | scale 1.36, pan +39 %W | ease-in 0.93/2.71/4.50 | navy worker |
| C3 | 689 | 702 | orbit/crane to frontal on the worker | [uncertain: track unreliable, the character fills the frame] | [uncertain] | worker held left-centre |
| C4 | 703 | 712 | slow pull-out | scale 0.94 | linear | worker |
| C5 | 713 | 731 | push-in past the worker down to the rail | scale 3.21 | ease-out 0.87/4.39/1.74; peak f720-722 (8.6) | the released marble |
| C6 | 732 | 768 | object-follow pan along the rail, then pull-out reveal of the top-hat man | pan −196 %W, scale 0.40 | ease-out 3.38/9.02/0.67; peak f739-744 (≈11 %W/f) | marble, then tycoon |
| C7 | 769 | 782+ | slow pull-out drift | scale 0.954 | linear (0.38/0.26/0.26) | tycoon |

Hold frames 0 (the camera never stops in shot C). Parallax (C6, f734-748): k=3 feature-speed clusters at 25.6 / 45.8 / 65.5 px/f, so FG (near railing posts, orange box) : BG (far mesas) ≈ **2.6**; 3 layers, continuous [uncertain]. Lens wide; the camera goes rail-level → chest height → rail-level. No DOF blur measured; far mesas hazed lavender-pink.

**2. Character design.**
- **Navy worker** (first f651 as a small figure; measured f706, crop n706.jpg): head circle, H = 353 px (CC bbox, 33 % W: medium close). Fill #fcf8f9, outline #362930. Navy peaked cap (#2c3f78, glossy, gold braid band and a gold winged "VP" badge = in-world company mark), dark hair under the cap. Half-lid eyes, small o mouth. Navy double row of gold buttons, black belt with a gold buckle and a dark pocket patch: a flat colour-block uniform with a cel shadow. Arms jointed lines with dark mitten hands; holds a white glass marble (white circle with a dark outline, ≈ 7 % H). Legs bent at the knee while crouched (jointed, knee ~90° f700-713) [uncertain angle].
- **Top-hat tycoon** (first f651 far on the platform; measured f754, crop t754.jpg): H ≈205 px (row 766-959 at y760; CC bbox 209). Outline ≈9 px (#3b3235, 4.4 %). Tall black top hat with a gold band and a gloss line, black hair sweeping over one eye, smug wide grin. Near-black frock coat #2f2629 (a bean torso, long), gold buttons and gold cuff braid. Thin rigid leg lines. Holds a wooden-handled mallet (orange head). Costume cue: top hat + gold trim = the rich rival.
- **Background crowd** f757+: 3-5 tiny figures (H < 30 px) at the crane base, static [not measured].

**3. Actions.**

| char | class | start | end | antic | travel | over | settle | type | notes |
|---|---|---|---|---|---|---|---|---|---|
| navy worker | stand-up (rise from bent-over) | 694 | 700 | 0 | 6 | 0 | 0 | tween | [uncertain: camera orbit confounds] |
| navy worker | drop (marble onto rail) | 714 | 722 | 0 | 8 | 0 | 0 | tween | marble rolls from f722 |
| top-hat | lift (mallet to overhead) | 758 | 759 | 0 | 2 | 0 | 0 | snap | |
| top-hat | strike/hit | 768 | 769 | 9 (overhead hold 759-768) | 1 | 0 | 0 | snap | sparks from f770, on "first." (769.0) |
| top-hat | lift (second swing) | 779 | 781 | 0 | 2 | 0 | 0 | snap | continues past range |

Holds: navy worker f700-713 (14 f; face swaps); top-hat f759-768 (10 f, mallet overhead with a slight wobble); navy worker bent over the rail f655-693 (≈39 f, small in frame).
**4. Faces.** Navy: f698 half-lid; f700 neutral o-mouth; f712 eyes closed (1-f blink) [uncertain]; f716 half-lid. Top-hat: f753 smug closed grin; f758 smirk. No lip-sync.
**5. Assets.** Crane steam plume: continuous stream f650-782 (soft white volumetric-looking puff column). Bunting flags: slight flap [uncertain]. **Marble**: roll along the rail f722-746, tracked by the camera, small glass sphere with a specular dot, linear [uncertain]. **Sparks**: particle burst f770-781 (onset 1 f after the strike; peak f773-775 with ≈20-30 flat orange-yellow #ffd36a streaks with glow; they spread down and out along the rail; mostly gone by f781). Mallet: rigid rotate with the swings.
**6. Graphic style.** True 3D trestle bridge: plank deck with wood grain, dark-navy steel rails, iron railings with X bracing, lamp posts with brass finials, a yellow lattice crane, bunting flags (green/black/orange), striped desert mesas beyond, flat painted cloud sky. Palette f660 #984d46 25 %, #5a8dd5 25 %, #2f161e 23 %, #583c48 14 %, #cbbec5 10 %; f720 #949dc7 31 %, #9b5b5c 23 %, #2d202f 20 %, #494a6f 18 %; f770 #457fd9 32 %, #7a4d4e 29 %, #3a2631 18 %. Grade: luma 0.39-0.46, p2 0.08-0.11, p98 0.82-0.98, sat 0.39-0.53. Lighting: daylight key from upper right, shadows of the railing on the deck (f700-745 show dark-blue cast shadows), gloss on the rails and lamp posts. In-world lettering: "VP" cap badge (and "VANDERGOLD PA..." on the train car just after the range, f789+). FX: flat 2D sparks with glow. Set edge lines: dark navy on steel parts (rails, railings) [width not measured].
**7. Captions.** f648-782, 12 events (below).
**8. Picture events.** f650 dissolve + steam crane ambience; f713 push-in; f722 marble release and roll to f746; f733 fast pan; f758 mallet up; **f769 strike (clang) + f770 sparks**; f780 mallet up again.
**9. Change log (shot C in range).** Camera starts/changes 7; pose 5; face 6; prop/FX 4; text 12. The camera moves on every frame, so the longest run with only a caption change is 0 f.

## Captions and text (all events in range)

Style throughout: white heavy rounded sans, black outline, one line, centred. "And" occupies y 1323-1376 → **cap height 54 px, baseline y1376 = 71.7 % H** (matches guide d). Hard swap on one frame, no pop or scale. Offset = caption on − VO word start frame (t*30+1).

| on | off | text | dwell f | VO word t (frame) | offset f |
|---|---|---|---|---|---|
| 382 | 400 | on the job. | 19 | (prior) | — |
| 401 | 404 | And | 4 | 13.36 (401.8) | −0.8 |
| 405 | 407 | when | 3 | 13.52 (406.6) | −1.6 |
| 408 | 420 | his boss | 13 | 13.68 (411.4) | −3.4 |
| 421 | 426 | sees | 6 | 14.08 (423.4) | −2.4 |
| 427 | 441 | a finger | 15 | 14.32 (430.6) | −3.6 |
| 442 | 450 | wide | 9 | "finger-wide" 14.48 (435.4) | +6.6 (the second half of one token) |
| 451 | 459 | gap | 9 | 15.12 (454.6) | −3.6 |
| 460 | 468 | between | 9 | 15.44 (464.2) | −4.2 |
| 469 | 480 | every | 12 | 15.76 (473.8) | −4.8 |
| 481 | 490 | single | 10 | 16.08 (483.4) | −2.4 |
| 491 | 501 | rail, | 11 | 16.40 (493.0) | −2.0 |
| 502 | 506 | his | 5 | 16.88 (507.4) | −5.4 |
| 507 | 517 | face | 11 | 17.12 (514.6) | −7.6 |
| 518 | 524 | goes | 7 | 17.36 (521.8) | −3.8 |
| 525 | 542 | purple. | 18 | 17.68 (531.4) | −6.4 |
| 543 | 548 | You're | 6 | 18.24 (548.2) | −5.2 |
| 549 | 560 | wrecking | 12 | 18.40 (553.0) | −4.0 |
| 561 | 586 | my railroad. | 26 | 18.80 (565.0) | −4.0 |
| 587 | 592 | But | 6 | 19.76 (593.8) | −6.8 |
| 593 | 605 | he won't | 13 | 19.92 (598.6) | −5.6 |
| 606 | 621 | close a | 16 | 20.40 (613.0) | −7.0 |
| 622 | 635 | single | 14 | 20.96 (629.8) | −7.8 |
| 636 | 647 | one. | 12 | 21.28 (639.4) | −3.4 |
| 648 | 658 | The other | 11 | 21.68 (651.4) | −3.4 |
| 659 | 670 | company | 12 | 22.08 (663.4) | −4.4 |
| 671 | 678 | lays | 8 | 22.56 (677.8) | −6.8 |
| 679 | 682 | their | 4 | 22.72 (682.6) | −3.6 |
| 683 | 693 | rails | 11 | 22.88 (687.4) | −4.4 |
| 694 | 701 | end | 8 | 23.20 (697.0) | −3.0 |
| 702 | 717 | to end, | 16 | 23.44 (704.2) | −2.2 |
| 718 | 731 | perfectly | 14 | 24.00 (721.0) | −3.0 |
| 732 | 745 | smooth | 14 | 24.56 (737.8) | −5.8 |
| 746 | 750 | and | 5 | 24.88 (747.4) | −1.4 |
| 751 | 765 | finishes | 15 | 25.20 (757.0) | −6.0 |
| 766 | 779 | first. | 14 | 25.60 (769.0) | −3.0 |
| 780 | 784 | Their | 5 | 25.92 (778.6) | +1.4 |

Summary: 36 events with a VO word. **Median offset −3.7 f (caption leads), range −7.8 to +1.4** (excluding the "finger-wide" split). Dwell median 11 f, mean 10.8, min 3, max 26. Captions span both dissolves at full opacity ("when" f405-407, "his boss" f408-420, "The other" f648-658). No gaps between captions. Note: the caption reads "smooth" while the VO says "smooth," (the comma is dropped in the caption).

## Counts summary (range f392-782)

- Shots: 3 touched (1 complete: B; A tail; C to f782). Joins in range: 2 (both dissolves, 8 f each), plus 1 just after the range (f784).
- Camera moves: 15 rows (A 1, B 7, C 7) plus 1 fixed hold (f623-630).
- Characters: 4 design sheets (boss, engineer, navy worker, top-hat tycoon) plus seated workers and crowd mentioned.
- Actions: 16. Holds: 10. Face events: 26 + 1 lip-sync run. Assets: 11. Caption events: 37. Picture/sound events: 21.
- Visual-change classes (whole range): camera start/change 16; character pose 16; face swap 26 (+ lip-sync ≈17 shapes); prop/FX 10; text 37. The longest run with only a caption change is 2 f (f623-624), because the camera is moving on 375 of 391 frames.

## VOCABULARY groups (one line per shot)

- **T**: shots A-C: heavy rounded sans (Montserrat Black/Arial-Black class), white #FFFFFF, black outer stroke, drop shadow, sentence case as spoken, cap 54 px @1920 (2.8 % H), tracking ≈0, single line, centred, no gradient/glow/bevel/warp. In-world: "VP" badge (shot C), serif "VANDERGOLD" on the train just after range.
- **LM**: hard swap, 0 f entry/exit, no easing or overshoot; dwell 3-26 f (median 11); leads the VO by a median of 3.7 f; baseline 71.7 % H, x centre 50 %.
- **C**: A: hot magenta/orange striped canyon with blue sky (sat 0.70); B: cool lavender sky / track (sat 0.28-0.33) alternating with hot orange-red cliff (sat 0.75) as the orbit swings; purple rage accent #8a3fd0-ish; C: blue sky + warm wood + navy steel (sat 0.39-0.53). Blacks lifted p2 0.08-0.15; p98 0.82-0.98.
- **S**: round heads, bean torsos, monoline dark plum outline 7-13 px (thicker on the shaded side); set surfaces painted (strata, wood grain) with no ink hulls; rails have specular lines.
- **CL**: one focal character at centre or thirds; caption band kept on ground/rails (it sits over the boss's waist at f505-560 and over legs: captions overlap bodies in close shots); leading lines = rails converging to the vanishing point.
- **DL**: sun key with bloom (B f481-500), soft AO in the ballast, railing cast shadows (C), far haze (lavender), no vignette, no DOF blur on characters. Parallax FG:BG 2.0 (B) and 2.6 (C).
- **CM**: wide lens; crane-down to rail level, orbit, reverse orbit, object-follow whip pans (≈10-11 %W/f peaks), push-in 3.2x in 19 f (C5); no static hold over 8 f.
- **MD**: body moves are tweens of rigid cards (7-9 f) or 1-2 f snaps; anticipation only on the mallet (9 f overhead hold); no squash/stretch/smear; FX pops 4 f; fill-level wipes 7-10 f; dissolves 8 f.
- **CH**: head:body ≈1:3.1; face swaps every ~10-15 f; lip-sync ≈2.5 f/shape on a quoted line; blinks 1-2 f; costume cues bowler/cane, striped cap, VP cap, top hat.
- **IA**: true 3D sets with painted textures; 3D props (rails, crane, lamp posts, marble); in-world logo badge "VP".
- **AV**: dissolves on phrase onsets ("when", "The other"); strike on "first." (f769 vs word 769.0, 0 f); stand-up on "every"; surprise face on "sees" (f423 vs 423.4).
- **EXTRA**: the thrown object is used as a camera guide into the join (B7 → dissolve); purple rage fill + steam puffs as a reusable anger FX kit; captions overlap the character's body in close shots.

## NEW vs master guide (with evidence)

1. **Caption timing leads the VO by more than the guide says**: median −3.7 f, range −7.8 to +1.4 (36 events, f401-780). The guide says 0-3 f before the word.
2. **Long one-take scene**: shot B lasts 8.2 s (f407.5-653.5) and holds 7 camera moves (crane-down to rail, crane-up, push, orbit, reverse orbit, hold 8 f, object whip). This supports "takes, not cuts"; it is a 246-f take inside a 2-join stretch.
3. **Whip pans as object-follow**: B7 peaks at 10.7 %W/f (f637) and C6 at ≈11 %W/f (f739-744), both following a moving object (thrown spike, rolling marble), and B7 runs straight into a dissolve. The guide says "never whip pans as a default"; here they are motivated by the object.
4. **Body pose changes as rigid tweens, not snaps**: boss lean f424-431 (7 f) and stand-up f465-474 (9 f) rotate the whole card smoothly. The guide (c, m.3) says changes happen in 1-3 f. Snaps still apply to turns, arms and props (f500-501, f587, f610, f758-759, f768-769).
5. **Rage FX kit**: a face-fill colour wipe bottom-up over 7 f (f515-521) and top-down drain over 10 f (f601-610), plus white cartoon steam puffs that pop on over 4 f (f524-528) and fade over 6 f (f600-606). Neither the face fill as a timed wipe nor the steam is in m.5.
6. **Spark particle burst**: flat glowing streaks for 11 f, 1 f after a 1-f strike (f769 → f770-781), with a 9-f overhead hold as anticipation.
7. **Outline thicker on the shaded side**: boss 7 px lit vs 13 px shaded (f485 y810). This supports m.6's "weak tendency", with a 6 px difference here.
8. **Limb thickness ≈8 % H** (boss arms 19 px, legs 20 px at H 246-256), above m.2's 5-7 %.
9. **Apparent proportions vary about 20 % with camera height** (boss total 3.1 H at eye level f413 vs 3.7 H at low angle f485). Proportion rules need a camera-height condition.
10. **Captions sit over the character's body** in close shots (f505-560: "face/goes/purple./You're/wrecking" over the boss's waistcoat). The guide says the lower third is kept clear of faces; bodies are not kept clear.
11. **Grade extremes inside one take**: saturation swings from 0.33 (sky, f450) to 0.75 (cliff, f530) as the orbit moves. This is a palette shift by camera, not by a join.

## CLONE SPEC (most codable parameters from this range)

1. dissolve_len = 8 f (both joins, f404-411 and f650-657), placed 0-3 f before a phrase onset; the caption stays on top.
2. long_take_max ≈ 246 f (8.2 s) with 7 moves; camera_still_share = 0.035 (B) and 0.00 (C); max_hold = 8 f.
3. crane_push_peak_speed = 8.6 %W/f (scale-equivalent) at mid-move, ease-in-out over 38 f (f410-447); push total scale 2.6.
4. object_follow_pan_peak = 10-11 %W/f, ease-out, 19-37 f (f631-649, f732-768).
5. push_in_to_detail: scale 3.2x in 19 f, ease-out, peak at 40 % (f713-731).
6. parallax_FG_BG = 2.0-2.6 (k-means feature speeds; 3D continuum).
7. body_tween_len = 7-9 f for whole-body lean/rise (rigid card rotation, no anticipation, no overshoot).
8. limb/prop snap = 1-2 f (turn swaps, mallet lift, strike).
9. strike anticipation = 9 f overhead hold; sparks start 1 f after impact, last 11 f.
10. face_fill_wipe = 7 f up / 10 f down, linear; steam pop = 4 f on, 6 f off.
11. lipsync = ≈2.5 f per mouth shape on quoted lines only.
12. caption_lead = median 3.7 f before the word (range 1-8 f); dwell median 11 f; cap 54 px @1920; baseline 71.7 % H.
13. head_outline = 7 px lit / 13 px shaded at H ≈250 (2.8-5.1 % H), colour #372a3b (dark plum, not black).
14. body: torso 0.83 H, legs 1.28 H, total 3.1 H (eye level), limbs ≈19-20 px (8 % H), mitten hands 12 % H, elbow 75° akimbo.
15. head_fill = #fcf8f5 warm white; H = 23 % W in MS-wide, 33 % W in medium close (navy worker f706).
16. grade: p2 0.08-0.15, p98 0.82-0.98, luma 0.39-0.54, sat 0.28-0.75 within a shot.

## Open [uncertain] items

- Torso tilt in the lean (≈50°) and the navy-worker rise: the camera's roll and orbit confound them.
- Camera totals (pan/tilt %W, roll) include 3D parallax; C3 (f689-702) is not measured because the foreground character dominates the features.
- Depth-layer count: the speeds are continuous; k=3 was chosen by eye, and the gap statistic was not run.
- Lip-sync frames per shape (2.5 ±0.5) was counted from 1080 montages at small scale.
- Steam loop period, bunting flap and marble speed were not measured.
- Thrown-object fall samples are not usable (whip camera).
- Laplacian variance per patch is not screened for characters, so it is not reported as a rule.
- Head aspect: the hat hides the top of every head in range (boss ≈1.07 from the lower contour).
- Join 2 start f650 vs f649 (±1); shot C end and join 3 are outside the range.
- Contact shadows of characters on the ballast: not visible in this range.
