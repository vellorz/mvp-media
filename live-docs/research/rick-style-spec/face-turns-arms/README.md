# Face turns and arm gestures, researched from Rick (Nov 23 2026), PROPOSAL awaiting owner approval

Owner ask (Nov 23 2026, 05:55 UTC; Nov 22 11:55 PM CT): faces should not hold one angle for a whole scene. Rick moves a face from an angled view to a less angled or front view over a couple of frames. Arms should stop repeating one bent "down to up" raise. Research directly from Rick, label what is inferred, owner approves before any video uses it.

Status: research done, rig code drafted (opt-in, off by default), sheets made. NOT used by any render yet. Interim rules 353 and 354 (RULES_CONSOLIDATED.md, mvp-media branch claude/project-thread-idjjf0) already ask for this; the measured text below is proposed as 353a and 354a once the owner approves.

## Sources and method
- 7 Rick videos already labelled frame by frame (#03 #04 #10 #12 #14 #22 #24; new-analysis-2/*/data_f*.json): 13,225 frames = 7 min 21 s, 99 complete shots, 347 labelled character actions, 868 face swaps.
- From those labels: 32 head turns, 2 head re-angle redraws, 144 arm actions.
- My own frame-by-frame check (one labeller, full-res crops, every frame): 22 head-turn events and 20 arm gestures. Strips are in `rick-strips/` (private, Rick pixels; never copy to the repo).
- Agreement level: one labeller for the in-between counts, so these are GUIDANCE, not 99 % rules. Labels marked [INFERRED] have under 3 Rick examples.

## 1. Face turns
### Numbers
- How often: about one head-angle change every 13 s of video in the labels (34 in 441 s). This is a floor: the original labellers logged the main snap and sometimes missed small settles; my strip checks found the settles were there.
- Kinds, 22 events checked frame by frame:
  - A. Snap, no in-between: 11 of 22 (50 %). Mostly front <-> back-of-head swaps (#04 f349-350, f394), and some front -> 3/4 (#03 f1014-1015, f500-501). The hat or hair is redrawn on the same frame.
  - B. One in-between drawing: 5 of 22 (23 %). Left 3/4 to right 3/4 passes through a FRONT drawing for 1-2 frames (#14 f1254-1258: 3/4 left, front f1257, 3/4 right f1258) or through a back-of-head drawing (#03 f1422: hair mass, mirrored face f1423); #22 f469-470 and #24 f1034-1036 use one 3/4 in-between.
  - C. Graded, 2-5 drawings over 3-8 frames: 6 of 22 (27 %). #22 f379-385 strong 3/4 -> front in 6 frames with drawings at 380, 381, 382-383, 384, 385 (the helmet plume narrows with each step and the head leans about 6 degrees); #10 f257-265 about 8 frames; #12 f1440-1446 3/4 left -> front -> 3/4 right with 1-frame holds; #22 f1458-1464; #24 f413-417 (profile in-betweens f414-416, then front f417); #22 f1763-1772 a slow small slide.
- In-between holds: 1 frame each, the last step often 2 frames. Total turn length: 1 f (A), 2-3 f (B), 3-8 f (C).
- How far the face slides: features shift 6-16 % of the head width toward the side the head faces (#12 f1438-1445, #14 f1255-1260, measured on full-res crops). The mouth sits off-centre on the turned side; the hair mass, hat and accessories redraw with the face on the same frame.
- Holds: Rick also holds one angle for long stretches (expressions change, the angle does not), so the target is "change angle on a beat", not "always moving".

### Proposed 353a (measured text for interim 353)
353a [G; one labeller, 22 Rick events]. FACE TURNS IN STEPS. (a) Levels: front F, slight 1 (face slid 5 % of disc width), three-quarter 2 (10 %), strong three-quarter 3 (16 %), left or right; mouth on the turned side from level 1. (b) Grammar: one level apart, or front <-> back of head: 1-frame snap, hat/hair redrawn on the same frame. Left <-> right: through FRONT for 1 frame (2 frames when crossing from level 2 or 3 to level 2 or 3). Two or more levels on the same side: every level in between, 1 frame each, the last held 2 frames (3-8 frames in all). Optional lean of about 6 degrees into the turn. (c) Use: a featured character on screen 3 s or more changes angle at least once, on a narration beat; aim for at least 1 angle change per 10 s of video; about half the changes use in-betweens (kinds B and C), half are snaps (kind A). Blinks keep the current angle. (d) Probe: list each character's angle per frame from the face keys; flag holds over 90 frames with no change and any left<->right change without a front frame. [Level 3 INFERRED from 4 events; back-of-head drawings are not in our rig yet.]

### Rig (opt-in, mvp-media branch claude/project-thread-ymnxtb, on top of claude/project-thread-v7vnb2)
- `expressions.py` ROUND 5: tokens tq-3..tq3; cast.json `"turns": "all"` or a list of faces adds variants `smug@L3 .. smug@F .. smug@R3` (and blink variants). Existing lookL/lookR are unchanged.
- `lib.py`: `turn(ch, f, "smug", 3, 0)` schedules the steps above (`turn_plan`), `look(ch, f, "smug", -2)` sets an angle; blinks keep the angle.
- Characters without "turns" render exactly as before.

## 2. Arm gestures
### Numbers (144 labelled Rick arm actions in 7 videos)
- How often: about one arm action every 3 s (20 per minute). Each video has 13-25 arm actions of 7-15 different kinds; one character never repeats the same kind more than 3 times in a video.
- Timing: 60 snaps (median 2 frames, range 1-5), 72 tweens or redraws (median 7 frames; during a continuous action the noodle arm is redrawn every frame), 9 cycles. Anticipation in 12 of 144 (8 %): throws, strikes, and the 2-frame dip before a point (#14 f117-119). Overshoot/settle in 21 of 144 (15 %), 1-2 frames (#04 f1353-1354). Holds are long (10-60 frames).
- Shape: elbow angles 45-180 degrees (36 measured: 10 sharply bent <= 90, 13 middle 110-150, 13 straight 170-180). Ours today: every arm is one card bent about 165 degrees, rotated about the shoulder, so every move reads as the same raise.
- Usually ONE arm gestures while the other stays at rest, on a hip or holding a prop.

### Pose library (Rick evidence; side-by-side in side-by-side/)
| pose | Rick evidence | match |
|---|---|---|
| akimbo (hand on hip, elbow out) | #03 f466-485, #04 f700-711, #22 f212-235 | PASS by eye |
| scratch (hand to back/side of head) | #03 f370-386 | PASS |
| chin (hand to chin) | #24 f1112-1116 | CLOSE: Rick's hand sits higher on the chin; ours stops at the jaw because arms stay behind the face (rule 268) |
| point_up (straight arm up) | #04 f343-344, f405-425 | PASS |
| point_out (straight arm out) | #22 f1253-1256, #14 f428-431 | label evidence only (small figures) |
| raise (forearm up beside the head) | #04 f1352-1366, #22 f1077-1084 | PASS |
| up (both arms in a U, shock) | #03 f1619-1639, #22 f779-795 | PASS |
| shrug (elbows down, hands out) | #22 f1325-1331, #10 f397-403 | PASS |
| belly (hand on belly, laugh) | #14 f184-186 | PASS [INFERRED: 1 event] |
| palm (forearm out, palm up, talking) | #12 f488-498, #10 f600-603 | label evidence only (small figure) |
| windup (arm cocked back) | #03 f625-627, #04 f569-575 | CLOSE |
| fling (arm flung out, panic) | #14 f141-144, f1089-1100 | PASS |
| lift (hand raised to shoulder height: toast, sip, show) | #04 f702-711, #14 f790-796, #03 f834-838 | label evidence only |
| dip (2-frame anticipation before a point) | #14 f117-119 | PASS [INFERRED: 1 event] |
Not drawn yet: wave cycle, wipe brow, fist at belt, two-hand carry, hands on head (#22 f1325-1327), count on mittens.

### Proposed 354a (measured text for interim 354)
354a [G; 144 labels + 20 frame-checked]. ARMS POSE, NOT ROTATE. (a) Arm moves are drawn poses from the library (akimbo, scratch, chin, point_up, point_out, raise, up, shrug, belly, palm, windup, fling, lift, dip, plus rest), swapped like Rick's drawings: snap in 1-2 frames, optionally with 1 in-between frame; 1-2 frame settle on an overshoot drawing for about 1 in 6 moves; a 2-frame anticipation only for throws, strikes and some points. (b) Rotating the rest arm about the shoulder is kept only for walking swing and small idle sway. (c) Per video: at least 12 arm actions of at least 7 different poses; one arm gestures while the other rests in most moves; the same character uses the same pose at most 3 times; neighbours in one shot never make the same move together (354). (d) Probe: count arm actions and distinct poses per video and per character from the arm schedules; flag any rotation-only raise over 30 degrees.

### Rig (opt-in, same branch)
- `cast.py`: `POSES` table (upper-arm and forearm angles) and `pose_arm()`: one smooth noodle with a rounded elbow, same 52 px thickness and 100 px mitten as today's arm. cast.json `"poses": "all"` (or a list) makes the pose cards, their 1-frame in-betweens (`_m`) and overshoots (`_o`); left arms mirrored as before.
- `lib.py`: `gesture(ch, 1, f, "akimbo", inb=True, settle=0, anticip=0)`; `gesture(ch, 1, f, "hang")` returns to rest. The shoulder pivot is held flat while a pose card shows.
- Characters without "poses" render exactly as before.

## Not done / next after approval
- One PC test render in Blender of a turn and three gestures (the sheets here are 2D composites that copy lib.char geometry; they are not Blender renders).
- Back-of-head drawings for kind A/B turns, and the extra poses listed above.
- Pose cards do not carry props yet (a prop-holding arm keeps today's card).
- Two-labeller agreement on the in-between counts (needed to make these 99 % rules).

## Files
- rick-strips/: Rick head and arm strips, every frame (private).
- ours/: our turn levels, turn transitions (jpg + gif) and pose cards (no Rick pixels).
- side-by-side/: rule 330 sheets, Rick frame beside our pose.
