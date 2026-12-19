# G150 Whole-body reaction table (Dec 7 ~18:20Z; owner 17:26Z "Rick has his whole body react accordingly")
Method: 30 fps bursts, by eye (automatic head/torso probes are confused by camera pushes). INFERRED, one reader, 1 clip per row.

| move | Rick clip | head | torso / shoulders | timing |
|---|---|---|---|---|
| shrug | #06 26.40-26.60 | sinks ~0.22 D into the shoulders, rolls ~6 deg | shoulders rise round it, torso a little wider | same 5 f as the arms, held |
| surprise, arms up/out | #03 53.9, #25 13.9 + 14.4 | lifts 0.1-0.3 HW, tips back | stretches up | on the pop frame, no dip (startle) |
| cheer from a slump | #11 34.53-34.80 | rights itself (roll ~30 -> 0) and the body sits up 3 f BEFORE the arms; dips ~2 f; then rises ~0.15 D with the V arms | torso straightens from the slump | head bobs 1-2 % while held |
| reach to the ground | #22 24.4-24.8 | goes with the torso and pitches down (helmet top shows) | bends ~40 deg from the hips, knees bend, a step | lean complete ~3 f before the word, hand ~0.15 s after |
| hand to the head | #13 50.20-50.43 | rolls ~10 deg into the hand | - | with the contact, held |
| one arm raises a prop beside the head | #11 29.6 | nearly still | - | the face carries it |

Rules of thumb: big two-arm moves always move the head (sink for shrugs, lift for surprise/cheer); bends move the whole torso; contact with the head tilts the head into the hand; a small one-arm prop raise can leave the head still. Kit react147 PROFILE updated (cheer with a 2 f dip, reach lean 38, touch_head, raise_one).

## Test round 18:30Z (clips in A/characters/)
- g150_cheer_v2_vs_rick.mp4 (Rick #11 34.6 left). v1 used the combo 'up' arms: both arms flung sideways for 2 f, then snapped back to hang (old combo return), face fell back to shock. WRONG. v2 = Rick's actual cheer: ONE arm fist pump ('raise' card, bent elbow, fist at head height) via L.gesture with 1 in-between, HELD to shot end; face eager in-between 2 f before, then cheesy_grin (eyes squeezed, teeth) on the pump frame; react 'cheer' (2 f head dip, rise +0.15 D) plus head bobs every 4 f. Reads close to Rick. Rick pump has 2 drawings (fist at shoulder, then head height); ours 1 in-between + pose = same count.
- g150_startle_v4_vs_rick.mp4 (Rick #03 53.9 left). v3 lowered the hat launch 0.04 D (now level with Rick at +2 f) but the hat drifted 2.5x too fast (0.12 D/f, gone in 6 f). v4 = 0.05 D/f sideways, 0.06 D/f up, decaying: hat stays beside the head 15+ f like Rick. Rick's hat travels more UP than right and leaves the top edge about 14 f after the word; ours tumbles toward the lens (inside shows), close enough.
- Lesson: combo 'up' (both arms U) is a SHOCK pose; cheers use a one-arm pump card. Test scripts react147/t150cheer.py, t150startle.py.
