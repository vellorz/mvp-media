"""travel.py - turn a plain cut inside one set into a camera move (track K, Dec 22; Q142 "too many plain cuts").

Rick rarely cuts inside a place: the camera flies there in about 10-40 frames (median 21, 7 videos) while everyone keeps moving.
travel() rewrites the camera's own keys around the first frame f of the new view: from f - n/2 to f + n/2 it leaves the old view
and settles in the new one, both of which keep their own drift. With `about` (an object, normally the person both views show) the
camera swings around that person at an even distance instead of cutting the corner through them.
Use it LAST, on the finished journey (after place_beats / apply_plan / the builder's own cameras), then save. Not for joins where
the set or cast is swapped on the join frame: those take a quick blend (xfade.py).

plan: "travels": [{"f": 153, "n": 18, "about": "S01_monk"}, ...]  "calms": [{"f0": 266, "f1": 338, "sigma": 4}, ...] (after the travels)
usage: python -I travel.py IN.blend camera_plan.json OUT.blend [--only 108,153]"""
import json, math, sys
import bpy
from mathutils import Matrix, Vector


def _sc(): return bpy.context.scene


def _cam_at(f):
    m = [m for m in _sc().timeline_markers if m.camera and m.frame <= f]
    return max(m, key=lambda m: m.frame).camera if m else _sc().camera


def _pose(cam, f):
    _sc().frame_set(f); m = cam.matrix_world
    return m.translation.copy(), m.to_quaternion(), cam.data.lens, cam.data.shift_x, cam.data.shift_y


def _put(cam, f, loc, q, lens, sx, sy):
    """Key the camera so its world pose at f is exactly this one, whatever delta transforms it carries."""
    sc = _sc(); sc.frame_set(f)
    base = Matrix.Translation(loc) @ q.to_matrix().to_4x4()
    if cam.parent: base = (cam.parent.matrix_world @ cam.matrix_parent_inverse).inverted() @ base
    dr = cam.delta_rotation_euler.to_matrix() if cam.rotation_mode != "QUATERNION" else cam.delta_rotation_quaternion.to_matrix()
    cam.location = base.translation - cam.delta_location; r = dr.inverted() @ base.to_3x3().normalized()
    if cam.rotation_mode == "QUATERNION": cam.rotation_quaternion = r.to_quaternion(); path = "rotation_quaternion"
    else: cam.rotation_euler = r.to_euler(cam.rotation_mode, cam.rotation_euler); path = "rotation_euler"
    cam.data.lens, cam.data.shift_x, cam.data.shift_y = lens, sx, sy
    for idb, p in ((cam, "location"), (cam, path), (cam.data, "lens"), (cam.data, "shift_x"), (cam.data, "shift_y")):
        idb.keyframe_insert(p, frame=f)
        for fc in idb.animation_data.action.fcurves:
            if fc.data_path == p:
                for k in fc.keyframe_points:
                    if round(k.co[0]) == f: k.interpolation = "LINEAR"


def _yaw(q):
    d = q @ Vector((0, 0, -1)); return math.atan2(-d.x, d.y)


def _yaw_props(cams_at):
    """Held props whose z rotation was baked frame by frame to the camera's bearing (the J1 spoon): they must turn with the new path."""
    near = lambda a, b: abs((a - b + math.pi) % (2 * math.pi) - math.pi) < 0.12; out = []
    for o in bpy.data.objects:
        act = o.animation_data and o.animation_data.action
        if o.type == "CAMERA" or not act or not any(c.type == "CHILD_OF" for c in o.constraints): continue
        fc = next((c for c in act.fcurves if c.data_path == "rotation_euler" and c.array_index == 2 and len(c.keyframe_points) > 60), None)
        if fc and all(near(fc.evaluate(t), y) for t, y in cams_at): out.append((o, fc))
    return out


