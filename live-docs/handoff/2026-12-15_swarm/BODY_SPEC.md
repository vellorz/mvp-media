# BODY_SPEC: how Rick characters move their bodies when not walking, compared with pilot v8 (2026-12-15)

Scope: talking, reacting, gesturing, standing idle, holding props and sitting. Walk cycles are out of scope.
Sources: 16 Rick passages from 7 videos (videos/ folder, 30 fps, frame numbers count from 0, t = f/30). Pilot: /tmp/v8_pilot.mp4 (716 f, 30 fps).
Tools: every-frame crop sheets (/tmp/swarm_body/det/*.jpg, step-through by eye), and an automatic per-frame body/head change measure. That measure warps each frame onto the previous one with an affine transform (OpenCV ECC) over the character box. It then counts the % of pixels that changed by more than 40/255, separately for the head zone and the body zone, with the caption band removed. In this spec, "held" means body change < 0.6 % and "moving" means ≥ 1.5 %. Scripts are in /tmp/swarm_body/scripts/ (resid2.py, stats.py, pairs.py).

Labels:
- MEASURED: counted from frames or computed.
- INFERRED: estimated by eye from the sheets, or a reasoned rule. Angles are eyeballed and none were computed, so every angle is INFERRED.

Caveat: Rick's camera almost never stops gliding, and the affine warp cannot remove parallax. The automatic numbers are clean only for the static-camera group (P04 P06 P10 P13 P14 P15). In the moving-camera group they overstate body motion.

Contact sheets (Rick on top, v8 below, every frame labelled):
- body_rick_vs_v8_1_standing_talk.jpg
- body_rick_vs_v8_2_holding_prop.jpg
- body_rick_vs_v8_3_sitting.jpg
- body_rick_vs_v8_4_action_lean.jpg
- body_rick_vs_v8_5_arm_gestures.jpg

## 1. Rick passages

| # | video | frames (time) | situation | what the body does (MEASURED by frame step unless marked) |
|---|---|---|---|---|
| P01 | 21_e9NoHjAXYIY | 960-1100 (32.0-36.7 s) | talking, camera moving | auto only: body moving 68 %, hold runs ≤ 7 f (camera contaminated) |
| P02 | 21_e9NoHjAXYIY | 1102-1160 (36.7-38.7 s) | talking two-shot, push-in | auto only: no body holds ≥ 3 f (camera push contaminates) |
| P03 | 21_e9NoHjAXYIY | 1170-1308 (39.0-43.6 s) | talk/react | auto: hold runs 2-7 f, head and body change together in 87 % of moving frames |
| P04 | 23_TRUkQ1wbV2E | 136-269 (4.5-9.0 s) | standing talk | auto: body held 39 %, longest hold 26 f, move runs 1-6 f |
| P05 | 23_TRUkQ1wbV2E | 400-479 (13.3-16.0 s) | reach/react with big camera move | auto: 82 % moving (camera); not used for hold numbers |
| P06 | 23_TRUkQ1wbV2E | 1130-1199 (37.7-40.0 s) | top-hat man talking to camera | free arm goes hip → out → hand on hip. A new arm pose comes every ~6-12 f, with 2-4 in-between frames. Head tilt and mouth change land on the same beats. Legs are planted with a slight bow; the torso sways a few px between poses (not fully frozen). Auto: holds 3-13 f |
| P07 | 23_TRUkQ1wbV2E | 1200-1289 (40.0-43.0 s) | talker plus two listeners, camera pans | talker keeps both hands clasped at the belly. Listeners stand arms-down with a held body while only their faces change |
| P08 | 23_TRUkQ1wbV2E | 1440-1529 (48.0-51.0 s) | prop: dynamite in coat, then cigar gag | one hand holds the coat open while the other is raised at the shoulder. Then a stick is held horizontally in both hands at chin height (1483-1500). It goes to the mouth like a cigar in ~4 f (1505-1509) and is held one-handed at the mouth, angled ~30° (INFERRED), for 15+ f |
| P09 | 13_nzbkkEZFM8g | 175-205 (5.8-6.8 s) | sitting in an armchair | upright and held (175-186), arm on the armrest. At 195 the torso and head lean ~25-30° (INFERRED angle) sideways together in ≤ 2 f, hold ~6 f, then return upright in 2-3 f (202-204) |
| P10 | 13_nzbkkEZFM8g | 540-650 (18.0-21.7 s) | police officer talking (static camera) | arm rests at the side while body and head are held 11-17 f. Arm raise to palm-up at the shoulder takes 6 f (609-615) and is then HELD 22 f (616-638) with only the mouth moving. On the laugh, the arm drops, the body leans back and the head tilts on the same frames (640-643), followed by a bob |
| P11 | 13_nzbkkEZFM8g | 1075-1179 (35.8-39.3 s) | dad sitting on couch with bat | bat goes lap → shoulder in 3-4 f (1093-1096), HELD 44 f (1096-1140) with face-only changes. Bat swings to the floor in ~6 f (1142-1148) with the torso leaning on the same frames, then held |
| P12 | 13_nzbkkEZFM8g | 1450-1555 (48.3-51.8 s) | pointing at sign; buyer gag; presenting photo | pointing arm is held on the sign ~10 f, then drops in 3-4 f (1472-1475). Then: hand on hip → hand to beanie → pull-down gag over ~8 f (1506-1513) → both arms out in 2-3 f (1515-1517). Photo goes chest → held out at head height to the side in ~4 f (1544-1548) and is held |
| P13 | 08_t3OXkhlI6NQ | 760-839 (25.3-28.0 s) | three people sitting on a bench holding framed photos | photos held on laps in both hands at belly height. Body holds of 17 f; faces and glances change. Auto: body held 28 % (camera drift) |
| P14 | 08_t3OXkhlI6NQ | 1500-1629 (50.0-54.3 s) | standing slumped, holding paper/money low | both hands at the waist and head tilted ~15° (INFERRED), held. Auto: body held 80 %, runs of 43 / 25 / 13 / 11 f |
| P15 | 05_5WMQhPObNqQ | 244-329 (8.1-11.0 s) | sitting on a bench by the water | hands on lap; body held 67 % (runs of 20 / 17 / 13 f) with blinks and face changes only. Hand rises to the chest holding a coin in 2-3 f (297-299) |
| P16 | 05_5WMQhPObNqQ | 690-790 (23.0-26.3 s) | group laugh, then two-shot with cigar man | laugh: the whole body leans back and forward with the head, as a bob. Talker changes hand pose (cigar to mouth, hand at chest, hand to chin) every ~6-10 f; listener scratches his head. One knee cocked after the walk-in |

## 2. Rick numbers (median spec)

### Timing (MEASURED, static-camera group P04 P06 P10 P13 P14 P15; 647 frames)
- Body held (change < 0.6 %): 48 % of frames.
- Pose hold length (runs ≥ 3 f): median 11 f, range 3-43 f. Holds of 20-44 f are common while the character listens or delivers a line (P10 22 f, P11 44 f, P14 43 f).
- Transition (move run ≥ 2 f): median 4 f, range 2-21 f. Seen by frame step: arm raise 6 f, prop to mouth 4 f, present-out 4 f, arm drop 3-4 f, lean and return 2-3 f, bat lift 3-4 f.
- Body pose changes: 1.53 per second, about one every 20 f.
- Moving-camera group (P01-P03 P05 P07 P08 P11 P12 P16; 715 f): moves 1.72/s and transition median 5 f (holds there are hidden by camera parallax).

### Easing and drawing rate
- MEASURED (frame step): transitions are fast and ease out into the new pose. Most of the travel happens in the first 1-2 frames, the last frames settle, and then the pose is held. There is no slow symmetric ease-in-out.
- MEASURED: there are new frames on every frame inside a transition (on ones). Holds are true holds: the drawing does not change and only the face or mouth changes.
- INFERRED: there is no overshoot or bounce on the settle.

### Idle between poses
- MEASURED: in static shots the body is fully held while the face, mouth and blinks keep changing (P10, P13, P14, P15). There is no breathing loop.
- INFERRED: a small torso sway of a few px between poses shows up in P06 (standing, top hat), but it is not a constant sine.

### Which parts move together
- MEASURED (auto, frames where head or body moves): head and body move on the same frame in 61-87 % of cases in the clean passages (P04 61 %, P06 61 %, P10 57 %, P03 87 %).
- MEASURED (frame step): big beats such as a laugh, lean, swing or reach move head, torso and arm on the same frames (P10 640-643, P11 1142-1148, P09 195).
- MEASURED: small talking beats move only the arm, or only the face.
- MEASURED: legs stay planted unless sitting, walking or doing a gag.

### Angles (INFERRED)
- Torso lean on big beats: ~25-30° sideways (P09); lean back ~10-15° on a laugh (P10, P16).
- Head tilt held while talking or slumped: ~10-15° (P14). On talking beats the head tilt is small and lands with the arm.

### Arm pose vocabulary seen (MEASURED presence)
- down at the side
- hand on hip (akimbo, one side)
- hand out at hip height, palm open
- raised palm-up at shoulder height ("an inch?")
- pointing straight out to touch the target (sign)
- both arms out to the sides ("ta-da")
- hand to head or hat (scratch, pull beanie down)
- hand at chin or mouth (cigar, chin)
- hands clasped at the belly (listener or talker)
- both hands holding a prop at the lap or waist
- one hand presenting a prop out at head height beside the face
- prop on the shoulder (bat)

Mostly one arm gestures and the other stays at rest; both arms move only on ta-da, clasp or two-hand holds.

### Elbows and hands (INFERRED)
- Arms are rubber-hose tubes with a soft continuous curve; the elbow is a smooth bend of ~30-90°, never a hard joint.
- Hands are mitten blobs.
- Arms are as thick as the legs.

### Legs while standing
- MEASURED: planted with no bounce.
- INFERRED: a slight knee bow or a cocked knee (contrapposto) after a move.
- INFERRED: feet are close together, roughly at hip width or less.

### Props
- MEASURED: held at the lap or waist with two hands (P13, P14), at chest or chin with two hands (P08), at the mouth or shoulder with one hand (P08, P11), or out beside the head facing the camera (P12).
- MEASURED: a prop never covers the face.

### Sitting
- MEASURED: upright, hands on the lap or armrest, legs hanging; the body is fully held for long runs (13-20 f+). Moves are snaps: a 2-3 f lean and back, a 3-4 f prop lift.

### Squash and stretch
- MEASURED (frame step): no visible squash or stretch on the body bean during acting beats. Only bob, lean and redraw.

## 3. Pilot v8 numbers (MEASURED, same method; 310 f across 7 acting shots)

| shot | frames | what happens |
|---|---|---|
| S1 customs | 60-123 | arms hang straight at the sides for the whole shot; body never changes pose (body held 82 %, run 22 f); only face and camera move |
| S3 bookseller | 135-156 | body 100 % held; then a camera whip |
| S4 fisherman | 183-312 | lean ~25-30° (INFERRED) builds slowly over ~15 f (197-212) and drifts back over ~10 f. One arm is frozen in a curled hook for 40+ f (232-274). Wide A-stance with straight stick legs. Body held 81 % after the lean |
| S5 postman | 312-358 | both arms crossed over the belly hugging the letter, held; legs wide and straight |
| S6 press | 363-405 | lever pull is a slow continuous arc, ~11 f out (375-386) and ~9 f back, with an even ease and no hold at the extreme; torso tilts with it |
| S8 page | 465-513 | page held in both hands in front of the face and body, frozen 31 f (88 % held) |
| S11 sofa | 600-715 | sitters hold one sheet with bodies static (42 % held + camera); at 656-700 the camera loses the characters entirely |

Aggregate (MEASURED):
- Body held 70 % (Rick 48 %).
- Hold runs median 10 f, range 3-31 f.
- Transitions median 3.5 f (counted on the automatic measure, but the slow eased moves above read as 9-15 f by frame step).
- Body pose changes 0.77/s, one every ~39 f (Rick 1.53/s, one every ~20 f).
- Head and body moving on the same frame: 0-33 % per shot (Rick 57-87 %).

## 4. Ranked differences and the exact change needed

1. **Too few body poses (MEASURED 0.77/s vs Rick 1.53/s).** v8 characters stand still and act with the face only.
   - Change: give every speaking character a new arm or torso pose every 11 f median (range 3-43). That is about one per spoken word group, or 1.5 per second.
   - Choose poses from the arm vocabulary in section 2. Default to one gesturing arm with the other at rest. Listeners may hold 20-45 f.
2. **Slow eased moves instead of snap-and-hold (by frame step: Rick 2-6 f, v8 lever and lean 9-15 f).**
   - Change: every pose transition is 2-6 f (median 4), ease-out (front-loaded: ~60 % of travel in frame 1, ~90 % by frame 2), then an exact hold.
   - No symmetric ease-in-out, no slow drift back.
   - Applies to the lever pull (S6), the fisherman lean (S4) and returns to neutral.
3. **Parts move separately (head and body on the same frame in v8 0-33 %, Rick 57-87 %).**
   - Change: on every big beat (laugh, lean, reach, swing, point), key head tilt, torso lean and gesturing arm on the SAME frame, with the arm landing within ±1 f.
   - On small talking beats, move the arm with a small head tilt on the same frame.
4. **Arm design and poses.** v8 arms are thin wire, hanging straight (S1, S3) or frozen in an odd curled hook (S4); the arms-crossed letter hug (S5) does not appear in any Rick passage measured.
   - Change: rubber-hose tube arms (as thick as the legs) with a smooth 30-90° elbow curve and mitten hands.
   - Rest pose is down at the side with a slight curve, or hand on hip. Do not hold an unnatural hook pose for more than one beat.
5. **Prop staging.** v8 holds the page in front of the face (S8); Rick never covers the face.
   - Change: hold papers or photos at the waist or lap with two hands (reading or idle), or one-handed out beside the head when presenting to camera. The face must stay fully visible.
   - Bring a prop up in ~4 f and hold it.
6. **Legs.** v8 uses straight sticks in a wide A-stance (S1, S4, S5).
   - Change: feet at hip width or less, with a slight knee bow or one cocked knee; legs planted with no bounce or sway.
7. **Idle.** Both are mostly held, which matches. Keep:
   - body fully held between poses (no breathing sine, no always-moving noise on the body);
   - motion carried by the face, mouth and blinks.
   - This conflicts with the older rule 461-470 "always-moving floor ≥ 95 % of frame pairs > 1 px". That floor matches Rick's camera, not his bodies: in static Rick shots the body is held 48-80 % of frames (MEASURED).
8. **Sitting.** Matches broadly (upright, held). Add Rick's sitting beats: a 2-3 f lean-and-return and a 3-4 f prop lift with a long hold. Keep the sitters in frame (v8 656-700 frames only the table).

## 5. Implementation numbers (for Blender post-pass)
- pose_hold_frames: sample from the measured hold runs (median 11, clamp 3-44). Listeners and readers get 20-44.
- transition_frames: 4 (range 2-6). Curve: ease-out (for example cubic-out). Interpolate on every frame (ones) during the transition. Hold the exact pose afterwards with no noise.
- big_beat: head_tilt, torso_lean (≤ 30° side, 10-15° back) and arm key share one frame; the arm may lag 0-1 f.
- torso idle: 0. Legs: planted, no idle.
- props: waist/lap two-hand, chest/chin two-hand, mouth/shoulder one-hand, or out at head height; never over the face.
- Numbers marked MEASURED come from section 2; every angle is INFERRED and should be checked against /tmp/swarm_body/det sheets before locking.
