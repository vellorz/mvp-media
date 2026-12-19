# 04 BODY MOTION AND POSING

Owner rule (Dec 15): no canned clips and no single pattern per action. Every walk, gesture, lean and sit is sampled inside Rick-measured ranges. The sampling uses a seed per character and span, plus build, MOOD and per-step jitter.

The owner called the v8 walk and body "horrible". v10 below is our best current build. It is NOT signed off yet.

**Code**
- Repo `vellorz/mvp-media`.
- Pass order: `claude/project-thread-5kt6vs` @a4ef81c `render-test/rvk7/chain_rvk7n.bat` (v10).
- Its motion .py files are identical to the ones on `claude/project-thread-7vfm7p` @7213afa `render-test/rvk7/`. That branch also has heldprop, keypose, posekey and facelock.

**Conventions:** `S` = that folder; `X` = each of day/interior/night blends. Pass = `blender -b X.blend -P S/<pass>.py -- X.blend` (saves in place). Off switch `<NAME>=0` (debug only). Chain order beats script headers.

## 1. Steps

**Inputs** (sections 02/03/05): cast + bean cards (BODYDIR = bodycards16b), cameras, face cards, `WORDS` (narrator words json), `LEADS` (narration-named character per shot).

**1. Seated base** (seated blends)
- Run `sitfix.py`, then `s12fix.py` + `s12calm.py` (pilot only), then `SITDIR=%BODYDIR% seatlegs.py`.
- seatlegs must run after s12fix: s12fix re-holds the h3/b3 keys, which erases the lap hands.
- GATE: clipgate AIR (hem <= 4 cm over the seat) and clipgate CLIP. Also compare a still beside Rick #02 48.2.

**2. feetlock.py** (all blends)
- Sets `_whole` scale z = 1, so there is no squash or stretch.
- Sets z = 0 on ordinary leg cards.
- GATE: `tests/footprobe2.py` finds no hop or sink > 1 cm (rule 372).

**3. walkcad.py → `set WALKBOB=0` (walkrig owns the bob) → posepass.py**
- Day blend also runs `tests/pairstage.py -- D S06 S06_bookseller S06_fishwife 320`.

**4. Camera passes** (section 05) run BEFORE walkrig: it reads the final camera for near/far leg and 3/4 side.

**5. walkrig.py**
- Env:
  - `MOOD="S11_postman:hurry,S04_sailor:tired"`. Moods: hurry, tired, sneaky, proud, happy, sad.
  - `PROFILE="ch:stride=1.1:bob=.8"` overrides a profile.
  - Also: `SHOTS`, `CHARS`, `PMAX 16`, `STRIDE 1.15`, `LEGL 1.15`, `FOOTL .25`, `INCLINE 1`, `FACE 1`.
  - Leave `BOB` UNSET. If set, the fixed gait table replaces the per-walk lognormal bob.
- Noodle NURBS legs, soft forward knee, on ones; .25 HW foot bars; far leg grey; stance foot LOCKED; swing follows the Rick #07 table.
- Speed: the root moves at constant speed with a 4 f ease. Cadence P = 1.15 HW × stride / speed, clamped to 4-16 f.
- Bob: a sawtooth. 3 f drop, lowest 1-2 f after contact, then a slow rise. Left and right steps bob unequally.
- Torso: inclines each step.
- Facing: the body is held 3/4 toward travel for the whole walk. walkrig writes this to `root['walkspans']`, which turnpass reads.
- Per-walk profile, seeded by crc32 of `char:firstframe`:
  - stride ×(1±.10), lift ×(1±.20), kick ×(1±.12), landing .45±.05 L, incline 4±2 deg (+4±2 osc)
  - bob peak-to-peak: lognormal, median .27 HW, σ .4, clamped to .06-.45
- Per-step jitter: landing .05-.08, lift .12-.20, bob .12-.20.
- Build: wide bodies get stride ×.9 and bob ×1.2. Kids step 2 f faster with bob ×1.2.
- OUT: one log line per walk, `WALKRIG <ch> ... profile {...} mood ..`.
- GATE:
  - (a) P is 8-16 f. Only a run or sneak may use 4-6 f.
  - (b) No two walks print the same profile.
  - (c) Root x is monotonic: no lurch, no back-slide.
  - (d) The planted foot moves < 1 cm.
  - (e) Side-by-side with `handoff/2026-12-15_walk/walk_sbs_v3.mp4` and the trace_24 frames.

