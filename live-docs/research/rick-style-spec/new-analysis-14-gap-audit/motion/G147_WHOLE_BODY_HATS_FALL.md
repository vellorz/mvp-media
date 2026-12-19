# G147 Whole-body reaction, 3D hats, startle hat flight, fall v4 (Dec 7 17:30Z+)
Trigger: owner notes 17:23-17:26Z: startle hat "doesn't fly off like it should"; hats "really, really cheaply done"; fall "his has full body movements, yours is just the guy falling over ... the shadow keeps in place below his feet even though his feet is in the sky"; shrug "whenever he picks up his arms, his head bobs ... Rick has his whole body react accordingly".

## 1. Whole-body reaction (Rick #06 26.40-26.60 shrug, #25 13.90/14.40, #03 53.9, #23 36.3)
- Every arm move is paired with a head + torso + shoulder move on the SAME frames as the arm rise (on ones, eased out), then held with the arms.
- Shrug: the head SINKS into the shoulders ~0.20-0.25 D over ~5 f and rolls ~6 deg; the shoulders come up around it; the torso widens slightly. The chin ends over the collar.
- Arms up/out in surprise or cheer: the head LIFTS 0.1-0.3 HW and tips back; the hat (if any) rides or launches.
- Reach/point: the torso leans toward the target and the head follows (G64/G85 leans).
- Kit: gap-audit/kit/react147/react.py react(L, ch, f0, n, kind) with kinds shrug/lift/reach/point; call before L.finish. Test: characters/g147_shrug_body_v1_vs_rick.mp4 (+ .jpg): Rick | arms only (before) | whole body (new).

## 2. Hats are 3D models (Rick #03 top hat, #07 cowboy)
- Rick's hats are real 3D meshes: satin black felt with a soft sheen, a metallic gold band and brim binding (top hat), curled brims, a thin dark outline, lit by the scene. When they fly they tumble in 3D and show the inside.
- Ours were flat 2D cards with a painted highlight blob: the "cheap" look.
- Kit: gap-audit/kit/hat3d/hat3d.py tophat()/cowboy() (lathed meshes, closed, inverted-hull ink outline, inner material). D = visible head disc diameter (teacher 0.40 m, not the 0.55 face card). Seat: band bottom 0.20 D under the head top; the back half of the brim hides behind the head card.

## 3. Startle hat flight (Rick #03 53.90-54.37, 30 fps)
- Tips -1 f (in-between), launched ON the word, rises ~0.3 D in the first frame then ~0.15 D/f decaying to a plateau about 1 D above the head by +4 f, while drifting sideways ~0.13 D/f; tumbles ~12 deg/f about the view axis + ~5 deg/f forward so the inside shows; still in frame at +14 f when the shot dissolves.
- Ours v1 (G78) shot straight up out of frame in ~6 f, spinning flat.

## 4. Fall (Rick #07 16.80-17.40)
- Knees BUCKLE first (3 f: hips drop ~15 %, knees forward, feet planted), then the body pitches over the planted feet with the legs straightening and trailing behind (~7 f, accelerating), head tipped back ~20 deg to keep the face to camera, arms trailing; lands flat (head squash 2 f, dust burst); the feet stay on the ground. The shadow follows the whole body.
- Ours v3 pivoted the whole character as one plank about the feet, lifted it off the ground, and left the blob shadow under the starting feet.
- Kit: /root/g147 t147fall.py (legs as bendable ink curves, body-following shadow, 3D cowboy hat that hangs then drops).

## v2 round (18:03-18:10Z)
- Fall v5: buckle lengthened to 7 f (Rick #07 16.83-17.07), pitch 6 f, impact ~14 f after the buckle starts (= Rick). Clip characters/g147_fall_v5_vs_rick.mp4 (+ .jpg). Still off: Rick frames tighter and lower, bigger brown dust, capsule torso reads fuller.
- Startle v2: first hop 0.16 D, then 0.12 D/f decaying, 0.12 D/f sideways (Rick #03). Clip characters/g147_startle_hat3d_v2_vs_rick.mp4. Still a little high at +2 f.
- Face life (owner 17:55Z "his facial expressions seem to always be moving ... even blinks"): rules 573/574 already cover it; our test scripts called L.finish(blink_every=999) without lib_faces_patch, so test clips had no blinks. Every test from now uses LF.apply(L) + LF.swap_all. Clip faces/g147_face_life_v1_vs_rick.mp4. Rick's constant motion is mostly mouth on ones (575) + lid levels; the local teacher has no talk drawings (Reykjavik cast does).
- Kits: gap-audit/kit/react147 (react.py + t147 tests), hat3d (tophat, cowboy), tkrtgf.

## Fall v6 (G150 round, 19:10Z; clip A/characters/g150_fall_v6_vs_rick.mp4, script react147/t150fall.py)
- Camera like Rick #07: medium and low (horizon ~55 % H), body ~55-60 % of frame height; from the pitch the camera glides down after the head (snap-start + long glide, G148) and ends close and low on the face in the dirt.
- Dust = soft see-through sandy-brown haze (no ink outline), three clouds (head, torso, feet) that grow and creep up slowly, placed BEHIND the lying body so the body stays readable. v6a outlined puff cards and v6c front haze hid the body: wrong.
- Faces now run LF.apply (blinks, swap styles).
- Still off: Rick's buckle bends forward at the hips toward the lens with the head leading; the hat stays in frame high above (ours leaves the top when the camera drops). Rick's torso capsule reads fuller (costume thread).

## Fall v7 (G160, Dec 7 22:50Z; clip characters/g160_fall_v7_vs_rick.mp4 + _strip.jpg (f0/8/12/16/24/40), script react147/t160fall.py)
Owner (on v4-v6): "His has full body movements, and yours is just the guy falling over, moving nothing at all". Re-traced Rick #07 (rf5 frames, 30 fps):
- Timing: buckle starts on Rick's f11 (T=11), 2 f stiffen before it (hips up, torso back, chin up, arms lift a little); buckle 7 f; pitch 6 f; face hits ~f25.
- Buckle bends FORWARD at the hips toward the lens: the torso jackknifes ~45 deg by the end of the buckle and the lean pivot also tips ~27 deg about X so the torso foreshortens and the head comes at the camera, head leading. Knees go forward and apart, hips drop 18 %.
- Pitch: fall line 22 deg toward camera-right AND toward the lens (was pure sideways); the legs straighten and trail behind the torso from the planted feet; the head keeps a world tilt of 40 deg or less so the face reads big; after impact, head squash 2 f, then the head rolls back up to the lens, feet drag.
- Arms: on the drop the front arm flicks forward/out and the back arm swings back, then both trail behind the body with 1 f of drag; after the slap they STAY trailing along the body (v7a folded them into the torso, so they vanished).
- Hat: pops on the buckle and is held screen-locked high in the top-left of frame while the camera drops, then drifts down and settles tilted behind the head's top-left (Rick f30-45). It stays in frame on every frame.
- Camera: x follows the head from the buckle (1 f lag); from the pitch a long glide down to a low view of the face, ended ~0.35 m further back than v6 so the torso and arms stay in. Root billboard yaw muted (it swung the lying body away from the lens).
- Shadow follows the body in x and y; it is hidden by the low camera once he is lying.
- Still off: Rick's torso capsule is fuller and his end framing shows the whole lying body; his dust is bigger and denser.
