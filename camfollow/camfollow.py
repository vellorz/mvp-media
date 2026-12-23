"""camfollow.py - the camera follows the action the way Rick does (track K, fix 7, mock run 2026-12-19).

Blender (bpy) module. Import it inside a build script:
    import sys; sys.path.insert(0, r"<repo>/camfollow"); import camfollow as cf
    cf.apply_plan(json.load(open("camplan.json")))         # every shot of the shot plan
or call follow()/crash() directly.

What it does (all keys land on the camera's delta_location / delta_rotation_euler / lens, so the shot's own
hand-keyed camera path is kept and composes underneath; nothing jumps when a window starts or ends):
  follow(cam, subject, f0, f1, cls)  : while the subject travels (walk, run, carry, thrown, fall, vehicle, creep ...),
      the camera trucks (or pans/tilts for 'aim' classes) with it by the class's track share, starting before the action (Rick lead), plus the
      class's eased push/pull. It eases in over RAMP frames and lands on the reached framing (holds that offset to the
      shot's end, never snaps back: guide 2271, camrick v9 jump).
  crash(cam, f, scale, frames)       : a snap crash zoom (lens x scale in `frames`, snap-start ease, G148), for
      phone/startle/reveal beats; Rick 15-34 crash-zoom events per minute (rickfollow.py on 7 cloud videos).

Class table = G162 per-class Rick recipes (new-analysis-14-gap-audit/camera/G162_ACTION_CAMERA.md) + the owner's
fix-7 rule "when the line describes a movement, the camera follows it". Lateral follows are pans/tilts (mode "aim"),
not trucks: Rick's lateral moves are mostly rotations (guide CAM2, INFERRED), and a truck through a deep set adds
parallax that Rick's frames don't have (and that hides the subject from rickfollow.py). mode="truck" stays available (so walk/carry/run also follow, where G162 said
'varies'). Track shares: Rick's follow-ratio median on follow events is 0.5 (7 videos, rickfollow.py) -> INFERRED per
class until track Q's per-action numbers (Q2) land; then edit CLASS only.
"""
import math, re
import bpy
from mathutils import Vector, Quaternion, Euler

GUARD = 0.72      # subject centre stays inside 72 % of the half-frame (rule: subject never leaves a follow shot)
GUARD_LEAD = 0.30 # ...and inside 30 % on the side it travels toward: lead room ahead of the subject (INFERRED framing)
LEAD = 26         # frames the follow starts before the action (Rick median pan start -26 f, track Q Q2, 35 videos)
PRE = 0.15        # share of the early travel the camera covers before the action starts (INFERRED)
LOOK = 4          # look-ahead frames once the action runs
RAMP = 6          # frames to ease the follow in (Rick enters moving; G148 snap-start allowed)
CLASS = {
    #           track share, push (+closer / -pull, fraction of subject distance), lag f, mode,   ease
    "walk":    dict(track=0.55, push=0.10, lag=5, mode="aim", ease="inout"),
    "run":     dict(track=0.70, push=0.15, lag=4, mode="aim", ease="inout"),
    "carry":   dict(track=0.55, push=-0.15, lag=5, mode="aim", ease="inout"),
    "creep":   dict(track=0.35, push=0.15, lag=6, mode="aim", ease="slow"),
    "vehicle": dict(track=0.75, push=0.10, lag=3, mode="aim", ease="inout"),
    "thrown":  dict(track=0.85, push=0.40, lag=3, mode="aim", ease="snap"),     # G162 airborne: 5/5 follow, zoom +14..+107 %
    "fall":    dict(track=0.80, push=-0.15, lag=3, mode="aim", ease="snap"),    # tilts with the fall to where it lands (guide 842)
    "slide":   dict(track=0.70, push=0.0, lag=4, mode="aim", ease="inout"),
    "reach":   dict(track=0.0, push=0.30, lag=0, mode="aim", ease="slow"),    # G162 default: push +25..34 % across the reach
    "point":   dict(track=0.40, push=0.0, lag=4, mode="aim", ease="inout"),     # truck toward the pointed-at thing
}


def _ease(u, kind):
    u = min(1.0, max(0.0, u))
    if kind == "snap":  return 1 - (1 - u) ** 3                       # snap-start, ease-out
    if kind == "slow":  return u * u                                    # slow build
    return u * u * (3 - 2 * u)                                        # ease in-out


