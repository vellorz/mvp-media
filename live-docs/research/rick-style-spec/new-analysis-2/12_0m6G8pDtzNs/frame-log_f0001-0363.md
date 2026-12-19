# Frame log v3 — #12 0m6G8pDtzNs "The Job Nobody Wants in Japan" (18,827,231 views) — frames 1-363 (0.000-12.067 s)

- Video: 1080x1920, 30 fps, 1815 f. Range f1-f363. **All 363 of 363 frames viewed** (every frame on the every-frame sheets; fast motion and joins re-opened as single-frame strips).
- Sheets opened, in order (no sheet exists before f1): sheet_f0001-0024, f0025-0048, f0049-0072, f0073-0096, f0097-0120, f0121-0144, f0145-0168, f0169-0192, f0193-0216, f0217-0240, f0241-0264, f0265-0288, f0289-0312, f0313-0336, f0337-0360, f0361-0384, plus context sheet f0385-0408.
- Single-frame strips opened (540 frames, own PIL strip script, scratch /root/work/zoom/): f24-39, f34-41, f42-53, f62-72, f71-80, f93-104, f133-148, f146-177 (legs), f231-244, f279-290, D-face strip f326-362 (every 2nd f), f346-357. Full-res 1080 frames opened with px grids: f1 vs f14, f57, f110, f150, f204, f320. Pixel scans (getpixel rows/columns) on f57, f110, f150, f260, f320, f330.
- Tools: camA.csv (tool A camera track), own blend-weight fit (least-squares weight of frame n between the frames bracketing a join, caption band masked), cv2 template tracking (head positions), polynomial fit for the fall. `rea-video tiles` was not used (own strips gave the same consecutive-frame view).
- rea-video VIDEO.md: **/root/work/out/12_0m6G8pDtzNs/ does not exist**, so there were no shot boundaries to agree or disagree with.
- Px are at 1080 W unless "@540". H = head fill width of the character measured.

## Shot table

| shot | first f | last f | dur f / s | in | out (first blended f, len) | content |
|---|---|---|---|---|---|---|
| S1 | 1 | 72 | 72 / 2.40 | video start (no fade) | match dissolve f73, 5 f (f73-77), bridge = FIRE button | blurred employee A behind a FIRE/EMPLOYEE button; a stick-arm hand slams it; A is ejected through the ceiling in his chair, falls back, lands |
| S2 | 78 | 136 | 59 / 1.97 | J1 | match dissolve f137, 8 f (f137-144), bridge = boss's head | boss B behind the same button (label now blank) in a wood-panelled office; lifts a STORAGE key |
| S3 | 145 | 234 | 90 / 3.00 | J2 | dissolve f235, 7 f (f235-241), partial bridge = desk | B walks employee C through the open-plan office to a "CAREER DEVELOPMENT ROOM" door (relabelled STORAGE); door opens |
| S4 | 242 | 281 | 40 / 1.33 | J3 | match dissolve f282, 6 f (f282-287), bridge = TO DO tray → wall clock (same screen spot) | desk with tape outline of a missing computer, cobwebbed TO DO tray, OUT OF ORDER printer |
| S5 | 288 | 363+ | 76 in range (continues; next auto candidate f412) | J4 | — (beyond range) | wall clock; tilt down + pull out reveals guy D with feet on desk, scrolling phone |

Joins confirmed: 4 of 4 auto candidates in range (f73, f137, f235, f283), none rejected, none added. Auto lengths differ: f73 auto 6 f, by eye 5 f; f137 auto 4 f, by eye 8 f (f137 first faint ghost, f144 last faint 誠 scroll; blendfit weights .13→.87 over f137-144); f235 auto 4 f, by eye 7 f (weights .13→.88 f235-242); f283 auto 2 f / start 283, by eye start f282, 6 f (weights .17 at f282 → .88 at f287, .96 f288). Two candidate-like camera-track spikes NOT joins: f37-40 (tracker inliers 4-29; by eye one continuous crash tilt-up/pull-out + rack focus, strip f34-41) and f65-70 (inliers 3-7; continuous tilt-down + push + rack focus back to the button, strip f62-72). f222-224 spike = the door panel swinging across the frame, not a join.

---

## S1 f1-72 (2.40 s)

**0. Timing**: f1-f72, 72 f / 2.40 s. In: frame 1 is already the picture (no fade, no black). Out: match dissolve f73-f77 (5 f), button stays at the same screen spot (x 50 % W, y ~30 % H in f71 and f78), FIRE/EMPLOYEE label fades out (f74 dim, f76 ghost, f77 trace, f78 clean). Caption "companies" stays on top through the dissolve.

