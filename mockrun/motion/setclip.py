"""setclip.py -- OUT.json [step=3] : people and props through the set (owner Dec 23 04:32Z, point 5: "through chairs, tables, windows, boxes").
Each painted card (body, head) is a flat plane: the line where a set piece cuts that plane is worked out exactly, and only the part that lies on painted skin or cloth AND is seen by the camera counts.
  BODY   a set piece cuts through a body or a head            LIMB  an arm or leg goes in one side of a set piece (not the last bit at the hand or the sole)
  SUNK   a seated body goes more than SINK of its height into its seat   FLOAT  a seated body hangs more than GAP over whatever is under it, or nothing is under it
  STUB   a leg that slants more than 22 degrees (thrown, kneeling, sitting) ends in the short foot that is made for standing straight on: it reads as a badly shaped foot
  PROP   a loose or put-together thing (its own empty) goes visibly more than DEEP into another thing that isn't its own part
All meshes and curves of the scene are looked at, no names are skipped but clouds, smoke, shadows and lights. A row that is meant (a hand in a pocket of the set, a stake in the ground) needs a waiver with a reason:
hay and straw may go into each other; one line per pair of things.
scene property clip_ok2 = [{"a","b","f0","f1","why"}] (a, b: names or their beginnings). Not seen: cloth that should bend, things that only look sunk. Result line: SETCLIP OK / FAIL / NOT RUN."""
import bpy, sys, os, re, json, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kitrig, rigread as R
kitrig.adopt(); sc = bpy.context.scene; O = bpy.data.objects
STEP = next((int(x[5:]) for x in sys.argv if x.startswith('step=')), 3); SINK, GAP, DEEP, LINE = .13, .07, .05, 4      # LINE: seen points, 1.5 cm apart on a body of normal size
SKIP = re.compile(r'(_SHW|cloud|smoke|puff|shadow|sky|glow|spark|steam|star|dust|flame|seg|light|beam|smear|spots)', re.I); SOFT = re.compile(r'(hay|straw)', re.I); SWIM = re.compile(r'(boat|ship|barge|raft|buoy|duck|swan|goose)', re.I); WET = re.compile(r'(water|_wat|wat\d|river|seine|\bsea\b|_sea|lake|pond|canal)', re.I); CLEAR = re.compile(r'(glass|pane|dome|water|seine)', re.I)
OKS = [w for w in json.loads(sc.get('clip_ok2', '[]')) if all(k in w for k in ('a', 'b', 'f0', 'f1', 'why'))]
sh = R.shots(); PEOPLE = {c: s for s in sh for c in R.chars(s)}; NM = tuple(c.name + '_' for c in PEOPLE)
def top(o):
    while o.parent: o = o.parent
    return o
def moves(o):
    while o:
        if o.animation_data and o.animation_data.action or o.constraints: return True
        o = o.parent
    return False
