# G162 Rick action camera, per action class (Dec 7 2026 23:36Z; thread action-camera; scratch /root/g162/)
Owner order (rule 634): on each action class the camera does exactly what Rick's frames show, and nothing where he holds or where nothing is measured. This doc measures the classes not yet in the 634 list. It does not change the playbook or rules.
Image: `g162_action_camera.jpg` (6 exemplars, 10 frames each with word stamps: phone crash push, reach push, point truck, airborne follow, walk hold, startle push-then-hold).

## 1. Method
- **Rows.** Every catalog class with 5 or more rows (ALL.tsv, 757 rows). Five rows per class were picked at random (seed 162), preferring `trace=yes` and one per video. The classes already in 634 (vehicle, standing holds, effort) were skipped or kept only as context. Each row was checked by eye on a word-stamped strip (10 frames over the row ±0.7 s, `/root/g162/sheet.py`, sheets `/root/g162/sh/s00-s20.jpg`). Rows whose action was not on screen were dropped or relabelled (for example #6 'hit' = a grab, #137 'drink' = binoculars). This left **104 examples in 26 classes**.
- **Camera probe.** The G148 kit (ORB + RANSAC similarity per frame at 270x480, caption band masked) was run on every whole video (`probev.py`, `v<NN>.json`). It was run a second time on each example window using only the frame edges (left and right 25 % and top 22 %), so that the characters, which sit in the middle, leak less (`probe_edge.py`). The edge probe is used when it tracks 80 % or more of the frames; otherwise the full-frame probe is used. The two probes agree on the move family in 69/97 examples, and disagreements are flagged in the table. Frames with an inlier fraction under 0.4 are dropped, then a 5-frame median is applied.
- **Per example.** The key word is the action's verb or noun, read on the strip and snapped to the json3 word onset. The shot window was set by eye. Measures:
  - **Action window** = -15..+20 f around the key word: cumulative zoom (%), pan (fraction of W) and tilt (fraction of H).
  - **Move type:** hold if zoom < 1.5 % and translation < 0.02. 'slow' if the rate is < 5 %/s. Otherwise the dominant component: push or pull vs pan/truck vs tilt/crane. A 2D probe cannot tell pan from truck or tilt from crane.
  - **Main move in the shot:** the contiguous run of frames whose speed is above 15 % of the peak, with its start and landing frame vs the word and its G148 shape (peak position < 0.3 = snap-start, > 0.7 = slow-build, else ease-in-out; 'continuous' = it fills the shot window).
  - **End framing** by eye from the strip.
- **Verdict rule.** "Default" needs 75 % or more of a class's examples in one move family. Below that the class gets guidance with the rate printed. "Coupled" = a move of 10 % or more zoom, or 0.10 W/H or more translation, inside the action window.
- **Caveats (all numbers INFERRED from a 2D probe).**
  - Character motion can still leak into the estimate.
  - Crash pushes blur the frame and lose tracking, so their zoom is a LOWER bound. For example, #244's crash push is about ×5 by its per-frame scale (34-65 px/f for 11 f), but the probe reports +39 %.
  - Dissolves were cut out by eye.
  - n = 3-5 per class. Treat every verdict as a candidate until a second reader repeats it.

## 2. Per-class verdicts
| class (catalog rows) | n | move family in the action window | coupled move | verdict | numbers |
|---|---|---|---|---|---|
| **phone** (14) | 5 | push 4, truck 1 | 4/5 | **DEFAULT (80 %): push toward the phone or the face** | 2 crash pushes, about 11-13 f to an ECU: #244 lands on the phone noun 'lottery' (-5..-1 f, ending on the phone keypad); #179 lands +6..+18 f on the face. 2 slow pushes of +5..+18 % over the shot (snap-start). The 5th example trucks with a phone sliding across a table (#177). End framing: phone or face close-up. |
| **bend / reach** (17) | 4 | push 3, truck 1 | 4/4 | **DEFAULT (75 %): eased push-in across the reach** | +25..+34 %; starts -3..-20 f (median -9), lands -1..+43 f (median +29); shapes slow-build, ease-in-out and snap-start, one each. End framing: medium/close on the hand + object (pardon scroll, button). |
| **airborne / thrown / swing** (8) | 5 | push 3, truck 2, all FOLLOW the body | 5/5 | **DEFAULT (100 % move): the camera follows the flying body** | zoom +14..+107 % (median +58 %) plus pan 0.19-0.37 W toward the travel; starts -13..-29 f before the word (snap-start or continuous) and runs to +2..+35 f; ends medium on the body. |
| creep / sneak (6) | 4 | push 3, pull 1 | 3/4 | **DEFAULT, weak (75 %): slow push-in during the sneak** | +13..+21 %, from -11..+10 f to -6..+27 f. Ends wide or medium. 2 of the examples are from one scene (#25), so INFERRED. |
| startle / recoil (20) | 5 | push 3 (incl. #637 by eye), pull 1, truck 1 | 5/5 | guidance: **always a move**, push 60 % | push +13..+26 % from about -10 f; pulls -29 % on a smash-through (#430). A big dolly happens when the startle is a travelling event (#75). |
| carry (25) | 4 | pull 2, push 1, truck 1 | 4/4 | guidance: **always a move**, direction varies (pull 50 %) | 15-40 %, or 0.2-0.35 W; snap-start 2/4; starts -2..-31 f. |
| fall (9) | 4 | pull 2, truck 2 | 4/4 | **moves with the fall** (already rule 634 fall v6); direction varies | pull -13..-26 % or truck 0.09-0.2 W over 13-90 f |
| run (5) | 3 (+1 dup) | push 2, hold 1 | 1/3 | guidance: push 67 % | +2..+43 %; continuous through the shot. #415 is a hold. |
| stand-up (14) | 3 | push 2, truck 1 | 2/3 | guidance: push 67 % (matches G155 "eased push runs during the move") | +3..+70 % |
| hit / strike (17) | 4 | push 2, truck 2 | 2/4 | **varies** (push 50 %) | push +3..+23 % landing -13..-2 f before the hit word |
| talk gesture (63) | 4 | push 2, hold 1, truck 1 | 2/4 | **varies, mostly a slow drift**: no move keyed to the gesture | push +5..+13 % across the shot; slow-build push to a close two-shot after the line (#175 +3..+25 f) |
| laugh (16) | 5 | push 3, truck 2 | 2/5 | **varies**: a slow push or drift of +4..+14 %, not keyed to the laugh | 3/5 below 0.1 W or 10 % |
| talk/listen lean (55) | 5 | pull 2, push 1, truck 1, tilt 1 | 3/5 | **varies** (pull 40 %) | |
| walk (83) | 5 | pull 2, truck 1, push 1, hold 1 | 2/5 | **varies** (G66/G96 follow/hold rules stand) | |
| take / grab (14) | 5 | truck 2, push 1, pull 1, hold 1 | 2/5 | **varies**, mostly a drift | the one push lands -6 f before the object noun on a close-up of the hand + gun (#165, +35 %, 10 f) |
| throw (9) | 4 | push 2, pull 2 | 3/4 | **varies** (50/50) | |
| put-down (10) | 5 | push 2, pull 2, hold 1 | 3/5 | **varies** | |
| sit (37) | 4 | truck 2, push 1, tilt 1 | 3/4 | **varies** (G155 push/truck during the sit stands) | |
| celebrate (7) | 5 | truck 2, push 2, crane 1 | 3/5 | **varies** | crane up with a raised bell (#197) |
| point (11) | 5 | truck 3, push 2 | 2/5 | **varies** (truck 60 %) | the truck moves to the pointed-at thing when it is off screen (#615, 0.12 W, -4..+24 f, lands on the noun = G100) |
| tool-use, non-rotary (31) | 4 | pull 2, push 1, truck 1 | 3/4 | **varies** (rotary tools: G159 push) | |
| eat / drink (5 + 1) | 4 | push 2, pull 2 | 3/4 | **varies**; labels weak | the cup-reflection pull-out (#399, -83 % + crane) is a transition, not the drink |
| body-turn (28) | 4 | hold 2, truck 1, push 1 | 2/4 | **NOT MEASURED**: no body turn visible in any of the 4 bursts (labels wrong) | no camera move per 634 until measured |
| kneel / crouch (6) | 2 | hold 1, slow truck 1 | 0/2 | **holds** (n=2, weak) | |
| look (binoculars) | 1 | truck | 1/1 | n=1, not enough | |
| hug/handshake (2), fight, cry, enter/exit, write/type | 0-3 rows | - | - | **not measured** (< 5 rows, or no rows; contact = G126, entrance = G123) | no move per 634 |

Overall: 8 of 104 action windows are a true hold (talk gesture #220, walk #422, take #729, put-down #682, run #415, kneel #350, and the two unconfirmed 'turns'). 10 more are slow drifts (< 5 %/s). Rick's camera is usually moving, but in most classes the move is NOT tied to the action: it is the shot's continuous drift or push (G74, G148). Only phone, reach, airborne and (weakly) creep show one move family at 75 % or more.

## 3. Builder recipes (frame keys vs the key word's onset, 30 fps; ease per G148)
- **phone** (DEFAULT): when the phone is narrated (call, text, screen noun), crash push from medium to an ECU of the phone or face. Two variants:
  - Crash push: keys at -6 f (start, medium) and +5 f (ECU, ×4-5 scale). The peak speed falls on the phone noun (-1..+2 f), easing out over the last 3 f.
  - Otherwise: a snap-start slow push of +6..+18 % across the shot.
  - End close on the phone or the face.
- **reach / bend to an object** (DEFAULT): push-in of +25..+34 %, key at -9 f (start; range -3..-20) and landing key at +29 f (range -1..+43), slow-build or ease-in-out. Frame ends medium-close on the hand + object.
- **airborne / thrown / rope swing** (DEFAULT): follow the body. Start key at -15..-30 f (snap-start), with zoom +15..+100 % and a pan of 0.2-0.4 W in the travel direction. End key +2..+35 f, medium on the body. No cut during the flight.
- **creep / sneak** (weak default, INFERRED): slow push of +13..+20 % across the sneak shot, start about -10 f, land about +25 f.
- **startle, carry, fall**: Rick always moves here, but not in one direction. Pick from the printed rates (startle push 60 %; carry pull 50 %; fall follow per 634). This is not a default.
- **All "varies" classes** (talk gesture, laugh, listen, walk, take, throw, put-down, sit, celebrate, point, hit, non-rotary tools, eat/drink): NO class-specific action move. The shot keeps the generic G74/G148 behaviour (slow push or drift, eased), and any move is chosen by the shot or narration (noun reveal G100, counts G145, turn words G136), not by the action.
- **Not measured** (body-turn, kneel, look, hug/handshake, fight, cry, enter/exit, write/type): no camera move per 634 until measured.

## 4. Per-example table
Columns: camera on the action = -15..+20 f around the key word; zoom and pan/tilt over that window; main move = the shot's dominant move run, frames vs the word. "full/edge probes disagree" = the two ORB masks gave different move families (lower confidence).
| class | # | vid | word t | key word | burst check (what the frames show) | camera on the action (-15..+20 f) | zoom | pan/tilt (W/H) | main move vs word: start..land f (len, shape) | end framing | note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| airborne | 98 | 04 | 37.44 | swing | pirate rope swing | push | +107% | -0.37/+0.11 | -13..32 (46 f, continuous (fills shot)) | M |  |
| airborne | 227 | 09 | 7.80 | fired | man thrown out of door | pan/truck | +14% | +0.19/-0.11 | -29..2 (33 f, snap-start) | M |  |
| airborne | 273 | 10 | 44.88 | skip | dig him up, he skips | push | +27% | -0.24/+0.06 | 2..22 (21 f, snap-start) | M | full/edge probes disagree |
| airborne | 433 | 15 | 8.96 | storm | pirates blown back | push | +100% | +0.88/+0.02 | -18..35 (54 f, continuous (fills shot)) | M |  |
| airborne | 546 | 18 | 7.84 | slips | pill slips into stomach | pan/truck | +58% | +0.96/-0.08 | -28..4 (33 f, slow-build) | M | full/edge probes disagree |
| bend/reach | 66 | 03 | 23.20 | end | worker lays rails | pan/truck | +7% | -0.19/-0.03 | 18..22 (5 f, slow-build) | C | full/edge probes disagree |
| bend/reach | 134 | 06 | 0.36 | button | guard reaches to button | push | +34% | -0.03/+0.02 | -9..43 (53 f, snap-start) | M |  |
| bend/reach | 468 | 16 | 1.68 | crime | knight reaches for pardon scroll | push | +28% | +0.03/-0.03 | -3..29 (33 f, slow-build) | 2 (scroll) |  |
| bend/reach | 598 | 21 | 14.32 | check | doctor reaches to patient | push | +25% | +0.20/+0.01 | -20..-1 (20 f, ease-in-out) | W |  |
| carry | 233 | 09 | 23.16 | what | man carries box, walks to lens | push | +11% | -0.06/-0.06 | -18..-7 (12 f, snap-start) | C |  |
| carry | 450 | 15 | 39.76 | carcass | man carries crate/bombs | pull | -23% | +0.09/-0.00 | -22..3 (26 f, snap-start) | M |  |
| carry | 664 | 23 | 14.90 | guy | two men hold up a newspaper | pan/truck | +7% | +0.22/-0.02 | -31..-2 (30 f, ease-in-out) | 2 |  |
| carry | 727 | 25 | 9.10 | shows | man shows bomb to captain | pull | -40% | -0.34/+0.14 | -2..20 (23 f, ease-in-out) | 2 | full/edge probes disagree |
| celebrate | 52 | 02 | 64.08 | exact | inmate flex/rage | push | +5% | +0.00/+0.01 | -6..2 (9 f, snap-start) | C |  |
| celebrate | 197 | 08 | 19.90 | Bahamas | man raises bell | tilt/crane | -2% | +0.03/-0.29 | -31..18 (50 f, slow-build) | P (bell) | full/edge probes disagree |
| celebrate | 300 | 11 | 35.56 | finally | man cheers arms up while waiting | pan/truck | -1% | -0.13/+0.01 | -51..81 (133 f, snap-start) | M |  |
| celebrate | 605 | 21 | 28.00 | comes | man in money rain arms up | pan/truck | -8% | -0.14/+0.02 | -4..14 (19 f, snap-start) | M | full/edge probes disagree |
| celebrate | 746 | 25 | 31.10 | something | man raises cymbals, crowd joins | push | +10% | -0.02/+0.06 | -22..33 (56 f, continuous (fills shot)) | M | full/edge probes disagree |
| creep | 10 | 01 | 22.16 | sneaks | tiny figure sneaks in field (wide) | pull | -6% | +0.00/+0.01 | 6..29 (24 f, continuous (fills shot)) | W |  |
| creep | 341 | 13 | 1.80 | every | burglar climbs in through window | push | +13% | +0.10/-0.03 | -10..27 (38 f, continuous (fills shot)) | M | full/edge probes disagree |
| creep | 735 | 25 | 18.00 | sneaks | captain asleep, figure sneaks out | push | +20% | +0.10/-0.00 | -11..-6 (6 f, slow-build) | W |  |
| creep | 736 | 25 | 18.00 | sneaks | sneaks out gate | push | +18% | -0.10/-0.04 | 10..22 (14 f, snap-start) | W | full/edge probes disagree |
| eat/drink | 31 | 02 | 13.28 | love | inmates eat at table | push | +34% | -0.04/+0.02 | 15..23 (9 f, slow-build) | W |  |
| eat/drink | 399 | 14 | 20.76 | ripple | emperor cup: reflection, pull out to him | pull | -83% | -0.42/+0.51 | 3..23 (21 f, ease-in-out) | C |  |
| eat/drink | 538 | 18 | 2.32 | swallow | swallows a pill with water | slow push | +3% | -0.01/+0.01 | -2..24 (27 f, continuous (fills shot)) | C | full/edge probes disagree |
| eat/drink | 658 | 23 | 4.40 | watches | miner seated with cup (no eat visible) | pull | -26% | +0.13/-0.01 | -7..1 (9 f, snap-start) | M |  |
| fall | 41 | 02 | 38.56 | within | prisoners fall through floor | pull | -14% | -0.00/-0.01 | -6..6 (13 f, continuous (fills shot)) | W |  |
| fall | 167 | 07 | 17.24 | face | cowboy falls face down | pull | -26% | +0.20/-0.04 | -16..27 (44 f, ease-in-out) | M | full/edge probes disagree |
| fall | 173 | 07 | 29.16 | goes | duelers fall over | pan/truck | +13% | -0.20/-0.05 | -39..50 (90 f, slow-build) | M |  |
| fall | 192 | 08 | 12.50 | bike | falls off bike | pan/truck | +9% | -0.09/+0.06 | 14..34 (21 f, slow-build) | W |  |
| hit/strike | 158 | 07 | 0.64 | gun | gun fires (shot), then cut to the bullet | push | +3% | -0.01/-0.00 | -17..-2 (16 f, continuous (fills shot)) | M |  |
| hit/strike | 366 | 13 | 38.60 | this | bat swing down at window | pan/truck | +11% | +0.13/+0.03 | -33..5 (39 f, ease-in-out) | M |  |
| hit/strike | 673 | 23 | 26.10 | smashes | pickaxe smash at wall | pan/truck | +3% | +0.08/-0.01 | 17..39 (23 f, ease-in-out) | C |  |
| hit/strike | 752 | 25 | 40.70 | swing | hammer swing w/ sparks; camera pushes in on the swing | push | +23% | -0.09/-0.02 | -26..-13 (15 f, ease-in-out) | M |  |
| kneel | 264 | 10 | 24.52 | twitch | kneeling body twitches | slow pan/truck | +2% | -0.05/+0.00 | 2..33 (32 f, slow-build) | M |  |
| kneel | 350 | 13 | 15.60 | looks | officer crouches/looks behind couch | hold | +0% | -0.01/-0.00 | - | C |  |
| laugh | 9 | 01 | 21.48 | laughs | rival laughs behind telescope | pan/truck | +7% | -0.09/+0.03 | -11..15 (27 f, ease-in-out) | M |  |
| laugh | 111 | 05 | 16.76 | biggest | farmer grins at mirror | push | +14% | +0.08/+0.01 | 20..26 (7 f, slow-build) | 2 | full/edge probes disagree |
| laugh | 401 | 14 | 22.72 | laughed | banquet guests laugh | slow pan/truck | -4% | +0.04/+0.00 | 3..27 (25 f, slow-build) | W |  |
| laugh | 526 | 17 | 31.28 | Attack | man laughs in a hall line | push | +6% | +0.00/+0.00 | -27..38 (66 f, continuous (fills shot)) | W | full/edge probes disagree |
| laugh | 678 | 23 | 36.60 | laughs | top-hat man laughs, crowd | push | +13% | +0.06/+0.07 | 102..121 (20 f, slow-build) | W | full/edge probes disagree |
| listen/lean | 370 | 13 | 46.20 | family | family on couch | pan/truck | -12% | -0.85/+0.07 | -25..34 (60 f, ease-in-out) | W |  |
| listen/lean | 410 | 14 | 33.44 | night | man asleep/listening, close | pull | -24% | -0.06/-0.15 | 5..21 (17 f, slow-build) | C |  |
| listen/lean | 482 | 16 | 18.20 | forgiven | knight leans at pardon booth | push | +33% | -0.05/-0.07 | -25..21 (47 f, continuous (fills shot)) | 2 (close) |  |
| listen/lean | 505 | 17 | 4.16 | nothing | vikings listen | pull | -9% | +0.02/-0.00 | -2..14 (17 f, slow-build) | W |  |
| listen/lean | 749 | 25 | 36.70 | crowded | camp crowd leans in | slow tilt/crane | -0% | -0.00/+0.03 | -32..-6 (27 f, ease-in-out) | M (pot) | full/edge probes disagree |
| look | 137 | 06 | 11.36 | eyes | guard looks through binoculars | pan/truck | +10% | -0.10/+0.04 | -39..5 (45 f, ease-in-out) | M | full/edge probes disagree |
| phone | 177 | 07 | 37.96 | phone | phone slides across table | pan/truck | +0% | -0.18/+0.01 | 69..81 (13 f, ease-in-out) | P (phone on table) |  |
| phone | 179 | 07 | 43.52 | body | man at table looks at phone | push | +302% | +0.68/+0.16 | 6..18 (13 f, slow-build) | C (face ECU) |  |
| phone | 244 | 09 | 49.72 | lottery | man calls, push to the phone | push | +39% | +0.06/-0.01 | -5..-1 (5 f, ease-in-out) | P (phone ECU) |  |
| phone | 319 | 12 | 19.28 | for | man holds up phone (G153 #12 19.27) | push | +5% | -0.02/+0.01 | 3..23 (21 f, continuous (fills shot)) | C | full/edge probes disagree |
| phone | 347 | 13 | 12.92 | losing | man on wall phone | push | +18% | -0.01/+0.02 | -17..12 (30 f, snap-start) | M |  |
| point | 224 | 09 | 2.00 | winner | man points at scratch card | push | +4% | -0.00/-0.01 | -13..-10 (4 f, ease-in-out) | C |  |
| point | 387 | 14 | 4.28 | out | emperor points/gestures out | push | +9% | +0.00/+0.00 | -28..9 (38 f, ease-in-out) | M |  |
| point | 473 | 16 | 8.84 | Stealing | man points at sins board | slow pan/truck | +2% | -0.02/+0.01 | 9..24 (16 f, slow-build) | M |  |
| point | 615 | 21 | 52.84 | points | driver points at box (off screen) | pan/truck | +7% | -0.12/+0.03 | -4..24 (29 f, slow-build) | M (box enters) |  |
| point | 732 | 25 | 14.80 | Get | man points: get out of my tent | pan/truck | -7% | +0.22/-0.01 | -1..27 (29 f, snap-start) | 2 |  |
| put-down | 210 | 08 | 48.60 | pays | man pays at stand | pull | -37% | -0.23/+0.23 | -10..-2 (9 f, snap-start) | M |  |
| put-down | 249 | 09 | 55.36 | never | man with box of cards | push | +106% | -0.15/-0.01 | -25..18 (44 f, slow-build) | C |  |
| put-down | 281 | 11 | 4.32 | Sorry | clerk puts down card | push | +16% | +0.03/+0.12 | -14..2 (17 f, ease-in-out) | C |  |
| put-down | 483 | 16 | 22.92 | stamped | stamps paper | pull | -4% | -0.00/-0.00 | -23..5 (29 f, continuous (fills shot)) | W |  |
| put-down | 682 | 23 | 45.23 | bottles | puts down case | hold | -0% | -0.01/-0.00 | - | W |  |
| run | 415 | 14 | 37.16 | ran | man ran (cut) | hold | -0% | -0.00/+0.00 | - | W |  |
| run | 434 | 15 | 8.96 | storm | pirates run/stagger on deck | push | +100% | +0.88/+0.02 | -18..35 (54 f, continuous (fills shot)) | M | same clip as #433 |
| run | 644 | 22 | 39.50 | charges | army charges | push | +43% | -0.05/-0.03 | -8..26 (35 f, continuous (fills shot)) | W |  |
| run | 687 | 23 | 54.40 | runs | man lights fuse and runs | slow push | +2% | +0.00/-0.01 | -16..4 (21 f, continuous (fills shot)) | M | full/edge probes disagree |
| sit | 68 | 03 | 27.52 | canyon | passenger seated on train (pre-posed) | push | +57% | +0.00/+0.00 | -17..0 (18 f, snap-start) | M |  |
| sit | 108 | 05 | 8.16 | sits | man seated by window (pre-posed) | tilt/crane | +2% | -0.02/+0.05 | 3..11 (9 f, snap-start) | C | full/edge probes disagree |
| sit | 298 | 11 | 32.88 | waits | man seated waiting (pre-posed) | pan/truck | +4% | -0.15/+0.00 | -5..23 (29 f, continuous (fills shot)) | M |  |
| sit | 383 | 13 | 56.72 | buy | flops onto couch (G153) | pan/truck | +30% | -0.35/+0.07 | -11..20 (32 f, snap-start) | M |  |
| stand-up | 44 | 02 | 48.32 | he's | inmate stands from bench (G153) | slow push | +3% | -0.00/+0.00 | 4..36 (33 f, slow-build) | M | full/edge probes disagree |
| stand-up | 54 | 03 | 2.00 | every | walker on rails turns and walks | pan/truck | -23% | -0.38/+0.06 | 2..19 (18 f, slow-build) | M (back) | full/edge probes disagree |
| stand-up | 351 | 13 | 17.40 | goes | officer rises from behind couch | push | +70% | +0.34/+0.15 | -12..36 (49 f, ease-in-out) | C |  |
| startle | 75 | 03 | 52.24 | pushing | man on rails startled by heat | pan/truck | +30% | -0.66/+0.16 | -26..51 (78 f, slow-build) | M |  |
| startle | 260 | 10 | 19.40 | You | spooked man | push | +13% | -0.02/+0.01 | -10..8 (19 f, snap-start) | 2 |  |
| startle | 430 | 15 | 6.52 | smash | man smashes through ship wall | pull | -30% | +0.17/-0.06 | 7..48 (42 f, continuous (fills shot)) | M | full/edge probes disagree |
| startle | 637 | 22 | 25.70 | slaps | man slapped | push (by eye) | -27% | +0.10/+0.05 | 3..13 (11 f, ease-in-out) | M | by eye: push-in -28..-19 f before the slap, then hold; dissolve +9 f (ORB lost, FX leak) |
| startle | 757 | 25 | 56.30 | hammer | samurai lifts hammer, startled | push | +26% | -0.02/+0.12 | -11..21 (33 f, ease-in-out) | M | full/edge probes disagree |
| take | 6 | 01 | 15.80 | hammer | grabs a hammer | pan/truck | -4% | +0.14/-0.01 | -43..-16 (28 f, snap-start) | M |  |
| take | 148 | 06 | 38.28 | lifts | lifts glass dome | pan/truck | +1% | -0.06/-0.00 | 6..41 (36 f, continuous (fills shot)) | M |  |
| take | 165 | 07 | 14.36 | gun | hand grabs gun from holster | push | +34% | +0.02/+0.11 | -15..-6 (10 f, ease-in-out) | P (hand+gun) |  |
| take | 484 | 16 | 23.32 | paper | stamps paper at booth | slow pull | -2% | -0.00/-0.00 | -29..-3 (27 f, snap-start) | W | full/edge probes disagree |
| take | 729 | 25 | 11.50 | tosses | captain tosses/takes | hold | +1% | -0.00/-0.00 | - | W | full/edge probes disagree |
| talk gesture | 35 | 02 | 21.36 | stopwatch | man at door raises stopwatch hand | push | +13% | -0.07/+0.01 | -21..14 (36 f, continuous (fills shot)) | M |  |
| talk gesture | 175 | 07 | 34.36 | face | two men, one gestures while talking | slow push | +5% | -0.01/-0.01 | 3..25 (23 f, slow-build) | 2 (close) |  |
| talk gesture | 220 | 08 | 69.00 | Jerry | man in bed talks with hand gestures | hold | -0% | -0.01/-0.00 | - | M |  |
| talk gesture | 427 | 15 | 3.12 | lucky | pirate raises mug talking | pan/truck | -15% | -0.30/-0.04 | -20..-15 (6 f, snap-start) | M |  |
| throw | 107 | 05 | 7.36 | dollar | crowd tosses bills | push | +15% | +0.03/+0.03 | -26..-9 (18 f, ease-in-out) | M |  |
| throw | 246 | 09 | 51.88 | Okay | man tosses item over shoulder | pull | -11% | -0.02/-0.03 | 17..23 (7 f, slow-build) | C | full/edge probes disagree |
| throw | 428 | 15 | 3.12 | lucky | mug flies out of hand | pull | -12% | +0.01/+0.01 | -12..18 (31 f, slow-build) | M | full/edge probes disagree |
| throw | 737 | 25 | 19.20 | rolls | rolls barrel out | push | +5% | +0.00/-0.01 | -26..-13 (14 f, snap-start) | W |  |
| tool-use | 51 | 02 | 58.16 | calm | inmate knits | pull | -20% | -0.07/+0.16 | 46..117 (72 f, ease-in-out) | M |  |
| tool-use | 99 | 04 | 43.16 | sailors | chef stirs a pot | pull | -43% | -0.41/-0.12 | 0..28 (29 f, continuous (fills shot)) | M |  |
| tool-use | 181 | 07 | 49.04 | decision | telegraph key tap | pan/truck | -7% | +0.13/-0.02 | -23..-7 (17 f, ease-in-out) | C -> cut to P |  |
| tool-use | 620 | 22 | 0.10 | drilled | drill on a wall | slow push | +2% | -0.00/+0.00 | 24..28 (5 f, slow-build) | M -> cut to P |  |
| turn | 64 | 03 | 21.28 | one | man turns head; whip to the rails | pan/truck | +36% | +1.28/-0.16 | -6..8 (15 f, ease-in-out) | ground (whip) |  |
| turn | 479 | 16 | 15.56 | chest | king front, no turn visible | hold | +2% | +0.00/+0.00 | - | C |  |
| turn | 521 | 17 | 25.56 | messenger | king turns to messenger | push | +110% | +0.06/+0.02 | -14..2 (17 f, slow-build) | C | full/edge probes disagree |
| turn | 585 | 19 | 36.28 | tokens | man front, no turn visible | hold | +1% | -0.00/-0.00 | - | C |  |
| walk | 39 | 02 | 29.12 | out | guards walk prisoner out | pull | -10% | -0.05/-0.01 | -9..32 (42 f, snap-start) | 2 | full/edge probes disagree |
| walk | 76 | 03 | 54.72 | hottest | man walks along rail on hot day | pull | -8% | -0.04/-0.04 | 38..57 (20 f, slow-build) | M -> tilt to rails | full/edge probes disagree |
| walk | 422 | 14 | 44.92 | back | guards walk prisoner up hill (in place) | hold | -1% | -0.00/-0.00 | - | M |  |
| walk | 556 | 18 | 25.64 | kicks | crowd walks to clinic door | push | +197% | -0.05/-0.00 | -33..30 (64 f, continuous (fills shot)) | W (door) |  |
| walk | 573 | 19 | 16.00 | in | walks off into arcade | pan/truck | -4% | -0.22/-0.01 | -19..10 (30 f, continuous (fills shot)) | M (back) |  |

## 5. Files
Scratch `/root/g162/`: probev.py (whole-video probe, v<NN>.json), probe_edge.py (edge-masked probe, edge.json), meas2.py (window measures, meas_full/meas_edge.json), final.py (merge + verdict tallies, final.json), ex.py (the 104 confirmed examples with key words and windows), sheet.py + sh/ (word-stamped confirmation strips), doc.py (table).