**1. Camera** (camA rows + eye):
| start_f | end_f | type | size | easing (evidence) | locked / moving |
|---|---|---|---|---|---|
| 1 | 14 | crash push-in (+slight tilt down) | scale 4.3 (camA product f2-14); by eye button box 214 px (f1) → ~860 px (f14) = 4.0x | ease-out: speed 11.6 (f2) → 6.6 (f8) → 0.21 (f14) %W/f; fit ease-out err .061 | button centred, everything scales |
| 15 | 28 | slow push / drift | scale 1.087, tilt +2.8 %W | ease-in-out (0.03 → 0.59 → 0.09) | button centred |
| 29 | 40 | crash tilt-up + pull-out + rack focus from button to A | scale ~0.62, ty +60 %W (camA, f37-40 low inliers) | accelerating into f37 impact (2.2 → 7.2 → 12 %W/f), [uncertain] after f37 | follows A as he is ejected (object-follow) |
| 41 | 50 | settle on the wide (A at the ceiling then falling) | scale 0.95, ty +12.6 | ease-out (3.8 → 0.7 → 0.02) | wide room locked |
| 51 | 61 | near hold/drift (tilt -3.4 %W) | scale 1.02 | ease-in-out, peak 0.55 | A centred |
| 62 | 72 | tilt-down + push + rack focus back to the button | ty -53 %W, scale ~0.84 by tracker (f68 glitch, inliers 3) [uncertain size] | ease-in (1.25 → 6.8 → 12.7 %W/f to f67), arrives f71-72 | ends on the button framing of f13 (button at same spot → bridge to S2) |
Hold frames 4 of 71 frame pairs (<0.05 %W/f: f15, f50, f51, f60 region); moving 67. The camera never stops longer than 1 f. Parallax: n/a (no pan ≥ 8 f; moves are push/tilt). Lens feel: wide-normal on the room, macro/tele DOF on the button (f1-36 A is blurred ~8-12 px @540 behind the sharp button; f39+ A sharp). DOF is a real rack focus: button sharp f1-36, A sharp f40-64, button sharp again f69-72. Camera height: eye level at the desk, then low angle looking up at the ceiling hole (f40-50).

**2. Characters**: A (ejected employee) first f1 — design sheet below. "Hand" (anonymous stick arm with dark round mitten and yellow cuff, from frame right, f1-40): arm = straight dark rod ~26 px @f14, mitten ~ dark round ball 190 px diameter @f14 (close-up), cuff #f5c02a-ish yellow ring. Not a full character.

**3. Actions**
| char | class | start | end | antic | travel | over | settle | type | parts / notes |
|---|---|---|---|---|---|---|---|---|---|
| Hand | strike/hit | 13 | 37 | 16 (f13-28 slow lift above the button) | 8 (f29-36 down) | 0 | 1 (f37-38 press, button depressed) | tween (rigid rod + mitten slide/rotate) | contact f37 = word "fired" (VO 1.20 s = f37.0); 2-frame impact burst f37-38 |
| A | jump (ejected in chair) | 38 | 42 | 0 | 4 (f38 blurred up → f42 at ceiling) | 0 | 0 | snap/tween with camera | arms snap up overhead f39 (both elbows ~100-120° "hands up" pose), legs dangling; chair ejector |
| A | other: stuck in ceiling, vibrating | 42 | 45 | 0 | 0 | 0 | 0 | redraw (small jitter + 2D motion lines both sides of head, f42-46) | body rigid |
| A | fall | 46 | 51 | 0 | 5 | 0 | 0 | tween | arms stay up; speed lines above head f48-50; ceiling tile left hanging open |
| A | react (body) landing | 51 | 53 | 0 | 1 (f51 arms swing down) | 0 | 2 (f52-53 hands to armrests) | snap | landing f51 = word "Japan," (1.64 s = f50.2), dust-cloud puffs at chair base f40-56 |
| A | hold | 53 | 64 | — | — | — | — | none | body still 12 f; face constant (grimace + sweat drop) |
Fall samples (head top y, template track, camera tilt NOT removed): (45,430) (46,482) (47,516 low-confidence) (48,652) (49,772) (50,824) (51,1022). Quadratic fit R² = 0.985, g ≈ 8.8 screen heights/s² (linear R² 0.958) → accelerating fall [uncertain: camera still tilting ~1-4 %W/f in f41-48].
No squash/stretch, no smear on A. Motion lines are separate 2D FX strokes.

**4. Face log (A)**: f1-29 neutral ring eyes, small mouth (blurred). f30 eyebrows up/worried; f36 frown (inverted arc) — swap on "fired"; f39-50 worried wavy "~" mouth + ring eyes (held through flight); f51 swap to gritted-teeth grid mouth + sweat drop (landing); held to f72 (f65-72 blurred, mouth reads as small grid). No blinks. No lip-sync (narrator not lip-synced).

**5. Assets**
| object | class | start | end | easing | overshoot | bounces | notes |
|---|---|---|---|---|---|---|---|
| FIRE button dome | scale pop / press | 37 | 38 | snap | no | 0 | dome pressed by mitten; red glow bloom on dome throughout |
| impact burst | particle burst (flat 2D black radial strokes, 8-10 lines) | 37 | 38 | snap | no | 0 | 2 frames only |
| chair (with A) | drive/ride → fall | 38 | 51 | see A | no | 0 | dust puffs: float/bob cloud cards at the base f40-56 |
| ceiling tile | rigid rotate (hinged open, stays open) | 41 | 72 | snap | no | 0 | tile hangs open f42+ |
| motion lines | 2D speed lines | 40 | 50 | — | — | — | vertical white/grey streaks under the chair (f40) and above the head (f48-50) |

**6. Graphic style**: true 3D room (desk, drawers, ceiling grid, shoji window with Tokyo Tower outside card) + flat 2D character. Wall #1a4081 / #193c80 (navy blue), ceiling lavender-blue (camera-lit), desk orange #c96c31-ish, green blotter mat #134046, button red with bloom, shoji #f7c298 warm backlight. Palette: #1f4293, #f7c298, #134046, #e03a2a-ish (button), #2a1520 (mitten). Lighting: warm sunset key from the window behind A, cool blue fill — complementary blue vs orange. Bloom on the button dome. DOF heavy (button close-up). Haze: none. Depth layers: FG button/desk, MG A + chair, BG window/wall (3). In-world lettering: "FIRE / EMPLOYEE" plate (heavy red display caps on yellow), "忍" scroll, maneki-neko on shelf. FX: flat 2D (impact strokes, speed lines, dust puffs). Vignette: slight darkening at frame corners [uncertain]. Set-edge lines: desk drawers and window frames carry dark lines; button has a dark toon outline ~6-10 px.

