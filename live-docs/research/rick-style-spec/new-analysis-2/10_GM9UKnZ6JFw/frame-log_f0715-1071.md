# Frame log — 10_GM9UKnZ6JFw "What the Grave Bell Really Meant" (13,909,050 views) — frames 715-1071

- Video: 1080x1920, 30 fps, 1785 f. Range f715-1071 (t 23.80-35.67 s), 357 frames.
- **All 357 frames viewed** (every frame on the every-frame sheets; fast-motion stretches and dissolve ends re-checked on full-res single frames).
- Sheets opened, in order: sheet_f0673-0696 (context before), f0697-0720, f0721-0744, f0745-0768, f0769-0792, f0793-0816, f0817-0840, f0841-0864, f0865-0888, f0889-0912, f0913-0936, f0937-0960, f0961-0984, f0985-1008, f1009-1032, f1033-1056, f1057-1080, f1081-1104 (context after). 18 sheets.
- Single frames / strips opened (full-res 1080 frames, cropped with PIL/cv2, scratch /root/work/zoom/10_f0715_*): f706-723 dissolve strip + endpoint crops f708-710/f719-721; f808-829 strip + f810-813/f826-829 crops; f862-885 strip + f868-871/f881-884 crops; f1026-1037 and f1029-1040 fast-pan strips; full frames f760 (doctor, two BG men), f990 (wife CU), f890 (wife wide); doctor face tracked with cv2 template match, every frame f719-816 tiled (mouth/eye log); doctor body strip every frame f766-803.
- Tools: camA.csv (automatic background track, definitions §5 / amendment v3.1 rules applied by my own script: speed >= 0.05 %W/f, gap bridging <= 2, runs >= 4, cosine/power templates for ease); metrics.csv (diff, edge share, luma, sat, p2, p98); my own blend-weight least-squares fit for dissolves; caption band change detector (white-pixel mask XOR, 1300-1400 px band) — matched my sheet reading on all 35 changes; dark-run scans for outline/limb px; cv2 template tracking for parallax; Laplacian variance / Canny on 100x100 patches (defs §11 grid). No rea-video tiles were needed (single-frame strips used instead). The older frame-log for this video was NOT read.
- rea-video VIDEO.md / video/timeline.md exist and were read for this range (see "Comparison with rea-video").
- Sign convention for camera: tx/ty = background content displacement per frame in % of frame width. Content moving left (tx < 0) = camera pans right. Content moving down (ty > 0) = camera tilts up. scale > 1 = push-in.

## Shot table

| shot | first f (first blend in) | clean from | clean to | last f (last blend out) | frames (s) | complete in range | content |
|---|---|---|---|---|---|---|---|
| S1 | 709 (before range; range starts mid-dissolve at f715, w≈0.48) | 721 | 811 | 826 | 118 f (3.93 s); in range 715-826 = 112 f | no (starts before f715) | Porch at night, warm lantern light: doctor (glasses, striped nightshirt) sits on snow quoting "Bodies twitch. He's dead. I signed the paper myself", two onlookers behind |
| S2 | 812 | 827 | 869 | 881 | 70 f (2.33 s) | yes | Holt house exterior, blue night, fast push into the dark bay window ("his wife isn't on her porch") |
| S3 | 870 | 882 | (continues) | >1071 | in range 870-1071 = 202 f (6.73 s) | no (continues past f1071; next auto candidate f1116) | Interior: wife in rocking chair in the dark; camera visits shovel by the door, back to her CU, then whip-like pan to the wall bell + dot-dash signal chart |

Joins in range: 3 (J1 dissolve f709-720, J2 dissolve f812-826, J3 window match dissolve f870-881).

### Auto join candidates in range (/root/work/joins/10_GM9UKnZ6JFw.auto.csv)
- 712 len 4 → **join confirmed, timing rejected**: blend fit (frame = (1-w)·f706 + w·f722 by least squares, caption band masked) gives w 0.03 at f707-708 and 0.96 at f721; visible ghost of the porch window first at f709 (faint) / f710, last trace f720. Measured: first blended f709, last f720, 12 f [±1, motion during the blend inflates the ends].
- 802 len 20 → **join confirmed, start rejected**: f802-811 are clean outgoing frames (residual 0 against f810, no ghost on full-res crops). Fit w: 0.024 f811, 0.057 f812, 0.128 f814, 0.65 f821, 0.94 f827. First blended f812 (fence ghost faint), visible from f814, last f826. 15 f [±2].
- **Missed (added)**: f870-881 window→window match dissolve (fit w 0.17 f867?, first visible interior inside the window f870, exterior frame ghost gone by f882). 12 f [±1]. Guide v1.0 already cites "window→window #10 f869-881" — consistent.
- Checked and rejected as joins (not in the auto list, but looked like ones): f1030/1031 (wife head jumps, edge share 0.150→0.103) and f1036/1037 (sudden sharpening, edge 0.085→0.153, wife looks translucent at f1037). Frame diff stays flat at 17.8-19.5 through f1028-1038 (no spike), the same room continues, and the blend fit for f1037 between f1036/f1038 does not reduce residual (res 16.6 = same as neighbours). Classified as in-shot fast pan with a defocus onset (f1030-1031) and a 1-frame focus snap to the bell plane (f1037): **in-shot rack focus, not a join**.

### Comparison with rea-video (VIDEO.md / timeline.md)
rea-video: #05 23.7-27.2 s (f712-817), #06 27.2-46.4 s (f817-1393). Agree with #05 start (f712 sits inside my J1 f709-720) and with the #05/#06 boundary (f817 = middle of my J2 f812-826). **Disagree**: rea-video misses J3 (window match dissolve f870-881) and treats f817-1393 as one shot. Also its "live action 35-46 %" classification is wrong — this is 2D characters in rendered 3D/2.5D sets.

