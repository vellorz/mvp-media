# FINDINGS: Thu Nov 26, Washington DC (builder thread, draft, 2026-11-22)
Status: dc5 is packed and queued for the PC GPU, after Detroit det7 and Cape Cod. The render, post and verifier sections get added after the render. Labels: [MEASURED], [INFERRED], [uncertain].

## F1. The cast sheet left out arm cards, so the owner saw characters with no arms (rule 329)
- **Cause:** the sheet script pasted only the head and body textures. It never placed the arm cards that `lib.char()` builds. The scene always had arms (2K frame S01 f38). [MEASURED]
- **Proposed rule:** a cast sheet must be rendered from the real rig (`lib.char()`), with every card placed and nothing composited by hand. The gate fails if any card is missing. This is now covered by rule 329.
- **Probe:** `castcheck.py`, built by Detroit and adapted for DC. It renders each kind from `lib.char()` and checks head, torso, arm_L, arm_R with mitten, two legs, feet and the shoulder joins, plus torso/legs/total in H. DC result: 18/18 PASS.
- **Render adjustment:** none. The sheet was wrong, not the scene.

## F2. Shoulder pivots stayed inside the wider rule 329 torso (owner: "arm issue? everywhere on the left side")
- **Cause:** the capsule torso widened (WK 0.72-0.745 became 0.84-0.87) and got a fully rounded top, but `GEO` kept the shoulder pivots at x 0.126-0.151, z 0.92. So each arm started on the coat, and the round cap of the stroke poked above the shoulder curve. The left side showed it most. This affected dc4, which I stopped at 272 frames. [MEASURED from the body alpha: the torso edge at z 0.834 was 0.130 m, and the arm cap reached z 0.862.]
- **Proposed rule:** when a body silhouette changes, re-derive the shoulder pivots from the new outline: on the side outline, at most 0.02 m off it, on a side and not on the top curve. Arm cards cast no shadow.
- **Probe:** castcheck shoulder-join check (Detroit b54a72c), which fails a pivot more than 0.020 m off the outline or on the top curve.
- **Render adjustment (lib.py `GEO`):**
  - DC: shx 0.163 / 0.170 / 0.178, raw shz 0.868 (z 0.79 after BSY).
  - Detroit, for its own body widths: 0.141 / 0.156 / 0.165, raw shz 0.86.

## F3. The arm angle sign is mirrored for the left arm
- **Cause:** `arm(ch, sx, f, deg)` rotates by deg*sx, and the rest pose is -8*sx, which is outward. So for sx=-1 a positive angle swings the arm inward, across the chest. The S03 clerk and the S08 editor pointed across their own bodies, away from the board and the page. [MEASURED in stills]
- **Proposed rule:** in shot code, a pointing or raised arm swings outward, toward its target. For sx=-1, outward means a negative angle in `arm()`. Stills of every pointing beat are checked before packing.
- **Probe idea:** an "arm crosses torso" check. Project the mitten centre each frame and flag it when it sits inside the torso silhouette, away from its own side, for more than 6 frames, unless the shot marks it as a hug or hold.
- **Render adjustment:** S03 and S08 angles negated. Audit result: no other sx=-1 calls with a positive raise.

