# FINDINGS: Fri Nov 27, Nuremberg Christkindlesmarkt ("The Ink Blot Birthday")
Builder thread "Build Nuremberg Friday video". Living file: every gate, render round and verifier finding is appended here (cause, proposed rule, probe, how a render adjusts).

## F1. VO raw pace below rule 338's floor (run lead accepted take A, 04:44Z Nov 24)
- Three takes of the same v3 script on Drew q0IMILNRPxOgtBTS4taI, eleven_v4, tags [energetic, playful storytelling]:
  - Take A: raw 3.178 script words/s, **0.07 under the 3.25 raw floor**. Trimmed (rule 339, only frames at or below -45 dBFS or breaths): 216 words / 62.62 s = 3.449 w/s PASS, 0 gaps over 0.8 s.
  - Take B (sentences merged to push the read): raw 3.12 w/s, slower.
  - Take C (extra "quick pace" tag): 70.16 s file, slower again.
- Stopped generating after C (credits; each retry made it slower). Take A used. Cause [INFERRED]: Drew on eleven_v4 reads this script's many short questions and numbers ("Was it a two? Or a seven?", "sixteen twenty-eight") with long held endings that the pause trimmer cannot touch (voiced, above -45 dBFS).
- Proposed note for the coordinator (338): either a short-question allowance (raw floor 3.15 when the trimmed pace passes 3.4) or a script-side rule to write numbers and questions in fewer, longer sentences before recording. Coordinator decides.
- Turn landed at 69.97 % after the first trim; a kept 0.46 s pause before "That's" puts it at 70.1 %.

## F2. Reuse decisions
- Base pipeline: Cape Cod cc (owner-approved r6d, p4mk68 7687b9c): lib.py rig, cast.py, expressions.py (51-face library, 7 turns), post, mix, verifier probes. Copied to `engine/cartoon-3d/render/blender/nb/`.
- Rig patches carried in from later branches (nb/lib.py): rule 367a per-character shadow blob heights (1.3 mm apart) + rigcheck SHADOW_OVERLAP; 367c one shadow system (body, head, face, arm cards cast no lamp/sun shadow); SLIDE check in rigcheck (root travel over 6.5 cm in a shot without a walk = fail, rule 373); CARD_SHADOW check.
- Motion: only combos with status MEASURED or APPROVED in this rig's motion_combos.json are used (victory_up, point_out_tilt, laugh_lean_back, laugh_bob, glance_shift, tilt_talk, dip_talk, turn_and_point, startle_recoil, panic_clutch, eureka_point_up, wave_hello). The round-8 reworked moves (double_take, think_chin, look_back_shrug, clap, turn_away_back) and walks v3 are approved but live on d5lr4u with a newer motion.py and pose set; porting them would mix two rigs inside one video, so this video tells its travel by cuts and uses none of them. [Decision; flag for the coordinator if a later video needs them on the cc rig.]
- No character travels on screen (rule 373 safe by design); every root is static inside its shot.
- Lipsync only on the quoted line "It says 1628! Print the banners!" (rule 185); partyA got talkA-D faces for it.

## F3. New assets (rule 334 / 366)
- **crown3d** (Christkind): gold band, five ball-tipped points, jewels, 6 deg tilt; Rick refs video 17 at 1.5 s, 24 s, 25 s. Sheet: REFERENCE_SHEETS/2026-11-24_nuremberg_crown3d.jpg. Needs a listing on the owner's library page and a copy in expression-library/additions/ (coordinator, single writer of research/).
- Body cues: cardigan (archivist), bodice with apron (1678 girls), goldrobe with stars (Christkind).
- Arm props: magnifier, woodbox (bentwood box), ledger (church book), candles (a handful), brush, mug. Each drawn so it is nameable at a glance (rule 375); the mitten sits over the prop so it is held.
- Hair M1-M3 ported from Detroit's cast.py into nb (bob, ponytail, top bun).
- Sets: Hauptmarkt at dusk (our own gothic church front with a balcony, half-timbered house cards, red/white stalls, light strings, falling snow, mug and Glühwein steam), museum workroom (vitrine, macro table, photo corner), party office (cake, banner on a sagging string that snaps), archive stacks, St. Johannis cemetery in snow (lying sandstone slabs, grave No. 54, three lanterns), the 1678 market (old houses, two stalls, year sign "1628 ?" / "1678").
- Props/text cards: box underside note in four states (blob, 2, 7, reveal), 400 and 350 jubilee banners, church-book page, dashed "not born yet" outline, prints-stall sign.