## S1 — porch quote (f709-826; in range f715-826)

### 0. Shot timing
- First f709 (first blend), clean f721-811, last f826 (last blend). 118 f = 3.93 s total; in range 112 f.
- In: J1 dissolve, first blended f709, last f720, 12 f; bridge none clear [uncertain] (outgoing wide street with characters small; incoming group MS). Outgoing camera still moving (camA speed 0.29→0.16 %W/f f706-712), incoming already pushing.
- Out: J2 dissolve, first blended f812, last f826, 15 f; bridge none; outgoing camera nearly still (drift 0.05 %W/f), incoming accelerating push (0.27→2.55 %W/f over f820-826).

### 1. Camera and tracking
| start_f | end_f | type | size | easing (how) | locked / moving | follows |
|---|---|---|---|---|---|---|
| 715 | 729 | push-in (tail of the move that runs through J1) | scale 1.031 | ease-out (template fit err 0.077; speed 0.19@f722 → 0.09@f724 → 0.06@f728) | whole porch scales about centre | — |
| 730 | 736 | HOLD (7 f, speed 0.020-0.046) | — | — | everything | — |
| 737 | 790 | compound push-in + pan right (+slight tilt) | scale 1.110, pan -14.3 %W (content left), tilt -1.2 %W | ease-in-out (cosine fit err 0.053; speed 0.06@f738 → 0.53@f760-761 peak → 0.06@f790) | frame keeps the doctor centre-left; BG men slide out left | doctor: head-box centre x 546→413 px (template track f743→f775) = held 50→38 %W; lag n/a (camera leads him as he lifts the paper) |
| 791 | 796 | HOLD (6 f, 0.037-0.048) | — | — | — | — |
| 797 | 811 | drift | scale 1.006, pan +0.4, tilt +0.6 %W | linear (speeds 0.06/0.05/0.05) | near-locked | — |
- Hold frames 16 (f730-736, f791-796, +3 in-between low frames per detector) / moving 96 of the 112 in-range frames; longest camera hold 7 f.
- Parallax (f745→f775, cv2 template tracks, sum of 5-f steps): FG lantern (bottom right) dx -67 px, dy +93; BG wall lamp dx -116, dy -59; BG red-coat man head dx -114 (same as wall). Doctor (MG) head centre dx -133. Speeds are not ordered by depth (FG slowest) → not a simple truck; consistent with a push-in centred above the lantern plus a slight orbit around the doctor [uncertain]. Depth layers 3 (FG lanterns on snow / MG doctor / BG porch + onlookers + house wall). Parallax ratio: n/a (no clean pan of >=8 f with monotonic layers) [uncertain].
- Lens feel: normal ~35 mm, camera at seated-character eye height (horizon above frame top, porch floor line at y≈1000/1920). DOF: shallow-ish — FG lantern bottom right soft, snow foreground soft, doctor sharp, BG men slightly soft with haze glow. Haze: warm glow veil over BG (red-coat man looks semi-transparent at f760 [uncertain]).

### 2. Characters
See design sheets (doctor, yellow-coat man, red-coat man). Red-coat moustache man is also visible in the previous shot (sheet f673-690), so not first seen here.

### 3. Action table (S1)
| character | class | start_f | end_f | antic | travel | over | settle | type | moving parts / rigid | angles | S&S | smear | secondary |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| doctor | hold | 721 | 769 | 0 | 0 | 0 | 0 | none | body still 49 f; mouth and one eye change | knee ≈147° (f760; thigh hip(410,1250)→knee(280,1420), shin→(270,1540)) [±10] | none | none | none |
| doctor | lift (paper up-right) | 770 | 781 | 0 | 10 (f771-780) | 0 | 1 | redraw (arm) + tween (paper card) | right arm redrawn: f771 bent across chest, f772-779 extended up-right; left arm snaps to waist in 1 f at f771; torso, legs, head rigid | right arm ends near-straight raised, elbow not drawn (noodle) | none | none | paper card rigid, no lag |
| doctor | reach/grab ($20 bill) | 793 | 799 | 0 | 4 (f793-796) + 1-f yank f797→798 | 0 | 1 | redraw | left arm only; right arm holding certificate rigid | n/a | none | none | bill moves with hand, no lag |
| yellow-coat man | hold | 721 | 811 | — | — | — | — | none | body + lantern still all shot; face swaps only | — | — | — | — |
| red-coat man | hold | 721 | 811 | — | — | — | — | none | body still; face swap f738 | — | — | — | — |
- HOLDS (6+ f): doctor f721-769 (49 f, mouth+eye change), f781-792 (12 f, mouth + prop redraw), f799-811 (13 f, mouth); both BG men f721-811 (91 f, faces change at f735-738).
- Locomotion: none.

### 4. Face log (S1)
- Doctor (quoted speaker): f719-720 eyes closed + small smirk; f721 deadpan closed eyes, line mouth; **f724 one-eye-open** (right eye opens with pupil, brow raised) + talking; f754 both eyes closed again ("He's dead" said serenely); f797-800 wide open grin (proud, "myself"); f801 talking neutral; f814-816 smirk again (inside J2).
- Lip-sync run doctor f724-813: mouth shapes seen: closed line, small rect, open rect with teeth line, open with tongue, wide open grin, small o. About 34 shape changes in 90 f → **2.6 f per shape** (by eye on the tracked face tiles; shapes hold 1-5 f).
- Yellow-coat man: f719 wide O-eyes (alarmed) → f735-736 eyes shut lines (blink-like squint, 2 f) → f737 half-lid side glance (deadpan) to end.
- Red-coat man: f715-737 gritted-teeth grin + sweat drop (nervous) → f738 neutral (mouth hidden by moustache) to end.
- Blinks: 1 (yellow-coat man f735-736, 2 f).
- Eye direction: yellow-coat man looks toward doctor (screen right) from f737.

