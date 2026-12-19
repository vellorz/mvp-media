# 02 CAST, FACES, COSTUMES, BODIES (playbook section, Dec 16 2026)

Heads read: mvp-media `claude/project-thread-ygfz4h` b8acd5c (faces, costumes, body), `5kt6vs` a4ef81c (Reykjavik build rvk7), `tkrtgf` b033b0e (rulebook), `7vfm7p` 7213afa (motion; facelock). Short names below mean those branches. HW = head width.

## 1. Build order (do the steps in this order)

**S1. Cast one traced Rick character per role (rules 547, 548, 604(i)).**
- In: the script's role list. Check `tegld4`/`ygfz4h` render-test/rvk3/CHARACTERS.md (119 Rick designs), then rick_outfits.json and rick_char_traces.json (19 traced ids: boater, office, oldrail, railman, police, glassesguy, tophat, bandana, suitguy, bunmum, brownbob, blondbun, cateye, greyglasses, blackglasses, pigtails, lavkid, capboy, headband).
- Do: reuse a traced id first. Carry the role the way Rick does, by outfit and hat (cap = official, bowler = boss or clerk, bandana = sailor). In cast.json every role gets `"rick": "<id>"`, `"rick_src": "#NN"` and `"body"` (short, tall, round or kid; the costumes16/roles/body16.py BODY16 table overrides).
- A role-correct swap goes through costumes16/roles/role16.py, the way postman = Rick police build with the police marks removed and a satchel added (INFERRED, owner yes/no).
- **Never recolour a non-police Rick character into police**, and no post step recolours clothing (604(i)).
- Out: cast.json.
- Gate: every role has rick and rick_src. No two on-screen characters in a scene share a Rick id (554). PASS/FAIL.
- Note: rvk7/cast.json still has priest, emperor and tsar with no rick id. They FAIL if cast.

**S2. Trace any new character (only if S1 has no fit).**
- Do: trace from his frame with rick_chars/hand.json and handtrace.py. Use roitrace.py only on a clean outline.
- Sample the colours from the frame. Log the video and second in rick_src. Add the character to both json files in the same run (548, 334).
- Gate: the S6 owner sheet.

**S3. Generate cards in the fixed load order (ygfz4h gap-audit/kit/face2/rigsheet/gentex.py and genall.py).**
- Order, from genall and gentex: `faces152.apply` > `hat3d_rick.strip` > `role16` > [STYLE16=1: `sil16` > `shade16` > `fabric16` > `details16` > `legink16` > `bean16` (BEAN16=1) > `view16`] > `body16` > `hair16` (HAIR16=1) > `glasses16` > `face2` > `fh16` (force) > `turn16` > **`depth16` LAST** (it must see the final colours; HAIR16R=1 flat hair is the default at bbd03a69+).
- Commands:
  - `python3 genall.py OUTDIR kind1,kind2` writes every face key as `<kind>_h_<key>.png`.
  - `python3 gentex.py KIND F,L2` (env HAT3D=1 STYLE16=1) writes the body, arm and face cards.
  - `rigsheet/bodycards16.py` writes the body cards. It SKIPS existing files: delete a file to regenerate it.
- Out: face cards like render-test/rvk3/face2cards (8,680 cards; 14 kinds; 85 face keys per full kind, F/L1-3/R1-3) and body cards like render-test/rvk3/bodycards16b (bean, plus btopqL/qR/back turn cards f088cfa0, legs16 stance cards e6a51077, walk legs blegswk* = walkcards16).
- **Never overwrite approved cards.** Their brows (.040) and black eye cores (eyek16, 3106f7c0) live only in the files. Composite any regeneration onto them (AU.31 lesson).

**S4. Face QA on the final cards.**
- Command: `python3 gap-audit/kit/face2/qa.py OUTDIR F|L2|R2 char1,...` (all costume layers on).
- Gate (636b): 0 EMPTY, hidden, stray, touch or edge faults at F, L2 and R2 for every cast member. Both brows are visible (549). The face sheet is looked at full size. FAIL = no render.

**S5. Rig sheet with whole characters beside Rick (rules 329, 330, 554, 691).**
- Commands:
  - `blender -b -P rigsheet/rig.py -- KIND key@F,key@L2 OUTDIR 420` (HAT3D=1 runs hat3d_rick.post).
  - `rigsheet/sheet.py OUT KIND OUTDIR` lays out Rick crop | ours F | ours L2.
- The sheet shows each character WHOLE (head, torso, both arms, mittens, both legs) at final ink and colour, in a stand pose and one scene pose, beside 2+ Rick full-body frames and its rick_src frame.
- Gates:
  - Missing-limb check on the .blend: the parts head, torso, arm_L/R, hand_L/R and leg_L/R exist, are parented and are render-visible.
  - Measure on the RENDERED rig, never on the card px: torso/HW short .64 / regular .72 / round .89 / kid ~.60; chin-to-bottom .90-.96 HW; legs 1.1-1.2 HW at ±0.30 of the half-width; leg tube ~.05 HW.
  - Also: hair or hat, facial hair, glasses, outfit colour within ±10 % of the sampled hex, details, armcheck 0.
  - Any FAIL means redraw. Record PASS in CAST_SHEET_CHECK.md.

