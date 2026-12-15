"""S238 keyframes.py: render generator keyframe stills (start/end + ~1 per second) per shot from any built blend.

Video-generator pivot (owner Dec 15): Blender keyframe stills -> AI start/end-frame clips (LTX / Wan) -> assembled.
Run AFTER every set/character post-pass (rickfinish_post, harbourlift, storyprop, fgdress, propclear, ...).
usage: blender -b x.blend -P sets-kit/keyframes.py -- OUT=kf/ [SHOTS=S04,S06] [KFW=544 KFH=960] [KFFRAMES=kf_pose.json | FRAMES="S11:180,210;S04:240"] [KFSTEP=1.0]
       [KFSPP=48] [KFFPS=30] [KFTRIM=6] [KFDENOISE=1] [KFCLEAN=1]
Per shot: frames f0+TRIM .. f1-TRIM (outside the dissolve overlap), first, last and every KFSTEP seconds between
(last gap merged if < 0.5 s). Writes OUT/<shot>_<frame>.png and OUT/kf.json (shot, frame, t, camera, lens,
characters on screen, set letter, next keyframe = clip pairing). Size default 544x960 (LTX /32, Wan /16); KFW=1440 KFH=2560 for the 2K upscale reference.
KFFRAMES / FRAMES: exact frames per shot (motion thread keypose.py kf_pose.json = {shot:[frames]} or {shot:{"frames":[..]}});
shots without a list fall back to the 1/s grid. Listed frames are sorted, deduped and clamped to the shot range.
KFCLEAN=1 runs genclean (thin flicker-prone detail hidden for generation) before rendering. File Output nodes muted.
Prints KF <shot> <frame> and KF_OK n.
"""
import bpy, sys, os, json, re, math
from bpy_extras.object_utils import world_to_camera_view as w2c
from mathutils import Vector
ARGS = dict(a.split("=", 1) for a in (sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []) if "=" in a)
def E(k, d=""): return ARGS.get(k, os.environ.get(k, d))
sc = bpy.context.scene
OUT = os.path.abspath(E("OUT", "kf")); os.makedirs(OUT, exist_ok=True)
W, H = int(E("KFW", "544")), int(E("KFH", "960")); STEP = float(E("KFSTEP", "1.0")); FPS = float(E("KFFPS", str(sc.render.fps or 30)))
TRIM = int(E("KFTRIM", "6"))
if E("KFCLEAN", "1") == "1":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    try:
        import genclean; genclean.run()
    except Exception as ex: print("KF genclean failed", ex)
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = W, H, 100
sc.cycles.samples = int(E("KFSPP", "48")); sc.cycles.use_denoising = E("KFDENOISE", "1") == "1"
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
if sc.node_tree:
    for n in sc.node_tree.nodes:
        if n.type == "OUTPUT_FILE": n.mute = True
shots = json.loads(sc.get("shots", "{}")); want = [s for s in E("SHOTS", "").split(",") if s]
def frames_for(f0, f1):
    a, b = (f0 + TRIM, f1 - TRIM) if f1 - f0 > 2 * TRIM + 6 else (f0, f1)
    step = max(1, int(round(STEP * FPS))); fr = list(range(a, b, step))
    if b - fr[-1] < 0.5 * step and len(fr) > 1: fr[-1] = b
    else: fr.append(b)
    return fr
LIST = {}
if E("KFFRAMES"):
    for k, v in json.load(open(E("KFFRAMES"))).items():
        if isinstance(v, dict): v = v.get("frames", v.get("keyframes", []))
        LIST[k] = [int(x["frame"] if isinstance(x, dict) else x) for x in v]
for part in [p for p in E("FRAMES").split(";") if ":" in p]:
    k, v = part.split(":", 1); LIST[k.strip()] = [int(x) for x in v.split(",") if x.strip()]
if LIST and not want: want = list(LIST)
def pick(shot, f0, f1):
    if shot in LIST:
        fr = sorted({min(max(int(f), f0), f1) for f in LIST[shot]})
        if fr: return fr
    return frames_for(f0, f1)
def chars_on(shot, cam):
    out = []
    for c in bpy.data.objects:
        if c.type != "EMPTY" or not re.match(r"^%s_[A-Za-z0-9]+$" % shot, c.name) or c.name.endswith("_SHW"): continue
        v = w2c(sc, cam, c.matrix_world.translation + Vector((0, 0, 1.0)))
        if v.z > 0 and -0.05 < v.x < 1.05 and -0.05 < v.y < 1.1: out.append(c.name)
    return out
man = []; n = 0
for shot, (f0, f1) in sorted(shots.items()):
    if want and shot not in want: continue
    cam = bpy.data.objects.get("cam_" + shot)
    if not cam: continue
    sc.camera = cam; fr = pick(shot, f0, f1)
    for i, f in enumerate(fr):
        sc.frame_set(f); path = os.path.join(OUT, "%s_%04d.png" % (shot, f))
        if not (E("KFSKIP", "1") == "1" and os.path.exists(path)):
            sc.render.filepath = path; bpy.ops.render.render(write_still=True)
        man.append(dict(shot=shot, frame=f, t=round((f - fr[0]) / FPS, 3), file=os.path.basename(path), camera=cam.name,
                        lens=round(cam.data.lens, 1), chars=chars_on(shot, cam), next=("%s_%04d.png" % (shot, fr[i + 1])) if i + 1 < len(fr) else None,
                        clip_s=round((fr[i + 1] - f) / FPS, 3) if i + 1 < len(fr) else None))
        n += 1; print("KF", shot, f)
json.dump(dict(size=[W, H], fps=FPS, step_s=STEP, source={k: ("list" if k in LIST else "grid") for k in shots if not want or k in want}, keyframes=man), open(os.path.join(OUT, "kf.json"), "w"), indent=1)
print("KF_OK", n)
