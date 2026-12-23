"""setpair.py -- OUT.json : parts of the set through each other (owner Dec 23 21:05Z: "the open pane clips through the flowers"; Lisbon 0:54 "the lamp collides with the store's blue sign").
setclip compares things of different families and leaves out all that hangs on one parent (a whole street is one family), so pane and flower box, lamp and awning were never compared.
Here every part gets a kind by its name or its parent's: leaf (window leaf, shutter, door), lamp, sign (sign, awning, banner), plant (flowers, bush, tree, leaves), box (barrel, crate, bench, table, cart), line (rope, washing).
Two parts of DIFFERENT kinds may touch, but not cross: CROSS = their surfaces cut through each other for more than DEEP (3 cm) and the camera sees the place where they cross.
Not looked at: two parts of one kind (leaves in leaves), a lamp and its own arm, a thing and the wall it is built into. Things on one wire, one shelf: waiver scene property pair_ok = [{"a","b","why","crop"}] (beginnings of names).
Result line: SETPAIR OK / FAIL / NOT RUN."""
import bpy, sys, os, re, json, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kitrig, rigread as R
kitrig.adopt(); sc = bpy.context.scene; DEEP, LOOKS = .03, 6
KIND = [('leaf', r'(^|_)(leaf(\.\d+)?$|LEAF|win_shutter|shutters?|casement|doorleaf|door_?leaf|pane_open)'), ('lamp', r'(lamp|lantern|lpost|lglass)'), ('sign', r'(sign|awning|banner|valance|plate_|placard)'), ('plant', r'(flower|fbox|WBOX|bush|tree|clump|leaves|ivy|vine|geran|petal|plant|(^|_)ft(\.|$))'), ('box', r'(barrel|crate|bench|table|cart|chair|stall|trunk)'), ('line', r'(^|_)(rope|wash|line|string|bunting)')]
SKIP = re.compile(r'(_SHW|SHWL|contact\d|cloud|smoke|puff|shadow|sky|glow|halo|spark|steam|star|dust|flame|light_|beam|smear|fx_|FX_|HOME$|SETROOT)', re.I)
OKS = [w for w in json.loads(sc.get('pair_ok', '[]')) if w.get('a') and w.get('b') and w.get('why')]
def top(o):
    while o.parent: o = o.parent
    return o
def fam(o):
    """a window box of flowers is an fbox with its blobs under a big parent: the nearest named brother decides"""
    for k, rx in KIND:
        if re.search(rx, o.name): return k
    for k, rx in KIND:
        if re.search(rx, top(o).name) and not SKIP.search(top(o).name): return k
    return None
F, tested, HIT = [], 0, {}
for S, (f0, f1) in (R.shots() or {'S': (sc.frame_start, sc.frame_end + 1)}).items():
    a, b = max(f0, sc.frame_start), min(f1, sc.frame_end + 1)
    if b <= a: continue
    NM = tuple(c.name for c in R.chars(S)) or ('\0',); boxes = [o for o in sc.objects if re.match(r'(.*_)?fbox', o.name) and o.type == 'MESH']; L = []
    for o in sc.objects:
        if o.type not in ('MESH', 'CURVE') or not R.ever(o) or not o.visible_camera or SKIP.search(o.name) or o.name.startswith(NM) or top(o).name.startswith(NM): continue
        k = fam(o)
        if k is None and o.name.startswith('blob') and any((o.matrix_world.translation - x.matrix_world.translation).length < .9 and o.parent == x.parent for x in boxes): k = 'plant'      # videokit flowers are blobs beside their box
        if k: L.append((o, k))
    tested += len(L)
    for f in sorted({int(x) for x in np.linspace(a, b - 1, LOOKS)}):
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); cam = sc.camera; C = cam.matrix_world.translation.copy(); G = []
        for o, k in L:
            if not R.shown(o): continue
            w = np.array([o.matrix_world @ Vector(c) for c in o.bound_box])
            if not R.inframe(np.concatenate([w, w.mean(0)[None]]), cam).any(): continue
            G.append([o, k, w.min(0), w.max(0), None])
        def geo(g):
            if g[4] is None:
                e = g[0].evaluated_get(dg); me = e.to_mesh(); M = np.array(g[0].matrix_world); V = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]; T = [p.vertices[:] for p in me.polygons]; e.to_mesh_clear(); g[4] = (V, T, BVHTree.FromPolygons([tuple(v) for v in V], T) if T else None)
            return g[4]
        for i in range(len(G)):
            for j in range(i + 1, len(G)):
                x, y = G[i], G[j]
                if x[1] == y[1] or (x[2] > y[3]).any() or (y[2] > x[3]).any(): continue
                X, Y = geo(x), geo(y); tested += 1
                if not X[2] or not Y[2]: continue
                ov = X[2].overlap(Y[2])
                if not ov: continue
                P = np.array([X[0][list(X[1][p])].mean(0) for p, _ in ov] + [Y[0][list(Y[1][q])].mean(0) for _, q in ov]); lo, hi = np.maximum(x[2], y[2]), np.minimum(x[3], y[3]); P = np.clip(P, lo, hi); P = np.unique(P.round(3), axis=0)
                if (hi - lo).max() < DEEP or np.sort(hi - lo)[1] < DEEP * .5: continue
                # how far one goes in: the smaller of what sticks out on both sides
                P = P[:: max(1, len(P) // 24)]; P = P[R.inframe(P, cam)]; seen = 0
                for p in P:
                    d = Vector(p) - C; h = sc.ray_cast(dg, C, d.normalized(), distance=max(.01, d.length - .03)); n = 0
                    while h[0] and (h[4].hide_render or '_SHW' in h[4].name) and n < 8: h = sc.ray_cast(dg, h[1] + d.normalized() * 1e-3, d.normalized(), distance=max(.001, (Vector(p) - h[1]).length - .03)); n += 1
                    seen += not h[0]
                if seen >= 1: HIT.setdefault((x[1], y[1], x[0].name, y[0].name), []).append((f, float(np.sort(hi - lo)[1])))
stem = lambda s: re.sub(r'[\d.]+$', '', s); GR = {}
for (k1, k2, n1, n2), L in HIT.items():
    if any(n1.startswith(w[i]) and n2.startswith(w[j]) for w in OKS for i, j in ('ab', 'ba')): continue
    GR.setdefault((k1, k2, stem(n1), stem(n2)), []).append((n1, n2, sorted({f for f, _ in L}), max(d for _, d in L)))
for (k1, k2, *_), L in GR.items(): m = max(L, key=lambda x: x[3]); F.append(dict(kind='CROSS', what='%s in %s' % (k1, k2), a=m[0], b=m[1], frames=sorted({f for x in L for f in x[2]}), cm=round(100 * m[3], 1), n=len(L)))
F.sort(key=lambda x: -x['cm']); R.finish('SETPAIR', F, tested, '%d parts and pairs looked at, %d faults' % (tested, len(F)))
for x in F: print('  ', x['kind'], x['what'], x['a'], '<>', x['b'], 'f%d-%d' % (x['frames'][0], x['frames'][-1]), '%.0f cm' % x['cm'], '(%d alike)' % x['n'] if x['n'] > 1 else '')
for w in OKS: print('   WAIVED', json.dumps(w))
json.dump(dict(faults=F, tested=tested), open(next(x for x in sys.argv if x.endswith('.json')), 'w'), default=str); sys.stdout.flush(); os._exit(0)
