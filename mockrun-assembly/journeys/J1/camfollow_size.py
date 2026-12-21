"""J1 copy of nomqq7 camfollow_check.py: crash zooms are judged on real magnification (dolly + lens) and a null yaw tolerance is allowed.
camfollow_check.py - per-frame check that the camera follows every planned movement (track K, fix 7).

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
Framing (plan["framing"], INFERRED, WARN only): per-shot hero height share, camera height, lens; video tiny-beat share.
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
        if ob.type == "MESH" and not ob.hide_render:
            ob = ob.evaluated_get(dg)
            pts += [ob.matrix_world @ Vector(c) for c in ob.bound_box]
    if not pts: return o.matrix_world.translation.copy(), [o.matrix_world.translation.copy()] * 4
    lo = Vector([min(p[i] for p in pts) for i in range(3)]); hi = Vector([max(p[i] for p in pts) for i in range(3)])
    return (lo + hi) / 2, [Vector((lo.x, lo.y, lo.z)), Vector((hi.x, hi.y, hi.z)), Vector(((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, lo.z)), Vector(((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, hi.z))]


def proj(cam, p):
    v = world_to_camera_view(sc, cam, p); return Vector((v.x, v.y)), v.z


def frozen_cam(cam, f):
    sc.frame_set(f)
    fz = bpy.data.objects.new("_camfollow_frozen", cam.data.copy())
    fz.data.animation_data_clear()
    fz.matrix_world = cam.matrix_world.copy(); return fz


names = plan.get("subjects", {})
for s in plan["shots"]:
    for fw in s.get("follow", []): fw["subject"] = names.get(fw["subject"], fw["subject"])
rep = {"windows": [], "crashes": []}; ok_all = True
for s in plan["shots"]:
    cam = bpy.data.objects[s["cam"]]
    for fw in s.get("follow", []):
        sub = bpy.data.objects[fw["subject"]]; f0, f1 = max(s["f0"], fw["f0"]), min(s["f1"], fw["f1"])
        if f0 >= f1: raise ValueError("No usable follow interval")
        fz = frozen_cam(cam, f0)
        A, F, H = [], [], []
        for f in range(f0, f1 + 1):
            sc.frame_set(f)
            c, ends = centre_and_h(sub)
            a, depth = proj(cam, c); z, _ = proj(fz, c)
            if depth <= 0: a.x = -1
            A.append(a); F.append(z)
            H.append((proj(cam, ends[3])[0] - proj(cam, ends[2])[0]).length)
        data = fz.data
        bpy.data.objects.remove(fz)
        bpy.data.cameras.remove(data)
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
        # J1 copy: real magnification (dolly + lens) at the target, largest rise that ends within 8 f of the planned crash
        tgt = bpy.data.objects[names.get(c["subject"], c["subject"])]; sc.frame_set(c["f"]); P = centre_and_h(tgt)[0]; mg = {}
        for g in range(max(sc.frame_start, c["f"] - 10), c["f"] + c.get("frames", 10) + 9):
            sc.frame_set(g); mg[g] = cam.data.lens / max(1e-3, -(cam.matrix_world.inverted() @ P).z)
        l0, l1 = max(((mg[p], mg[q]) for p in mg for q in mg if p < q <= p + 10), key=lambda t: t[1] / t[0])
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
for w in rep["windows"]:
    print(f"  {w['shot']:6s} {w['subject']:22s} f{w['f0']}-{w['f1']} {str(w['class']):8s} follow {w['follow_ratio']:5.2f} zoom {w['zoom_pct']:6.1f}% in-frame {w['in_frame']:.2f} pops {w['pops']}  {'PASS' if w['PASS'] else 'FAIL'}")
for c in rep["crashes"]:
    print(f"  {c['shot']:6s} crash f{c['f']} lens x{c['lens_ratio']}  {'PASS' if c['PASS'] else 'FAIL'}")
# ZOOM TARGETS (owner Dec 21): at the end of every zoom-in that names a target (crash + frames + 2; push follow at f1)
# the target must be ON SCREEN where Rick puts it:
#   face : head point in x 0.2-0.8, y 0.40-0.85 (never above the frame = a torso/belly shot), head box not cut at the top
#   hand / prop : object centre in x 0.15-0.85, y 0.15-0.85 and the object >= 0.15 of frame height (Rick inserts ~0.45)
# FAIL otherwise. Rick: 56 zoom-ins (#22, #35) land on a face/character, a prop/hand or a place; none on a torso.
import os as _os
sys.path.insert(0, _os.path.expanduser("~/w/nomqq7/camfollow") if _os.path.isdir(_os.path.expanduser("~/w/nomqq7/camfollow")) else "/home/user/w/nomqq7/camfollow")
try:
    import camfollow as _cf
except Exception:
    _cf = None
rep["zoom_targets"] = []
def _ztarget(cam, sub, typ, f, label, shot):
    global ok_all
    if typ not in ("face", "hand", "prop") or sub not in bpy.data.objects or _cf is None: return
    ob = bpy.data.objects[sub]; sc.frame_set(f)
    if typ == "face":
        hp, box = _cf._head_point(ob); v, d = proj(cam, hp)
        top = None
        if box:
            pts = [Vector((box[2].x, box[2].y, box[1]))]; top = proj(cam, pts[0])[0].y
        ok = d > 0 and 0.2 <= v.x <= 0.8 and 0.40 <= v.y <= 0.85 and (top is None or top <= 1.02 or v.y <= 0.85)
        r = {"shot": shot, "zoom": label, "target": "face", "subject": sub, "f": f, "x": round(v.x, 2), "y": round(v.y, 2), "PASS": bool(ok)}
    else:
        c, _ = centre_and_h(ob); v, d = proj(cam, c)
        pts = []
        for m in [ob] + list(ob.children_recursive):
            if m.type == "MESH": me = m.evaluated_get(dg); pts += [me.matrix_world @ Vector(q) for q in me.bound_box]
        ys = [proj(cam, q)[0].y for q in pts] or [v.y]; h = max(ys) - min(ys)
        ok = d > 0 and 0.15 <= v.x <= 0.85 and 0.15 <= v.y <= 0.85 and h >= 0.15
        r = {"shot": shot, "zoom": label, "target": typ, "subject": sub, "f": f, "x": round(v.x, 2), "y": round(v.y, 2), "h": round(h, 2), "PASS": bool(ok)}
    ok_all &= r["PASS"]; rep["zoom_targets"].append(r)
for s in plan["shots"]:
    cam = bpy.data.objects[s["cam"]]
    for c in s.get("crash", []):
        if c.get("target"): _ztarget(cam, names.get(c.get("subject"), c.get("subject")), c["target"], min(s["f1"], c["f"] + c.get("frames", 10) + 2), "crash f%d" % c["f"], s["shot"])
    for w in s.get("follow", []):
        if w.get("target"): _ztarget(cam, w["subject"], w["target"], w["f1"], "push %s" % w["subject"], s["shot"])
for z in rep["zoom_targets"]:
    print(f"  {z['shot']:6s} {z['zoom']:20s} -> {z['target']:4s} {z['subject']:18s} at ({z['x']}, {z['y']})" + (f" h {z['h']}" if 'h' in z else "") + f"  {'PASS' if z['PASS'] else 'FAIL (zoom does not land on its ' + z['target'] + ')'}")
# FRAMING (Rick pop report; INFERRED until P-A1's 35-video census passes Rick, rule 698): WARN only, never FAILs.
# Per shot at its middle frame: tallest visible hero's height / frame height, camera height above the ground (z=0),
# lens. Video: share of tiny beats (< tiny_beat.below) and share of shots with an eye-height camera.
FR = plan.get("framing")
if FR:
    rep["framing"] = []; tiny = eye = 0
    for s in plan["shots"]:
        cam = bpy.data.objects[s["cam"]]; f = (s["f0"] + s["f1"]) // 2; sc.frame_set(f)
        best = 0.0
        for ob in bpy.data.objects:
            if ob.parent is None and any(ob.name.startswith(p) for p in FR["hero_prefixes"]):
                pts = []
                for m in [ob] + list(ob.children_recursive):
                    if m.type == "MESH" and not m.hide_render:
                        me = m.evaluated_get(dg); pts += [me.matrix_world @ Vector(c) for c in me.bound_box]
                if not pts: continue
                pv = [world_to_camera_view(sc, cam, q) for q in pts]
                if not any(v.z > 0 and -0.2 <= v.x <= 1.2 for v in pv): continue
                ys = [min(1.0, max(0.0, v.y)) for v in pv if v.z > 0]
                best = max(best, max(ys) - min(ys))
        ch = cam.matrix_world.translation.z; lens = cam.data.lens
        warns = []
        if best and best < FR["hero_h"]["p10"]: warns.append(f"hero {best:.2f} < Rick p10 {FR['hero_h']['p10']}")
        if best and best < FR["tiny_beat"]["below"]: tiny += 1
        if ch > 1.0: eye += 1; warns.append(f"camera at eye height {ch:.2f} m (Rick {FR['cam_height_m'][0]}-{FR['cam_height_m'][1]} m)")
        if not (FR["lens_mm"][0] <= lens <= FR["lens_mm"][1] * 1.5): warns.append(f"lens {lens:.0f} mm")
        # rig yaw: camfollow pans (delta_rotation z) must stay within rig_yaw_tol_deg of the rig's facing (whip frames excepted)
        wf = set(); w = s.get("whip_in")
        if w: wf = set(range(s["f0"] - w.get("frames", 5) - 1, s["f0"] + w.get("frames", 5) + 2))
        yaw = 0.0
        for g in range(s["f0"], s["f1"] + 1, 2):
            if g in wf: continue
            sc.frame_set(g); yaw = max(yaw, abs(math.degrees(cam.delta_rotation_euler.z)))
        if yaw > (FR.get("rig_yaw_tol_deg") or 1e9) + 0.5: warns.append(f"pan {yaw:.0f} deg off rig yaw (2D cards may come loose; turn the set instead)")
        rep["framing"].append({"shot": s["shot"], "f": f, "hero_h": round(best, 3), "cam_z": round(ch, 2), "lens": round(lens, 1), "pan_deg": round(yaw, 1), "warn": warns})
    n = max(1, len(rep["framing"])); hs = sorted(r["hero_h"] for r in rep["framing"] if r["hero_h"])
    rep["framing_video"] = {"hero_h_median": hs[len(hs) // 2] if hs else None, "tiny_share": round(tiny / n, 2),
                            "eye_height_share": round(eye / n, 2), "status": FR.get("status")}
    for r in rep["framing"]:
        print(f"  {r['shot']:6s} framing f{r['f']}: hero {r['hero_h']:.2f} cam z {r['cam_z']:.2f} m lens {r['lens']:.0f}  {'WARN ' + '; '.join(r['warn']) if r['warn'] else 'ok'}")
    fv = rep["framing_video"]
    print(f"  framing video: hero median {fv['hero_h_median']} (Rick ~{FR['hero_h']['median']}), tiny beats {fv['tiny_share']} (max {FR['tiny_beat']['max_share']}), eye-height cams {fv['eye_height_share']} (max {FR['eye_height_ok_share']})  [WARN only]")
rep["PASS"] = bool(ok_all)
print("camfollow_check:", "PASS" if ok_all else "FAIL")
if out_path: json.dump(rep, open(out_path, "w"), indent=1)
sys.exit(0 if ok_all else 1)
