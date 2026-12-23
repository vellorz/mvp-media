"""propclip.py -- OUT.json [--contacts C.json] : props go through nothing (issue rows 57 and 58; owner Dec 22 19:13Z, 1:02: "the tray clips through the desk", "the egg clips through an
object on the table", "the other tray clips into the roller", "the spoon on the back wall collides with the other items", "hands clip through the muffins").
Real mesh overlap: points spread over each surface are tested for lying inside the other mesh, and how deep. Everything that moves is tested on every frame, the rest once.
  PROPCLIP  a loose thing is deeper than DEPTH (6 mm, or a quarter of the thinner thing if that is less) in another thing or in furniture
  CROWDED   two different things hang on the wall so close that they cover each other for the camera, or touch
  HANDIN    a painted hand is deeper than FINGER (5 mm) inside a thing; 15 mm for the thing it holds by its contacts event (kind press is not holding)
  ARMIN     the arm itself runs through a thing, deeper than FINGER (the last tenth before the hand is not counted)
A lying thing sunk in a wall, floor, table leg or bracket is a NOTE (nobody sees it as a rule), not a fault. Not tested against each other: a door and its frame, a key and its lock (insertcheck), parts of one thing (parent and child, jar and jar_cork), two pieces of architecture, and a thing the set was built around: list those in the scene
property clip_ok = [{"a": .., "b": .., "who": .., "frames": .., "why": ..}]; an entry without all five is ignored. Only things in the picture count.
Limits by eye; it cannot run on a Rick video. Result line: PROPCLIP OK / FAIL / NOT RUN."""
import bpy, re, sys, os, json
import numpy as np
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rigread as rr
DEPTH, FINGER = float(os.environ.get('DEPTH', .006)), float(os.environ.get('FINGER', .005))
SKIP = re.compile(r'^fx_|_SHW$|motes|steam|smoke|flame|glow|halo|beam$|sunbeam|sky|cloud|river|embers|bubble|shadow|dust|glass|pane|cavity|keyhole|win_hole|contact$|^flower|balflower|clump|yolk|shell[AB]?_|_fill$|coin\d|cloth|_felt|^RK_|lawn|potplant|nleaves|_count\d|_gap|_LS', re.I); HANG = re.compile(r'pan(\.|$)|paddle|spoon|ladle|hang|copper|poster|frame|sign|board|sieve|whisk', re.I)
def stem(n): return re.sub(r'\.\d+$', '', n)
def pts(o, n=160):
    """points spread over the surface of a mesh, in its own space"""
    me = o.data; me.calc_loop_triangles(); T = np.array([t.vertices[:] for t in me.loop_triangles]); V = np.array([v.co[:] for v in me.vertices])
    if not len(T): return V
    A = V[T]; w = np.linalg.norm(np.cross(A[:, 1] - A[:, 0], A[:, 2] - A[:, 0]), axis=1); r = np.random.default_rng(1); k = r.choice(len(T), n, p=w / w.sum()) if w.sum() > 0 else np.zeros(n, int); u = np.sort(r.random((n, 2)), axis=1)
    return np.r_[V[:: max(len(V) // 200, 1)], A[k, 0] * u[:, :1] + A[k, 1] * (u[:, 1:] - u[:, :1]) + A[k, 2] * (1 - u[:, 1:])]
def inside(b, p):
    """depth of a point inside a closed mesh in its own space, 0 = outside. A ray must cross the surface an odd number of times, in two of three directions"""
    n = 0
    for d in (Vector((.31, .17, .94)), Vector((-.77, .61, .19)), Vector((.12, -.93, -.35))):
        q, c = Vector(p), 0
        for _ in range(40):
            h = b.ray_cast(q, d)
            if h[0] is None: break
            c += 1; q = h[0] + d * 1e-5
        n += c % 2
    return b.find_nearest(p)[3] if n >= 2 else 0.
def main():
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; out = next(x for x in a if x.endswith('.json')); ev = rr.events(a[a.index('--contacts') + 1]) if '--contacts' in a else rr.events_in()
    sc = bpy.context.scene; ok_ = sc.get('clip_ok'); ok_ = json.loads(ok_) if isinstance(ok_, str) else []; OK = [(x['a'], x['b']) for x in ok_ if all(x.get(k) for k in ('a', 'b', 'who', 'frames', 'why'))]; f0, f1 = sc.frame_start, sc.frame_end
    names = rr.people()[0]; ppl = tuple(n + '_' for n in names) + tuple(o.name + '_' for o in bpy.data.objects if o.get('kind') and o.type == 'EMPTY')
    L = [o for o in bpy.data.objects if o.type == 'MESH' and rr.ever(o) and len(o.data.vertices) > 6 and len(o.data.polygons) > 3 and not SKIP.search(o.name) and not (ppl and o.name.startswith(ppl)) and rr.solid(o)]
    sc.frame_set(f0); M0 = {o.name: o.matrix_world.copy() for o in L}; mv, vis, box = set(), {}, {}; frames = list(range(f0, f1 + 1)); WM = {o.name: {} for o in L}; HID = {}
    for f in frames:
        sc.frame_set(f); cam = sc.camera; Q = np.array(cam.matrix_world.normalized().inverted()); fr = np.array([v[:] for v in cam.data.view_frame(scene=sc)]); kx, ky = np.abs(fr[:, 0]).max() / abs(fr[0, 2]), np.abs(fr[:, 1]).max() / abs(fr[0, 2])
        for o in L:
            if o.name not in mv and o.matrix_world != M0[o.name] and any(abs(x - y) > 1e-4 for r, s in zip(o.matrix_world, M0[o.name]) for x, y in zip(r, s)): mv.add(o.name)
        for o in L:
            WM[o.name][f] = np.array(o.matrix_world) if o.name in mv or f == f0 else None
            if not rr.shown(o): HID.setdefault(o.name, set()).add(f)
            if f % 6 == 0 or f == f0 or o.name in mv:
                M = np.array(o.matrix_world); c = Q[:3, :3] @ (M[:3, :3] @ np.array(o.bound_box).mean(0) + M[:3, 3]) + Q[:3, 3]; r = max(o.dimensions) / 2
                if c[2] < 0 and abs(c[0]) - r < -kx * c[2] and abs(c[1]) - r < -ky * c[2]: vis.setdefault(o.name, set()).add(f)
    L = [o for o in L if o.name in vis]; big = {o.name: max(o.dimensions) > .8 or bool(re.search(r'wall|floor|ceil|shelf|bracket|counter|table|door|step|curb|pavement|street|rail|hook|jamb|lintel|sill|base|hearth|oven_|stand|post|beam', o.name)) and not re.search('tray|rollingpin|table_flour', o.name) for o in L}
    UP = {}
    for o in L:
        q, UP[o.name] = o.parent, set()
        while q: UP[o.name].add(q.name); q = q.parent
    def parts(o, p):
        x, y = stem(o.name).replace('tartspots_', ''), stem(p.name).replace('tartspots_', '')
        if o.name in UP[p.name] or p.name in UP[o.name]: return True
        if re.sub(r'_(cup|top|shell|filling)$', '', x) == re.sub(r'_(cup|top|shell|filling)$', '', y) != min(x, y, key=len) or re.search('^pot|_pot', x) and 'plant' in y or re.search('^pot|_pot', y) and 'plant' in x: return True      # a tart's two halves, a plant in its pot
        if o.parent and o.parent == p.parent and not re.search(r'SETROOT', o.parent.name): return True
        return x != y and (x.startswith(y + '_') or y.startswith(x + '_') or x.rsplit('_', 1)[0] == y.rsplit('_', 1)[0] and x.count('_') >= 2 and y.count('_') >= 2 and not re.search('tray|tin_|table', x))
    PT = {o.name: pts(o) for o in L}; TH = {o.name: min(o.dimensions) for o in L}; O = {o.name: o for o in L}
    def world(n, f): M = WM[n][f]; return M if M is not None else np.array(M0[n])
    def aabb(n, M): c = np.array(O[n].bound_box) @ M[:3, :3].T + M[:3, 3]; return c.min(0), c.max(0)
    def depth(x, y, Mx, My):
        """deepest point of x in y or y in x, in world units"""
        best, at = 0., None
        for p, q, Mp, Mq in ((x, y, Mx, My), (y, x, My, Mx)):
            I = np.linalg.inv(Mq); lo, hi = aabb(q, Mq); W = PT[p] @ Mp[:3, :3].T + Mp[:3, 3]; W = W[(W > lo).all(1) & (W < hi).all(1)]; s = np.linalg.norm(Mq[:3, 0])
            for w in W:
                d = inside(rr.solid(O[q]), Vector(I[:3, :3] @ w + I[:3, 3])) * s
                if d > best: best, at = d, w
        return best, at
    bad, tested = {}, 0
    ARCH, DOOR, LOCK = re.compile(r'wall|floor|ceil|bracket|_leg|skirt|bld|_pil|_base$|gf_|bal_|win_|shop_step|jamb|lintel|frame|beam|pavement|street|curb|coping|bollard|firebox|^gt_', re.I), re.compile(r'door|leaf|gate|strap|hinge|rivet', re.I), re.compile(r'lock|strap|plate|door|leaf', re.I)
    def free(x, y):
        """pairs that belong together: a door in its frame, a key in its lock (insertcheck tests that), a chain through the thing that hangs on it"""
        if any(re.search(r'chain|cord|string|ring$', p) and y_ in mv for p, y_ in ((x, x), (y, y))): return True      # a link runs through its key
        if all(re.match('gt_|GATE_', n) for n in (x, y)): return True      # the gate's own stones and leaves
        return any(DOOR.search(p) and re.search(r'wall|frame|jamb|lintel|floor|post', q, re.I) or re.search(r'key_|_key', p) and LOCK.search(q) for p, q in ((x, y), (y, x)))
    def root(n):
        o = O[n]
        while o.parent and not re.search('SETROOT', o.parent.name): o = o.parent
        return o.name
    def lim(x, y): return .015 if 'pov_hand' in x + y else min(DEPTH, .25 * min(TH[x], TH[y]) if min(TH[x], TH[y]) > .004 else DEPTH)
    def rec(k, x, y, f, d): bad.setdefault((k, x, y), {})[f] = d
    N = sorted(O); st_ = [n for n in N if n not in mv]; mo = [n for n in N if n in mv]; B0 = {n: aabb(n, np.array(M0[n])) for n in N}
    waived = lambda x, y: any(re.fullmatch(p, x) and re.fullmatch(q, y) or re.fullmatch(p, y) and re.fullmatch(q, x) for p, q in OK)
    touch = lambda a, b, m=0.: (a[0] < b[1] + m).all() and (b[0] < a[1] + m).all()
    for i, x in enumerate(st_):
        for y in st_[i + 1:]:
            if big[x] and big[y] or not touch(B0[x], B0[y]) or parts(O[x], O[y]) or waived(x, y) or free(x, y): continue
            tested += 1; d, _ = depth(x, y, np.array(M0[x]), np.array(M0[y])); v = sorted(vis[x] & vis[y])
            if d > lim(x, y) and v: rec('NOTE sunk in the building' if ARCH.search(x) or ARCH.search(y) else 'PROPCLIP', x, y, v[0], d)
    FI = {f: i for i, f in enumerate(frames)}; BX = {n: np.array([aabb(n, world(n, f)) for f in frames]) for n in mo}
    boxes = lambda f: np.array([BX[n][FI[f]] if n in mv else B0[n] for n in N])
    for x in mo:
        for y in N:
            if x == y or (y in mv and y < x): continue
            p, q = BX[x], BX[y] if y in mv else np.array(B0[y])[None]; near = np.nonzero((p[:, 0] < q[:, 1]).all(1) & (q[:, 0] < p[:, 1]).all(1))[0]
            if not len(near) or parts(O[x], O[y]) or waived(x, y) or free(x, y): continue
            for f in (frames[i] for i in near):
                if f not in vis[x] or f in HID.get(x, ()) or f in HID.get(y, ()): continue
                tested += 1; d, _ = depth(x, y, world(x, f), world(y, f))
                if d > lim(x, y): rec('PROPCLIP', x, y, f, d)
    H = [n for n in st_ if HANG.search(n) and not big[n] or re.search('paddle_(blade|handle)', n)]; f = frames[len(frames) // 3]
    for i, x in enumerate(H):
        for y in H[i + 1:]:
            if parts(O[x], O[y]) or stem(x).rsplit('_', 1)[0] == stem(y).rsplit('_', 1)[0] and 'paddle' in x or waived(x, y): continue
            p, q = B0[x], B0[y]; g = np.maximum(p[0], q[0]) - np.minimum(p[1], q[1]); ax = np.argsort(np.maximum(p[1] - p[0], q[1] - q[0]))[1:]      # the two axes along the wall
            if g.max() < .12 and g[ax].max() < 0: tested += 1; rec('CROWDED', x, y, min(vis[x]), float(-g[ax].max()))
    held = lambda n, k, y, f: any(e.get('char') == n and k.endswith('_' + str(e.get('hand'))) and e.get('kind') not in ('press', 'push', 'drop') and e.get('grab', 1e9) <= f <= e.get('release', -1) and (str(e.get('prop')) in (y, root(y)) or stem(root(y)).startswith(stem(str(e.get('prop'))).rsplit('_', 1)[0])) for e in ev)
    hands = {n: [o for o in bpy.data.objects[n].children_recursive if o.type == 'MESH' and re.search(r'_h3-?1_hand', o.name) and '_SHW' not in o.name] for n in names}
    for f in frames:
        if not any(hands.values()): break
        sc.frame_set(f); BB = boxes(f); at = lambda lo, hi: [N[i] for i in np.nonzero((lo < BB[:, 1]).all(1) & (BB[:, 0] < hi).all(1))[0]]
        dg = bpy.context.evaluated_depsgraph_get()
        for n in names:
            for sd in ('1', '-1'):
                o = bpy.data.objects.get('%s_n3%s' % (n, sd)); t = rr.tube(o, dg) if o and rr.shown(o) else None
                if t is None: continue
                P = t[len(t) // 4: int(len(t) * .9):2].reshape(-1, 3); lo, hi = P.min(0), P.max(0)
                if not rr.inframe(P, sc.camera).any(): continue
                for y in at(lo, hi):
                    b = aabb(y, world(y, f)) if y in mv else B0[y]
                    if f in HID.get(y, ()) or not touch((lo, hi), b) or waived('%s_h3%s' % (n, sd), y): continue
                    My = world(y, f); I = np.linalg.inv(My); s = np.linalg.norm(My[:3, 0]); W = P[(P > b[0]).all(1) & (P < b[1]).all(1)]; d = max([inside(rr.solid(O[y]), Vector(I[:3, :3] @ w + I[:3, 3])) * s for w in W] or [0.]); tested += 1
                    if d > (.03 if held(n, '_h3' + sd, y, f) else .02 if y in mv else FINGER): rec('ARMIN', '%s_h3%s' % (n, sd), y, f, d)
            for h in hands[n]:
                if not rr.shown(h): continue
                C = rr.Card(h)
                if C.A is None: continue
                P = C.points(11); lo, hi = P.min(0), P.max(0)
                if not rr.inframe(P, sc.camera).any(): continue
                for y in at(lo, hi):
                    b = aabb(y, world(y, f)) if y in mv else B0[y]
                    if f in HID.get(y, ()) or not touch((lo, hi), b) or waived(h.name, y): continue
                    My = world(y, f); I = np.linalg.inv(My); s = np.linalg.norm(My[:3, 0]); d = max([inside(rr.solid(O[y]), Vector(I[:3, :3] @ w + I[:3, 3])) * s for w in P[(P > b[0]).all(1) & (P < b[1]).all(1)]] or [0.]); tested += 1
                    k = re.sub(r'_hand.*', '', h.name)
                    if d > (.015 if held(n, k, y, f) else .01 if y in mv else FINGER): rec('HANDIN', k, y, f, d)
    G = {}
    for (k, x, y), F in bad.items():
        if k == 'PROPCLIP' and x in mv or k in ('HANDIN', 'ARMIN'):
            F = {f: d for f, d in F.items() if f - 1 in F or f + 1 in F}
        if F: g = G.setdefault((k, stem(root(x)) if x in O else x, stem(root(y))), dict(F={}, n=set())); g['n'].add((x, y)); [g['F'].__setitem__(f, max(d, g['F'].get(f, 0))) for f, d in F.items()]
    rows = [dict(kind=k, a=x, b=y, frames=sorted(g['F']), worst_mm=round(max(g['F'].values()) * 1000, 1), at=max(g['F'], key=g['F'].get), pairs=sorted(g['n'])[:12], moving=any(p[0] in mv or p[1] in mv for p in g['n'])) for (k, x, y), g in sorted(G.items())]
    note = [r for r in rows if r['kind'].startswith('NOTE')]; allr, rows = rows, [r for r in rows if not r['kind'].startswith('NOTE')]
    for r in sorted(allr, key=lambda r: (r['kind'].startswith('NOTE'), r['kind'], -r['worst_mm'])): print('  ', r['kind'], ' & '.join(r['pairs'][0]) + (' +%d pairs' % (len(r['pairs']) - 1) if len(r['pairs']) > 1 else ''), rr.spans(r['frames']) if r['moving'] or r['kind'] in ('HANDIN', 'ARMIN') else 'lying there', '%.0f mm at f%d' % (r['worst_mm'], r['at']))
    for x in ok_: print('   WAIVED' if all(x.get(k) for k in ('a', 'b', 'who', 'frames', 'why')) else '   BAD WAIVER (needs a, b, who, frames, why)', json.dumps(x))
    st = rr.finish('PROPCLIP', rows, tested, '%d things in the picture, %d move, %d tests, %d faults' % (len(O), len(mo), tested, len(rows))); json.dump(dict(state=st, faults=rows, notes=note), open(out, 'w'), indent=1); sys.stdout.flush(); os._exit(1 if st == 'FAIL' else 0)
main()
