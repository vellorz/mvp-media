"""S253 restage: shift a shot's character roots sideways in CAMERA space (Dec 16, full Reykjavik video, camera thread ask).
  blender -b rvk7r_day.blend -P sets-kit/restage.py -- RSHIFT="S02:-0.45:S02_bookseller" (default) [SAVE=out.blend]
RSHIFT = "SHOT:metres[:inst,inst];SHOT:..."  negative = screen left. Default instances = every character root of the shot
(roots S##_name with an S##_name_hp head). Run BEFORE the camera block (camrick/camkick/framecheck).
- direction = shot camera's right axis at the shot's middle frame, flattened to the ground plane
- keyed roots: every location fcurve key (x, y) + handles move by the same delta (walk paths keep their shape);
  unkeyed roots: .location moves. _SHW twins copy the root (COPY_LOCATION), so they follow.
- clip guard: at every 4th frame of the shot, rays from the moved root (0.3/0.8/1.3 m up, 8 directions, 0.22 m) and one ray
  down must not hit set geometry (objects with an upper-case set prefix, not S##_/CS_/rk). On a clip the shift backs off
  in 0.1 m steps (never past 0). Prints head screen x before/after and RESTAGE_OK."""
import bpy, sys, re, json, math
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
a = dict(x.split("=", 1) for x in (sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []) if "=" in x)
sc = bpy.context.scene; O = bpy.data.objects
shots = json.loads(sc["shots"]) if isinstance(sc.get("shots"), str) else dict(sc["shots"])

def setobj(ob):
    n = ob.name
    return n[:1].isupper() and not (n[:1] == "S" and n[1:3].isdigit()) and not n.startswith(("CS_", "rk"))

def headx(shot, roots, f):
    sc.frame_set(f); cam = O["cam_" + shot]
    return [round(w2c(sc, cam, O[r + "_hp"].matrix_world.translation).x, 3) for r in roots]

def clips(roots, frames):
    bad = []
    for f in frames:
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get()
        for r in roots:
            p = O[r].matrix_world.translation
            for h in (0.3, 0.8, 1.3):
                for k in range(8):
                    d = Vector((math.cos(k * math.pi / 4), math.sin(k * math.pi / 4), 0))
                    hit, loc, n, i, ob, m = sc.ray_cast(dg, p + Vector((0, 0, h)), d, distance=0.22)
                    if hit and ob and setobj(ob.original): bad.append((f, r, ob.original.name)); break
    return bad

def move(roots, dv):
    for r in roots:
        o = O[r]; ad = o.animation_data
        fcs = [fc for fc in (ad.action.fcurves if ad and ad.action else []) if fc.data_path == "location" and fc.array_index in (0, 1)]
        if fcs:
            for fc in fcs:
                d = dv[fc.array_index]
                for kp in fc.keyframe_points: kp.co[1] += d; kp.handle_left[1] += d; kp.handle_right[1] += d
                fc.update()
        else:
            o.location.x += dv.x; o.location.y += dv.y

for spec in [s for s in a.get("RSHIFT", "S02:-0.45:S02_bookseller").split(";") if s]:
    parts = spec.split(":"); shot, amt = parts[0], float(parts[1])
    roots = parts[2].split(",") if len(parts) > 2 and parts[2] else [o.name for o in O if re.match(r"^%s_[A-Za-z0-9]+$" % shot, o.name) and (o.name + "_hp") in O]
    f0, f1 = shots[shot]; mid = (f0 + f1) // 2; frames = list(range(f0, f1 + 1, 4))
    sc.frame_set(mid); cam = O["cam_" + shot]; rx = cam.matrix_world.to_3x3() @ Vector((1, 0, 0)); rx.z = 0; rx.normalize()
    before = headx(shot, roots, mid); pre = set((f, r) for f, r, _ in clips(roots, frames))
    done = 0.0; step = 0.1 * (1 if amt > 0 else -1); left = amt
    tried = amt
    while abs(tried) > 1e-6:
        move(roots, rx * tried)
        new = [c for c in clips(roots, frames) if (c[0], c[1]) not in pre]
        if not new: done = tried; break
        print("RESTAGE clip at", round(tried, 2), new[:4]); move(roots, rx * -tried)
        tried = tried - step if abs(tried) > abs(step) + 1e-6 else 0.0
    after = headx(shot, roots, mid)
    print("RESTAGE", shot, "roots", roots, "shift_m", round(done, 2), "dir", tuple(round(v, 3) for v in rx), "head_x", before, "->", after,
          "pair_mid", round(sum(before) / len(before), 3), "->", round(sum(after) / len(after), 3), flush=True)
if a.get("SAVE"): bpy.ops.wm.save_as_mainfile(filepath=a["SAVE"])
print("RESTAGE_OK")
