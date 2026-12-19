# Owner's-eye pass (rule 378) on dc16n_2k.mp4: S02 and S11 re-render
Verifier: a separate agent that did not build the video. Video: `/root/dc/out/dc16n/dc16n_2k.mp4` (1440x2560, 30 fps, 2087 frames). I extracted f56-170 and f964-1248 at full size. The numbering matches `select=eq(n\,F)`: f101 is pixel-identical, and the mean difference from f100 is 14.8. I looked at every frame of S02 (f64-162) and S11 (f972-1240), with zoomed full-size crops at every throw. The crops are in `crops/`.

Scope: S02 f64-162, S11 f972-1240, seams 63/64, 162/163, 971/972, 1240/1241.

## Targeted checks

### B1. S02 throws: FIXED
Every ball now starts in the mitten, rides the swing and leaves the hand at release. No ball pops in at the chest, and no flat envelope is left in the hand once a ball exists.
- **Throw 1.** f84-f94: the hand holds a flat envelope with a red seal at the paper stack. At f94→f95 it becomes a small white wad closed inside the mitten (`s02_pickups.jpg`, `s02_arm_a.jpg`). One frame. **How it reads: as a squeeze.** The wad is smaller than the letter and the mitten closes round it, so it looks like he crushed the letter, not like a swap. f96-f98: the hand dips behind the paper stack for the wind-up (hidden 3 frames, with no penetration visible). f99: the wad shows at the stack edge. f100: arm out, ball in mitten. f101: arm up, ball on the fist. **Release f101→f102**: the ball is clear of the fist and flies one continuous arc f102-f110 (`s02_t1.jpg`).
- **Throw 2.** f103: the fist is empty after release. f104: the hand touches the stack top and closes on a small wad. It reads as grabbing a crumpled sheet off the pile; no flat letter is shown. f105-f106: wad in hand, arm out. f107-f108: wind-up dip behind the stack. f109: ball in hand. f110: ball on the raised fist. **Release f110→f111**, then an arc to the basket, landing f119→f120 (`s02_t1.jpg`, `s02_t2t3.jpg`; frames in the second sheet start at f103).
- **Throw 3.** f112: empty hand. f113: the hand is behind the stack edge. f114: wad in the mitten at the stack. f115-f116: wad in hand. f117-f118: dip behind the stack. f119: ball in hand. f120: ball on the fist. **Release f120→f121.** From f122 to f127 the ball runs 30-60 px ahead of the trailing fist, with clear wall showing between them. It reads as follow-through, not as still held. It lands f129→f130.
- **Throw 4.** f127: empty fist. f128: wad in the mitten at the stack top. f129-f131: the arm swings behind his body. f132: wad at the stack edge. f133: ball in hand. f134: ball on the raised fist. **Release f134→f135.** The ball arcs f135-f143, again a little ahead of the following hand, and lands f143→f144.
- The ball grows from a small wad (about 45x30 px at the stack) to a full ball (about 60x55 px) while it is in the hand during the wind-up. It reads as the wad being balled up. Minor; no flag.

### B2. S02 balls in the bin: FIXED
- The basket is open.
- Ball 1 drops over the rim f110→f111 and rests at the back right.
- Ball 2 lands f119→f120, centre left.
- Ball 3 comes over the rim f129→f130, front left.
- Ball 4 comes over the rim f143→f144 and rests in front of ball 1. The two overlap on screen, but an ink outline runs between them: two separate balls, one in front of the other.
- Four distinct balls stay in the basket from f144 to the dissolve (`s02_bin_zoom.jpg` f142-147, `s02_bin_end.jpg` f150-155). Nothing sinks into anything.
- No ball passes through the rim or the desk.

### B3. S11 throws: FIXED
Each of the four presidents crumples his letter in the mitten, and the ball leaves from that hand.
- **Toss 1** (`s11_t1z.jpg`)
  - f1020-f1033: flat envelope with a red seal in the hand.
  - f1033→f1034: becomes a wad in the mitten. One frame; reads as a squeeze, as in S02.
  - f1035-f1038: wad in hand during the low wind-up.
  - f1039: ball in hand, arm out. f1040: ball on the raised fist.
  - **Release f1040→f1041.** The arc runs f1041-f1046 and leaves the frame right at f1047.
  - The envelope never vanishes: it becomes the wad.
- **Toss 2** (`s11_t2crumple.jpg`, `s11_t2z.jpg`, `s11_t2w.jpg`)
  - f1058-f1061: envelope in hand. f1061→f1062: wad in the mitten.
  - f1063-f1068: wad, then ball, in the forward hand.
  - **Release f1068→f1069**, an underhand drop.
  - The ball arcs f1069-f1074. It passes behind the paper stack (f1071-f1072, occluded by the stack and the quill, with no penetration), drops off the right side of the desk (f1073) and leaves the frame at f1075 (`s11_t2stack.jpg`).
- **Toss 3** (`s11_t3z.jpg`, `s11_t3w.jpg`)
  - f1091-f1097: envelope. f1097→f1098: wad.
  - f1099-f1103: wad in hand; the dip at f1101-f1102 is partly hidden by the desk.
  - f1104: ball on the fist, arm out.
  - **Release f1104→f1105.** The arc runs f1105-f1110, the ball hits the desk top at about f1110-f1111, rolls off right and leaves the frame at about f1112.