### 5. Asset physics (S1)
| object | class | start_f | end_f | easing | overshoot | bounces | rot | S&S | blur | ones/twos | note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| paper card in doctor's hand | rigid translate | 771 | 781 | ease-out (big steps f771-775, small f777-781) | no | 0 | ≈0 | no | no | ones | ~280 px up-right travel |
| card → "CERTIFICATE OF DEATH / S. HOLT / A. Hale" | redraw swap | 788 | 789 | snap 2 f (f788 partially drawn text, f789 full) | no | 0 | — | — | no | — | in-world document carries the fact |
| $20 bill | appear (pop) f791, then rigid translate with hand | 791 | 799 | snap | no | 0 | — | no | no | ones | — |
| snowflakes | particle stream | all | all | linear drift | — | — | — | — | soft dots 3-8 px | ones | flat white dots, some bokeh-blurred FG flakes |
| floor lanterns (3) + hand lantern | static emitters | all | all | — | — | — | — | — | FG one soft | — | glow pools on snow, no flicker seen |

### 6. Graphic style (S1)
- Set: true 3D render of a clapboard porch (siding boards, door, windows with orange interior light, icicle trim, hanging sign, wall lamp) with toon-ish shading; characters are flat 2D cards.
- Set-edge lines: thin dark lines on siding/door/trim, 2-3 px, dark plum (#271125 class) — same family as character outline but thinner.
- Painted surface detail: low on the wall/snow — Laplacian variance on the clear defs-§11 patches at f766: 40, 29, 14, 36, 14 (median 29); Canny 0.8-4.9 %. Smooth gradient surfaces; detail comes from siding lines.
- Palette (sampled f760): siding #ee9244, door light #fab769, lantern #f9c074, snow shadow #616ddb, coat red #cf3a3b; head #e4c1c7; nightshirt #a297c4.
- Lighting: warm orange key from door/windows/lanterns (behind characters, back-left/back-right) vs blue moon/snow fill from front-left → split warm/cool on the doctor's head (warm right cheek #ecb8a6, cool left). Glow pools around floor lanterns. Bloom on door light. Cast shadows of doctor's legs on the snow (soft, blue).
- Grade (metrics f721-811 mean): luma 0.553, sat 0.421, p2 0.124, p98 0.821.
- Haze: warm veil over BG; DOF: FG lantern and snow soft, doctor sharp.
- Depth layers: FG lanterns + snow / MG doctor / BG porch + 2 onlookers.
- Props: ~8 (3 floor lanterns, hand lantern, paper/certificate, bill, wall lamp, sign, door, windows).
- In-world lettering: certificate in serif caps "CERTIFICATE OF DEATH", "S. HOLT", script signature "A. Hale", date line "Oct. 15, 1894" [small text, partly uncertain]; bill "20".
- FX: snow particles, lantern glow; no flat 2D FX. Gloss: none. Vignette: soft darker bottom corners (blue).

### 7. Captions (S1 part)
See the caption table (all shots).

### 8. Picture events for sound
f709-720 dissolve; f771 paper flick up; f788-789 certificate pop; f791 bill pop; f797-798 bill yank; constant snow/night ambience with warm porch; lantern hiss [picture only].

### 9. Visual-change log (S1, f715-826)
camera start f715 (in blend), f737, f797; camera change (peak) f760; character pose f770/771, f797/798; face swaps f719, f721, f724, f735, f737, f738, f754, f798, f801, f814; mouth changes ≈34 (lip-sync); prop/FX f788, f791; text 10 caption changes (f723…f816). Counts: camera 3 starts, pose 2, face swaps 10 (+34 mouth shapes), prop 2, text 10. Longest run where only the caption changes: none ≥ 6 f — mouth always moving from f724; f730-736 camera hold but mouth moves.

### VOCABULARY lines (S1)
- T/LM: captions as global spec (cap 53-54 px, baseline y≈1375-1376 = 71.6 % H, centred x 50.0 %, white + black outline, hard swap). In-world: serif certificate + script signature.
- C: warm-cool split (orange #ee9244/#fab769 vs snow blue #616ddb); dominant warm ~55 %, blue snow ~35 %, red coat accent.
- S: monoline plum outline 7-9 px on lit side, ~20 px on shadow side of the doctor head; set lines 2-3 px.
- CL: doctor centre-low, onlookers at thirds behind, caption on snow area; look-room right toward certificate.
- DL: back-key warm, cool front fill, contact/cast shadows on snow, glow pools, mild haze; no vignette beyond bottom darkening.
- CM: ease-in-out compound push+pan 54 f; holds 6-7 f.
- MD: pose snaps 1 f (left arm f771), prop tween 10 f, 2-f redraw swap, no S&S, no smear.
- CH: see sheets; lip-sync 2.6 f/shape.
- IA: in-world death certificate as fact carrier.
- AV: certificate appears on "paper" (word f783.4 → swap f788, +5 f); bill + grin on "myself" (f791.8 → grin f797).
## S2 — Holt house exterior, push into the window (f812-881)

### 0. Shot timing
- First f812 (blend), clean f827-869, last f881 (last blend). 70 f = 2.33 s. Complete in range.
- In: J2 dissolve f812-826, 15 f, no bridge. Out: J3 match dissolve f870-881, 12 f, bridge = window → window (the exterior bay window fills the frame centre; the interior shot's window + wife sit inside the same screen area; push continues straight through).
- Caption on the join: "his wife" spans J2 (f816-830); "She's" spans J3 start (f865-871) — captions stay full opacity over both dissolves.

### 1. Camera and tracking
| start_f | end_f | type | size | easing | locked / moving | follows |
|---|---|---|---|---|---|---|
| 812 | 881 | compound push-in + pan left + tilt (definitions run; one continuous move, no still frame) | scale 5.99 over the run (clean part f827-869: 3.91) [scale uncertain: inliers 58-98 in f855-873], pan +71.3 %W (content right = camera left), tilt -12.2 %W | ease-in-out over the whole run (cosine err 0.062); speeds 0.07@f818 → 1.4@f824 → peak 3.72@f830 → plateau 1.9-2.0 f831-842 → second rise 2.6-3.6 f852-861 → 1.6-1.8 f872-873 | nothing locked; house grows from full facade to one window pane | the bay window (aimed at, ends centred) |
- Holds: 0 clean (detector: 2 low frames inside J2). Moving 68 / 70.
- Parallax: fence FG (bottom) races out of frame first (gone by ~f841) while house face scales — FG:BG ratio not measurable (fence template match 0.13) → n/a [uncertain]. Depth layers 3 (FG picket fence / MG house + neighbour porch / BG snowy hill + pines).
- Lens: normal-wide, camera at fence-top height looking slightly up at the facade; everything sharp (no DOF), no haze except snow dots.

### 2. Characters
Two tiny figures on the lit neighbour porch at frame right (f821-835, head ≈ 20-30 px) [too small to measure]; leave frame by f836. Static [uncertain].

### 3. Action table
No body action measurable. Holds: neighbours f827-835 (static) [uncertain].

### 4. Face log
n/a (no readable faces).

### 5. Asset physics
- Snowflakes: particle stream, linear, ones.
- Window glints: two elongated warm candle reflections inside the dark bay window panes (f849-873) — static relative to the window (loop n/a).
- "NOTICE OF LIEN $1,140" paper pinned on the front door (f831-858) — static in-world document.

### 6. Graphic style
- Set: 3D house model, flat colour faces with clean 2-3 px dark navy edge lines on every board/window/roof edge (scan f840 row 700: 3 px runs) — this shot IS inked at the edges, unlike S3.
- Painted detail: roof shingles pattern, siding board lines; Laplacian variance at f848 (all 9 grid patches are set): 246, 50, 312, 475, 641, 904, 606, 455, 387 → median 455; Canny 0-6.9 % (median 2.9 %).
- Palette (f840): roof #4444b7, siding #4f56df, snow #3637a0, door #100e4a, porch post #3b1555; neighbour porch warm orange accent (#f0a050 class) in the first half only.
- Lighting: cold moonlight blue-violet, one warm emitter (neighbour porch) at frame right until it leaves; dark Holt house = "nobody home".
- Grade (f827-869 mean): luma 0.245, sat 0.762, p2 0.043, p98 0.544 — dark, very saturated blue, no highlights (no face in shot).
- In-world lettering: door notice "NOTICE OF LIEN / $1,140 / ..." serif.
- FX: snow. No vignette.

### 7-9
- Captions: "his wife" (cont.), "isn't", "on her", "porch.", "She's".
- Picture events: f812 ambience change (warm porch → cold night) [picture only]; f826-866 continuous fast push (whoosh candidate, speed peaks f830 and f856-861) [picture only].
- Visual-change log: camera start f812 (one move to f881+), camera change (speed peaks) f830, f858; text f831, f841, f848, f865; join f870. Longest run with only caption change: none (camera always moving).

### VOCABULARY lines (S2)
T/LM as S1. C: mono blue-violet, sat 0.76, one warm accent leaving at f836. S: 2-3 px navy set lines. CL: symmetric facade → centre window target, leading lines of porch roof into the window. DL: moonlight, no shadows visible, no DOF. CM: 70 f continuous push 4-6x into a window. MD: push-through into window = scene change device. CH: none. IA: in-world lien notice. AV: push arrives on the window as "She's" (f865) starts.

## S3 — interior, wife in the dark (f870-1071+, continues)

### 0. Shot timing
- First f870 (blend), clean from f882, continues past f1071 (in range 202 f = 6.73 s). Not complete.
- In: J3 match dissolve f870-881 (window → window), 12 f. Out: beyond range.

### 1. Camera and tracking
The definitions run never drops under 0.05 %W/f between f870 and f1071 (one move, hold frames 0). I split it at the speed minima into beats (speed minima f929 0.138, f1012 0.073):
| beat | start_f | end_f | type | size | easing (3-point speeds) | follows / locked |
|---|---|---|---|---|---|---|
| B1 | 870 (882 clean) | 928 | compound push-in + pan right toward the shovel by the door | scale 2.27 (clean 1.69) [scale uncertain in blend], pan -34.7 %W | ease-out on clean part (err 0.088): 1.19@f883 → 1.51@f905 → 0.14@f927 | ends with shovel + door centred; wife exits frame left as a soft FG shape |
| B2 | 929 | 1012 | compound pan left + push-in back to wife CU (+tilt 7.7 %W) | scale 2.15, pan +75.3 %W | ease-out (err 0.107): 0.16@f930 → peak 3.53@f956 → 0.97@f970 → 0.08@f1011 (long slow tail f975-1012 at 0.1-0.6 = slow push) | ends holding wife head at x≈45 % W, y≈45 % H |
| B3a | 1013 | 1037 | compound pan right (whip-like) + small push | scale 1.135, pan -52.0 %W | ease-in (err 0.028): 0.09@f1014 → 2.03@f1025 → 4.16@f1036, peak 4.59@f1031 | wife slides out frame left |
| B3b | 1038 | 1071+ | compound tilt up + pan right then left + push to the wall bell | scale 1.42, pan -28.4 %W, tilt +44.1 %W | ease-out (err 0.093): 4.26@f1039 → 1.83@f1055 → 1.12@f1071 (continues) | bell held at x≈40-45 %W |
- Rack focus (edge share, metrics.csv): RF1 f897-905 focus from wife to shovel/door (edge 0.176@f896 → 0.045@f901 all-soft dip → 0.139@f905), 9 f, starts with "with a" (f897); RF2 f945-953 back to wife (0.123 → 0.047@f947-949 → 0.098@f953), 9 f; RF3 f1030-1031 defocus onset during the whip (0.181 → 0.103, 2 f) and f1036-1037 focus snap onto the bell/window plane (0.085 → 0.153, 1 f).
- Parallax (B1, f884→904, template sums): BG door dx -110 px; MG wife dx -297 px → **FG/MG:BG ratio 2.7**. Layers 3 (FG table/teacup and wife / MG door + shovel / BG window + outside snow).
- Lens: medium-tele feel in B2-B3 (strong background blur: set patches Laplacian 1-16 at f976); camera at seated eye height.

### 2. Characters
Wife — design sheet below (first seen in range f870).

### 3. Action table
| character | class | start_f | end_f | antic | travel | over | settle | type | note |
|---|---|---|---|---|---|---|---|---|---|
| wife | hold | 882 | 975 | 0 | 0 | 0 | 0 | none | 94 f still in rocking chair; chair does NOT rock; face/mouth only |
| wife | other (saucer hand shift) | 976 | 978 | 0 | 2 | 0 | 0 | snap | [uncertain] — could be parallax of the push |
| wife | hold | 979 | 1036 | 0 | 0 | 0 | 0 | none | 58 f; lip-sync on top; leaves frame in the whip pan |
- No locomotion.

### 4. Face log
- f882-980: half-lid deadpan, eyes looking screen right (toward door), small closed/o mouth. Blinks: none seen (f882-1036).
- Lip-sync wife f981-1028 while the NARRATOR says "Three short, one long, the exact" — mouth shapes: line, open, wide open, rect teeth, small o; ≈15 changes in 48 f → **3.2 f per shape** (by eye from sheets). f1029: small o, stops.
- Light-blade FX: a white diagonal light streak crosses her eyes (#f9fafc) all shot — "noir eye-light" from the window.

### 5. Asset physics
- Snow outside window: particle stream, linear.
- Shovel (rack-focus target), bell + bell-pull rope (red/white striped), wall chart of dot-dash marks with dates (in-world record of practice), teacup/saucer, wood stove with lit grate, oval portraits: all static in range.
- Light shafts: volumetric moonbeam from window across the room (static).

### 6. Graphic style
- Set: true 3D room (wallpaper with flower motif, wainscot, plank floor, door with louvred panel, rag rug, stove) rendered with soft GI-like light; very little edge ink (door/frames have thin dark lines; most surfaces line-free).
- Painted detail: wallpaper print, plank lines, rug rings. At f976 (CU) set patches are almost blank from DOF (Laplacian 1-16; one 82, 180) — blur dominates.
- Palette (f890/f1060): ceiling #372ea2, wallpaper #6347a9/#5a3cab, floor #5b1442, door #211748/#23132e, curtain #f7eef6, stove glow orange #e07a3a class, dress #441046, collar #c84461.
- Lighting: cold blue moon key through window (left/back), one warm emitter (stove, frame left) rim-lighting floor and table edge orange; strong DOF; bloom on curtains/window; vignette darker floor.
- Grade (f882-1071 mean): luma 0.271, sat 0.567, p2 0.068, p98 0.832 (face keeps highlights).
- In-world lettering: "HOME SWEET HOME" sign by the door; chart with dots/dashes, check marks and dates ("Aug 11", "Jul 21", "Jun 30"...) and a signature/heart doodle — the clue is a prop.
- FX: light blade across face, volumetric shaft, snow outside. No flat 2D FX.

### 7. Captions
See table.

### 8. Picture events for sound
f870 match dissolve / ambience change (outside wind → quiet room, stove crackle); f897 rack focus to shovel; f946-960 fast pan back; f1020-1037 whip pan (peak f1031); f1037-1038 bell revealed (bell ring motif candidate on "signal" f1041) [picture only].

### 9. Visual-change log (S3 in range)
camera start f870 (continuous), camera changes f929 (reverse), f956 (peak), f1013 (reverse), f1031 (peak), f1038 (tilt takes over); rack focus f897, f945, f1030, f1037; face/mouth: lip-sync f981-1028 (~15 shapes); pose f976-978 [uncertain]; text 22 changes f872-1056. Longest run where only caption + slow push change: f882-896 (15 f) and f1000-1012 (13 f, slow push 0.07-0.19 + mouth).

### VOCABULARY lines (S3)
T/LM as S1. C: blue-violet dominant ~70 %, burgundy dress ~15 %, warm stove accent ~5 %, white light blade highlight. S: character outline 12 px at CU (2 % H); set nearly line-free. CL: wife at left third, shovel/door right third → then wife centre CU → bell at centre. DL: moon key + warm rim, DOF focal plane hops (rack focus x3), bloom, vignette. CM: one 6.7 s+ take with 4 beats (push-pan, return, whip, tilt). MD: rack focus 9 f dips, focus snap 1 f, whip ease-in 25 f into ease-out 34 f. CH: deadpan half-lid, mouthing the signal. IA: chart/bell/shovel props as clues. AV: shovel on "shovel" (focus lands f905, word f903); bell revealed f1038 on "signal" (word f1041.4, -3 f).
## Character design sheets (measured at 1080 W; H = head fill width)

### Doctor ("A. Hale" per the certificate he holds; glasses, striped nightshirt) — first seen in range f715 (may lie in the snow in the previous shot [uncertain]); measured f760, crop (240,520)-(700,960) and body (0,340)-(1080,1600)
- Head: circle. Fill width at widest row (y 790-800, inner edges x≈296→651) **H ≈ 355 px (32.9 % W, medium shot)**. Outer box 269-661 x 547-941 → aspect ≈ 1.00. Fill #e4c1c7 (lit #ecb8a6 on warm side).
- Outline #271125 (dark plum, not black). Width **7-9 px on the lit right side (2.0-2.5 % H)**, **20-22 px on the shadow left side** (row scans y 800-860) — clearly thicker on the shaded side.
- Hair: thick black outline cap over the top plus grey-taupe side hair band (balding look), drawn inside the head silhouette.
- Eyes: closed dashes ≈60 x 10 px under round wire glasses (rings ≈75 px = 21 % H, centre spacing ≈100 px = 28 % H) with heavy curved brow strokes directly under the rings; eye line ≈50 % of head height above chin. One-eye-open variant: black dot pupil with white highlight. No nose. Mouth: horizontal pill ≈145 x 25 px (41 % H) in neutral; open variants with teeth line / pink tongue.
- Ears, neck: none (head sits directly on collar).
- Torso: bean, nightshirt with vertical blue-white stripes (#a297c4/#a195b9), one collar button; height neck→hem ≈ 355 px = **1.0 H**, width ≈ 275 px = **0.77 H**; round bottom.
- Arms: **curved noodle** single dark lines, thickness ≈22 px (6 % H) [±3, diagonal scans], from the shoulder sides; hands = dark round mittens ≈49-55 px (**14-15 % H**) with a small light dot; no fingers.
- Legs: **jointed 2-segment** dark sticks (seated, knees up), thickness ≈25-28 px horizontal (true ≈22 px, 6-7 % H); visible leg length thigh ≈214 + shin ≈120 px ≈ **0.94 H**; knee ≈147° [±10]; feet = small blunt line ends, no shoe shape.
- Total height: n/a (seated).
- Clothing: flat stripes, no folds; palette head #e4c1c7, outline #271125, shirt #a297c4, legs #271125, hands #3c2b46.
- Shading: flat fills with scene-light gradient (warm right / cool left), soft blue cast shadow on snow; takes scene tint; flat card facing camera (no turn).
- Costume cue: nightshirt + glasses (doctor pulled out of bed).

### Tall man, yellow coat, holding lantern (BG left) — f715-826; measured f760
- Head circle, fill white-lilac #f6f4fd, H ≈ 232 px (row y 480, x 15-245; 21 % W), aspect ≈ 1.0 (outer 357-595 tall). Outline ≈ 12 px on right side [hair contamination possible]. Black flat cap of hair with grey stripe lines. Eyes: dot eyes / O-eyes (alarmed) / half-lid variants; small mouth.
- Body: long ochre coat (#b88e58) to the ground, flat with vertical fold lines, buttons at the neck; arm curved noodle holding a lantern; legs hidden by coat. Same construction family as the doctor.

### Moustache man, red coat (BG right) — also in previous shot (f673+); measured f760
- Head circle, peach #ebb689, H ≈ 205 px [uncertain; left edge lost in glow], outer height ≈ 216. Black hair cap; big black moustache; gritted-teeth grin + sweat drop variant.
- Body: red bean coat #cf3a3b with a column of 5 buttons and vertical fold lines; **legs = two long straight black sticks** (rigid, no knee in this shot) ≈1.5x torso height; arms curved noodles with mitten hands. Rendered semi-transparent under a warm glow/haze [uncertain].

### Wife — first seen f870; measured f990 (CU) and f890 (wide)
- Head: wide circle/oval. CU f990: inner silhouette x 273-885 → **H ≈ 612 px (56.7 % W, close-up)**; outer 260-898 x 692-1228 → aspect ≈ 0.84 (head slightly tilted) [±0.05]. Wide f890: H ≈ 190 px (17.6 % W).
- Fill #df95c0 (pink-lilac, graded; lit #d6b0f4). Outline #260e2d, **11-13 px at CU (≈2.0 % H)**, ≈3-5 px in the wide (f890).
- Hair: dark navy-purple (#4f4087 lit) mass covering the right half of the head with parallel grey stripe strokes, top bun with a gold hairpin (bun ≈ 0.3 H).
- Eyes: half-lid deadpan (upper lid line over a black half-disc), heavy short brows; no nose; small mouth (o / line / open with teeth).
- Body: burgundy dress #441046 with black buttons and a pink collar #c84461; arms curved noodle, hand holds a saucer + teacup; legs hidden under the dress/blanket in the rocking chair.
- Shading: scene-graded flat fills, white light-blade across the eyes, warm rim from the stove, DOF blur when off-plane (f901-944, f1031-1036). Flat card, three-quarter facing right; no shadow visible on floor (chair casts it).
- Costume cue: hair bun + hairpin, rocking chair, teacup.

### Neighbours (S2) — two tiny figures on the lit porch f821-835, head ≈ 20-30 px; not measurable.
## Captions / text (all shots, frames from the caption-band detector, confirmed on sheets)

| on | off | text | dwell f | VO word (s, frame) | offset f (on - word) |
|---|---|---|---|---|---|
| 711 | 722 | goes, | 12 | 23.64 s (f710.2) | +0.8 |
| 723 | 736 | Bodies | 14 | 24.12 s (f724.6) | -1.6 |
| 737 | 751 | twitch. | 15 | 24.52 s (f736.6) | +0.4 |
| 752 | 758 | He's | 7 | 25.08 s (f753.4) | -1.4 |
| 759 | 770 | dead. | 12 | 25.28 s (f759.4) | -0.4 |
| 771 | 781 | I signed | 11 | 25.68 s (f771.4) | -0.4 |
| 782 | 783 | the | 2 | 26.00 s (f781.0) | +1.0 |
| 784 | 791 | paper | 8 | 26.08 s (f783.4) | +0.6 |
| 792 | 807 | myself, | 16 | 26.36 s (f791.8) | +0.2 |
| 808 | 815 | but | 8 | 27.00 s (f811.0) | -3.0 |
| 816 | 830 | his wife | 15 | 27.12 s (f814.6) | +1.4 |
| 831 | 840 | isn't | 10 | 27.68 s (f831.4) | -0.4 |
| 841 | 847 | on her | 7 | 28.00 s (f841.0) | +0.0 |
| 848 | 864 | porch. | 17 | 28.24 s (f848.2) | -0.2 |
| 865 | 871 | She's | 7 | 28.84 s (f866.2) | -1.2 |
| 872 | 881 | sitting | 10 | 29.08 s (f873.4) | -1.4 |
| 882 | 883 | in | 2 | 29.36 s (f881.8) | +0.2 |
| 884 | 896 | the dark | 13 | 29.44 s (f884.2) | -0.2 |
| 897 | 902 | with a | 6 | 29.84 s (f896.2) | +0.8 |
| 903 | 915 | shovel | 13 | 30.08 s (f903.4) | -0.4 |
| 916 | 934 | by the door | 19 | 30.48 s (f915.4) | +0.6 |
| 935 | 942 | because | 8 | 31.16 s (f935.8) | -0.8 |
| 943 | 960 | she knows | 18 | 31.40 s (f943.0) | +0.0 |
| 961 | 966 | that | 6 | 31.96 s (f959.8) | +1.2 |
| 967 | 977 | ring. | 11 | 32.20 s (f967.0) | -0.0 |
| 978 | 987 | Three | 10 | 32.60 s (f979.0) | -1.0 |
| 988 | 998 | short, | 11 | 32.84 s (f986.2) | +1.8 |
| 999 | 1008 | one | 10 | 33.36 s (f1001.8) | -2.8 |
| 1009 | 1020 | long. | 12 | 33.60 s (f1009.0) | +0.0 |
| 1021 | 1025 | The | 5 | 34.04 s (f1022.2) | -1.2 |
| 1026 | 1040 | exact | 15 | 34.12 s (f1024.6) | +1.4 |
| 1041 | 1052 | signal | 12 | 34.68 s (f1041.4) | -0.4 |
| 1053 | 1055 | they | 3 | 35.00 s (f1051.0) | +2.0 |
| 1056 | 1073 | practiced. | 18 | 35.12 s (f1054.6) | +1.4 |

- Summary: 34 caption events in range ("goes," starts f711 before the range; "practiced." ends f1073 after it). Dwell mean 10.7 f, median 11 f (range 2-18 f). Offset caption-on minus VO word start: mean -0.1 f, median 0 f, range -3 to +2 f.
- Entry/exit: hard swap on one frame, no pop/scale/fade; captions stay at full opacity over all three dissolves ("goes," over J1, "his wife" over J2, "She's"/"sitting" over J3).
- Geometry (white-pixel boxes): cap/x-height box 53-54 px (f730 "Bodies" 1323-1375, f760 "dead." 1323-1376, f775 "I signed" 1323-1375); baseline y≈1375-1376 = 71.6 % H; centred x = 50.0-50.1 % W; width 203 px ("dead.") to 288 px ("I signed"). 1-3 words per caption.
- Text vs transcript: captions read "with a" + "shovel" where the words.tsv has "with the shovel" [ASR or caption mismatch, uncertain which]; caption punctuation "myself," / "but" vs transcript "myself." / "But"; no quotation marks on the quoted doctor line.
- Other text in picture: certificate (f788-826), lien notice on the door (f831-858), HOME SWEET HOME sign (f904-945), signal chart (f1038+). No overlay text cards.
## Counts summary (f715-1071)
- Shots 3 (S1 partial, S2 complete, S3 partial); joins 3 (2 dissolves + 1 window match dissolve; auto list found 2 of 3, both with wrong timing); camera moves 7 rows (S1 3, S2 1, S3 3 beats of one continuous definitions-run); rack-focus events 4 (S3); characters 4 measured (+2 tiny neighbours); body actions 4 (+7 holds); face swaps 15 logged + 2 lip-sync runs; assets 5 rows; caption events 34; picture events for sound 12.
- Camera hold share: S1 0.14 (16 of 112 in-range f), S2 0.03, S3 0.00. Longest camera hold 7 f (f730-736).
- Character body holds: doctor 49 f (f721-769); BG men 91 f; wife 94 f (f882-975) and 58 f.

## NEW or DIFFERENT vs the master guide
1. **A character lip-syncs to the narrator.** The wife's mouth moves f981-1028 (≈3.2 f per shape) while the narrator (not a quote) says "Three short, one long, the exact". Guide c says "The narrator is never lip-synced" → exception: a character mouths the content she is thinking/counting.
2. **Shadow-side outline is about 2.5x thicker.** Doctor f760: 7-9 px lit side vs 20-22 px shadow side (row scans y 800-860). Guide m.6 calls this a weak tendency (+2.5 px median). Here it is +12 px.
3. **Hands are bigger:** doctor mitten 49-55 px = 14-15 % H (guide m.2: 7-13 %).
4. **One take carries three rack focuses**, each with an all-soft dip. Edge share 0.176 → 0.045 → 0.139 over 9 f (f897-905). Also 9 f on the way back (f945-953) and a 1-f focus snap after a whip (f1037). Guide e cites only one rack focus (#10 f897-940).
5. **A whip-like pan with no join.** Pan speed ramps 0.09 → 4.6 %W/f over f1013-1031 (ease-in, 25 f), defocuses at peak (f1030-1031) and snaps sharp on the reveal (f1037), then eases out 34 f into a tilt. Guide b says "never whip pans as a default". Here it is used once, as a reveal, inside one take.
6. **A long push-through window join.** A 70 f accelerating push (≈4-6x scale, peaks 3.7 %W/f) ends in a 12 f window→window dissolve (f870-881). Guide b's push-through is a "2 f micro-mix". This one is a full-length match dissolve.
7. **J2 is 15 f, above the 4-14 f band** [±2]. J1 and J3 are 12 f.
8. **S2 exterior grade:** luma 0.245, sat 0.762, p98 0.544. This is above guide e's sat ceiling of 0.66 and has no highlight (no face in the shot), so it fits m.4's dark-scene rule but with higher saturation.
9. **Set ink differs by shot.** The S2 exterior has 2-3 px navy lines on every edge (Laplacian median 455). The S1 porch is smooth (median 29, well under m.1's ≥75). The S3 interior is nearly line-free and DOF-blurred (1-16 on clear patches).
10. **Mixed leg classes in one shot:** the doctor has jointed 2-segment legs (knee ≈147°) and the red-coat man has rigid straight sticks.
11. **Possible glow layer over BG characters:** the red-coat man reads semi-transparent through a warm haze at f760 [uncertain].
12. **Captions:** cap 53-54 px, baseline 71.6 %, centred. Same as the guide. Offset median 0 f (range -3…+2); the guide says 0-3 f before. Dwell median 11 f.

## CLONE SPEC (most codable parameters from this range)
1. dissolve_len = 12 f (J1, J3), 15 f (J2) [±1-2]. Blend fit w: .06 .09 .13 .17 .24 .32 .41 .49 .56 .65 .72 .79 .84 .88 .91 (J2, f812-826).
2. scene_push_into_window = 70 f continuous push, peak 3.7 %W/f, ends in a 12 f window→window match dissolve, with the push continuing after it (f812-881).
3. eased_compound_move = push-in scale 1.11 + pan 14.3 %W over 54 f, cosine ease-in-out, peak 0.53 %W/f at 44 % of the move (S1 f737-790).
4. camera_max_hold = 7 f (S1). S2 and S3 have 0 still frames over 272 f.
5. whip_reveal = ease-in 25 f to a peak of 4.6 %W/f (f1031), defocus during the 2 peak frames, 1 f focus snap on arrival, then ease-out 34 f (f1013-1071).
6. rack_focus = 9 f with an all-soft middle (edge share drops to ≈25 % of the sharp value at mid-dip). It starts on the word naming the target ("with a / shovel" f897-905).
7. parallax_MG_vs_BG = 2.7 (wife vs door, f884-904 pan).
8. head_fill_W_MS = 355 px (32.9 % W), doctor f760. CU = 612 px (56.7 % W), wife f990. Wide = 190 px (17.6 % W), wife f890.
9. outline = #271125 / #260e2d plum, 7-9 px lit side (2.0-2.5 % H) and 20-22 px shadow side in MS; 11-13 px (2 % H) in CU.
10. torso = 1.0 H tall, 0.77 H wide, round-bottom bean (doctor).
11. limbs = curved-noodle arms ≈22 px (6 % H); jointed 2-segment legs, knee ≈147° seated; hands are round dark mittens at 14-15 % H; no fingers.
12. lipsync = 2.6 f per mouth shape (quoted speaker) and 3.2 f (character mouthing the narration). Shapes: line, rect, open-teeth, open-tongue, wide grin, small o.
13. face_swap = one-eye-open skeptic swap on the first quoted word (f724, "Bodies" at f724.6). Back to eyes-closed on "He's" (f754).
14. prop_reveal = blank card → filled document by a 2 f redraw (f788-789) on the noun "paper" (+5 f). A second prop pops on 3 f later (f791).
15. pose_change = arm redraw + rigid prop tween over 10 f, no anticipation, settle 1 f. Body holds of 49-94 f with face and mouth still changing.
16. captions = hard swap, 53-54 px cap, baseline 71.6 % H, centred 50.0 % W, dwell median 11 f, offset median 0 f. They stay full opacity over the dissolves.
17. grade: warm porch MS luma 0.553 / sat 0.421 / p2 0.124 / p98 0.821; night exterior 0.245 / 0.762 / 0.043 / 0.544; dark interior with a face 0.271 / 0.567 / 0.068 / 0.832.

## Open [uncertain] items
- Exact dissolve ends (±1-2 f): both shots are moving through the blends.
- S2 and S3 scale ratios: tracker inliers drop under 100 in f854-873, f946-970 and f1027-1037.
- S1 parallax ordering (FG lantern slower than BG) suggests an orbit or a 2.5D card layout. Not resolved.
- Wife saucer shift f976-978: an action or camera parallax?
- Red-coat man transparency/glow at f760.
- Caption "with a" vs transcript "with the".
- Eye size % H for all characters: no open round eyes were measurable on clean frames. Left null.
- Wife eye size and hand size; BG men body proportions: not measured (partly hidden, haze).
- SFX alignment: picture events only. Per-event SFX fields stay [uncertain] by amendment v3.2.