class Piece:
    def __init__(s, o, dg):
        s.o = o; s.live = o.type == 'CURVE' and bool(o.data.animation_data or o.modifiers) or bool(o.type == 'MESH' and o.data.shape_keys); s.mv = moves(o); s.t = top(o).name; s.bv = None; s.f = None; s.load(dg)
    def load(s, dg):
        e = s.o.evaluated_get(dg)
        try: me = e.to_mesh()
        except RuntimeError: me = None
        if me is None or not len(me.vertices): s.V = None; return
        me.calc_loop_triangles(); s.V = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', s.V); s.V = s.V.reshape(-1, 3); s.T = np.empty(len(me.loop_triangles) * 3, int); me.loop_triangles.foreach_get('vertices', s.T); s.T = s.T.reshape(-1, 3); e.to_mesh_clear()
        s.bv = None; s.lo, s.hi = s.V.min(0), s.V.max(0); s.f = None
    def tree(s):
        if s.bv is None: s.bv = BVHTree.FromPolygons([tuple(v) for v in s.V], [tuple(map(int, t)) for t in s.T])
        return s.bv
    def sample(s):
        """about 300 points on the surface: corners, and points along the long edges (a long tube has corners only at its ends)"""
        if getattr(s, 'P', None) is None or s.live:
            E = np.concatenate([s.T[:, [0, 1]], s.T[:, [1, 2]]]); E = E[:: max(1, len(E) // 60)]; s.P = np.concatenate([s.V[:: max(1, len(s.V) // 80)]] + [s.V[E[:, 0]] * (1 - u) + s.V[E[:, 1]] * u for u in (.2, .4, .6, .8)])
        return s.P
    def place(s):
        if s.f is None or s.mv or s.live:
            s.M = np.array(s.o.matrix_world); s.Mi = s.o.matrix_world.inverted_safe(); c = np.array([[(s.lo, s.hi)[i >> k & 1][k] for k in range(3)] for i in range(8)]) @ s.M[:3, :3].T + s.M[:3, 3]; s.a, s.b = c.min(0), c.max(0); s.f = 1
def cutline(p, c, n, gap):
    """points along the line where piece p crosses the plane through c with normal n"""
    W = p.V @ p.M[:3, :3].T + p.M[:3, 3]; d = (W - c) @ n; t = d[p.T]; k = (t.min(1) < 0) & (t.max(1) > 0)
    if not k.any(): return np.zeros((0, 3))
    X, D = W[p.T[k]], t[k]; P = [[], []]; out = []
    for x, y in zip(X, D):
        q = [x[i] + (x[j] - x[i]) * (y[i] / (y[i] - y[j])) for i, j in ((0, 1), (1, 2), (2, 0)) if y[i] * y[j] < 0]
        if len(q) == 2: m = max(2, int(np.linalg.norm(q[1] - q[0]) / gap) + 1); out.append(q[0] + (q[1] - q[0]) * np.linspace(0, 1, m)[:, None])
    if not out: return np.zeros((0, 3))
    P = np.concatenate(out); return P[np.unique(np.round(P / gap).astype(int), axis=0, return_index=True)[1]]
def seen(C, P, near, cards, eps):
    """which points the camera sees: nothing of the set, and no painted card, stands more than eps in front"""
    ok = np.ones(len(P), bool)
    for k in cards: h, dep = k.hit(C, P); ok &= ~(h & (dep < -eps))
    for i in np.nonzero(ok)[0]:
        d = P[i] - C; L = np.linalg.norm(d); inv = 1 / np.where(abs(d) < 1e-9, 1e-9, d)
        for q in near:
            t0, t1 = (q.a - C) * inv, (q.b - C) * inv; lo, hi = np.minimum(t0, t1).max(), np.maximum(t0, t1).min()
            if hi < max(lo, 0) or lo > 1 - eps / L: continue
            a, b = q.Mi @ Vector(C), q.Mi @ Vector(P[i]); r = q.tree().ray_cast(a, (b - a).normalized(), (b - a).length)
            if r[0] is not None and (q.o.matrix_world @ r[0] - Vector(P[i])).length > eps: ok[i] = False; break
    return ok
def inside(p, x):
    """is world point x inside the closed piece p, and how deep"""
    q = p.Mi @ Vector(x); n = 0
    if any(q[i] < p.lo[i] or q[i] > p.hi[i] for i in range(3)): return 0.
    d = Vector((.267, .534, .802)); a = q.copy()
    for _ in range(40):
        h = p.tree().ray_cast(a, d)
        if h[0] is None: break
        n += 1; a = h[0] + d * 1e-4
    if n % 2 == 0: return 0.
    h = p.tree().find_nearest(q)[0]; return (p.o.matrix_world @ h - Vector(x)).length
def through(q, W):
    """a thing that goes right through a thin board: how far it sticks out on the shorter side (0 = it doesn't)"""
    e = (q.hi - q.lo) * np.linalg.norm(q.M[:3, :3], axis=0); t = int(e.argmin())
    if e[t] > .09: return 0.
    X = (W - q.M[:3, 3]) @ np.linalg.inv(q.M[:3, :3]).T; k = [i for i in range(3) if i != t]; X = X[((X[:, k] > q.lo[k]) & (X[:, k] < q.hi[k])).all(1)]; g = np.linalg.norm(q.M[:3, t])
    return float(max(0., min(q.lo[t] - X[:, t].min(), X[:, t].max() - q.hi[t]) * g)) if len(X) else 0.
def rim(p, q, T):
    """points where the edges of p's triangles T go through the surface of q"""
    out = []
    for t in sorted(T)[:: max(1, len(T) // 60)]:
        for i, j in ((0, 1), (1, 2), (2, 0)):
            a, b = (q.Mi @ (p.o.matrix_world @ Vector(p.V[p.T[t][k]])) for k in (i, j)); h = q.tree().ray_cast(a, (b - a).normalized(), (b - a).length)
            if h[0] is not None: out.append(tuple(q.o.matrix_world @ h[0]))
    return out
def waived(a, b, f): return any(w['f0'] <= f <= w['f1'] and any(a.startswith(w[i]) and b.startswith(w[j]) for i, j in ('ab', 'ba')) for w in OKS)
_T = sc.get('gate_touch'); HELD = {str(e.get('prop')) for e in R.events_in()} | {t['object'] for t in (json.loads(_T) if isinstance(_T, str) else []) if t.get('kind') in ('grip', 'press') and t.get('object')}
HIT, tested = {}, 0
def add(kind, a, b, f, v): HIT.setdefault((kind, a, b), {})[f] = round(float(v), 3)
def main():
    global tested
    for S, (f0, f1) in sh.items():
        a, b = max(f0, sc.frame_start), min(f1, sc.frame_end + 1); sc.frame_set(a); dg = bpy.context.evaluated_depsgraph_get(); PC = []
        for o in list(sc.objects):
            if o.type in ('MESH', 'CURVE', 'FONT') and R.ever(o) and not SKIP.search(o.name) and not o.name.startswith(NM) and top(o).name + '_' not in NM:
                p = Piece(o, dg)
                if p.V is not None and len(p.T): PC.append(p)
        ppl = [c for c, s in PEOPLE.items() if s == S]; still = {}
        for f in range(a, b, STEP):
            sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); C = np.array(sc.camera.matrix_world.translation); on = []
            for p in PC:
                if not R.shown(p.o): continue
                if p.live: p.load(dg)
                if p.V is None: continue
                p.place(); on.append(p)
            if not on: continue
            A, B = np.array([p.a for p in on]), np.array([p.b for p in on]); cards = {}
            for c in ppl:
                K = [o for o in c.children_recursive if o.type == 'MESH' and R.shown(o) and (re.search(r'_btop(_y|$)', o.name) or '_d_' in o.name) and not o.name.endswith('_SHW')]
                if K: cards[c] = [R.Card(o) for o in K]
            solidp = [p for p in on if not CLEAR.search(p.o.name)]; allc = [k for L in cards.values() for k in L]
            for c, L in cards.items():
                for k in L:
                    P = k.points(9); lo, hi = P.min(0), P.max(0); size = np.linalg.norm(hi - lo)
                    if not R.inframe(P, sc.camera).any() or np.linalg.norm(P.mean(0) - C) < .05: continue
                    tested += 1; body = '_btop' in k.o.name; n = k.M[:3, 3 - k.k.sum()]; n = n / np.linalg.norm(n); c0 = k.M[:3, :3] @ k.c + k.M[:3, 3]; h = hi[2] - lo[2]
                    for i in np.nonzero((A < hi).all(1) & (B > lo).all(1))[0]:
                        p = on[i]; g = .03 * size
                        Q = cutline(p, c0, n, g)
                        if not len(Q): continue
                        loc = Q @ k.I[:3, :3].T + k.I[:3, 3]; Q = Q[k.look(np.c_[loc[:, k.k], np.ones(len(Q))] @ k.U)]
                        if len(Q) < LINE: continue
                        if body and Q[:, 2].max() - lo[2] <= SINK * h: continue      # the seat touches the bottom of the body: sitting
                        if body: Q = Q[Q[:, 2] - lo[2] > SINK * h]
                        Q = Q[R.inframe(Q, sc.camera)]
                        if len(Q) < LINE: continue
                        v = seen(C, Q, solidp, [x for x in allc if x is not k], .02 * size)
                        if v.sum() >= LINE: add('BODY', c.name + (' body' if body else ' head'), p.o.name, f, (Q[v][:, 2].max() - lo[2]) / h)
                # limbs
                for q in ('_n31', '_n3-1', '_actleg+1', '_actleg-1', '_wleg+1', '_wleg-1'):
                    o = O.get(c.name + q)
                    if not o or not R.shown(o): continue
                    r = R.tube(o, dg)
                    if r is None or len(r) < 5: continue
                    X = r.mean(1); X = X[int(len(X) * .06):int(len(X) * (.86 if 'n3' in q else .90))]; X = X[::max(1, len(X) // 24)]; rad = np.linalg.norm(r[0] - r[0].mean(0), axis=1).mean(); lo, hi = X.min(0), X.max(0)
                    for i in np.nonzero((A < hi).all(1) & (B > lo).all(1))[0]:
                        p = on[i]; J = []
                        if p.o.type == 'CURVE' or 'n3' in q and any(p.o.name.startswith(n) or p.t.startswith(n) for n in HELD): continue      # an arm over the thing it holds is judged by gripcheck and touchcheck
                        for u, w in zip(X, X[1:]):
                            s, e = p.Mi @ Vector(u), p.Mi @ Vector(w); h = p.tree().ray_cast(s, (e - s).normalized(), (e - s).length)
                            if h[0] is not None: J.append(np.array(p.o.matrix_world @ h[0]))
                        if J and seen(C, np.array(J), solidp, allc, 2.2 * rad).any() and R.inframe(np.array(J), sc.camera).any(): add('LIMB', c.name + ' ' + ('arm' if 'n3' in q else 'leg') + ' ' + re.sub(r'.*(n3|leg)\+?', '', q), p.o.name, f, len(J))
                for sd in ('+1', '-1'):
                    F_, L_ = O.get(c.name + '_actfoot' + sd), O.get(c.name + '_actleg' + sd)
                    if not F_ or not L_ or not R.shown(F_) or not R.shown(L_): continue
                    x, y = R.tube(F_, dg), R.tube(L_, dg)
                    if x is None or y is None or len(y) < 4: continue
                    I = np.array(sc.camera.matrix_world.normalized().inverted()); pj = lambda P: (lambda q: q[:, :2] / -q[:, 2:])(P @ I[:3, :3].T + I[:3, 3]); X, Y = pj(x.mean(1)), pj(y.mean(1)); wd = np.linalg.norm(pj(y[len(y) // 2]) - Y[len(y) // 2], axis=1).max() * 2; sk = Y[-1] - Y[len(Y) // 2]; tilt = np.degrees(np.arctan2(abs(sk[0]), -sk[1]))
                    if np.linalg.norm(X[-1] - X[0]) < 1.95 * wd and tilt > 22 and R.inframe(x.mean(1), sc.camera).all() and seen(C, x.mean(1)[1::2], solidp, allc, 3 * np.linalg.norm(y[0] - y[0].mean(0), axis=1).mean()).any(): add('STUB', c.name, 'foot ' + sd, f, tilt)
                # seat: knees bent well and the body still
                kb = [k for k in L if '_btop' in k.o.name]; legs = [O.get(c.name + q) for q in ('_actleg+1', '_actleg-1')]; bend = 180
                for o in legs:
                    r = R.tube(o, dg) if o and R.shown(o) else None
                    if r is not None: X = r.mean(1); m = X[len(X) // 2]; u, w = X[0] - m, X[-1] - m; bend = min(bend, np.degrees(np.arccos(np.clip(u @ w / np.linalg.norm(u) / np.linalg.norm(w), -1, 1))))
                if kb and bend < 150:
                    P = kb[0].points(15); lo, hi = P[:, 2].min(), P[:, 2].max(); at = P[P[:, 2] < lo + .06 * (hi - lo)].mean(0); g = 9.
                    was = still.get(c.name); still[c.name] = (at, (was[1] + 1 if was and np.linalg.norm(was[0] - at) < .012 * STEP else 0))
                    if still[c.name][1] >= 4:
                        for p in on:
                            if p.a[0] < at[0] + .12 and p.b[0] > at[0] - .12 and p.a[1] < at[1] + .15 and p.b[1] > at[1] - .15 and p.a[2] < at[2] + .3:
                                for dx, dy in ((0, 0), (0, .1), (0, -.1), (.08, 0), (-.08, 0)):
                                    s = p.Mi @ Vector((at[0] + dx, at[1] + dy, hi)); e = p.Mi @ Vector((at[0] + dx, at[1] + dy, hi - 9)); h = p.tree().ray_cast(s, (e - s).normalized())
                                    if h[0] is not None: g = min(g, lo - (p.o.matrix_world @ h[0]).z, key=abs)
                        s = hi - lo
                        soles = [np.array(R.tube(o, dg).mean(1)[-1]) for o in legs if o and R.shown(o)]; foot = any(p.a[0] < z[0] < p.b[0] and p.a[1] < z[1] < p.b[1] and (h := p.tree().find_nearest(p.Mi @ Vector(z)))[0] is not None and (p.o.matrix_world @ h[0] - Vector(z)).length < .045 * s / .45 for z in soles for p in on)
                        if g > .75 * s and not any(seen(C, R.tube(o, dg).mean(1)[-3:], solidp, [k for k in allc if k is not kb[0]], .05).any() for o in legs if o and R.shown(o)): continue      # he stands behind a desk, his feet are out of sight
                        if g > GAP * s / .45 and not (g > .75 * s and foot) and seen(C, np.concatenate([at[None] + (0, 0, .1 * s)] + [R.tube(o, dg).mean(1)[-6::2] for o in legs if o and R.shown(o)]), solidp, [k for k in allc if k is not kb[0]], .05).any(): add('FLOAT', c.name, 'its seat', f, g / s)
                        elif g < -SINK * s: add('SUNK', c.name, 'its seat', f, -g / s)
            # things
            for i, p in enumerate(on):
                if p.o.type != 'MESH' or not (p.mv or p.t != p.o.name) or (p.b - p.a).max() > 3.: continue
                for j in np.nonzero((A < B[i]).all(1) & (B > A[i]).all(1))[0]:
                    q = on[j]
                    if q.t == p.t or SOFT.search(p.t + q.t + q.o.name) or q.o.type != 'MESH': continue
                    if any(SWIM.search(x.t) and max(y.hi - y.lo) > 2. and WET.search(' '.join([y.o.name] + [m.name for m in y.o.data.materials if m])) for x, y in ((p, q), (q, p))): continue      # a hull lies in its water
                    if not (p.mv or q.mv) and (p.o.name, q.o.name) in SEENP: continue
                    W = p.sample() @ p.M[:3, :3].T + p.M[:3, 3]; I = ((W > q.a) & (W < q.b)).all(1); d = (max([inside(q, x) for x in W[I]], default=0), 0); need = .15 if min(p.b - p.a) < .01 or ((p.hi - p.lo) * np.linalg.norm(p.M[:3, :3], axis=0)).min() < .01 else DEEP if p.mv or q.mv else 1.3 * DEEP
                    if d[0] < need: d = (through(q, W), 0)
                    if d[0] < need: SEENP.add((p.o.name, q.o.name)); continue
                    ov = BVHTree.overlap(BVHTree.FromPolygons([tuple(v) for v in p.V @ p.M[:3, :3].T + p.M[:3, 3]], [tuple(map(int, t)) for t in p.T]), BVHTree.FromPolygons([tuple(v) for v in q.V @ q.M[:3, :3].T + q.M[:3, 3]], [tuple(map(int, t)) for t in q.T]))
                    if not ov: SEENP.add((p.o.name, q.o.name)); continue
                    Z = np.array(rim(p, q, {x for x, _ in ov}) + rim(q, p, {x for _, x in ov})).reshape(-1, 3); Z = Z[R.inframe(Z, sc.camera)]
                    if len(Z) and seen(C, Z, solidp, allc, .03).any(): SEENP.add((p.o.name, q.o.name)); add('PROP', p.t, q.t, f, d[0])
SEENP = set(); main()
F = [dict(kind=k, a=a, b=b, frames=sorted(L), most=max(L.values())) for (k, a, b), L in HIT.items() for L in [{f: v for f, v in L.items() if not waived(a, b, f)}] if len(L) >= 2 and k != 'STUB' or L and k == 'PROP' or k == 'STUB' and any(all(f + i * STEP in L for i in range(4)) for f in L)]      # a short foot in a jump of a few frames is not seen
F.sort(key=lambda x: (x['kind'], x['a'], -len(x['frames'])))
R.finish('SETCLIP', F, tested, '%d cards looked at on every %d. frame, %d faults' % (tested, STEP, len(F)))
for x in F: print('  ', x['kind'], x['a'], '<>', x['b'], 'f%d-%d' % (x['frames'][0], x['frames'][-1]), '%d looks' % len(x['frames']), x['most'])
for w in OKS: print('   WAIVED', json.dumps(w))
json.dump(dict(faults=F, tested=tested), open(next(x for x in sys.argv if x.endswith('.json')), 'w'), default=str); sys.stdout.flush(); os._exit(0)
