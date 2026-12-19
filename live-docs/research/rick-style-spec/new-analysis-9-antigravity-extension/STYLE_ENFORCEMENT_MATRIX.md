# STYLE ENFORCEMENT MATRIX (owner order Nov 30 2026, 1:31 AM CT; rule 436)
Owner: "the graphical elements that Antigravity derived from its research (texture, color gradients, etc etc etc) MUST BE MANDATED AND ENFORCED." This is what he will judge first in the style frames.
Covers BOTH Antigravity runs (Nov 27 visual sweep, rules 397-412; Nov 29 extension, 413-430, 433). Every row is BLOCKING. Check type M = measured number (script, hard fail), V = frame-level verifier question answered PASS/FAIL with a frame number, S = style-frame sheet line beside 2+ Rick frames (rule 330). Every row has an S line; M rows also have a script; rows with no honest number have V.
Style-frame sheet = REFERENCE_SHEETS/STYLE_FRAMES.md + PNGs: for each row, our frame next to Rick frame ids named in the rule, PASS/FAIL, our measured value (M) or the verifier's one-line reason (V). A FAIL is fixed in the build, never waived and never moved to "later".

| # | Graphic element | Rule | Required look | Type | Check / numbers |
|---|---|---|---|---|---|
| 1 | Tone envelope by genre | 414/397 | nocturnal 0.22-0.34, daylight 0.38-0.62, mixed 0.30-0.54 whole-video luma; day beats 0.40-0.65, dark beats 0.12-0.30 | M | rick-spec metrics.py / tone.py per scene, hard fail outside band |
| 2 | Chromatic black floor | 397e | darkest values tinted indigo/plum/umber, never #000000 | M | p0.5 pixel hue/chroma on dark beats; neutral black = fail |
| 3 | Saturation | 397d | mean 0.29-0.66, median 0.46 | M | metrics.py |
| 4 | Colour gradients: sky and ambient | 397, 400, 414 | saturated sky gradient (zenith to horizon hue shift), ambient tinted per beat; no flat single-colour sky | M+S | sky strip top vs horizon: hue shift >= 15 deg or luma step >= 0.10 on exterior shots; sheet shows sky strip |
| 5 | Vignette | 398/415 | daylight corner/centre 0.70-0.90, lit pool/iris 0.05-0.40, open sea/sky 0.95-1.05 | M | corner/centre ratio per scene against its named class |
| 6 | In-shot relights | 400 | 1-2 per video, 15-33 f, sky/ambient -40..+60 %, hero lights stay hot | M | luma curve over the named frames |
| 7 | Set-ink tier | 399/413 | ONE tier named (heavy comic 2-7 px / hybrid 2-4 px hero props / 2.5D explainer / PBR 0 px with normal-bump), ink 0 px past midground | M+S | Sobel/ink width per tier (rule 434 numbers), tier named in shot list |
| 8 | Surface texture / detail | 399, 413, 434 | wood grain, brick seams, fabric weave, gravel, mortar present; whole-frame detail lap_var_1080: PBR 600, inked 700, explainer 300, organic 75 | M | render/detail_metrics.py (lap1080); ours Barcelona 431 and Nuremberg 379 would FAIL, add texture |
| 9 | Costume texture | 411c | each hero has plaid/quilt/corduroy/rivets inside the sprite | V+S | verifier names the pattern and frame; sheet crop at 2x |
| 10 | Character shading | 411a | torso cylinder falloff 10-15 % luminance or 2-tone cel crescent; heads flat cream | M+S | luma across torso card; head stays #f9f4f1-#fffefc |
| 11 | Rim light on characters | 411b | directional 1-2 px rim, tinted by environment | V+S | verifier: rim on lit side, colour matches key |
| 12 | Pale sticker rim | 433 | 2-4 px #f5f0e8 class light-wrap in busy/dark rooms, even, survives 120 px | V+S | 120 px thumbnail check, no halo in hair gaps or on poster |
| 13 | Directional cast shadow outdoors | 410 | ONE crisp directional silhouette shadow, no blob | M+V | shadowcheck.py + verifier |
| 14 | Indoor window/lamp light and shadow | 429 | one directional shadow from visible source, window light shape on floor/wall | M+V | shadowcheck.py + verifier |
| 15 | Specular and bloom | 404/420 | low roughness 0.08-0.22 (reflective hero 0.04-0.12), real p98 spikes 0.93-1.0, emissive halo | M | p98 per scene, roughness value in blend, one reflective hero surface named |
| 16 | Foreground bokeh and macro DOF | 401/419 | >= 1 foreground-bokeh shot (cap 25 % of shots, sigma 6-14 px at 1080), <= 2 prop macros f/1.4-2.0 | M+V | blur sigma on foreground band, count |
| 17 | 2D FX overlays | 402/422 | 1-4 flat stepped-colour FX cards, 2-3 px dark borders, 1-23 f, no volumetric smoke | V+S | verifier per card; sheet beside Rick frames named in rule 402 |
| 18 | Comic colour floods, hue swaps, rubber limbs | 430 | named 2-4 s FX cards, max 2 per video, never from the grade or in speaking shots | V+S | 355/369 skin limits still pass outside the card |
| 19 | Skin and warm colour protection | 355/369 | grade never recolours skin | M | existing check |
| 20 | Diegetic data and world text | 403/424 | numbers are 3D props, world text >= 24 px cap height, scale-breaking chart when story is a number | V+S | verifier per number beat |
| 21 | Taller build, head size | 406/412 | medium-shot heads 15-30 % of width, upright 3.7-4.05 H | M | rigcheck |
| 22 | Prop state log, easter eggs | 405/423 | 1-2 persistent props per act, PROP_STATE column | V | verifier compares act frames |
| 23 | Encode and colour fidelity | 434 | GOP <= 15 f, red Cr p90 <= 6.0, B/R > 250 <= 8 % | M | ffprobe + metric script |
| 24 | Caption scrim | 434 | 25-35 % scrim when plate bright and stroke < 5 px, 360 px WCAG >= 3.0 | M | contrast script |
| 25 | Print lines | 426/434 | thumb 1.5, tritan 8 %, protan/deutan 6.5 % | M | lookcheck.py lines (a, b, c, d, g) |
| 26 | Palette and hue family | 397, 413 tiers | each scene named palette (3-5 hex swatches taken from the Rick reference frame for that beat type), dominant hues within +-20 deg | M+S | k-means swatches on our frame vs the Rick frame swatches, hue distance <= 20 deg |
| 27 | Grain and surface noise | 413/399 | tier-matched: explainer smooth low noise, PBR fine film grain 0.5-1.5 % luma sigma on dark beats, inked none | M | luma noise sigma in flat patches, per tier band |
| 28 | Limb freedom (noodle limbs) | 438/430 | curved tube arms and legs, no fixed elbow, 12-15 px at 1080, mitten hands no fingers, ghost smear 1-4 f on fast limbs, comic-beat stretch/smear gags from Rick #28 #01 #06 #22 | M+V+S | curvature of limb centreline (not straight), width 12-15 px, zero fingers; verifier names the gag frame; sheet beside 2+ Rick frames |

