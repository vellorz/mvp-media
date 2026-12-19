# RENDER_SPEC_v1.8 (adds to v1.7 in new-analysis-8-antigravity-visual; where they differ, v1.8 wins) 2026-11-29
Source: Antigravity extension run on 33 Rick shorts (#01-#33, evidence/), checked by Claude with its own measurers (spotcheck/: tone.py on the 9 new videos, kin2_lowmem.py on 9, lap.py on 10 Rick and 3 of our renders, six hand-viewed frames). Rules 413-428 in RULES_CONSOLIDATED.md; gap report entry AD; guide v1.40 (sections dg-dn). Status words as v1.5. Tone and vignette values are two-measurer; everything else GUIDANCE or UNCERTAIN as printed.
## Core findings (carried in every doc)
1. SCENE TIME and kinetic budget unchanged (385 floors stand; fast-share numbers are measurer-dependent, 427a). 2. MUSIC unchanged (396a / 396b; no bed ducking, 427d). 3. LOOK: tone is genre-dependent: nocturnal / space videos mean 0.22-0.34, daylight / explainer videos 0.38-0.62 (rule 414); our own recent renders are all day-mode.
## A. Grade (changes to v1.7 A)
- Whole-video luma mean: nocturnal / space 0.22-0.34 (p2 >= 0.004), daylight / explainer 0.38-0.62 (p2 >= 0.08), mixed 0.30-0.54. p98 <= 0.985. Everything else in v1.7 A stands (day beats 0.40-0.65, dark beats 0.12-0.30 with face p98 >= 0.85, chromatic black floor).
- Vignette: pool / iris / porthole / spotlight 0.05-0.40, daylight 0.70-0.90, open bright sea or sky 0.95-1.05 (415).
## B. Sets and surfaces (changes to v1.7 B)
- Ink tiers: heavy comic, hybrid, 2.5D EXPLAINER (new), PBR; one per video (413).
- One low-roughness (0.04-0.12) reflective hero surface in every PBR or dark / storm build (420).
- Blasts, smoke, sweat, steam, debris as flat inked 2-3 px sprites unless a PBR war diorama (422).
- Quantities as scale-breaking physical charts when the story is about a number; readable world text on every hero prop or room seen >= 1 s, >= 24 px cap height at 1080 (424).
## C. Camera and optics (changes to v1.7 C)
- Hook = scale / POV flip >= 25 px/f (40 for whips) OR a state shock inside 0.5-3.0 s (416).
- Edit mode named per video: CLASSIC FLOW (0-2 hard cuts) or MODERN ESCALATION (5-8 hard 1 f cuts, none before about 25 s) (417).
- Portal Z-extractions 10-15 f may peak 250-360 px/f, exempt from the 393 pop-jump fault when >= 3 consecutive frames track one way; one new portal / occluder archetype per video (418).
- Prop macro f/1.4-2.0, <= 2 per video, <= 12 deg Dutch roll, prop razor sharp, never on a face (419).
- Locked holds of 2-6 s only for reading data, wide walk-offs, live split screens; else <= 1.5 s (421).
## D. Story and continuity
- Shot list columns PROP_STATE and ORIGIN_PROPS (423). First physical action carries a transient within 3 f and 100 ms of word 1 (425).
## E. Scorecard additions (print only, 426; not yet coded)
Whole-frame detail (lap.py) per tier beside Rick's tier medians; 120 px thumbnail ratio; tritan shift; blue / red > 250 share; caption plate WCAG at 1080 and 360 px. Rule 307's patch test stays the only detail gate.
## F. Blender recipe appendix (INFERRED node values, MEASURED pixel targets): BLENDER_RECIPES_antigravity_INFERRED.md in this folder
24 recipes (Antigravity counts 25): asymmetric contour by light dot (1.1), pale light-wrap compositor (1.2, held H6), material-tiered cutout (1.3), ink-tier collections (1.4-1.6), proxy shadow (1.7, indoor use held H4), gobo and god-ray cones (2.1), keyframed dimming (2.2), nocturnal indigo-amber rig (2.3), screen bounce area light (2.4), panic flood (2.5, held H5), mirror-wet puddle (3.1), magnifier lens IOR 1.2 (3.2), blade and cabin glass ghost (3.3), thermal / X-ray / spline shaders (3.4), 2D comic blast icospheres (3.5), blueprint and FLIR (3.6), voxel pastiche (3.7), macro f/1.4-2.0 (4.1), nested portal rig up to 356 px/f (4.2), localized glare plus AgX guard (4.3), caption legibility (4.4, scrim NOT adopted), geometry-node arrays (4.5). Use as starting points only; a recipe that touches a held item (H4, H5, H6) stays out until the owner answers.
## G. HELD for the owner (not in builds): H4 indoor directional shadows / window light on characters; H5 comic colour floods, face hue swaps, noodle-limb stretch as named FX cards; H6 pale sticker rim variant. H1-H3 stay approved and gated (410-412).
## H. MANDATED (owner order Nov 30 2026, rule 432): sections A-F above and rules 397-406, 408, 410-425, 429-431 are BLOCKING, not guidance. The check list is MANDATED_LOOK_CHECKS.md. Section G's held items are now answered: H4 and H5 approved (429, 430), H6 not approved.


## v1.9 ADDENDUM (Dec 3 2026): scripts, voice and free limbs (rules 449-471; v1.8 above unchanged)
SCRIPT_GATE (before VO): name the template (A-D, SCRIPT_WRITING_RECIPES.md); doubter beat only in Template A (8-15 s; a miss is flagged yellow to the owner, not a fail); "You see," in slot A (3.7-14.3 % of the script) or B (64-87 %) or omitted; 45-65 s, 160-245 words, sentence median 11-16 (max 32), at least 2 micro-punches (1-5 words), Flesch-Kincaid 3.5-6, at least 25 % hinge openers (and, so, but, then, "The next morning"), at most 1 name, 1-4 numbers; ending within 1.2 s of the last word; poster kept as MVP brand insertion.
VO_PACE (right after recording): raw pace 3.35-4.08 words/s (target 3.55-3.75), no gap over 600 ms, 30-65 pauses of 150 ms or more, p5-p95 F0 span at least 15 st (target 18-23), opener SFX transient within 60 ms, bed pocket 8-12 dB under VO p75, never trust raw json3 end times.
LIMBS (owner MUST, rule 470): every limb, hand, head, torso and turn is keyed and rendered on ones at 30 fps; Bezier or spline, frame step 1; twos only inside shot-list POP_GAG_2S spans (script line + Rick example named, max 2 per 60 s, each 12 f or less); always-moving floor at least 95 % of frame pairs above 1 px/f, unflagged freeze at most 3 f (MOTIVATED_FREEZE named in the shot list, 22 f or less); catalogue combos are beat anchors blended with spline plus noise drift (0.015-0.025 rad); forearm/prop lag +1..+3 f, settles 2-6 f, smear 2-3 f (max 4); planted feet with live hips (+-1-2 px); head leads, torso and limbs follow (speech-locked lead-lag); baton-relay prop handoffs. Checks: limbcheck_v2.py (spec BLENDER_LIMB_RECIPES.md section 3) incl. STEP_REPEAT_AUDIT, matrix row 29, Gate 2 line "LIMBS ON ONES: N of N PASS, POP_GAG_2S spans: list" and "STYLE: N of 29 rows PASS". Read new-analysis-10-antigravity-scripts-limbs/README_FIRST.md and the recipe files before writing, recording or animating.


## v2.0 ADDENDUM (Dec 4 2026): 2D/3D mix, limbs, audio, props (rules 481-495 and 504-509; v1.9 above unchanged)
Source: new-analysis-12-antigravity-2d3d-mix/ (README_FIRST.md, T001-T003, T005 results, RULES_*_APPENDED.md). Guidance grade except where the matrix marks BLOCKING.
CHARACTERS: flat cards at world coordinates inside the 3D depth buffer (481); camera-facing through ~60 deg orbit, steep crane = head billboard + foreshortening body, 1-frame snap or 6-10 f dissolve to a top-down sprite (482, 493); cards are lit live by lamps, no sprite swap for lighting (495); against walls keep >= 0.4 m clearance instead of yaw-lock (489).
SET / BACKDROP / PROPS: true 3D set; backdrop 2D plate for storybook/coastal, 3D distant geometry + fog + dome for urban/valley/space (485, 490); props 75-80 % 3D mesh (rigid/reflective/hero/held), 20-25 % inked 2D cards (thin flat items, VFX), ~20 distinct 3D prop classes per video, wide 6-9 / medium 4-6 / close 1-2 per shot, 3-6 small props in focal zones, floor lanes open (483, 484, 509); PBR props carry 0 px ink (492).
SHADOWS / OPTICS: per scene either blob under feet or the card's flat silhouette sheared by each light (one shadow per light), never both on one character (486, 491, 494); physical DOF from true focus distance (487).
LIMBS: arm length <= 0.36 x body height (rest ~0.30, reach ~0.27), never stretched (504); one fingerless mitten, hand-over-object, rigid held object (505); dialogue 0-1.5 key poses/s, gestures 1.5-3.0/s, all on ones, no smear (506); tug recipe in rule 507.
AUDIO: -14 to -16 LUFS, continuous bed ~-21 dB under VO, explosions 3-4 layers, ~24 SFX hits per 60 s, dynamite fuse hiss then dip then pop then boom (508).

---
NOTE 2026-12-06 (rules 559-572, owner approved): where this sheet conflicts with 559-572, the new rules win: tone envelopes and "p98 <= 0.985" (line 6) are replaced by 561/563 (luma 0.51-0.69 aiming ~0.53, p98 >= 0.98, whites clip, Standard + Medium High Contrast); kinetic floors (385, 427a) by 565; "~24 SFX hits per 60 s" and "bed ~-21 dB under VO" by 571 (6.5-8 strong hits per 10 s; voice 17.4-21.4 dB over bed on the stem probe); captions by 567; joins by 564; detail gates (307 patch test) by 560. Read RULES_559-572.md and rule 572 first.
