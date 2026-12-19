# WALK_SPEC: how Rick's characters walk, measured, and how our v8 pilot differs

2026-12-15, walk swarm agent. Rick sources: `research/rick-style-spec/videos/` (30 fps, 1080x1920). Ours: `/tmp/v8_pilot.mp4` (30 fps, 1440x2560).
Frame numbers: Rick `fN` = video frame N (t = N/30). Ours `v8 fN` = pilot frame N (t = N/30 in the pilot, not scene frames).
Units: **HW** = that character's head width in px, outline included. **L** = hip-to-floor leg length.
Tags: **MEASURED** = read from the pixels (head tracking by blob or NCC, or hand-read on a 50 px grid at full res, about ±10 px). **INFERRED** = judged by eye or filled in between measured frames.

Images in this folder:
- `walk_rick_vs_v8_cycle.jpg`: one full Rick #07 cycle (21 frames, every frame, labelled) above one full v8 postman cycle.
- `walk_rick_vs_v8_legs.jpg`: leg drawing close-ups, Rick #24 and #21 against the v8 postman.
- `walk_rick_vs_v8_bob.jpg`: head height per frame, in HW, for Rick #07, #24 and #21 and v8 postman and officer.

Scratch (frames, crops, scripts): `/tmp/swarm_walk/` (`scripts/head.py` blob head tracker, `tt.py` NCC tracker, `crop.py` gridded crops).

---

## 1. Rick walking passages read

| # | video | time (frames) | view / camera | step (f) | ones/twos | bob p-p | bob phase | legs | arms | lean | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 07_LC8hYwUZ-kU | 21.2-25.5 s (f636-680, 4+ cycles) | cowboy walking right, body 3/4, head front; camera pans with him | **10.3** MEASURED (head peaks f646.5, 656.5, 666.5, 677.5) | **ones** MEASURED (the leg drawing changes on every frame from f644 to f667) | **0.21-0.25 HW** (64 px at HW 300) MEASURED | head **highest at contact/wide stride, lowest at passing** MEASURED | curved rubber-hose ink legs, knee bends about 90° on the swing; swing foot kicks up behind to 0.6 L (f650-651); stance leg nearly straight; mitten-bar feet MEASURED | forearm and ball hand poke out ahead of the body at waist height around each kick (f638-643, f648-652, f657-663); near arm swings behind the coat as a bent loop (f636-643, f655-661). INFERRED phase | torso about 13° forward MEASURED (shirt stripe) | brisk strut; stride 1.2 HW MEASURED |
| B | 24_aD73kaL_PtY | 24.4-25.3 s (f732-760) | pedestrian walking left, side/3-4; camera pans | **12** MEASURED (head lows f743.5, 755.5; passing f738.5, 750.5) | mostly ones; drawing near-held f740 to f741 MEASURED (visual) | **0.33 HW** (52 px at HW about 155) MEASURED | head **rises over about 8 f to its top just before contact (f740), drops 0.33 HW in 3 f after contact (f741-743)** MEASURED | near leg straight stick at contact, reaching about 44° forward; far leg drawn **see-through grey**, knee bent, heel up, toe trailing; bar feet MEASURED | hands held at the chest (props), no swing MEASURED | about 0-5° INFERRED | stride about 1.15 HW MEASURED |
| C | 12_0m6G8pDtzNs | 5.0-6.9 s (f150-206) | boss and employee walking side by side toward lens 3/4; camera dollies back | **about 9.5-10** MEASURED (torso drops at f163-164, 173-174, 182-183) | not resolvable (dolly) | torso drops about 0.12 HW in 2 f, then rises slowly MEASURED (torso template dy) | drop at contact, slow rise | thin straight-ish sticks, slight knee bend, short steps; feet small bars MEASURED (visual) | hang at the sides, ball hands, small swing INFERRED | upright | front/3-4 pair walk |
| D | 16_jpFJ8Z_F-qU | 0.0-0.7 s (f0-20) | knight walking right, 3/4; slow push-in | **about 6.5** INFERRED (wide f2-3, 8-9, 15-16) | not resolved | not measured | | jointed armour legs, knees clearly bent at passing | arm at the sword | slight forward | short-stride stride-in |
| E | 19_eQR3pgMiUF0 | 10.6-12.0 s (f318-360) | policeman "stroll", walking left 3/4; slow push | not resolved (dark, legs dim) | | not measured | | long curved rubber-hose legs, slow | arms hidden | upright | weak evidence only |
| F | 21_e9NoHjAXYIY | 11.1-11.6 s (f332-350) | insurance man walks in from the right; **locked camera** | about 3-4 f steps while stopping INFERRED | ones INFERRED | 0.10-0.12 HW MEASURED (NCC) | | bent rubber-hose knees, toe-off with heel lift (frame r21_338) MEASURED | carrying a briefcase and a sign, no swing | upright | **travel eases out 20, 18, 15, 11, 10, 7, 5 px/f into the stop (f339-345)** MEASURED |
| G | 25_R-mWVMM-LAs | 19.25-19.6 s (f577-588) | man walking right on a hillside, side view; camera tracks | about 4-5 INFERRED (12 f clip) | | not measured | | rear leg stretched far back, near horizontal (f578-583) | front arm reaching forward | **about 25-30° forward** INFERRED | sneak/brisk, short clip |
| H | 25_R-mWVMM-LAs | 0.0-0.8 s | same man stepping and swinging a ball, side view | not measured | | | | bent knees, big lunge | swinging the prop | forward lean | action walk, not a gait cycle |

