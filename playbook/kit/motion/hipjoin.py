"""hipjoin.py (track M; API vision check Dec 21 on g4b v2 f506: "a stub under the body and the leg starts beside it"; limbcheck
counts legs but never asks whether a leg starts AT the body).
Every frame, every visible character, every visible leg (walkrig _wleg+-1 curves: first point; card legs _body_blegs*: the top of each
painted stroke): the leg top, seen from the shot camera, must land on the PAINTED pixels of the visible torso card (the leg starts
under/inside the bean, Rick's legs leave the bean's bottom outline). Faults:
  HIPOFF   leg top lands outside the bean silhouette by > TOL HW (beside the body, under a stub, or below a gap)
  HIPEDGE  walk-leg top inside the bean but its round cap (EDGE HW above, LEGR HW either side) pokes out past the outline
  TAB      a visible torso card still has leg stubs painted under the bean (--fix clears them in the packed image)
  HIPLOW   leg top lands inside the silhouette but in its lowest LOWB band only when the bean is turned (side view legs that
           start at the very rim read as detached) -- reported only, no fix
--fix keys the walkrig hip points (the first two control points of _wleg+-1 via its parent-space point coords, per frame) toward the
nearest painted pixel + INSET HW inside it. Card legs are not moved (their art is fixed): those faults go to assembly/turn cards.
  python bpyrun.py -- X.blend hipjoin.py OUT.json [--shots S05,S06] [--fix OUT.blend]   env TOL .02, INSET .05, LOWB .06, EDGE .04, LEGR .031
"""
import bpy, sys, os, re, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import beancard
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; OUTJ = a[0]
def arg(k, d=None): return a[a.index(k) + 1] if k in a else d
SHOTS = set(filter(None, (arg('--shots', '') or '').split(','))); FIX = arg('--fix')
E = os.environ.get; TOL, INSET, LOWB = float(E('TOL', .02)), float(E('INSET', .05)), float(E('LOWB', .06)); EDGE, LEGR = float(E('EDGE', .04)), float(E('LEGR', .031))
O = bpy.data.objects; sc = bpy.context.scene
shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else dict(shots or {})
chars = [o for o in O if o.type == 'EMPTY' and O.get(o.name + '_whole') and O.get(o.name + '_lean')]
WLEG = re.compile(r'_wleg[+-]1(\.\d+)?$')
TORSO = re.compile(r'_btop(_q\w+|_y[+-]?\d+)?$')
def hw_of(c):
    face = next((o for o in c.children_recursive if '_d_' in o.name and o.type == 'MESH'), None)
    return face.dimensions.x * 810 / 1024 if face else .43
_A = {}
def alpha(o):
    for m in [sl.material for sl in o.material_slots]:
        if m and m.node_tree:
            for n in m.node_tree.nodes:
                if n.type == 'TEX_IMAGE' and n.image:
                    im = n.image
                    if im.name not in _A:
                        w, h = im.size; _A[im.name] = np.array(im.pixels[:], dtype=np.float32).reshape(h, w, 4)[:, :, 3] > .5
                    return _A[im.name]
    return None
def alpha_shape(o): return np.zeros(tuple(beancard.image_of(o).size)[::-1], bool)
def frame_of(o):
    """card local frame: origin corner, u axis (image x), v axis (image y up), from the mesh bbox (cards are full-image quads)"""
    V = [v.co for v in o.data.vertices]; lo = Vector([min(v[i] for v in V) for i in range(3)]); hi = Vector([max(v[i] for v in V) for i in range(3)])
    ext = hi - lo; ax = sorted(range(3), key=lambda i: -ext[i])[:2]
    iv = 2 if 2 in ax else ax[1]; iu = [i for i in ax if i != iv][0]
    return lo, hi, iu, iv
