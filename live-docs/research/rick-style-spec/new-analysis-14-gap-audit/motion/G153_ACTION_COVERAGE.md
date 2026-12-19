# G153 Action coverage: catalog classes vs the playbook, top-3 gaps measured (Dec 7 19:13Z)
Method: counted catalog/ALL.tsv (757 rows) by class and by sub-kind from the descriptions. Mapped each class to MOTION_PLAYBOOK.md and the G docs. Confirmed rows by eye on 30 fps word-stamped bursts (/root/g61/st78/burst.py; scratch in /root/g153/). Frames are given as f = 1/30 s. Offsets are measured from the onset of the anchor word in the auto captions (negative = before the word). One reader. Each row is checked on 1 clip.
Images: g153_sit_stand.jpg (#02 48.3-50.3: stand, pace, sit) and g153_thrown.jpg (#09 7.2-8.2: thrown out of the door).

## 1. Coverage table (catalog rows -> playbook status)
Status: **M** = measured at 30 fps with a playbook row; **K** = also a tested kit or clip; **W** = weak (n <= 3, or 10 fps only, or only one sub-kind measured); **-** = nothing.

| class (catalog label) | rows | playbook / docs | status |
|---|---|---|---|
| walk | 83 | G66, G96, sect. 3 | M K |
| wave / arm gesture (+flex) | 68 | G75, G119, G145 | M K |
| lean (talk/listen/laugh/rest) | 66 | G71, G132 | M |
| other: standing idle / held / formations | ~91 | G74 holds (12/12 frozen), G94, G95 | M |
| sit (+ 'other' seated / slump / feet-up rows) | 38 + 16 | only 'flop / sit' n=2 (G90) and 'stand up' n=3 (G71); seated holds = generic hold | **W** |
| ride / drive / vehicle (+steer, crash) | 42 | G86 (glide, jolt) | M |
| tool-use (32 different tools) | 32 | G88 two-stroke cycle (n=1+cat), G144 strike | M (one recipe for all tools) |
| body-turn | 29 | G71, G80 | M |
| carry | 25 | G86 | M |
| show / hold up a prop to the lens ('other (hold up / holding / presenting / offer / phone)') | 22 | 'offer / open-to-show' (+1 f, G93/G100) and 'glint' only; no raise or presentation staging | **W** |
| bend / reach | 18 | G134, G150 | M |
| hit / swing / strike | 17 | G71, G144 | M K |
| startle / recoil / flinch | 20 | G78, G116, G150 | M K |
| stand-up | 14 | G71 n=3 (most rows are mislabelled 'standing') | W |
| grab / pick-up / put-down / catch | 28 | G90, G91, G102, G104 insert recipe; catch: none | M (catch -) |
| point | 11 | G87 | M |
| throw / toss | 10 | G89 | M |
| fall / tumble | 9 | G82, G147 fall v6 | M K |
| push / pull / climb | 21 | G85 | M |
| celebrate | 8 | G78, G150 | M K |
| kneel / crouch | 6 | G134 | M |
| eat / drink | 6 | G83 drink n=3 (in G90, not in the playbook table) | M |
| creep / sneak | 7 | G64 10 fps trace + G123 entrance only | W |
| fly / airborne / jump / hop | 8 | only knocked-flying n=1 (G84) and the startle hop (G112) | **W** |
| run | 5 | G83 | M |
| nod / shrug / adjust glasses / remove hat | 5 | G67, G75, G94, G119 | M (nod W) |
| hug / handshake / two-person contact | 3 | G126 | M K |

## 2. Ranked gaps (score = rows x visibility x weakness; weights INFERRED)
Visibility: 3 = a big on-screen move or a close-up on the act; 2 = a medium/wide body move; 1 = face only or tiny. Weakness: 1.0 = nothing measured; 0.5-0.8 = partly measured; 0.1-0.3 = measured with a rule.

| rank | gap | rows | vis | weak | score | why |
|---|---|---|---|---|---|---|
| 1 | **posture change: sit down / stand up / flop / tip, and what a seated body does** | 68 | 2 | 0.5 | 68 | 54 seated + 14 stand rows. Only 5 clips are timed. Seated rocking contradicts 'no idle drift'. |
| 2 | **show a prop to the lens (hold up / present / thrust)** | 22 | 3 | 0.6 | 40 | Close-ups. The prop fills the frame on its noun. The staging (pre-pose vs raise, camera to the prop) is not in the playbook. |
| 3 | **airborne body: thrown, launched, rope swing, burst up, skip hop** | 8 (+9 falls) | 3 | 0.8 | 19 | M2/M3 big moves. Only knocked-flying n=1. |
| 4 | tool-use variety (32 tools, one recipe) | 32 | 2 | 0.3 | 19 | G88 recipe is generic; stir/drill/shovel/knit not checked individually |
| 5 | ride / drive specifics | 42 | 2 | 0.2 | 17 | measured |
| 6 | creep / sneak at 30 fps | 7 | 2 | 0.6 | 8 | only a 10 fps trace exists |
| 7 | catch (incl. phone-falls catch #07 40.5) | 2 | 2 | 1.0 | 4 | never measured |
| 8 | nod | 5 | 1 | 0.4 | 2 | head-only |

## 3. Measurements

### 3a. Posture change (sit / stand / flop / tip / seated)
| clip | move | key vs word | drawings / timing | hold | parts moving together | camera | FX / face |
|---|---|---|---|---|---|---|---|
| #02 48.33 'he's (pacing)' | stand up from a bench | rise starts **0 f** on "he's", standing at +4 f | 4 f on ones, torso straightens + legs extend in the same frames, arms hang | 3 f standing, then the pacing walk starts ON 'pacing' (0 f) | head rides the torso; no hand push on the bench | slow push-in throughout | face alarmed -> O-eyes on 'pacing' |
| #02 49.63-49.80 'open' | sit back down (back view -> seated 3/4) | seated pose lands **0..-1 f** on 'open' | 5 f (turn to back 1 f, drop 4 f), knees come up last | held 16 f, then a light-beam FX floods on 'door' +6 f; head pops to it +1 f after "he's" | whole body as one card swap per frame; legs fold after the torso drops (legs ~1 f late) | slow push-in | eyes go wide only on the next event |
| #13 17.40 'goes' | rise from a lean over a couch back to upright | starts +3 f after 'goes', upright at +9 f | **6 f calm** (matches G71) | holds; mouth starts on "So" +4 f | head + torso rotate up together; arms swing out to the sides on the way | **eased pull-back/arc during the rise** (camera does half the work) | deadpan face unchanged |
| #13 56.57-56.73 'to buy' | flop onto a couch after a shove | seated lands **-2 f** before 'buy' | **3 f** (stand -> half -> seated legs forward), 2 f settle | held through 'it back' | legs shoot forward on the landing frame | continuous truck right, reveals the cat on the landing | eyes-closed smile, key in lap |
| #24 19.57 ('chair' 19.30 / 'and' 19.70) | stand holding a folded chair -> seated in the open chair | lands +9 f after 'chair', **-3 f before the next word** | 3-4 f; the chair UNFOLDS by substitution (no unfold animation) | held, legs crossed | body drops as one unit | camera keeps arcing left the whole time | eyes-closed smile -2 f before 'and' |
| #24 34.90-35.20 'fall over' | seated body + chair tip over | tip starts **+1 f** after 'fall', on the ground **0 f** on 'over' | 9 f rotation, ~90 deg, accelerating (gravity), no bounce | held on the ground | body and chair are ONE rigid unit; head turned to the lens 3 f before 'business' | static / slight push | **face stays deadpan through the fall** (comedy); wind debris |
| #12 11.00 'feet up' | seated, feet on the desk | **pre-posed**; feet enter frame 0 f on 'feet' | no body move | whole shot | none | **pull-back + crane from a face close-up to a wide, lands on 'feet' 0 f** | none |
| #25 20.5 (catalog 'stand-up') | NOT CONFIRMED: men stay seated and laughing | - | - | - | - | - | label wrong |
Findings: (1) Seated BODIES are frozen in 6/6 clips. Rocking (#10 rocker, #12) is the only seated motion, and it is INFERRED from the catalog, not burst. (2) In-shot sit/stand moves are 3-6 f on ones, with the whole body in one pose swap per frame. Legs arrive ~1 f after the torso. There is no anticipation dip and no hand push. (3) The key lands on the word, or -2..-3 f before the next word, when the move is the result of the phrase. (4) A camera move always runs at the same time (push, arc, truck or pull-back). (5) A comic seated fall keeps the face deadpan and the body+chair rigid.

### 3b. Show a prop to the lens
| clip | staging | key vs noun | drawings | hold | parts | camera | FX / face |
|---|---|---|---|---|---|---|---|
| #02 19.24 '15 minutes' (stopwatch) | **pre-posed** arm out at the side with the stopwatch | prop centred +0 on '15'; prop fills the frame ~0 f on 'minutes' | no body move | 30+ f | arm, head, torso still | **push-in from a wide to an ECU of the prop over ~22 f (eased, starts ~-10 f before '15'), lands on 'minutes'** | smug face fixed |
| #05 10.20 'mirror' | **in-shot raise**, seated: hand from the lap up past the face to beside the head | arrives **-1 f** before 'mirror' | **8 f** on ones (~7 in-betweens), arc crosses IN FRONT of the face | 10 f, then the camera pans to the next character | arm only; head, torso, legs still | static during the raise; pan starts +10 f | mirror glint (white disc) +1..+2 f; eyes blink at the raise start |
| #09 30.0 'stares ... something' (scratch card) | **pre-posed** at chest, both hands, after a 7 f dissolve | prop event: '19' pops out of the card +6 f after 'something', hits the face 0 f on 'jumps' | no body move | 38 f | still | slow push-in | eye squint swaps every 6-8 f |
| #11 13.43 'ticket' | **pre-posed** low in the corner of an iris close-up (after a 6 f iris dissolve from the trash insert) | card lifts/straightens in 1-2 f **ON 'ticket' (0 f)** | 1 pop | to the cut | hand only | slow push | **fast face swaps every 2-6 f** (smile -1 f before 'fishing', O-eyes +2 f, squint, smirk on 'ticket' +1 f) |
| #12 19.27 'paid for this' (phone) | insert of the phone screen first, then a 4 f **dissolve onto the man holding the phone at his chest (pre-posed)** | dissolve lands on 'for'; grin swap **0 f** on 'this' | no body move | 23 f, then dissolve out +1 f after 'first' | still | slight push | O-eye shock -> teeth grin |
| #12 24.60 'emails' (phone thrust at the lens) | phone rises from the bottom of the frame and comes AT the lens | fills the frame **0 f on 'emails'** | **24 f** slow approach (eased), not a snap | the thumb taps 10 f later, spinner | one arm (from the frame edge) | push-in at the same time | screen UI is the FX |
| #25 33.40 'sword' | in-shot raise: sword swings from low diagonal to vertical | vertical **0 f** on 'sword' | 3 f arc | 30+ f; blade snaps 0 f on 'snaps' | arm + sword only | punch-in (scale jump at 0 f; cut vs fast push unclear, INFERRED cut) | glint streak runs up the blade for ~10 f; face deadpan through the snap |
Findings: (1) **4/7 are pre-posed**. The 'show' is done by the CAMERA (push to the prop landing on its noun or number, or an insert then a dissolve). (2) In-shot raises land ON the noun (-1..0 f). The length depends on the size of the prop: a small sword flick takes 3 f, a seated hand-mirror arc 8 f, and a thrust at the lens 24 f. (3) Only the arm moves (head still, as in G150 'raise one'). (4) The prop gets an FX on or just after its noun: a glint +1..+2 f, a prop event, or screen UI.

### 3c. Airborne body
| clip | move | key vs word | timing / drawings | landing / hold | parts | camera | FX |
|---|---|---|---|---|---|---|---|
| #09 7.33-7.80 'a guy got fired' | thrown out of the doors | launch **+2 f** after 'guy'; apex +2..+4 f after 'got'; lands **+1..+2 f after 'fired'** | up 6 f, hang 3-4 f at/above the frame top, down 4-5 f (faster down) | lands seated, legs splayed. Arms flail up for 2 f, then drop with a sad face. Held. | body is a rigid card: arms up, legs dangling. The box flies SEPARATELY, spins and hangs ~1 s (G124 comedy prop) | eased push-in/tilt down before the launch, static during the flight | none; the guard stays rigid |
| #10 44.43-44.53 'dig him up' | bursts up out of a grave | body pops up 5 f, standing **-1..+1 f** on 'up' | head f1, torso f3, standing f5 | held 8 f | rigid body rising straight up | static | dirt clods on ones fly up for 10 f, then fall; a leaf lands on his head |
| #10 44.87 'skip' | skip-hop toward the wife | hop **0..+2 f** on 'skip' | up+across 3 f, lands 1 f, then skip-walk | - | legs tucked, one arm up waving | truck/pan follows from the landing (+3 f) | - |
| #04 37.44 'swing (into) board' | rope swing between ships | starts moving **0 f** on 'swing'; arrives close ~+7 f after 'board' | arc ~25 f from tiny/far to large/near (comes toward the lens); body pendulums slightly after | hangs on the rope | rigid: legs together, one arm up on the rope, O face | pan/tilt follows the arc | rain; others follow at 10-20 f stagger |
| #18 7.5-7.9 'stomach, slips' | group of capsule characters fly in an arc to an exit | arc ~14 f; dissolve to the next set starts +3 f after 'slips' | rigid cards, tiny rotation, stagger ~2-3 f | - | rigid | pan/tilt follows | - |
| #16 31.67 'every' | knocked flying | contact 0 f, exits in 6 f (= G84) | - | - | - | static | star on contact |
| #15 9.0 | catalog 'thrown up' NOT CONFIRMED: the main pirates hop in place under splinter FX; a tiny figure may exit at the top right f0-2 | - | - | - | - | arc left | splinters on ones |
Findings: (1) Airborne bodies are RIGID cards: one pose for the whole flight (arms up, legs dangling or tucked) with no limb animation in the air. (2) The motion is ballistic with a short hang at the apex (3-4 f). The fall is faster than the rise. (3) The launch is keyed just after the subject/verb (+0..+2 f). The landing falls +1..+2 f after the RESULT word ('fired', 'up'). (4) Loose props fly separately and hang longer (the comedy hang). (5) Big arcs come TOWARD the lens with a following pan. Short pops use a static camera with debris FX on ones.

## 4. Builder recipes (frame tables; f0 = anchor word onset)
**R1 sit down / flop (in-shot)**: f-5 standing, face set | f-4 torso drops 1/3 | f-3 torso 2/3, legs still straight | f-2 seated torso, legs half folded (legs 1 f late) | f-1..0 seated, legs forward (a flop adds a 1 f squash on landing per G90) | hold, body frozen. Camera: an eased push or truck runs through the move. Calm = 5 f, flop = 3 f. Anchor = the word that names the result, or -2..-3 f before the next word.
**R2 stand up**: f0 rise starts on the verb or subject pronoun | f+1..+3 torso and legs straighten together, arms hang (energetic 4 f) / f+3..+9 for a calm rise of 6 f with arms swinging out and an eased pull-back or arc | hold 3 f, then the next action (walk) starts on its own word.
**R3 seated hold**: body frozen. Life comes from the face swap (6-10 f) plus the camera (push, or a reveal pull-back that lands on the posture noun, e.g. 'feet up' 0 f). Optional slow rock ±2-3 deg (INFERRED, #10 rocker, not burst-checked).
**R4 comic seated fall**: f-3 hold | f+1 tip starts (body+chair one rigid unit) | f+1..+9 rotate ~90 deg, ease-in (gravity) | f+9 = next word ('over') ground contact, no bounce | face unchanged deadpan.
**R5 show prop, DEFAULT (pre-pose)**: open with the prop already held (arm out or at the chest) | eased push-in from ~-10 f so that the prop is centred on its number/adjective and fills 40-60 % of the frame on its noun (0 f) | prop FX (glint, pop-out) +1..+6 f | the face swaps on the punch word. Alternative: an insert of the prop or screen, then a 4-7 f dissolve onto the holder.
**R6 show prop, in-shot raise**: small flick (sword, card) 3 f arc, landing 0 f on the noun | hand prop to the face from the lap 8 f on ones, arc passing in front of the face, landing -1 f | prop thrust at the lens 24 f eased approach + push-in, filling the frame 0 f on the noun. Arm only; head/torso/legs still. Glint +1..+2 f. Hold 10-30 f.
**R7 thrown / launched**: f(+2 after the subject noun) launch, rigid 'flail' card (arms up, legs dangle) | 6 f rise on ones (ease-out) | 3-4 f hang at the apex (may leave the frame top) | 4-5 f fall (ease-in) | land +1..+2 f after the result word into a seated splay | 2 f arm flail, then a slump + sad face, held. Prop separate: spins 10-17 deg/f, hangs ~1 s (G124). Camera eased push before the launch, static in flight.
**R8 burst up / pop out of the ground**: 5 f rigid rise (head, then torso, then full), standing -1..+1 f on 'up' | debris on ones, up 10 f then falling | hold 8 f | skip-hop 3 f on the next verb, camera follows from the landing +3 f.
**R9 rope swing / long arc**: starts 0 f on the verb, rigid hang pose, ~25 f arc toward the lens with an eased following pan, arrives close ~+7 f after the destination noun, slight pendulum after; group members stagger 10-20 f.

## 5. Notes
- Catalog label check in this sample: 2/16 rows not confirmed (#25 20.5 stand-up, #15 9.0 thrown up), which fits the AUDIT_G113 ~79 % accuracy.
- The 'stand-up' class is mostly mislabelled 'standing' rows (10/14 only describe a standing pose).
- Next gaps to measure (INFERRED order): tool-use per tool (stir, drill, shovel, crank); creep at 30 fps (#25 26.0, #13 2.0, #25 17.5); catch (#07 40.5, #23 44.0).

## G155 test
Clips: characters/g155_sit_stand_v1_vs_rick.mp4 (Rick #02 48.20-50.30 on the left) and characters/g155_chair_fall_v1_vs_rick.mp4 (Rick #24 34.50-35.70), each with a _strip.jpg (every 3rd frame). Script: kit/sit155/ (gen155.py draws one leg card per pose, t155.py builds the shot, compare155.py makes the side-by-side clips). Ours shows Rick's words at his word times.

Matched (on ones, constant keys):
- Stand (R2): the rise starts on "he's" (f4) and he is standing at f8 (+4 f). Torso and legs straighten in the same frames, with the knees one drawing behind. No dip, no hand push, arms hang.
- Sit (R1, calm 5 f): f44 torso 1/3 down with straight legs, f45 2/3, f46 seated torso with half-folded legs, f47 seated. The pose lands on 'open' (f48, Rick f48). The seated body stays frozen during the hold.
- Camera: a slow push-in runs through both moves.
- Chair fall (R4): the body, legs card and chair are one rigid unit that pivots on the chair's back feet. The tip starts on 'fall', with the first visible tilt at f13, and reaches 90 deg on 'over' (f21). No bounce, face deadpan, the shadow blob follows the body, and specks blow past on ones.
- Checked frame by frame: the legs never drop out (one card per frame), the feet stay on the floor, and the chair stays behind the body cards, so nothing passes through it.

New measurements from Rick #24, frame by frame (these update R4):
- The tip angle per frame from f12 is about 5, 10, 15, 25, 35, 45, 55, 65, 80, 90 deg. That is nearly linear with a mild ease-in, not t^2 gravity. We used 0.5t + 0.5t^2.
- **The head stays upright through the whole fall.** It counter-rotates against the body and keeps facing the lens.
- The camera tilts down after the falling body (about 0.15 m over 11 f).
- Seated, he reclines about 10-15 deg in the lawn chair.

Still off:
- The front seated legs read as short straight legs. Rick's #02 seat shows the knees spread and forward with bent shins (3/4 seat), and the hands rest on the bench. This needs a 3/4 seated leg drawing and a hands-on-seat arm pose.
- Rick #02 paces between the rise and the sit, then turns to a back view (1 f) and drops (4 f). Ours just stands there; we did not build the walk or the back-view sit.
- The chair is small next to Rick's lawn chair, and our arms hang instead of resting on the armrests.
- The sets are plain stand-ins (flat wall and floor, flat grass and sky).
- Render cost on the shared 4-core box: about 40-60 s per 540x960 frame at 12 samples.

## G156 test
Clips: characters/g156_airborne_v1_vs_rick.mp4 (Rick #09 7.20-8.53 on the left) and characters/g156_prop_show_v1_vs_rick.mp4. The prop clip has two beats: R5 beside Rick #02 18.80-20.13, then R6 beside Rick #05 9.80-11.13. Each clip has a _strip.jpg (every 2nd frame, Rick on top). Scripts are in kit/air156/: t156air.py, t156prop.py (A|B), gen_legs156.py (dangle and splay leg cards), gen_arms156.py (8 IK-solved arm drawings for the mirror arc, plus the stopwatch and mirror faces), gen_glint156.py and strip156.py. Everything is on ones with constant keys.

Airborne (R7), matched:
- Launch at f6 (+2 after 'guy'). One rigid card for the whole flight: arms 'up', a new dangle leg card (one knee bent), -7 deg tilt.
- 6 f up (eased out), 4 f hang, 4 f down (eased in). Lands seated-splay at f20 (+2 after 'fired'), with a 1 f squash. Rick also lands at f20.
- Hands go to the head for 3 f (Rick 7.87-7.93), then the arms drop and the face turns sad. Held.
- Root x/y carries him toward the lens. The shadow blob stays on the floor and shrinks to 1/(1+0.9h).
- The box leaves the hands at f10, rises, hangs and spins about 13 deg/f, then falls with G125 gravity. It lands beside him at f34 (Rick about f32) and has its own shrinking blob.
- Camera: static, then an eased tilt up with the rise, a hold, and a tilt down that finishes on the landing frame. v1 lagged the landing and cut the head at f20; fixed in v1b, which is the delivered clip.

Prop show, matched:
- A (R5): pre-posed 'lift' arm holding a 3D stopwatch. Nothing on the body moves. An eased push from a wide to an ECU over 22 f (f6-f28) lands on 'minutes'. The face swaps to smug_grin at +1 and the glint shows f30-32.
- B (R6): seated. The hand mirror goes from the lap up in FRONT of the face to beside the head, in 8 drawings on ones (f4-f11). It lands -1 f before 'mirror' (f12). Rick's lift is the same length and lands within about 1 f of ours.
  - Arm only, with a blink on the raise start.
  - The in-front-of-face drawings use FRONT_POSES depth.
  - Glint f13-15. A slow pan starts at f22.

Still off:
- Our airborne figure is smaller than Rick's. Rick fills about 25 % of the frame height on landing; ours fills about 15 %.
- Rick's push in #02 starts about f0, and he reaches the ECU about 2-4 f before 'minutes'. Ours runs f6-f28.
- The seated pose in B reads as standing in front of the bench. The front 'sit' leg card needs the crossed or knees-forward 3/4 seat (same as the G155 note).
- The glint is small next to Rick's white disc.
- The sets are stand-ins. The glass front is a gradient emission and the plaza floor uses a brick texture.
- Render cost: 50-90 s per frame on the shared box with three jobs running.