## F4. Gates
- Script gate: PASS (SCRIPT_GATE.md). VO pace: trimmed PASS, raw miss logged above (F1).
- Cast gate: see CAST_GATE.md (submitted to the run lead before any render).

## Token / time notes
- Cast texture generation with the full library (52 faces x 7 turns per character, 13 characters, plus 45 pose cards x 3) takes about 3.5 min per character on 4 cloud CPUs (about 45 min). Only the characters a video needs should get "library":"all".

## F5. Set review (run lead 06:32Z) and eye pass on stills (rule 378), Nov 24
- Run lead's four set fixes are done: interior dressing (windows, framed prints, cabinets, plants, pendants, cork board, wainscot, clock, rugs); S13 stray scribble lines removed; S17 balcony doorway painted (`balcdoor` card + frame); S03 archivist rescaled against a dressed table.
- Eye pass by a non-builder reviewer on 27 stills: FAIL, 1 critical. **S18 floating candles**: partyA stood at the left frame edge, and her raised candles arm stayed in frame after her body left. Cause: an arm raised outward on the side the camera is moving toward stays in frame longest. Fix: partyA moved fully into frame (3.05,-1.0), arm drops to -6 deg before WF(208) so the candles exit with her body. Proposed rule note: a raised arm/prop card must not be the last part of a character to leave frame during a camera move (check the exit frames, not just the key frames).
- Minor fixes: vendor overlaps, S08 flash size and edge, S17 crowd edges, balloons on the cabinet, S01 steam removed, sandstone church facade texture, sign cords 22 mm, snowy firs behind the graveyard wall.
- Left as minor (not fixed): candles prop reads small, "not born yet" ghost outline faint, photographer chest camera.
- After the rebuild: contactcheck PASS (526 set meshes, 27 characters); rigcheck 0 on S01/S08/S18 (18/18 earlier); pruned blend checked with 4 stills.
- Pack nb1: mvp-media claude/project-thread-7rv8u4 af00beb, render-test/nb1, sha256 4c625cdc..., 54.3 MB in 2 parts.

## F6. PC test frame flag: stubble band (nb1 S04:420), Nov 24 07:11Z
- The PC thread saw a flat, lighter horizontal band across partyC's lower face at mouth level (same look as the DC dad's stubble band). Cause: cast.py drew 326a D3 stubble as the lower half of an ellipse (`chord`), whose flat top edge crosses the face at mouth height. At 42 alpha it reads as a band, not stubble. The castcheck and the 25 % stills were too small to show it.
- Fix: a jaw crescent (chin ellipse minus an ellipse shifted up), feathered 16 px, alpha 46. It follows the chin, with no straight edge. Only partyC has stubble.
- Render: nb1 runs unchanged. The fix package nb1b (S04 and S07 only, 265 frames, 0169202) is queued after it, and post takes S04/S07 from nb1b.
- Proposed rule note: a facial-hair or shading overlay may not have a straight edge inside the face disc. Check every face at 50 % or larger before packing.
- Audio (bc097c9): bed gap 16.5 dB, std 2.5-2.7 dB, |r| 0.07-0.12, open +4.6, end +6.7, no ducking (gaps vs under VO 0.1 dB). 11/11 SFX are 8.5-9.1 dB over the bed and all at least 8.3 LU under the VO. Stop-times sit on the 1678 reveal ding (f1565, -9 dB) and on the payoff ding (f1878, -20 dB). The S18 push whoosh was dropped (rule 192 capped it below the bed). Report: verify/AUDIO_nb1.txt.

