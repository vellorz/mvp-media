"""twohandcheck.py (track M, owner issue 16, Dec 21 22:46Z: one hand opens the box, the other puts the paper in; draft fault 16: oven doors swing by themselves).
Per frame, for every prop named in the contacts file (and what is given with --pair):
  UNHELD    the prop moves by itself: it turns or travels while no hand is on it (nearest painted hand > REACH head widths from its surface).
            After a push it may swing on for COAST frames, as a real door does. Frames where the prop is hidden are skipped
  SAMEHAND  one hand is planned on two props at the same time
  LIDALONE  --pair LID:PAPER: while the paper goes in, the other hand is not on the lid
  LETGO     --pair: the paper's hand leaves before half of the paper is hidden in the box (Rick 12 f417-477, one clip, read by eye)
  python bpyrun.py -- X.blend twohandcheck.py CONTACTS.json OUT.json [--pair S2_ironbox_lid:recipe_S20:S2_ironbox] [--also REGEX]     env REACH .3 COAST 8
"""
import bpy, sys, os, re, json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import beancard, kitrig, rigread, numpy as np; kitrig.adopt()
a = sys.argv[sys.argv.index('--') + 1:]; CJ, OUTJ = a[:2]
def arg(k, d=None): return a[a.index(k) + 1] if k in a else d
REACH, COAST = float(os.environ.get('REACH', .3)), int(os.environ.get('COAST', 8)); O = bpy.data.objects; sc = bpy.context.scene
ev = json.load(open(CJ)); ev = kitrig.full(ev.get('events', ev) if isinstance(ev, dict) else ev); ev = [e for e in ev if e.get('prop') and 'grab' in e]
FLY = rigread.flights(arg('--steps')); shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else dict(shots or {}); al = re.compile(arg('--also', '(?!x)x'))
P = {}
for e in ev:
    o = O.get(e['prop'])
    if o and not re.search(r'_btop|_head|_d_', o.name): P.setdefault((e['shot'], o.name), []).append(e)
for S in shots:
    for o in O:
        if o.type == 'MESH' and al.search(o.name): P.setdefault((S, o.name), [])
faults = []; rows = {}; _PC = {}
def painted_centre(o):          # the drawn mitten, not the card centre: its canvas is mostly empty
    if o.name not in _PC:
        im = beancard.image_of(o); vs = [v.co for v in o.data.vertices]; x0, x1 = min(v.x for v in vs), max(v.x for v in vs); z0, z1 = min(v.z for v in vs), max(v.z for v in vs); u = w = .5
        if im is not None:
            ys, xs = np.nonzero(beancard.raw(im)[:, :, 3] > .5)
            if len(xs): u, w = xs.mean() / im.size[0], ys.mean() / im.size[1]
        _PC[o.name] = Vector((x0 + (x1 - x0) * float(u), 0, z0 + (z1 - z0) * float(w)))
    return o.matrix_world @ _PC[o.name]
def hands(S):
    out = []
    for h in O:
        m = re.match(r'(%s_[^_]+)_h3(-?1)$' % S, h.name)
        if m: out.append((m.group(1), m.group(2), h, [x for x in h.children_recursive if x.type == 'MESH' and not x.name.endswith('_SHW')]))
    return out