def travel(f, n=18, about=None):
    """The new view starts on frame f. Returns the move's size (metres, degrees), or raises if both sides are not one camera's keys."""
    sc = _sc(); h = max(2, n // 2); out, inn = _cam_at(f - 1), _cam_at(f)
    fr = [t for t in range(f - h, f + h + 1) if sc.frame_start <= t <= sc.frame_end]
    A = {t: _pose(out, min(t, f - 1)) for t in fr}; B = {t: _pose(inn, max(t, f)) for t in fr}
    # past the join each view goes on drifting the way it was, so the move never starts or lands on a dead stop
    piv = {}
    if about:
        ob = bpy.data.objects[about]
        for t in fr: sc.frame_set(t); piv[t] = ob.matrix_world.translation.copy()
    res = {}
    for t in fr:
        u = (t - (f - h)) / (2 * h); s = u * u * u * (u * (6 * u - 15) + 10)
        a, b = A[t], B[t]; q = a[1].slerp(b[1], s); lens = math.exp(math.log(a[2]) * (1 - s) + math.log(b[2]) * s)
        if about:
            P = piv[t]; va, vb = a[0] - P, b[0] - P
            aa, ab = math.atan2(va.y, va.x), math.atan2(vb.y, vb.x); d = (ab - aa + math.pi) % (2 * math.pi) - math.pi
            r = math.hypot(va.x, va.y) * (1 - s) + math.hypot(vb.x, vb.y) * s; ang = aa + d * s
            loc = P + Vector((r * math.cos(ang), r * math.sin(ang), va.z * (1 - s) + vb.z * s))
        else: loc = a[0].lerp(b[0], s)
        res[t] = (loc, q, lens, a[3] * (1 - s) + b[3] * s, a[4] * (1 - s) + b[4] * s)
    cams = {out.name: out, inn.name: inn}
    for c in [o for o in bpy.data.objects if o.type == "CAMERA"]:      # per-shot copies of the same camera stay in step
        if all((_pose(c, t)[0] - res0[0]).length < 1e-3 for t, res0 in ((f - 1, A[f - 1]), (f, B[f]))): cams[c.name] = c
    props = _yaw_props([(f - 1, _yaw(A[f - 1][1])), (f, _yaw(B[f][1]))])
    for t in fr:
        for c in cams.values(): _put(c, t, *res[t])
        for o, fc in props:
            old = fc.evaluate(t); y = _yaw(res[t][1])
            fc.keyframe_points.insert(t, old + (y - old + math.pi) % (2 * math.pi) - math.pi, options={"REPLACE"}).interpolation = "LINEAR"
    a, b = A[fr[0]], B[fr[-1]]
    return {"f": f, "n": 2 * h, "metres": round((a[0] - b[0]).length, 2), "deg": round(math.degrees(a[1].rotation_difference(b[1]).angle)), "cams": sorted(cams), "held": [o.name for o, _ in props]}


def find_cut(f, reach=15):
    """The frame near f where the picture really jumps (builders move a join by a few frames); None = no cut there, nothing to do."""
    sc = _sc(); best = None; p = None
    for t in range(max(sc.frame_start, f - reach - 1), min(sc.frame_end, f + reach) + 1):
        q = _pose(_cam_at(t), t)
        if p:
            j = (q[0] - p[0]).length + q[1].rotation_difference(p[1]).angle
            if best is None or j > best[0]: best = (j, t)
        p = q
    return best[1] if best and best[0] > 0.45 else None


def calm(f0, f1, sigma=4.0):
    """Spread the camera's snaps inside f0..f1 over more frames (gaussian over the path), so a small punch-in stays but no longer
    counts as a fast zoom (over 2.5 % a frame). The window must not contain a cut; its first and last frames stay as they are."""
    fr = list(range(max(f0, _sc().frame_start), min(f1, _sc().frame_end) + 1)); cam = _cam_at(fr[0]); P = [_pose(cam, t) for t in fr]
    cams = [c for c in bpy.data.objects if c.type == "CAMERA" and all((_pose(c, fr[i])[0] - P[i][0]).length < 1e-3 for i in (0, len(fr) // 2, -1))]
    props = _yaw_props([(fr[0], _yaw(P[0][1])), (fr[-1], _yaw(P[-1][1]))]); e = max(3, int(1.5 * sigma)); out = []
    for i in range(len(fr)):
        w = [math.exp(-0.5 * ((i - j) / sigma) ** 2) for j in range(len(fr))]; n = sum(w)
        loc = sum((p[0] * a for p, a in zip(P, w)), Vector()) / n; lens = math.exp(sum(math.log(p[2]) * a for p, a in zip(P, w)) / n)
        q = P[i][1]; v = [0.0] * 4
        for p, a in zip(P, w):
            k = 1 if q.dot(p[1]) >= 0 else -1
            for d in range(4): v[d] += k * p[1][d] * a
        qs = type(q)(v).normalized(); u = min(1.0, min(i, len(fr) - 1 - i) / e); u = u * u * (3 - 2 * u)
        out.append((P[i][0].lerp(loc, u), q.slerp(qs, u), math.exp(math.log(P[i][2]) * (1 - u) + math.log(lens) * u)) + tuple(sum(p[d] * a for p, a in zip(P, w)) / n * u + P[i][d] * (1 - u) for d in (3, 4)))
    for t, r in zip(fr, out):
        for c in cams or [cam]: _put(c, t, *r)
        for o, fc in props: old = fc.evaluate(t); y = _yaw(r[1]); fc.keyframe_points.insert(t, old + (y - old + math.pi) % (2 * math.pi) - math.pi, options={"REPLACE"}).interpolation = "LINEAR"
    return {"calm": [fr[0], fr[-1]], "sigma": sigma}


def apply(plan, only=None):
    sc = _sc(); r = []
    for t in plan.get("travels", []):
        if (only and t["f"] not in only) or not (sc.frame_start < t["f"] <= sc.frame_end): continue
        f = find_cut(t["f"])
        if f is None: print("TRAVEL f%d: no cut within 15 frames, skipped" % t["f"]); continue
        r.append(travel(f, t.get("n", 18), t["about"] if t.get("about") and t["about"] in bpy.data.objects else None))
    for c in plan.get("calms", []):
        if (only and c["f0"] not in only) or c["f1"] <= sc.frame_start or c["f0"] >= sc.frame_end: continue
        r.append(calm(c["f0"], c["f1"], c.get("sigma", 4.0)))
    return r


if __name__ == "__main__":
    a = sys.argv[1:]; only = {int(x) for x in a[a.index("--only") + 1].split(",")} if "--only" in a else None
    bpy.ops.wm.open_mainfile(filepath=a[0]); r = apply(json.load(open(a[1])), only)
    for x in r: print("TRAVEL", json.dumps(x))
    bpy.ops.wm.save_as_mainfile(filepath=a[2]); print("TRAVELS", len(r)); sys.exit(0 if r else 2)
