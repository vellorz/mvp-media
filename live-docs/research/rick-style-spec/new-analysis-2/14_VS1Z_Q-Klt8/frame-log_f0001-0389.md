# Frame log v3 — #14 14_VS1Z_Q-Klt8 "The Ancient Jar That Warned an Empire" (35,154,460 views) — frames 1-389

- Range: f1-f389 (t 0.000-12.933 s), 1080x1920, 30 fps. **All 389 of 389 frames viewed** (every-frame sheets + single frames/strips below).
- Sheets opened (in order, all overlapping the range, plus one after for context; no sheet exists before f1): sheet_f0001-0024, 0025-0048, 0049-0072, 0073-0096, 0097-0120, 0121-0144, 0145-0168, 0169-0192, 0193-0216, 0217-0240, 0241-0264, 0265-0288, 0289-0312, 0313-0336, 0337-0360, 0361-0384, 0385-0408, 0409-0432 (context).
- Single frames / strips opened (full-res 1080 frames, cropped with PIL): strips f155-170, f219-230, f88-95, f93-124 (inventor), f125-156 (inventor), f173-204 and f199-222 (court), f36-63 (dragon mouth CU), f120-131 (ball fall); single crops f1, f97 (head, body, arm, feet), f113, f176, f215, f250.
- Tools: python PIL + OpenCV on /root/work/14_VS1Z_Q-Klt8/frames-1080 (flood-fill head box, ray outline scans, blob detection for eyes, colour-blob ball track + quadratic fit, template-matching parallax track, blend-weight least-squares fit for joins, Laplacian/Canny grid patches); camera track camA.csv (tool A, used as a hint, checked by eye); metrics.csv (luma/sat/p2/p98); words.tsv. Scripts in /root/work/zoom/14_f0001_*.py.
- /root/work/out/14_VS1Z_Q-Klt8/VIDEO.md **does not exist** (that folder has only shots/ and stems/), so the shot-boundary comparison with VIDEO.md / timeline.md is skipped.
- The older frame log under ../frame-logs/ was not read.
- Shot boundary convention used here: a dissolve is split at the first frame with incoming weight >= 0.5.

## Shot table

| shot | frames | dur | in | out | content |
|---|---|---|---|---|---|
| S1 | f1-92 | 92 f / 3.07 s | video start | hard cut 92/93 | inventor MS holding a pole with the bronze ball at the dragon; crash push to dragon-head CU; crane up over the jar lid to the emperor and guards at the throne |
| S2 | f93-224 | 132 f / 4.40 s | hard cut | dissolve f222-229 (8 f) | inventor MS warns ("if this ever falls out, run"); 2D ball drops into the frog; panic; fly-through to the throne; court laughs |
| S3 | f225-389 (continues to the dissolve that starts f404) | 165 f in range (5.50 s); visible to f410 | dissolve | (dissolve f404-410, outside range) | 3D jar with 8 gold dragons and 8 frogs: orbit, push to the front dragon, tilt down to the frog |

Joins in range: 2. Auto candidates in range: f92 (len 2) CONFIRMED as a hard cut, not a blend (blend-weight fit: f92 w=0.001, f93 w=0.996); f217 (len 10) CONFIRMED as a dissolve but **start corrected**: first blended frame is f222, not f217 (fit: f219-221 w<=0.035 = noise, f222 .13, f223 .24, f224 .39, f225 .53, f226 .67, f227 .80, f228 .89, f229 .94, f230 1.0) → 8 f. Missed by the auto list: none. Not a join: the fly-through at f157-174 (continuous 3D move with the inventor wiping past the lens at f160; [uncertain] whether a hidden cut is buried in the 2 heavily blurred frames f160-161: the throne, jar and brazier stay in consistent positions across them, so it is logged as one continuous move). Also not a join: the in-shot relight f102-106 / f118-121.

---

## S1 — f1-92

**0. Timing.** f1-92, 92 f, 3.07 s. In: video start. Out: hard cut 92|93 (0 f, no bridge; same set, opposite angle).

**1. Camera.**
| start_f | end_f | type | size | easing (evidence) | locked / moving | follows |
|---|---|---|---|---|---|---|
| 2 | 16 | push-in (slow drift) | scale 1.062, pan +0.8 % W | ease-out; speed 0.29 → 0.21 → 0.07 %W/f at 15/50/85 % | inventor and jar scale together; no parallax visible | none |
| 20 | 31 | crash push-in + pan left/up to the dragon head | scale 3.57, pan -40 % W, tilt -13 % W, roll 4.8° | ease-in-out, peak f26; speed 1.3 → 14.9 → 1.9 | everything flies; dragon head ends centre-left, ball at mouth | bronze ball / dragon mouth |
| 32 | 38 | hold (7 f) on dragon-head CU | — | speed ≤ 0.03 | — | — |
| 39 | 52 | creep push-in | scale 1.032 | linear (0.07, 0.12, 0.16) | — | — |
| 53 | 53 | 1-frame jolt (scale 1.033, ty +0.42) [uncertain: may be the tracker reacting to the glint] | | | | |
| 57 | 82 | crane up over the jar lid + pull-out (compound) | scale 0.417, pan -88 % W, tilt +166 % W (tracker magnitudes through heavy parallax: [uncertain]) | ease-in f57-68 (4.4 → 19.4 → 21 %W/f), ease-out f69-82 (6.8 → 3.7 → 0.7) | dragon head slides down out of frame (f60-66), jar lid passes as near FG (f67-72), throne set rises into view | lands on emperor + guards |
| 83 | 92 | hold 10 f on the throne wide (jar lid as FG at bottom) | — | speed ≤ 0.04 | — | — |