def _curve(idb, path, idx):
    ad = idb.animation_data
    if not ad or not ad.action:
        return None
    if hasattr(ad.action, "fcurves"):
        return ad.action.fcurves.find(path, index=idx)
    for layer in ad.action.layers:
        for strip in layer.strips:
            bag = strip.channelbag(ad.action_slot) if ad.action_slot else None
            if bag:
                curve = bag.fcurves.find(path, index=idx)
                if curve:
                    return curve
    return None


def _fc(idb, path, idx, frame):
    fc = _curve(idb, path, idx)
    if fc is None:
        idb.keyframe_insert(data_path=path, index=-1 if path in ("lens", "shift_x", "shift_y") else idx, frame=frame)
        fc = _curve(idb, path, idx)
    return fc


def _val(idb, path, idx, f):
    fc = _curve(idb, path, max(idx, 0))
    return fc.evaluate(f) if fc else (getattr(idb, path)[idx] if idx >= 0 else getattr(idb, path))


def _key(idb, path, idx, f, v):
    fc = _fc(idb, path, max(idx, 0), f)
    kp = fc.keyframe_points.insert(f, v, options={"FAST"}); kp.interpolation = "LINEAR"
    fc.extrapolation = "CONSTANT"


def _centre(o):
    """World centre of the subject (bbox centre of the object and its mesh children, evaluated)."""
    dg = bpy.context.evaluated_depsgraph_get()
    pts = []
    for ob in [o] + list(o.children_recursive):
        if ob.type == "MESH" and not ob.hide_render:
            ob = ob.evaluated_get(dg)
            pts += [ob.matrix_world @ Vector(c) for c in ob.bound_box]
    if not pts: return o.matrix_world.translation.copy()
    lo = Vector([min(p[i] for p in pts) for i in range(3)]); hi = Vector([max(p[i] for p in pts) for i in range(3)])
    return (lo + hi) / 2