**6. actpass.py** (verbs, rule 609)
- `ACTS="CH:kind:F1-F2[:arg]"`. Kinds: point, push, pull, run, climb, carry, show, read, stumble.
- v10 night: `ACTS=S12_dad:read:771-834:N_journal,S10_printer:read:652-700:G_journal` with `READWITH=S12_circ0,S12_circ1`.
- v10 interior: clear READWITH.
- Keep ACTS set through step 16.
- GATE: for >= 90 % of narrated verbs whose subject is on screen, the key pose falls within -0.3..+0.7 s of the word.

**7. Listeners:** `listenpass.py` (reaction face +4 f after `LWORDS`) → `pairturn.py` (3/4 face toward lead) → `reactpass.py` (+8 deg lean) → `eyeline.py -- apply X LOOKDIR`.

**8. turnpass.py** (`MINHOLD 3`, `BODYDIR`)
- The torso card swaps to btop_qL, btop_qR or back on the same frame as the face angle. It is a drawing swap, never a card rotation.
- Run it after every pass that keys face drawings.
- GATE: a 3/4 head never sits on a front body for longer than MINHOLD f.

**9. Day blend only:** `gestsnap.py`, then `gesthold.py`. The lead holds its pose through drops of <= 30 f.

**10. gestphrase.py** (SNAP on by default)
- Env: `WORDS`, `LEADS`, `ACTS`, `RATE 1.5`, `MINGAP 11`, `RISE 4`, `BACK 3`, `HOLDMAX 44`, `LEANDEG 20`.
- Strokes are for the lead only. Each apex lands on its word +1 f.
- The move is cubic-out: about 60 % of the travel in frame 1 and about 90 % by frame 2. The pose then holds until the next stroke.
- One arm gestures while the other rests. A prop arm never strokes.
- At most one lean accent per shot.

**11. posebeat.py** (standing characters who are not walking)
- A held torso roll per beat: 3-6 deg, or 7-13 deg on point, push and pull. EASE 5.
- A stance card per beat: normal, W1 or K1. Point beats use W2 or K2.
- GATE: never 3 beats in a row with roll < 3 deg.

**12. seatbeat.py**
- Snap leans, sampled per beat: 10-22 deg, either side, in over 1-2 f, held 4-9 f, out over 2-3 f.
- MINGAP 45. Sitters are staggered so they don't lean together.

**13. Arm cleanup**, in this order: `propkeep.py` (with ACTS, on all blends), `throwfix.py`, `elbowpass.py`, `armclear.py` (about 10 min per blend), `walkarms.py` (SIGMA 1.6), `handsmooth.py` (TOL .025 m).

**14. idlefloor.py**, default `BODYIDLE=0`
- This STRIPS body sway and hand circles. Rick's bodies hold still (rule 608; rule 461 is retired for bodies).
- Never set BODYIDLE=1.

**15. snaphold.py** (the LAST arm and torso pass)
- Re-times the h3/b3/b3b targets and the `_lean` roll into snap-and-hold, for standing characters who are not walking.
- A move starts when the hand leaves its pose by > .05 HW. It settles when speed stays < .006 HW/f for 2 f, or after 12 f.
- All targets snap on the same frames, cubic-out, then hold EXACTLY.
- Snap length is seeded per character: big moves pick from 3,4,4,5,6 f; small moves from 2,3,3,4,4,5 f.
- Skips walkers, sitters, ACTS spans ±3 f, and hands within 10 cm of a moving prop.
- Writes `sc['snaphold']`.
- GATE: each standing character is held for 40-80 % of frames (Rick static shots 48 %; v10 probe 55 %). About 1-2 pose changes per second.

**16. `HP_MODE=drift headpass.py`** (faces thread): head drift + headroll landing on snaphold frames, 2 f after the torso. Then `mitt16.py`, set passes (section 06), `nofs.py`.

**17. `HP_MODE=fit headpass.py`** (LAST): caps head-bob residual at .08 HW; metric is hp z minus root z, so walkrig's root bob is untouched.

