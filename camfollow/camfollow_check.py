"""camfollow_check.py - per-frame check that the camera follows every planned movement (track K, fix 7).

usage (Blender or bpy):  blender -b SHOT.blend --python camfollow_check.py -- camplan.json [report.json]
                    or:  python -I camfollow_check.py SHOT.blend camplan.json [report.json]   (pip bpy)

For every follow window in camplan.json (see camfollow.apply_plan), measured on the scene camera every frame:
  follow_ratio  = 1 - (subject screen travel with the real camera) / (subject screen travel if the camera had frozen
                  at the window's first frame), measured along the frozen travel direction. 0 = camera ignored the
                  subject, 1 = locked follow. Same quantity as rickfollow.py's camera-along / subject travel on video.
  zoom          = change of the subject's on-screen height across the window (push/pull/crash).
  COUPLED       = follow_ratio >= 0.25 or |zoom| >= 10 %  (G162 'coupled', the same bar rickfollow.py uses on Rick).
  in_frame      = share of frames with the subject centre inside the 4-96 % safe box (must be >= 0.95).
  pops          = frames (outside crash windows) where the camera's screen-space velocity changes by > 2.5 % of
                  the frame width in one frame (a jump, not an eased move).
Planned crash zooms: the lens/scale must grow >= 40 % within the crash's frames.
A window FAILS if it is not COUPLED, leaves the frame, or pops. Exit 0 PASS, 1 FAIL.
Rick pass (rule 698): the per-window bar is rickfollow.py's, on which Rick's video-level follow share is 0.69-0.91
(7 videos); the plan cannot be run on Rick (no .blend), so the video-level camgate.py is what was proven on Rick.
"""
import json, sys
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
if argv and argv[0].endswith(".blend"):
    bpy.ops.wm.open_mainfile(filepath=argv[0]); argv = argv[1:]
plan = json.load(open(argv[0])); out_path = argv[1] if len(argv) > 1 else None
sc = bpy.context.scene; dg = bpy.context.evaluated_depsgraph_get()