Rejected candidates: #02 0-1.4 s (a painter leaning with bent knees, not a walk); #04 31 s and #23 45 s (no clear cycle at thumbnail level, not read further); #12 52-56 s (characters mostly standing).

**Cross-passage summary (n = 3 clean cycles: A, B, C).**
- Step: 10.3, 12, about 9.5-10 f. **Median 10 f per step, 20 f per cycle** MEASURED. Brisk/sneak clips run shorter (D 6.5, G 4-5, INFERRED). This matches the guide's earlier "walk 9.5 median".
- Head bob: 0.21-0.33 HW peak to peak on the clean side walks (A, B), 0.12 HW on the dolly front walk (C). **Median about 0.25 HW** MEASURED.
- Bob shape: **asymmetric** in B and C (a fast 2-3 f drop at contact, an 8 f rise). A is a near-sinusoid with the high point at contact. Rick is not consistent here; both shapes are his.
- Drawing: on ones in A (measured); B mostly ones. No evidence of twos on walks.
- Legs: ink lines with a knee bend on the swing (A, B, F); a straight near leg only at contact (B). The far leg is see-through grey in B (consistent with guide v2.65: about 40 % ink). Feet are mitten/bar shapes pointing along the walk, never dots.
- Stride (foot to foot at widest): 1.2 HW (A), 1.15 HW (B) MEASURED. Leg length L: 1.2 HW (A), 1.0 HW (B) MEASURED.
- Body: side walkers turn the bean card 3/4 or into profile **toward the walk direction** while the head stays front or 3/4 (A, B, D, E, F, G). Lean: brisk 13° (A), sneak 25-30° (G), normal about 0 (B, C, F).
- Arms: when the hands are empty they swing small and opposite (A: forearm pokes ahead; C: hanging, small). Very often the hands hold props (B, F, H) and then do not swing.
- Travel: smooth; with a locked camera the body eases out into the stop over about 6 f (F). With a tracking camera the head sways about ±0.06 HW per step around the track line (A) INFERRED.

---

## 2. Median Rick walk to key (one step = 10 f; mirror for the other leg; cycle = 20 f)

