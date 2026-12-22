"""hipfix.py (track M; the check alone lives in the checks thread's hipover.py, this one also repairs, owner Dec 22 19:13Z, 0:32 and 0:34: "his body is far to the left while his legs are off to the side", "his back leg is barely
connected"). Standing legs are one painted card that stays where it is while the bean leans over it. hipjoin only asks if a leg top still touches the bean.
Every frame, every person on a standing card, seen from the shot camera, in head widths:
  SIDEHIP  the middle of the two leg tops is more than SIDE away from the middle of the bean's bottom
  EDGELEG  a leg starts closer than RIM to the bean's outline on its left or right (half a leg hangs beside the body)
  OFFFEET  the middle of the bean's bottom is not over the feet: more than OVER outside the outer foot
  STRAYLEG a walking leg is still drawn while no body of that person is (S13 f1002-1009 in version 2: two pairs of legs from the shot before); --fix hides it
--fix leans the leg card along with the hips: the feet stay where they are, the leg tops go under the middle of the bean (a shape key, keyed per frame;
the shadow twin gets the same). Then the lean reads as one body from the feet to the head. OFFFEET cannot be fixed here: less lean, or a step.
  python bpyrun.py -- X.blend hipfix.py OUT.json [--chars A,B] [--fix OUT.blend]        env SIDE .09 RIM .03 OVER .05
Walking legs (_wleg curves) are tested for SIDEHIP and EDGELEG only; --fix moves their two hip points under the bean.
"""
import bpy, sys, os, re, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import beancard
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; OUTJ = a[0]
def arg(k, d=None): return a[a.index(k) + 1] if k in a else d
FIX, ONLY = arg('--fix'), set(filter(None, (arg('--chars', '') or '').split(','))); SIDE, RIM, OVER = (float(os.environ.get(k, d)) for k, d in (('SIDE', .09), ('RIM', .03), ('OVER', .05)))
O = bpy.data.objects; sc = bpy.context.scene; shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else dict(shots or {})
TORSO = re.compile(r'_btop(_q\w+|_y[+-]?\d+)?$'); CAMS = sorted([k for k in sc.timeline_markers if k.camera], key=lambda k: -k.frame)
def camof(f): return next((k.camera for k in CAMS if k.frame <= f), sc.camera)
def box(o):
    V = [v.co for v in (o.data.shape_keys.reference_key.data if o.data.shape_keys else o.data.vertices)]; return min(v.x for v in V), max(v.x for v in V), min(v.z for v in V), max(v.z for v in V)
