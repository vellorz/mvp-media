"""check.py PART[,PART..] : reads a built view on every 2nd frame, no rendering. Lines that start with a capital word are faults to look at.
ZOOM  camera zooms of 2.5 % a frame or faster (runs merged within 6 frames; Rick's most is 34 a minute)
JUMP  a drawn hand moves more than .15 m in one frame relative to its body
STRETCH  arm target too far or leg pulled longer than 1.1
CUT  a leading head (closer than 60 % of the nearest distance) is partly outside the picture
FACE  another person's or own hand, or somebody else's head, covers more than a third of a face that is not turned away
THROUGH  a leg, body or drawn arm passes through a set piece or prop"""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import run, rig, json
from run import *
from mathutils.bvhtree import BVHTree


def runs(F, gap=3):
    F = sorted(F); R = []
    for f in F:
        if R and f - R[-1][1] <= gap: R[-1][1] = f
        else: R.append([f, f])
    return ' '.join(f'{x}-{y}' if y > x else str(x) for x, y in R)


for n in sys.argv[1].split(','):
    a, b, _ = places.PARTS[n]; rig.ACT.clear(); bpy.types.Scene.x = 0; sc = build(n); cam = sc.camera; out = []; dg = None; cast = set(o.name for o in coll('CAST').objects); fps = range(a, b, 2)
    P = {}; prevz = None; Z = []
    HD = {}; TH = {}; CT = {}; FC = {}; asp = 9 / 16.
    static = []; dyn = []
    skip = ('envelope', 'net', 'grass', 'gr', 'cr_g', 'af_gr', 'straw', 'straws', 'smoke', 'flash', 'drop', 'halo', 'sun', 'moon', 'puff', 'cloud', 'steam', 'dust', 'napkin', 'napline', 'eyering', 'mask', 'fatp', 'minip', 'page', 'flypage', 'kick', 'strawh', 'surf', 'sand')
    def moving(o): return bool(o and ((o.animation_data and o.animation_data.action) or moving(o.parent)))
    M = [o for o in bpy.data.objects if o.type in ('MESH', 'CURVE') and o.name not in cast and not o.name.split('.')[0].startswith(skip)]
    def tree(o, dg):
        e = o.evaluated_get(dg); me = e.to_mesh(); me.calc_loop_triangles(); w = o.matrix_world; t = BVHTree.FromPolygons([w @ v.co for v in me.vertices], [tuple(q.vertices) for q in me.loop_triangles]) if len(me.loop_triangles) else None; e.to_mesh_clear(); return t
    sc.frame_set(a); dg = bpy.context.evaluated_depsgraph_get(); near = lambda o: any((o.matrix_world @ Vector(c)).length < 9 for c in o.bound_box)
    ST = [(o, tree(o, dg)) for o in M if not moving(o) and near(o)]; MV = [o for o in M if moving(o) and o.parent is None or (moving(o) and o.parent and o.parent.name not in cast)]
    for f in fps:
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); C = cam.matrix_world.copy(); inv = C.inverted(); L = cam.data.lens
        def pj(p): q = inv @ Vector(p); d = -q.z; return (q.x / d * L / 36., q.y / d * L / 36., d) if d > .02 else None      # y in -.5...5, x in -.281...281
        hs = []
        for s in rig.ACT:
            if f not in s.HM or f not in s.on: continue
            q = pj(s.HM[f] @ Vector((0, 0, .19)))
            if q: hs.append((s, q, .20 * s.size * L / 36. / q[2]))
        if hs:
            dm = min(h[1][2] for h in hs)
            for s, q, r in hs:
                if q[2] < dm * 1.6 and abs(q[0]) < .281 + r and (abs(q[0]) + r * .55 > .281 or q[1] + r > .5): CT.setdefault(s.n, []).append(f)
                if step(s.T['yaw'], f) == 180: continue
                for s2, q2, r2 in hs:
                    if s2 is not s and q2[2] < q[2] and math.hypot(q[0] - q2[0], q[1] - q2[1]) < r2 + r * .25: FC.setdefault((s.n, 'head ' + s2.n), []).append(f)
                for s2, _, _ in hs:
                    for k in (1, -1):
                        if f in s2.AON[k]:
                            h = pj(s2.HW[k][f])
                            if h and h[2] < q[2] + .02 and math.hypot(q[0] - h[0], q[1] - r * .15 - h[1]) < r * .62: FC.setdefault((s.n, 'hand ' + s2.n), []).append(f)
        TR = ST + [(o, tree(o, dg)) for o in MV if not o.hide_render and near(o)]
        for s in rig.ACT:
            if f not in s.on or f not in s.LP[1]: continue
            hip = s.M[f] @ Vector((0, .0, .02)); top = s.M[f] @ Vector((0, .0, .30)); seg = [('body', hip, top)]
            if not any(x <= f < y for x, y in s.nolegs): seg += [('leg', Vector(s.LP[k][f][i]), Vector(s.LP[k][f][j])) for k in (1, -1) for i, j in ((0, 2), (2, 4))]
            seg += [('arm', Vector(s.AP[k][f][i]), Vector(s.AP[k][f][i + 1])) for k in (1, -1) if f in s.AON[k] for i in (0, 1)]
            for nm, p, q in seg:
                d = q - p; ln = d.length
                if ln < 1e-3: continue
                for o, t in TR:
                    if t and (h := t.ray_cast(p, d / ln, ln * (.93 if nm == 'leg' else 1)))[0]: TH.setdefault((s.n, nm, o.name.split('.')[0]), set()).add(f)
    for f in range(a, b - 1):
        A, B = [], []
        for ff, X in ((f, A), (f + 1, B)): sc_ = None; X.extend([Vector([c.evaluate(ff) for c in fcs(cam, 'location', 3)]), fcs(cam.data, 'lens')[0].evaluate(ff)])
        fw = (cam.matrix_world.to_3x3() @ Vector((0, 0, -1))); tgt = min((s.M[f].translation for s in rig.ACT if f in s.M), key=lambda p: (p - A[0]).length, default=A[0] + fw * 5); z = (B[1] / (tgt - B[0]).length) / (A[1] / (tgt - A[0]).length) - 1
        if abs(z) >= .025: Z.append(f)
    print(f'== {n} {a}-{b} {(b-a)/30:.1f}s people {len(rig.ACT)}')
    if Z: print(' ZOOM', runs(Z, 6), 'runs', len(runs(Z, 6).split()))
    for s in rig.ACT:
        for k in (1, -1):
            J = [f for f in range(a + 1, b) if f in s.HW[k] and f - 1 in s.HW[k] and f in s.AON[k] and f - 1 in s.AON[k] and ((s.M[f].inverted() @ s.HW[k][f]) - (s.M[f - 1].inverted() @ s.HW[k][f - 1])).length > .15 and step(s.T['yaw'], f) == step(s.T['yaw'], f - 1)]
            if J: print(' JUMP', s.n, k, runs(J))
        W = [w for w in s.warn if w[1] == 'leg' and w[0] in s.on and not any(x <= w[0] < y for x, y in s.nolegs)]; W2 = [w for w in s.warn if w[1] == 'arm' and w[0] in s.on]
        if W: print(' STRETCH leg', s.n, runs([w[0] for w in W]), 'max', max(w[3] for w in W))
        if W2: print(' STRETCH arm', s.n, runs([w[0] for w in W2]), 'max', max(w[3] for w in W2))
    for k, F in CT.items(): print(' CUT', k, runs(F))
    for k, F in FC.items(): print(' FACE', *k, runs(F))
    for k, F in TH.items(): print(' THROUGH', *k, runs(F))
    sys.stdout.flush()
os._exit(0)
