"""hemorder.py: the openings the legs come out of stay the same for a whole shot (owner Dec 22 20:47Z, man in green at 0:34).
Cause of that fault: walking legs (_wleg / _actleg tubes) sit in the SAME depth as the flat torso card, so the tube pokes through the coat on some
frames; at the end of the step they are swapped for the painted leg card, which lies behind the coat, and the stubs vanish in one frame.
Rick (20 shots, 7 videos, LEG_AND_LIMB_RULES.md): walkers behind the coat in 5 of 6 walks; standing people both ways, and he sometimes switches inside a shot; seated
people with raised thighs over the coat. Our rule (owner, stricter than Rick): ONE state per person per shot, never a change.
Every frame, every visible leg, seen from the shot camera, only where the leg lies over PAINTED torso pixels:
  OVER    leg surface in front of the coat (a dark stub on the coat)
  THIN    behind the coat by less than MARGIN m (flickers with the camera)
  FLIP    the state changes between two neighbouring frames of one person
  ROOTJMP the two leg roots jump more than JUMP head widths against the coat between two frames (a swap of leg rigs that does not line up)
--fix pushes the hip end of tube legs (first two control points), or a whole leg card, straight away from the camera by ONE amount per leg and
visible run. The picture position does not change, the feet are not touched. ROOTJMP is not fixed here (hipfix.py / the builder's step).
Seated on purpose with legs over the coat: scene property leg_state = {"S05_monk": "over"}; then hidden legs are the fault and --fix leaves it alone.
  python bpyrun.py -- X.blend hemorder.py OUT.json [--chars A,B] [--fix OUT.blend]      env MARGIN .004  JUMP .08  STUB .015 (HW, smaller is not seen)"""
import bpy, sys, os, re, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import beancard
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; OUTJ = a[0]
def arg(k, d=None): return a[a.index(k) + 1] if k in a else d
FIX, ONLY = arg('--fix'), set(filter(None, (arg('--chars', '') or '').split(',')))
MARGIN, JUMP, STUB = (float(os.environ.get(k, d)) for k, d in (('MARGIN', .004), ('JUMP', .08), ('STUB', .015)))
O = bpy.data.objects; sc = bpy.context.scene; F0, F1 = sc.frame_start, sc.frame_end
WANT = sc.get('leg_state') or {}; WANT = json.loads(WANT) if isinstance(WANT, str) else dict(WANT)
TORSO = re.compile(r'_btop(_q\w+|_y[+-]?\d+)?$'); CAMS = sorted([k for k in sc.timeline_markers if k.camera], key=lambda k: -k.frame)
def camof(f): return next((k.camera for k in CAMS if k.frame <= f), sc.camera)
def hw_of(kids):
    fc = next((o for o in kids if '_d_' in o.name and o.type == 'MESH'), None); return fc.dimensions.x * 810 / 1024 if fc else .43
_B, _L = {}, {}
def grid(o):
    V = np.array([v.co for v in (o.data.shape_keys.reference_key.data if o.data.shape_keys else o.data.vertices)]); lo, hi = V.min(0), V.max(0); ax = np.argsort(-(hi - lo))
    return lo, hi, 0 if 0 in ax[:2] else ax[1], 2 if 2 in ax[:2] else ax[1]
def bean(o, HW):
    if o.name not in _B: _B[o.name] = beancard.bean(o, HW)[0]
    return _B[o.name]
