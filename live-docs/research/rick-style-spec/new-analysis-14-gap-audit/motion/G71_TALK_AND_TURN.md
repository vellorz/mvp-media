# G71 Talk leans and head turns (Dec 7 2026 ~10:00Z, research thread "Close every gap to Rick's style")

## 1. Head motion per move type (batch v2, autohead tracker over 268 catalog actions, >=15 good frames)
| move | n | head bob p2p (HW) med | period f (ac>.6) | squash std |
|---|---|---|---|---|
| arm gesture | 29 | .064 | 12 | .035 |
| talk/listen lean | 29 | .117 | 18.5 | .042 |
| body turn | 10 | .180 | 13.5 | .047 |
| walk | 8 | .192 | 13 | .091 |
| hit/swing | 6 | .131 | 16 | .036 |
| bend/reach | 6 | .142 | 12.5 | .049 |
| carry | 4 | .214 | 12.5 | .038 |
| stand-up | 3 | .431 | 20 | .054 |
| fall | 2 | .577 | 8 | .090 |
Caveat: bob includes camera drift (most talk shots push in), so these are upper bounds. Guidance grade.

## 2. Talk (by eye, #04 13.5 s, #11 7.0 s at 10 fps)
- The talker's BODY holds still; acting is in the face (expression swap on the stressed word, mouth on ones) and a slow camera push.
- The listener holds a pose (eyes closed / head tilted) for the whole line.
- No idle sway. This matches rule 608 (hold still, move big).