def follow(cam, subject, f0, f1, cls="walk", shot_end=None, track=None, push=None, lag=None, mode=None, lead=None, shot_start=None, target=None):
    """Key the camera to follow `subject` (object or name) from f0 to f1; hold the reached framing to shot_end.
    Rick's camera is already moving when the action starts (track Q, Q2 on 35 videos: median pan start -26 f before
    the action): the follow starts `lead` frames early (capped at 40 % of the window and at the shot start) with a
    small pre-roll toward where the action is heading, so the subject moves INTO a frame that is already travelling."""
    sc = bpy.context.scene
    cam = bpy.data.objects[cam] if isinstance(cam, str) else cam
    subject = bpy.data.objects[subject] if isinstance(subject, str) else subject
    p = dict(CLASS[cls]); p.update({k: v for k, v in dict(track=track, push=push, lag=lag, mode=mode).items() if v is not None})
    shot_end = shot_end or f1
    L = int(min(LEAD if lead is None else lead, 0.4 * (f1 - f0)))
    fa = max(shot_start if shot_start is not None else f0 - L, f0 - L)
    keep = sc.frame_current
    B, S = {}, {}
    TAN, centre, local, rotation = {}, {}, {}, {}
    for f in range(fa, shot_end + 1):
        sc.frame_set(f); B[f] = cam.matrix_world.copy(); S[f] = _head_point(subject)[0] if target == "face" else _centre(subject)   # push on a person lands on the FACE (owner Dec 21: never the belly)
        vf = cam.data.view_frame(scene=sc)
        bounds = [[v[k] / abs(v.z) for v in vf] for k in (0, 1)]
        TAN[f] = [(max(b)-min(b))/2 for b in bounds]
        centre[f] = [(max(b)+min(b))/2 for b in bounds]
        local[f] = cam.matrix_basis.to_3x3() @ B[f].to_3x3().inverted()
        rotation[f] = cam.matrix_basis.to_quaternion()
        B[f].normalize()
    fs0 = f0; s0 = S[fs0]; dist0 = max(0.3, (s0 - B[fs0].translation).length)
    early = S[min(fs0 + max(L, 6), f1)] - s0             # where the action is heading
    lagged = Vector((0, 0, 0)); aim = [0.0, 0.0]; dloc = {}; drot = {}
    f0 = fa
    for f in range(f0, shot_end + 1):
        ff = min(f, f1)
        w = _ease((f - f0) / max(1, RAMP), "inout")
        # pre-roll: from fa the camera already eases PRE of the early travel toward the action (Rick: moving before
        # the action starts), held after the action starts (it becomes lead room); then follow with a short look-ahead
        pre = early * PRE * _ease((f - fa) / max(1, fs0 - fa), "inout")
        d = pre + ((S[min(f + LOOK, f1)] - s0) if f >= fs0 else Vector((0, 0, 0)))
        a = 1.0 if p["lag"] <= 0 else 1 - math.exp(-1.0 / p["lag"])
        lagged = lagged + (d - lagged) * a if f <= f1 else lagged
        R = B[f].to_3x3(); right = R.col[0].normalized(); up = R.col[1].normalized(); fwd = -R.col[2].normalized()
        u = _ease((ff - fs0) / max(1, f1 - fs0), p["ease"])   # the push runs with the action itself
        off = fwd * (p["push"] * dist0 * u)
        if p["mode"] == "truck":
            off += (right * lagged.dot(right) + up * lagged.dot(up)) * p["track"] * w
        else:   # aim: pan and tilt in camera axes toward the subject's lagged position, with the framing guard
            Bi = B[f].inverted(); c = Bi @ (s0 + lagged); c0 = Bi @ s0; ca = R.transposed() @ (S[ff] - (B[f].translation + off))
            ah = lambda q: math.atan2(q.x, -q.z); av = lambda q: math.atan2(q.y, -q.z)
            P = [(ah(c) - ah(c0)) * p["track"] * w, (av(c) - av(c0)) * p["track"] * w]
            ex = []
            ce = Bi @ (s0 + early); tdir = (ah(ce) - ah(c0), av(ce) - av(c0))      # which way the action travels on screen
            for k, ang in ((0, ah(ca)), (1, av(ca))):
                after = ang - P[k]
                centre_angle = math.atan(centre[f][k])
                ahead = (after - centre_angle) * tdir[k] > 0 and abs(tdir[k]) > 1e-3                # subject sits on the side it travels to
                span = (GUARD_LEAD if ahead else GUARD) * TAN[f][k]
                lo, hi = (math.atan(centre[f][k] + delta) for delta in (-span, span))
                ex.append(after - min(hi, max(lo, after)))
            drot[f] = [P[0], P[1], ex[0], ex[1]]
        dloc[f] = off
    # framing guard: the subject must stay inside the safe band (|x|,|y| <= GUARD of the half-frame); add the missing
    # truck, smoothed over 9 f so the guard never pops, and hold it after f1 like the follow itself
    extra = {}
    for f in dloc:
        ff = min(f, f1); R = B[f].to_3x3(); right = R.col[0].normalized(); up = R.col[1].normalized()
        if p["mode"] == "aim": extra[f] = Vector((0, 0, 0)); continue
        c = R.transposed() @ (S[ff] - (B[f].translation + dloc[f]))
        depth = max(0.1, -c.z); e = Vector((0, 0, 0))
        for k, axis in ((0, right), (1, up)):
            lim = GUARD * TAN[f][k] * depth
            c[k] -= centre[f][k] * depth
            if abs(c[k]) > lim: e += axis * (abs(c[k]) - lim) * (1 if c[k] > 0 else -1)
        extra[f] = e
    fs = sorted(extra); held = Vector((0, 0, 0))
    for f in fs:                       # never give framing back inside the window (monotone hold), then smooth
        if f > f1: extra[f] = held.copy(); continue
        held = Vector([extra[f][i] if abs(extra[f][i]) > abs(held[i]) else held[i] for i in range(3)]); extra[f] = held.copy()
    for f in fs:
        win = [extra[g] for g in range(f - 4, f + 5) if g in extra]
        dloc[f] = dloc[f] + sum(win, Vector((0, 0, 0))) / len(win)
    if drot:   # hold the guard's extra aim (never give framing back inside the window), smooth over 9 f, add
        fs = sorted(drot); held = [0.0, 0.0]; E = {}
        for f in fs:
            if f <= f1: held = [drot[f][2 + k] if abs(drot[f][2 + k]) > abs(held[k]) else held[k] for k in (0, 1)]
            E[f] = list(held)
        for f in fs:
            win = [E[g] for g in range(f - 4, f + 5) if g in E]
            eh = sum(x[0] for x in win) / len(win); ev = sum(x[1] for x in win) / len(win)
            drot[f] = (-(drot[f][0] + eh), drot[f][1] + ev)      # camera-space pan and tilt
    # final smoothing (9-f box, ends held): the follow, the look-ahead clamp and the guard all add corners; Rick's
    # follows are eased, and camfollow_check fails any frame-to-frame jump in screen velocity
    def _smooth(seq, n=4):
        fs_ = sorted(seq); out = {}
        for f in fs_:
            win = [seq[g] for g in range(f - n, f + n + 1) if g in seq] or [seq[f]]
            out[f] = tuple(sum(x[i] for x in win) / len(win) for i in range(len(seq[f])))
        return out
    if drot: drot = _smooth({f: tuple(v) for f, v in drot.items()})
    if dloc: dloc = {f: Vector(v) for f, v in _smooth({f: tuple(v) for f, v in dloc.items()}).items()}
    # snapshot the existing deltas first (earlier windows), then write base + this window's offset
    L0 = {f: [_val(cam, "delta_location", i, f) for i in range(3)] for f in dloc}
    for f, off in dloc.items():
        # Delta translation is in parent space, including matrix_parent_inverse.
        offset = local[f] @ off
        for i in range(3):
            _key(cam, "delta_location", i, f, L0[f][i] + offset[i])
    _rotate(cam, drot, rotation)
    sc.frame_set(keep)
    return {"cam": cam.name, "subject": subject.name, "f0": f0, "f1": f1, "cls": cls, **p}