## F7. Round 1 verifier findings and round 2 fixes (Nov 24, one batched render, rule 365)
Reports: verify/round1/ (visual, shots, text, audio, payoff, ledger, eye pass). Round 2 checks before render: verify/round2/.
- **Skin (355/335a)**: cast skin was (255,214,178); every character regenerated at (248,230,214). Then the pre-render probe (skinprobe_nb.py: one graded frame per character shot, skin pixels around each projected head) still read graded B/R 0.74-0.80 against raw 0.87-0.93. Cause: the lighter skin has HSV saturation 0.137, just under the grade's skin mask floor (0.14), so faces took the full warm place tint and the saturation gain. Fix in post_nb.apply: mask floor 0.05; skin pixels take the square root of the place tint and no saturation gain; plus a per-shot skin balance (SKC, measured on graded faces). Result 22/22 faces in band, median B/R 0.862, G/R 0.922 (in-sample: the balance was set on these frames; the graded video is re-measured after the render). Proposed rule: whenever cast skin changes, re-run the graded skin probe, because the grade's skin mask has a saturation floor.
- **Bug caught by the probe**: post_nb.py line 12 had `_H=(1.07,1.0,0.88)` inside a comment (NameError at import). Same failure as the music stop-time line earlier: code appended after a `#` comment. Proposed rule: never append code after an inline comment; parse-check (`ast.parse`) every edited script before packing.
- **Captions (344, T7)**: the S17 caption move is removed; captions never move. Heads kept out of the caption band (y 0.64-0.77) by staging: S01 tilt, S13 stagger, S17 crane now opens with the crowd heads already under the band (they no longer cross it while "this week" is on screen). frameprobe2: 0 band hits in 18 shots.
- **Edges**: frameprobe2 edge hits only on the S17 crane exit (crowd leaves through the bottom as the camera rises) and the S18 exit of partyA (intended, rule F5).
- **S04 (K1 ledger, static camera, frontal row, hand over face)**: split into three setups with hard cuts at 422/476 (constant keys). Setup B is a single of partyA on "It says 1628! Print the banners!", pointing at the box. partyC removed from S04: in seven placements she either stood inside the desk (contactcheck), hid behind a nearer head, or sat cut at an edge in one of the three setups. The archivist's box arm hangs while she is off frame in setup B. Shots under 2 s: 3 of 20.
- **Contact (372)**: S04/S13 party pair stood inside the desk after the r2 restaging (contactcheck 11 faults); moved in front of it. 0 faults.
- **Eye-pass criticals fixed**: S03 magnifier now over the box on a display stand; S09 hand off the table; S12/S16 signs hung from bars on cords; S12 outline dashed with lavender fill; S17 half body at the edge; S18 black slab (stall fill light). S11 church book: the macro shows the open page, readable ("getraut 1651") - named for Gate 2.
- **Audio (342, LRA)**: stop-times removed; VO compressed once (vo_comp.wav) and every check reads that file. LUFS -14.0, LRA 2.9, TP -2.0, gap 16.7, no ducking. Known exception: payoff ding +1.9 over bed (rule 192 caps it at 8 LU under the VO; rule 319 wants +6).
- **Text S8 digits**: SUB maps "two?"/"seven?"/"seven." to digits.
- Pack nb2: 2115c31, render-test/nb2, sha256 8bb773c3..., 53.7 MB in 2 parts. Requested via the Detroit thread 15:26Z.

## F8. Round 2 verifier results and the round 3 shot-level package (Nov 24 23:30Z)
Reports: verify/round2/ (visual, shots, text, audio, payoff, ledger, eyepass). All 6 round 1 eye-pass criticals FIXED; skin on the graded video 22/22 faces in band (median B/R 0.845, G/R 0.904; SKIN_VIDEO_r2.txt). Audio 0, payoff 0, ledger 0 render-level criticals.
- Shot-level criticals found: captions over faces (S01 f102-130, S07 f781-793) and over story text (S05 note digits, S11 page, S17 banner f1768-1799); S01 cheer mitten over townB; S04 setup B camera still 53 f; S08 flash with no hand on the camera; S18 candles alone at the edge (2 f); S11 page read as a loose sheet (no spine, gutter or facing page); S18 ink red from the warm stall fill.
- Cause of the caption misses: frameprobe2 tested only the head centre against the band; capprobe tests the face disc and text boxes. Proposed rule: the pre-render caption check tests the whole face disc and any story text (banner, note, page) against the caption glyph band, and a still per captioned beat is viewed with the band drawn on it.
- Fixes (round 3, nb3 4f11053, 8 shots, rule 365e): heads/text staged above the band (S01, S05, S07, S11, S17); townB out of the cheer arm; S04 B pushes in; photographer's camera-side hand on the camera through both flashes; candles moved to the exit-side hand so they leave before her; stall fill near-white; church book now open (left cover + facing page, gutter, spine) and S11 opens on the spread. S07 framed tighter (heads 31-35 % W) per run lead.
- R07 head size [C] (render-level, medium shots 17-26 % W): run lead keeps it as a named known exception at Gate 2, no full re-render.
- Bug: post_nb.py RANGE parts opened all 18 decoders at once and the last part was OOM-killed in the cloud cgroup; decoders now start on first use and shots before the range are never decoded. Grade params can be cached across parts (PCACHE).
- Own slip: an edit appended a path line after a `#` again (caught by the build); same lesson as F7: never append code after an inline comment.

