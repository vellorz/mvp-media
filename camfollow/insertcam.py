"""insertcam.py - prop close-ups laid over a BUILT shot's camera (track K, Dec 21; draft report Q5, Q9).

usage: python -I insertcam.py IN.blend inserts.json OUT.blend          (last camera step: after every other camera pass)

inserts.json: {"cam": "cam_S10", "rig": "S10_monk", "f0": 749, "f1": 888, "cuts": [888], "inserts": [
   {"f0", "f1",                 frames the close-up is on screen (it starts moving in 2 f earlier, lands in 6 f)
    "objects": [names],         framed together (children included; an object hidden at that frame is ignored; "S10_monk_d_*" = by prefix)
    "fill": .30,                bbox area share (Q17: prop words 10/30/70 %) ... or "width": .85 / "height": .42 = bbox side share
    "lens": 50, "down": 16,     mm, camera pitch down in degrees
    "dist": 1.5,                optional: stay this far from the prop (a hand works in front of it) and solve the lens instead
    "zoom": .10}]}              drift over the hold, share (+ in), centred on the middle (beatpush.py)
The cards turn with the camera's bearing and the hands were placed for the shot camera's bearing, so the close-up camera
only slides along the line rig -> shot camera (plan view) and pans/tilts to the prop: card yaw and contacts stay put.
The shot's own camera (delta transforms included) is baked per frame and kept outside the inserts.
"""
import json, math, os, sys
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c

IN_LEAD, IN_F = 2, 6


def corners(names, f):
    sc = bpy.context.scene; sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); P = []
    names = [o.name for n in names for o in ([bpy.data.objects[n]] if not n.endswith("*") else [x for x in bpy.data.objects if x.name.startswith(n[:-1]) and x.type == "MESH" and not x.name.endswith("_SHW")])]
    for n in names:
        o = bpy.data.objects[n]
        for m in [o] + list(o.children_recursive):
            if m.hide_render: continue
            if m.type in ("MESH", "CURVE"): P += [m.evaluated_get(dg).matrix_world @ Vector(c) for c in m.bound_box]
            elif m is o and not o.children: P.append(m.matrix_world.translation.copy())
    if not P: raise SystemExit("INSERTCAM: nothing visible of %s at f%d" % (names, f))
    return P


def solve(cam, P, root, base, ins):
    """Camera on the rig -> base camera line; distance solved for the wanted size, aim centred on the projected box."""
    sc = bpy.context.scene; C = sum(P, Vector()) / len(P); u = Vector((base.x - root.x, base.y - root.y, 0)).normalized()
    cam.data.lens = ins.get("lens", 50); dn = math.radians(ins.get("down", 16)); aim = C.copy()
    s0 = (Vector((C.x - root.x, C.y - root.y, 0))).dot(u); s = s0 + ins.get("dist", 0.8); q = None
    for _ in range(40):
        p = Vector((root.x, root.y, 0)) + u * s; d = math.hypot(C.x - p.x, C.y - p.y); p.z = C.z + d * math.tan(dn)
        cam.location = p; q = (aim - p).to_track_quat("-Z", "Y"); cam.rotation_euler = q.to_euler(); bpy.context.view_layer.update()
        v = [w2c(sc, cam, x) for x in P]; x0, x1, y0, y1 = min(a.x for a in v), max(a.x for a in v), min(a.y for a in v), max(a.y for a in v)
        got = (x1 - x0) / ins["width"] if "width" in ins else (y1 - y0) / ins["height"] if "height" in ins else math.sqrt(max(1e-6, (x1 - x0) * (y1 - y0)) / ins.get("fill", 0.30))
        M = cam.matrix_world; vf = cam.data.view_frame(scene=sc); W = max(a.x for a in vf) - min(a.x for a in vf); H = max(a.y for a in vf) - min(a.y for a in vf)
        k = (aim - p).length / -vf[0].z
        aim += M.to_3x3() @ Vector((((x0 + x1) / 2 - 0.5) * W * k, ((y0 + y1) / 2 - 0.5) * H * k, 0)) * 0.8
        if "dist" in ins: cam.data.lens /= max(0.7, min(1.4, got))
        else: s = max(s0 + 0.25, s0 + (s - s0) * max(0.7, min(1.4, got)))
    return p, q, cam.data.lens, [round(a, 2) for a in (x0, y0, x1, y1)]


def mix(a, b, t):
    return a[0].lerp(b[0], t), a[1].slerp(b[1], t), math.exp(math.log(a[2]) * (1 - t) + math.log(b[2]) * t)