def _rotate(cam, angles, basis=None):
    # Blender premultiplies delta rotation. Convert camera axes to parent space.
    quat = cam.rotation_mode == "QUATERNION"
    path = "delta_rotation_quaternion" if quat else "delta_rotation_euler"
    scene = bpy.context.scene
    keep = scene.frame_current
    values = {}
    for f, (pan, tilt) in angles.items():
        scene.frame_set(f)
        q = basis[f] if basis else cam.matrix_basis.to_quaternion()
        old = getattr(cam, path).copy()
        delta = Quaternion(q @ Vector((0, 1, 0)), pan) @ Quaternion(q @ Vector((1, 0, 0)), tilt)
        result = delta @ (old if quat else old.to_quaternion())
        if quat:
            if result.dot(old) < 0:
                result.negate()
            values[f] = result
        else:
            values[f] = result.to_euler(old.order, old)
    for f, value in values.items():
        for i, v in enumerate(value):
            _key(cam, path, i, f, v)
    scene.frame_set(keep)


CLOSE_FILL = 0.75   # Rick close-up after a crash: head + shoulders fill ~3/4 of the frame height (INFERRED from G162 CU stills)
HEAD_SHARE = 0.40   # head + shoulders = top 40 % of a bean character's card height
HEAD_Y = 0.58       # head centre lands a little above the frame centre (eyes on the upper third line)


def _head_point(subject):
    """World point of the subject's face: its head/face cards if named so, else the top 20 % of its card box."""
    dg = bpy.context.evaluated_depsgraph_get(); pts = []; head = []
    for ob in [subject] + list(subject.children_recursive) + [o for o in bpy.context.scene.objects if o.name.startswith(subject.name + "_") and o.parent is None]:
        if ob.type == "MESH" and not ob.hide_render and not ob.name.endswith("_SHW"):
            w = [ob.evaluated_get(dg).matrix_world @ Vector(c) for c in ob.bound_box]; pts += w
            if re.search(r"_head|_d_|_face", ob.name): head += w
    src = head or pts
    if not src: return subject.matrix_world.translation.copy(), None
    lo = min(p.z for p in pts); hi = max(p.z for p in pts)
    if not head: src = [p for p in pts if p.z >= hi - 0.2 * (hi - lo)] or pts
    c = sum(src, Vector((0, 0, 0))) / len(src)
    return c, (lo, hi, sum(pts, Vector((0, 0, 0))) / len(pts))


PROP_FILL = 0.45    # Rick prop/hand insert after a zoom-in: the object spans ~0.45 of frame height (by eye, 21 prop zooms in
                    # Rick #22 + #35, rickzoom.py sheets; INFERRED until P-Z1's 35-video count)


