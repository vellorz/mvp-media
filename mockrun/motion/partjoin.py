"""partjoin.py -- OUT.json : the parts of one thing touch each other (owner Dec 23 04:32Z: cannon wheels "partly not connected", the vehicle's wheels, the cat's head).
Every thing put together under one empty is a chain of parts that must touch (gap under GAP of the thing's size, at least 6 mm). Whole sets (over 9 m) are left out. Loose lone pieces must touch something too.
  LOOSE  part(s) of a thing that touch none of its other parts, with the gap in metres and as a share of the thing     AIR  a lone piece, or a whole thing, that never moves and has nothing within 4 cm
Looked at on three frames of the time the thing is shown, only things in the picture and over MINPX of its width. Hanging things that are meant (stars, a wheel shown flying off) need a waiver:
scene property join_ok = [{"a","why"}] (a: the thing's or part's name or beginning). Not judged: whether the wheel sits where an axle would be; parts that touch but look glued on. Result line: PARTJOIN OK / FAIL / NOT RUN."""
import bpy, sys, os, re, json, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kitrig, rigread as R
kitrig.adopt(); sc = bpy.context.scene
GAP, MINPX = .012, .012; SKIP = re.compile(r'(_SHW|cloud|smoke|puff|shadow|sky|glow|spark|steam|star|dust|flame|flare|sun|moon|rain|snow|seg|light|leaf|leaves|clump|grass|straw|confetti|ray|beam|panel|pane|smear|spots|decal)', re.I)
OKS = [w for w in json.loads(sc.get('join_ok', '[]')) if w.get('a') and w.get('why')]; NM = tuple(c.name + '_' for S in R.shots() for c in R.chars(S)); F, tested = [], 0
def top(o):
    while o.parent: o = o.parent
    return o
def moving(o):
    while o:
        if o.animation_data and o.animation_data.action or o.constraints: return True
        o = o.parent
    return False