def main():
    src, plan, out = sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3]
    bpy.ops.wm.open_mainfile(filepath=src); sc = bpy.context.scene; cam = bpy.data.objects[plan["cam"]]; f0, f1 = plan["f0"], plan["f1"]
    base = {}
    for f in range(f0, f1):
        sc.frame_set(f); M = cam.matrix_world; base[f] = (M.translation.copy(), M.to_quaternion(), cam.data.lens)
    other = sorted({int(round(k.co[0])) for idb in (cam, cam.data) if idb.animation_data and idb.animation_data.action
                    for fc in idb.animation_data.action.fcurves for k in fc.keyframe_points if not f0 <= k.co[0] < f1})
    keep = {}
    for f in (range(other[0], other[-1] + 1) if other else ()):     # this camera's frames in other shots stay as they are
        if f0 <= f < f1: continue
        sc.frame_set(f); M = cam.matrix_world; keep[f] = (M.translation.copy(), M.to_quaternion(), cam.data.lens)
    for idb in (cam, cam.data):
        if idb.animation_data and idb.animation_data.action:
            for fc in list(idb.animation_data.action.fcurves):
                if fc.data_path in ("location", "rotation_euler", "rotation_quaternion", "delta_location", "delta_rotation_euler", "delta_rotation_quaternion", "lens"):
                    idb.animation_data.action.fcurves.remove(fc)
    cam.delta_location = (0, 0, 0); cam.delta_rotation_euler = (0, 0, 0); cam.delta_rotation_quaternion = (1, 0, 0, 0); cam.rotation_mode = "XYZ"
    root = bpy.data.objects[plan["rig"]]; res = dict(base); report = []
    for ins in sorted(plan["inserts"], key=lambda i: i["f0"]):
        a, b = ins["f0"], ins["f1"]; land = a if a == f0 else a - IN_LEAD + IN_F; last = b - 1
        ends = []
        n = max(1, round((last - land) / 8)); at = [round(land + (last - land) * i / n) for i in range(n + 1)]   # re-aimed every ~8 f
        for f in at:
            P = corners(ins["objects"], f); rt = root.matrix_world.translation.copy(); p, q, l, bx = solve(cam, P, rt, base[a][0], ins)
            g = (1 + ins.get("zoom", 0.0)) ** ((f - land) / max(1, last - land) - 0.5); ends.append((p, q, l * g)); report.append({"f": f, "box": bx, "area": round((bx[2] - bx[0]) * (bx[3] - bx[1]), 2), "cam": [round(x, 2) for x in p], "lens": round(l * g, 1)})
        for i in range(n):
            for f in range(at[i], at[i + 1] + 1): res[f] = mix(ends[i], ends[i + 1], (f - at[i]) / max(1, at[i + 1] - at[i]))
        st = a if a == f0 else a - IN_LEAD; frm = res.get(st - 1, base[a])     # an insert on f0 opens the shot, no move in
        for f in range(st, land):
            t = (f - st + 1) / (land - st + 1); t = t * t * (3 - 2 * t); res[f] = mix(frm, res[land], t)
        if last + 1 < f1 and last + 1 not in plan.get("cuts", []) and not any(i["f0"] - IN_LEAD <= last + 15 and i["f0"] > a for i in plan["inserts"]):
            for f in range(last + 1, min(f1, last + 8)):          # ease back to the shot's own camera
                t = (f - last) / 8; t = t * t * (3 - 2 * t); res[f] = mix(ends[-1], base[f], t)
        else:
            for f in range(last + 1, min([f1] + [i["f0"] - IN_LEAD for i in plan["inserts"] if i["f0"] > a] + [c for c in plan.get("cuts", []) if c > last])): res[f] = ends[-1]
    pe = None
    for f, (p, q, l) in sorted({**keep, **res}.items()):
        e = q.to_euler("XYZ", pe) if pe else q.to_euler("XYZ"); pe = e
        cam.location, cam.rotation_euler, cam.data.lens = p, e, l
        cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_euler", frame=f); cam.data.keyframe_insert("lens", frame=f)
    for idb in (cam, cam.data):
        for fc in idb.animation_data.action.fcurves:
            for k in fc.keyframe_points: k.interpolation = "LINEAR"
    for r in report: print("INSERT", json.dumps(r))
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(out)); print("INSERTCAM_APPLIED", out, flush=True)


main()