def crash(cam, f, scale=2.0, frames=10, until=None, subject=None, close=True, target="face"):
    """Snap crash zoom: lens x `scale` from frame f over `frames` (snap-start ease), then the shot carries on from the
    closer framing (Rick: 'the chain continues from the closer framing', guide v2.252): every later lens key up to
    `until` (the end of this shot's no-cut run) is scaled too, so nothing snaps back.
    With `subject` (track B, Dec 21: a centre crash landed on the shop man's apron): the camera also pans/tilts with the
    same ease so the subject's face lands at frame centre (HEAD_Y), and with close=True the scale is sized from the
    subject's on-screen height so head + shoulders fill CLOSE_FILL of the frame (clamped 1.4..4)."""
    cam = bpy.data.objects[cam] if isinstance(cam, str) else cam
    sc = bpy.context.scene; cd = cam.data; until = until or f + frames
    aim = None
    if subject is not None:
        subject = bpy.data.objects[subject] if isinstance(subject, str) else subject
        keep = sc.frame_current; sc.frame_set(f + frames)
        hp, box = _head_point(subject)
        if target in ("prop", "hand"):              # aim at the object itself, size it to a Rick insert
            hp = _centre(subject)
        Mi = cam.matrix_world.inverted(); c = Mi @ hp
        if c.z < 0:
            vf = cd.view_frame(scene=sc); z = abs(vf[0].z)                 # view_frame includes lens shift
            cx = sum(v.x for v in vf) / 4 / z; cy = sum(v.y for v in vf) / 4 / z
            ty = (max(v.y for v in vf) - min(v.y for v in vf)) / 2 / z
            pan = -(math.atan2(c.x, -c.z) - math.atan(cx))
            tilt = math.atan2(c.y, -c.z) - math.atan(cy + ((HEAD_Y if target == "face" else 0.5) - 0.5) * 2 * ty)
            aim = (pan, tilt)
            if close and target in ("prop", "hand"):
                from bpy_extras.object_utils import world_to_camera_view as _w2c
                dg = bpy.context.evaluated_depsgraph_get(); pts = []
                for m in [subject] + list(subject.children_recursive):
                    if m.type == "MESH": pts += [m.evaluated_get(dg).matrix_world @ Vector(q) for q in m.bound_box]
                if pts:
                    ys = [_w2c(sc, cam, q).y for q in pts]; h = max(ys) - min(ys)
                    if h > 1e-3: scale = max(1.4, min(4.0, PROP_FILL / h))
            elif close and box:
                from bpy_extras.object_utils import world_to_camera_view as _w2c
                y0 = _w2c(sc, cam, Vector((box[2].x, box[2].y, box[0]))).y; y1 = _w2c(sc, cam, Vector((box[2].x, box[2].y, box[1]))).y
                h = abs(y1 - y0)
                if h > 1e-3: scale = max(1.4, min(4.0, CLOSE_FILL / (HEAD_SHARE * h)))
        sc.frame_set(keep)
    fc = _curve(cd, "lens", 0)
    old = {g: (fc.evaluate(g) if fc else cd.lens) for g in range(f, until + 1)}
    _key(cd, "lens", -1, f, old[f])
    for g in range(f + 1, until + 1):
        _key(cd, "lens", -1, g, old[g] * (1 + (scale - 1) * _ease(min(1.0, (g - f) / frames), "snap")))
    if aim:
        _rotate(cam, {g: (aim[0] * _ease(min(1.0, (g - f) / frames), "snap"), aim[1] * _ease(min(1.0, (g - f) / frames), "snap"))
                      for g in range(f, until + 1)})
    return {"cam": cam.name, "f": f, "scale": round(scale, 2), "frames": frames, "target": target if aim else None, "aim_deg": [round(math.degrees(a), 1) for a in aim] if aim else None}


def whip(cam_out, f_cut, cam_in, direction=1, frames=5, deg=35.0):
    """DO NOT USE for Rick-style videos (Dec 23): 7 of his videos searched frame by frame hold no blurred sideways swing; his fastest
    sideways moves are about 7 % of the width a frame and sharp. Join with a blend (xfade.py) or a travel. Kept to rebuild old scenes.
    Whip join (track Q: Rick 5.6-15 whips/min between scenes, 7 videos): the outgoing camera pans away accelerating
    over its last `frames` frames, the incoming one arrives decelerating from the same direction over its first
    `frames` frames, deg degrees each side at the cut. Composes with existing delta rotation."""
    co = bpy.data.objects[cam_out] if isinstance(cam_out, str) else cam_out
    ci = bpy.data.objects[cam_in] if isinstance(cam_in, str) else cam_in
    path = lambda c: "delta_rotation_quaternion" if c.rotation_mode == "QUATERNION" else "delta_rotation_euler"
    # snapshot the pre-whip delta rotation of every frame the whip touches (+1 after each phase): _rotate composes on the
    # evaluated value, so without this the out-phase's last key leaks into the in-phase (same journey camera) and the
    # camera ends the whip still turned (K bench Dec 21: -17.9 deg left over)
    snap = {}
    for c, rng_ in ((co, range(f_cut - frames, f_cut + 1)), (ci, range(f_cut, f_cut + frames + 2))):
        n_ = 4 if c.rotation_mode == "QUATERNION" else 3
        for f in rng_: snap[(c.name, f)] = [_val(c, path(c), i, f) for i in range(n_)]
    def _restore(c, frs):
        for f in frs:
            for i, v in enumerate(snap[(c.name, f)]): _key(c, path(c), i, f, v)
    for cam, sign, rng_ in ((co, 1, range(f_cut - frames, f_cut)), (ci, -1, range(f_cut, f_cut + frames + 1))):
        if sign < 0: _restore(ci, range(f_cut, f_cut + frames + 2))      # in-phase starts from the pre-whip pose
        angles = {}
        for f in rng_:
            if sign > 0: u = ((f - (f_cut - frames)) / frames) ** 3                 # accelerate out
            else: u = (1 - (f - f_cut + 1) / (frames + 1)) ** 3                    # decelerate in: the join frame is
            # already on its way back (B Dec 21: a full-deg first frame read as a sharp, empty window flash at f583)
            angles[f] = (-direction * sign * math.radians(deg) * u, 0)
        _rotate(cam, angles)
    # directional blur through the turn. NOT Rick's style (see the note on top of this function). use_motion_blur is not
    # animatable, so blur is on for the scene and the SHUTTER is keyed: 0 (no blur) outside whips, 1.0 on whip frames.
    sc = bpy.context.scene; r = sc.render
    if not r.use_motion_blur:
        r.use_motion_blur = True; r.motion_blur_shutter = 0.0; sc.keyframe_insert("render.motion_blur_shutter", frame=sc.frame_start)
    for fr, v in ((f_cut - frames - 1, 0.0), (f_cut - frames, 1.0), (f_cut + frames, 1.0), (f_cut + frames + 1, 0.0)):
        r.motion_blur_shutter = v; sc.keyframe_insert("render.motion_blur_shutter", frame=fr)
    for fc in sc.animation_data.action.fcurves:
        if fc.data_path == "render.motion_blur_shutter":
            for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"
    return {"whip": [getattr(cam_out, "name", cam_out), getattr(cam_in, "name", cam_in)], "f": f_cut}