Rows 4, 26, 27 are the graphic terms the owner named (colour gradients, palettes, texture/grain). Their numeric bands are INFERRED from the Antigravity frames plus Claude measurement and are printed with the evidence tier; the numbers are blocking anyway (rule 436) and Claude re-measures them on Rick frames the first time a builder runs them, then writes the measured band back through the doc loop.
Vocabulary: any term in VOCABULARY.md (+66 extension terms, the Nov 27 sweep terms) that names a visual look and has no row above gets a V line on the style-frame sheet by the builder; term-coverage list at evidence/TERM_COVERAGE.md.
Owner-facing report line (Gate 2 and style-frame hand-off): "STYLE: N of 28 rows PASS, FAIL list: ...". Zero FAIL to hand off.

UPDATE Nov 30 3:10 AM CT (rule 438): row 28 added after the owner order to include Antigravity's limb-freedom findings in every render; matrix is 28 rows. The owner also said he accepts nothing until passes are maximised; iterate on lookcheck until FAILs are gone before showing style frames.

UPDATE Dec 3 2026 (rules 461-468, Antigravity scripts and limbs study): row 29 added, matrix is now 29 rows. | 29 | Limb continuity (Sublayer 1 floor) | 461-468 | >= 95 % of frame pairs > 1.0 px/f per active character, unflagged freeze <= 3 f (MOTIVATED_FREEZE named in shot list, <= 22 f), bend >= 10 degrees / sagitta >= 6 %, forearm lag +1..+3 f on sweeps > 15 px/f, hand clearance >= 2 f on trades, blink gap 12-60 f | M+V | limbcheck_v2.py (spec in new-analysis-10-antigravity-scripts-limbs/BLENDER_LIMB_RECIPES.md section 3), verifier names MOTIVATED_FREEZE frames; reference LIMB_STATS.csv |
Owner-facing report line becomes "STYLE: N of 29 rows PASS". Script-side checks (rules 450-459) live in SCRIPT_GATE.md and VO_PACE.txt, not in this matrix.
UPDATE Dec 3 2026 04:45Z (rule 470): row 29 now also requires STEP_REPEAT_AUDIT = 0 unflagged identical consecutive limb frames; POP_GAG_2S spans listed, <= 2 per 60 s, <= 12 f each. Owner MUST.