## F4. Faces too small to read the beats
- **Cause:** eye, brow and mouth sizes matched the guide's neutral-face medians (eyes 12.5 % H). Rick's emotional beats use much larger features. [INFERRED from 10#0587, 14#0219 and 14#0695]
- **Change:** each feature is scaled about its own centre: eyes 1.6x (surprised 1.9x), brows 1.45x, mouth 1.65x. Spacing is unchanged. Glasses rims are redrawn at their own size.
- **Proposed guidance:** feature sizes are set by the expression. The 12.5 % H eye is the neutral minimum, and surprised and laughing faces go bigger. [uncertain: not measured]

## F5. Period costume and the child
- 1860s women (the `dress` cue) wear ankle-length skirts with the feet showing, as Rick's long garments do (10#0587, 10#0757). castcheck measures the skeleton under the skirt from a `_body_noskirt` texture. Without that, the skirt read as the torso and failed the check. [INFERRED]
- The child is at 0.8 scale. [INFERRED; Rick's child proportions are not measured]

## F6. Earlier findings (accepted by the coordinator at 18:57Z)
- VO pace: Drew on eleven_v4 fills about 77-81 s for this script length. Plan scripts at about 1.25-1.3 syllables per word. The VO is take D, re-recorded and never uniform-speeded. The runtime is 69.3 s.
- Audio, still open: bedcheck 3 s gap 18.0 dB (rule 243 says 14.5-17; the core finding says 14.4-18.6). The last 3 s are +4.4 dB against a +5..+10 target.

## F7. PC hygiene
- **Cause:** the dc4 test frames landed in C:\test, because the README passed a relative output path. They were moved to D:\AI\MVP-render\dc4\test.
- **Fix:** pctest, pcrender and pcencode now resolve absolute paths, and the README runs from D:\AI\MVP-render\dc5.

## Reuse decisions
- Bodies, legs, arms and mittens: Detroit's rule 329 code (e1ed5d1, b54a72c), shared so all builds match.
- Faces, skirts and the child scale: DC's own. The face code is on z0l0eh if other builds want it.

## Token and time notes
- Cast gate v1 to v4: about 1 h of builder time.
- Two PC renders stopped: dc3 at 1,292 frames, dc4 at 272. GPU speed about 2.2 s per frame.

## F8. Rick expression library switched on (dc6)
- **Source:** the shared library (mvp-media v7vnb2 91d1fe0, `expressions.py`, 51 faces), opt-in per character through cast.json `library`. I listed only the faces each character uses, so the packed blend stays at 84.5 MB, under 100 MB.
- **DC integration:**
  - Library eyes, brows, mouths and extras go through DC's per-feature enlargement: eyes 1.6x, brows 1.45x, mouth 1.65x.
  - Library brows (L*) get the library's +40 px cancelled, because DC brows are already lowered to EY-125.
  - `expressions.py` imports PIL lazily, because Blender's Python has no PIL.
- **Scene changes:** I re-keyed faces to fit each beat.
  - Doubters (presidents): skeptical, side_eye, smug.
  - Clerk under the pile: nervous, panic, sigh, dazed.
  - Hale: squint, smug, side_eye, worried, sigh, sad, stern, wink_grin.
  - Printer: manic_grin, squint, whistle.
  - Mailman: whistle, look_up, nervous.
  - Families and soldiers: laugh, cry_laugh, open_smile, content.
- **Probe:** `facecheck.py`. Blink and the talkA-D lip shapes don't count as expressions. Result: **PASS**, with 34 distinct faces (target 14 or more), every featured character at 4 or more (Hale 16, clerk 11, mom 5, dad 5), and at least 8 in any 12 s window (target 5 or more). Output is in `FACECHECK_dc6.txt` and the sheet in `dc6_library_faces_2026-11-22.jpg`.
- **Package:** dc6, mvp-media z0l0eh 92031a8 / adba453, 84,518,713 B, sha256 e72abd38... It supersedes dc5, which was never rendered.

## F9. Rig round 2 and rules 333a/333b (dc8)
- Merged v7vnb2 16bb1d7 hooks into DC head(): turn slide (TD), tilted hats, hat3d, fhair, mouth_layer equivalent applied AFTER DC's 1.65x mouth scale (shift 60 px, tilt 9 deg, round mouths shift only).
- DC adjustments [MEASURED in head textures]: hat3d layers squashed x0.6 like DC hats (unsquashed brims covered the brows); tilted hats dropped 4 px per degree (the raised corner clipped the texture top at 2.5); facial hair drawn on its own layer, dropped 25 px and moved half-way with the off-centre mouth (at the library position the walrus covered the nose).
- New DC hat3d kinds kepi3d and visor3d, because the library has no period kepi or eyeshade [proposal for the library].
- Rule 333a scan: PASS (RULE333_scan.txt). Package dc8 aff03da.

## F10. Round 3 + growing library (dc9)
- Padded head textures (tall hats/beards) broke castcheck's torso measure (head centre taken from the card): FAIL 0.79-0.80 on presC/presD/greyA [MEASURED]. Fix: measure from the head disc (card centre minus the pad offset). Proposed probe rule: proportion checks measure from the head disc, never the card.
- Gate sheet expression grid squashed tall PNGs into squares; now keeps scale and lets hats rise above the row.
- 334(b): DC added kepi3d to the library (Rick 15_022_0 Union kepi, 02_006_0 peaked cap). Gap: Rick's crown is rounder and lower on the forehead [INFERRED from two crops].
- Library items used: tophat3d, flatcap3d, kepi3d (new), fullbeard, king, goatee, chevron, curled, walrus, droop, pencil, bowl, bangs, messy, sidepart.
- Known note (run coordinator, 334(c) check, Nov 23 00:05Z): kepi3d PASS on peak, crown shading, emblem and tilt; its crown is flatter and sits higher than Rick's. If the owner flags it, lower and round the crown in the library.
- Known gap 335: on-screen skin ~238,224,206 vs Rick warm ~250,230,208 (slightly darker under scene light).

## F11. Rick skin under AgX (rule 335)
- The rule-335 presets are texture colours, but AgX "Punchy" darkens and cools a lit card: rick_warm 250,231,208 in the texture showed as 206,194,181 on the S07 face at emit 0.25 [MEASURED]. Emit 0.55 / 1.0 / 1.6 gave 212,202,190 / 216,208,197 / 221,214,205 (brighter but cooler).
- dc11: emit 1.0 + pre-warmed texture 255,226,186 -> 216-218,204-205,189-190. Still below Rick's ~250,230,208: AgX tone-maps the brightest lit cards to about 220 [INFERRED from the emit sweep].
- Proposed rule: presets name the ON-SCREEN target; builders measure a face patch in a rendered still and pre-warm or emit until it matches. Reaching Rick's 250 needs a less compressive view transform for character cards (proposal, untested).
- dc12 (coordinator, Cape Cod F25 method): skin texture 255,214,178 gave B/R 0.855 on screen; 255,213,166 gives 218-219,199-200,181-182, G/R 0.913, B/R 0.83 (Rick 0.92/0.83) [MEASURED, S07 face, 6x6 patches]. Brightness stays ~219 (AgX ceiling).

## F12. Rules 336/336a bodies (dc13)
- DC's rule-329 bodies were short: torso 0.89, legs 1.12, total 3.00 H on the sheet; on screen median legs would be ~1.05 [MEASURED].
- One vertical scale (BSY 1.045) reaches torso 1.02 / legs 1.30 / total 3.31; cameras foreshorten legs about 11 % (sheet 1.30 -> screen median 1.15), so legs must sit at the TOP of the build range to clear the 1.15 screen floor. Proposed: verifier floors and build ranges are only compatible at the top end for high-angle cameras; flag it to the guide.
- Pear torso (hem 1.10x) replaced by mid-widest capsule. Arm cards no longer follow BSY (they would widen the arms past 7.5 %).

## F13. dc14: rules 341-354 that landed after dc13 (Nov 23)
- 350 arms: the quadratic control point sat straight below the shoulder, so a hanging arm bowed only 2.5-5 % and a raised armS card was nearly straight [MEASURED armcurve.py]. Now the control point is set off the chord by 2 x 8 % on the outward side: every card 7.1-7.3 %. Probe: armcurve.py (centre-line sagitta per texture).
- 353 turns: head angle is a texture slide, so each angle needs its own texture; variants `_ta` (in-between: front, or half-turn for front-facing characters) and `_tb` (other side, full turn) for the two most-used faces per character (72 textures). Unused faces pruned from cast.json, so the pack shrank 92 -> 86 MB. A 0.5 -> -0.5 flip read too subtle in the strip; -1 (62 px slide) reads. [INFERRED: Rick's frame counts pending research]
- 354: named moves in scene_dc.py (act/work), logged to bridge/motion.json; armvariety.py checks shared moves and repeats. Catalogue is [INFERRED], pending 354a.
- 341: making card ink emissive with the texture colour gave raw cores (45,25,24): AgX Punchy drops blue from dark plum. Pre-compensated emission colour 62,36,72 gives (47-52,25-30,47-49) [MEASURED inkdisc.py, disc-ring method: Detroit's light-blob head finder picked up DC's pale walls instead of faces].
- 344: facebox_dc.py measures the disc of padded head cards (not the card). TILT per shot in bridge/tilt.json. Proposed: the facebox check runs in the cast gate, before packing (it found 5 clashes and 4 long cuts that dc13 shipped with).
- 346: handpos.py gives the mitten's world position from the arm card geometry; sheets are placed under the measured hand, and the S08 page position is taken from the reach peak.
- Gate v9 note (run thread): the fx_spark card read as a flat cream asterisk ("stray prop"). It's now a soft warm glow with four tapered rays plus four short diagonals, alpha fading out (dc14b). Proposed: FX cards are soft-edged; hard-edged flat bars read as props.
- Post skin protect (coordinator relay of Cape Cod cc5, Nov 23 07:20Z): the DC solver's saturation gains in dc13 were 0.8-1.5 (S11 1.5, S20 1.5, S03 1.3, S21 1.3), not 2.4 like Cape Cod. At 1.5 the rule-335 skin (218,200,182) goes to about (225,198,171), with B/R dropping 0.83 -> 0.76 [INFERRED from the grade formula]. Cape Cod's skin-hue cap (SKMAX 1.0) is now in post_dc.py for the dc14b post. dc13's post was already running with the old grade, which is acceptable for a fallback; noted.

## F14 (dc14b watch, Nov 23 11:20Z): plum ink came out VIOLET in the darker shots
- Measured on the dc14b 2K post: ink lines in S09 (print room, 27-29 s), S12 (mail room night, 41-43 s) and S13 (Sarah at night, 44-45 s) median (66-97, 11-27, 114-142), against the rule-341 target of about (46,28,54). Day shots stay in range (S04: 42,21,57).
- Cause: AgX renders the plum emission as a dark saturated violet (29,5,47). The post grade's dark lift (gamma 0.55 at night) and saturation gain then stretch it to vivid violet. The S13 purple wainscot goes neon the same way.
- Fix, post only, no re-render: post_dc.py vcap(), applied after finish(). Violet-hue (B>=R>G) pixels below luma 0.42 keep chroma <= 0.12 and sink toward the plum level, never below luma 0.12. The magenta dresses and the lit purple costume are outside the mask.
- Result on test frames: ink S04 (39,22,52), S09 (52,34,58), S12 (40,27,50), S13 (51,39,61). Sheet: dc14b_watch/full.jpg (left = dc14b, right = fix).
- Rule proposal for the loop docs: ink is sampled on the GRADED frame per shot (night shots included), and ink with B/R > 1.3 or chroma > 0.15 blocks.
- dc14c (14:03Z): the dc14b clips with the vcap post. On the graded 2 fps scan, violet pixels are 0 in every shot except S20 (the kid's purple shirt, a costume). The S13 wainscot is dark navy, not neon (dc14b_watch/dc14c_ink_check.jpg). Per-shot ink is in INK_dc14c.txt. Five verifiers are running.

## F15 (Nov 23 14:40Z): the five verifiers on dc14c. Reports are in verify/dc14c/
Criticals: visual 6, text 2, audio 3, payoff 2, shots 0.
FIXED IN POST/AUDIO -> dc14e (cloud post started 14:35Z, same dc14b clips):
- S21 violet ink: vcap now runs after the payoff blend and floor (it ran before them).
- Ending p98 0.83 -> hifloor target 0.92: test frames 0.862-0.874 after the vignette.
- Poster -6 RGB: truepost k 0.96 -> 1.0.
- Skin B/R after the grade (rule 355): the scene tint now skips skin, and clarity works on luminance only. Test frames are within 0.03 of raw in every shot (S01 0.83, S06 0.85, S16 0.85, S13 0.78 vs raw 0.81).
- Caption on a head (rule 344): the line moves per card when a face box meets it (1219 "and went" -> 0.666 H, 1990 "because" -> 0.802 H).
- Audio: the stop-time dip is removed (rule 342), hats are in the bed, SFX are cut to 14 hits = 12.1/min (rule 192), limiter 0.755 -> TP -2.1. bedcheck gap 17.8 dB, end +6.5 dB, no ducking.
RENDER-LEVEL (need dc15; post cannot fix):
- S11 president with a big bushy beard (rule 326a ban); the goatee and curled mustache are outside the six looks.
- S16 box shadow under the soldier (354b; the dc15 rig sets visible_shadow off).
- Rendered leg median 1.12 H < 1.15 (f1860 S19 soldier 0.74, f1920 S20 kid 0.83: camera crops and tables hide the legs).
- S19 stacked heads (345); S04/S09 two-shots flat in depth.
- S08/S01/S13 arms vanish against a near-ink dark wainscot: lighten the wainscot paint.
- Minor shots/text items: dc15_todo.md.

## F16 (Nov 23 20:35Z): two full DC renders back to back (dc15 then dc16) delayed Cape Cod
dc15 carried the dc14c verifier fixes and was on the GPU when the owner approved five new motion moves (16:49Z). I built dc16 with them and queued it straight after dc15, before dc15 had been verified, which pushed Cape Cod's cc6 back about 2 h. Proposed rule (coordinator wording): re-render only after verifiers find render-level criticals; batch new approvals into that round; never queue a second full render of one video ahead of another video's render. Loop-doc writer to add it to the rulebook.

## F17 (Nov 23 23:35Z): rule 336 body medians vs rule 345 high three-quarter group shots
dc16 visual verifier: rendered-frame medians torso 0.885 H, legs 1.095 H (floors 0.90 / 1.15). The shortfall comes only from the high-angle group shots (S19 crane landing pitch ~27 deg: legs 0.76-0.89 H; S20 ~26 deg: 0.86 H); the same rig measures inside the band in eye-level shots (S03, S04, S16) and castcheck is 18/18. A camera looking down foreshortens legs, so rule 345's "high three-quarter" and rule 336's rendered-frame medians pull against each other. Coordinator ruling (b): milder high angle. dc16b lowers S19 to ~17 deg and S20 to ~16 deg at the end, keeping depth staging (front figure big, back row smaller behind the table). Proposed for the schedule thread: state in 336 whether high-angle frames count toward the medians, or give 345 a pitch ceiling (about 18 deg) so both rules hold.