def tree(o, dg): return [(m, BVHTree.FromObject(m, dg)) for m in [o] + list(o.children_recursive) if m.type == 'MESH' and not m.hide_render]
def dist(p, T): return min(((m.matrix_world @ r[0] - p).length for m, t in T if t for r in [t.find_nearest(m.matrix_world.inverted() @ p)] if r[0]), default=9.)
byshot = {}
for (S, n), es in P.items(): byshot.setdefault(S, {})[n] = es
pair = arg('--pair'); pair = pair.split(':') if pair else None; ptr = {}
for S, D in byshot.items():
    if S not in shots: print('  skip', S, 'not in this blend'); continue
    H = hands(S); prev = {}; hw = {}
    for c, *_ in H:
        fc = next((x for x in O[c].children_recursive if '_d_' in x.name and x.type == 'MESH'), None); hw[c] = fc.dimensions.x * 810 / 1024 if fc else .43
    last = {}
    for f in range(shots[S][0], shots[S][1]):
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get()
        hp = [(c, sd, painted_centre(next((x for x in ms if not x.hide_render), ms[0])) if ms else h.matrix_world.translation.copy()) for c, sd, h, ms in H if not O[c].hide_render]
        for n in D:
            o = O[n]
            if o.hide_render: prev.pop(n, None); continue
            bb = [o.matrix_world @ Vector(v) for v in o.bound_box]; q = prev.get(n); prev[n] = bb; mv = max((x - y).length for x, y in zip(bb, q)) if q else 0
            inp = pair and S in pair[1] and n in pair[:2]
            if mv < .004 and not inp: 
                T = None
                if not any(e['grab'] - 1 <= f <= e['release'] + 1 for e in D[n]): continue
            T = tree(o, dg); d = {(c, sd): dist(p, T) / hw[c] for c, sd, p in hp}; on = [k for k, v in d.items() if v <= REACH]
            if on: last[n] = f
            if inp: ptr.setdefault(f, {})[n] = on
            if mv >= .004:
                r = rows.setdefault(n, dict(shot=S, moved=0, alone=[])); r['moved'] += 1
                if not on and not rigread.flying(o, f, FLY) and not (n in last and f - last[n] <= COAST): r['alone'].append((f, round(min(d.values(), default=9), 2)))
        if pair and pair[1] in D and len(pair) > 2 and not O[pair[1]].hide_render:
            B = O[pair[2]]; bi = B.matrix_world.inverted(); lo = [min(v[i] for v in B.bound_box) for i in range(3)]; hi = [max(v[i] for v in B.bound_box) for i in range(3)]; pm = O[pair[1]]
            bb = [pm.matrix_world @ Vector(v) for v in pm.bound_box]; pts = [sum((bb[i] * w for i, w in zip(range(8), ws)), Vector()) for ws in [[1/8]*8]] + [bb[0].lerp(bb[6], t) for t in (.1, .3, .7, .9)] + [bb[1].lerp(bb[7], t) for t in (.1, .3, .7, .9)]
            ptr.setdefault(f, {})['in'] = sum(all(lo[i] - 1e-3 <= (bi @ p)[i] <= hi[i] + 1e-3 for i in range(3)) for p in pts) / len(pts)
for n, r in rows.items():
    if len(r['alone']) > 2: faults.append(dict(kind='UNHELD', prop=n, what='%s moves by itself on %d of %d moving frames (f%d-%d, nearest hand %.1f HW)' % (n, len(r['alone']), r['moved'], r['alone'][0][0], r['alone'][-1][0], max(x[1] for x in r['alone']))))
for i, e in enumerate(ev):
    for g in ev[i + 1:]:
        if e['char'] == g['char'] and e['hand'] == g['hand'] and e['prop'] != g['prop'] and min(e['release'], g['release']) - max(e['grab'], g['grab']) > 2:
            faults.append(dict(kind='SAMEHAND', prop=g['prop'], what='%s %s is on %s and %s at once' % (e['char'], e['hand'], e['prop'], g['prop'])))
if pair:
    F = sorted(f for f in ptr if 'in' in ptr[f]); go = [f for f in F if 0 < ptr[f]['in']]
    if not go: faults.append(dict(kind='NOTIN', prop=pair[1], what='the paper never goes into the box while visible'))
    else:
        g0 = go[0]; half = next((f for f in F if ptr[f]['in'] >= .5), None); hold = [f for f in F if g0 - 6 <= f <= (half or go[-1])]
        nolid = [f for f in hold if not set(ptr[f].get(pair[0], [])) - set(ptr[f].get(pair[1], []))]
        nopap = [f for f in hold if not ptr[f].get(pair[1])]
        if len(nolid) > 2: faults.append(dict(kind='LIDALONE', prop=pair[0], what='no second hand on the lid on %d of %d frames while the paper goes in (f%d-%d)' % (len(nolid), len(hold), hold[0], hold[-1])))
        if len(nopap) > 1 or not half: faults.append(dict(kind='LETGO', prop=pair[1], what='paper half in at %s, its hand off it on %d frames before that' % (half, len(nopap))))
print('TWOHAND', 'FAIL' if faults else 'OK' if rows or pair else 'NOTHING MOVED', len(rows), 'moving props')
for x in faults: print('  ', x['kind'], x['what'])
json.dump(dict(faults=faults, rows=rows), open(OUTJ, 'w'), indent=1)
