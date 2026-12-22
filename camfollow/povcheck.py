"""povcheck.py - first-person shots of a built blend ("pov" in camera_plan.json), against Rick's (7 videos, 7 shots).
usage: python -I povcheck.py SCENE.blend camera_plan.json
FAIL: any part of the person but the parts in "show" (forearms, hands) in the picture; none of those parts in it; the prop's centre outside
the middle of the picture (x 20-80 %, y 15-85 %) or missing; horizon tilted over 3 deg. WARN: shorter than Rick's shortest, 53 frames."""
import fnmatch, json, math, sys
import bpy
from bpy_extras.object_utils import world_to_camera_view as wv
from mathutils import Vector


def cam_at(sc, f):
    m = [m for m in sc.timeline_markers if m.camera and m.frame <= f]
    return max(m, key=lambda m: m.frame).camera if m else sc.camera


def seen(sc, cam, o):
    """Is any vertex-box corner or the centre of o in the picture, in front of the camera."""
    P = [o.matrix_world @ Vector(c) for c in o.bound_box]; P.append(sum(P, Vector()) / 8)
    V = [wv(sc, cam, p) for p in P]; V = [v for v in V if v.z > cam.data.clip_start]
    return bool(V) and max(v.x for v in V) > 0 and min(v.x for v in V) < 1 and max(v.y for v in V) > 0 and min(v.y for v in V) < 1


def hidden(o):
    while o:
        if o.hide_render and o.type != "EMPTY": return True
        o = o.parent
    return False


def main(blend, plan):
    bpy.ops.wm.open_mainfile(filepath=blend); sc = bpy.context.scene; p = json.load(open(plan)); bad = n = 0
    for v in p.get("pov", []):
        if v["f0"] < sc.frame_start or v["f1"] > sc.frame_end + 1: continue
        n += 1; F = {}
        for f in range(v["f0"], v["f1"], 4):
            sc.frame_set(f); cam = cam_at(sc, f); M = [o for o in sc.objects if o.type in ("MESH", "CURVE") and not hidden(o)]
            mine = [o for o in M if any(fnmatch.fnmatch(o.name, s) for s in v["show"])]
            for o in M:
                if o not in mine and v["who"].lower() in o.name.lower() and seen(sc, cam, o): F.setdefault(f"{o.name} is in his own view", []).append(f)
            if not any(seen(sc, cam, o) for o in mine): F.setdefault("no hands in view", []).append(f)
            t = bpy.data.objects.get(v["look_at"])
            if t is None: F.setdefault(f"no object {v['look_at']}", []).append(f)
            else:
                q = wv(sc, cam, sum((t.matrix_world @ Vector(c) for c in t.bound_box), Vector()) / 8)
                if q.z <= 0 or not (.2 <= q.x <= .8 and .15 <= q.y <= .85): F.setdefault(f"{v['look_at']} not in the middle", []).append(f)
            r = cam.matrix_world.to_3x3() @ Vector((1, 0, 0))
            if abs(math.degrees(math.asin(max(-1, min(1, r.z))))) > 3: F.setdefault("horizon tilted", []).append(f)
        k = v["f1"] - v["f0"]
        if k < 53: print(f"  {v['shot']} WARN {k} frames, Rick's shortest is 53")
        for m, fr in F.items(): print(f"  {v['shot']} FAIL {m}: f{fr[0]}-{fr[-1]}")
        bad += bool(F)
    print("POVCHECK", "NOT RUN (no first-person shot in this blend)" if not n else "FAIL" if bad else "PASS"); return bad


if __name__ == "__main__":
    if len(sys.argv) < 3: print(__doc__); sys.exit(2)
    sys.exit(int(main(*sys.argv[1:3]) > 0))