**18. clipgate.py** (BLOCKING, rule 692 draft)
- Run: `blender -b X.blend -P S/clipgate.py -- gate_X.json <shots>`.
- Result: CLIPGATE_PASS, or FAIL with exit 3. On a fail the chain writes CLIPGATE_BLOCKED and does not render.
- Checks: CLIP (hand/seated leg/held prop > 2 cm in a mesh), FLOAT (resting prop over nothing), AIR (seated hem > 4 cm), GRIP (moving prop > 9 cm from every hand), JUMP (1-frame hand outlier > 3.5 cm; card swaps and snaphold starts exempt), BOB (> .10 HW p-p or > 3× shot median), CAMPOP, SHADOWCARD.
- On a fail, fix the pass that caused it. Never raise a tolerance without the owner.
- WARN only: `GATE=warn clipgate_t097.py` and `limbread.py -- limb_X.json`.

### Held props
Rick (prop_recipe.md): one hand in about 90 % of grabs; the prop is locked rigid; the arm does not swing.
- v10: actpass carry/read/show plus propkeep.
- Keyframe path (7vfm7p): `blender -b X.blend -P S/heldprop.py -- KF_FRAMES.json ASSET.blend OUT.blend` with `HELD "S11_postman:letter_bundle:1:bag" ARM=chest TWOHAND=1 HOLD=2 GAP=.02 TILT=12`.

### Keyframe / AI-clip path only (if section 01 picks it)
Run after step 17, in this order:
1. `keypose.py -- OUTDIR`: picks the quietest frame within ±8 f of a 1/s grid, with one snap per character per clip.
2. `posekey.py -- KF_FRAMES.json OUT.blend`: one arm changes per keyframe, seeded.
3. `keypose.py` again, with `KFFRAMES`.
4. `facelock.py`: one face per clip.
5. After generation: `python3 rickretime.py CLIP OUT --plan auto --label <verb> --seed n` (f0d9k3 `motion-capture/rickcap/`). This turns the AI's smooth ease into hold → cubic-out snap → hold. Walks use `even`.

## 2. Choosing a motion per beat (the library is a floor, not a fence)

| beat | tool | varies by |
|---|---|---|
| narrated verb (rule 609) | actpass kind | side = nearest hand |
| travel | walkrig + MOOD from the script tone; a run is actpass run (lean 25-30 deg) | seed, build, MOOD, jitter |
| lead talking | gestphrase + posebeat | word anchors; never the same silhouette within 90 f |
| listener | listenpass + pairturn + eyeline; the body HOLDS | its own approved faces, +3..+5 f lag |
| turn | face angle card → turnpass swap | angle pair per beat |
| seated | seatbeat | sampled per beat |
| combo | `lib.combo(ch, f, name, side, face)` (motion library, d5lr4u b90b066). 14 MEASURED combos, e.g. tilt_talk, lean_reach, laugh_lean_back, point_out_tilt, turn_and_point, glance_shift | max 3 uses per character (rule 362) |

Rules 356-361:
- Head and torso start on the same frame.
- The arm moves within 3 f of the head.
- Legs stay planted while the upper body moves.
- Leans are 10-30 deg (6-10 when talking).
- Arm moves take 2-4 f; 75 % of moves use one arm.

When no beat fits (rule 366):
1. Make the move from 2+ Rick frames. Where Rick shows nothing, infer it and label it INFERRED.
2. Make a preview sheet beside the Rick frames (rule 330).
3. Append it to `research/rick-style-spec/motion-library/catalogue.json` and `motion_combos.json`. Never rewrite an existing entry (rule 363).
4. It may ship in this video if rigcheck shows 0 faults and the sheet passes. Name it in Gate 2.

A new move never holds the render.

Variation:
- No cycle replays.
- Two neighbours never share an arm move in a shot.
- The same raise appears at most twice per video (rule 354).
- Seeds are per character and span. MOOD is set per character from the script.

## 3. Rick targets