**S6. Owner YES/NO sheet, for any NEW face, hair, facial hair, hat or costume only.**
- Already approved, so skip them: every pilot face and costume (Dec 9 rounds 1-3), the bean body (Dec 10 02:39Z; v3 shape Dec 14 21:31Z), black eye cores (Dec 14 22:29Z), flat hair (Dec 15 20:56Z, bbd03a69), and the owner likes Rick's facial hair.
- For a new item:
  - Make a rule-330 sheet (ours on the left, 2+ Rick frames of the same item on the right, a PASS/FAIL checklist).
  - Post an owner decision card with one YES/NO row per item, the way round 2 was posted (7 YES / 14 NO).
  - NO means redraw and re-card. A banned item is never re-added under a new name (334c).
  - Add each YES item to the library: commit it and list it as NEW on the review page.
  - Brow thickening (EYEK_BROW=1) still needs its own yes.

**S7. Blend side: faces, bodies, hats, in chain order (5kt6vs render-test/rvk7/chain_rvk7n.bat).**
- Env: FACEDIR=face2cards, LOOKDIR=look16, BODYDIR=bodycards16b, BEAN16=1, KIDS=<kid insts>, C16, C16HATS, CASTJSON.
- Steps:
  1. `rvk7faces.py -- OUT.blend` swaps the cards by file name, drops the old _hat70 trees, and runs hat3d_rick.post with HATFS=0. With BEAN16=1 it drops the body16 SH shoulder scale.
  2. `beanpass.py` runs bean16.post(body_of), then kidpost when KIDS is set (Rick kids = adult bean rows, whole kid ×.72).
  3. `csoff.py` hides the CS_ shadow planes.
  4. Motion passes.
  5. `listenpass`, then `reactpass` (after pairturn, before eyeline and turnpass).
  6. `turnpass.py` (after every pass that keys face drawings, before headpass; MINHOLD 3).
  7. `HP_MODE=drift headpass.py` (drift + headroll + posetilt).
  8. `mitt16`.
  9. Sets passes.
  10. `skinside.py` (SK_E .88, SK_G .22, BP_E 1.1).
  11. `costumes16/hats/hat3d_rick.py -- X STREAK`.
  12. `costumes16/shade/bodypass.py`.
  13. `nofs.py` with INKSH_AUTO=1 (inkshadow, auto side and head-sized px).
  14. **`HP_MODE=fit headpass.py` as the LAST motion pass**, then clipgate.
- Gates:
  - BEANPASS_OK, SKINSIDE_OK and HEADPASS_OK are printed.
  - clipgate BOB: head bob ≤ 0.10 HW p-p, and no character bobs more than 3× the shot median.
  - SHADOWCARD: 0.
  - 0 hat leaks.
- **The v10 chain archives ygfz4h bbe12c42, which is OLDER than flat hair bbd03a69.** Archive bbd03a69 or later (b8acd5c).

**S8. Face motion keys.**
- Use `face2/facemotion.plan(beats, f0, f1, words=[(on, off, stressed, talking)])`. Set talking=False for narration, asides and the "...and says," tag (rule 635).
- Mouths are closed except on the speaker's own spoken line. The mouth opens +2 f after the first word; listeners stay shut.
- Talk drawings: on ones or twos, 4-6 drawings, no A-B-A-B.
- Blinks: about 0.95 lid closures/s, drawn half 1 / closed 2 / half 1.
- Expression swaps: 70 % under a blink, 20 % a drawn morph over 5-10 f, 10 % a pop on a stressed word.
- No drawing holds over 2 s without a blink or head drift.
- Turns are a 1-frame drawing swap, head and body on the same frame (turnpass).
- Mouths sit off-centre toward the lean or look (333/333a; use turn 0.3-0.8 with mouth_side; choose smile vs smile_3q to match the head angle).
- Gate (332 face-use counter):
  - ≥14 distinct faces per video.
  - ≥4 per featured character.
  - ≥5 distinct in any 12 s.
  - No face except blink or deadpan over 25 % of screen time.
  - Fail the pack if any of these is missed.

**S9. Skin and outline gates on GRADED frames (rules 355, 479).**
- Skin pixels (hue 2-42°, sat < .40, val > .50) get a saturation gain ≤ 1.0.
- Face medians must hold G/R .92 / B/R .86 within .04, and move no more than .04 against the raw clip.
- The 3 px band outside the ink must be no more than 8 % luma lighter than the adjacent background (no white rim).
- Any FAIL blocks.

