"""armsmooth.py IN.blend OUT.blend: an arm must not change its length or bend from one frame to the next. Where it does (after armfix.py), the bend is
spread over 9 frames; shoulder and hand stay where they are. Run right after armfix.py."""
import bpy, sys
from mathutils import Vector


def curves(act):
    try: return list(act.fcurves)
    except AttributeError: return [c for l in act.layers for st in l.strips for bag in st.channelbags for c in bag.fcurves]


def points(o):
    F = {}
    for c in curves(o.data.animation_data.action):
        if 'points[' in c.data_path: F[int(c.data_path.split('points[')[1].split(']')[0]), c.array_index] = c
    return F


src, dst = sys.argv[-2:]; bpy.ops.wm.open_mainfile(filepath=src); sc = bpy.context.scene; a, b = sc.frame_start, sc.frame_end; done = 0
for o in bpy.data.objects:
    if o.type != 'CURVE' or '_arm' not in o.name or not o.data.animation_data: continue
    F = points(o); n = max(j for j, _ in F) + 1; P = {f: [Vector([F[j, i].evaluate(f) for i in range(3)]) for j in range(n)] for f in range(a, b + 1)}
    long_ = {f: sum((p - q).length for p, q in zip(v, v[1:])) for f, v in P.items()}; bend = {f: [p - v[0].lerp(v[-1], j / (n - 1.)) for j, p in enumerate(v)] for f, v in P.items()}; G = []
    for f in range(a + 1, b + 1):
        r = long_[f] / max(1e-3, long_[f - 1]); jump = max((p - q).length for p, q in zip(bend[f], bend[f - 1]))
        if not .82 < r < 1.22 or jump > .11:
            if G and f - G[-1][1] <= 5: G[-1][1] = f
            else: G.append([f, f])
    for x, y in G:
        u0, u1 = max(a, x - 5), min(b, y + 4)
        for f in range(u0 + 1, u1):
            u = (f - u0) / float(u1 - u0); u = u * u * (3 - 2 * u)
            for j in range(1, n - 1):
                p = P[f][0].lerp(P[f][-1], j / (n - 1.)) + bend[u0][j].lerp(bend[u1][j], u)
                for i in range(3): F[j, i].keyframe_points.insert(f, p[i], options={'FAST', 'REPLACE'}).interpolation = 'LINEAR'
        done += 1
    [c.update() for c in F.values()]
bpy.ops.wm.save_as_mainfile(filepath=dst, compress=True); print('ARMSMOOTH', done, 'places')
