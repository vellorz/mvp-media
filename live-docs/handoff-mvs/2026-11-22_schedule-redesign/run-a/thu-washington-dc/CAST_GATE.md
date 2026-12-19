# CAST GATE: Thu Nov 26, Washington DC (rules 326, 326a, 329)
Date: 2026-11-22. Builder thread "Build Washington DC Thanksgiving video". Status: **submitted for the run coordinator's check. No render, pack or owner preview until it passes.**

## Files
- `CAST_GATE_sheet_2026-11-22.png`: six Rick reference frames (top row, research/rick-style-spec/frames/, video#frame 10#0409, 10#0587, 10#0757, 14#0219, 14#0695, 14#0857) above all 18 characters. Each character is assembled exactly as `lib.char()` builds it in the scene: body card, both arm cards on their shoulder pivots at the rest pose (-8°), and the face disc on the neck pivot. Scale is 300 px/m, using the in-scene root scale. Built by `src/castsheet_full.py`.
- `CAST_GATE_inscene_2026-11-22.jpg`: four low-res Cycles stills from the rebuilt scene (S02 f120, S11 f1100, S19 f1800, S20 f1930) with the new textures.
- `scene_check_S01_f0038.jpg`: a 2K frame from the earlier render, showing that arms were always in the scene.
- Superseded: `cast_check_sheet_2026-11-22.png` (heads only, no arms). **FAILED. Do not use it.**

## What went wrong
The earlier sheet pasted only the head and body cards. It never drew the separate arm cards, so it showed no arms although the scene rig has them. Cause: a sheet script that did not use the rig. Fix: the new sheet is assembled from the rig geometry (`GEO`, `ARM_W/H/OFF`, the head pivot) and the in-scene textures. Proposed probe: the cast sheet script must place every card that `lib.char()` creates (body, two arms, face), and the gate fails if any is missing.

## Checks (all 18 characters; measured from the textures and rig, H = head width 0.43 m)
| Check | Target (RENDER_SPEC v1.5 core finding 3 / rule 329) | Measured | Result |
|---|---|---|---|
| Two arms | 2 per character | 2 per character, mirrored `_L` textures (rule 272) | PASS |
| Hands | plain mitten, no fingers, about 12 % H | round mitten 0.123 H, no thumb or fingers | PASS |
| Arm shape | one noodle stroke, no elbow, chord/arc 0.7-1.0 | one quadratic stroke 0.055 H thick, chord/arc 0.985, length 1.00 H | PASS (near the straight end of the range) |
| Two legs | noodle legs, small stub feet | 2 noodle legs, 5.5 % H, foot ovals | PASS |
| Torso | 1.0 H | 1.03 H, width 0.83 H (tall) and 0.88 H (round) | PASS |
| Legs | 1.1-1.3 H | 1.25 H | PASS |
| Total height | 2.9-3.35 H | 3.28 H (3.41 to the top of the bun or hat) | PASS |
| Outline | dark plum, never black, about 3.4 % lit side | K=(50,28,42), 27 px on an 800 px disc = 3.4 % | PASS |
| Heads (326a) | D1-D3 / M1-M3 only, varied | 14 men: D1 6, D2 4, D3 4; 4 women: M1 1, M2 2, M3 1 | PASS |
| No big beard, bushy mustache or long dark hair slab (326) | none | none | PASS |

## Changes made at this gate (compared with Rick reference frames)
1. **1860s women (editor, townW) get ankle-length full skirts.** Rick's long garments reach the ankles with only the feet showing (10#0587 woman, 10#0757 man in a robe). Before, both women showed bare stick legs below a short bodice. Now `cast.py` gives the `dress` cue a skirt from the waistband to the ankles, including the walk poses. The modern women (momT, grandT) keep trousers and legs. [INFERRED from 2 reference frames]
2. **The child (kidT) is scaled to 0.8** in S20 and S21. Before, kidT was the same height as the adults. [INFERRED; Rick's child proportions are not measured]
3. I tried the arm bend at 26° and reverted it to 18°, the rule-7 hang. With 26°, chord/arc only moved from 0.985 to 0.976, so it made no real difference.

## Known differences from Rick (honest list)
- At rest, our arms hang about 8° outward. In several Rick frames the hands rest closer to the body (10#0757). In the scene, most shots key the arms into actions, so the rest pose shows mainly on the sheet. [INFERRED, not measured]
- All heads are pure white discs. Rick uses both white (video 14) and peach (video 10) heads. White follows the round-8 owner decision.
- Head aspect: ours is round. Rick's measured median is 0.73, but that measure is [uncertain] (37 % agreement), so I kept round.

## After a pass
Re-pack as dc4 (the scene is rebuilt with the new textures and kid scale; `blend/dc.blend`, dc3 backup kept), render on the PC (the dc3 frames are discarded), then post, probes, verifiers and FINDINGS.

---
## v2 (22:15Z): faces fix after the run coordinator's check (limbs PASS, faces FAIL)
Files: `CAST_GATE_v2_sheet_2026-11-22.png` (Rick frames, full-body cast, and a neutral / shock / grin grid for all 18 characters), `CAST_GATE_v2_inscene_2026-11-22.jpg` (S02 f120, S06 f560, S20 f1930, S21 f2010 from the rebuilt scene).
- Each eye, each brow and the mouth is drawn on its own layer and scaled about its own centre. The eye spacing stays at 27 % of the head width.
  - Eyes are 1.6x: the dot eye goes from 12.5 % to 20 % H tall. Surprised (wide) eyes are 1.9x: the white with its pupil is now about 27 % H across.
  - Brows are 1.45x and sit lower, clear of the hat brims.
  - The mouth is 1.65x: the grin is now about 40 % H wide.
  - The whole face block moved down 25-40 px (on a 1024 px card).
- Glasses rims are now drawn at their own size around the enlarged eyes, so they no longer overlap.
- The arm line is 6.7 % H (was 5.5 %).
- Expression set shown: neutral, shock and grin. All 18 also have happy, excited, worry, deadpan, proud, grit, sneaky and blink.
- [INFERRED] The scale factors were set by eye against 10#0587, 14#0219 and 14#0695, not measured. The guide's eye height of 12-13 % H was measured on neutral faces, so our neutral eye is now taller than that figure.

**Pending: body update.** The coordinator reports that the Detroit builder is changing cast.py to Rick-measured bodies: filled tube legs at about 6.5 % H, arms about 1.4x, bigger mittens, and a capsule torso of about 1.05 x 0.85 H. I'll adopt that body code when Detroit hands it over, then send this gate again as v3 with the same sheets. No pack and no render until v3 passes.

---
## v3 (22:45Z): Rule 329 bodies from Detroit e1ed5d1, with the v2 faces kept. Submitted for the pass/fail check.
Files:
- `CAST_GATE_v3_sheet_2026-11-22.png`: Rick frames, then all 18 characters **rendered in Blender from the real rig** (`lib.char()` via `castcheck.py`; arms at -14°), then a neutral / shock / grin grid.
- `CAST_GATE_v3_inscene_2026-11-22.jpg`: S02 f120, S06 f560, S08 f712, S19 f1850, S20 f1930 and S21 f2010 from the rebuilt scene.
- `CASTCHECK_v3.txt`: the probe output.

Adopted from Detroit e1ed5d1, applied to the DC cast:
- Capsule torso: HEMY 545, WK 0.84-0.87, near-straight sides with a hem 1.10x the shoulder width, rounded top R_=0.85 w0.
- Filled tube legs: 34 px ink tube with the trouser colour inside.
- Arms: AW 52.
- Mitten: 100 px.
- Rig: lib.py GEO head pivot moves from 0.996 to 0.966 and the shoulder from 0.95 to 0.92, with BSY 0.91 about the feet.

DC extras kept:
- ankle skirts on the 1860s women
- v2 faces (eyes 1.6x, wide eyes 1.9x, brows 1.45x, mouth 1.65x)
- the child at 0.8 scale

**castcheck (rule 329): 18/18 PASS.** Every character has a head, torso, arm_L and arm_R with mittens, two legs and feet. Torso 0.88-0.89 H, legs 1.12 H, total 3.00 H. For the two skirted women, the probe measures the same skeleton from a `_body_noskirt` texture, because the skirt hides the legs. Without that, it reported the skirt as the torso.

Scene probes after the rebuild:
- **armprobe 0.** Before the fix it found 2 hits:
  - S08 f712: the editor's raised arm passed over her own face. This was already in dc3. The raise is now capped at 88-90°.
  - S20 f1910: dad's fork hand covered the shorter child's face. That arm now swings to -50/-30 instead of -70/-45.
- check_scene: walk clips PASS 0. It still flags 4 float items (S04 sack, S05 drop, S07 lamb, S11 t2), the same as in dc3. They are mid-air props and FX, so I'll review them in the verifier pass.
- capprobe still to run in post: faces now sit 0.03 m lower, so the caption-box clearance has to be re-checked.

**PASS: run coordinator, 2026-11-22 22:23Z (4:23 PM CT).** Watch items: keep the arm lines at least as heavy as Rick's, and check in the dc4 stills that the standing editor and the table row keep their hands and arms in frame.

---
## v4 (22:50Z): shoulder fix after the owner's notes on the v3 sheet (22:33Z, "arm issue? everywhere on the left side")
**Cause.** Detroit's rule 329 torso is wider (WK 0.84-0.87) with a rounded capsule top. The shoulder pivots stayed at x 0.126-0.151, z 0.834, inside the new outline. As a result:
- each arm started inside the coat and crossed it;
- the round cap of the arm stroke poked above the rounded shoulder.

The left side showed it most. The dc4 render had this defect, and I stopped it.

**Fix (lib.py GEO).** The pivots now sit on the side outline of the capsule, measured from the body alpha: tall 0.163 / short 0.170 / round 0.178 m at raw z 0.868, which is 0.79 m after BSY 0.91. That is 0.01 m outside the torso edge, so the arm leaves from the side of the coat below the shoulder curve.

**Checks.**
- castcheck: 18/18 PASS (`CASTCHECK_v4.txt`).
- armprobe: 0.
- Sheet: `CAST_GATE_v4_sheet_2026-11-22.png`.
- In-scene stills: `CAST_GATE_v4_inscene_2026-11-22.jpg` (S02, S06, S08 f712, S12, S20, S21).

**Proposed probe.** Add a "shoulder stub" check to castcheck: the topmost arm-ink pixel must lie at or below the torso outline at the same x.

**Watch item.** At S08 f712 the editor stands at the right frame edge with her body cut at the waist. Her raised arm stays in frame while she points at the page.

**PASS: run coordinator, 2026-11-22 22:36Z (4:36 PM CT), v4.** Watch item: a dark sliver at the editor's right shoulder in still 3 (S08 f712).
- **Checked (22:45Z).** The sliver was her other arm. With positive angles, the S08 pointing arm (sx=-1) swung inward across her chest. The S03 clerk had the same sign error. Both now swing outward toward the page and the board.
- **Convention found.** For sx=-1, outward is a negative angle in `arm()`. The S01-S21 audit found only these two calls with the wrong sign.
- **Also adopted from Detroit b54a72c:**
  - arm cards scaled by BSY;
  - `visible_shadow=False` on arm cards (no shadow notch on the torso);
  - the castcheck shoulder-join check.
- **Result:** castcheck 18/18 PASS including shoulder joins, armprobe 0.
- **Package:** dc5 (mvp-media z0l0eh 1ec7ffc, scripts b99376e), 81,053,580 B, sha256 b8786cfe...
- **First frames:** `dc5_first_frames_2026-11-22.jpg` (all 21 shots, cloud CPU 20 %).

## CAST GATE v5 (dc8, Nov 22 23:45Z): rig round 2 + rules 333a/333b
- Source: mvp-media v7vnb2 16bb1d7 (round 2), merged into DC's cast.py with DC's 1.6/1.45/1.65 feature scaling kept. Package: z0l0eh aff03da, render-test/dc8, 89,085,547 B, sha256 3acee819... (dc6 and dc7 superseded, never rendered).
- 333a(a) turned faces: 16 of 18 characters turned 0.5 with mouth_side matching (corner higher on that side). presA and presD stay front-facing and symmetric (doubter / authority beat). Every multi-character shot has at least half turned: RULE333_scan.txt PASS.
- 333a(b) hats: every hat is a tilted perspective prop, 5-11 degrees. Soldiers + mailman kepi3d and clerk visor3d are DC-drawn in the X.hat3d style (lit top ellipse, shaded far side, curved band, peak from below); printer, townW, kidT beanie3d (333b approved). No flat hats left; bowler3d/flatcap3d/trucker not used (333b pending).
- 333b facial hair (approved only): clerk chevron, presB curled, blueB walrus, greyB droop, mailman pencil. Old slim-bar mustaches replaced. Hair stays D1-D3 / M1-M3 (no pending hairdos).
- 333a(d) variety: no two featured characters share hair + facial hair + hat.
- Checks: castcheck 18/18 PASS (CASTCHECK_gate5_dc8.txt), armprobe 0, facecheck PASS (FACECHECK_dc8.txt), check_scene walkclip 0, floats 4 (same pre-existing 4). Sheet: CAST_GATE_v5_sheet.png. First frames: dc8_first_frames.jpg.
- Awaiting run-coordinator PASS before render.

## CAST GATE v6 (dc9, Nov 23 00:06Z): rig round 3 + growing library, rules 333c/334
- Library: mvp-media v7vnb2 cd3a329 (round 3 + library_extra.json), merged into DC cast.py/lib.py (padded head cards, hair under hats removed, per-face tokens). Package z0l0eh 39c6e0e, render-test/dc9, 91,795,358 B, sha256 46969f5c... dc8 held (out of date), never rendered.
- Items (333c approved): presA tophat3d, printer flatcap3d, presC fullbeard, presD king, greyA goatee, presE sidepart, kidT bowl, townW bangs (dark), dadT messy; mustaches chevron/curled/walrus/droop/pencil kept.
- 334(b) addition: kepi3d (soldiers + mailman), now in the library code (expressions.py "ADDED BY VIDEOS" section) with Rick refs 15_022_0 and 02_006_0; rule 330 sheet research/rick-style-spec/expression-library/additions/2026-11-22_washington-dc_kepi3d.jpg; logged in library_extra.json. Awaiting coordinator check per 334(c). Clerk's eyeshade dropped (no Rick reference).
- Checks: castcheck 18/18 PASS (probe fixed to measure padded head cards from the disc), armprobe 0, facecheck PASS, walkclip 0, floats 4 (same pre-existing), rule 333/334 scan PASS (all items in library, none banned, every hat tilted 4-12, no featured duplicates, every multi-character shot half or more turned).
- v6 PASS by run coordinator 2026-11-23 00:05Z (kepi3d 334(c) check PASS; crown flatter\/higher than Rick: known note).

## CAST GATE v7 (dc10, Nov 23 00:28Z): rule 335 (Rick skin + feature sizes)
- Library be340ee (round-4 SKIN presets). Every cast member "skin": "rick_warm" (all DC sets are warm interiors except S16's street, a wide shot where heads are small). Neck plane matched (250,231,208). Package z0l0eh 0c669fd, render-test/dc10, 92,231,957 B, sha256 9876e245...
- Features: DC already scales them itself, so no "feat_scale" (it would double-scale). Brows raised 1.45x -> 1.6x to match rule 335. Eyes stay 1.6x (1.9x wide) and the mouth 1.65x, both at or above Rick's 1.4/1.3.
- On-screen skin [MEASURED, rough colour mask on first frames]: median about 236-239, 222-225, 204-208 in S01/S12/S13/S18 (Rick's warm videos are about 250,230,208). Ours is a little darker under scene light (head emit 0.25). S21 is 229,211,189.
- Checks: castcheck 18/18, armprobe 0, facecheck PASS, walkclip 0, floats 4 (pre-existing). The rule 333/334 scan is unchanged from v6 (no item changes).
- v7 PASS by run coordinator 00:27Z, with a request for a small warm lift on in-scene skin. Done as dc11 (z0l0eh, render-test/dc11): head cards emit 0.25 -> 1.0, skin pre-warmed to 255,226,186 (neck matched). S07 face on screen 206,194,181 -> 216-218,204-205,189-190 [MEASURED, 6x6 patches]. castcheck PASS, armprobe 0, facecheck PASS. Stills: dc11_first_frames.jpg.

## CAST GATE v8 (dc13, Nov 23 ~04:20Z): rules 336 / 336a bodies
- Package z0l0eh 09eca41, render-test/dc13, 92,097,324 B, sha256 985d3edd... dc12 held by the Detroit PC session before it started (never rendered).
- Build (sheet, head WIDTH units): BSY 0.91 -> 1.045: torso 1.02, legs 1.30, total 3.31 (castcheck now checks the 336 ranges). Torso shape: hem 0.90x the shoulder width (was 1.10x, a pear) + mid bulge; widest row 0.80 H at 0.53-0.56 of torso height, hem ~0.5 H. Limbs incl. ink: legs 7.0 %, arms 6.6 % (LW 30, AW 50; arm cards kept at the 0.91 scale). Dress neck-to-hem 2.14 (skirt hem 1028 -> 960). Shoulder pivots re-seated: tall 0.150, short 0.156, round 0.154; castcheck join check PASS 18/18.
- On screen (camera projection at each character's mid-shot frame, 16 full-body characters, 10 non-dress): median torso 0.96, legs 1.15 -> PASS, legs exactly at the floor [MEASURED geometric, ignores desk occlusion]. Files BODY336_sheet.txt, BODY336_frames.txt.
- Other checks: armprobe 0, facecheck PASS, walkclip 0, floats 4 (pre-existing). verify/COMMON.md created with the verifier addendum.

## Cast gate v9 / dc14 (2026-11-23 ~07:00Z): rules 341, 344, 345, 346, 350, 353, 354 (landed after dc13 was packed)
Package: mvp-media claude/project-thread-z0l0eh commit 294e350, engine/cartoon-3d/render-test/dc14/dc.blend, 86,225,169 B, sha256 72eaf611586be4189aa687ec8d6491864a23695ee172cd732cf7982635d8312c (smaller than dc13: unused faces pruned from cast.json).
Sheet: CAST_GATE_v9_sheet.png (Rick frames + full rig cast + expression grid). Close-ups: ARMS_closeup_2K.jpg (S03 f200, S06 f590), TURN_S08_strip.jpg (f716-745 in-shot turn), dc14_stills.jpg (S01 quill on sheet, S02, S11, S18 stamp on sheet, S19 and S20 in depth).
| Check | Result |
|---|---|
| 336/336a bodies (castcheck, CASTCHECK_gate9_dc14.txt) | 18/18 PASS, torso 1.01-1.02, legs 1.30, total 3.31 H; bodymeasure PASS, arms 6.8 % H incl. ink |
| 350 noodle arms (ARMCURVE_dc14.txt) | 57/57 arm cards sagitta 7.1-7.3 % of shoulder-to-hand chord (floor 6 %); dc13 cards measured 2.5-5 % (FAIL) |
| 353 turn changes (MOTION_dc14.json "turns") | 38 changes on 28 characters: every character on screen over 2 s changes angle at least once (twice over 4 s): side -> 2 f in-between -> other side about 0.8 s -> 2 f in-between -> next face. No blink inside a turned hold. Exception: S05 clerk (lip-synced quoted line, 90 f) keeps one angle |
| 354 arm variety (ARMVARIETY_dc14.txt) | 42 actions, 18 named moves [INFERRED catalogue, pending 354a]; 0 shared moves within a shot, 0 repeats over 2 per character |
| 341 ink (INK_dc14_raw.txt) | line material unlit: card ink pixels emit one calibrated plum (62,36,72 pre-AgX); hull lines pulled 55 % to plum. Raw line cores (47-52, 25-30, 47-49) in S03/S05/S09/S20 = in the 308 range; S13 night (36,15,43) low, post plum floor lifts it |
| 344 captions (FACEBOX_dc14.txt) | look-at drops S03 -0.42, S08 -0.25, S20 -0.35, S21 -0.3 (first key); CAPCLASH left: S11 presD 6 f (whip pan 1221-1226), S21 kid 2 f (1991-1992), both under 0.2 s |
| 344 FACECUT | walk-ins/outs explained: S04 mailman and S06 printer walk-throughs, S11 presidents enter/exit, S12 clerk runs in, S19 townswoman walks in, S21 kid as the camera rises to the poster; S04 clerk 26 f revealed by the pan. Fixed: S02 president (was half out 66 f), S09 editor, S19 front soldier, S20 dad |
| 345 groups in depth | S19: blueA at the near end of the table, head 26-31 % W, rest 1.6 m back (13-18 %), camera rises to 2.5 m high three-quarter. S20: dad front 35-37 % W, family 1.35 m back (16-17 %), camera 2.1 m (S19 2.5 m: heights differ) |
| 346 hands touch | S01/S10/S13 quill mitten on a sheet (hand z 0.635-0.66 m, desk top 0.62); S08 page carried in her mitten and pressed on the map at f719 where it appears (map hung 0.46 m lower so she can reach); S18 stamp lands on a sheet at f1679 (hand z 0.654 m on desk 0.64) |
| armprobe / check_scene / facecheck | 0 arm-over-face pairs; 4 pre-existing floats, walk clips 0; facecheck PASS (variants count as their base face) |

## Cast gate v10 / dc15 (Nov 23 2026, 15:45Z)
Package dc15 (not packed yet: waits for this gate). Sources /root/dc/src15: motion library d5lr4u ec45d35 (approved + measured combos only; look_back_shrug, turn_away_back, double_take, clap, think_chin OFF), rule 354b rig, dc14c verifier render fixes.

| Check | Result |
|---|---|
| Full-body sheet (rule 329) | CAST_GATE_v10_sheet.png, regenerated after the presC swap |
| castcheck | 18/18 PASS (CASTCHECK_gate10_dc15.txt); presC torso 1.02 legs 1.30 total 3.31 H |
| Beards (326a / 333b / 333c) | CAST_GATE_v10_beards.png: 8 bearded characters all on the approved list. clerk chevron, presB curled, presC toothbrush, mailman pencil, blueB walrus, greyB droop (333b); greyA goatee (333c, Rick #25), presD king (333c, Rick #17) |
| presC change | fullbeard DROPPED: side-by-side (CAST_GATE_v10_beards_vs_rick_OLD_fullbeard_dropped.png) showed our redraw far larger than Rick #22's short soldier beard. Swapped to toothbrush (333b). Goatee and king stay long by the owner's benchmark review ("bigger and hanging past the chin") |
| lib.rigcheck | RIGCHECK_FAULTS 0 after the swap rebuild (RIGCHECK_dc15.txt) |
| Combos | 19 (tilt_talk 5, wave_hello 4, dip_talk 3, point_out_tilt 3, panic_clutch 3, victory_up 1), MOTION_dc15.json; prop-hand moves stay on legacy arms |
| facecheck / armvariety / armcurve | PASS (min 10 faces per 12 s) / 19 kinds, 0 FAIL / 57 plain arms min 7.1 % (pose cards thinner by design) |
| facebox (FACEBOX_dc15.txt) | CAPCLASH S03 237-249, S11 1221-1226, S21 1991-1992: post moves the caption per card; FACECUTs are planned walk-ins |
| Render fixes | S16 box shadow (354b), S19 heads unstacked, wainscot lightened (arms no longer lost to ink), S04 mailman walk path; stills dc15_S04_S03_S19_stills.jpg, dc15_combo_stills.jpg |

## Cast gate v11 / dc16 (Nov 23 2026, 17:45Z)
dc15 + motion round 8 (d5lr4u 714b4e0, owner-approved 16:49Z; walk stays OFF). Cast drawings unchanged from v10 (presC toothbrush).

| Check | Result |
|---|---|
| castcheck | 18/18 PASS (CASTCHECK_gate11_dc16.txt), sheet CAST_GATE_v11_sheet.png |
| lib.rigcheck | RIGCHECK_FAULTS 0 (RIGCHECK_dc16.txt) |
| DC depth change | clap/chin-tap poses sit in front of DC's face card (-20 mm): left -21.5, right -23.0 mm; head fx moved to -24.5 mm (rule 354b gaps >= 1.25 mm) |
| Combos | 19 (MOTION_dc16.json). New: think_chin S03 clerk 280, double_take S04 clerk 384, clap S06 editor 536, cross_arms_huff S11 presD 1154 (moved from 1198, where the camera was already on the map), startle_recoil S16 townswoman 1526, look_back_shrug S19 greyA 1796. turn_away_back not placed (no beat where a character turns from the camera) |
| Stills | dc16_new_moves.jpg, dc16_S11_huff_closeup.png |
