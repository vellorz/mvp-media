"""S203 propclear.py: practicals (floor lamps, lamp stands, candelabras...) never stand between a character and the lens.
Rick always keeps a character and its held prop readable. For every shot in scene['shots'] with cam_<shot>, this samples
frames, casts rays from the camera to points on every character card (incl. held props), and if a practical group is
the first hit it slides that group sideways (perpendicular to the camera ray, both directions, up to PCMAX m) to the
smallest offset that clears the characters in ALL shots that see it. Run after storyprop (or anywhere before render).
usage: blender -b x.blend -P sets-kit/propclear.py -- [SAVE=y.blend] [SHOTS=S12] [PCRE=regex] [PCMAX=1.2]
Prints PROPCLEAR_MOVED <group> <dx,dy> <hits before->after> and PROPCLEAR_OK <groups moved>.
"""
import bpy, sys, os, re, json, math
from mathutils import Vector
ARGS = dict(a.split("=", 1) for a in (sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []) if "=" in a)
def E(k, d=""): return ARGS.get(k, os.environ.get(k, d))
sc = bpy.context.scene
PRACT = re.compile(E("PCRE", r"lamp|lampstand|lampshade|candel|candle|floorlight|sconce"), re.I)
SKIP = lambda n: "shadow" in n.lower() or "_SHW" in n or n.startswith("CS_")

def top(o):
    while o.parent and not re.match(r"^S\d\d_", o.parent.name): o = o.parent
    return o
def groups():
    tops = {}
    for o in bpy.data.objects:
        if o.type == "MESH" and PRACT.search(o.name) and not re.match(r"^(S\d\d|CS_|rkSP_)", o.name):
            t = top(o); tops[t.name] = t
    gs = []   # cluster tops within 0.6 m (lamp stand + shade + base = one lamp)
    for t in tops.values():
        p = t.matrix_world.translation
        for g in gs:
            if (g[0].matrix_world.translation - p).xy.length < 0.6: g.append(t); break
        else: gs.append([t])
    return gs
def char_points(shot):
    pts = []
    for c in [o for o in bpy.data.objects if o.type == "EMPTY" and re.match(r"^%s_[A-Za-z]+$" % shot, o.name)]:
        for k in c.children_recursive:
            if k.type != "MESH" or k.hide_render or SKIP(k.name): continue
            bb = [k.matrix_world @ Vector(v) for v in k.bound_box]
            ctr = sum(bb, Vector()) / 8
            pts.append(ctr); pts += [ctr.lerp(v, 0.6) for v in bb[::2]]
    return pts
def hits(gnames, shots, frames_of):
    dg = None; n = 0
    for shot in shots:
        cam = bpy.data.objects["cam_" + shot]
        for f in frames_of[shot]:
            sc.frame_set(f); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); org = cam.matrix_world.translation
            for p in char_points(shot):
                d = p - org; hit, loc, nrm, idx, o, _ = sc.ray_cast(dg, org, d.normalized(), distance=d.length - 0.02)
                if hit and o and (o.name in gnames or (o.parent and top(o).name in gnames)): n += 1
    return n

def main():
    shots = json.loads(sc.get("shots", "{}")); want = [s for s in E("SHOTS", "").split(",") if s]
    shots = {s: v for s, v in shots.items() if bpy.data.objects.get("cam_" + s) and (not want or s in want)}
    NF = int(E("PCFRAMES", "12")); frames_of = {s: sorted({int(f0 + 6 + (f1 - f0 - 12) * i / (NF - 1)) for i in range(NF)}) for s, (f0, f1) in shots.items()}
    moved = 0; fk = sc.frame_current
    for g in groups():
        gn = {t.name for t in g} | {k.name for t in g for k in t.children_recursive}
        from bpy_extras.object_utils import world_to_camera_view as w2c
        seen = []
        for s_, fr_ in frames_of.items():   # only shots whose camera frames this practical at all
            sc.frame_set(fr_[len(fr_) // 2]); bpy.context.view_layer.update(); v_ = w2c(sc, bpy.data.objects["cam_" + s_], g[0].matrix_world.translation + Vector((0, 0, 0.8)))
            if v_.z > 0 and -0.2 < v_.x < 1.2 and -0.2 < v_.y < 1.2: seen.append(s_)
        base = hits(gn, seen, frames_of)
        if not base: continue
        bad = [s for s in seen if hits(gn, [s], frames_of)]
        cam = bpy.data.objects["cam_" + bad[0]]; sc.frame_set(frames_of[bad[0]][len(frames_of[bad[0]]) // 2])
        v = (g[0].matrix_world.translation - cam.matrix_world.translation); side = Vector((-v.y, v.x, 0)).normalized()
        best = None; locs = [t.location.copy() for t in g]
        for step in [0.15 * i for i in range(1, int(float(E("PCMAX", "1.2")) / 0.15) + 1)]:
            for sgn in (1, -1):
                for t, l in zip(g, locs): t.location = l + side * step * sgn
                h = hits(gn, seen, frames_of)
                if h == 0: best = (step * sgn, h); break
            if best: break
        if not best:
            for t, l in zip(g, locs): t.location = l
            print("PROPCLEAR_STUCK", g[0].name, "hits", base, "shots", bad); continue
        for t, l in zip(g, locs): t.location = l + side * best[0]
        moved += 1; print("PROPCLEAR_MOVED", g[0].name, tuple(round(x, 2) for x in (side * best[0]).xy), "hits", base, "-> 0 shots", bad)
    sc.frame_set(fk); print("PROPCLEAR_OK", moved)
    if E("SAVE", ""): bpy.ops.wm.save_as_mainfile(filepath=E("SAVE", ""))
main()
