"""groundcheck.py -- OUT.json : nothing hovers (owner Dec 23 21:05Z, rule 4: "Nothing floats. Trees, pillars, characters, objects: everything must sit on the ground"; Beethoven 0:14 trees, balloon 0:44 pillars).
Every still thing of the set is tied to what it touches, from the ground up: trunk to earth, crown to trunk, sign to wall. What is left over hangs in the air.
  HOVER   a thing (or a group that only touches itself) with no way down to the ground, and the camera sees the gap under it
  NOBASE  an upright thing (trunk, pillar, post, barrel, crate) that is held up only by something beside or above it, while its foot, in the picture, ends over a gap
  HANG    a small thing (under 70 cm) or one wider than high (awning, washing line) more than a metre up with nothing that holds it: string lights, chandelier drops, fruit. A look, not a stop
A gap counts when it is more than PIX pixels high in the finished picture (1920 high), at the distance where the thing stands. A big thing (over 1 m) whose foot is hidden is named too, from twice that gap on: the owner read such a pillar as hovering. Movement counts against the ground, so a street rolling past the camera is looked at too. People: feet are checked by movecheck and setclip.
Left out by name: sky, clouds, smoke, birds, music notes, balloons, lights, leaves that fall; and all that moves (propfly and seecheck look at those).
Why it was missed before: setclip only looked at things that go INTO each other and at seated people; nothing asked whether a thing stands on anything.
Meant to hang (a kite on a string that is not modelled): scene property ground_ok = [{"a","why"}] (a = beginning of the name). Result line: GROUNDCHECK OK / FAIL / NOT RUN."""
import bpy, sys, os, re, json, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kitrig, rigread as R
kitrig.adopt(); sc = bpy.context.scene; PIX = float(os.environ.get('PIX', 6)); LOOKS, SIDE = 5, .12
AIR = re.compile(r'(_SHW|SHWL|contact\d|cloud|smoke|puff|sky|horizon|sun|moon|star|bird|gull|note|glow|glint|halo|spark|steam|dust|flame|fire|light|beam|smear|spot|shadow|fx_|FX_|motes|rain|snow|curtain_|btn|BAL$|envelope|string|rope|guy)', re.I)
FLAT = re.compile(r'(^|_)(Grid|land|ground|terrain|floor|paving|street|road|pavement|kerb|quay|water|sea|river|lawn|grass|field|yard|deck|plaza|path|rails?)', re.I); POST = re.compile(r'(trunk|tree|column|pillar|post|barrel|crate|lamp|pole|statue|milestone|bench|table|chair|pump|tub)', re.I)
BLOOM = re.compile(r'(flower|blossom|petal|daisy|poppy|bloom)', re.I)
OKS = [w for w in json.loads(sc.get('ground_ok', '[]')) if w.get('a') and w.get('why')]
def top(o):
    while o.parent: o = o.parent
    return o
def acted(o, stop):
    """it or something it hangs on is animated or tied to something, up to the ground's own parents"""
    while o and o.name not in stop:
        if o.animation_data and (o.animation_data.action or o.animation_data.drivers) or o.constraints: return True
        o = o.parent
    return False