def to_px(o, P, cp, A):
    """camera ray through world P meets the card plane -> image pixel (col, row-from-bottom)"""
    lo, hi, iu, iv = frame_of(o); n = (o.matrix_world.to_3x3() @ o.data.polygons[0].normal).normalized(); c = o.matrix_world @ ((lo + hi) / 2)
    d = (P - cp).normalized(); den = d.dot(n)
    if abs(den) < 1e-6: return None
    X = cp + d * ((c - cp).dot(n) / den); L = o.matrix_world.inverted() @ X
    h, w = A.shape
    return ((L[iu] - lo[iu]) / (hi[iu] - lo[iu]) * (w - 1), (L[iv] - lo[iv]) / (hi[iv] - lo[iv]) * (h - 1))
def px_to_world(o, col, row, A):
    lo, hi, iu, iv = frame_of(o); h, w = A.shape; L = (lo + hi) / 2
    L[iu] = lo[iu] + col / (w - 1) * (hi[iu] - lo[iu]); L[iv] = lo[iv] + row / (h - 1) * (hi[iv] - lo[iv])
    return o.matrix_world @ L
def leg_tops_card(o, A):
    ys, xs = np.nonzero(A);
    if not len(xs): return []
    mid = (xs.min() + xs.max()) / 2; out = []
    for sel in (xs < mid, xs >= mid):
        if not sel.any(): continue
        r = ys[sel].max(); cs = xs[sel][ys[sel] == r]
        out.append(px_to_world(o, float(cs.mean()), float(r), A))
    return out
res = {'faults': [], 'rows': {}}; fixes = {}; tabbed = {}
for S, (f0, f1) in sorted(shots.items()):
    if SHOTS and S not in SHOTS: continue
    cam = O.get('cam_' + S) or sc.camera
    for c in [c for c in chars if c.name.split('_')[0] == S]:
        HW = hw_of(c); kids = [o for o in c.children_recursive if '_SHW' not in o.name and o.type in ('MESH', 'CURVE')]
        torsos = [o for o in kids if o.type == 'MESH' and TORSO.search(o.name)]
        # walkrig links the leg curves unparented: look them up by NAME (until Dec 21 21:30Z this searched the character's children,
        # found none, and passed every walk without testing it)
        wlegs = [o for o in O if WLEG.search(o.name) and o.name.startswith(c.name + '_wleg')]   # a second walk makes _wleg+1.001: exact names missed it (Q, Dec 22)
        clegs = [o for o in kids if o.type == 'MESH' and re.search(r'_body_blegs\w*$', o.name)]
        r = res['rows'].setdefault(c.name, dict(frames=0, legs=0, off=[], low=0))
        for f in range(f0, f1 + 1):
            sc.frame_set(f)
            if c.hide_render: continue
            tv = [o for o in torsos if not o.hide_render]
            if not tv: continue
            t = tv[0]; A, tab = beancard.bean(t, HW)        # the bean only: a leg hanging from a painted tab is NOT joined
            if A is None: continue
            if tab.any(): r['tabs'] = r.get('tabs', 0) + 1; tabbed.setdefault(t.name, (c.name, HW))
            h, w = A.shape; pxhw = w * HW / t.dimensions.x if t.dimensions.x else w / 2
            cp = cam.matrix_world.translation; r['frames'] += 1
            ys, xs = np.nonzero(A); ymin = ys.min()
            tops = [(o.name, o.matrix_world @ o.data.splines[0].points[0].co.xyz) for o in wlegs if not o.hide_render] + \
                   [(o.name, p) for o in clegs if not o.hide_render for p in leg_tops_card(o, alpha(o) if alpha(o) is not None else np.zeros((1, 1), bool))]
            for nm, P in tops:
                q = to_px(t, P, cp, A)
                if not q: continue
                col, row = q; r['legs'] += 1
                ci, ri = int(round(col)), int(round(row))
                inside = 0 <= ci < w and 0 <= ri < h and A[ri, ci]
                # owner Dec 21 03:52Z ("a bit of a black piece hanging"): the leg's round top cap must be hidden INSIDE the bean,
                # so its centre sits >= EDGE HW above the outline and its tube (LEGR HW each side) is painted over as well
                def covered(cc, rr):
                    dx = int(LEGR * pxhw); up = int(EDGE * pxhw)
                    return all(0 <= x_ < w and 0 <= rr + up < h and A[rr + up, x_] for x_ in (cc - dx, cc, cc + dx))
                if inside and WLEG.search(nm) and not covered(ci, ri):
                    dy = next((k for k in range(1, int(.2 * pxhw)) if 0 <= ri + k < h and covered(ci, ri + k)), None)
                    r['off'].append((f, nm, round((dy or .2 * pxhw) / pxhw, 3)))
                    fixes.setdefault(nm, {})[f] = (t.name, float(ci), float(ri + (dy or int(.1 * pxhw))))
                    continue
                if not inside:
                    d = np.sqrt((xs - col) ** 2 + (ys - row) ** 2); k = int(d.argmin()); dist = float(d[k]) / pxhw
                    if dist > TOL:
                        r['off'].append((f, nm, round(dist, 3)))
                        if WLEG.search(nm):
                            # target: nearest painted pixel, pushed INSET HW toward the silhouette's interior column
                            tx, ty = float(xs[k]), float(ys[k]); cx = float(xs[ys == ys[k]].mean())
                            vx = cx - tx; vy = 1.0; nv = (vx * vx + vy * vy) ** .5; ins = INSET * pxhw
                            fixes.setdefault(nm, {})[f] = (t.name, tx + vx / nv * ins, ty + vy / nv * ins)
                elif (row - ymin) / pxhw < LOWB and re.search(r'_y[+-]', t.name): r['low'] += 1
        if r['off']:
            nn = {}
            for f, nm, d in r['off']: nn.setdefault(nm, []).append((f, d))
            for nm, L in nn.items():
                res['faults'].append(dict(kind='HIPOFF', ch=c.name, what='%s top off the bean in %d frames (f%d-f%d, worst %.3f HW)' % (nm.replace(c.name, ''), len(L), L[0][0], L[-1][0], max(d for _, d in L))))
        if r['low']: res.setdefault('review', []).append('%s leg tops on the bean rim of a turned card in %d leg-frames' % (c.name, r['low']))
        r['off'] = len(r['off']); r['walklegs'] = len(wlegs)
