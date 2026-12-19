# Rick (@RicksClips3000): prop handling recipe for the Blender post-pass

Sources: the inventory `new-analysis-5/inventory/occurrences_actions.csv` (89 prop-related rows, including 10 holds; a few rows such as feet lifts and arm retracts are not about props), frame-log quotes, and 13 occurrences checked frame by frame across 6 videos (03, 04, 10, 12, 22, 24). 30 fps; frame numbers are 1-based.
Labels: **M** = measured (seen in the frames or stated in a log). **I** = inferred.

## Recipe table

| Sub-action | Duration (frames) | Motion type | Anticipation / overshoot / settle | Holds | Hands / arm | Body / head | Prop path |
|---|---|---|---|---|---|---|---|
| Reach to grab | median 4, IQR 3-6, range 1-14 (n=23) **M** | snap 13, tween 7, redraw 3 **M** | anticipation 0 in 23/23; overshoot 0; settle 0-1 f (4 f hold in 1 case) **M** | object stays still until contact; after the grab the pose holds 3-11 f **M** | one hand in about 90% of cases; both hands only for a two-handed prop (lid, can) **M**. Noodle arm, usually near-straight (elbow 140-180) when the arm reaches out to a target; bent (elbow 50-120) for near-body or overhead targets **M** | torso rigid; head and eyes do NOT turn to the prop first (lead 0 f; the face stays to camera) **M** | hand travels straight or slightly curved to the target; often the arm "appears" already halfway out (1-f snap from hidden or at the side) **M** |
| Contact / attach | 0 f: the prop moves with the hand from the contact frame **M** | snap-attach **M** | no squash, no grip-close frame **M** | hand rests on the prop 1-4 f before it moves (door 208-212, can 1419-1422) **M** | a round mitten-dot or a plain line end; **no finger or grip drawings ever** (one exception: an open hand of 4 fingers on an empty-hand drop, 14 f124) **M** | n/a | the prop is fixed to the hand: no lag and no slide **M** |
| Lift (to mouth / up) | median 5, IQR 3-8 (n=21; cup sips 2-5) **M** | tween 12, snap 6, redraw 3 **M** | anticipation 0; overshoot 0; settle 0-1 **M**; travel eases out (phone, 2.1 then 0.8 %W per frame) **M** | hold at the top 5-13 f (sip 1244-1256 = 13 f; bite 383-388 = 6 f) **M** | forearm only; upper arm and torso rigid **M** | head does not dip to meet the cup **M** | straight vertical path, no rotation for cups and mugs **M**; boards and lids rotate 15-70 deg during the lift **M** |
| Lower / set down / drop | median 3.5, IQR 2-5 (n=18) **M** | snap 8, tween 8, redraw 2 **M** | anticipation 0; stops dead on the surface (0 overshoot, 0 bounce) **M** | hand stays on the set-down prop 4 f, then leaves (04 f1419-1422) **M** | one hand **M** | no bend for set-downs at counter height **M** | down plus sideways, near-straight, no rotation **M**; a lowered newspaper tilts about 15 deg **M** |
| Return after the lower | the lower is shorter than the lift (snap 2 f vs tween 5 f for the cup in 12; 1 f for the sandwich in 03) **M** | snap | none | n/a | n/a | often lands on a face swap on the same frame (12 f1257 grin, 03 f1069) **M** | n/a |
| Hand over | the two arms reach at the same time with a 2-f stagger (03 593 and 595) **M**; exchange 3-12 f; giver's arm leaves 1-2 f after the receiver takes the prop **M** | snap or tween **M** | 0 | the prop is held between both hands 2-4 f (10 f1228-1230; 03 f597-605) **M** | one hand each, arms meet near the midpoint, near-straight **M** | bodies do not lean or step **M** | translates rigidly with a constant angle, then snaps to the receiver's carry angle in 1 f (shovel 10 f606) **M** |
| Hold while acting | holds of 10-170 f, median 41 (n=10) **M** | none (frozen) | none | prop and arm completely rigid; only the face, mouth and blinks change **M** | carry hand fixed; the free hand can gesture or reach (doctor 10 f793) **M** | body still **M** | prop locked to the hand, no sway or bob **M** |
| Low prop (floor) | crouch 2 f (torso 6 to 59 deg, 24 f7-9) **M**; place 3-4 f; release at f12 **M** | snap into the crouch, tween for the hand **M** | settle 1 **M** | hold the crouch after the release **M** | arm hangs down from the bent torso **M** | torso bends about 60 deg at the hip, knees about 120 deg; **the head stays upright, facing the camera** **M**. Variant: the character sinks behind the counter (3 f, 04 f1371-1373), the prop is picked up off-screen, then the character rises 4 f with the prop fading in (1379-1382) **M** | straight down **M** |
| Catch | 0-1 f: the prop is in the hand on the next frame, already upright, with no in-between **M** (n=2) | snap | 0 overshoot, 0 settle; hold 11 f **M** | n/a | arm raised and bent **M** | none | spins about 45-90 deg per frame in flight on an arc (24 f921-927), stops spinning on the frame it is caught **M** |
| Twirl / re-pose | twirl redrawn on ones, about 90 deg per frame (03 f1351-1366); re-pose 1-f snap **M** | redraw / snap | 0 | n/a | arm redrawn every frame **M** | body rigid **M** | n/a |