def cardpts(o):
    """painted points of a leg card (upper 40 %), as positions inside the quad"""
    if o.name not in _L:
        A = beancard.raw(beancard.image_of(o))[:, :, 3] > .5; h, w = A.shape; ys, xs = np.nonzero(A); k = ys > ys.max() - .4 * (ys.max() - ys.min()); s = max(1, k.sum() // 1500)
        _L[o.name] = (xs[k][::s] / (w - 1), ys[k][::s] / (h - 1))
    return _L[o.name]
def points(o, dg):
    if o.type == 'CURVE':
        e = o.evaluated_get(dg); m = e.to_mesh(); n = len(m.vertices); P = np.empty(n * 3); m.vertices.foreach_get('co', P); P = P.reshape(-1, 3); e.to_mesh_clear()
    else:
        lo, hi, iu, iv = grid(o); u, v = cardpts(o); e = o.evaluated_get(dg); m = e.to_mesh(); V = np.array([q.co for q in m.vertices]); e.to_mesh_clear()
        P = np.tile((lo + hi) / 2, (len(u), 1)); P[:, iu] = lo[iu] + u * (hi[iu] - lo[iu]); P[:, iv] = lo[iv] + v * (hi[iv] - lo[iv])
    M = np.array(o.matrix_world); return P @ M[:3, :3].T + M[:3, 3]
def over(t, A, P, cp, fw, HW):
    """for the leg points that lie on painted coat: metres behind the coat along the view (negative = in front), and the coat column / row of each"""
    lo, hi, iu, iv = grid(t); M = np.array(t.matrix_world); I = np.linalg.inv(M); n = M[:3, :3] @ np.eye(3)[3 - iu - iv]; c = M[:3, :3] @ ((lo + hi) / 2) + M[:3, 3]
    D = P - cp; k = (c - cp) @ n / (D @ n); X = cp + D * k[:, None]; Lc = X @ I[:3, :3].T + I[:3, 3]; h, w = A.shape
    col = np.round((Lc[:, iu] - lo[iu]) / (hi[iu] - lo[iu]) * (w - 1)).astype(int); row = np.round((Lc[:, iv] - lo[iv]) / (hi[iv] - lo[iv]) * (h - 1)).astype(int)
    ok = (col >= 0) & (col < w) & (row >= 0) & (row < h); on = np.zeros(len(P), bool); on[ok] = A[row[ok], col[ok]]
    return (1 - k) * (D @ fw), on, col / w * t.dimensions.x / HW, row
chars = [o for o in O if o.type == 'EMPTY' and not o.name.endswith('_SHW') and O.get(o.name + '_whole') and O.get(o.name + '_lean') and (not ONLY or o.name in ONLY)]
def scan():
    R = {}
    KID = {c.name: [o for o in c.children_recursive if '_SHW' not in o.name] for c in chars}
    LEG = {c.name: [o for o in O if '_SHW' not in o.name and o.type in ('CURVE', 'MESH') and re.match(re.escape(c.name) + r'(_\w*leg[+-]1(\.\d+)?|_body_blegs\w*)$', o.name)] for c in chars}
    HWS = {c.name: hw_of(KID[c.name]) for c in chars}
    for f in range(F0, F1 + 1):
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); cam = camof(f); cp = np.array(cam.matrix_world.translation); fw = -np.array(cam.matrix_world.to_3x3().col[2])
        for c in chars:
            if c.hide_render: continue
            t = next((o for o in KID[c.name] if TORSO.search(o.name) and not o.hide_render), None)
            if not t: continue
            HW = HWS[c.name]; A = bean(t, HW)
            if A is None: continue
            legs = {}
            for o in LEG[c.name]:
                if o.hide_render: continue
                P = points(o, dg); d, on, x, row = over(t, A, P, cp, fw, HW)
                if not on.any(): continue
                front = on & (d < 0); ht = (np.ptp(row[front]) if front.sum() > 1 else 0) / A.shape[0] * t.dimensions.z / HW
                top = on & (row <= row[on].min() + .03 * HW / t.dimensions.z * A.shape[0]); xs = np.sort(x[top]); g = np.diff(xs)      # where the leg crosses the hem
                roots = [float(xs[:g.argmax() + 1].mean()), float(xs[g.argmax() + 1:].mean())] if o.type == 'MESH' and len(g) and g.max() > .08 else [float(xs.mean())]
                legs[o.name] = (float(d[on].min()), float(ht), roots, t.name)
            if legs: R.setdefault(c.name, {})[f] = legs
    return R
