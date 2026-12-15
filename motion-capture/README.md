# Rick motion capture (thread "Capture Rick's character motion exactly", Dec 15 2026)
Goal (owner 02:40Z Dec 15): NOT canned clips. Use Rick's footage as training data for a GENERATOR (beat description -> Rick-like motion for our rig, natural variation, never the same twice), validated on held-out Rick shots. Motion thread (7vfm7p) owns rig integration.

Pipeline (rickcap/): segment.py (SAM2.1 small, CPU, seed points -> per-frame character masks) -> track.py analyse() (head equator fit, torso PCA bean, limb ink skeleton -> polylines/keypoints) -> export.py (camera removed via background ORB partial-affine chain, HW units hip origin y up, near/far legs by ink darkness, foot speed, holds) -> qa.py overlay sheets. batch.py runs every catalogued span (skips done; resume = `python3 batch.py 2`). changes.py = image-level drawing-change detector (holds/ones/twos), UNCALIBRATED. track2.py/rerun2.py = partial tracker v2 by a subagent cut off by usage limit: UNREVIEWED.
Setup on a fresh container: pip install opencv-python-headless scikit-image scipy torch torchvision (cpu index) + git+https://github.com/facebookresearch/sam2.git; checkpoint dl.fbaipublicfiles.com/segment_anything_2/092824/sam2.1_hiera_small.pt -> /home/user/models/. Rick full-fps videos: mvp-bridge reference/rick-new/full/.
jobs/v*.json: 149 catalogued action spans (#04 25, #10 12, #12 26, #22 24, #24 17, #34 26, #35 19) with seed points, label, facing, camera, quality.
spans/: 24 captured spans (quality 3 first) with track/clip json, qa sheets, masks.
r24_walk/: Rick #24 grandma walk f735-761 (clean): body drop ~0.45 HW at widest stride (f743) vs passing (f740), MEASURED.
Known weak: arms, close-ups, partial bodies, spans crossing cuts (v24_900 alternates shots).