MIX = [("push", 4.0), ("pull", 1.5), ("pan", 2.0), ("tilt", 1.5)]   # Rick's move mix (guide v2.62, CAM2)


def chain(cam, f0, f1, skip=(), seed=0, move=18, hold=3, zoom_pf=1.25, pan_pf=0.010, snap_p=0.30, snap_pf=3.6, *, preserve_lens=None):
    """Rick's eased move chain for a shot: moves of `move` f (ease in-out) with `hold` f rests, type drawn from MIX.
    Rick: camera moving on 71-90 % of frames, shot mean speed 8.7-16.5 px/f@1080 (rickfollow.py, 7 videos);
    chained moves p50 17-20 f (CAM2). push/pull = lens zoom of zoom_pf %/f at peak; pan/tilt = pan_pf of the frame width
    per frame at peak. Frames inside `skip` windows (follow windows) keep their value: the follow is the move there.
    A share snap_p of pushes/pulls are snap moves (9-12 f, peak snap_pf %/f): rickfollow counts them as crash zooms.
    Lens stays inside 0.75..2.2 x the shot's base lens (pushes and pulls balance)."""
    import random
    rnd = random.Random(seed); sc = bpy.context.scene
    cam = bpy.data.objects[cam] if isinstance(cam, str) else cam
    sc.frame_set(f0); base_lens = cam.data.lens
    vf = cam.data.view_frame(scene=sc)
    hx, hy = [(max(v[k] for v in vf) - min(v[k] for v in vf)) / (2 * abs(vf[0].z)) for k in (0, 1)]
    busy = lambda f: any(a <= f <= b for a, b in skip)
    lens = base_lens; pan = 0.0; tilt = 0.0; keys = []; f = f0
    authored = _curve(cam.data, "lens", 0) is not None if preserve_lens is None else preserve_lens
    while f < f1:
        if busy(f): f += 1; keys.append((f, lens, pan, tilt)); continue
        kind = rnd.choices([m for m, _ in MIX], [w for _, w in MIX])[0]
        snap = kind in ("push", "pull") and rnd.random() < snap_p   # Rick's crash zooms: 15-34 events/min
        if kind == "push" and lens > 1.9 * base_lens: kind = "pull"
        if kind == "pull" and lens < 0.85 * base_lens: kind = "push"
        sgn = rnd.choice((-1, 1)); n = min((9 + rnd.randint(-1, 3)) if snap else (move + rnd.randint(-4, 6)), f1 - f)
        zpf = snap_pf if snap else zoom_pf
        for k in range(1, n + 1):
            if busy(f + k): break
            v = math.sin(math.pi * k / n) * math.pi / 2          # eased speed profile, mean 1, one bell per move
            if kind == "push": lens *= 1 + zpf / 100 * v
            elif kind == "pull": lens /= 1 + zpf / 100 * v
            elif kind == "pan": pan += sgn * 2 * math.atan(hx) * pan_pf * v
            else: tilt += sgn * 2 * math.atan(hy) * pan_pf * v * 0.7
            keys.append((f + k, lens, pan, tilt))
        f += n
        h = min(hold + rnd.randint(-2, 3), f1 - f)
        for k in range(1, h + 1): keys.append((f + k, lens, pan, tilt))
        f += h
    angles = {f0: (0, 0)}
    if not authored:
        _key(cam.data, "lens", -1, f0, base_lens)
    for f, l, p_, t_ in keys:
        if f > f1: continue
        if not authored:
            _key(cam.data, "lens", -1, f, l)
        angles[f] = (p_, t_)
    _rotate(cam, angles)
    return {"cam": cam.name, "chain": [f0, f1], "keys": len(keys)}