**S10. Only if an AI video generator is used (the Dec 15 pivot).**
- `blender -b X.blend -P render-test/rvk7/facelock.py -- KF_FRAMES.json KF_POSE.json OUTDIR OUT.blend` (7vfm7p, env SHOTS, AVOID=blink). This gives ONE expression per character per clip; faces change only at a clip cut.
- After generation, write the boxes with `blender -b X.blend -P gap-audit/kit/face2/drift/kf_export.py -- SHOT F0 F1 chars.json`, then run `python3 facedrift.py`.
- Gate: exit 0. FAIL if PAL > 10 dE, SSIM < .45, INK < .35× key on > 15 % of frames, EYES > 20 %, or FLIP ≥ 2. FAIL = reroll or split the clip.

## 2. Rick targets

**MEASURED**
- Bean torso/HW: short .64, regular .72, round .89, kid ~.60. Chin-to-bottom .90-.96 HW. Legs ~.05 HW, 1.09-1.17 HW long (AU.6: #06, #22, #24 plus 14 crops).
- Rick torso height/width 1.43, taper .86, widest row .678 (bodies audit n=26; T115).
- Kids are small adults: head .55-.75 of an adult's (n=3, AU.11).
- Outline: lit .0217 HW, shadow .0575 HW, heavy line on the shadow side (T115 n=52; Codex T131 13/13; AU.27/29). This overrules AG T096 "uniform".
- Skin: 0-4 % of skin pixels ≥ 253; cream around (253,235,212); takes the scene tint (faces audit).
- Eye core p10 luma 0-16. Brow thickness .028-.043, median .033 HW.
- Hair: flat, 0/7 shine, 2-5 strands at ~1 % HW (#35, T154).
- Buttons .057 HW (T142).
- Mouths: 0/25 narrated sentences lip-flap; 19/19 spoken lines open at +2 f; listeners 11/11 shut (635).
- Turns: 1-frame swaps 15/15, head+torso on the same frame 6/6, 0.34 reversals per 10 s (T105).
- Walk: foot span 1.2-1.4 HW normal, 1.5-1.7 fast. Far leg is ~40 % opacity (n=2). Half cycles 12/10/8 f (T092, 9 walkers).

**GUIDANCE**
- Expression counts: 14+ per video, 4+ per featured character (868 labels, 7 videos).
- Blink and swap shares (FM1: 27 shots, 9 videos).
- Hat tilt 4-12° (333a, one measurer); bowler and newsboy ~15° (672).
- Top hat crown .78 HW, brim 1.24 HW (by eye ±.05).
- Torso shading lit from screen-left 81-86 %.

**INFERRED**
- Head roll 4-8° per beat and 8-15° on reads (AU.26).
- turn16 far-half moustache scale.
- Postman cap and satchel.
- depth16 per-kind details where Rick hides the part.
- facedrift limits (not tuned on real drift).

## 3. Open faults and what is not proven
- **3/4 heads do not foreshorten.** Eye spacing stays at 93 % where Rick's is ~75 %, and there is no ear on the trailing side (faces audit gap 4). No fix is recorded.
- The Rick jaw "bun" (superellipse) has no fix on record.
- From the v7 bodies audit, not re-measured after bean v3:
  - mid-tone costumes L −12..−23 too dark (bodypass E 1.1 is only partial);
  - too few fabric patterns and no stitching;
  - women in period stories are short capsules;
  - the 3/4 torso does not narrow, and 605 says never narrow, so this conflicts.
- Kid arms hang ~.2 HW low. Seated legs read as a tripod from a front camera (AU.6).
- inkshadow has flipped ON → OFF → ON (AU.17/24/27). Run it with INKSH_AUTO=1 instead of inkhead, never both.
- Skin clipping differed between the PC and cloud paths. Calibrated on PC SK_E .88 (AU.23); not re-checked on a final render.
- The first real Wan clip FAILED facedrift (expression morph, AU.32). facelock is not yet proven on a regenerated clip.
- v10 (the first chain with all of this) died before its passes and was not relaunched (owner pause). No rendered PASS of the full stack since v9.

## 4. Sources
- Rulebook: tkrtgf engine/cartoon-3d/RULES_CONSOLIDATED.md, rules 329, 330, 332, 333/333a, 334, 355, 479, 547-558, 604, 605, 633, 635, 636, 670-674, 691.
- ygfz4h:
  - gap-audit/kit/face2/
  - costumes16/
  - render-test/rvk3/ (face2cards/README.txt, bodycards16b/README.md, walkcards16/README.md, CHARACTERS.md)
- 5kt6vs render-test/rvk7/: DEFAULT_BUILD.md, chain_rvk7n.bat, rvk7faces.py, beanpass.py, skinside.py, turnpass.py, cast.json.
- 7vfm7p render-test/rvk7/facelock.py.
- Project files:
  - handoff/2026-12-14_audit/{bodies,faces}_audit.md
  - handoff/2026-12-15_swarm/BODY_SPEC.md
  - handoff/2026-12-10_body/, 2026-12-11_body/, 2026-12-14_hats/, 2026-12-15_hair/ (sheets)
  - research/rick-style-spec/RESUME.md and 05_gap-report.md AU.6, AU.11, AU.21-AU.32
