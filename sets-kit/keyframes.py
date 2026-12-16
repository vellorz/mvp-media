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
        LIST[k] = v
for part in [p for p in E("FRAMES").split(";") if ":" in p]:
    k, v = part.split(":", 1); LIST[k.strip()] = [int(x) for x in v.split(",") if x.strip()]
if LIST and not want: want = list(LIST)
# S243 face-variant keys (faces rule Dec 15: never interpolate an expression inside a clip): a list entry may be a dict
# {"frame":F, "end":Fe, "start":Fs} -> renders <shot>_<F>_end.png at Fe (old face, ends the previous clip) and _start.png at Fs
# (new face, starts the next clip). Plain ints render one image used for both. kf.json "clips" pairs start(i) -> end(i+1).
def norm(x, f0, f1):
    cl = lambda f: min(max(int(f), f0), f1)
    if isinstance(x, dict):
        F = cl(x.get("frame", x.get("start", x.get("end"))))
        return dict(frame=F, end=cl(x["end"]) if "end" in x else None, start=cl(x["start"]) if "start" in x else None)
    return dict(frame=cl(x), end=None, start=None)
def pick(shot, f0, f1):
    if shot in LIST and LIST[shot]:
        d = {}
        for x in LIST[shot]:
            e = norm(x, f0, f1); d[e["frame"]] = e
        return [d[k] for k in sorted(d)]
    return [dict(frame=f, end=None, start=None) for f in frames_for(f0, f1)]
def chars_on(shot, cam):
    out = []
    for c in bpy.data.objects:
        if c.type != "EMPTY" or not re.match(r"^%s_[A-Za-z0-9]+$" % shot, c.name) or c.name.endswith("_SHW"): continue
        v = w2c(sc, cam, c.matrix_world.translation + Vector((0, 0, 1.0)))
        if v.z > 0 and -0.05 < v.x < 1.05 and -0.05 < v.y < 1.1: out.append(c.name)
    return out
# S241 per-shot setup copied from Reykjavik stills7.py (5kt6vs): only this shot's CHR_/SHC_ collections enabled (other shots' cast and
# shadow twins otherwise block light: S11 street rendered dark), LL_* light-link collections trimmed to the shot, compositor pixel
# widths (ink/rim) scaled to the keyframe width (KFPCT, default KFW/1440*100). KFSETUP=0 skips it.
_LLF = {}
for _cn in ("LL_chr_cards", "LL_chr_only", "LL_twins"):
    _c = bpy.data.collections.get(_cn)
    if _c: _LLF[_cn] = list(_c.objects)
PCT_ = float(E("KFPCT", str(W / 1440 * 100)))
_OTHER = {}
def shot_setup(n):
    if E("KFSETUP", "1") != "1": return
    # S248: objects of OTHER shots that also sit in shared collections (HATS70 3D hats) survive the CHR_ exclude and float in frame
    # (S07 fisherman's bowler in the S06 dive plate): take them off camera + shadow for this shot.
    for o in bpy.data.objects:
        m = re.match(r"^(S\d\d)_", o.name)
        if not m: continue
        if o.name not in _OTHER: _OTHER[o.name] = (o.visible_camera, o.visible_shadow)
        if m.group(1) != n: o.visible_camera = False; o.visible_shadow = False
        else: o.visible_camera, o.visible_shadow = _OTHER[o.name]
    vl = bpy.context.view_layer
    for lc in vl.layer_collection.children:
        if lc.name.startswith("CHR_"): lc.exclude = (lc.name != "CHR_" + n)
        if lc.name.startswith("SHC_"): lc.exclude = (lc.name != "SHC_" + n)
    for lc in vl.layer_collection.children:
        if lc.name == "CHR_" + n:
            for ch in lc.children: ch.exclude = False
    keep = set()
    for _cn in ("CHR_" + n, "SHC_" + n):
        _c = bpy.data.collections.get(_cn)
        if _c: keep.update(_c.all_objects)
    for _cn, objs in _LLF.items():
        _c = bpy.data.collections[_cn]
        for o in list(_c.objects): _c.objects.unlink(o)
        for o in objs:
            if o in keep: _c.objects.link(o)
        if _cn != "LL_chr_only":
            for k in _c.collection_objects: k.light_linking.link_state = "EXCLUDE"
    NT = sc.node_tree
    if NT and PCT_ < 100:
        INK = json.loads(sc.get("inkside", "{}")); IPX = json.loads(sc.get("inkpx", "{}"))
        if NT.animation_data: NT.animation_data_clear()
        for k, v in IPX.items():
            nd = NT.nodes.get(k)
            if nd is None: continue
            if k in ("ink_tr", "key_tr"): nd.inputs["X"].default_value = INK.get(n, 1) * v * PCT_ / 100
            elif k in ("ink_tr10", "key_tr10"): nd.inputs["X"].default_value = -INK.get(n, 1) * v * PCT_ / 100
            else: nd.distance = (1 if v > 0 else -1) * max(1, int(round(abs(v) * PCT_ / 100)))
        for nd in NT.nodes:
            if nd.name.startswith("r31_") and nd.bl_idname == "CompositorNodeDilateErode" and not nd.get("pct_done"):
                d = nd.distance; nd.distance = (1 if d > 0 else -1 if d < 0 else 0) * max(1 if d else 0, int(round(abs(d) * PCT_ / 100))); nd["pct_done"] = 1
    print("KF setup", n, "LL", len(bpy.data.collections["LL_chr_cards"].objects) if "LL_chr_cards" in bpy.data.collections else 0, flush=True)