Measured on passage A (#07 f647-657), the cleanest full trace. Phase 0 = front foot touches down. Use "normal" values for an unhurried walker, and the A values for brisk.

| phase f | frame (#07) | head y (HW, + = up) MEASURED | swing foot height (L) | swing foot x vs hip (L, + = ahead) | stance leg angle from vertical | swing knee bend | label |
|---|---|---|---|---|---|---|---|
| 0 | f647 | +0.11 | 0.15 MEASURED | -0.60 MEASURED | +28° (ahead) MEASURED | about 30° | CONTACT (wide stride) |
| 1 | f648 | +0.07 | 0.30 MEASURED | -0.60 | +22° INFERRED | about 60° | kick |
| 2 | f649 | +0.01 | 0.47 MEASURED | -0.55 | +15° INFERRED | about 80° | kick |
| 3 | f650 | -0.07 | 0.60 MEASURED | -0.45 | +8° INFERRED | about 90° (shin horizontal behind) | kick peak |
| 4 | f651 | -0.10 | 0.60 MEASURED | -0.30 | +3° INFERRED | about 100° | tuck |
| 5 | f652 | -0.09 | 0.49 MEASURED | 0.00 | 0° | about 90° | PASSING (low) |
| 6 | f653 | -0.04 | about 0.35 INFERRED | +0.20 INFERRED | -10° INFERRED | about 60° | swing forward |
| 7 | f654 | +0.02 | about 0.25 INFERRED | +0.40 INFERRED | -20° INFERRED | about 40° | reach (toe up) |
| 8 | f655 | +0.07 | 0.17 MEASURED | +0.50 MEASURED | -30° INFERRED | about 20° | reach |
| 9 | f656 | +0.11 | 0.02 | +0.45 | -40° (behind, toe-off) MEASURED | about 10° | land |
| 10 = 0 | f657 | +0.11 | (other leg) | | | | CONTACT |

Normal walker (passage B, #24): step 12 f; swing foot lift only about 0.10-0.15 L, with the heel up behind; near leg straight at contact, about 44° forward; head drops 0.33 HW over the 3 f after contact and climbs back over the next 9 f. MEASURED except the foot lift (INFERRED from the crops).

Constants for both:
- Stride (foot to foot at contact) 1.15-1.2 HW. The swing foot lands only 0.4-0.5 L ahead of the hip. MEASURED
- Planted foot is locked to the ground. Root speed = stride / step ≈ 1.2 HW / 10 f = **0.12 HW per frame** at constant speed. INFERRED from the stride and cadence; no skating was seen in A or B.
- Body card turned 3/4 or profile toward the travel; head front or 3/4. Leg ink about 0.055-0.065 HW thick (A, B) MEASURED; feet are bars about 0.25 HW long, pointing in the walk direction.
- Far leg at about 40-50 % opacity (B) MEASURED (visual).

---

## 3. Our v8 pilot walkers, measured the same way

| v8 character | pilot time | what happens | step | ones/twos | bob p-p | bob phase | legs | arms | body | travel |
|---|---|---|---|---|---|---|---|---|---|---|
| S11 postman | 17.4-19.4 s (v8 f522-581) | walks right to the mailbox, camera pans | **5.5 f** MEASURED (wide f530.5, 536.5, 541.5, 547.5; together f534, 545.5) | ones MEASURED | **0.05-0.08 HW** (about 14 px at HW 272) MEASURED | head **lowest at contact** (f559-560, 565, 571) MEASURED | two **straight rods from one hip point**, no knee, **feet never leave the floor**, dot feet, far leg ghosted; widest stride **1.7 HW** (about 470 px), chords about +42° and -29° MEASURED | one arm stuck out horizontally (f541-545), then lowered; the other holds the parcel down; no alternating swing MEASURED (visual) | **front-facing bean**, no 3/4 turn, 0° lean MEASURED | **lurches**: against the building band, head x surges +55-70 px/f for 5-8 f (f525-533, f557-562) and then slides back 13-25 px/f for about 20 f (f533-556, f562-581); net forward travel is close to 0 MEASURED (parallax could add a few px/f) |
| S04 officer | 0.2-3.6 s (v8 f6-108) | stands by the customs hut | none | n/a | **0.01 HW** (head y steady within 1 px from f22 to f75) MEASURED | none | legs straight and parallel, no cycle across f18-65 MEASURED | static at the sides | front-facing | the screen motion is camera only |
| S06 clerk | 10.4-11.2 s (v8 f312-335) | stands, folds arms, legs splay into an A-stance | none (not a walk) | | 0 | | | | | |

So the only real walk in v8 is the postman.

---

## 4. Differences, ranked, with the exact change

1. **Cadence is twice Rick's.** Ours: 5.5 f per step, 11 f per cycle. Rick: 10 f per step, 20 f per cycle (10.3 and 12 measured, about 9.5-10 on the dolly). **Change:** step = 10 f (normal 12, brisk 10, sneak 5-6 only for a sneak). MEASURED both sides.
2. **The legs are compass rods. Rick's legs bend and lift.** Ours: two straight segments from one hip point with no knee, and the feet stay on the floor all cycle. Rick: the swing leg bends 60-100° at the knee and the foot lifts 0.15 L (normal, heel up behind) to 0.6 L (brisk kick) at phase 3-4; the stance leg stays straight. **Change:** give each leg a thigh+shin chain (or a bendy curve rig) and key the §2 table: swing-foot height curve 0.15 at contact, 0.6 at phase 3-4, 0.5 at passing, 0 at landing; knee bend 30, 60, 80, 90, 100, 90, 60, 40, 20, 10° over phases 0-9. MEASURED, with phases 6-7 INFERRED.
3. **Overstriding.** Ours: 1.7 HW foot to foot at the widest. Rick: 1.15-1.2 HW, and the front foot lands only 0.4-0.5 L ahead of the hip. **Change:** cut the stride by about 30 % to 1.2 HW (stance chords about +28° at contact and -40° at toe-off for brisk; normal +44° front leg chord at contact, rear leg bent with the heel up). MEASURED.
4. **No head or body bob, and the phase is wrong.** Ours: 0.05-0.08 HW, lowest at contact (officer 0.01). Rick: about 0.25 HW (0.21-0.33). **Change:** key a bob of 0.25 HW peak to peak on the whole body card, with the head riding it. Brisk: high at contact, low at passing, sine-like (§2 column). Normal: a fast 2-3 f drop of about 0.3 HW starting at contact, then a slow 8-9 f rise. Never use the opposite phase (lowest at contact with a tiny amplitude), which reads as a stiff toy. MEASURED.
5. **Root travel lurches and slides back.** Ours: 5-8 f surges at 55-70 px/f, then about 20 f drifting backward at 13-25 px/f, so the feet skate and he walks nowhere. Rick: constant forward travel locked to the planted foot, easing out over about 6 f into a stop (F: 20 to 5 px/f). **Change:** drive the root with a constant speed = stride/step (about 0.12 HW/f), lock the stance foot to the floor, and ease out over the last 6 f. Check that the root x curve is monotonic. MEASURED (ours against the building band; parallax could account for a few px/f at most, not the surges).
6. **Body faces the camera while walking sideways.** Ours: a front-facing bean that scissors its legs in the picture plane. Rick: on side walks the body card turns 3/4 or into profile toward the travel (A, B, D, F, G) and the head stays front or 3/4. Front-facing bodies only walk **toward or away from** the lens (C) with short steps. **Change:** on lateral walks rotate the torso card to 3/4 or profile in the travel direction (head can stay 3/4 to the lens), and keep the front body only for walks toward or away from the camera. MEASURED (visual).
7. **Feet are dots.** Rick's feet are bars or mittens about 0.25 HW long, pointing along the walk; the toe lifts at the reach and the heel lifts at toe-off. **Change:** draw a foot bar that rotates with the shin. MEASURED (visual).
8. **Arms.** Ours: one arm stuck out horizontal, then dropped; no rhythm. Rick: with empty hands the arms swing opposite the legs (A: forearm and hand poke ahead at waist height around each kick, near arm loops behind the body); with a prop the hands simply hold it at the chest or side and do not swing (B, F). **Change:** either hold the parcel steady or swing the free arm opposite the near leg, about ±20-30° at the shoulder with the elbow soft, peaking at contact. Never a straight horizontal arm. MEASURED (visual), angles INFERRED.
9. **No lean.** Ours: 0°. Rick: 0-5° normal, 13° brisk, 25-30° sneak. **Change:** add a lean matching the gait. MEASURED A, INFERRED G.
10. **Leg ink slightly thin.** Ours: about 0.04 HW. Rick: 0.055-0.065 HW. **Change:** about 1.5x leg stroke. MEASURED approx.

What already matches: drawing on ones; the far leg drawn see-through (Rick B does this too); leg length about 1.2 HW.

## 5. Not measured / open
- Exact joint angles for phases 6-7, and for any normal (non-brisk) Rick walk over a full cycle: B gives only one step cleanly.
- Arm angles in degrees: the arms are mostly hidden or holding props in the clips read.
- Twos: no Rick walk on twos was found, but #24 shows occasional held pairs.
- Front-facing walk toward the lens (C): cadence and torso drop only; the camera dolly prevents a leg trace.