def world(o, dg):
    e = o.evaluated_get(dg)
    try: me = e.to_mesh()
    except RuntimeError: return None
    if me is None or not len(me.vertices): return None
    me.calc_loop_triangles(); V = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); T = np.empty(len(me.loop_triangles) * 3, int); me.loop_triangles.foreach_get('vertices', T); T = T.reshape(-1, 3); e.to_mesh_clear(); M = np.array(o.matrix_world); V = V @ M[:3, :3].T + M[:3, 3]
    if not len(T): return None
    E = np.concatenate([T[:, [0, 1]], T[:, [1, 2]]]); E = E[:: max(1, len(E) // 80)]; P = np.concatenate([V[:: max(1, len(V) // 120)], (V[E[:, 0]] + V[E[:, 1]]) / 2, V[E[:, 0]] * .75 + V[E[:, 1]] * .25, V[E[:, 0]] * .25 + V[E[:, 1]] * .75])
    return dict(o=o, V=V, T=T, P=P, a=V.min(0), b=V.max(0), t=None)
def tree(w):
    if w['t'] is None: w['t'] = BVHTree.FromPolygons([tuple(v) for v in w['V']], [tuple(map(int, t)) for t in w['T']])
    return w['t']
def gap(x, y, tol):
    """smallest distance between two parts; 0 when they cut each other"""
    d = np.maximum(np.maximum(x['a'] - y['b'], y['a'] - x['b']), 0); g = float(np.linalg.norm(d))
    if g > max(tol * 8, .3): return g
    if g <= 0 and tree(x).overlap(tree(y)): return 0.
    m = 99.
    for p, q in ((x, y), (y, x)):
        for v in p['P']:
            h = tree(q).find_nearest(Vector(v), m)
            if h[0] is not None: m = min(m, h[3])
            if m <= tol * .5: return m
    return m
def width(w, cam):
    I = np.array(cam.matrix_world.normalized().inverted()); p = w @ I[:3, :3].T + I[:3, 3]; z = np.maximum(-p[:, 2], .01); k = cam.data.lens / 36. * 16 / 9; x, y = p[:, 0] / z * k, p[:, 1] / z * k; return max(np.ptp(x), np.ptp(y))
done = {}
for S, (f0, f1) in R.shots().items():
    a, b = max(f0, sc.frame_start), min(f1 - 1, sc.frame_end)
    for f in sorted({a, a + (b - a) // 4, (a + b) // 2, a + 3 * (b - a) // 4, b}):
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); W = []; cam = sc.camera
        for o in sc.objects:
            if o.type in ('MESH', 'CURVE') and R.shown(o) and not SKIP.search(o.name) and not SKIP.search(top(o).name) and not o.name.startswith(NM):
                w = world(o, dg)
                if w: W.append(w)
        G = {}
        for w in W: G.setdefault(top(w['o']).name if w['o'].parent else w['o'].name, []).append(w)
        for g, L in G.items():
            A, B = np.min([w['a'] for w in L], 0), np.max([w['b'] for w in L], 0); size = float(np.linalg.norm(B - A)); V = np.concatenate([w['P'] for w in L])
            if done.get(g, 0) >= 2 or not R.inframe(V, cam).any() or width(V, cam) < 4 * MINPX: continue
            done[g] = done.get(g, 0) + 1; tested += 1; tol = max(.006, GAP * min(size, 1.5))
            if len(L) > 1 and size < 9. and not g.startswith('SETROOT'):
                left, comps = set(range(len(L))), []
                while left:
                    q = [left.pop()]; c = set(q)
                    while q:
                        i = q.pop()
                        for j in list(left):
                            if gap(L[i], L[j], tol) <= tol: left.discard(j); c.add(j); q.append(j)
                    comps.append(c)
                if len(comps) > 1:
                    comps.sort(key=lambda c: -sum(np.linalg.norm(L[i]['b'] - L[i]['a']) for i in c))
                    for n, c in enumerate(comps[1:], 1):
                        big = max(c, key=lambda i: np.linalg.norm(L[i]['b'] - L[i]['a'])); d = min((gap(L[i], L[j], tol) for i in c for m, k in enumerate(comps) if m != n for j in k), default=99.); P = np.concatenate([L[i]['P'] for i in c])
                        if width(P, cam) < MINPX or not R.inframe(P, cam).any() or d / size * width(V, cam) < .002: continue
                        out = size > 4. and any(gap(L[i], w, tol) <= tol for i in c for w in W if w not in L and (w['a'] < L[i]['b'] + tol).all() and (w['b'] > L[i]['a'] - tol).all())      # it stands on something else (a street or a ship under one empty); a small thing's parts must hold each other, the ground doesn't count
                        if not out: F.append(dict(kind='LOOSE', a=g, b=sorted({L[i]['o'].name for i in c})[:4], f=f, gap=round(d, 3), share=round(d / size, 3)))
            if not any(moving(w['o']) for w in L) and size < 3.:
                near = [w for w in W if w not in L and (w['a'] < B + .04).all() and (w['b'] > A - .04).all()]
                if not any(gap(x, w, .04) <= .04 for x in L for w in near): F.append(dict(kind='AIR', a=g, b=[], f=f, gap=round(min((gap(x, w, tol) for x in L[:20] for w in W if w not in L), default=99.), 3), share=0))
ok = lambda x: any(x['a'].startswith(w['a']) or any(n.startswith(w['a']) for n in x['b']) for w in OKS)
U = {}
for x in F:
    if not ok(x): U.setdefault((x['kind'], x['a'], tuple(x['b'])), x)
F = list(U.values()); R.finish('PARTJOIN', F, tested, '%d things looked at, %d faults' % (tested, len(F)))
K = {}
for x in F: K.setdefault((x['kind'], re.sub(r'\.\d+', '', x['a']), tuple(re.sub(r'\.\d+', '', n) for n in x['b'])), []).append(x)
for (k, a, b), L in K.items(): x = max(L, key=lambda x: x['gap']); print('  ', k, x['a'], ' '.join(x['b']), 'f%d' % x['f'], 'gap %.3f m' % x['gap'], '(%d alike)' % len(L) if len(L) > 1 else '')
for w in OKS: print('   WAIVED', json.dumps(w))
json.dump(dict(faults=F, tested=tested), open(next(x for x in sys.argv if x.endswith('.json')), 'w'), default=str); sys.stdout.flush(); os._exit(0)