Hold frames 21, moving 70 (of 91 measured pairs); longest hold 10 f (f83-92). Parallax: no pan/truck ≥ 8 f with a measurable BG (n/a). Layers seen: FG (jar/lid), MG (inventor, dragon, frog), BG (blurred wall, rose window, braziers) = 3. Lens: normal-to-long in MS (BG strongly defocused: Laplacian variance 3-5 on the upper patches at f10 vs 260-1530 on the jar), macro feel on the dragon CU; camera at the inventor's chest height; warm haze/bokeh from braziers.
Camera hits: crash push peak f26 vs "ball" word f25 (+1 f); crane lands f82 vs "emperor" word f84 (-2 f).

**2. Characters first seen.** Inventor (f1), guards (f68), emperor (f71), all revealed by the crane. Design sheets below.

**3. Actions.** Inventor body held f1-22 (pole held at the dragon, arm still; only the face changes); leaves frame during the crash push (f24-26). Emperor and guards held f69-92 (body still; faces small). No body actions in S1. The pole withdraw is a prop (see 5).

**4. Face log (inventor).** f1 smug half-lid smirk; f9 eyes closed (flat lines) f9-14 (6 f); f15 wide O-eyes with dot pupils f15-22; f23-24 blurred squint during the crash push [uncertain]. Emperor f69-92: frown half-lid with moustache, no change seen in the wide. Guards: frown (left), side-eye smirk (right). No lip-sync.

**5. Asset physics.**
- Pole with ball (3D bronze ball on a dark rod): rod slides out left f41-43 (3 f, snap, no blur, no overshoot); the ball itself does not move (template track f34-55: drift ≤ 5 px = camera creep).
- Glint: white 4-point star on ball/tooth f54-58, then a soft glow on the dragon's eye f59-61 (flat 2D FX over 3D).
- Brazier flames in the BG: flicker throughout (loop length not measurable through the blur) [uncertain].
- Floating dust specks (white dots) in the CU f40-60.

**6. Graphic style.** Set: true 3D render (jar, dragon heads, frog statue: modelled, lit, glossy gold with hammered texture, sharp specular) inside a painted-look stone hall (pillars, brick wall, rose window, red throne curtains); characters are flat 2D cards. Set-edge lines: none on the 3D jar/dragon; thin dark joint lines on BG masonry (blurred). Palette: wall #8d6f7b, candle glow #8b735b, dragon gold #d3b694, robe #507cc3, jar grey #a6a1a5. Grade: luma 0.38-0.54 (median 0.433), sat 0.27-0.38, p2 0.13-0.21, p98 0.66-0.97 (median 0.91). Lighting: warm key from braziers screen-left, soft shadow on the jar's right, bloom on flames, specular on gold. DOF: very shallow in MS and CU (BG patches Laplacian 3-5 = fully soft). FX: flat 2D glint. In-world lettering: none. Vignette: mild [uncertain].

**7. Captions.** See the caption table (f1-96 rows). Hard swaps, no pop/scale.

**8. Picture events for sound.** f21 crash push (whoosh); f42 rod withdrawn (clink); f54 glint; f58 crane-up (whoosh); f93 cut.

**9. Visual-change log.** camera start 4 (f2, f20, f39, f57); face swap 3 (f9, f15, f24); prop/FX 3 (f41 rod, f54 glint, f59 eye glow); text 9 (caption swaps). Longest run where only the caption changes: f83-92 (10 f) and f32-38 (7 f).

---

## S2 — f93-224

**0. Timing.** f93-224, 132 f, 4.40 s (pure f93-221). In: hard cut. Out: dissolve, first blended f222, last f229, 8 f, linear-ish weights .13 .24 .39 .53 .67 .80 .89 .94; both sides: S2 static (hold f215-222), S3 already orbiting from f227. Bridge: [uncertain] — no matching shape; the jar body arrives at screen centre where the emperor stood.