Heavy vs light props: Rick draws no difference in weight. Cans, shovels, axes and cups all use the same timing, with no strain pose, no anticipation and no sag **M** (n is small: can, shovel, axe, crate lid). A heavy prop gets two hands at chest height (oil can) **M**. Throws are the only actions with anticipation (2-7 f wind-up) **M**.

Camera:
- **No cut on a grab** in any checked case **M**.
- The ongoing camera move just keeps going (03 slow push, 10 bribe pull-back, 12 truck) **M**.
- The camera pushes in on a story-beat reach (22 f741, "reaches") **M**, pans to follow a set-down and back (04 f1413-1431) **M**, and whips after a thrown prop (03 f631) **M**.

Never shown by Rick:
- grip or finger drawings
- hand pre-shaping
- anticipation before a reach or lift
- overshoot or bounce on contact
- prop lag or follow-through on light props
- eyes leading toward the prop
- strain on heavy props

### Post-pass rules (I, from the above)
1. Make a reach 4 f with linear-to-ease-out interpolation, or a 1-f snap when the arm starts hidden. Hold contact 1-2 f.
2. Parent the prop to the hand bone on the contact frame (a hard switch of the Child Of constraint, no blend).
3. Lift over 3-5 f with ease-out. Hold at the top 6-13 f. Lower as a 2-f snap timed to a face swap.
4. Use constant interpolation on the head and torso during the reach. Do not add look-at.
5. Low props: bend the hip to 60 deg over 2 f with the head counter-rotated to stay upright, or hide the character behind furniture and fade the prop in over 3 f.
6. Do not cut the camera. Keep the current move; an optional push-in on a story-beat grab.

## Evidence list (checked by eye unless marked "log")