RIG_YAW_TOL = 8.0   # deg. The 2D rig (body/face cards, noodle arms, hand cards, wleg curves) only lines up from the shot
                    # camera's own yaw (pop thread, rick-pop after.py @796a2d2): pans beyond this go into lens shift.


def yaw_cap(cam, f0, f1, tol=RIG_YAW_TOL, skip=()):
    """Keep the camera's world yaw within `tol` deg of its keyed (pre-camfollow) yaw; the excess pan becomes lens
    shift_x, so the frame still travels with the subject on screen (no parallax either way) while the 2D cards stay
    facing the lens. Run last (after chain, follows, crashes: shift is computed from the final lens). Whip frames
    (`skip`) keep their rotation (5-f motion-blurred whips). Returns the largest excess moved into shift (deg)."""
    sc = bpy.context.scene; cam = bpy.data.objects[cam] if isinstance(cam, str) else cam
    quat = cam.rotation_mode == "QUATERNION"; path = "delta_rotation_quaternion" if quat else "delta_rotation_euler"
    keep = sc.frame_current; lim = math.radians(tol); plan_ = {}; worst = 0.0
    for f in range(f0, f1 + 1):
        if f in skip: continue
        sc.frame_set(f); mw = cam.matrix_world.copy()
        d = getattr(cam, path).copy(); setattr(cam, path, Quaternion() if quat else Euler((0, 0, 0), d.order))
        bpy.context.view_layer.update(); mb = cam.matrix_world.copy(); setattr(cam, path, d); bpy.context.view_layer.update()
        fa = -mw.to_3x3().col[2]; fb = -mb.to_3x3().col[2]
        e = math.atan2(fa.y, fa.x) - math.atan2(fb.y, fb.x); e = (e + math.pi) % (2 * math.pi) - math.pi   # + = turned left
        corr = e - lim * math.tanh(e / lim)          # soft cap (tanh): no corner in the yaw, so no screen-velocity pop
        if abs(corr) < 1e-5: continue
        worst = max(worst, abs(corr))
        vf = cam.data.view_frame(scene=sc)
        TL = max((max(v[k] for v in vf) - min(v[k] for v in vf)) / (2 * abs(vf[0].z)) for k in (0, 1))
        plan_[f] = (corr, d, TL)
    S0 = {f: _val(cam.data, "shift_x", -1, f) for f in range(f0 - 1, f1 + 2)}   # snapshot first (keys below would leak forward)
    for f, (corr, d, TL) in plan_.items():
        q = Quaternion((0, 0, 1), -corr) @ (d if quat else d.to_quaternion())
        v = q if quat else q.to_euler(d.order, d)
        for i, x in enumerate(v): _key(cam, path, i, f, x)
        _key(cam.data, "shift_x", -1, f, S0[f] - math.tan(corr) / (2 * TL))
    # frames back inside the tolerance next to capped ones keep their current shift: key them so interpolation is right
    for f in range(f0, f1 + 1):
        if f not in plan_ and ((f - 1) in plan_ or (f + 1) in plan_): _key(cam.data, "shift_x", -1, f, S0[f])
    sc.frame_set(keep)
    return math.degrees(worst)