for tn, (cn, _) in sorted(tabbed.items()): res['faults'].append(dict(kind='TAB', ch=cn, what='%s still has leg tabs painted under the bean' % tn.replace(cn, '')))
print('HIPJOIN %s %d characters | faults %d' % ('OK' if not res['faults'] else 'FAIL', len(res['rows']), len(res['faults'])))
for x in res['faults']: print('  ', x['kind'], x['ch'], x['what'])
for x in res.get('review', []): print('   REVIEW', x)
json.dump(res, open(OUTJ, 'w'), indent=1)
if FIX:
    for tn, (cn, hw_) in sorted(tabbed.items()): print('HIPJOIN_DESTUB', tn, beancard.destub(O[tn], hw_), 'px')
    beancard._A.clear()
if FIX and (fixes or tabbed):
    for nm, F in fixes.items():
        o = O[nm]; S = nm.split('_')[0]; cam = O.get('cam_' + S) or sc.camera; n_ = 0
        for f, (tn, col, row) in sorted(F.items()):
            sc.frame_set(f); t = O[tn]; A = alpha_shape(t)
            P = o.matrix_world @ o.data.splines[0].points[0].co.xyz
            T = px_to_world(t, col, row, A)
            cp = cam.matrix_world.translation; dP = (P - cp).length
            T = cp + (T - cp).normalized() * dP                    # keep the hip's depth, move it on screen only
            dl = o.matrix_world.inverted().to_3x3() @ (T - P)
            for i in (0, 1):
                pt = o.data.splines[0].points[i]
                pt.co = (pt.co[0] + dl.x, pt.co[1] + dl.y, pt.co[2] + dl.z, pt.co[3]); pt.keyframe_insert('co', frame=f)
            n_ += 1
        print('HIPJOIN_FIX', nm, 'hip keyed onto the bean in %d frames' % n_)
    sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=FIX); print('HIPJOIN_FIX_OK', FIX)