| quantity | value | label |
|---|---|---|
| hold/snap (capture, 30 spans) | snap median 2 f (IQR 1-3); inner hold median 4 f (IQR 2-7, cut off by span edges); bend hold 12, grab 16, gesture 7 | MEASURED (changes.py not calibrated) |
| body, static camera (16 passages) | held 48 % (up to 80 %); hold median 11 f (3-44); transition median 4 f (2-21); 1.53 pose changes/s; front-loaded, no overshoot, no breathing loop | MEASURED |
| reach / lift / lower | 4 f (IQR 3-6) / about 6 f / 3.5 f (2-5); no anticipation in 23/23; prop held 10-170 f (median 41) | MEASURED |
| head vs body | same frame 57-87 %; in reacts the head leads the arm by 1-2 f; reaches lead with the hand; ducks drop the whole card | MEASURED |
| turns (n=31) | snap 65 %, 1 in-between 20 %, redraw 10 %; median 1 f; hold >= 6 f before and >= 10 f after; pivot in place | MEASURED |
| leans | 10-30 deg (median about 12); seated snap 25-30; laugh back 10-15 | angles INFERRED |
| walk step | normal 10-12 f; carry 7.7; creep about 9; run 3-4 | MEASURED (run INFERRED) |
| walk bob p-p | #07 .21-.25; #24 .33, .41 or about .45-.5 depending on the measurer (capture: widest stride f743 vs passing f740); #12 .12; #21 .10; Codex, 9 walkers, .04-.37; carry <= .05 | MEASURED (HW bases differ) |
| bob phase | 2-3 f drop, lowest at contact +1..+2 f, 6-9 f rise (#07 is close to a sine) | MEASURED |
| stride / legs | ankles 1.15-1.63 HW apart; legs 1.0-1.2 HW; knee 60-100 deg; far leg 40-50 % ink | MEASURED |
| travel | constant speed with about a 6 f ease-out; #24 .106 HW/f | MEASURED |
| walk arms | empty hands swing opposite the legs (forward hand up to the chin); no swing when holding a prop | MEASURED (visual) |

GUIDANCE: 0.6-1.3 gesture phrases per second.
INFERRED: >= 8 combos of >= 5 kinds per video.

### New Rick distributions (f0d9k3 @40f7083 `motion-capture/`)
1. Install opencv-python-headless, scikit-image, scipy, torch, torchvision and sam2 with pip. Put `sam2.1_hiera_small.pt` in `/home/user/models/`.
2. Add the span to `jobs/v*.json` (149 spans are listed now).
3. Run `python3 rickcap/batch.py [minq]`. It chains segment.py (SAM2) → track.py → export.py (camera removed, HW units, hip origin) → qa.py sheets.
4. Run `changes.py DIR F0 F1`, then `holdsnap.py`.
5. GATE: read every QA sheet. Arms, close-ups and spans that cross a cut are weak.
6. Feed the results into walkrig `profile()`, the snaphold tuples and the seatbeat ranges, in a new commit.

track2 and rerun2 are unreviewed. Don't use them.

## 4. Open faults
1. **Walk bob refit to ~.45 HW (OPEN):** walkrig median .27 (clamp .45); measurers use different HW bases. Refit from more captured walks; on the first walk still confirm root bob passes clipgate BOB.
2. **Walk arms (OPEN):** no pass swings empty hands (walkarms only smooths); heldprop TWOHAND=1 breaks Rick's one-hand rule.
3. **Walk facing conflict:** WALK_SPEC says the body turns 3/4 toward travel, which is what walkrig does. The census says 3/4-front to the camera.
4. **Foot lock:** walkrig locks the stance foot, but in #24 the foot slides about 4 px/f after 1-3 f.
5. **v10 is not approved:** the owner has not approved v10, and the walk is still his #1 complaint. Do a side-by-side with Rick before any render.
6. **Pass order:** the posebeat and idlefloor headers disagree with the chain. Follow the chain.
7. **INFERRED defaults:** MOOD, build and jitter values, seatbeat 10-22 deg and posebeat 3-6 deg are INFERRED. Replace them with capture data.
8. **holdsnap holds:** at 4 f they are cut short by span edges, much shorter than BODY_SPEC's 11 f. Treat them as a lower bound.
9. **Rule 692:** still a draft. It is not in RULES_CONSOLIDATED (tkrtgf b033b0e stops at 691).
10. **Blender 4.2 keys:** `keyframe_points.insert` can return None, so the passes use `_kins`. Smoke-test each pass on a pilot blend.

## 5. Sources
mvp-media 5kt6vs@a4ef81c rvk7/ (chain_rvk7n.bat, DEFAULT_BUILD.md, clipgate*.py, headpass.py); 7vfm7p@7213afa rvk7/; f0d9k3@40f7083 motion-capture/; tkrtgf@b033b0e RULES_CONSOLIDATED.md. Handoff 2026-12-15_swarm/{WALK,BODY}_SPEC.md, 2026-12-15_walk/{census,trace_24}.md, 2026-12-09_motion/swarm_dec14/{turn,prop}_recipe.md, 2026-12-15_gen/capture/RICK_CLIP_GRAMMAR.md; rick-style-spec 05_gap-report.md AX.37-46, AT.8; motion-library/HANDOFF_BUILDERS.md.