class T:
    """one still thing in world space"""
    def __init__(s, o, dg):
        s.o, s.n = o, o.name; e = o.evaluated_get(dg); me = e.to_mesh(); s.ok = me is not None and len(me.vertices) > 2
        if not s.ok: return
        me.calc_loop_triangles(); V = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', V); M = np.array(o.matrix_world); s.V = V.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]; t = np.empty(len(me.loop_triangles) * 3, int); me.loop_triangles.foreach_get('vertices', t); s.t = t.reshape(-1, 3); e.to_mesh_clear(); s.ok = len(s.t) > 0
        if not s.ok: return
        s.lo, s.hi = s.V.min(0), s.V.max(0); s._b = None; s.foot = s.V[s.V[:, 2] < s.lo[2] + max(.01, .02 * (s.hi[2] - s.lo[2]))]; s.foot = s.foot[:: max(1, len(s.foot) // 24)]; s.P = np.concatenate([s.V[:: max(1, len(s.V) // 160)], s.foot])
    def tree(s):
        if s._b is None: s._b = BVHTree.FromPolygons(s.V.tolist(), s.t.tolist())
        return s._b
def touch(a, b, tol):
    if (a.lo > b.hi + tol).any() or (b.lo > a.hi + tol).any(): return False
    for x, y in ((a, b), (b, a)):
        P = x.P[((x.P > y.lo - tol) & (x.P < y.hi + tol)).all(1)]
        if len(P) and any(y.tree().find_nearest(Vector(p), tol)[0] is not None for p in P[:: max(1, len(P) // 60)]): return True
    return bool(a.tree().overlap(b.tree()))
F, tested = [], 0
for S, (f0, f1) in (R.shots() or {'S': (sc.frame_start, sc.frame_end + 1)}).items():
    a, b = max(f0, sc.frame_start), min(f1, sc.frame_end + 1)
    if b <= a: continue
    sc.frame_set(a); dg = bpy.context.evaluated_depsgraph_get(); NM = tuple(c.name for c in R.chars(S)); L = []
    for o in sc.objects:
        if o.type in ('MESH', 'CURVE') and R.ever(o) and o.visible_camera and not AIR.search(o.name) and not AIR.search(top(o).name) and not o.name.startswith(NM or ('\0',)) and not top(o).name.startswith(NM or ('\0',)) and '_whole' not in top(o).name:
            t = T(o, dg)
            if t.ok and not (o.type == 'CURVE' and o.data.bevel_depth < .006 and max(t.hi - t.lo) < .8) and not (BLOOM.search(o.name) and max(t.hi - t.lo) < .12): L.append(t)      # not single straws and stalks, nor the small flower heads on them
    FR = sorted({int(x) for x in np.linspace(a, b - 1, LOOKS)}); CAM = []; WAY = {t.n: [] for t in L}; GR = max((t for t in L if FLAT.search(t.n)), key=lambda t: np.prod((t.hi - t.lo)[:2]), default=None); GO = []
    for f in FR:
        sc.frame_set(f); GO.append(np.array(GR.o.matrix_world)[:3, 3] if GR else np.zeros(3)); M = sc.camera.matrix_world.normalized().copy(); M.translation -= Vector(GO[-1] - GO[0]); CAM.append((f, M, sc.camera.data.lens / 36. * 1920, sc.camera))      # a street that rolls past the camera stands still, the camera moves
        for t in L: WAY[t.n].append(np.array(t.o.matrix_world)[:3, 3] - GO[-1])
    UP = set()      # what the ground itself hangs on
    o = GR and GR.o
    while o: UP.add(o.name); o = o.parent
    for t in L:      # a tree that only sways in the wind stays where it is; a rifle, a picture or a lantern is in somebody's hand, also when he keeps still
        e = t.hi - t.lo; t.mv = np.ptp(WAY[t.n], axis=0).max() > .05 or acted(t.o, UP) and not (e[2] > 1.5 and e[2] > .8 * e[:2].max())
    def px(P):
        """pixels per metre at P on the frame where it is nearest, and that frame"""
        z = [(k / max(.05, -(M.inverted() @ Vector(P)).z), f) for f, M, k, _ in CAM if (M.inverted() @ Vector(P)).z < 0]; return max(z, default=(1., a))
    n = len(L); par = list(range(n))
    def find(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    # what hangs on a moving thing (a train wall) counts as carried
    big = [bool(FLAT.search(t.n)) and np.prod((t.hi - t.lo)[:2]) > 1. or np.prod((t.hi - t.lo)[:2]) > 9. and (t.hi - t.lo)[2] < .25 * (t.hi - t.lo)[:2].max() or t.mv for t in L]; TOL = [min(.12, max(.004, (PIX - 1) / px(t.foot.mean(0))[0])) for t in L]; root = next((i for i in range(n) if big[i]), None)
    if root is None: continue
    LO, HI = np.array([t.lo for t in L]), np.array([t.hi for t in L]); ADJ = {i: [] for i in range(n)}
    for i in range(n):
        if big[i]: par[find(i)] = find(root)
        k = np.nonzero(((LO[i] - TOL[i] < HI) & (HI[i] + TOL[i] > LO)).all(1))[0]
        for j in k:
            if j > i and not (big[i] and big[j]):
                if find(i) == find(j) and not (POST.search(L[i].n + top(L[i].o).name) or POST.search(L[j].n + top(L[j].o).name)): continue
                if touch(L[i], L[j], min(TOL[i], TOL[j])): par[find(i)] = find(j); ADJ[i].append(j); ADJ[j].append(i)
    def onray(p, d, m):
        """the things whose box the ray goes through, the nearest box first"""
        with np.errstate(all='ignore'): u, w = (LO - .01 - p) / d, (HI + .01 - p) / d
        u, w = np.nan_to_num(u, nan=-1e9), np.nan_to_num(w, nan=1e9); n_, x_ = np.minimum(u, w).max(1), np.maximum(u, w).min(1); k = np.nonzero((x_ >= np.maximum(n_, 0)) & (n_ < m))[0]; return [(n_[i], L[i]) for i in k[np.argsort(n_[k])]]
    def BV(s, d, m=30.):
        """the first thing on the ray: (distance, thing) or None"""
        best = None
        for near, t in onray(np.array(s), np.array(d), m):
            if best and near > best[0]: break
            h = t.tree().ray_cast(Vector(s), Vector(d), m)
            if h[0] is not None and (best is None or h[3] < best[0]): best = (h[3], t)
        return best
    def look(P):
        """(frame, share of the foot points that camera sees)"""
        best = (a, 0.)
        for f, M, k, cam in CAM:
            C = np.array(M.translation); I = np.array(M.inverted()); q = P @ I[:3, :3].T + I[:3, 3]; z = -q[:, 2]; ins = (z > .05) & (abs(q[:, 0]) < .5 * 1080 / k * z) & (abs(q[:, 1]) < .5 * 1920 / k * z); s = 0
            for p in P[ins]:
                d = p - C; m = np.linalg.norm(d); h = BV(C, d / m, m - max(.01, .004 * m)); s += h is None
            if s / len(P) > best[1]: best = (f, s / len(P))
        return best
    def gap(P, own):
        """how far down it is from the foot to the next thing that is not its own part"""
        g = []
        for p in P:
            h = min((x[3] for _, t in onray(np.array(p) + (0, 0, .001), np.array((0, 0, -1.)), 30.) if t.n not in own for x in [t.tree().ray_cast(Vector(p) + Vector((0, 0, .001)), Vector((0, 0, -1)), 30.)] if x[0] is not None), default=None); g.append(99. if h is None else h)
        return float(np.median(g))
    def hung(I):
        """one of the group hangs under or close in front of something else (a poster 3 cm off its wall reads as fixed)"""
        for i in I:
            for j in np.nonzero(((LO[i] - SIDE < HI) & (HI[i] + SIDE > LO)).all(1))[0]:
                if j in I or find(j) != rt: continue
                for p, sg in [(p, 1) for p in L[i].P[::3]] + [(p, -1) for p in L[j].P[::3] if (p > LO[i] - SIDE).all() and (p < HI[i] + SIDE).all()]:
                    h = L[j if sg > 0 else i].tree().find_nearest(Vector(p), SIDE)[0]
                    if h is not None and sg * (h.z - p[2]) > -.5 * (h - Vector(p)).length: return True
        return False
    G = {}
    for i in range(n): G.setdefault(find(i), []).append(i)
    tested += n; rt = find(root)
    def judge(kind, name, foot, own, extra='', h_=9.):
        global F
        if h_ < .05 and gap(foot, own) < .05: return      # straw, a flat stone, a puddle
        if any(name.startswith(w['a']) for w in OKS): return
        foot = foot[:: max(1, len(foot) // 16)]; f, v = look(foot)
        hid = 1; big_ = np.ptp(np.concatenate([t.V for t in L if t.n in own]), axis=0)[2] > 1.
        if v < .25:      # the foot is hidden: a big thing still reads as hanging (balloon 0:44, pillar behind the dune edge)
            if not big_ or any(q.n not in own and top(q.o) is top(t.o) and top(t.o) is not t.o and (q.lo - .1 < t.foot.mean(0)).all() and (q.hi + .1 > t.foot.mean(0)).all() for t in L if t.n in own for q in L if not FLAT.search(q.n)): return      # a mast in its ship, a window in its house
            Q = np.concatenate([t.P for t in L if t.n in own]); f, w_ = look(Q[:: max(1, len(Q) // 40)])
            if w_ < .15: return
            extra += ', its foot is hidden from the camera'; hid = 2
        g = gap(foot, own); k = px(foot.mean(0))[0]
        ext = np.ptp(np.concatenate([t.V for t in L if t.n in own]), axis=0); size = max(ext)
        if hid == 2 and (g > 30 or ext[2] < .8 * ext[:2].max()): return      # its foot is in the ground; or it lies or hangs
        if size < .7:      # a small loose thing lies on something when its middle does (a sheet on a stack, corners over the edge)
            C = np.concatenate([t.V[t.t].mean(1) for t in L if t.n in own]); C = C[C[:, 2] < C[:, 2].min() + .05]
            if min((gap(c[None], own) for c in C[:: max(1, len(C) // 12)]), default=9.) * k < PIX: return
        if kind == 'HOVER' and g > 1. and (size < .7 or ext[2] < ext[:2].max()): kind = 'HANG'
        if g * k >= hid * PIX: F.append(dict(kind=kind, a=name, f=f, px=round(min(9999, g * k)), gap=round(g, 3), v=('nothing under it' if g > 30 else '%.0f cm over what is under it, %d pixels in the picture' % (100 * g, g * k)) + extra))
    for r, I in G.items():
        if r == rt: continue
        if hung(I): continue
        z = min(L[i].lo[2] for i in I); h = max(L[i].hi[2] for i in I) - z; ft = np.concatenate([L[i].foot for i in I if L[i].lo[2] < z + max(.02, .03 * h)]); low = min(I, key=lambda i: L[i].lo[2]); judge('HOVER', L[low].n, ft, {L[i].n for i in I}, ', group of %d things (%s)' % (len(I), top(L[low].o).name) if len(I) > 1 else '', h)
    for i in range(n):
        t = L[i]; s = t.hi - t.lo
        if find(i) != rt or big[i] or s[2] < .3 or re.search(r'(leaf|leaves|cloth|curtain|flag|wash|tail|mane|udder|chain|bell)', t.n, re.I): continue
        w = np.ptp(t.V[t.V[:, 2] < t.lo[2] + .12 * s[2]][:, :2], axis=0); stem = s[2] > 1. and w.max() < .4 * s[:2].max() and w.max() < 2. * w.min(); pillar = s[2] > 2.2 * s[:2].max() and s[:2].max() < 2. * s[:2].min() and s[2] > .5      # a tree, a street lamp; a column
        if not (stem or pillar or POST.search(t.n)): continue
        if any(L[j].tree().find_nearest(Vector(p), 2 * TOL[i])[0] is not None for j in np.nonzero(((LO[i] - .2 < HI) & (HI[i] + .2 > LO)).all(1))[0] if j != i for p in t.foot[::3]): continue      # its foot stands on, in or against something
        judge('NOBASE', t.n, t.foot, {t.n}, ' (%s)' % top(t.o).name)
F.sort(key=lambda x: -x['px']); _n = {}
for x in F: _n.setdefault((x['kind'], re.sub(r'[\d.]+$', '', x['a'])), []).append(x)
F = [dict(L[0], v=L[0]['v'] + (' | and %d more like it: %s' % (len(L) - 1, ' '.join(y['a'] for y in L[1:9])) if len(L) > 1 else '')) for L in _n.values()]      # one line for things of one kind
R.finish('GROUNDCHECK', F, tested, '%d still things, %d hover' % (tested, len(F)))
for x in F[:40]: print('  ', x['kind'], x['a'], 'f%d' % x['f'], x['v'])
for w in OKS: print('   WAIVED', json.dumps(w))
json.dump(dict(faults=F, tested=tested), open(next(x for x in sys.argv if x.endswith('.json')), 'w'), default=str); sys.stdout.flush(); os._exit(0)