**1. Camera.**
| start_f | end_f | type | size | easing (evidence) | notes |
|---|---|---|---|---|---|
| 94 | 97 | hold 4 f | | | |
| 98 | 135 | push-in | scale 1.191 | ease-in-out; 0.15 → 0.35 → 0.10 %W/f, peak f121 | slow push on the warning; inventor held left-third |
| 136 | 139 | hold 4 f | | | |
| 140 | 152 | shock push + pan right/down (compound) with white speed lines | scale 1.126, pan +22.6 % W, tilt +18.9 % W, roll -2.3° | ease-in-out, peak f145 (1.2 → 4.6 → 0.65) | starts 2.6 f before "run"; character re-framed to centre, BG pillars whip |
| 153 | 156 | near-hold (camera micro-shake 0.1-0.15 %W/f) | | | |
| 157 | 173 | fly-through swoop: push past the inventor (he wipes the lens bottom-left at f160) down the aisle to the throne | f162-174 alone: scale 3.81, tilt +83 % W; f160-161 untrackable (motion blur) | ease-in f157-159 (0.6 → 3.1 → 11.4), ease-out f162-174 (9.8 → 13.2 → 0.2) | lands on emperor CU on "court" (f173 vs word f171, +2 f) |
| 174-183 | | hold 10 f (f174-175, f178-183; 0.07 %W/f at f176-177) | | | |
| 184 | 214 | pull-out | scale 0.520, tilt -11.7 % W | ease-out, peak f191 (2.1 → 1.4 → 0.1) | starts on "burst" (word f184.6); reveals the guards and the carpet |
| 215 | 222 | hold 8 f | | | into the dissolve |

Hold frames 26, moving 105; longest hold 8 f (f215-222). Parallax: no clean pan ≥ 8 f with separable layers (n/a); layers seen: inventor/jar (MG), pillars (BG), and in the throne part guards/emperor (MG), throne (BG), carpet (ground) = 3. Lens: normal; throne part is a deep-focus flat painted backdrop (sharp, Laplacian 170-2960 at f205).
**In-shot relight (not a join):** face fill #f7f9f6 (f101) → #d9dad3 (f104) → #c8c9bf (f106), held to f117, back via #e3e5dd (f119) to #f8f9f5 (f121). Scene luma 0.392 → 0.316 (f101-106), 0.327 → 0.415 (f117-121). Dim lands on "this" (word f101.8), brighten on "falls" (f118.6).

**2. Characters.** Same as S1 inventor; emperor and guards seen close for the first time (design sheets below).

**3. Action table.**
| char | class | start | end | ant | travel | over | settle | type | parts moving / rigid | notes |
|---|---|---|---|---|---|---|---|---|---|---|
| inventor | talk-gesture | 98 | 101 | 0 | 3 | 0 | 0 | redraw | right arm (noodle redrawn each f), hand; torso, head, skirt rigid | raised index finger drops to belly-level |
| inventor | point | 102 | 104 | 0 | 2 | 0 | 0 | snap | arm + hand | points at dragon on "this"; held f104-116 |
| inventor | talk-gesture | 117 | 121 | 2 | 2 | 0 | 0 | redraw | arm dips (f117-119) then points up-right at the ball (f120-121) | on "falls" |
| inventor | drop | 122 | 125 | 0 | 3 | 0 | 0 | snap | arm falls to side; hand opens to 4 spread fingers (f124) | held f125-140 |
| inventor | emote (arms) | 141 | 144 | 0 | 3 | 0 | 0 | snap | both arms fling outward (hands at hip height f142, wider f143) | on "run" |
| inventor | turn | 144 | 148 | 0 | 4 | 0 | 0 | redraw | whole card flips (hairpin swaps side f145), left arm points back-left | torso tilt ≈ 10° [eye estimate]; held f148-158 |
| emperor | emote (arms) | 184 | 186 | 0 | 2 | 0 | 0 | snap | hand to belly | laugh breaks on "burst" |
| emperor | react (body) | 185 | 196 | 0 | 11 | 0 | 0 | tween | torso + head tilt: right ~15° f185-188, then topples left onto the left guard f194-196, head ~25° | [eye estimates] |
| emperor | other (laugh sway) | 196 | 224 | 0 | 28 | 0 | 0 | tween | body/head shift every frame; camera still f211-221 yet box diff 7-14 per frame; no repeat found in 10 f | non-cyclic [uncertain] |
| guard L | react (body) | 186 | 224 | 0 | 38 | 0 | 0 | tween | leans back laughing with tears; spear stays vertical | moves every frame |
| guard R | react (body) | 186 | 224 | 0 | 38 | 0 | 0 | tween | surprise f186, laugh f194, leans right; 1-f holds f211, f218 | |

Joint angles: arms are curved noodles (no measurable elbow) → n/a. Squash/stretch: none. Smear: none on characters. Secondary: hairpin bead and robe do not lag (rigid). Locomotion: none.
Holds (6+ f, body unchanged): inventor f104-116 (face keeps changing: blink f108-109, O-eyes f111), f125-140 (face: blink f130-131, O-eyes f133, sweat f138), f148-158 (camera shaking, face constant O-eyes); emperor f163-183 (face: blink f174-175, blush f177, laugh build f178-183); guards f163-185.