## 3. Head turn front -> back (traced at 30 fps, #11 8.5 s; confirmed on #13 0.7 s burglar)
- f0-1 hold; f2-3 ANTICIPATION: blink + head dips ~0.05 HW and squashes; f4 eyes reopen.
- f5-f7 TURN on ones: the head acts as a SPHERE. Front features slide and compress toward the far edge while the back-of-head hemisphere wipes in from the near edge with an elliptical terminator. Visible back fraction about 15 % / 30 % / 50 % = 45 / 70 / 100 deg.
- f8 full back (snap 100 -> 180 deg in one frame).
- The torso stays FRONT through f5-f7 (zip still visible) and swaps to the back card at f8. The hat card does NOT turn (same art front and back).
- Back of head (12 Rick frames): the hair covers it according to the hair style. Short crop = top band ~45 % with a straight lower edge (#12); full hair = whole back (#11, #19); bald or capped = cream (#04 captain/chef, #23). Ours are always cream with a thin top band: fix per kind.

## 4. Kit
- /root/g61/turn/sphere.py (kit gap-audit/kit/turn71/): in-between head textures from FRONT + BACK textures by orthographic sphere rotation. Baked shading is divided out and put back so no seam shows; the rim is compressed so the ink ring is never sampled. Usage: `python3 sphere.py FRONT BACK OUT -45,-70,-100,-180 30`.
- clip.py: 2D comparison against Rick #11. Clip: characters/g71_headturn_v2_vs_rick.mp4.
- Known gap: our front hair cap and back hair band differ in height, so a square notch shows at 90 deg. Hair must be authored as one shell (front cap edge = back band edge at the sides).

## 5. Proposed (not yet rules, needs owner card)
- PT71a: head turns >= 90 deg use blink-dip anticipation (2 f) + 3 sphere in-betweens on ones (45/70/100) + snap to the back; the torso swaps on the last frame; the hat card stays.
- PT71b: back-of-head hair coverage follows the hair style (crop band ~45 %, full hair = whole back, bald = cream).

## 6. Sit, flop, stand (30 fps, #13 56.45 s burglar flop, #02 48.2/49.3 s prisoner)
- SIT/FLOP: face change 1 f before (anticipation in the face, not the body). Then a 2-3 f DROP on ones: pelvis to the seat, legs swing straight forward (flop) or bend 90 deg (sit), torso leans BACK 15-40 deg. A 1-2 f settle/rebound follows, then a dead HOLD. The head keeps only ~40-50 % of the torso lean (same as walk HEADUP), and the face stays to camera.
- The #02 sit follows a turn-away: back of head on the step, sits in 2 f, lands 3/4 looking off at the door.
- STAND-UP is slower: ~6 f. Lean forward first, then rise; the head rises ~0.5 HW.
- STRAIGHTEN from a 45 deg push lean: 3 f, ease-out, no wobble (#13 55.9 s).
- The camera follows the drop (a small tilt down or pull back) in both sits.
- Proposed PT71c: sit = face cue 1 f, drop 2-3 f on ones, lean back 15-40 deg, settle 1-2 f, hold; stand = 6 f forward-then-up; head keeps ~1/2 of the body lean.

## 7. Back-of-head hair (kit back71, sheet characters/g71_backhair_v1_vs_rick.jpg)
- This reverses the cast.py round-6 note ("Rick's back views are the plain disc"). That note was drawn from hatted or bald characters only (#04 chef/captain, #05 farmer). Haired characters show a hair mass: #12 straight crop edge, #19 and #11 full back, #01 to ~70 %.
- backhair71.paint(im, hair, style) runs on the finished backview image: hair colour with a soft left shadow ramp, no ink on the hair edge, a gloss arc near the crown, and a bun ball for buns. styles.json maps the 19 Rick-traced kinds.
- Proposed PT71b (needs the owner's card because it reverses an older note).

## 8. Hits with a tool (30 fps, #05 0.0 s mallet on piggy bank, #23 25.7 s pickaxe on wall)
- RAISE 4-5 f, eased (#23 f8-12), on the verb's subject word ("He").
- WIND-UP HOLD 6-26 f. It is a moving hold: the prop head wobbles a few px and the face switches to the anticipation emotion (#23 manic grin + wink, #05 deadpan smirk).
- STRIKE: one swing frame. The prop passes horizontal with no smear and no motion lines. CONTACT lands on the next frame, on the verb word. #05 adds 1 f of extra back-swing before the swing.
- At contact the body leans 0-20 deg toward the target (#23 ~20, #05 ~0) and the FX burst starts on ones the same frame (debris, cracks).
- Overshoot hold 5+ f, then the face returns to deadpan 6-8 f later while the prop stays at the contact spot.
- Blind test: gen_smash.py (G64, grammar only) predicted raise 4 f / hold 2 f / swing 1 f / contact. The wind-up hold is too short (Rick 6-26 f), the rest matches. Run sm1 = clip characters/g71_smash_blind_vs_rick.mp4.
- Proposed PT71d: tool hit = raise 4-5 f eased; wind-up hold >= 6 f with prop wobble and an anticipation face; 1 swing frame; contact on the verb with the FX the same frame; lean 0-20 deg; hold >= 5 f; face back to deadpan.

## 9. Stand-ups (30 fps, #14 18.3 s startle, #13 17.0 s officer behind couch, #02 48.2 s prisoner)
- STARTLE stand (#14 "fell"): eyes snap open 1 f, then a 3 f rise to standing with the arms flung out, a 1 f overshoot (tall), then a stunned hold.
- PEEK-and-rise (#13 "and goes"): a crouched peek with the head tilted ~30 deg drifts slowly for ~8 f (moving hold). The rise is 4 f: the head untilts while the body comes up, flowing straight into a walk toward the lens. The camera tracks and pushes in.
- CALM stand (#02): ~6 f, lean forward then up.
- So stand-up speed follows the emotion: 3-4 f energetic, ~6 f calm. Proposed: add to PT71c.

## 10. Built probes (kit sit71, all from Rick-traced keys)
- Startled stand-up from a seat (gen_stand/seq_stand): sleepy hold, eyes snap open 1 f, 3 f rise with the arms flung out, 1 f overshoot, shock hold. Rick #14 rises in ~2 f. Clip characters/g71_standup_startle_v1_vs_rick.mp4 (Rick is a close-up there, so compare timing only).
- Smash: blind v1 (grammar only, characters/g71_smash_blind_vs_rick.mp4) got the TIMING right but the POSES wrong. The wind-up held the tool horizontal across the face (Rick: overhead beside the head, pick head above the hat), and contact pointed down-right at nothing (Rick: a diagonal into the wall at head height). v2/v3 (gen_smash2) use Rick's poses: overhead wind-up behind the head plane, moving hold, 1 swing frame, diagonal contact. Clip characters/g71_smash_v2_vs_rick.mp4. Lesson: grammar timing transfers blind; tool pose geometry has to be traced per tool type (overhead tools vs side swings).
- Smash v3 (wall 0.56 m): the pick head now lands in the wall on the contact frame. Clip characters/g71_smash_v3_vs_rick.mp4. The remaining difference is the face: Rick goes deadpan ~7 f after contact, ours ~14 f.

## 11. Frontal walk toward the lens (#13 17.55 s officer, 30 fps, head tracker 13_fw)
- The camera dollies back and LOCKS on the head: in frame the head drifts only 0.04-0.18 HW, with a slow ~0.07 HW rise over ~40 f and no per-step bob visible. Under it the legs alternate (the swing knee bends and the foot lifts) and the body sways a little. The arms hang at the sides with a small swing.
- Rule for builders (guidance): on a walk toward the lens, track the head with the camera and keep the step motion in the legs and torso, not in the frame position of the head.

## 12. Turn-away on the real rig (kit turn71/seq_turn.py, clip characters/g71_turnaway_rig_v1_vs_rick.mp4)
- On the teacher rig, frame for frame against Rick #11 8.5 s: hold, blink-dip with a head squash, sphere faces 45/70/100 deg as extra face planes on the head pivot, then the back face + back torso + back legs on f8. The arms are hidden in the back view (Rick shows none). Then a walk away.
- Back hair colour must be SAMPLED from the drawn front texture (backhair71 'auto:FRONT.png'). cast.json 'hair' can differ from the traced paint: teacher json (70,48,32) vs drawn (35,32,38).
- Builder integration: make the 4 turn textures per kind and expression with sphere.py after cast.py, add them as face cards (same size and location as the 'neutral' card), and key them on ones.

## 7. G80 body turns 3/4 <-> front (~10:48Z, 30 fps word-stamped bursts /root/g61/tu80: #08 37.3, #22 41.8, #14 34.3, #21 60.0, #13 14.3, #19 12.9, #01 61.8, #08 32.8)
- 3/4 -> front takes 2-3 f on ones: head features slide first (0-1 f lead), torso card swaps on the same or next frame; the face expression changes ON the turn (smug 3/4 -> smile front, #08; asleep 3/4 -> one eye open front, #14). Legs unchanged.
- Groups turn STAGGERED 2-5 f apart (#22: centre soldier f22, right soldier f25-27), never all on one frame (same as G78 startles).
- Several catalog "turns" are the 3D camera orbiting a lens-facing card (#21 driver, #19 players): no drawing change at all.
- Ours: motion.turn_plan 0 -> 3 = steps at f0/f1/f3 (4 f), torso top card swap (r8). Within 1 f of Rick: no gap, no rule. Keep group turns staggered in shot scripts.
