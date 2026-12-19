# G93 Out-of-sample test of the verb planner (plan92/verbplan.py)
Dec 7 2026 11:58Z. Predictions made by the planner from caption words only, written BEFORE the frames were read. Hit = key within +-3 f.

| id | clip | class, anchor | planner key (s / frame) | start | face |
|---|---|---|---|---|---|
| O1 | #14 arm out right to the toy guy | point, 'toy' f1231 | 40.93 s / f1228 | f1226 | f1227 |
| O2 | #23 arm toward the vein | point, 'arm,' f1755 | 58.40 s / f1752 | f1750 | f1751 |
| O3 | #09 card flicked into the hoop (lands on so) | throw, 'so' f1573 | 52.43 s / f1573 | f1562 | f1573 |
| O4 | #21 takes the box/cash | take, 'check' f430 | 14.47 s / f434 | f429 | f430 |
| O5 | #11 arm to the door / button | gesture, 'wait' f947 | 31.57 s / f947 | f944 | f946 |
| O6 | #17 spear presented straight out | gesture, 'spear' f424 | 14.13 s / f424 | f421 | f423 |

## Results (bursts /root/g61/gr90 o14 o23 o21 o11 o17, /root/g61/tl88 th09)
| id | what Rick does | score |
|---|---|---|
| O1 #14 | Dissolve (40.43-40.57) onto a shot where the guard ALREADY holds the arm out to the right: pre-posed at the cut, ~15 f before "toy". On "toy" only the face changes (blink, 41.03). A NEW gesture, the other arm swinging up toward the lens, lands 41.27-41.33 = -3..-1 f before "guy". | MISS (the pose comes with the cut; the -3 f rule holds for the next gesture) |
| O2 #23 | No point at all. The arm stays bent at the chest (presenting) and the camera pushes in on "as your" to present the vein. The arm drops to the side at 58.73-58.87, the end of "arm." | MISS (the camera presents, not the hand) |
| O3 #09 | Card rises 52.07-52.13 (wind-up 2 f), release 52.17, arc to the hoop at 52.40-52.43 = ON "so" (52.43). Then it falls past the rim (comic miss). | HIT (key 0 f; release f1565 vs predicted f1563) |
| O4 #21 | The lawyer opens the briefcase toward the man in bed on "fat" (14.03 -> open 14.07). The bed man's face reacts +3..+5 f after "check" (14.43-14.50). Cash flies at 14.83. No take in the window. | NEAR / wrong class: an OFFER, presented on the stressed adjective of the object phrase |
| O5 #11 | Ticket put down at the slot 31.47-31.50 (-2..-3 f before "wait"). Hand to the red button 31.80-31.87 (+1..+3 after "right"). Button lights 31.97-32.00 (+1..+2 after "here"). | HIT (put-down within 3 f); press = contact on the end word +1..+2 |
| O6 #17 | Spear already held straight out from the cut. ON "spear" (14.13) a GLINT flashes on the tip, 0 f, held ~8 f. No body move. | HIT on timing (0 f), but the event is a prop FX, not a gesture |

Score: 3/6 timing hits, 1 near, 2 misses. In-sample was 8/8, so expect ~50-60 % on fresh clips until the planner knows the cases below.

## What the planner must learn (added to plan92 v2)
1. PRE-POSE AT THE CUT: when a shot starts 20 f or less before the anchor, Rick puts the pose in place on the cut (or under the dissolve). The anchor word then gets a FACE or FX accent instead of a move (O1, O6, and G85 effort).
2. NAMING A HELD PROP = FX glint/sparkle on the prop ON the noun, 0 f, ~8 f long (O6). New class 'glint'.
3. PRESENTING A THING = camera push-in, not a point (O2). No arm move; the camera class belongs to the camera planner.
4. OFFER / OPEN-TO-SHOW = presented on the stressed adjective of the object phrase (O4 "fat", G91 #19 "tiny"). New class 'offer' (0..+2 f). The receiver's face reacts +3..+5 f after the noun.
5. Throw-to-target (hoop) lands ON the next stressed word, which confirms G89 (O3).