**7. Captions**: see the caption table at the end (f1-f77 events: It's, impossible, to get, fired, in, Japan,, but, companies).

**8. Sound-picture events [picture only]**: f1 crash-push start (whoosh); f37 button slam (impact/click + alarm); f38-40 ejection launch (whoosh up); f42 chair hits ceiling (thud) + rattle f42-46; f46-50 fall (whistle); f51 landing (thud + dust); f62-72 whoosh down to the button.

**9. Visual-change log S1**: camera starts/changes f1, f15, f29, f41, f51, f62 (6); character pose: f13 (hand lift), f29, f37, f39, f42, f46, f51, f52, f53 (9); face swaps f30, f36, f39, f51 (4); FX/prop events f37 burst, f40 dust, f42 tile, f48 lines (4); text: 8 caption swaps. Longest run with nothing but caption changing: f53-f61 (9 f; camera drift only 0.2-0.55 %W/f, i.e. even here the camera moves).

---

## S2 f78-136 (1.97 s)

**0.** f78-136, 59 f. In: J1 (f73-77). Out: match dissolve f137-144 (8 f): boss B's head (x 25 % W, y 32 % H) dissolves into B's head in the office (x 22 % W, y 18 % H at f145) — position-near match; caption "Imagine" spans the join.
**1. Camera**: f80-98 tilt-up + pull-out from the button to B (scale 0.62, ty +63 %W; ease-out-ish: 0.44 → 4.9 (f89) → 0.04; peak at f85, p≈0.3) with rack focus button → B at f85-88 (button goes soft, B sharp). f99-116 push-in (scale 1.22, pan -4.3 %W; ease-in-out 0.10 → 0.86 → 0.26). f117-136 continuing slow push (scale 1.19, near-linear 0.57 %W/f) into the dissolve. Holds: 2 of 58 pairs. Object-follow: the tilt follows from the button up to B's face; B held left-of-centre (head centre x ~35 % W) with the STORAGE key at right third. Lens: normal; DOF: button FG blurred ~10 px @540 from f88. Parallax: n/a.
**2.** B (boss) first visible f75 (through the dissolve), measured f110 — sheet below.
**3. Actions**: B hold (arms crossed over belly) f78-95 (18 f; face swaps continue). B lift/show key (class: lift) start f96, end f101: anticipation 0, travel 4 (f96-99, key ring rises from chest to shoulder height; arm extends up-right), overshoot 1 (f100 hand highest), settle 1 (f101), motion_type tween of a jointed 2-segment arm (elbow ~150° at the extreme f101, upper arm out to the right). B hold f101-136 (36 f) — body still; only the sparkle FX and camera move.
**4. Face (B)**: f84 eyes closed flat "– –" mouth flat (stern); f85 stern closed eyes "==" angled brows; f89 relaxed closed-eye "^ ^" slight smile; f91-99 smug closed-eye smile; f100 sly open grin (one frame) ; f101 big gritted-teeth grin with ^^ eyes — held to the end of the shot (36 f+). Swaps: f85, f89, f91, f100, f101 (5 in 17 f). No blinks.
**5. Assets**: key + STORAGE fob (rigid, carried by hand f96-101; fob swings? no — rigid), sparkle glint: scale pop, 4-point white star on the key, f113 appear, f115-116 max (~70 px @540 across), f118 gone (6 f, on ones, no overshoot). Button FIRE plate is blank in S2 (FIRE text gone after J1 — the "boss" version of the button).
**6. Style**: warm interior: wood-slat wall #843a1f / #7e4531, red leather chair #995057, cream scroll "誠" (sincerity) with black brush kanji, bonsai left, red cabinet; desk orange. Palette #843a1f, #432429, #f7d1c6 (head), #2e3b67 (suit), #fe6e6e (tie). Lighting warm key from upper left, soft shadows, rim highlight on the suit. Depth: FG blurred button, MG B + chair, BG wall/scroll (3). In-world text: 誠 scroll, "STORAGE" fob. FX: flat 2D sparkle. Set lines: chair and cabinet edges have dark lines.
**8. Sound-picture**: f80 whoosh tilt; f96-100 key jingle; f113-117 sparkle "ting".
**9. Visual changes**: camera f80, f99, f117 (3); pose f96, f101 (2); face f85, f89, f91, f100, f101 (5); FX f113 (1); text 4 swaps. Longest run with only camera/caption: f118-f136 (19 f).

---

## S3 f145-234 (3.00 s)

**0.** f145-234, 90 f. In: J2 (8 f). Out: dissolve f235-241 (7 f) — the open door/room dissolves into the near desk close-up; a seated person (D) ghosts in at the left f235-239 (incoming shot's first frames hold him at the left edge, he pans out of frame by f240). Partial bridge: the far desk (x 60 % W, y 55 % H f234) → the near desk (x 50-60 % W, f242).
**1. Camera**: one continuous tracking truck-right following B and C (camera never still: 0 of 89 pairs below 0.05).
| start | end | type | size | ease | notes |
|---|---|---|---|---|---|
| 144 | 184 | truck right + dolly back (compound) | tx +53 %W, scale 0.51 | linear (1.5-2.2 %W/f, CV low, fit err .034) | B and C held at x 25-45 % W, y 12-30 % H |
| 185 | 221 | truck right + push-in (compound) | tx +64 %W, scale 2.28 | linear with a bump f195-201 (3.5 %W/f) | follows C as he is shoved; ends close on the door |
| 222 | 224 | (door panel sweeps across lens; tracker artefact) | — | — | not a camera move [uncertain] |
| 225 | 234 | slow push through doorway | scale 1.09 | linear 0.4-0.5 %W/f | pushes toward the room desk |
Tracking: subjects held in the left-centre third (B head x ~20-25 % W f146-178, template-tracked x 79→103 @540 while the set slides ~1.4-1.9 %W/f), lag: none visible (characters stay locked, set slides). Parallax: ≥ 3 layers by eye (FG cubicle panels/desk/mug "KEN" sweep fastest, MG characters, BG shelves/bulletin board/window slowest); ratio not measurable by my flow attempt [uncertain]. Lens: wide (strong perspective on cubicles, ~20-24 mm feel), camera height chest level, slightly high. DOF: none (all sharp). Haze: bright white overexposed ceiling/walls, soft bloom at the windows.
**2.** C (employee "you") first f141 (through dissolve), measured f150; B same as S2 (full body visible first time here).
**3. Actions**
| char | class | start | end | phases (a/t/o/s) | type | notes |
|---|---|---|---|---|---|---|
| B | walk | 145 | 205 | 0/60/0/0 | cycle (legs redrawn every frame, curved noodle legs) | head bob: y@540 dips 312 (f153) → 327 (f156) → 318 (f163) → 331 (f165) → 322 (f173) → 328 (f175): contact (low) every ~9.5 f (f156, f165, f175) → cadence ≈ 9.5 f/step; rise is a slow 7-f tween, drop is a 2-f snap; bob ≈ 13-15 px @540 = 26-30 px = ~10 % H (H≈280) [uncertain]; body translates with the camera (screen-locked) while legs cycle; feet slide relative to floor [uncertain] |
| C | walk | 145 | 178 | 0/33/0/0 | cycle | same leg language; C's arm on B's shoulder (B's arm round C) |
| C | stumble (pulled/shoved) | 179 | 197 | 0/12/2/4 | redraw | C torso tilts ~30-35° toward frame right (f185-194), head jerks (template x +170 px @540 in f179-194), one leg kicked, motion-blur ghost legs + 2D dust puffs at feet f191-196; recovers upright f197 |
| C | walk | 197 | 212 | — | cycle | walks out of frame right f210-216 |
| B | reach/grab (door handle) | 206 | 211 | 0/3/0/2 | tween (jointed arm: upper+forearm, elbow ~140°) | hand to lever handle f208 |
| B | push (door) | 217 | 222 | 2 (f217-218 arm draws back)/4/0/0 | tween | arm extends ~180° f221-222; door swings f221-230 |
Holds: none ≥ 6 f for B or C in this shot (always walking / reacting).
**4. Face log**: B: f145-215 teeth grin ^^ (unchanged — B's face is held for 70 f while body walks); f212 grin smaller; f215-216 grin with closed eyes. C: f141-170 confident smirk (half-lid, small smile); f171 sweat drop appears; f173 smile + sweat; f176-177 nervous wide grin; f178 shock (ring eyes, wavy mouth); f179-196 shock held (ring eyes, wavy mouth); f197 sideways squint/wince; f199-202 ring-eye wavy mouth; f203 eyes "– –" flat; f204 "– –" + toothy fake grin; f205-210 ring eyes + gritted teeth + sweat drop (fear). Swaps C: f171, f173, f176, f178, f197, f199, f203, f204, f205 (9 in 35 f, ≈ 7.7 f per face). No lip-sync. No blinks seen.
**5. Assets**: door (rigid rotate on hinge) f221-230, ~90° in 10 f, ease-out (big swing f222-224, slow f225-230), no overshoot, no blur; mug "KEN" and name plate (static set props sliding with camera); ceiling lamp (static); motion-blur ghosting on C's legs f186-195 (smear: yes, the only smear in range).
**6. Style**: bright day office, true 3D set (cubicles, shelves of colourful binders, water cooler, bulletin board "TEAM PARTY", "SAFETY FIRST", maneki-neko, ELECTRICAL PANEL sign, monitors labelled "READY"). Palette: white #f8f8f6 / #e7e7e9, carpet blue #2056dd / #2f44a1 (check tiles), cubicle grey-blue #b6b5bb, orange cabinet #e06040-ish, mint wall stripe. Set-edge lines: **heavy dark navy outlines on cubicle panels and desks, 12-16 px at 1080 (#25317b, #38385a, f150 row 1700)** and 29 px on near desk edges — thick comic outlines on the props of this set. Lighting: flat high-key, soft contact shadows under feet, no strong key. In-world lettering: CAREER DEVELOPMENT ROOM sign (sans caps, red ROOM, Japanese subtitle) taped over a stencilled "S…E" = "STORAGE" (joke detail matching the boss's key).
**8. Sound-picture**: f145-205 footsteps (cadence ~9.5 f); f179 shove (thud/whoosh) + scuffle f185-196; f208 handle; f221 door creak/swing.
**9. Visual changes**: camera f144, f185, f195 (3); pose f179, f185, f197, f206, f217, f221 (+walk cycle continuous) (6); face C 9 + B 2 = 11; prop f221 door (1); text 10 swaps. Longest run with only caption/camera: none ≥ 6 f (legs cycle continuously).

---

## S4 f242-281 (1.33 s)

**0.** f242-281, 40 f. In: J3. Out: match dissolve f282-287 (6 f): blue TO DO tray (x 60 % W, y 30 % H) → red wall clock (x 60 % W, y 32 % H) — same screen spot, rectangle→circle.
**1. Camera**: f238-281 one ease-out move: push-in scale 2.04 + pan left 47 %W (tx) (speed 3.1 → 1.0 → 0.35 %W/f; fit ease-out err .035). Push holds the tray at upper centre-right. High angle (~45° down on the desk). Parallax n/a (push). Hold frames 0. DOF none; slight softness on the far wall.
**2.** No characters (D only ghosts in during J3).
**3.** n/a.  **4.** n/a.
**5. Assets**: none moving (cobweb in tray static).
**6. Style**: green painted brick wall #84bc8b / #7cbb82 with yellow sun patch #ded343, blue floor tiles #87a0c8, grey desk #cfcbbf with yellow tape outline of a missing monitor/keyboard (joke: "no computer"), "WELCOME TO YOUR NEW ROLE!" desk card, "TO DO" tray with cobweb, printer on stand with "OUT OF ORDER" label, cactus. Set-edge lines thick: desk edge dark #0e0a19 12-14 px at 1080 (f260 column 300). Painted surface detail: brick joints + stipple marks on the floor tiles.
**8.** f242 push whoosh (soft).
**9.** camera 1, text 2 swaps. Longest run with only camera/caption: whole shot (40 f) — no character or prop changes; the camera push carries it.

---

## S5 f288-363 (in range; continues)

**0.** f288-, 76 f in range. In: J4.
**1. Camera**: f286-289 small push (1.04); f290-339 tilt-down + pull-out (scale 0.25, ty -126 %W; ease-in-out, speed 0.33 → 4.7 (f306-310) → 0.86; fit err .042) — from the clock CU down to D (head enters frame bottom f303); f340-363 slow pull-out/drift (scale 0.84, tx -8 %W; linear ~0.45 %W/f). Holds 0. Follows: reveal move, ends with clock at top-centre and D centred (head x 45 % W, y 18 % H f363). High angle.
**2.** D (guy with feet up) first f303 (hair top), measured f320.
**3. Actions**: D lift (phone to face) start f330, end f342: 0/10/1/1, tween (rigid forearms, phone slides up from lap to chin). D hold f342-363 (22 f; face changes at f350). D sitting with feet crossed on desk throughout (legs revealed by the pull-out f322+). E (blue coworker) enters only at f366 (outside range).
**4. Face (D)**: f303-348 smug half-lid smirk (eyes forward f313-344, eyes down to phone f346+); f350-352 eyes closed, content smile (relish; 2-3 f) — swap; f354-363 smirk eyes down. No lip-sync.
**5. Assets**: wall clock (second hand red; position stays near the 22-26 s mark f286-330 — tick timing [uncertain]); phone (carried). HAWAII-labelled orange suitcase/box (static, joke detail).
**6. Style**: same green room; palette #72ab82, #ded343, #576592, #e2b68f (D skin), #249881 (shirt). Diagonal yellow light shaft across the wall (painted sun-patch from a window) — warm key; contact shadow under desk. Clock: 3D cylinder with red rim #e04050-ish, dark outline ~10 px, print numerals. In-world text: clock numerals, "HAWAII".
**8.** f290 whoosh (pull-out); clock tick throughout.
**9.** camera 3; pose 1 (f330); face 2 (f350, f354); text 9 swaps. Longest only-caption/camera run: f342-349 (8 f).

---

## Remaining VOCABULARY groups (one line per shot)
- T (captions): S1 heavy rounded sans, white fill, black outline, drop shadow, sentence case, single line, centred, tracking 0 (default), no warp/glow/bevel; in-world FIRE/EMPLOYEE in red heavy display caps on yellow plate. S2 same captions; in-world 誠 brush kanji, STORAGE white caps on red fob. S3 same; in-world signs in sans caps (CAREER DEVELOPMENT ROOM, READY, TEAM PARTY, SAFETY FIRST, KEN). S4 same; WELCOME TO YOUR NEW ROLE!, TO DO (italic caps), OUT OF ORDER. S5 same; clock numerals, HAWAII.
- LM: all shots hard swap on one frame, no entrance/exit animation, sync median -1 f (table), 1-2 words per caption, reading time = VO.
- C: S1 blue-violet vs warm peach/orange complementary, red accent; S2 analogous warm browns/reds + navy; S3 high-key white + saturated royal blue + orange accents; S4/S5 mint green + yellow sun patch + slate blue. Palette shifts across every join.
- S: round heads, bean torsos, noodle limbs; character outline 7-11 px no taper; props 12-16 px dark navy outlines; set textures: wood slats (S2), brick + stipple tiles (S4-S5), checked carpet (S3).
- CL: S1 centred button, A centred; S2 B left third, key right third; S3 subjects left-centre with look-room right (direction of travel); S4 tray top-right third; S5 vertical stack clock → face → feet → desk on centre axis.
- DL: S1 warm backlight + cool fill, bloom on button, strong DOF; S2 warm key upper-left, rim on suit, DOF on FG button; S3 flat high key, contact shadows, window bloom; S4/S5 painted sun shaft, soft contact shadows, no DOF; no film grain anywhere.
- CM: S1 crash push / tilt / rack focus / object-follow; S2 tilt-up reveal + push; S3 tracking truck; S4 ease-out push + pan; S5 tilt-down pull-out reveal. No handheld, no roll.
- MD: dissolves 5-8 f; poses tween 4-8 f; snaps 1-2 f on landing; 2-frame impact FX; sparkle scale pop 6 f; one smear (S3).
- CH: head:body ≈ 1:2.4 (B standing); face swaps 3-10 f in reactions; no blinks seen in range (one eyes-closed swap D f350-352); no lip-sync.
- IA: 3D modelled sets with toon outlines + flat 2D characters + flat 2D FX; joke props (taped-over STORAGE sign, missing-computer tape outline, cobweb, HAWAII box).
- AV: picture hits on words f37 "fired", f51 "Japan,"; joins on phrase onsets (f73 "companies", f137 "Imagine", f235 "no computer", f282 "just a"→"ticking").
- EXTRA: rack focus used as a transition device inside takes; body gloss bands on flat characters.

## Character design sheets

**A — ejected employee** (first f1; measure f57, full res, crop x 0-1080 y 950-1920; row scans y 1235/1260/1280/1560, column x 450/550/560)
- Head: round/oval, fill width H ≈ 355 px (row 1260 fill 368-705 = 338 px visible, right edge covered by hair; outer 361-733) = 33 % W. Height hair-top 1051 → chin 1394 = 343 px → aspect ≈ 0.97 (incl. hair) [±0.05]. Fill #fedaca / #f1ccb9 (peach, warm-lit by the window).
- Outline: #1c0000 / #180000, 7 px left edge (row 1260/1280) = 2.0 % H; right side reads 28-30 px because the black hair hangs down that side.
- Hair: black bowl cap #3a323f with grey highlight strokes, down to the eyes, hangs over the right side of the face.
- Eyes: ring eyes ("O" with central black pupil dot), each ~85 px wide = 24 % H, centre spacing ~97 px = 27 % H, at ~45 % of head height above the chin; dark ring ~11 px. Brows: short dark strokes (worried angle f30+). Nose: none. Mouth: grid "gritted teeth" (white with 3 dark bars, ~90 px wide), wavy line, small o. Ears: none. Neck: none.
- Torso: tall rounded bean, light blue #a8c0e4 / #bbcce8 with a glossy white highlight band (#eee9fd) and a darker cel band on the right (#2e1a33 at x 659-714); height 1412→1838 = 426 px = 1.20 H; width 403-686 = ~283 px = 0.80 H; outline 8 px.
- Arms: curved noodle, one dark line 25 px (= 7 % H), hands = small dark round mittens (~45 px = 13 % H, f53); elbow bends at the armrests (~100° on the armrests, f53).
- Legs: dark stick/noodle legs (seen f49 in flight), ~1.0 H [uncertain, seated], feet small dark nubs.
- Total height [uncertain, always seated]. Clothing: one flat colour block (light blue), no folds, glossy. Shading: cel band + gloss highlight on the body; head flat. Sits in set: flat card facing camera, takes scene tint (blue cast in f40-48 dark room vs peach face at f57), DOF-blurred when out of focus, dust FX at base. Costume cue: none besides glasses-like ring eyes.

**B — boss** (first f75; measure f110, crop x 0-1080 y 300-1500; row 850, 1000, 1250; column 400)
- Head: round, H ≈ 470 px (row 850 fill 214-677 = 464 px) = 44 % W (MS/CU); height hair-top 569 → chin 1037 = 468 → aspect ≈ 1.0. Fill #f7d1c6 (cream). Outline #0a0000 11 px (right edge) = 2.3 % H; left edge 36 px dark = outline + grey hair side.
- Hair: grey side-part cap #baaaad with lighter strokes, outlined.
- Eyes: closed arcs "^ ^" / flat lines; ~70 px wide arcs, spacing ~150 px = 32 % H. Mouth: big grid grin (white with dark grid, ~150 px wide), smug arc. No nose, ears, neck.
- Torso: navy suit #2e3b67 / #0b122e, white shirt V, red tie #fe6e6e with darker stripes #b33c38; height 1038 → ~1447 = 0.87 H; width (row 1250, 259-699+) ≈ 0.92-0.95 H (seated). At f150 (standing, H ≈ 280): torso ~310 px = 1.1 H, legs ~360 px = 1.3 H, total height ~960 px = 3.4 H [±0.2, read on the 540 preview].
- Arms: jointed noodle line ~25 px at f110 (= 5 % H); hands dark round mittens ~60 px = 12.5 % H. Legs: thin dark lines, 13-17 px at f150 (5-6 % H), long, curved noodle in walk; feet tiny dark tips (≤ 0.1 H).
- Clothing: flat blocks + suit lapels + tie stripes + glossy rim highlight on the suit. Shading: rim light + gloss band. Contact shadow under feet (f150). Costume cue: suit + red tie + grey hair.

**C — employee "you"** (first f141; measure f150; row 800, 1100; column 600) — H ≈ 315 px (fill ~436-748; right outline 749-768) = 29 % W; height 625 → 926 = 301 → aspect ≈ 0.96. Head fill #fffefa (white), outline ~13-20 px [hair-contaminated, uncertain]. Hair: black side-swoop cap with grey strokes. Eyes: small dark ovals (half-lid smirk), brows short. Torso light blue #5f85b4 / #aab8e7 jacket with lanyard + ID card, blue tie; torso ≈ 0.9 H, width ≈ 0.7 H; legs long thin noodle lines (~1.3 H, f204), feet tiny. Shading: gloss highlight band on body (#fffbff). Different from A (white head vs peach, dot eyes vs ring eyes, lanyard) though both are "employees".

**D — guy with feet up** (first f303; measure f320; row 1120, 1500; column 560) — H ≈ 380 px (fill 408-781 = 374 px; outer 380-790) = 35 % W; height 856 → 1263 = 407 → aspect ≈ 1.07 incl. hair. Skin #e2b68f / #dfc296 (warm yellow-peach). Outline #250700 9 px right = 2.4 % H (left 28 px incl. hair). Hair: brown cap #653d23 with darker stripe strokes. Eyes: dark ovals ~40 x 56 px (height ≈ 15 % H), spacing ~114 px = 30 % H, half-lid lines over them (smug). Small smile. Torso teal #249881 / #2ba49d with gloss highlight (#fdfeff), height ≈ 1.0 H, width ≈ 0.83 H. Arms dark noodle line 27 px = 7 % H; legs thin dark lines with brown shoes (shoe ~0.25 H, larger than other characters' feet).

## Caption events (all in range)
Hard swaps only (no pop, no scale, no fade), white heavy rounded sans with black outline, single line, centred, baseline ~71.7 % H. Offset = caption on frame − word frame (word frame = VO time × 30 + 1).
| on | off | text | dwell f | VO word t (s) | word f | offset f |
|---|---|---|---|---|---|---|
| 1 | 6 | It's | 6 | 0.00 | 1 | 0 |
| 7 | 27 | impossible | 21 | 0.20 | 7 | 0 |
| 28 | 35 | to get | 8 | 0.92 | 28.6 | -1 |
| 36 | 45 | fired | 10 | 1.20 | 37 | -1 |
| 46 | 48 | in | 3 | 1.52 | 46.6 | -1 |
| 49 | 64 | Japan, | 16 | 1.64 | 50.2 | -1 |
| 65 | 69 | but | 5 | 2.20 | 67 | -2 |
| 70 | 83 | companies | 14 | 2.36 | 71.8 | -2 |
| 84 | 90 | found | 7 | 2.80 | 85 | -1 |
| 91 | 103 | something | 13 | 3.04 | 92.2 | -1 |
| 104 | 115 | way | 12 | 3.60 | 109 | -5 |
| 116 | 129 | worse. | 14 | 3.84 | 116.2 | 0 |
| 130 | 144 | Imagine | 15 | 4.40 | 133 | -3 |
| 145 | 147 | your | 3 | 4.80 | 145 | 0 |
| 148 | 158 | boss | 11 | 4.96 | 149.8 | -2 |
| 159 | 167 | walks | 9 | 5.32 | 160.6 | -2 |
| 168 | 170 | you | 3 | 5.56 | 167.8 | 0 |
| 171 | 178 | past | 8 | 5.68 | 171.4 | 0 |
| 179 | 181 | your | 3 | 5.96 | 179.8 | -1 |
| 182 | 192 | desk | 11 | 6.04 | 182.2 | 0 |
| 193 | 199 | to a | 7 | 6.44 | 194.2 | -1 |
| 200 | 213 | tiny | 14 | 6.64 | 200.2 | 0 |
| 214 | 222 | room | 9 | 7.12 | 214.6 | 0 |
| 223 | 227 | with | 5 | 7.40 | 223 | 0 |
| 228 | 251 | no computer | 24 | 7.60 | 229 | -1 |
| 252 | 263 | and no | 12 | 8.40 | 253 | -1 |
| 264 | 276 | work, | 13 | 8.80 | 265 | -1 |
| 277 | 285 | just a | 9 | 9.24 | 278.2 | -1 |
| 286 | 296 | ticking | 11 | 9.48 | 285.4 | +1 |
| 297 | 307 | clock | 11 | 9.88 | 297.4 | 0 |
| 308 | 311 | and | 4 | 10.28 | 309.4 | -1 |
| 312 | 321 | a guy | 10 | 10.40 | 313 | -1 |
| 322 | 325 | with | 4 | 10.72 | 322.6 | 0 |
| 326 | 329 | his | 4 | 10.84 | 326.2 | 0 |
| 330 | 342 | feet up | 13 | 11.00 | 331 | -1 |
| 343 | 357 | scrolling | 15 | 11.48 | 345.4 | -2 |
| 358 | 360 | on | 3 | 11.92 | 358.6 | 0 |
| 361 | (373, beyond range) | his phone | 13 | 12.00 | 361 | 0 |
38 events in 363 f (3.1 captions/s); dwell median 10 f, range 3-24; offsets -5 … +1, median -1; no gaps; captions span all 4 joins at full opacity; captions overlap faces at f49-64 (caption over A's mouth/chin), f312-321 ("a guy" across D's face) and f130-144 (over B's tie).

## Counts summary (f1-363)
Shots 5 (4 complete, S5 open-ended); joins 4 (all dissolves, 3 position-matched); camera moves 16 sub-moves (S1 6, S2 3, S3 3 [+door artefact], S4 1, S5 3); camera hold share 6/363 frame pairs ≈ 2 %; characters 4 (A, B, C, D) + an anonymous hand; actions 13 rows; holds 5; face swaps 23; assets 12; caption events 38; sound-picture events 18. Visual changes: camera 16, pose ~18, face 22, prop/FX 8, text 38. Shot lengths 2.40 / 1.97 / 3.00 / 1.33 s (mean 2.18 s, complete shots).

## NEW vs master guide
1. **Open on a 4x crash push in 13 f** (f1-14, scale 4.0 by eye / 4.3 camA, ease-out from 11.6 %W/f) — v1.0 a8 has a 9-f crash push on a punch word; here it is frame 1 of the video and much larger.
2. **Rack focus as a working tool inside one take, three times in 72 f** (f1-36 button sharp, f39-64 A sharp, f69-72 button sharp) plus f85-88 in S2 — guide e mentions rack focus once (#10).
3. **Thick dark prop/set outlines: 12-16 px (up to 29 px on near desk edges) in #0e0a19 / #25317b navy** on cubicles, desks, printer stand, clock (f150, f260) — contradicts m.1 ("median 2 px, never black, none on clean surfaces") for this video's office sets. This video's set style is a comic-book cel-shaded office, not the painted masonry look.
4. **Gloss/cel shading on character bodies**: white gloss highlight band and a dark cel band on torsos (A f57 x 411-714; C f150; D f320) — guide c says flat colour blocks.
5. **Head outlines 7-11 px at H 355-470 = 2.0-2.4 % H**, within m.6's 2-3.5 % (agrees).
6. **Walk cycle measured**: B cadence ≈ 9.5 f/step with a 7-f tween rise and 2-f snap drop of the head, bob ≈ 10 % H; legs redrawn every frame (curved noodle) — the guide has no walk numbers.
7. **Gravity gag with fitted fall**: g ≈ 8.8 screen heights/s², R² 0.985 (camera not subtracted) [uncertain].
8. **Only smear in range is motion-ghost legs on a shoved character** (f186-195) — guide c says "no squash/stretch/smear on characters"; here one smear appears on a slapstick shove.
9. **Dissolve lengths 5-8 f (5, 8, 7, 6)** — inside guide a4 (4-14 f); 3 of 4 position-matched (button→button, head→head, tray→clock).
10. **Picture hit on the word**: button slam f37 = "fired" word frame 37.0 (0 f); landing f51 vs "Japan," 50.2 (+1 f) — agrees with a8/l.8.
11. **Captions over faces** in 3 events (f49-64, f130-144, f312-321) — the guide's "lower band kept clear of faces" is broken here, like #22 (m.5).
12. Camera hold share ≈ 2 % in the first 12 s (no still run > 1 f) — stronger than a7 (no hold > 1.5 s).
13. Joke in-world details tied to the story: "CAREER DEVELOPMENT ROOM" sign taped over "STORAGE" + boss's STORAGE key; tape outline of a missing computer; cobweb in TO DO; OUT OF ORDER printer; HAWAII box — agrees with guide a16 and adds the "relabel" gag.

## CLONE SPEC (most codable parameters from this range)
1. opening_crash_push = scale 4.0x over 13 f, ease-out, first-frame speed ≈ 11.6 %W/f (f1-14, camA + box width 214→860 px).
2. camera_hold_share = 0.02 (6 still frame pairs of 363; camA < 0.05 %W/f).
3. dissolve_len_f = 5, 8, 7, 6 (blend weights; f73, f137, f235, f282); 3 of 4 position-matched (±5 % W).
4. rack_focus_switch_f = 3-4 f (f36→f39, f85→f88), FG blur ~8-12 px @540 when out of focus.
5. tracking_truck_speed = 1.4-2.2 %W/f linear for 77 f with subjects locked at x 20-45 % W (f144-221).
6. head_outline_px = 7-11 px = 2.0-2.4 % H (A f57, B f110, D f320).
7. head_aspect = 0.96-1.07 (A, B, C, D incl. hair).
8. torso_h_H = 0.87-1.20 (seated), torso_w_H = 0.70-0.95; body gloss highlight band + cel shadow band.
9. arm_thickness = 25-27 px = 5-7 % H; hand mitten = 12-13 % H; legs 13-17 px noodle lines, ~1.3 H; total height ≈ 3.4 H (B f150).
10. walk_cadence_f = 9.5 f/step (B), head bob ≈ 10 % H, rise 7 f tween / drop 2 f snap [uncertain].
11. face_swap_interval = 3-10 f in reactions (C: 9 swaps in 35 f), long face holds while body moves (B grin held 70 f, f145-215).
12. hit_on_word_offset = 0 to +1 f (f37 "fired", f51 "Japan,").
13. caption_offset_f = median -1 (range -5…+1), dwell median 10 f (3-24), 3.1 captions/s, hard swap.
14. prop_outline_px = 12-16 px dark navy (#0e0a19 / #25317b) on near furniture in comic-office sets.
15. impact_fx = 2-frame flat black radial burst (f37-38), dust puffs at landing, 2D speed lines; sparkle glint 6 f scale pop (f113-118).
16. fall_g = 8.8 screen heights/s² (R² 0.985) [uncertain].

## Open [uncertain] items
- Scale of the f29-40 and f62-72 crash moves (tracker inliers 3-29).
- Parallax ratio in S3 (flow method failed on low-texture bands); depth layers counted by eye (3).
- Walk cadence/bob from a single head track; poses per step not countable (legs redrawn each frame, partly occluded by cubicles).
- Fall g not corrected for camera tilt.
- Leg length / total height of A, C, D (seated or occluded); C outline width (hair).
- Whether the clock's second hand ticks inside the range.
- Character labels: A and C may be intended as the same "you" (story) but are drawn differently.
