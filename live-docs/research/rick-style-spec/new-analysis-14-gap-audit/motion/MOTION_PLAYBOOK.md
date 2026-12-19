# Rick MOTION PLAYBOOK (builder page, gap thread, Dec 7 2026 14:03Z)
This page condenses G61-G111. Source docs are in this folder. Kits are under gap-audit/kit/ on mvp-media branch claude/project-thread-tkrtgf.
Status key: **R** = approved rule; **C** = on an owner card, not yet in force (616-630); **I** = inferred/candidate. Apply C and I items only after approval.

## 0. Always
- **Hold still, move big** (R 608-610). The body is frozen between poses and the face acts. Every move ends held. There is no idle drift.
- **Act the verb** (R 609/612-615): each physical verb gets a whole-body pose keyed to its word, and the camera couples to the action (615).
- **Timing source:** plan92/verbplan.py plan(words, actions) gives key/start/face frames per class; plan92/classpick.py chooses the class from shot-plan facts. Pass the real shot plan: cut_gap, on_screen (including the receiver), held, tool_in_use, mass, stress. (C 627; G92-G102, G111.)
- **Face leads the body by 1-2 f.** Faces swap every 6-10 f in holds (G74, G94).
- **Head, hat and body physics apply in every move** (owner standing order; G67-G70): head bob, tilt lag ~1.5 f, hat trails ~2 f, far arm behind the torso.

