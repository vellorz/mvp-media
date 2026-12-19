# Frame log — #12 0m6G8pDtzNs "The Job Nobody Wants in Japan" (18,827,231 views) — frames 727-1089

- Video: 1080x1920, 30 fps, 1815 f. Range f727-f1089 (t 24.20-36.27 s), 363 frames. **All 363 frames viewed** (every frame on the every-frame sheets; fast passages also as single-frame strips).
- Sheets opened, in order: sheet_f0697-0720 (context before), f0721-0744, f0745-0768, f0769-0792, f0793-0816, f0817-0840, f0841-0864, f0865-0888, f0889-0912, f0913-0936, f0937-0960, f0961-0984, f0985-1008, f1009-1032, f1033-1056, f1057-1080, f1081-1104, f1105-1128 (context after). Extra context: sheet_f0649-0672 (start of shot 0).
- Single frames / strips opened (540 and 1080 frames, my own PIL strips, scratch in /root/work/zoom/): joins 767-775, 857-868, 997-1008 (+ autocontrast crops of 997, 998, 1005, 1006, 1007, 773, 774 at 1080); POV arm 738-757; corner-guy feet 1056-1079; shot-1 faces 786-821 and 822-861; NG legs 822-853; boss lean-in 896-905; boss mouth 924-1000; full-res grids f745, f800, f830 (x2), f975, f1020.
- Tools: PIL/cv2 (row/column dark-run scans for outline px, flood-fill for head fill width, getpixel hex), least-squares blend weight fit (A = frame before, B = frame after the dissolve, caption band masked), camA.csv (cumulative scale/pan, template ease fit per definitions v3.1), Farneback flow tried for parallax (failed on flat surfaces, not used).
- rea-video: /root/work/out/12_0m6G8pDtzNs/VIDEO.md **does not exist** (folder holds only shots/ and stems/), so no shot-boundary comparison was possible. rea-video tiles not needed (own strips used).
- Frame numbering: n = floor(t*30)+1 for VO words.

## Shot table

| shot | first clean f | last clean f | dur (clean) | join in | join out | content |
|---|---|---|---|---|---|---|
| S0 | ~646 (before range) | 768 | in range 42 f (727-768) | dissolve ~642 (auto, not checked) | J1 dissolve 769-773 | POV: "you" holds phone, Inbox (0), pull-to-refresh, crash push into cobwebbed mailbox icon |
| S1 | 774 | 858 | 85 f / 2.83 s | J1 | J2 dissolve 859-866 | family photo on "your old desk" → pull-out reveals new guy (NG) at your desk, you (P) standing aside |
| S2 | 867 | 997 | 131 f / 4.37 s | J2 | J3 dissolve 998-1006 | flip calendar (Fri 11→18→25, pages tear off) → pan to door → boss pops head in, lip-synced grin |
| S3 | 1007 | ~1091 (beyond range) | in range 83 f (1007-1089) | J3 | dissolve ~1092-1098 (auto 1092, outside range) | corner guy, feet on desk for 3 years, heel dents in the desk |

Joins (blend-weight fit + eye): J1 first blend 769, last 773, 5 f (w 0.085 at 769 → 0.89 at 774 clean by eye; auto said 770/2 f: confirmed, length corrected). J2 859-866, 8 f (w 0.076 → 0.984 at 867; auto 857/6 f: confirmed, start corrected; f857-858 have no ghost by eye). J3 998-1006, 9 f (ghost of desk/chair visible in boss face at 998, boss teeth ghost faint at 1006, w 0.972 at 1007; auto 1001/4 f: confirmed, length corrected). No missed joins; no hidden cuts (the door opening f890-891 and the calendar page swaps are in-shot events).