def judge(R):
    bad = []; rng = lambda L: 'f%d-%d (%d)' % (L[0], L[-1], len(L))
    for ch, F in R.items():
        want = WANT.get(ch, 'hidden'); st = {f: 'over' if max(v[1] for v in L.values()) > STUB else 'hidden' for f, L in F.items()}
        w = [f for f in F if st[f] != want]
        if w: bad.append(('OVER' if want == 'hidden' else 'HIDDEN', ch, rng(w)))
        if want == 'hidden':
            q = [f for f, L in F.items() if min(v[0] for v in L.values()) < MARGIN and st[f] == 'hidden']
            if q: bad.append(('THIN', ch, rng(q)))
        fl = [f for f in F if f - 1 in F and camof(f) == camof(f - 1) and st[f] != st[f - 1]]
        if fl: bad.append(('FLIP', ch, 'f' + ', f'.join(map(str, fl))))
        for f in F:
            if f - 1 in F and camof(f) == camof(f - 1):
                p, q = (sorted(x for v in F[g].values() for x in v[2]) for g in (f - 1, f)); tp, tq = (next(iter(F[g].values()))[3] for g in (f - 1, f))
                if len(p) == len(q) == 2 and tp == tq:
                    j = max(abs(x - y) for x, y in zip(p, q))
                    if j > JUMP: bad.append(('ROOTJMP', ch, 'f%d %.2f HW' % (f, j)))
    return bad
R = scan(); bad = judge(R)
def show(tag, bad):
    print('HEMORDER%s %s %d people | faults %d' % (tag, 'OK' if not bad else 'FAIL', len(R), len(bad)))
    for b in bad: print('  ', *b)
show('', bad); res = dict(faults=bad, frames={c: {f: {k: [round(v[0], 4), round(v[1], 3), [round(x, 3) for x in v[2]]] for k, v in L.items()} for f, L in F.items()} for c, F in R.items()})
if FIX:
    for _ in range(4):
        need = {}
        for ch, F in R.items():
            if WANT.get(ch) == 'over': continue
            for f, L in F.items():
                for nm, v in L.items():
                    if v[0] < MARGIN: need.setdefault(nm, []).append((f, MARGIN - v[0]))
        if not need: break
        for nm, L in need.items():
            o = O[nm]; push = max(d for _, d in L) * 1.15 + .002; vis = []
            for f in range(F0, F1 + 1):
                sc.frame_set(f)
                if not o.hide_render: vis.append(f)
            K = []
            for f in vis:
                sc.frame_set(f); cp = camof(f).matrix_world.translation; fw = -camof(f).matrix_world.to_3x3().col[2]; I = o.matrix_world.inverted()
                if o.type == 'CURVE':
                    s = o.data.splines[0]; pts = s.points if len(s.points) else s.bezier_points
                    for i, k in ((0, 1.), (1, .6 if len(pts) < 4 else 1.)):
                        W = o.matrix_world @ Vector(pts[i].co[:3]); d = W - cp; K.append((f, i, I @ (W + d * (push * k / d.dot(fw)))))
                else:
                    W = o.matrix_world.translation; d = W - cp; PI = (o.parent.matrix_world @ o.matrix_parent_inverse).inverted().to_3x3() if o.parent else None; dl = d * (push / d.dot(fw)); K.append((f, None, o.delta_location + (PI @ dl if PI else dl)))
            for f, i, co in K:
                if i is None: o.delta_location = co; o.keyframe_insert('delta_location', frame=f)
                else:
                    p = pts[i]; p.co = (*co, p.co[3]) if len(p.co) == 4 else co; p.keyframe_insert('co', frame=f)
            print('HEMORDER_FIX %s %.1f cm back, %d frames' % (nm, push * 100, len(vis)))
        R = scan()
    show(' AFTER', judge(R)); res['after'] = judge(R); sc.frame_set(F0); bpy.ops.wm.save_as_mainfile(filepath=FIX); print('HEMORDER_FIX_OK', FIX)
json.dump(res, open(OUTJ, 'w'), indent=1); sys.stdout.flush()