# S241 KFPIN: set reveals (year boards that pop in by scale) are pinned at their final value; an edge-on half-scaled board in a
# start keyframe smears in AI clips. Substring list, default yearboard; KFPIN= (empty) keeps the animation.
for o in bpy.data.objects:
    if not any(k and k in o.name for k in E("KFPIN", "yearboard").split(",")): continue
    ad = o.animation_data
    if not (ad and ad.action): continue
    for fc in [fc for fc in ad.action.fcurves if fc.data_path in ("scale", "rotation_euler", "location")]:
        v = fc.keyframe_points[-1].co[1] if len(fc.keyframe_points) else None
        dp, i = fc.data_path, fc.array_index; ad.action.fcurves.remove(fc)
        if v is not None: getattr(o, dp)[i] = v
    print("KF pin", o.name, tuple(round(x, 2) for x in o.scale), flush=True)
sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 2; sc.cycles.transparent_max_bounces = 16
# S244 KFFIX=1 (camera thread kfframe, AY.24): when the lead head is cut at a frame edge in a keyframe, swing the camera so the lead
# sits in Rick's .35/.65 slot for that still only (keys restored after). KFCLIPS=kf_clips.json (motion facelock) replaces the
# auto clip pairing in kf.json.
FIX = E("KFFIX", "1") == "1"
if FIX:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from kfframe import fix as _fix, restore as _restore, commit as _commit
def _heads(S):
    return [(o.name, bpy.data.objects[o.name + "_hp"]) for o in bpy.data.objects if re.match(S + r"_[^_]+$", o.name) and (o.name + "_hp") in bpy.data.objects and not o.hide_render]
man = []; clips = []; n = 0
for shot, (f0, f1) in sorted(shots.items()):
    if want and shot not in want: continue
    cam = bpy.data.objects.get("cam_" + shot)
    if not cam: continue
    shot_setup(shot); sc.camera = cam; ks = pick(shot, f0, f1); imgs = []
    for i, k in enumerate(ks):
        vars_ = [("", k["frame"])] if k["end"] is None and k["start"] is None else \
                [(tag, k[tag] if k[tag] is not None else k["frame"]) for tag in ("end", "start") if not ((tag == "end" and i == 0) or (tag == "start" and i == len(ks) - 1))]
        names = {}
        for tag, f in vars_:
            sc.frame_set(f); fn = "%s_%04d%s.png" % (shot, k["frame"], ("_" + tag) if tag else "")
            path = os.path.join(OUT, fn)
            d = None
            if FIX:
                d = _fix(sc, cam, _heads(shot), f)
                if d: _commit(cam, d); sc.frame_set(f); print("KFFIX", shot, f, {q: v for q, v in d.items() if q in ("lead", "x0", "x1", "yaw_deg")}, flush=True)
            if E("KFSTILLS", "1") == "1" and not (E("KFSKIP", "1") == "1" and os.path.exists(path)):
                sc.render.filepath = path; bpy.ops.render.render(write_still=True)
            if FIX and d: _restore(cam, d)
            names[tag or "end"] = fn; names.setdefault("start", fn) if not tag else None
            man.append(dict(shot=shot, frame=k["frame"], render_frame=f, variant=tag or "both", t=round((k["frame"] - ks[0]["frame"]) / FPS, 3),
                            file=fn, camera=cam.name, lens=round(cam.data.lens, 1), chars=chars_on(shot, cam)))
            n += 1; print("KF", shot, f, fn, flush=True)
        names.setdefault("start", names.get("end")); names.setdefault("end", names.get("start")); imgs.append(names)
    for i in range(len(ks) - 1):
        clips.append(dict(shot=shot, start=imgs[i]["start"], end=imgs[i + 1]["end"], clip_s=round((ks[i + 1]["frame"] - ks[i]["frame"]) / FPS, 3)))