**4. Face log.** Inventor: f93 smug; f95-96 blink (2 f); f97 smug; f98-99 eyes closed talking; f100 half-lid open mouth; f102 stern; f105-107 "o" mouth; f108-109 blink; f110 squint; f111-117 wide O-eyes (alarm); f118 squint 1 f; f119-120 flat stern; f121-124 shout (wide open mouth, angry brows); f125-129 stern talk; f130-131 blink; f132 squint-O; f133-137 O-eyes angry; f138 sweat drop added (stays to exit f160); f142-143 blink; f144-158 panic O-eyes, open mouth. Lip-sync run f98-136 (quoted warning), mouth shape changes about every 3.3 f (line / small open / "o" / wide). Emperor: f169 frown half-lid; f174-175 blink; f177 blush appears; f178 eyes shut; f179-181 squeezed eyes, trembling mouth; f182-183 toothy suppressed grin; f184 laugh ^^ open grin; f196 cry-laugh with streaming tears. Guard R: f169 side-glance smirk; f186 O-eyes + blush; f194 laugh; ~f205 tears. Guard L: f169 frown; f187 cry-laugh tears.
Swap rate inventor f93-158: ~24 changes in 66 f = 10.9 per 30 f (bursting around the warning).

**5. Asset physics.**
- **Ball (S2 version is a flat 2D disc, pale #e5c99a with a darker dashed outline, ~81 px, semi-transparent, faint vertical ghost trail f125-129).** Emerges f119-121, falls f122-130, lands in the frog mouth f130, no bounce, stays (f130-139 y 1675-1685 = camera push drift). y samples (centre, px at 1080 W): f122 1074, f124 1165, f125 1224, f126 1293, f127 1373, f128 1463, f129 1562, f130 1675. Quadratic fit: g = 9,102 px/s² = **4.74 screen heights/s²**, R² = 0.99998 (linear R² 0.974) → accelerating fall, 9 f release-to-landing, landing on "out," (word f129.4, +0.6 f). No rotation, no squash/stretch, on ones.
- Speed lines: white thin radial strokes from the frame edges, f143-156 (14 f), drawn over the scene during the shock push; flat 2D.
- Sweat drop: blue flat decal on the head f138-160.
- Tears / blush decals on emperor and guards (f177+, f187+).

**6. Graphic style.** Inventor part: same 3D hall as S1 (blurred BG). Throne part: **flat painted/drawn backdrop** (gothic throne with quilted red upholstery, fleur-de-lis curtains, blue crest with gold dragon, gold candelabra), sharp, densely detailed, with dark ink lines on every edge (2D illustration, not 3D) — contrasted with the 3D jar. Palette: throne red #a6393c / #b25c43, gold #dcaa37, carpet blue #494f69, floor grey #7e828b, robe purple #2c2044. Grade: luma 0.31-0.46 (median 0.363; dim to 0.316 in the relight), sat 0.25-0.54, p2 0.09-0.16, p98 median 0.965. Lighting: flat in the throne backdrop; relight event in the inventor part. FX: speed lines, sweat, tears, blush (all flat 2D). Haze: none in the throne part.

**7. Captions.** Rows f97-227 of the table. "run." (f137) appears 5.6 f before its word, the earliest in range.

**8. Picture events.** f102 dim; f119-121 ball release + lights up; f130 ball lands in frog (clunk); f141 panic + shock push + speed lines (whoosh/hit); f157-161 swoop (whoosh); f184 court laughter; f222 dissolve.

**9. Visual-change log.** camera starts 5 (f98, f140, f157, f184, plus micro-shake f153); character poses 11 (table); face swaps ~33 (inventor 24, emperor 9) + guards ~6; prop/FX 6 (relight dim, relight up, ball fall, speed lines on, sweat on, tears on); text 13 swaps. Longest run with only the caption changing: none ≥ 6 f (characters move every frame f185-224; camera holds f215-222 but faces sway).

---

## S3 — f225-389 (incomplete in range)

**0. Timing.** In: dissolve f222-229 (8 f). Visible in range f222-389; continues to the dissolve that starts f404 (first blended f404, w .09 .17 .34 .49 .65 .80 .90, ~7 f, ends f410; auto f403 len 6 agrees within 1 f; outside range).

**1. Camera.** Never still (0 hold frames of 164).
| start | end | type | size | easing | notes |
|---|---|---|---|---|---|
| 227 | 315 | orbit around the jar (camera travels screen-left, rises) | jar pivot (lid knob) locked: dx 0/0/+33 px per 10 f; BG +88/+105/+127 px per 10 f; FG carpet -122/-126/-132 px per 10 f; total tracker pan +75.8 % W | linear (speed 0.6 → 1.25 → 1.2 %W/f; slight ramp-up f227-262) | starts during the dissolve; 89 f |
| 316 | 330 | slow push-in | scale 1.037 | linear | |
| 331 | 365 | push-in + crane down to a low angle on the front dragon | scale 1.255, tilt +36 % W | ease-in-out, peak f354 (0.47 → 1.63 → 1.35) | rose window rises into frame at top (f355-360) |
| 366 | 389+ | tilt down to the frog | tilt -25.8 % W in range | linear in range; tail speeds up to 2.4-2.6 %W/f at f388-389 [uncertain] | frog arrives on "frog's/open/mouth" |

Parallax (orbit, f241-272, template match at 1080): **layers 4** (far wall/rose window, columns, jar pivot, FG carpet/floor). BG and FG move in opposite directions around the locked jar; |FG|/|BG| = 122/88, 126/105, 132/127 → **ratio ≈ 1.2 (1.04-1.39)**; columns move at 0.74× the far wall. Lens: wide-normal; camera at ~frog-to-jar height, then low angle. DOF: moderate (BG wall readable). Haze: slight warm haze in the far hall.

**2. Characters.** None (3D props only: jar, 8 gold dragons, 8 frog statues).

**3. Actions.** None (no characters). Holds n/a.

**4. Face log.** n/a.

**5. Asset physics.** All props static in world space; motion is camera only. Brazier flames flicker (BG); white dust specks drift f370-403 near the frog. No falls.

**6. Graphic style.** True 3D: jar (matte grey-blue, #80767f lit / #41415b shade, soft AO at the lid seam), gold dragons (glossy, hammered texture, specular), frogs (matte grey-brown); set: stone arcades with drawn masonry joints, rose window, banners with crests, red throne at the far end, blue carpet with red diamond border (#131a34 / #49181e). Set-edge lines: thin dark lines on masonry and architecture; none on the 3D jar. Grade: **luma 0.26-0.35 (median 0.312), p98 0.66-0.82 (median 0.788)**, sat 0.29-0.38, p2 0.08-0.16. Lighting: warm candle/brazier key from screen-left/back, cool blue-violet fill on the jar's shade side (complementary warm/cool), contact shadows under frogs and the jar base. No vignette measured. Laplacian on the grid patches 0-14,844 (raw, contaminated by the jar/dragons; not comparable with the guide's 75-142, see open items).

**7. Captions.** Rows f228-398 of the table.

**8. Picture events.** f227 orbit begins (ambience); f331 push-down; f366 tilt to frog.

**9. Visual-change log.** camera changes 4 (f227, f316, f331, f366); poses 0; faces 0; FX 0; text 14 swaps. Longest run with nothing changing except the caption: none (camera always moving).

---

## Caption table (all caption events in range)
White heavy rounded sans, black outline + shadow, one line, centred, hard swap every time (no pop/scale/fade). Measured at f250 ("dragons"): ascender top y 1323, x-height top 1336, **baseline y 1376 (71.7 % H)**, ascender height 53 px, x-height 40 px, width 302 px (28 % W), centred x 540. Offset = caption on-frame minus word frame ((t·30)+1).

| on | off | text | dwell f | VO word | offset f |
|---|---|---|---|---|---|
| 1 | 4 | He | 4 | 0.00 s (f1.0) | +0.0 |
| 5 | 10 | put a | 6 | 0.20 s (f7.0) | -2.0 |
| 11 | 23 | bronze | 13 | 0.40 s (f13.0) | -2.0 |
| 24 | 37 | ball in | 14 | 0.80 s (f25.0) | -1.0 |
| 38 | 53 | a dragon's | 16 | 1.24 s (f38.2) | -0.2 |
| 54 | 65 | mouth | 12 | 1.76 s (f53.8) | +0.2 |
| 66 | 72 | and | 7 | 2.28 s (f69.4) | -3.4 |
| 73 | 79 | told | 7 | 2.44 s (f74.2) | -1.2 |
| 80 | 96 | the emperor, | 17 | 2.64 s (f80.2) | -0.2 |
| 97 | 101 | if | 5 | 3.20 s (f97.0) | +0.0 |
| 102 | 117 | this ever | 16 | 3.36 s (f101.8) | +0.2 |
| 118 | 126 | falls | 9 | 3.92 s (f118.6) | -0.6 |
| 127 | 136 | out, | 10 | 4.28 s (f129.4) | -2.4 |
| 137 | 154 | run. | 18 | 4.72 s (f142.6) | -5.6 |
| 155 | 180 | The whole court | 26 | 5.20 s (f157.0) | -2.0 |
| 181 | 193 | burst | 13 | 6.12 s (f184.6) | -3.6 |
| 194 | 198 | out | 5 | 6.48 s (f195.4) | -1.4 |
| 199 | 214 | laughing. | 16 | 6.68 s (f201.4) | -2.4 |
| 215 | 218 | You | 4 | 7.20 s (f217.0) | -2.0 |
| 219 | 227 | see, | 9 | 7.28 s (f219.4) | -0.4 |
| 228 | 234 | there | 7 | 7.68 s (f231.4) | -3.4 |
| 235 | 239 | were | 5 | 7.84 s (f236.2) | -1.2 |
| 240 | 248 | eight | 9 | 8.08 s (f243.4) | -3.4 |
| 249 | 264 | dragons | 16 | 8.28 s (f249.4) | -0.4 |
| 265 | 276 | coiled | 12 | 8.84 s (f266.2) | -1.2 |
| 277 | 285 | around | 9 | 9.20 s (f277.0) | +0.0 |
| 286 | 301 | a giant | 16 | 9.52 s (f286.6) | -0.6 |
| 302 | 312 | bronze | 11 | 10.08 s (f303.4) | -1.4 |
| 313 | 325 | jar, | 13 | 10.44 s (f314.2) | -1.2 |
| 326 | 334 | each | 9 | 10.92 s (f328.6) | -2.6 |
| 335 | 342 | holding | 8 | 11.16 s (f335.8) | -0.8 |
| 343 | 356 | a ball | 14 | 11.44 s (f344.2) | -1.2 |
| 357 | 363 | over | 7 | 11.88 s (f357.4) | -0.4 |
| 364 | 378 | a frog's | 15 | 12.08 s (f363.4) | +0.6 |
| 379 | 387 | open | 9 | 12.64 s (f380.2) | -1.2 |
| 388 | 398 | mouth. | 11 | 12.92 s (f388.6) | -0.6 (off-frame read on the context sheet) |

36 events; dwell mean 11.1 f, median 10.5 f, range 4-26 f; offset median -1.2 f, mean -1.4 f, range -5.6 to +0.6 f; no gaps between captions; captions stay at full opacity across the dissolve (f222-229) and the hard cut (f80-96 spans the cut).

---

## Character design sheets

### C1 Inventor (blue robe, hair bun with gold hairpin + green bead) — measured f97 (crops: head x180-600 y680-1240; body x180-700 y1080-1920)
- Head: round; fill bbox W **H = 335 px (31 % W)** at f97 (f1: 349, f20: 376, f121: 407, f136: 414). Fill height/width 0.90 (top is covered by the bun, so true circle ≈ 1.0). Fill **#f7f9f8** (dims to #c7c8bf in the relight).
- Outline: dark plum-brown, monoline, **asymmetric**: left (lit) side 7 px (#5c4f3c, 2.1 % H), right side 19 px (#513d49, 5.7 % H) at y 951; ray scans: lower-left 7-11 px, upper-right 22-24 px.
- Hair/hat: black bun cap with thin grey vertical stripes, hairline curl, gold bar pin (#f0c040 class) with green bead at screen-left end.
- Eyes: smug state = dark half-lid ovals 66x34 and 58x30 px (h ≈ 10 % H, w 18-20 % H), centres 71 px apart (**21 % H**), eye centre 50 % of head height above the chin; alarm state = ring "O-eyes" touching each other (glasses look), ring Ø 85 px (23 % H at H=376), dot pupils 22-25 px (6 % H). Brows: thick dark wedges 53-61 x 24 px. Nose: none. Mouth shapes: smirk dash, line, small o, open o, wide shout. Ears: none. Neck: none (head sits on collar).
- Torso: blue bean (#507cc3 → #4976b9) with white crossed collar "V" and a gold sash band (#e1a34c) at 2/3 height; bean from neck y1104 to bottom y1432 = **0.98 H**; width ≈ 205-230 px = **0.61-0.69 H**. Over a long darker skirt panel (#284184 → #21397f, vertical fold lines) to hem y1800: neck-to-hem **2.08 H**, skirt width 287 px = 0.86 H.
- Arms: **curved noodle**, dark (#2b2227-ish), 12 px thick (**3.6 % H**), no visible elbow joint; hand = dark round mitten Ø ≈ 40 px (**12 % H**) with a tiny white highlight; fingers: one index finger with a round tip (pointing poses f93-123), 4 spread fingers when the hand opens (f124-136).
- Legs: short dark stick legs (#231427) with L-shaped feet (rigid card), visible hem to sole 63 px = **0.19 H**, thickness ≈ 17 px (5 % H), foot length ≈ 82 px (**24 % H**); the far leg is drawn lighter/desaturated (depth cue).
- Total height ≈ **3.3 H** (head top estimated as fill bottom − 1 H). Clothing: flat colour blocks + a few fold strokes; no texture.
- Shading: flat fill, no cel band; takes the scene relight; stands as a flat card facing camera, DOF-sharp while the BG is soft; no visible cast shadow (feet in dark floor) [uncertain].
- Costume cue: hair bun + gold hairpin.

### C2 Emperor — measured f176 (CU)
- Head fill width at y820: x328-751 = **424 px (39 % W)**; fill **#faf7f2** (not #FDE1CC). Outline left 10 px (#3f3735), right **26 px** (#492d39) → same thin-left / thick-right asymmetry (2.4 % vs 6.1 % H).
- Crown: black mian-guan board with gold rim, bead strings (red/green/white) hanging at both ends. Eyes: half-lid dark ovals 74x36 / 85x41, centres 87 px apart (**20.5 % H**), eye h ≈ 9 % H. Moustache: dark curved handlebar; frown mouth. Blush: pink ovals. Laugh: ^^ eyes, open grin with upper teeth; cry-laugh: blue tear streams.
- Body: dark purple tube robe #2c2044 with a red-and-yellow crossed collar (#c02d26 / #f8cb54) and a red belt band (#ed5e62 / #d12a31); arms hidden at sides except when laughing (noodle arm to belly). Neck-to-hem ≈ 1.79 H at f215 (head 216 px) [leaning, uncertain]; legs hidden.

### C3/C4 Guards (left and right, same design) — measured f215
- Head W 165 px (right guard, 15 % W), aspect 0.85 (helmet covers top); fill #f8f7fa. Steel-grey helmet with red plume and gold/red brow band. Torso: **drawn scale-mail armour texture** (grey plates on #492d2c) with a round chest mirror; red skirt #842636; noodle arms; thin bent noodle legs. Torso-to-hem ≈ 2.28 H, legs ≈ 0.36 H, total ≈ 3.65 H [eye-bounded, ±0.15 H]. Prop: tall spear/halberd held vertical (stays rigid while the body sways).

---

## Counts summary (f1-389)
- Shots 3 (2 complete, S3 incomplete); joins 2 (1 hard cut, 1 dissolve 8 f); in-shot transitions 1 (fly-through f157-174) + 1 in-shot relight (f102-121).
- Camera moves 12; hold share S1 0.23, S2 0.20, S3 0.00; longest hold 10 f.
- Characters 4 (inventor, emperor, 2 guards); actions 11; holds 7; face swaps logged 38 in JSON (inventor 23, emperor 9, guards 6); blinks 6 (all 2 f except one 1-f squint); lip-sync runs 1.
- Assets 6 (rod, glint, flames, 2D ball, speed lines, dust); caption events 36; picture events for sound 12.

## NEW vs master guide (with evidence)
1. **Head outline is asymmetric: thin on the lit/left side, 2.5-3× thicker on the right side** — inventor f97 7 px vs 19 px; emperor f176 10 px vs 26 px. The guide gives one width (6-10 px MS); m.6 noted a weak "+2.5 px on the shaded side" — here it is +12 to +16 px.
2. **In-shot relight** as a story beat: whole scene and face dim 5 f (f102-106, face fill #f7f9f6 → #c8c9bf, scene luma 0.392 → 0.316) on "this ever", hold, then back up in 4 f on "falls" (f118-121). Not in the guide (the guide only has time-of-day ramps across joins).
3. **The same prop changes rendering between shots**: in S1 the ball is a 3D bronze sphere; in S2 it falls as a flat 2D disc with a dashed outline and a soft ghost trail (f119-130). The guide says hero props are true 3D.
4. **Fall physics measured**: accelerating, g = 4.74 screen heights/s², R² 0.99998, 9 f release-to-landing, no bounce, no squash, on ones (f122-130).
5. **Fly-through swoop as an in-shot transition** with the character wiping past the lens (f157-174; ease-in 3 f → blur 2 f → ease-out 12 f) — a new in-shot transition type (guide lists crane/push-through only).
6. **True orbit with a locked pivot** (f227-315): jar knob fixed, BG and FG move in opposite directions, FG:BG ≈ 1.2 — the guide's "parallax FG ≈ 2× BG" is for pans; for orbits the ratio is ≈ 1.2 with opposite signs.
7. **Mixed set construction inside one hall**: throne backdrop is a sharp flat 2D illustration with ink lines on every edge (S2 f163-224) while the jar/dragons/frogs are glossy 3D (S1, S3).
8. **Continuous laugh sway**: during the laugh (f196-224) all three characters change every frame even when the camera is still (f211-221), i.e. no holds — contradicts "holds of 10-40 f" (m.3) for this kind of beat.
9. **Grade below the v1.0 band in a lit interior**: S3 luma median 0.312, p98 median 0.788 (guide rule 14: luma ≥ 0.33, p98 ≥ 0.84). S2 median luma 0.363 passes.
10. **Emperor head fill #faf7f2** (white), not #FDE1CC as in guide c (that value is for f385-768; here f63-224 is white).
11. **Feet are long**: inventor foot ≈ 24 % H, against the guide's "0.12 H or less".
12. Captions: on before the word by median 1.2 f (range -5.6…+0.6), consistent with the guide's 0-3 f early; "run." 5.6 f early is outside the guide's -3 limit.

## CLONE SPEC (most codable parameters from f1-389)
1. hook_crash_push = scale ×3.57 + pan 40 % W in 12 f (f20-31), ease-in-out, peak at f26 = 1 f after the noun "ball" — #14 f20-31 camA.
2. crane_reveal = crane-over-prop + pull-out ×0.42 in 26 f (ease-in 12 f, ease-out 14 f), landing within 2 f of the named noun ("emperor") — f57-82.
3. slow_push_under_dialogue = ×1.19 over 38 f, ease-in-out — f98-135.
4. pull_out_on_laugh = ×0.52 over 31 f, ease-out, starting on the laugh word — f184-214.
5. orbit = pivot locked on hero prop, 89 f, ~1 % W/frame background travel, linear, FG:BG speed 1.2 opposite directions, 4 depth layers — f227-315.
6. hold_share per shot = 0.20-0.23 in character shots, 0.00 in prop showcase shots; longest hold 10 f.
7. relight_beat = scene luma −20 % (0.392 → 0.316) in 5 f on the warning word, release in 4 f on the payoff word — f102-106, f118-121.
8. fall_gravity = 4.74 screen heights/s² (≈ 9,100 px/s² at 1920 H), no bounce, landing on the word — f122-130.
9. head_outline = 7-10 px on the lit side, 19-26 px on the far side (2-2.4 % H vs 5.7-6.1 % H) — f97, f176.
10. inventor proportions = head 31-38 % W in MS; bean torso 0.98 H tall, 0.61-0.69 H wide; robe hem at 2.08 H; visible legs 0.19 H; feet 24 % H; total 3.3 H — f97.
11. arm = curved noodle, 12 px (3.6 % H), round dark mitten 12 % H, 1 pointing finger / 4 spread fingers when open — f97, f124.
12. eyes = 21 % H spacing; half-lid ovals 10 % H tall; O-eyes 23 % H rings with 6 % H pupils — f97, f113.
13. face_swap_rate (warning beat) = ~11 per second-of-30-f, blinks 2 f — f93-158.
14. lip_sync on quoted line = new mouth shape every ~3.3 f — f98-136.
15. pose changes = 2-4 f snaps/redraws, no anticipation except 2 f dips, no overshoot, no squash — action table.
16. captions = baseline 1376 px (71.7 % H), ascender 53 px, x-height 40 px, hard swap, dwell median 10.5 f, on 1.2 f before the word (median) — f250, table.
17. dissolve = 8 f, weights .13 .24 .39 .53 .67 .80 .89 .94, outgoing static, incoming already moving — f222-229.
18. speed_lines FX = white radial strokes, 14 f, paired with a 13-f shock push — f140-156.

## Open [uncertain] items
- Whether a hidden cut sits in f160-161 (2 motion-blurred frames inside the swoop); camera tool A fails there (3 inliers).
- Crane magnitudes (f57-82 tilt 166 % W, pan 88 % W) are tracker sums through heavy parallax; only the type, frames and ease are reliable.
- f53 one-frame jolt (scale 1.033): camera bump or tracker reaction to the glint.
- Emperor/guard torso tilts (15°, 25°, 10°) are eye estimates on leaning cards; guard proportions are eye-bounded.
- The laugh sway's motion type (tween vs non-cyclic redraw): per-frame change confirmed, the mechanism is not.
- Laplacian/Canny patch values are raw grid values (contaminated by props/characters) and are not on the guide's scale; no set-detail rule is written from them.
- Outline thickness: the thin side may be narrowed by bright background bleed (candle glow at f97).
- Brazier flame loop length not measurable through the DOF blur.

## Vocabulary groups (one line per shot)
- **T** S1-S3: heavy rounded sans (Montserrat-Black class), white, single line, sentence case, cap/ascender 53 px, x-height 40 px, tracking ≈ 0, black outline + drop shadow, no warp/bevel/gradient; emphasis none.
- **LM** S1-S3: hard swap, on median -1.2 f vs word, dwell 4-26 f, no stagger/easing, centred x 50 %, baseline 71.7 % H, spans joins.
- **C** S1 warm stone/gold (#8d6f7b, #d3b694, #507cc3); S2 red/gold/navy throne (#a6393c, #dcaa37, #2c2044) + relight dip; S3 warm key vs blue-violet shade (#80767f/#41415b, #131a34, #b8993e), darker grade (luma 0.31).
- **S** Monoline dark plum outline on characters, thick on one side; round heads, bean torsos; drawn ink lines on the 2D throne backdrop; none on 3D props; scale-mail texture on guards.
- **CL** S1 inventor left third, prop right; S2 inventor left third, then symmetric centre-axis throne group (authority); S3 hero jar centred, carpet as leading line; lower 30 % kept clear for captions except FG frog in S3 tail.
- **DL** S1 shallow DOF, warm brazier key, bloom, gold specular; S2 relight dip, flat backdrop lighting; S3 warm key/cool fill, AO under props, contact shadows, slight haze.
- **CM** S1 crash push + crane/pull-out; S2 slow push, shock push with speed lines, fly-through swoop, ease-out pull-out; S3 orbit, push + crane down, tilt down; no handheld; slight roll only in the crash push (4.8°).
- **MD** snaps 2-4 f, no squash/stretch, no smear on characters, ghost trail on the 2D ball, dissolve 8 f, in-shot relight 5 f/4 f, speed lines 14 f.
- **CH** head:body ≈ 1:3.3 (inventor), 1:3.65 (guards); O-eyes/half-lid; blinks 2 f; face swaps ~11/s in the warning burst; one costume cue each (hairpin, crown, helmet).
- **IA** 3D props (jar, dragons, frogs, braziers) + painted hall + 2D illustrated throne backdrop; heraldic crests and banners as in-world graphics; no documents/text in-world.
- **AV** camera hits on nouns within -2…+2 f; relight on "this"/"falls"; ball lands on "out,"; laugh pull-out on "burst".
- **EXTRA** the same story prop switches 3D → 2D between shots; the far leg is drawn desaturated as a depth cue; characters change every frame during a group laugh.