def apply_plan(plan):
    """plan = {"shots": [{"shot", "cam", "f0", "f1", "line", "follow": [{"subject","f0","f1","class", opt track/push/lag/mode/lead}],
                          "crash": [{"f","scale","frames"}], opt "chain": false,
                          opt "nochain": [[f0, f1], ...] (frames the shot's own keyed move owns, e.g. the poster pull),
                          opt "whip_in": {"dir": 1|-1, "frames": 5, "deg": 35} (whip join from the previous shot)}]}
    (the same file camplan_check.py and camfollow_check.py read). Order: the shot's eased move chain first (between
    follow windows), then the follows (their framing guard sees the chain), then the crash zooms."""
    if plan.get("beat_mode"):   # beats own framing and tracking; chain/follow offsets are held to the camera's last frame
        plan = dict(plan, shots=[dict(s, chain=False, follow=[], nochain=[]) for s in plan["shots"]])   # and drift it off
    names = plan.get("subjects", {})          # role -> Blender object name, filled in by the shot builder
    plan_beat_mode = bool(plan.get("beat_mode"))
    tol_in = plan.get("rig_yaw_tol_deg", plan.get("framing", {}).get("rig_yaw_tol_deg", RIG_YAW_TOL))
    plan = {"rig_yaw_tol_deg": tol_in, "shots": [dict(s, follow=[dict(fw, subject=names.get(fw["subject"], fw["subject"])) for fw in s.get("follow", [])])
                      for s in plan["shots"]]}
    # one camera per journey: beats joined by "move" share a camera, so every offset (follow, crash) is held to the
    # camera's LAST frame, not the beat's, or the next beat would snap back (camera continuity across move joins)
    for shot in plan["shots"]:
        previous = shot["f0"]
        shot["follow"].sort(key=lambda w: w["f0"])
        for window in shot["follow"]:
            window["f0"] = max(window["f0"], shot["f0"])
            window["f1"] = min(window["f1"], shot["f1"])
            if window["f0"] >= window["f1"]:
                raise ValueError("No usable follow interval in " + str(shot["shot"]))
            window["start"] = previous
            previous = window["f1"] + 1
    cam_end = {}
    for s in plan["shots"]: cam_end[s["cam"]] = max(cam_end.get(s["cam"], 0), s["f1"])
    # Snapshot before the first chain writes lens keys on a shared camera.
    keyed = {name: _curve(bpy.data.objects[name].data, "lens", 0) is not None for name in cam_end}
    done = []
    for i, s in enumerate(plan["shots"]):
        if s.get("chain", True):
            done.append(chain(s["cam"], s["f0"], s["f1"], seed=i, preserve_lens=keyed[s["cam"]],
                              skip=[(fw["f0"], fw["f1"]) for fw in s.get("follow", [])] + [tuple(w) for w in s.get("nochain", [])]))
    for i, s in enumerate(plan["shots"]):
        for fw in s.get("follow", []):
            done.append(follow(s["cam"], fw["subject"], fw["f0"], fw["f1"], fw.get("class", "walk"), shot_end=cam_end[s["cam"]],
                               shot_start=min(fw["start"], fw["f0"]), **{k: fw[k] for k in ("track", "push", "lag", "mode", "lead", "target") if k in fw}))
        if s.get("whip_in") and i > 0:
            pv = plan["shots"][i - 1]      # across journeys: two cameras; inside a journey: the same camera whips
            done.append(whip(pv["cam"], s["f0"], s["cam"], s["whip_in"].get("dir", 1), s["whip_in"].get("frames", 5), s["whip_in"].get("deg", 35.0)))
        seg_end = s["f1"]                       # hold to the end of this shot's no-cut run on the same camera
        for t in plan["shots"][i + 1:]:
            if t["cam"] != s["cam"] or t.get("join_in") != "move": break
            seg_end = t["f1"]
        for c in ([] if plan_beat_mode else s.get("crash", [])):   # beat mode: the beat snaps ARE the zooms (Q17)
            sub = c.get("subject")
            sub = names.get(sub, sub) if sub else None
            done.append(crash(s["cam"], c["f"], c.get("scale", 2.0), c.get("frames", 10), until=seg_end,
                              subject=sub if (sub and sub in bpy.data.objects) else None, close=c.get("close", True),
                              target=c.get("target", "face")))
    tol = plan.get("rig_yaw_tol_deg", RIG_YAW_TOL)
    if tol is not None:   # 2D rig: pans past tol go into lens shift (whip frames excepted)
        whipf = {}
        for i, s in enumerate(plan["shots"]):
            w = s.get("whip_in")
            if w and i > 0:
                n = w.get("frames", 5); pv = plan["shots"][i - 1]["cam"]
                whipf.setdefault(pv, set()).update(range(s["f0"] - n, s["f0"]))
                whipf.setdefault(s["cam"], set()).update(range(s["f0"], s["f0"] + n + 1))
        cam_start = {}
        for s in plan["shots"]: cam_start[s["cam"]] = min(cam_start.get(s["cam"], 10 ** 9), s["f0"])
        for c in cam_end:
            done.append({"cam": c, "yaw_cap_deg": round(yaw_cap(c, cam_start[c], cam_end[c], tol, whipf.get(c, set())), 1)})
    return done