| Video | Frames | What I saw |
|---|---|---|
| 03 | 831-841 sip | The cup rises from the saucer at chest to the mouth in about 2 f (832-833). The forearm only moves; head, torso and camera are static. The pose then holds. |
| 03 | 587-609 boss and engineer hand-over | Both noodle arms extend toward each other from 593 and 595 (a 2 f stagger). The hands meet at the midpoint from 597. The arms stay straight, with no lean or head turn. Retract 606-607. |
| 04 | 1362-1388 chef, low prop | The arm reaches down 1367-1370 (redrawn). The body sinks behind the counter 1371-1373 and holds hidden 1373-1379. It rises 1380-1383 with the can fading in and held in both hands at the chest. The camera pushes slightly. |
| 04 | 1408-1435 set down | The can moves down-right to the counter 1413-1418 (tween, no rotation) and stops dead. The hand stays on it 1419-1422 and leaves at 1423. The arm goes back to the bowl 1424-1431. The camera pans with the can. The eyes stay on camera. |
| 10 | 594-609 shovel hand-over | The giver's hand is on the shovel at 601. At 602 the giver's arm snaps to his chest. The shovel shifts to the receiver over 602-604 while staying vertical. The receiver's lantern swaps sides in 1 f. At 606 the shovel snaps to a diagonal carry angle. |
| 10 | 787-803 grab a bill | The left arm reaches out 794-795 (redrawn noodle, no elbow). The bill is in the hand on the contact frame 796. The yank back 797-798 is 2 f, settled at 799. The other hand holds the certificate rigid throughout. The eyes are closed, so there is no look. |
| 10 | 1216-1237 bribe | The giver's arm enters from the bottom at 1221 and the bill shows at 1222. The bill is held 1223-1226. The taker's arm grabs at 1227, both hands are on the bill 1228-1230, and the bill exits left 1232-1233. A face swap to a side-glance at 1227 is the same frame as the take (0 lead). The camera pulls back throughout. |
| 10 | 1291-1315 pick up shovel | The shovel leans at her side until 1302. At 1303 it snaps to a diagonal. It rises in front of her face 1304-1308, rotating to vertical, and comes back down to her side 1309-1312. The body does not move and there is no anticipation. The camera pans slowly. |
| 12 | 201-215 door handle | The arm is hidden at 205 and out near the handle at 206 (snap). The hand reaches the handle over 207-208 and stays there 208-212. The elbow is about 150 deg. The torso does not lean and the head does not turn. The camera trucks continuously. |
| 12 | 1233-1263 cup | The cup goes from belly to mouth over 1240-1243. The head stays still. The sip holds 1244-1256. The lower is a 2-f snap 1257-1258, on the grin swap at 1257. |
| 22 | 735-751 soldier reaches for the rope | The torso tilts forward about 35 deg over 741-743. The helmet and head tilt with the torso; the head does not turn separately. The arm goes down toward the rope. The camera pushes in from 741 on the VO word "reaches". |
| 24 | 1-17 seed | The arm holds the seed out 1-7. At 8-9 the torso snaps to about 60 deg forward with the knees bent. The hand lowers the seed 9-12 and releases at 12-13. A dirt-burst FX follows at 14. The head stays upright toward the camera throughout. |
| 24 | 921-935 axe catch | The axe spins on an arc 921-927, about 45-90 deg per frame. At 928 it is upright in the hand with no in-between. Held 928+, with no settle. |
| log | 03 834-838, 12 463-467, 22 413-420, 04 1379-1383, 10 770-781, 12 727-745 | Sip settle 1 f. The lid rotates about 70 deg over 4 f, lifted with both hands. The board rotates 15 deg, then a further 20 deg. The can fades in over 3 f. The arm is redrawn while the paper card is tweened and rigid. The phone lift eases out. |

Contact sheets:
- /tmp/agentA/sheet_10_reachgrab_bill_f787-803.jpg
- /tmp/agentA/sheet_12_cup_lift_hold_lower_f1233-1263.jpg
- /tmp/agentA/sheet_04_setdown_can_f1408-1435.jpg
- /tmp/agentA/sheet_04_lowprop_crouch_lift_f1362-1388.jpg
- /tmp/agentA/sheet_24_crouch_place_f1-17.jpg
- /tmp/agentA/sheet_10_handover_shovel_f594-609.jpg
- /tmp/agentA/sheet_24_catch_axe_f921-935.jpg

Caveats: the inventory groups include a few rows that are not props (feet lift in 12, arm retracts). The numbers for catch, set down and hand over are based on n=2-3. Weight differences are inferred from only a few props.