## F9 (Nov 25): round 3 verifier results and the nb4 S08 package
- Round 3 (nb3 8 shots + nb2 10 shots, master nb_r3/nb_r3b): owner's-eye pass and shots+text verifiers each found 1 critical, the same one: S08 flash fires (f860-879) with both of the photographer's hands at the waist, camera hidden behind his head (374). F8 wrongly listed this as fixed: the r3 arm edit keyed the far-side arm (sx -1) at angles that still hang down, and no still at a flash frame was checked before packing.
- Fixed in round 3: S11 open book (spread, spine, facing page; page readable), all captions over faces and story text (S01 S05 S07 S11 S17), S01 mitten, S04B still camera, S17 crane ease-out, S18 candles exit with her, S18 ink no longer red.
- New minor notes: S17 balcony rail covers the Christkind's chin f1676-1745 (eyes and mouth clear); S07 still-camera probe 726-757 (tracker: only 7 frames truly still); S18 one-frame arm fragment f1874; S11 spread on screen about 0.6 s, flat pages.
- S18 skin: after the near-white stall fill the face saturation (0.056) sat under the skin mask floor; per-shot floor SKF S18 0.02 + balance SKC -> r3b S18 B/R 0.877 G/R 0.925 PASS.
- Fix (nb4 94ad212, S08 only, 121 f): S08-only tripod camera at hand height beside him (set tripod hidden in S08), camera-side arm (sx +1) raised to -100 deg from f852-881 so the hand rests on the camera body; flash at the moved lens. Checked on stills f848/862/876/900; rigcheck 0 faults, contactcheck PASS.
- Post: part a split into a1 0-814 (unchanged shots, same PCACHE grade) and a2 815-952 (nb4 S08), b1/b2b reused from r3/r3b.
- Lesson: a "hand on the tool" fix is checked on a still AT the action frame before packing, not inferred from arm keys.
- r4 visual (non-builder) found S18 partyA ink pink-red (102,35,55), sat 0.66: the r3 "fixed" call by the shots verifier (hue 330) and this one disagree; the existing crimson pull only caught thin, dark lines, and S18's ink is thicker and lighter (luma 0.16-0.36). Fix: post_nb.py INKW/INKY per-shot magenta-ink pull (blue above green, red under 0.82, so vests/lips/banners stay), S18 + S08. r4b ink median (45,26,51). Commit 2e9e5bf. Proposed rule: ink colour is measured per character per shot on the graded video (not only per shot medians), blocking at rule 308 limits.
- Hand-off: GATE2_HANDOFF_r4b.md, master nb_r4b_2k.mp4 (sha b2c7a917...), Nov 25 ~05:00 UTC.
- r4c (run lead request): ink mask feathered + fringe pull (c19f770); non-builder spot check 0 critical (verify/round4/spot_r4c.md). Frames 1760-1799 (end of S17) re-encoded with invisible noise from the x264 lookahead before the changed S18; all other unchanged frames bit-identical.
- Barcelona onone() heads-up (Nov 25 09:10Z): nb uses onone() only on the S13 banner pivot BAN, keyed every 4 frames (SNAP-1..+14), so it swings in 4 steps; fall() keys every frame (unused). Not flagged by any verifier; no re-render under rule 365. Builders: key a swinging/falling prop on every frame before onone().
