# DEFAULT BUILD PATH (owner Dec 9 2026: one concrete, repeatable recipe; every approved piece ON by default)
Status: v0.1 (Dec 9 23:40Z), assembled from the Reykjavik pilot. Each step names its owner thread. A step's knobs default to the
approved look; flags exist only to turn a piece OFF for debugging. New work lands as a step here, never as a new opt-in flag.

| # | Step | Code (mvp-media branch) | Default | Owner |
|---|------|-------------------------|---------|-------|
| 0 | Script gate + VO | rules 173-179; ElevenLabs Aq10mIsYczmkxnkgtcvX eleven_v4 [energetic, playful storytelling] -> tools/narrator rickvo.sh (rule 690); measure w/s, rubberband to 3.55-3.75 | 1 gen x2 takes, pick fewest pauses | narrator |
| 1 | Cast cards | faces152 > hat3d_rick.strip > role16 > body16 > STYLE16 > bean16 (rule 691, BEAN16=1) > hair16 > glasses16 > face2 > fh16 > depth16 (ygfz4h; generators rigsheet/genall.py + bodycards16.py) | all approved Dec 9 (rounds 1-3); bean body approved Dec 10 02:39Z (body cards render-test/rvk3/bodycards16b, ygfz4h 82e81ce5) | faces/costumes |
| 2 | Scene build | engine scene + rbr shots (rule 630 starts), rickpack.apply(face2=True), camplan | Rick defaults: ~3 framings/sentence, start/end M | motion |
| 3 | Sets | build: sets-kit (yzrarr) scenekit presets (tin ceiling, wainscot, floor props, harbour dressing; fg_sliver FGD=1 for static cams). Finish (ON): blender -b X.blend -P sets-kit/rickfinish_post.py -- MODE=day|night|interior [SAVE=x.blend]; off-flags SKY=0 GRADE=0 LIGHTS=0 (yzrarr f71c543) | ON | sets |
| 4 | Post-passes | 3D hats hat3d_rick.post (HATFS=0, solidify ink); beanpass.py; propsettle.py (standing N_* props that hang over nothing go onto the nearest real surface, never the floor unless they started there); motion (order): sitfix.py (seated sets), seatlegs.py (7vfm7p 37734f4: on-cushion roots +0.16 m back, inverted-V noodle legs, LAPHANDS lap hands; night, AFTER sitfix + s12fix + s12calm because s12fix re-holds h3/b3 keys from the sit frame and would erase the lap hands; SEATLEGS=0 off; SITDIR=bodycards16b (bean body approved Dec 10); run leak probe after), feetlock.py (7vfm7p 9864102: all blends, no hops/sinks/squash, pose cards hold deepest z; FEETLOCK=0 off), tests/pairstage.py (day: S06 S06_bookseller S06_fishwife 320, Rick #22 depth two-shot), gesthold.py (day, lead holds pose through drops <=30 f; BGREST=0 default; before gestsnap), leverfix.py (pilot S09 only), insertfix.py (DOF floor f/5.6, >=0.75 m; INSERTFIX=0 off), s12fix.py + s12calm.py (pilot S12), pressinsert.py (S10 insert), hatsleak.py (exclude HATS70), camkick.py (whips on stressed words), listenpass.py (listener reaction faces), eyeline.py apply (after camkick/listenpass), walkbob.py (once per blend), gestsnap.py (day) OUT LOOKDIR (all blends; fresh build: lookcards.py makes LOOKDIR) (7vfm7p b22e8ac) | ON (EYELINE=0 = off) | faces/costumes, motion |
| 5 | Render prep | nofs.py (Freestyle OFF + bypass C16_hatink_over: a disabled hatink layer paints characters WHITE) | ON | pilot (this) |
| 6 | Cloud stills check | stills7.py FAST=0 PCT=25 SPP=8 SHOT:frame ... ; lettering 2x; owner-note faults | required before PC | pilot |
| 7 | PC chain | one WMI-launched .bat: GPU 170 W check, D: >= 210 GB guard, render (pcrender.py OPTIX 16 spp ~6 s/f), encode, push, GPU_FREE marker; next chain waits on it | required | pilot |
| 8 | Sound | sound167 soundplan.py cues/render/sfx/mix; bank /mnt/project-files/handoff/sfxbank_cc0; events from keyed actions; check rule 628 | -14 LUFS, bed ~-40 dBFS, no ducking | pilot |
| 9 | Assemble + gates | assemble (dissolve joins DISS), lookcheck, owner's-eye pass, Gate 2 | required | pilot/coordinator |

Worked example: render-test/rvk7 (chain_rvk7f.bat = steps 4-7 as post-passes on a packed blend; sound/ = step 8).
Known gaps to fold in: step 2 rickpack wiring in a fresh build (cloud rebuild not reproducible from git: pin cast/motion/kit versions);
step 4 kneel/hunch + framing passes pending (motion thread); step 3 set presets applied by hand on the pilot (sets thread to ship a post-pass preset).

LESSONS (Dec 9): never set .location on an animated object in a post-pass, shift its fcurve keys; flat props (paper, journal, rugs) must sit >= 10 mm above the surface they lie on (z-fight read as a 'glitch'); seated characters hold still (page-turn flicks of 0.2 m in 3 f read as twitching).
Staged for pilot v4 (after owner reviews v3): pressinsert f4444db, walkbob 82a8775, gestsnap f79e9a8, camkick f1b0991 (7vfm7p) + whoosh cues in sound/events.json; day-blend vignette fix yzrarr 15c859d.
Pilot v4 chain = chain_rvk7h.bat (exact step-4 order; cloud mirror p7/run_h.sh verified all *_OK on day/interior/night, stills OK, 0 hat leaks).

APPROVED Dec 10 02:39Z (rule 691, gap AU.6): bean body is in the default path. Swap on a built blend: copy bodycards16b into BODYDIR, run bean16.post(body_of=cast body map) (ygfz4h 82e81ce5: shared _SHW actions once), or bean16.lib_apply(L) before a fresh build; DROP the body16 shoulder x-scale (SH table) from rvk7faces.py.

Step 4 note (Dec 11, owner v6): run csoff.py right after beanpass on every blend: it hides the CS_<inst>_shadow contact-shadow planes, which rendered as dark rectangles + foot haze; the _SHW twins give the real lamp shadow. clipgate SHADOWCARD blocks if any come back.
Held props: clipgate samples the prop SURFACE (a sheet can cross a bed mid-face with all corners outside) against static meshes AND animated machine parts (platen/press).

## Step 5b: CLIPGATE (BLOCKING, rule 692 draft, owner v4 review Dec 10 04:09Z)
Step 5a (v6 lesson, Dec 11): run `HP_MODE=fit blender -b X.blend -P headpass.py -- X.blend` (faces ygfz4h 04a79ed8) as the LAST motion pass, after idlefloor and nofs, right before the gate: it caps head bob with the gate's own metric (pops ride the parent chain, not hp keys). handsmooth TOL is .025 (7vfm7p aa8ccc0) so idlefloor sway stays under the .035 JUMP limit. v6 day gate: 4 fails -> PASS with these two.
After nofs, before ANY render (cloud stills or PC), run on every blend with its shot list:
`blender -b X.blend -P clipgate.py -- gate.json S..`  -> CLIPGATE_PASS, or CLIPGATE_FAIL n (exit 3; the PC chain writes CLIPGATE_BLOCKED and does not render).
Blocks on: CLIP (hand / seated leg / held prop inside a set mesh > 2 cm), FLOAT (standing prop's centroid over nothing, no contact),
CAMPOP (Dec 11: a camera position/aim step > 4x both neighbouring steps and > 8 cm / 2.5 deg, or an out-and-back one-frame spike; whips/crash snaps that ramp pass; v6 S07 f437 camrick seam pop), AIR (seated hem > 4 cm above the seat), GRIP (moving prop > 9 cm from every hand), JUMP (one-frame hand outlier > 3.5 cm),
BOB (head bob > 0.10 HW p-p, or one character bobbing > 3x the shot median). Fix the pass that caused it; never raise a tolerance
to get green without the owner's OK. Only what the shot camera sees counts (CAMONLY=1). Joins (first/last 3 f) are skipped.