if E("KFCLIPS"):
    _cj = json.load(open(E("KFCLIPS"))); clips = []
    for _s, _cl in _cj.items():
        if want and _s not in want: continue
        for c in _cl: clips.append(dict(c, shot=_s, start_file="%s_%04d.png" % (_s, c["start"]), end_file="%s_%04d.png" % (_s, c["end"])))
json.dump(dict(size=[W, H], fps=FPS, step_s=STEP, source={k: ("list" if k in LIST else "grid") for k in shots if not want or k in want}, keyframes=man, clips=clips), open(os.path.join(OUT, "kf.json"), "w"), indent=1)
print("KF_OK", n)
# S246 PLATE mode (owner Dec 15: zero AI anomalies -> the background never comes from the generator; the AI clip supplies only the
# characters, composited over a true Blender plate). KFPLATE=1: per clip (kf.json clips), render plate_<shot>_<a>_<b>/<frame>.png
# for every PLSTEP-th frame a..b with the shot's characters invisible to camera but still casting shadows (visible_camera off keeps
# shadow rays), plus mask_<a>.png / mask_<b>.png = character alpha at the two keyframes (film transparent, everything else hidden
# from camera, compositor off, PLMSPP spp). PLSPP sets plate samples (default KFSPP). KFSTILLS=0 skips the keyframe stills.
def _chars(shot):   # character instances (roots with a _hp head) + their parts + HELD_<shot>_* held props; shot props (mailboxes) stay
    O = bpy.data.objects
    roots = [o.name for o in O if re.match(r"^%s_[A-Za-z0-9]+$" % shot, o.name) and (o.name + "_hp") in O]
    out = [o for o in O if any(o.name == r or o.name.startswith(r + "_") for r in roots) and not o.name.endswith("_SHW")]
    for c in bpy.data.collections:
        if c.name.startswith("HELD_" + shot + "_"): out += [o for o in c.all_objects if o not in out]
    return out