- **Toss 4** (`s11_t4low.jpg`, `s11_t4z.jpg`, `s11_t4w.jpg`)
  - f1124-f1133: envelope (partly behind the desk edge). f1133→f1134: wad.
  - f1135-f1136: ball in hand. f1137-f1140: raised fist holding the ball.
  - **Release f1140→f1141**, with a clear gap by f1142. The arc runs f1142-f1145 and leaves the frame right.
  - It is the throwing hand that rises now. The old "empty other hand raised, ball pops in on the far side" is gone.
- No ball appears in mid-air in S11.

### B4. S11 basket: NOT FIXED (minor, as before)
There is still no wastebasket in frame. Balls 1, 2 and 4 leave the frame right in flight (f1047, f1075, about f1146). Ball 3 rolls off the desk edge (about f1112). This reads as "tossed off-screen", which is acceptable if the owner accepts an off-screen bin.

### A3. S11 map tear: NOT FIXED (carried, unchanged)
- A white bubble cluster sits on the tear, f1194-f1209.
- The torn halves slide out past the frame moulding, f1206-f1221 (`s11_map.jpg`).

## Seams
| Seam | Frames | Result |
|---|---|---|
| 63/64 | f63 pixel-identical to dc16l; f64 starts the S01→S02 dissolve | frame-to-frame mean diff 7.5 → 11.2 → 13.9, smooth ramp. RGB matches (155.8/130.8/100.9 vs 155.4/130.5/102.2). The "about" caption carries across. OK |
| 162/163 | end of the dissolve into S03; f163 identical to dc16l | diffs 9.2 → 4.5 → 3.4, settling. Grade matches. The "You see," caption carries across. OK |
| 971/972 | f971 identical to dc16l; f972 starts the S10→S11 dissolve | diffs 3.3 → 4.8 → 8.6 → 11.1, smooth ramp. Grade matches. The "it again." caption carries across. OK |
| 1240/1241 | late S11→S12 dissolve; f1241 identical to dc16l | diffs 11.8 → 9.4 → 9.8, smooth. Grade matches. The "war," caption carries across. OK |
(`seams.jpg`)

## The 8 questions (eye16j/QUESTIONS.md)
| Shot | Q1 nothing passes through | Q2 feet planted | Q3 travel takes steps | Q4 held object named at a glance | Q5 tool used as it works | Q6 structures planted/square | Q7 camera smooth | Q8 one steady shadow |
|---|---|---|---|---|---|---|---|---|
| S02 f64-162 | yes. Balls arc clear of the desk and land inside the basket without merging; the 3-frame wind-up dips go behind the paper stack (f96-98, f107-108, f117-118), occluded, with no visible penetration | n/a (behind the desk) | n/a | yes. Sealed letter, then crumpled wad, then paper ball in the mitten | yes. Crumple, wind-up, overhand release from the hand, ball into the bin | yes (open basket, square desk) | yes (slow push; background drift is steady frame to frame) | yes |
| S11 f972-1240 | yes, except carried A3 minor (map halves slide past the moulding f1206-1221). Ball 2 passes behind the stack, not through it | n/a | yes (the presidents swap behind the desk, crossing in layers f1049-1051, f1083-1086, f1116-1119; same as dc16l) | yes. Letter, then wad, then ball in the hand. A3 bubble cluster f1194-1209 (carried) | yes. All four tosses leave from the throwing hand | yes | yes | yes |

## Other observations (not new regressions)
- **N1 (minor, pre-existing):** f1153→f1154. The 4th president snaps from his post-throw raised arm to arms crossed in one frame, as the camera moves on to the "nope." beat. dc16l has the same one-frame pose snap at the same frame, then from an arm held out (`s11_1153cut_oldnew.jpg`). Not new, and not flagged in eye16l.
- The window flips from day to the night/war picture at f1229→f1230. It is identical in dc16l (`s11_window_oldnew.jpg`) and reads as an intended "went to war" beat.

## Summary
| Item | Status | Frames |
|---|---|---|
| B1 S02 balls pop in at chest / flat envelope kept in hand | **FIXED** | crumple f94→95; pickups f104, f114, f128; releases f101→102, f110→111, f120→121, f134→135 |
| B2 S02 balls merging in bin | **FIXED** | landings f111, f120, f130, f144; 4 distinct balls f144-157 |
| B3 S11 balls pop in mid-air / envelope vanishes | **FIXED** | crumples f1033→34, f1061→62, f1097→98, f1133→34; releases f1040→41, f1068→69, f1104→05, f1140→41 |
| B4 S11 no basket in frame | NOT FIXED (minor) | balls leave frame f1047, f1075, ~f1112, ~f1146 |
| A3 S11 map tear | NOT FIXED (minor, carried) | bubbles f1194-1209; moulding f1206-1221 |
| Seams 63/64, 162/163, 971/972, 1240/1241 | OK | - |

New NOs: none. N1 (f1153→1154 pose snap) is minor and also present in dc16l.