UPDATE Dec 4 2026 (rules 481-495 and 504-509, Antigravity T001-T003 and T005): rows 30-33 added, matrix is now 33 rows. | 30 | Card in the depth buffer and billboard limits | 481, 482, 489, 493, 495 | cards placed at world coordinates (occluded, reflected, lit by 3D lamps); billboard to camera through ~60 deg yaw, pitch > 60 deg = uncut with foreshortening body, 1-frame snap or 6-10 f dissolve to top-down sprite; no card edge ever visible; print-only until coded | 31 | Prop split and density | 483, 484, 499, 509 | rigid/reflective/hero/held props are 3D, thin flat items and VFX are inked cards; 3D props in front of and behind cards; ~20 distinct 3D prop classes per video, wide 6-9 / medium 4-6 / close 1-2 per shot; propcheck AABB 0 (blocking, owner rule 499) | 32 | Arm length and grip | 504, 505, 497 | every arm <= 0.36 x body height (rest ~0.30, reach ~0.27), no rubber-hose stretch; mitten drawn over the held edge, held object rigid and keyed to the mitten tips; blocking (supports owner rule 497) | 33 | Audio mix and SFX layers | 496, 508 | -14 to -16 LUFS, true peak <= -1.5 dBFS, bed continuous ~-21 dB under VO (never silent), explosions 3-4 layers with 1.1-1.8 s tail and +1.2-1.9 dB over VO RMS, ~18-32 SFX hits per 60 s; print-only
Owner-facing report line becomes "STYLE: N of 33 rows PASS" (rows 30, 31 print-only except propcheck; 33 print-only).

UPDATE Dec 5 2026 (owner 23:29Z, rules 547-558, Rick characters are the standard): rows 34-36 added, matrix is now 36 rows.
| 34 | Cast = traced Rick characters (cast.json rick + rick_src on every role; cast gate sheet beside source frames) | 547, 548, 554, 555, 557 |
| 35 | Faces traced, BOTH brows (tools_round7/audit.py 0 MISSING); facial hair locked to the mouth | 549, 550 |
| 36 | Rubber-hose arms ARM3 + ARM3_ARC, armcheck 0 faults every shot; lib.alive on every character | 551, 552, 553 |
Owner-facing report line becomes "STYLE: N of 36 rows PASS". Rows 34-36 are blocking.
