# MANDATED LOOK CHECKS (owner order Nov 30 2026, 1:17 AM CT; rule 432). Every build must pass every line; a miss BLOCKS the pack (pre-render) or Gate 2 (post-render). Evidence tiers still print next to each number; where a number comes from one measurer the check is that the number is printed, within band, or the miss is explained in FINDINGS and fixed, never silently ignored.
Columns: rule | what is mandated | check | when | blocks
## A. Shot list (before modelling)  | blocks the pack
- 397/414: every scene has a beat type (day/lit/dark/storm) and the video a genre envelope (nocturnal 0.22-0.34 / daylight 0.38-0.62 / mixed 0.30-0.54). Missing = block.
- 398/415: every scene has a vignette class (daylight 0.70-0.90 / pool-iris 0.05-0.40 / open sea-sky 0.95-1.05).
- 399/413: ONE set-ink tier named (heavy comic / hybrid / 2.5D explainer / PBR).
- 400: 1-2 in-shot relights of 15-33 f, with frames.
- 402/422: 1-4 named 2D FX cards (flat inked, 2-4 px borders, 1-23 f); blasts/steam/sweat/debris are FX cards.
- 403/424: every number is a 3D prop; number-heavy story has one scale-breaking physical chart; hero props seen >= 1 s carry readable world text >= 24 px cap height; world type classes.
- 404/420: PBR or dark/storm build names one reflective hero surface (roughness 0.04-0.12).
- 405/423: 1-2 easter eggs per act; PROP_STATE and ORIGIN_PROPS columns.
- 408/416/417: hook type (flip >= 25 px/f or state shock inside 0.5-3.0 s), edit mode (CLASSIC FLOW / MODERN ESCALATION), portals + POV dives + relights >= 2 per 60 s, and one portal/occluder archetype not used in an earlier video (418).
- 419/421: at most 2 prop macros; every locked hold of 2-6 s names its reason (data / wide walk-off / split screen).
- 410/411/412/429/430/433: each approved look is USED in the video or listed "not needed" with the reason (431). Not using one because its gate is unfinished is not allowed.
- 425: first physical action has a transient within 3 f.
## B. Pre-render probes on the built blend  | blocks the render
- Shadows-only probe + indoor/outdoor shadow system per scene (410/429); shaded cast sheet beside Rick #21-#25 (411, 330); tall-build sheet + BODY336 (412); gag-card preview (430, never holds once its own probe passes).
- rigcheck 0 faults, existing probes (headover, occprobe, signcut, headedge) unchanged.
## C. Post-render, Gate 2  | blocks Gate 2
- Tone line per scene vs beat type and genre envelope; faces in dark beats p98 >= 0.85; skin limits 355/369 on every non-gag frame.
- Vignette per scene vs its class; darkest 1-second stretch printed.
- kineticcheck line (385 floors unchanged) incl. hook type, portal/dive/relight count; edit mode confirmed; holds checked (421).
- Reflective surface, relights, FX cards, easter eggs, prop-state changes each verified on frames by a verifier who did not build the video; each verifier NO listed with timestamp.
- Medium-shot heads 15-36 % W (406); close-ups 35-75 %.
- Reference lines of 426 printed (lookcheck.py; the first build thread after Nov 30 CODES it: lap.py value per tier, 120 px ratio, tritan share, B/R > 250 share, caption plate WCAG 1080/360). Printed lines are mandatory; their values are references, not pass/fail, because Rick himself breaks the proposed limits.
## D. FORMERLY OUT, NOW REQUIRED (rule 434, owner order Nov 30 1:28 AM CT: everything Antigravity found is required)
- Detail gate lap_var_1080: PBR >= 600, storybook / heavy comic >= 700, explainer >= 300, organic >= 75, plus Sobel per tier (tool spotcheck/lap1080.py). Our Barcelona 431 and Nuremberg 379 would FAIL today.
- Kinetic: 385 floors AND moving >= 80 %, p90 >= 10 px/f, fast >= 1.5 %, a 40-356 px/f whip or portal every 15 s; stricter wins.
- Codec: GOP <= 15 f (or VP9 all-intra), red emissive HSV S <= 0.88, red Cr p90 <= 6.0, B or R > 250 share <= 8 %.
- Captions: 186 stroke + shadow, plus a 25-35 % scrim when the plate is bright and stroke < 5 px; 360 px plate WCAG >= 3.0.
- Foreground bokeh: at least one OTS or close-up shot per video, cap 25 % of shots.
- Measured numbers are hard fails: character ink 4-8 / 8-20 px, set ink per tier, tier per Rick's table.
- 426 lines are gates: lap_120 / lap_1080 >= 1.5, tritan <= 8.0 %, protan / deutan <= 6.5 %, safe zones, relative pause detector.
- H6 pale rim approved (433).
## E. STILL OUT, owner-rule conflict, on one card to the owner
- Bed dips of 20-26 dB under VO pauses and >= 15 dB swing on every beat pause: contradicts 396a and the owner's no-pumping brief. 396a stands until he answers.
## F. PACING TARGETS = THE HIGH-ACTIVITY END OF EVERY RANGE (owner standing rule Nov 30 1:30 AM CT; rule 435), blocking at shot list and Gate 2
State change every 1.6 s; holds <= 1.0 s (2.0 s only for reading, wide walk-off, split screen); dissolves 5-8 f, whips 10-12 f, portals 6-10 f at 250-360 px/f; escalation edit 8 hard cuts after ~25 s, classic 2; moving >= 90 % of frames, fast 20-25 %, p90 >= 30 px/f (floors 8 % / 18 / 10 stay as floors); hook flip >= 40 px/f or shock inside 1.5 s; portals + dives + relights >= 3 per 60 s, 2 relights, 2 macros, 4 FX cards; caption swap 0 f, whoosh lead 100-180 ms, transient within 1 f. Legibility floors stay: VO 3.4-4.1 w/s, caption >= 6 f, reaction face >= 8 f, rule 54, poster fully visible.
## G. SCRIPT, VOICE AND LIMB CHECKS FROM THE DEC 3 2026 STUDY (rules 449-469), blocking at SCRIPT_GATE / VO_PACE / pre-pack
Script: template named (A-D), doubter only where Template A, "You see," slot A / B / omitted with percent, 45-65 s, 160-245 words, sentence median 11-16, >= 2 micro-punches, <= 32 words, FK 3.5-6, >= 25 % hinge openers, <= 1 name, 1-4 numbers, ending within 1.2 s of the last word. Voice: pace 3.35-4.08 raw (target 3.55-3.75), no gap over 600 ms, 30-65 pauses >= 150 ms, p5-p95 F0 span >= 15 st (target 18-23), opener transient <= 60 ms with z >= 10, pause pocket 8-12 dB under VO p75. Limbs: row 29 / limbcheck_v2.py (active floor, sagitta, asymmetry, distal lag, handoff and blinks); ones at 30 fps; smear 2-3 f (max 4).
## H. LIMBS ON ONES (owner MUST Dec 3 2026, rule 470)
Every limb moves every frame at 30 fps; 2s only inside shot-list POP_GAG_2S spans (max 2 per 60 s, <= 12 f); limbcheck_v2.py STEP_REPEAT_AUDIT must show zero FAIL; Bezier / spline interpolation, frame step 1; Gate 2 prints "LIMBS ON ONES: N of N PASS".
## I. 2D/3D MIX, LIMBS, AUDIO AND PROPS FROM THE DEC 3-4 2026 STUDY (rules 481-495, 504-509; guide v1.56-v1.59)
BLOCKING: arm length <= 0.36 x body height for every character in every shot, no rubber-hose stretch (504); mitten over the held edge, held object keyed to the mitten tips, no hovering hands (505, owner 497); propcheck AABB = 0 (499, owner). PRINT-ONLY until coded, still reported at Gate 2: card-in-depth/billboard/steep-pitch behaviour (481, 482, 493), prop split and prop-count per shot (483, 484, 509), shadow tier per scene and flat-card shear (486, 491, 494), live lighting on cards (495), tier-matched backdrop (485, 490), distance-scaled ink with 0 px PBR props (492), loudness / bed / SFX layers (508). Guidance grade (single analyst); owner-taste rules 472-477 and 496-503 win.