---
## Shot S0 (in range f727-768; shot starts ~f646)
**0 Timing**: in range 727-768 = 42 f (1.40 s). Out: dissolve J1 769-773 (5 f), bridge = none positional; it is a scale match: an eased crash push INTO the round mailbox icon (bottom half of frame) dissolves into an eased pull-OUT from a rectangular photo frame (top half).
**1 Camera**: POV hand-held phone. The camA tracker locks onto the phone, which fills the frame from ~f730, so its numbers describe the phone, not the set. (a) f727-744 phone raised to the lens, x1.71 scale, tilt -18 % W; steps 2.13 / 1.59 / 0.78 % W per frame at start / middle / end, so it eases out. The background (yellow-shirt coworker) stays about the same size f727 → f736 (sheet), so this is object motion, not a camera push [by eye]. (b) Hold f745-752, phone locked full-frame (speed 0.00-0.01, except 749 and 752 at 0.2-0.3 from the spinner). 6 hold frames. (c) f753-768 crash push into the mailbox icon, x3.64. Per-frame scale 1.030 (753), 1.094 (756), **1.130 peak at f760**, 1.095 (764), 1.004 (768): a symmetric ease-in-out that runs into the dissolve. The screen blows out to white UI f757-768 (mailbox stays the one hard object). Moving frames 36 / hold 6 in range. Parallax n/a (phone fills frame). Lens: wide POV, eye height. DOF: the POV arm is soft-edged (about 10 px blur at 1080 at f745); the phone UI is sharp.
**2 Characters**: POV hands (first seen f713): curved-noodle arm 88 px thick at 1080 (f745, x 640-730 at y 750), dark #2E2328, with a round mitten 225 px across (x532-757, y345-570) = 2.6x the arm thickness. No fingers; lens-blurred. Background coworkers (yellow, green-with-glasses, purple, brown-haired FG man) are all first seen before f727, so not sheeted here.
**3 Actions**: phone lift (tween) 727-745 (started f713). Second arm reach + pull-to-refresh: enters lower right f740, mitten at the top of the screen f742, drags down f743-748 while the inbox list slides down and the spinner appears (f746). Tween, 3 f in + 6 f drag. Held f748-752; arm exits lower right f753-756 (tween 4 f) as the push starts. Holds: none of 6+ f for the arms except f748-752 (5 f).
**4 Face**: n/a (no faces in frame; the yellow coworker is static in the bg f727-744).
**5 Assets**: phone (rigid translate toward lens, ease-out, 727-745). UI list slide + spinner 744-748. Mailbox icon with cobweb inside (static joke prop on screen; "No new mail / Your inbox is empty / Checking for Mail...").
**6 Graphic style**: true-3D office behind (blue carpet #1954EE, white ceiling grid, city-window backdrop), phone = flat UI card with a thick dark bezel (~25 px), white UI, soft glow. In-world lettering = iOS-style UI text ("Inbox (0)", "9:41"). FX: none. Gloss: none.
**7 Captions**: past 718-732, the 733-738, emails 739-747, stop. 748-760, And 761-765, your old desk 766-785 (spans J1). All hard swaps.
**8 Picture events**: 740 arm swipe; 753 crash push (whoosh).
**9 Change log**: camera changes 745 (hold), 753 (push); prop events 740, 746, 753.

## Shot S1 (f774-858, 85 f, 2.83 s; blended frames 769-773 and 859-866)
**0 Timing**: in J1 (dissolve 769-773, 5 f), out J2 (dissolve 859-866, 8 f).
**1 Camera**: one compound move f770-820 (visible ≥ 0.05 % W/f), 51 f. **Pull-out x0.132 (7.6x)** plus truck/orbit left (+50 % W pan, +9.7 % W tilt; a slight roll of about 1° per frame f802-808 [uncertain]). Scale per frame: 0.999 (771), 0.957 (780), **0.940 (787-796)**, 0.955 (806), 0.988 (815), 0.997 (819). Pan peaks +3.1 % W/f at f800. The cosine template fits best (error 0.0004), so the move is ease-in-out. The eye check agrees: the photo is about 75 % W at f775 and about 8 % W at f821. **Hold f821-858 (38 f, 1.27 s)**, camera locked on the two-shot. Hold 38 / moving 47. Depth layers 3 (FG red desk + partition and cactus pot / MG two characters and cabinet with lucky-cat figurine / BG desks, bookcase, window band with a city backdrop). Parallax ratio not measurable [uncertain]. Lens ~24-28 mm feel, camera slightly high (looks down on the desk), no DOF blur in the hold, slight bloom on the white ceiling.
**2 Characters**: P (you) and NG (first seen in range); sheets below. Background: white-shirt red-tie man at the far desk (static, small); the lucky-cat figurine on the cabinet (also in S0).
**3 Actions**: NG leg kick/dangle f825-829 (tucked → straight hanging f826-828 → bent f829; redraw; partly under the caption [uncertain]). NG head tilt toward P f834→835 (snap 1 f, about 20°), held to 847, back upright 848 (snap). P head/torso shift f841-842 (snap, with the side-glance face) [size uncertain]. P has one arm raised behind his head (rubbing the back of his head, awkward pose) and the other holding a phone at his chest, in every frame f808-861. Holds: P 808-840 (33 f) and 842-861; NG 786-824 (39 f, body only), 835-847, 848-861. During each hold the face keeps changing.
**4 Face**: NG: 790 smile dot-eyes; 795 content half-lid; 798 smile; 818 ^^ laugh (1 f); **819 ring O-eyes + toothy manic grin (on "family")**; 831 squint grin; 833 smile; 835 innocent tilt; 848 neutral smile. P: 808 deadpan half-lid frown; 832-833 eyes shut -_- (2 f); 834 wince; 835 wide O-eyes + wavy mouth; 839 squint; 840 eyes shut; **841 side-glance smirk with raised brow**; 852 wink grimace; 854 squint + **sweat drop appears**; 855-861 wide O-eyes + gritted teeth + sweat drop. 9 swaps for P in 1.8 s (f808-861), so about 5 swaps/s at peak (f832-841: 6 swaps in 10 f). No lip-sync. No blinks separate from the swaps.
**5 Assets**: framed family photo (in-world doodle family + Mt Fuji + dog), static. A small cream disc object is fixed on the wall above P (f809-861, the same screen spot while the camera holds); probably a wall fixture [uncertain identity]. A red fire-alarm box and a yellow "LABOR LAW" poster are behind P's head (in-world text).
**6 Graphic style**: true-3D office; set-edge ink: dark outlines on desks/partitions/chairs are thick (desk hull ~8-12 px, chair 6-10 px at 1080 in the f800 grid) = heavier than the guide's 2 px set-line median. Palette: carpet #1954EE, red desk #BE4A3D, white #F5F7F6, partition #A1B4DC, outline #42393C. Lighting: flat bright fluorescent, soft contact shadow under the chair base, bloom on ceiling panels, no vignette. In-world lettering: bulletin board "SAFETY FIRST", "LABOR LAW". FX: sweat drop (flat 2D). Props ~15 visible in the wide.
**7 Captions**: already 786-796, has 797-800, someone 801-809, else's 810-818, family 819-828, photos 829-840, on it. 841-850, Every 851-861 (over J2 start).
**8 Picture events**: 770 pull-out whoosh; 819 manic grin; 855 grimace + sweat.
**9 Change log**: camera 770 start, 821 stop; 9 NG face swaps, 10 P face swaps, 3 body events; text 9. **Longest run with only the caption changing: f821-830 (10 f)**.

## Shot S2 (f867-997, 131 f, 4.37 s)
**0 Timing**: in J2 dissolve 859-866 (8 f). The first calendar page tears off at f863 inside the dissolve and falls through it. Out: J3 dissolve 998-1006 (9 f).
**1 Camera**: **never holds** (0 hold frames; every frame ≥ 0.05 % W/f). (a) f867-904: compound pan right + pull-out from the calendar to the door, pan 98 % W, scale x0.50. The eye check agrees: calendar width 148 → 115 sheet px (x0.78) over 870-885, against x0.76 from camA. Ease-in-out, peak 5.7 % W/f at f884-889; steps 0.20 (867) / 5.64 (885) / 0.77 (903). (b) f905-948: slow linear push-in on the boss's head, x1.59 total, about 1.3 % scale per frame (steps 0.44 / 0.63 / 0.41). (c) f949-997: creeping drift-push x1.10 at 0.1-0.4 % per frame, with tracker spikes at the mouth swaps (980, 985-990, 994-996; inliers 71-101) [uncertain whether real jiggles]. Tracking: during (b) and (c) the boss's head is held left-centre (head fill from the door jamb at x≈178 to x≈880 at f975). Depth layers 2 (green wall + door / office interior seen through the door); parallax not measurable. Lens: medium-wide; camera at head height.
**2 Characters**: BOSS (first f898): sheet below.
**3 Actions**: boss lean-in from behind the left door jamb f898-900 (3 f rigid slide, snap class), settle f901; it lands 7 f after VO "pops" (f891). Hold f901-1000 (100 f, body rigid; only the mouth moves). The dark sleeve/arm at the bottom-left is static.
**4 Face**: 899 ^^ closed eyes + teeth-grid grin, held 899-944 (46 f). **Lip-sync f945-997** (indirect speech: "to ask how you're enjoying your new role"; this is not a quoted line). 23 shape changes in 53 f = **2.3 f per shape** (a run of 1-4 f; the closing hold 989-997 is 9 f). Shape set (5): teeth grid, open laugh with tongue, wide closed line with teeth strip, small open "o", smirk line. The eyes stay ^^ the whole shot (no blink). VO "to" f941 → first mouth change f945 (+4 f late); "role." f979 → shapes until 988.
**5 Assets**: 3 calendar pages tear off and fall (P1 863-868 inside J2, P2 873-877, P3 882-887; about 9-10 f apart). Each falls in 4-6 f, rotating about 20°/f [uncertain], no blur, on ones. P2 fall samples (page centre at 1080): f873 y880, 874 y980, 875 y1280, 876 y1680. Quadratic fit g = 1.35e5 px/s² = **70 screen heights/s², R² 0.999**: accelerating, about 7x faster than a physical fall at this scale (a cartoon "snap" fall). Door: closed f889-890, **open f891 in 1 frame on VO "pops" (f891)** (snap, no swing frames). Teeth sparkle: a flat 2D white star glint f929-933 (5 f), 1 f after VO "smile" (f928).
**6 Graphic style**: green painted cinder-block wall (#A6C55E / #97A653) with dark-green 2-3 px joint lines (soft, painted) = the "painted surface detail" recipe; peach door frame #ECCEB6 with a thin dark line; calendar in flat colour blocks (red #EF2B1D, paper #FAE3D1, black bold numerals) with an ~2 px dark outline. In-world lettering: "NOV / FRI / 11-18-25" (heavy sans). The interior through the door has a warm pink grade (ceiling #EACFC6) against the green corridor, a palette split. Boss head: soft radial gradient fill (#F7DDCC → #D5AABB at the rim), not flat. Grade warm. FX: sparkle glint. Blur: none.
**7 Captions**: Friday, 862-876; your 877-882; boss 883-890; pops 891-900; his head 901-909; in 910-912; with a 913-918; big 919-927; smile 928-940; to ask 941-952; how 953-955; you're 956-959; enjoying 960-971; your 972-973; new 974-979; role. 980-991; Still, 992-1008 (spans J3).
**8 Picture events**: page rips 863, 873, 882; door open 891; head pop 898; sparkle 929.
**9 Change log**: camera changes 867, 905, 949; prop/FX 863, 873, 882, 891, 929; face 899 + 23 mouth shapes; text 17. There is no still stretch: the camera never stops.

## Shot S3 (in range f1007-1089; blended from 998)
**0 Timing**: in J3 (998-1006, 9 f). Out: dissolve ~1092-1098 (auto 1092/4; blend fit w 0.108 at 1092 → 0.954 at 1099; outside range, not verified frame by frame), bridge = the room shrinks into a lit window in a night building exterior (window = the room).
**1 Camera**: (a) f1001-1065 compound push-in x1.83 with drift up-right (+21 % W pan, -23 % W tilt), starting inside the dissolve. Steps 0.13 (1002) / 0.82 (1033) / 1.40 peak at f1048 / 0.24 (1064); ease-in-out with a late peak (p = 0.72; the template fit calls it ease-in). It drifts toward the feet and desk. (b) **Reversal with no hold**: speed dips to 0.10 at f1065-1066, then a pull-out f1066-1089+ (x0.41 in range, peak 3.05 at f1084), easing into the next dissolve. 0 hold frames. Depth layers 3 (FG desk + bookcase edge / MG character + chair / BG wall + clock). Camera high, looking down about 45°, wide feel.
**2 Characters**: CG (corner guy, first seen f998): sheet below.
**3 Actions**: CG feet lift f1060-1063 (4 f tween), hold 1063-1069 revealing **two worn heel dents in the desk** (the "3 years" gag). Drop f1070-1072 (3 f) on VO "years" (f1069), dust puff f1071-1079. Body holds: 1001-1059 (59 f), 1072-1089. Arms crossed over the belly, static.
**4 Face**: CG ^^ content closed-eye smile, held all shot (no swap, no blink, no lip-sync).
**5 Assets**: wall clock (static). Feet/heel dents appear f1060. Dust puff = cream particle burst of 3-5 blobs, 9 f. A bookcase enters frame left during the pull-out (f1079+).
**6 Graphic style**: same green block wall with painted joints; a strong warm window-light patch (#D9AB24) as a projected rectangle on the wall; CG takes the scene tint (face #FAB661 orange-lit, not cream). Grey-purple tiled floor (#948695) with stipple flecks. Desk peach with a dark 6-8 px outline. Red clock #E34522. Lighting: one warm key from the window (upper right), soft shadows; the window patch has a soft edge (volumetric feel). No vignette. Captions only for text.
**7 Captions**: the guy in 1009-1020; the corner 1021-1032; has 1033-1036; been 1037-1040; doing 1041-1047; this 1048-1052; for 1053-1056; **three 1057-1068 (spelled out; the transcript has "3")**; years 1069-1082; and 1083-1087; looks 1088-1093.
**8 Picture events**: 1060 feet lift; 1072 heel thud + dust.
**9 Change log**: camera 1001 start, 1066 reversal; body 1060, 1070; FX 1071; text 11.

## Character design sheets (measured at 1080 W; H = head fill width)
**P — "you", blue shirt, lanyard** (f830, crop x0-700 y500-1500). H = **201 px** (18.6 % W, flood fill row y819 x56-256). Head round/oval, height ~198 incl. hair → aspect ≈0.99; fill #FDFCF8. Outline #42393C, **~10 px at the top (5 % H)**, 15 px at the chin/collar. Hair: dark-grey #625E5F cap on the left with a white gloss streak. Eyes: small grey vertical ovals ~12 % H, spacing ~22 % H, at about 55 % of head height; flat brows; small mouth; no nose, ears or neck. Torso: bean, **0.95 H high x 0.75 H wide**, light-blue shirt #93CFFF with a darker cel band #48A0F7 and a blue tie, lanyard with an ID card. Arms: curved noodle, ~14 px (7 % H); one raised behind the head, one hand holding a phone at the chest; hand = dark mitten ~20 % H (phone included) [uncertain]. Legs: straight lines, rigid card in this shot, **1.36 H**, ~13 px thick (6.6 % H), tiny dark feet. Total **≈3.4 H**. Shading: flat plus one cel band. Sits in the 3D set as a flat card facing the camera; no ground shadow seen [uncertain]. Costume cue: lanyard ID.
**NG — new guy at your old desk** (f830, crop x400-1080 y750-1500). Possibly the same as the brown-haired foreground man of S0 (f697-726, before range) [uncertain]. H = **210 px**, fill y846-1005 below the hair, height incl. hair ~194 → aspect 0.92; fill #F4E9EF (slightly pink-grey). Outline 9-10 px (4.5 % H). Hair dark brown #5C4E45 side-part cap with gloss streaks. Eyes switch between dot and ring O-eyes (O-eyes ~23 % H each, spacing ~22 % H). Toothy grin mouth. Torso bean **0.79 H x 0.69 H**, white shirt #FFFBFD, green striped tie #28A557. Arms curved noodle ~12 px. Legs jointed/curved, hanging, ~1.38 H. Seated on an office chair. Flat shading.
**BOSS** (f975, crop full width y500-1900). The head is cut by the door jamb at x≈178, so **H ≥ 700 px (lower bound, ≈65 % W visible)**; head height ~810 px (y800-1610). Fill #F7DDCC with a radial darkening to #D5AABB at the lower rim (gradient shading, NEW). Outline #271628, **17-21 px (≈2.7 % H)**. Hair: grey #8C7F86 cap with 2 light gloss streaks #C5B0AB and a thin orange rim line. Eyes ^^ arcs, ~21 % H wide, spacing ~34 % H; arched brows above. Mouth: 5-shape viseme set (see S2). Dark navy suit #151C39 with a red tie edge; a noodle arm (sleeve) is visible. Legs hidden.
**CG — corner guy** (f1020, crop x300-1080 y350-1300). H = **266 px**, outline **8 px (3.0 % H)** (left 688-695, right 944-950). Head incl. hair 748-1040 → aspect ≈1.07; face fill #FAB661 (cream skin warmed by the scene light). Hair: dark-brown #4B2510 bowl cap. Eyes ^^ ~15 % H, spacing ~21 % H; thick dark brows; small smile. Torso: round teal bean (sweater #17B394 lit / #0C6F5B shade) with a yellow hem stripe. Arms curved noodle ~12 px, crossed. Legs: long curved noodle lines to the desk, black flat shoe soles. Shading: cel band + scene tint.
**POV hands** (f745): see S0 (88 px arm, 225 px round mitten, soft lens blur).

## Counts summary
Shots 4 (2 complete in range, 2 partial); joins 3 (all dissolves, 5 / 8 / 9 f); camera moves 8; characters 5 (P, NG, BOSS, CG, POV hands); actions 9; holds 9; face swaps logged 23 + lip-sync run 1 (23 shapes); assets 8; caption events 42 (dwell mean 8.95 f, median 9, range 2-20); picture events for sound 12.
Caption offset (caption on − VO word frame) over 42 events: −3 to +2 f, median 0; 16 events late by +1/+2, 13 early by −1 to −3, 13 on the frame.
Visual changes by class: camera start/change 10 (727, 745, 753, 770, 821, 867, 905, 949, 1001, 1066); character pose 9; face swaps 23 + 23 mouth shapes; prop/FX 10 (740, 746, 863, 873, 882, 891, 929, 1060, 1071, 819 sweat at 854); text 42. Longest stretch with nothing but the caption changing: f821-830 (10 f).

## Remaining VOCABULARY groups (one line per shot)
- T / LM: S0-S3 same as guide d: heavy rounded sans, white with a black outline, centred, single line, hard swap, 1-3 words. Exception: "three" spelled out where the guide says digits. Captions span every join (766-785 over J1, 851-861 / 862 over J2, 992-1008 over J3).
- C: S0 white/blue UI; S1 white-blue-red office (#F5F7F6, #1954EE, #BE4A3D, #A1B4DC, #42393C); S2 green-peach-red corridor (#A6C55E, #ECCEB6, #EF2B1D, #FAE3D1, #EACFC6); S3 green-amber-lilac (#9EB358, #D9AB24, #FAB661, #948695, #E34522). Palette flips at each join.
- S: S1 thick dark hull lines on furniture (~8-12 px); S2/S3 thin painted joint lines on block walls (2-3 px), 6-8 px on the desk.
- CL: S1 two-shot on the left two-thirds with the desk diagonal as a leading line; S2 head fills the left two-thirds, door edge as a frame; S3 high diagonal, desk in the lower left.
- DL: S3 warm projected window patch = the only strong key light in range; soft contact shadows; bloom on the S1 ceiling; DOF only on the S0 POV arm.
- CM: summarised in the camera_moves rows.
- MD: dissolves 5 / 8 / 9 f; snaps 1-3 f; lip-sync 2.3 f per shape; prop falls 4-6 f.
- CH: summarised in the character sheets.
- IA: in-world phone UI, calendar, family-photo doodle, "LABOR LAW" poster, desk dents.
- AV: door opens on "pops" (0 f), sparkle on "smile" (+1 f), heels drop on "years" (+3 f), manic grin on "family" (+1 f).
- EXTRA: POV first-person shot with a pull-to-refresh UI gag.

## NEW vs master guide
1. **Lip-sync on reported speech, not only quoted lines**: boss f945-997, "to ask how you're enjoying your new role" (indirect speech). Guide c says lips move only on quoted lines.
2. **Lip-sync rate 2.3 f per shape** (5 shapes) at the fast end of the guide's 2-4 f.
3. **Camera reversal with no hold**: S3 push-in x1.83 → pull-out x0.41 with only a 2-frame dip (f1065-1066).
4. **A 4.4 s shot with zero hold frames** (S2: pan → linear push → creep).
5. **Crash push into a UI icon (x3.64 in 16 f, ease-in-out, peak 1.13x/f at f760) dissolving into a pull-out (x0.13 in 51 f)**: a "zoom-through" scale bridge with no positional match (J1).
6. **Calendar page tear-offs as a time-skip device** (3 pages, ~9-10 f apart, each falling at about 70 screen heights/s²), the first page masking the dissolve.
7. **Gradient head fill on the CU boss** (#F7DDCC → #D5AABB radial), not the flat #FFFFFF of guide c; CG's face takes the warm scene tint (#FAB661).
8. **Head outline ratio**: P 5 % H, NG 4.5 %, CG 3.0 %, BOSS ≈2.7 %. The medium heads sit above m.6's 2-3.5 % [uncertain: possible hair/collar contamination on P].
9. **Caption numeral spelled out** ("three" at f1057; VO transcript "3"). Guide d says digits.
10. Dissolve lengths 5, 8, 9 f, inside the guide's 4-14 f; positional bridge objects are absent in 2 of 3 joins and weak in 1.
11. **POV first-person hands**: an 88 px noodle arm with a 225 px round mitten, lens-blurred (not in guide c).
12. Set-edge lines on S1 office furniture are thick (8-12 px), unlike m.1's 2 px median for the newest videos.

## CLONE SPEC (most codable parameters from this range)
1. dissolve_len_f = 5 / 8 / 9 (J1 769-773, J2 859-866, J3 998-1006; blend fit + eye)
2. caption_offset_f = median 0, range −3…+2 (42 events)
3. caption_dwell_f = mean 8.95, median 9, range 2-20 (42 events)
4. lipsync_frames_per_shape = 2.3, 5 shapes, run 53 f (boss f945-997)
5. crash_push_in = x3.64 over 16 f, peak 1.13x per frame at mid (f753-768), cosine ease-in-out, into a dissolve
6. pull_out_reveal = x0.132 over 51 f + 50 % W lateral, cosine ease-in-out (f770-820), then a 38 f hold (f821-858)
7. pan_between_props = 98 % W over 38 f with x0.50 pull, ease-in-out, peak 5.7 % W/f (f867-904)
8. slow_push_on_talker = 1.3 % scale per frame, linear, 44 f (f905-948)
9. push→pull reversal = 0 hold frames (f1065-1066)
10. head_fill_H_medium = 201-266 px (18.6-24.6 % W) (P f830, NG f830, CG f1020)
11. head_outline = 8-10 px in medium (3.0-5.0 % H); ~19 px in CU (BOSS f975)
12. torso = 0.79-0.95 H high x 0.69-0.75 H wide; legs 1.36-1.38 H; total ≈3.4 H (P, NG f830)
13. limb_thickness = 12-14 px (6-7 % H) in medium (f830, f1020)
14. snap_pose_change = 1-3 f (boss lean-in 898-900, NG tilt 834-835, door open 890-891)
15. face_swap_rate_peak = 6 swaps in 10 f (P f832-841); typical holds 10-46 f between swaps
16. prop_fall = 4-6 f per page, g ≈ 70 screen heights/s² (R² 0.999), ~20°/f rotation [uncertain], no blur
17. FX_sparkle = flat 2D star glint, 5 f, +1 f after the word (f929-933)
18. dust_puff = 3-5 blob burst, 9 f, on a heel drop (f1071-1079)

## Open [uncertain] items
- The S0 phone-lift move: camA tracks the phone, not the set; set motion f727-744 not measured separately.
- S2 camera spikes f980-996 (low inliers): real jiggle or mouth-swap contamination.
- Parallax ratios (Farneback failed on flat surfaces); depth layers counted by eye only.
- Exact boss H (occluded by the door jamb); boss head aspect.
- NG leg kick f825-829 (under the caption) and whether NG is the S0 foreground man.
- P outline 10 px at the head top may include hair edge; hand/feet sizes not measured cleanly.
- Identity of the cream disc on the wall above P (S1).
- Calendar page rotation rates (estimated from sheets only); P1 and P3 fall tracks not sampled.
- Out-of-range join ~1092-1098 not verified frame by frame.
