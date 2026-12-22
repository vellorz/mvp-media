"""reframe.py - lift or tighten a built shot so nobody's head is cut and the picture is not half floor (track K, Dec 22).

The camera stays where the builder put it (cards, hands and props keep their contacts); only its pitch and lens change. For each
window the named objects must fill the height from `bottom` to `top` (shares of the frame, 0 = bottom edge, 1 = top edge): a box
from the feet, table prop or bowl up to the top of the head. The correction is solved every 6 frames, smoothed, and eased in or out
over `ease` frames only at an end marked soft; at a cut it applies from the first frame.
`keep_x` (objects, normally a head) adds the smallest pan that keeps them off the left and right edges.

plan: "reframes": [{"shot": "S10", "f0": 765, "f1": 888, "objects": ["S10_monk_head", "S10_bowl"], "top": 0.93, "bottom": 0.33,
                    "max_zoom": 1.3, "min_zoom": 0.8, "soft_in": 0, "soft_out": 0}]
usage: python -I reframe.py IN.blend camera_plan.json OUT.blend [--shots S10,S19]     (after travel.py and every other camera step)"""
import json, math, os, sys
import bpy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bpy_extras.object_utils import world_to_camera_view as w2c
from rickframe import card_pts
from travel import _cam_at, _pose, _put


def _span(cam, names, ax="y"):
    sc = bpy.context.scene; dg = bpy.context.evaluated_depsgraph_get(); y = []
    for n in names:
        obs = [o for o in bpy.data.objects if o.name.startswith(n[:-1])] if n.endswith("*") else [bpy.data.objects[n]] + list(bpy.data.objects[n].children_recursive)
        for o in obs:
            if o.type != "MESH" or o.hide_render or o.name.endswith(("_SHW", "_shadow")): continue
            M = o.evaluated_get(dg).matrix_world; y += [getattr(v, ax) for v in (w2c(sc, cam, M @ p) for p in card_pts(o)) if v.z > 0.05]
    return (min(y), max(y)) if y else None


def reframe(r):
    sc = bpy.context.scene; f0, f1 = max(r["f0"], sc.frame_start), min(r["f1"], sc.frame_end + 1); ks = sorted(set(list(range(f0, f1, 6)) + [f1 - 1])); fix = {}
    for t in ks:
        sc.frame_set(t); cam = _cam_at(t); s = _span(cam, r["objects"])
        if not s: continue
        vf = cam.data.view_frame(scene=sc); H = max(v.y for v in vf) - min(v.y for v in vf); d = -vf[0].z
        th = [math.atan((y - 0.5) * H / d) for y in s]                               # angles of the box's ends off the lens axis
        want = [math.atan((y - 0.5) * H / d) for y in (r["bottom"], r["top"])]
        z = max(r.get("min_zoom", 0.75), min(r.get("max_zoom", 1.35), math.tan((want[1] - want[0]) / 2) / math.tan((th[1] - th[0]) / 2)))
        top = math.atan((r["top"] - 0.5) * H / d / z)                                 # the head line wins when both ends do not fit
        z = r.get('zoom', 1.0); pan = 0.0; x = _span(cam, r["keep_x"], "x") if r.get("keep_x") else None
        if x:                                                                         # smallest pan that brings a cut head back inside the sides
            W = (max(v.x for v in vf) - min(v.x for v in vf)); m = r.get("margin", 0.04)
            ax = [math.atan((v - 0.5) * W / d) for v in x]; lim = math.atan((0.5 - m) * W / d / z)
            pan = ax[1] - lim if ax[1] > lim else ax[0] + lim if ax[0] < -lim else 0.0
        fix[t] = (0.0, z, pan)      # J4: pan, plus a fixed zoom when the plan names one
    if not fix: return None
    K = sorted(fix); w = lambda t, k: math.exp(-((t - k) / 9.0) ** 2)
    def at(t):
        g = [w(t, k) for k in K]; n = sum(g); return [sum(a * fix[k][i] for a, k in zip(g, K)) / n for i in range(3)]
    P = {t: (_cam_at(t), _pose(_cam_at(t), t)) for t in range(f0, f1)}; e = lambda u: u * u * (3 - 2 * u)
    cams = [o for o in bpy.data.objects if o.type == "CAMERA"]
    same = {c: [o for o in cams if all((_pose(o, t)[0] - P[t][1][0]).length < 1e-3 for t in (f0, f1 - 1))] for c in {p[0] for p in P.values()}}
    from mathutils import Quaternion, Vector
    for t in range(f0, f1):
        cam, (loc, q, lens, sx, sy) = P[t]; dp, z, pan = at(t); k = 1.0
        if r.get("soft_in"): k = min(k, e(min(1, (t - f0) / r["soft_in"])))
        if r.get("soft_out"): k = min(k, e(min(1, (f1 - 1 - t) / r["soft_out"])))
        for c in same[cam] or [cam]: _put(c, t, loc, Quaternion(Vector((0, 0, 1)), -pan * k) @ q @ Quaternion(Vector((1, 0, 0)), dp * k), lens * (1 + (z - 1) * k), sx, sy)
    chk = []
    for t in (f0, (f0 + f1) // 2, f1 - 1): sc.frame_set(t); s = _span(_cam_at(t), r["objects"]); chk.append([t] + [round(v, 2) for v in s or ()])
    return {"shot": r["shot"], "pitch_deg": [round(math.degrees(fix[k][0]), 1) for k in K], "pan_deg": [round(math.degrees(fix[k][2]), 1) for k in K], "zoom": [round(fix[k][1], 2) for k in K], "span_after": chk}


if __name__ == "__main__":
    a = sys.argv[1:]; only = a[a.index("--shots") + 1].split(",") if "--shots" in a else None
    bpy.ops.wm.open_mainfile(filepath=a[0]); sc = bpy.context.scene; n = 0
    for r in json.load(open(a[1])).get("reframes", []):
        if (only and r["shot"] not in only) or r["f0"] > sc.frame_end or r["f1"] <= sc.frame_start: continue
        x = reframe(r); n += bool(x); print("REFRAME", json.dumps(x or {"shot": r["shot"], "not_run": "none of the objects is visible"}))
    bpy.ops.wm.save_as_mainfile(filepath=a[2]); print("REFRAMES", n); sys.exit(0 if n else 2)