_L = {}
def legart(o):
    """painted legs of a standing card in its own x, z: tops [(x, z)] left and right, feet (x0, x1), foot height"""
    if o.name not in _L:
        A = beancard.raw(beancard.image_of(o))[:, :, 3] > .5; h, w = A.shape; x0, x1, z0, z1 = box(o); X = lambda c: x0 + (x1 - x0) * (c + .5) / w; Z = lambda r: z0 + (z1 - z0) * (r + .5) / h
        R = {r: beancard._runs(A[r]) for r in np.nonzero(A.any(1))[0]}; top = max(R); two = [r for r in R if len(R[r]) == 2 and r > top - .35 * (top - min(R))]
        r = max(two) if two else top; t = [((p + q) / 2, r) for p, q in R[r]]; low = np.nonzero(A[min(R):min(R) + max(3, h // 60)].any(0))[0]
        _L[o.name] = ([(X(c), Z(top)) for c, _ in t] if len(t) == 2 else [(X(t[0][0]), Z(top))] * 2, (X(low.min()), X(low.max())), Z(min(R)))
    return _L[o.name]
_B = {}
def beanart(o, HW):
    """bottom of the bean in its own x, z: middle of the band .12 head widths above the lowest row, half width there, height of the band"""
    if o.name not in _B:
        A, _ = beancard.bean(o, HW); h, w = A.shape; x0, x1, z0, z1 = box(o); px = w * HW / o.dimensions.x; ys = np.nonzero(A.any(1))[0]; r = min(ys.min() + int(.10 * px), ys.max()); c = np.nonzero(A[r])[0]
        _B[o.name] = (Vector((x0 + (x1 - x0) * (c.min() + c.max() + 1) / 2 / w, 0, z0 + (z1 - z0) * r / h)), (x1 - x0) * (c.max() - c.min()) / 2 / w)
    return _B[o.name]
def onto(o, cp, P):
    """world point P seen from cp, on the plane of card o, in o's own x"""
    M = o.matrix_world; n = (M.to_3x3() @ Vector((0, 1, 0))).normalized(); d = P - cp; q = d.dot(n)
    return M.inverted() @ (cp + d * ((M.translation - cp).dot(n) / q)) if abs(q) > 1e-6 else None
chars = [o for o in O if o.type == 'EMPTY' and not o.name.endswith('_SHW') and O.get(o.name + '_whole') and O.get(o.name + '_lean') and (not ONLY or o.name in ONLY)]; bad, rows, keys, wkeys, stray, LEGS = [], {}, {}, {}, {}, {}
for o in O:
    m = re.match(r'(S\d+_[A-Za-z0-9]+)_wleg[+-]1F?(_SHW)?(\.\d+)?(_SHW)?$', o.name)
    if m: LEGS.setdefault(m.group(1), []).append(o)
for c in chars:
    S = c.name.split('_')[0]; kids = [o for o in c.children_recursive if '_SHW' not in o.name and o.type == 'MESH']; fc = next((o for o in kids if '_d_' in o.name), None)
    if not fc: continue
    tor = [o for o in kids if TORSO.search(o.name)]; cl = [o for o in kids if re.search(r'_body_blegs\w*$', o.name)]; wl = [o for o in O if o.type == 'CURVE' and '_SHW' not in o.name and re.match(re.escape(c.name) + r'_\w*leg[+-]1(\.\d+)?$', o.name) and len(o.data.splines) and len(o.data.splines[0].points)]
    hit = dict(SIDEHIP=[], EDGELEG=[], OFFFEET=[], STRAYLEG=[]); n = 0
    lo = min((v[0] for v in shots.values()), default=sc.frame_start)
    for f in range(sc.frame_start, sc.frame_end + 1):
        sc.frame_set(f)
        if c.hide_render: continue
        t = next((o for o in tor if not o.hide_render), None)
        if not t:
            for o in LEGS.get(c.name, []):
                if not o.hide_render: stray.setdefault(o.name, []).append(f)
            if any(stray.get(o.name, [0])[-1] == f for o in LEGS.get(c.name, [])): hit['STRAYLEG'].append((f, 0.))
            continue
        HW = fc.dimensions.x * 810 / 1024; cp = camof(f).matrix_world.translation; P, half = beanart(t, HW); P = t.matrix_world @ P; R = t.matrix_world.to_3x3().col[0]; sg = 1 if R.dot(camof(f).matrix_world.to_3x3().col[0]) > 0 else -1; half *= R.length
        L = next((o for o in cl if not o.hide_render), None); W = [o for o in wl if not o.hide_render]
        if L:
            q = onto(L, cp, P); sx = L.matrix_world.to_3x3().col[0].length; k = L.get('hipover_now', 0) if False else 0.; tops, feet, zf = legart(L); sh = 0.
            if L.data.shape_keys and 'hipover' in L.data.shape_keys.key_blocks: sh = L.data.shape_keys.key_blocks['hipover'].value
            mid = (tops[0][0] + tops[1][0]) / 2 + sh; off = (mid - q.x) * sx / HW; e = [abs((x + sh - q.x) * sx) - half for x, _ in tops]; over = max(feet[0] - q.x, q.x - feet[1]) * sx / HW; n += 1
            keys.setdefault(c.name, {}).setdefault(L.name, {})[f] = q.x - (tops[0][0] + tops[1][0]) / 2
        elif len(W) >= 2:
            X = R.normalized(); w = [(o.matrix_world @ o.data.splines[0].points[0].co.xyz - P).dot(X) for o in W[:2]]; off = sum(w) / 2 / HW; e = [abs(x) - half for x in w]; over = 0.; n += 1
            if abs(off) > .7 * SIDE: wkeys.setdefault((W[0].name, W[1].name), {})[f] = -off * HW * X
        else: continue
        if abs(off) > SIDE: hit['SIDEHIP'].append((f, round(off * sg, 2)))
        if max(e) / HW > -RIM: hit['EDGELEG'].append((f, round(max(e) / HW, 2)))
        if over > OVER: hit['OFFFEET'].append((f, round(over, 2)))
    rows[c.name] = dict(frames=n, **hit)
    for k, v in hit.items():
        if v: bad.append((c.name, k, v))
for n, k, v in bad: print('  ', k, n, len(v), 'frames f%d-%d' % (v[0][0], v[-1][0]), 'worst %.2f head widths at f%d' % max(((x, f) for f, x in v), key=lambda q: abs(q[0])))
print('HIPOVER', 'FAIL' if bad else 'OK' if any(r['frames'] for r in rows.values()) else 'NOT RUN', sum(r['frames'] > 0 for r in rows.values()), 'people'); json.dump(rows, open(OUTJ, 'w'), indent=1)
if FIX:
    for cn, cards in keys.items():
        for ln, D in cards.items():
            L = O[ln]; tops, feet, zf = legart(L); zt = tops[0][1]
            for o in [L] + [x for x in (O.get(ln + '_SHW'),) if x]:
                if o.data.users > 1: o.data = o.data.copy()
                if not o.data.shape_keys: o.shape_key_add(name='Basis')
                B = o.data.shape_keys.key_blocks; k = B.get('hipover') or o.shape_key_add(name='hipover'); k.slider_min, k.slider_max = -1, 1
                for i, v in enumerate(o.data.shape_keys.reference_key.data): k.data[i].co = (v.co.x + (v.co.z - zf) / (zt - zf), v.co.y, v.co.z)
                fr = sorted(D)
                for f in fr: k.value = D[f]; k.keyframe_insert('value', frame=f)
            print('HIPOVER_FIX', ln, len(D), 'frames, tops move %.3f to %.3f m' % (min(D.values()), max(D.values())))
    for pair, D in wkeys.items():
        done = set()
        for o in [O[n] for n in pair] + [x for x in (O.get(n + '_SHW') for n in pair) if x and x.type == 'CURVE']:
            if o.data.name in done: continue
            done.add(o.data.name); pts = o.data.splines[0].points; fr = sorted(D); allf = range(fr[0] - 1, fr[-1] + 2); base = {}
            for f in allf: sc.frame_set(f); base[f] = [tuple(pts[i].co) for i in (0, 1)]
            for f in allf:
                d = o.matrix_world.to_3x3().inverted() @ D.get(f, Vector())
                for i in (0, 1): k = 1 - .3 * i; b = base[f][i]; pts[i].co = (b[0] + d.x * k, b[1] + d.y * k, b[2] + d.z * k, b[3]); pts[i].keyframe_insert('co', frame=f)
        print('HIPOVER_FIX', pair, 'walking hips moved in', len(D), 'frames, up to %.3f m' % max(v.length for v in D.values()))
    for n, F in stray.items():
        o = O[n]; cu = next((k for k in (o.animation_data.action.fcurves if o.animation_data and o.animation_data.action else []) if k.data_path == 'hide_render'), None); V = {f: cu.evaluate(f) if cu else float(o.hide_render) for f in range(sc.frame_start, sc.frame_end + 1)}
        for f in F: V[f] = 1.
        for f, v in V.items(): o.hide_render = v > .5; o.keyframe_insert('hide_render', frame=f)
        print('HIPOVER_FIX', n, 'hidden without its body in', len(F), 'frames f%d-%d' % (F[0], F[-1]))
    sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=FIX)