def centre_and_h(o):
    pts = []
    for ob in [o] + list(o.children_recursive):
        if ob.type == "MESH" and not ob.hide_render: pts += [ob.matrix_world @ Vector(c) for c in ob.bound_box]
    if not pts:   # nothing visible yet (e.g. a prop that appears later): treat it as a point subject
        t = o.matrix_world.translation.copy(); return t, [t, t, t, t]
    lo = Vector([min(p[i] for p in pts) for i in range(3)]); hi = Vector([max(p[i] for p in pts) for i in range(3)])
    return (lo + hi) / 2, [Vector((lo.x, lo.y, lo.z)), Vector((hi.x, hi.y, hi.z)), Vector(((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, lo.z)), Vector(((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, hi.z))]


def proj(cam, p):
    v = world_to_camera_view(sc, cam, p); return Vector((v.x, v.y)), v.z


def frozen_cam(cam, f):
    sc.frame_set(f)
    fz = bpy.data.objects.get("_camfollow_frozen")
    if fz is None:
        fz = bpy.data.objects.new("_camfollow_frozen", cam.data.copy())
    fz.data.lens = cam.data.lens; fz.data.sensor_fit = cam.data.sensor_fit; fz.data.sensor_width = cam.data.sensor_width
    fz.data.shift_x = cam.data.shift_x; fz.data.shift_y = cam.data.shift_y
    fz.matrix_world = cam.matrix_world.copy(); return fz


names = plan.get("subjects", {})
for s in plan["shots"]:
    for fw in s.get("follow", []): fw["subject"] = names.get(fw["subject"], fw["subject"])
rep = {"windows": [], "crashes": []}; ok_all = True
for s in plan["shots"]:
    cam = bpy.data.objects[s["cam"]]
    for fw in s.get("follow", []):
        sub = bpy.data.objects[fw["subject"]]; f0, f1 = fw["f0"], fw["f1"]
        fz = frozen_cam(cam, f0)
        A, F, H = [], [], []
        for f in range(f0, f1 + 1):
            sc.frame_set(f)
            c, ends = centre_and_h(sub)
            a, _ = proj(cam, c); z, _ = proj(fz, c)
            A.append(a); F.append(z)
            H.append((proj(cam, ends[3])[0] - proj(cam, ends[2])[0]).length)
        ft = F[-1] - F[0]; L = ft.length
        if L < 1e-4:
            ratio = 0.0
        else:
            u = ft / L; at = (A[-1] - A[0]).dot(u); ratio = 1 - at / L
        zoom = (H[-1] / H[0] - 1) * 100 if H[0] > 1e-6 else 0.0
        inside = sum(1 for a in A if 0.04 <= a.x <= 0.96 and 0.04 <= a.y <= 0.96) / len(A)
        # pops: camera screen velocity = (frozen-relative shift) of the subject's start point
        sc.frame_set(f0); p0 = centre_and_h(sub)[0]
        sp = []
        for f in range(f0, f1 + 1):
            sc.frame_set(f); sp.append(proj(cam, p0)[0])
        v = [sp[i + 1] - sp[i] for i in range(len(sp) - 1)]
        crash_frames = {c["f"] + k for c in s.get("crash", []) for k in range(-1, c.get("frames", 10) + 2)}
        pops = [f0 + i + 1 for i in range(len(v) - 1) if (v[i + 1] - v[i]).length > 0.025 and (f0 + i + 1) not in crash_frames]
        coupled = ratio >= 0.25 or abs(zoom) >= 10
        ok = coupled and inside >= 0.95 and not pops
        ok_all &= ok
        rep["windows"].append({"shot": s["shot"], "subject": sub.name, "f0": f0, "f1": f1, "class": fw.get("class"),
                               "subject_travel_frozen": round(L, 3), "follow_ratio": round(ratio, 2), "zoom_pct": round(zoom, 1),
                               "in_frame": round(inside, 3), "pops": pops[:10], "PASS": ok})
    for c in s.get("crash", []):
        sc.frame_set(c["f"]); l0 = cam.data.lens; sc.frame_set(c["f"] + c.get("frames", 10)); l1 = cam.data.lens
        ok = l1 / l0 >= 1.4 or l0 / l1 >= 1.4; ok_all &= ok
        rep["crashes"].append({"shot": s["shot"], "f": c["f"], "lens_ratio": round(l1 / l0, 2), "PASS": ok})
# continuity across "move" joins (one camera per journey, no cut): the camera's per-frame change at the join must look
# like its neighbours (no snap back of a follow/crash offset). Fails if the join step is > 3x the median of the 6
# surrounding steps and > 0.5 % of the frame in screen terms (lens ratio or view-direction angle).
import math
rep["joins"] = []
for i, s in enumerate(plan["shots"]):
    if s.get("join_in") != "move" or i == 0: continue
    cam = bpy.data.objects[s["cam"]]; f = s["f0"]; st = {}
    for g in range(f - 4, f + 4):
        sc.frame_set(g); m = cam.matrix_world.copy(); st[g] = (m.translation.copy(), m.to_3x3().col[2].normalized(), cam.data.lens)
    def step(g):
        a, b = st[g - 1], st[g]
        ang = math.acos(max(-1.0, min(1.0, a[1].dot(b[1])))); zl = abs(b[2] / a[2] - 1)
        return ang / math.radians(40) + zl + (b[0] - a[0]).length / 20
    steps = {g: step(g) for g in range(f - 3, f + 4)}
    around = sorted(v for g, v in steps.items() if g != f); med = around[len(around) // 2]
    ok = not (steps[f] > 3 * max(med, 1e-6) and steps[f] > 0.005); ok_all &= ok
    rep["joins"].append({"shot": s["shot"], "cam": s["cam"], "f": f, "step": round(steps[f], 4), "median_around": round(med, 4), "PASS": ok})
for j in rep["joins"]:
    print(f"  {j['shot']:6s} move join f{j['f']} on {j['cam']}: step {j['step']} vs median {j['median_around']}  {'PASS' if j['PASS'] else 'FAIL (camera jumps at a no-cut join)'}")
bpy.data.objects.remove(bpy.data.objects["_camfollow_frozen"]) if "_camfollow_frozen" in bpy.data.objects else None
for w in rep["windows"]:
    print(f"  {w['shot']:6s} {w['subject']:22s} f{w['f0']}-{w['f1']} {str(w['class']):8s} follow {w['follow_ratio']:5.2f} zoom {w['zoom_pct']:6.1f}% in-frame {w['in_frame']:.2f} pops {len(w['pops'])}  {'PASS' if w['PASS'] else 'FAIL'}")
for c in rep["crashes"]:
    print(f"  {c['shot']:6s} crash f{c['f']} lens x{c['lens_ratio']}  {'PASS' if c['PASS'] else 'FAIL'}")
rep["PASS"] = bool(ok_all)
print("camfollow_check:", "PASS" if ok_all else "FAIL")
if out_path: json.dump(rep, open(out_path, "w"), indent=1)
sys.exit(0 if ok_all else 1)