def _movers(shot, ch, a, b):   # S251: shot props that MOVE within the clip (postman's letter entering the mailbox) belong to the
    c = bpy.data.collections.get("CHR_" + shot)   # character layer: in the masks, out of the static plate
    if not c: return []
    keep = set(o.name for o in ch); cand = [o for o in c.all_objects if o.name not in keep and not o.name.endswith("_SHW") and o.type in ("MESH", "CURVE", "FONT", "SURFACE", "EMPTY")]
    fs = sorted(set([a, (a + b) // 2, b] + list(range(a, b + 1, 4)))); M = {}
    for f in fs:
        sc.frame_set(f)
        for o in cand: M.setdefault(o.name, []).append(o.matrix_world.copy())
    out = []
    for o in cand:
        m = M[o.name]
        if any(max(abs(m[i][r][k] - m[0][r][k]) for r in range(3) for k in range(4)) > 1e-3 for i in range(1, len(m))): out.append(o)
    if out: print("KF movers", shot, a, b, [o.name for o in out][:12], flush=True)
    return out
if E("KFPLATE", "0") == "1":
    PST = int(E("PLSTEP", "1")); sc.cycles.samples = int(E("PLSPP", E("KFSPP", "48")))
    for cl in clips:
        shot = cl["shot"]
        if isinstance(cl.get("start"), int): a, b = cl["start"], cl["end"]
        else: a, b = (int(re.search(r"_(\d{4})", cl[k]).group(1)) for k in ("start", "end"))
        cam = bpy.data.objects["cam_" + shot]; shot_setup(shot); sc.camera = cam
        pd = os.path.join(OUT, "plate_%s_%04d_%04d" % (shot, a, b)); os.makedirs(pd, exist_ok=True)
        ch = _chars(shot); vis = {o.name: o.visible_camera for o in ch}
        for o in ch: o.visible_camera = False
        fr = list(range(a, b + 1, PST)); fr += [b] if fr[-1] != b else []
        for f in fr:
            path = os.path.join(pd, "%04d.png" % f)
            if os.path.exists(path): continue
            sc.frame_set(f); sc.render.filepath = path; bpy.ops.render.render(write_still=True); print("PLATE", shot, f, flush=True)
        for o in ch: o.visible_camera = vis[o.name]
        # character masks at the two keys
        keep = set(o.name for o in ch); hid = []
        for o in bpy.data.objects:
            if o.type in ("MESH", "CURVE", "FONT", "SURFACE", "META") and o.name not in keep and o.visible_camera: o.visible_camera = False; hid.append(o)
        st = (sc.render.film_transparent, sc.render.use_compositing, sc.cycles.samples, sc.render.image_settings.color_mode, sc.cycles.use_denoising)
        sc.render.film_transparent = True; sc.render.use_compositing = False; sc.cycles.samples = int(E("PLMSPP", "8")); sc.render.image_settings.color_mode = "RGBA"; sc.cycles.use_denoising = False
        for f in (a, b):
            sc.frame_set(f); sc.render.filepath = os.path.join(pd, "mask_%04d.png" % f); bpy.ops.render.render(write_still=True); print("PLATEMASK", shot, f, flush=True)
        sc.render.film_transparent, sc.render.use_compositing, sc.cycles.samples, sc.render.image_settings.color_mode, sc.cycles.use_denoising = st
        for o in hid: o.visible_camera = True
        cl["plate"] = os.path.basename(pd)
    json.dump(dict(size=[W, H], fps=FPS, keyframes=man, clips=clips), open(os.path.join(OUT, "kf.json"), "w"), indent=1)
    print("PLATE_OK", len(clips))
# S247 KFLOCK=1 (pipeline architecture Dec 15: homography cannot undo a 3D camera move -> generator gets a LOCKED camera, the
# move is added on the composite). Per clip A->B, into lock_<shot>_<A>_<B>/:
#   key_A.png, key_B.png   both rendered through a frozen copy of the camera at A's pose (B at its own frame, A's camera)
#   mask_A.png, mask_B.png RGBA character alpha at the two keys (same frozen camera)
#   plate.png              ONE static plate: characters fully gone (no camera, no shadow), same frozen camera
#   plate_os.png           the same plate with LKOS (15 %) overscan: sensor and resolution x1.15, same centre (post push/pan margin)
#   shadow/NNNN.png        per-frame character SHADOW pass A..B (every LKSTEP): all set objects = shadow catchers, characters
#                          invisible to camera but casting, film transparent -> alpha = character shadow (multiply onto plate)
# Choice (pipeline asked): shadowless static plate + per-frame shadow pass, because walkers' shadows move.
if E("KFLOCK", "0") == "1":
    LST = int(E("LKSTEP", "1")); OS0 = float(E("LKOS", "0.15")); SSPP = int(E("LKSSPP", "8")); RB = float(E("LKROUTEB", "1.3"))
    MESHT = ("MESH", "CURVE", "FONT", "SURFACE", "META")
    def _render(path, f):
        sc.frame_set(f); sc.render.filepath = path; bpy.ops.render.render(write_still=True)
    def _lockcam(cam, f, shot):
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); ce = cam.evaluated_get(dg)
        ld = bpy.data.cameras.get("rkLOCK_" + shot) or cam.data.copy(); ld.name = "rkLOCK_" + shot
        lk = bpy.data.objects.get("rkLOCK") or bpy.data.objects.new("rkLOCK", ld); lk.data = ld
        if lk.name not in sc.collection.objects: sc.collection.objects.link(lk)
        lk.animation_data_clear(); ld.animation_data_clear(); lk.constraints.clear()
        lk.matrix_world = ce.matrix_world.copy(); ld.lens = ce.data.lens; ld.shift_x, ld.shift_y = ce.data.shift_x, ce.data.shift_y
        ld.sensor_width, ld.sensor_height = cam.data.sensor_width, cam.data.sensor_height
        try: ld.dof.focus_distance = ce.data.dof.focus_distance
        except Exception: pass
        return lk, ld
    def _shadowpass(pd, ch, keep, fr):
        st = (sc.render.film_transparent, sc.render.use_compositing, sc.cycles.samples, sc.render.image_settings.color_mode, sc.cycles.use_denoising)
        vis = {o.name: o.visible_camera for o in ch}
        sc.render.film_transparent = True; sc.render.use_compositing = False; sc.render.image_settings.color_mode = "RGBA"
        catch = [o for o in bpy.data.objects if o.type in MESHT and o.name not in keep and o.visible_camera and not o.hide_render and not o.is_shadow_catcher]
        for o in catch: o.is_shadow_catcher = True
        for o in ch: o.visible_camera = False
        sc.cycles.samples = SSPP; sc.cycles.use_denoising = True; os.makedirs(os.path.join(pd, "shadow"), exist_ok=True)
        for f in fr:
            pth = os.path.join(pd, "shadow", "%04d.png" % f)
            if not os.path.exists(pth): _render(pth, f); print("LOCKSHADOW", f, flush=True)
        for o in catch: o.is_shadow_catcher = False
        for o in ch: o.visible_camera = vis[o.name]
        sc.render.film_transparent, sc.render.use_compositing, sc.cycles.samples, sc.render.image_settings.color_mode, sc.cycles.use_denoising = st
    def _masks(pd, ch, keep, a, b):
        st = (sc.render.film_transparent, sc.render.use_compositing, sc.cycles.samples, sc.render.image_settings.color_mode, sc.cycles.use_denoising)
        sc.render.film_transparent = True; sc.render.use_compositing = False; sc.render.image_settings.color_mode = "RGBA"
        sc.cycles.samples = int(E("PLMSPP", "8")); sc.cycles.use_denoising = False
        hid = [o for o in bpy.data.objects if o.type in MESHT and o.name not in keep and o.visible_camera]
        for o in hid: o.visible_camera = False
        _render(os.path.join(pd, "mask_A.png"), a); _render(os.path.join(pd, "mask_B.png"), b)
        for o in hid: o.visible_camera = True
        sc.render.film_transparent, sc.render.use_compositing, sc.cycles.samples, sc.render.image_settings.color_mode, sc.cycles.use_denoising = st
    def _bind(cam, lk, on, saved):   # S250: camera-parented lights (harbourlift rkHL_fill/back) and character cards that
        if on:                           # LOCKED_TRACK the shot camera must follow the FROZEN camera, else light + card yaw drift
            saved.clear()
            for o in list(cam.children):
                saved.append(("p", o, o.matrix_parent_inverse.copy())); mpi = o.matrix_parent_inverse.copy(); o.parent = lk; o.matrix_parent_inverse = mpi
            for o in bpy.data.objects:
                for k in o.constraints:
                    if getattr(k, "target", None) == cam: saved.append(("c", k, None)); k.target = lk
        else:
            for kind, x, m in saved:
                if kind == "p": x.parent = cam; x.matrix_parent_inverse = m
                else: x.target = cam
            saved.clear()
    _RAYS = {}; _RAYN = ("visible_camera", "visible_shadow", "visible_diffuse", "visible_glossy", "visible_transmission", "visible_volume_scatter")
    def _plate_on(shot, ch):   # S249: flags alone leave foot shadow dots (S06); exclude the shot's CHR_/SHC_/HELD_ collections and
        keep = set(o.name for o in ch)   # re-link the shot's PROPS (mailboxes etc.) into a temp collection
        pc = bpy.data.collections.get("rkPLATEPROPS") or bpy.data.collections.new("rkPLATEPROPS")
        if pc.name not in sc.collection.children: sc.collection.children.link(pc)
        c = bpy.data.collections.get("CHR_" + shot)
        for o in (c.all_objects if c else []):
            if o.name not in keep and not o.name.endswith("_SHW") and o.name not in pc.objects: pc.objects.link(o)
        for lc in bpy.context.view_layer.layer_collection.children:
            if lc.name in ("CHR_" + shot, "SHC_" + shot) or lc.name.startswith("HELD_" + shot + "_"): lc.exclude = True
        _RAYS.clear()   # S251: own-shot objects also linked in shared collections (HATS70 3D hats) survive the exclude -> all rays off
        for o in ch:
            if o.name in pc.objects: continue
            _RAYS[o.name] = [getattr(o, r) for r in _RAYN]
            for r in _RAYN: setattr(o, r, False)
    def _plate_off(shot):
        for n, v in _RAYS.items():
            o = bpy.data.objects.get(n)
            if o:
                for r, x in zip(_RAYN, v): setattr(o, r, x)
        _RAYS.clear()
        pc = bpy.data.collections.get("rkPLATEPROPS")
        if pc:
            for o in list(pc.objects): pc.objects.unlink(o)
            sc.collection.children.unlink(pc)
        for lc in bpy.context.view_layer.layer_collection.children:
            if lc.name.startswith("HELD_" + shot + "_"): lc.exclude = False
        shot_setup(shot)
    for cl in clips:
        shot = cl["shot"]
        if isinstance(cl.get("start"), int): a, b = cl["start"], cl["end"]
        else: a, b = (int(re.search(r"_(\d{4})", cl[k]).group(1)) for k in ("start", "end"))
        cam = bpy.data.objects["cam_" + shot]; shot_setup(shot); sc.camera = cam
        pd = os.path.join(OUT, "lock_%s_%04d_%04d" % (shot, a, b)); os.makedirs(pd, exist_ok=True)
        # S248 camera thread post2d fit (vendored sets-kit/post2d.py): overscan per clip; dives/pulls -> route B
        fit = {}
        if E("LKFIT", "1") == "1":
            try:
                sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import post2d; post2d.blender_fit([shot, str(a), str(b), os.path.join(pd, "fit.json"), str(1 + OS0)])
                fit = json.load(open(os.path.join(pd, "fit.json")))["summary"]
            except Exception as ex: print("LOCK fit failed", ex, flush=True)
            sc.camera = cam
        need_os = float(fit.get("need_overscan", 1.0)); need_res = float(fit.get("need_res", 1.0))
        route = E("LKROUTE", "") or ("B" if (need_res > RB or need_os > RB) else "A")
        OS = max(OS0, need_os * 1.02 - 1)
        ch = _chars(shot); ch += _movers(shot, ch, a, b); keep = set(o.name for o in ch); vis = {o.name: (o.visible_camera, o.visible_shadow) for o in ch}
        rx, ry = sc.render.resolution_x, sc.render.resolution_y
        lockf = a if route == "A" else b   # route B: characters keyed at the END (close-up) framing, so the layer only shrinks
        lk, ld = _lockcam(cam, lockf, shot); sc.camera = lk; _sv = []; _bind(cam, lk, True, _sv)
        _render(os.path.join(pd, "key_A.png"), a); _render(os.path.join(pd, "key_B.png"), b)
        _masks(pd, ch, keep, a, b)
        fr = list(range(a, b + 1, LST)); fr += [b] if fr[-1] != b else []
        _plate_on(shot, ch); sc.camera = lk
        _render(os.path.join(pd, "plate.png"), lockf)
        if route == "A":
            sw, sh = ld.sensor_width, ld.sensor_height
            sc.render.resolution_x, sc.render.resolution_y = int(round(W * (1 + OS) / 2) * 2), int(round(H * (1 + OS) / 2) * 2)
            ld.sensor_width, ld.sensor_height = sw * (1 + OS), sh * (1 + OS)
            _render(os.path.join(pd, "plate_os.png"), a)
            sc.render.resolution_x, sc.render.resolution_y = rx, ry; ld.sensor_width, ld.sensor_height = sw, sh
            _plate_off(shot); sc.camera = lk
            _shadowpass(pd, ch, keep, fr)
        else:   # route B: plate sequence + shadow pass along the REAL camera path
            _bind(cam, lk, False, _sv); sc.camera = cam; os.makedirs(os.path.join(pd, "plateseq"), exist_ok=True)
            for f in fr:
                pth = os.path.join(pd, "plateseq", "%04d.png" % f)
                if not os.path.exists(pth): _render(pth, f); print("LOCKPLATE", f, flush=True)
            _plate_off(shot); sc.camera = cam
            _shadowpass(pd, ch, keep, fr)
        _bind(cam, lk, False, _sv)
        for o in ch: o.visible_camera, o.visible_shadow = vis[o.name]
        cl["lock"] = dict(dir=os.path.basename(pd), route=route, camera_frame=lockf, lens=round(ld.lens, 2), overscan=round(OS, 3) if route == "A" else None,
                          need_overscan=need_os, need_res=need_res, verdict=fit.get("verdict"), frames=[fr[0], fr[-1], LST])
        print("LOCK", shot, a, b, "route", route, "os", round(OS, 3), flush=True)
    json.dump(dict(size=[W, H], fps=FPS, keyframes=man, clips=clips), open(os.path.join(OUT, "kf.json"), "w"), indent=1)
    print("LOCK_OK", len(clips))