## 1. Verb classes (key frame vs anchor-word onset)
| class | Rick staging | key vs anchor | move | after | source |
|---|---|---|---|---|---|
| point | face 1 f ahead, arm 1 in-between, straight | **-3 f** before the FIRST word of the referring phrase | 2 f | held to the phrase end | G87, G100; C 627 |
| re-aim (long prop) | swings on ones | -3 f | 4 f | held | G87 |
| throw / flick / toss | wind-up 1-3 f; the release lands -2..-3 f before the stressed word; the prop exits or lands ON it. THROW AT A TARGET (G127 #09 card into hoop): time it by the LANDING on the next word (0 f); release ~8 f before, wind-up dip 2-3 f, face swap +4 f after the previous word, arm holds the follow-through | 0 (exit) | 2 f | follow-through holds or snaps back in 2 f; eyes close if dismissive | G89; C 627 |
| take / grab | contact on the OBJECT noun; the verb word gets a face/FX power-up | +0..+9 f (planner +4) | 5 f | phrase end | G91, G100 |
| press (pronoun object) | lean onto it | **-2..-3 f before the VERB** | 3 f | holds through the phrase; peek on the next beat | G102 |
| put-down | object placed on the sentence STRESS word ('EVER'); arm retracts 3 f ~0.3 s later | 0 | 3 f | | G90, G102 |
| hit / slam | single swing frame; FX in the same frame | 0 | 1 f | overshoot ~5 f | G71 |
| effort (push/pull/climb) | never cycles: a dissolve/cut ~6 f onto the strained END pose, then hold; strain shown by camera, FX on twos and face | +5 f | 6 f | whole shot | G85; C 626 |
| tool (saw, grind) | exactly 2 strokes, period ~14 f, head rock 0.15 HW; FX on the stressed noun | 0 | 28 f | tool holds, face acts | G88 |
| offer / open-to-show | on the stressed adjective of the object phrase; receiver face +3..+5 f after the noun | +1 f | 3 f | | G93, G100 |
| startle | face 1-2 f ahead, 1 in-between, FREEZE; hat flies 10-17 f; sweat on the pose frame. HOP variant: up 2 f, hang 3 f, down 2 f, hair/hat spikes, then a held shock pose on the next stressed word | 0..-1 | 2 f | freeze | G78, G112; C 624 |
| reaction to a narrated event | the body pops or deflates, or the face swaps, AFTER the event word; a prop-change FX also lands +3..+5 f | **+3..+5 f** | 2-3 f | hold | G112, G94 |
| startle head FX | hair SPIKES rooted on the head outline (8 thick strands, 0.35-0.45 HW) on the stress word with the hop top, held to shot end; hat pop -> one thin spring strand from the head top; sweat = pale-blue filled drop, ink outline, on the head edge upper right; rage = head flushes red over 8-10 f + side steam | 0 f (word) | 12+ f | I | G116 |
| head colour | RAGE: whole head ramps white -> salmon red (Lab 72/37/29) over 6 f from 1 f before the word, holds to shot end, steam + sweat; BLUSH: two pink cheek ovals pop in 1 f, 3-5 f before the laugh/stress word, held; no green/blue/pale heads in Rick | -1 f / -3..-5 f | to shot end | I | G117 |
| face frames | never smeared or mixed: character cards get NO motion blur (only camera/set blur on whips); blinks per rule 573 (irregular 0.4-0.6/s, 2 f closed, doubles) | - | - | R (573/574) | G118 |
| self-touch (temple, head top, eye wipe, mouth) | face leads 1 f; rise 3 f energetic / 5 f calm; mitten overlaps the head outline 0.1-0.15 HW, head tilts 8-12 deg into it only when hand/prop presses the eye/ear (light temple touch = level, G121); held to phrase end; next phrase SLIDES the hand to a new contact (no return); often pre-posed at the cut | 0..+6 f (feeling words later) | phrase end | C | G119 |
| head tilt (roll) | talk/shout/shock/rage = LEVEL; 8-15 deg roll for cry, sleep, prop/hand pressed to the head (into it), and one head in a group of 3 (~5-8); arrives with the swap/pose landing, held flat, hat rolls rigidly | swap frame | whole hold | I | G121 | (kit roll139.roll)
| captions | rule 567: Poppins Bold white, black stroke 0.0072 W, no box/shadow, x-height 0.0205 H, centre y 0.703 H, one word per card; hard swap on the word start (0/-1 f) | 0 f | word | R (567) | G11, G76a, G122 |
| entrance / exit in shot | rare (2 % of actions): prefer cut to the character already posed; if in-shot: camera reveals them already posed, or creep in from the edge already leaning, or bottom peek slow ~12 f then 4-5 f pop; arrival lands on/-2 f before the first or stressed word; exits cut 2-6 f before the body leaves | -2..0 f | held | I | G123 |
| dropped / falling prop | plain props fall with gravity on ones (accelerating, ~0.35 H in 8 f), release +3 f after the noun, land on/after the verb +0..+3 f, no bounce/squash, SFX 0..+2 f; comedy props HANG 0.6-1 s spinning 10-17 deg/f then land on a later stressed word | +0..+3 f | - | I | G124 |
| two-character contact (shove, arm-wrestle, drag, escort) | rare (~1 per 4 videos); pre-posed at the cut or hands meet ON the contact noun; then RIGID pair, active one leans 15-30 deg + strain face on the verb, passive one keeps a contrasting calm face; travel = group moves as one unit / victim slides | 0 f (noun) | phrase end | I | G126 | (kit pair140.pair/strain)
| sleep / wake | body still, closed eyes, rising Z FX (new Z every 0.2-0.3 s, +-10 deg rock, darken as they rise); wake in stages: one eye +9 f after the event, both eyes next shot, startle hop on the stressed word; Zs near-ink navy, straight column from head top, taper smaller upward, stop ~20 f before the first eye; sleeper head tilted down ~10 deg, lifts on the first eye (helper kit fx114/zfx.py) | event +9 f | | | G114, G115 |
| accessory pop (shades, hat on) | appears on the face/head with no hand move | +3 f | 0 | held | G114 |
| deflate (contrast word 'but') | shoulders drop 2-3 f, face blank | 0 | 2-3 f | hold | G112 |
| cheer | held with a bounce, no auto return | 0 | 2 f | bounce | G78; C 625 |
| gesture / shrug | rise 3 f energetic, 5-6 f calm, on ones; onset -3..+3 f | 0 | 3 f | return 2-3 f on the next phrase | G75; C 623 |
| turn 3/4<->front | 2-3 f; group stagger 2-5 f | 0 | 3 f | hold | G71, G80 |
| head turn to back | blink-dip 2 f, head sphere on ones at 45/70/100 deg | | 4 f | | G71 |
| stand up | 3-4 f energetic, 6 f calm | 0 | 4 f | | G71 |
| lean | mostly NOT a body move: pre-posed at the cut, or the camera pushes or cuts to a close-up, plus face FX; talk/shout bodies stay upright (G132); in-shot leans are quick accents (laugh double-over / eager): 4-5 f in to 20-25 deg, peak ON the word, 2-3 f hold, 4-5 f back, face swaps on the return | 0..+4 f | none (returns) | I | G132 |
| lying / reclining | body ALWAYS still (no breathing); back = front card laid flat + top-down camera; prone/side = card turned on its side + ground camera; lounger = recline pose card 3/4; bed sit-up ~6 f from the verb (blanket hides legs); pre-posed at the cut or after an in-shot fall | face swaps on the word | held | I (gap: lib billboard blocks lie-flat) | G133 |
| kneel / crouch / duck | pre-posed at the cut (4/6); duck for cover = cut between a ducked close and an upright wide; in-shot only as a work cycle or a reach-bend (~40 deg from the hips, legs near straight, ~6 f, lands ON the verb) | 0 f (reach) | held | I (no gap) | G134 |
| turn word at a sentence start (But / So / time-skip) | the SHOT changes (91-95 %): time-skip = dissolve 69 % / cut 16 %; But/So = dissolve ~57 % / cut ~32 %; same subject continues = camera move ~8 %; timing per rule 630 (dissolve starts +3 f) | +3 f (dissolve) | | I | G136 |
| jolt (vehicle) | 3-5 deg tilt over 2-3 f and back; riders rigid; only on sound words | 0 | 3 f | | G86; I PS4 |
| erupt (prop bursts) | face wide 1 f before, joy +5 f, camera pulls back | 0 | 1 f | | G88 |
| glint (held prop named) | FX on the prop ON the noun, ~8 f; no body move | 0 | 0 | | G93 |
| shed (bills, sparks) | a continuous stream from the cut through the phrase; no throw | | | | G100 |
| reveal (object off screen) | the camera trucks/pans so it enters ~1 f before its noun | -1 f | 6 f | | G100 |
| pre-pose (shot starts <=30 f before the anchor; DEFAULT for end-state verbs: 3/6 blind-test poses were already held at the shot start, G127; 13/22 = 59 % of catalog body changes, G128; ~1 in 7 the cut itself lands on the action word in the new pose) | the pose is already done at the cut; the anchor gets a face accent +1..+5 f and a camera push/pull | at the cut | | | G93, G102; C 626 |

## 2. Prop contact = insert, not a hand move in the wide (C 629; extends R 594)
- Rick puts hand contact in an insert or does it before the cut in ~11 of 18 cases. A hand move in the main shot is used only for throws, grabs on the object noun, pronoun presses and hits.
- **Insert recipe (G104/G105):**
  - Open tight on the prop for 25-45 f. Use a high, close, top-down camera (~0.45 m from the prop, 0.4 m above it); the face is out of frame and the hand fills 40-70 % W.
  - The hand enters -1..-3 f before its phrase, and the contact ENDS on the stressed word.
  - Then a continuous 6-16 f crane, tilt or pull-back (or a whip) travels out to the actor. It lands on the next phrase and ends CLOSE (a medium, face already acting). Never cut back to a wide.
  - The hand is the character's own dark ink limb line with a dark round mitten disc (G106). A held tool merges into the line.
  - Kit: insert105/t105b.py. Clip: characters/g105_insert_v2_vs_rick.mp4.

## 3. Walks, travel, carries
- **Walk (G66-G70):** brisk walk 11 f/step on ones; the swing foot kicks high behind, then reaches; head high at contact. The far arm is hidden behind the body and pokes out only in stride. Hat world tilt +8, not following the lean.
- **Toward/away (G96):** turn or reveal on the verb (3-4 f, one 3/4 frame), HOLD 10-16 f, then travel from the next phrase (-2..-1 f), 5-6 f/step. Scale is cheated fast. I PS11.
- **Run past the lens (G83):** clip characters/g83_run_lens_exit_v1_vs_rick.mp4.
- **Carry (G86):** a light box is held rigid at the waist and stops on the destination word; a heavy load sits lower with a 10 deg lean.
- **Vehicles** glide, and the camera tracks them.
- **Pick-up (G61):** traced r9; the body lowers through the knees and heels lift, not by bending at the waist. Ground props are world-anchored.
- **Fall (G82):** the hat HANGS 0.6-1 s and lands ~19 f after impact; the torso bends first and the legs follow; ~13 f to impact.

## 4. Listeners, groups, eyes
- **Listeners (G94):** the body is frozen and the face swaps every 6-10 f. They react +3..+5 f after the key noun, mirror the mood ~8 f later, and act on a command word at 0 f. Kit: plan92/listenplan.py. I PS9.
- **Groups (G95):** one shared state; life comes from head-only bobs out of phase; reactions staggered 2-5 f; one member breaks off on the next beat word. Kit: plan92/groupplan.py. I PS10.
- **Eyes (G110):** ~55 % on the lens and ~30 % on the partner (pupil shift, head front); the lens look returns on the punchline. Ours are ~90 % on the lens: a gap. I PS9 addendum.
- **Mouths (G108):** flap per syllable on ones, peaks 3-6 f apart, ~5 shapes. Rule 575 already matches.

## 5. Cuts, joins and holds (C 630; R 564/613/615)
- A hard cut at a sentence join lands -3..+4 f of the next sentence's first word.
- A dissolve starts 3-7 f after that word and is fully in on its first content noun, 4-8 f long (time-word dissolves 9 f, sets SET7). A continuous camera move may carry a join with no cut.
- After a sentence end Rick keeps only the natural VO pause (median 8 f). A punchline face swaps 0..+5 f after the word, with no sting (G109).
- Every hold has a moving camera, push-in in 9 of 12 (G74).
- Kits: plan92/btn.py, btn2.py, btn_ours.py.

## 6. Sound tied to motion
- Contact SFX land 0..+2 f after the contact (R 394; G107). Scribbles run longer than the stroke.
- No readable beat under the VO: period.py <= 0.05, low.py kick <= 0.10 (C 628; G97/G98).

## 7. Checks before a builder hands off
plan92 plan + classpick on the shot plan; btn_ours.py on the animatic; listener/group plans; probe clips beside Rick for every NEW move (rule 366).
- G127 blind test 2: 1 hit / 1 near / 4 miss. Main lesson: when the caption narrates a body state (dozing, slumped, standing with a cane), Rick has it ALREADY HELD when the shot opens and spends the word on a CAMERA move (push to the clock/monitor on a time-skip phrase, crane/arc on the end-state word) or a face swap. Predict pre-pose + camera first, body move second. Walk away with a following camera: turn to back view -1 f before the destination noun, travel starts at once (no 10-16 f hold when the camera follows; G96 hold applies to a static camera).

- G128 pre-pose share (n=22, seed 128): 59 % of labelled body changes are already held at the cut (CI 39-77 %), 36 % change in-shot (all EVENT moves, keyed 0..+4 f after the word, insert completion up to +8 f), 5 % label wrong. ~1 in 7: the cut itself lands on the action word in the new pose. Doc G128_PREPOSE_SHARE.md. Status I (supports card 626).
- G129 grade continuity (A/grade/G129_GRADE_CONTINUITY.md): Rick's brightest neutrals drift 1-8 L and 1-4.5 b between shots (warm interiors b +2..+12, night L 63-80); ours rvk4c stays clipped neutral 99.3 L, step 0.3. Grade per shot by the shot's light; do not clip all whites. Status I.
- G130 hat seat (A/outfits/G130_HAT_SEAT.md): perched porkpie/boater = 0.65 D wide, brim 0.07 D under head top, 0.2 D tall, in front of the outline; fitted hats 1.0-1.1 D, band 0.25-0.40 D below top, 0.10-0.15 D above brows. rvk4c porkpie = 0.34 D slab sunk behind the outline (owner's 'too low'). Status I; check the Reykjavik regenerated heads.
- G131 music changes: WITHDRAWN (15:59Z). The full-mix bass-chroma probe is blind to cue swaps. G73/T017 stands: 4-5 cues, 3-4 instant swaps per video on tone or time cuts (pending card 622). Bass breaks seen on #21 belong to those swaps.
- G135 blind test 3: 2 hit / 3 near / 1 miss (up from G112 2/1/3 and G127 1/1/4). New: turn words ('But', 'So', 'and now') get a cut/dissolve/crane to a new pre-posed angle with the body still; a person reveal on a pronoun is a camera pan to them plus a costume/face swap +2 f after the pronoun; a time-skip 'and' before an action verb cuts to a wide in the new time, where the action is a small distant event; counters flip +3 f after the number word.
- G138 clothing: ties, lanyards and badges are painted into the torso and move rigidly with it (no swing/lag); only loose props (hat, bag) lag per T026. Endings were already covered (guide row 19, lines 845/898).
- G141 blind test 4: 1 hit / 3 near / 2 miss (flat vs G135). New: (1) a join after a sentence-initial turn word lands fully in on the first CONTENT word of the clause, which can be 15-30 f after 'So,'/'Then,'/'But'; (2) strikes with an object noun land ON the object noun +0..+2 f; (3) spoken lists over a sign pop each item 0..+2 f with the character still, no pointing; (4) counted gestures land on the head noun, not the number; (5) placement verbs are often never shown, just inserts of the objects.
- G143 CORRECTION to G141 lesson (1): 'join lands on the first content word' FAILED out-of-sample (1/16). Use instead: turn-word hard cut 0..-3 f BEFORE the turn word; turn-word dissolve starts ~+3 f, fully in ~+13 f (plan92 turn_join()).
- G144 CORRECTION (17:12Z): strikes land on the VERB +0..+9 f (median +7, = G64), NOT the object noun (G141 lesson 2 failed OOS 0/5). The object noun gets the result event (thing flies, debris) at 0 f. plan92 strike updated (a156e97).
- G145 CORRECTION (17:15Z): spoken numbers get a hand count only ~1 in 6; default = camera crane/push/dolly to the counted things on their noun (0..+12 f) or a sign/counter. If a count gesture is used, it lands -1..-2 f before the NUMBER word and holds through the phrase (G141 head-noun anchor not validated). Board lists may light continuously instead of popping per word. plan92 516852c.
- G147-G149 (18:15Z): every arm move gets a head/torso reaction on the same frames (react147); hats are 3D meshes (hat3d); fall = 7 f knee buckle + 6 f pitch with a body-following shadow; camera moves always eased, shapes ~1/3 each (ease-in-out / snap-start / slow-build hard-stop, G148); SFX ~7-10 dB under the VO, ~16 dB over the bed, clicks/pops as often as swishes, 0..+3 f after the visual event, played under the voice (G149).
- G150 (18:20Z): reaction table: shrug head sinks 0.22 D; surprise/cheer head lifts 0.1-0.3 HW (cheer dips 2 f first, slumped body sits up 3 f before the arms); reach = 40 deg hip bend with the head; hand to head = head rolls 10 deg into it; small one-arm prop raise = head still. react147 kinds shrug/lift/cheer/reach/point/touch_head/raise_one.
- G150 tests (18:35Z): CHEER = one-arm fist pump (raise card via L.gesture, 1 in-between, held), eyes-squeezed teeth grin on the pump frame, react cheer; NOT combo "up" (both-arm U = shock). Startle hat drift ~0.05 D/f, more up than sideways, leaves frame ~14 f after the word. Clips A/characters/g150_cheer_v2_vs_rick.mp4, g150_startle_v4_vs_rick.mp4.
- Fall v6 (19:10Z): medium low camera that glides down after the head and ends close on the face; dust = soft brown see-through haze BEHIND the body (no outlined puffs). Clip A/characters/g150_fall_v6_vs_rick.mp4.
- G160-G162 (Dec 8 01:20Z): fall v7 forward hip buckle toward the lens, hat stays in frame; sneak v2 creeps TOWARD the lens, scale 0.20->0.31 W, steps 7/6/5 f; catch = the object moves, hand pops in -5 f; face161 half-lids per eye type, blinks 0.83/s, blush ramp 3 f, tears 4 f, sweat pops 1 f. G162 action camera (rule 634 table): defaults only for phone (push to phone/face), bend/reach (push +25..34 % from -9 f, lands ~+29 f on hand+object), airborne (camera follows, zoom ~+58 %, pan 0.2-0.4 W), creep (weak, slow push +13..20 %), plus prop show/rotary tool/insert/fall; most other classes = shot drift only, no action move.
