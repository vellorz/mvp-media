"""walkjoin.py (track M, draft fault 4, Dec 22): nobody snaps from walking to standing.
A walk ended with the walk legs hidden and the standing-leg card shown on the next frame, often with one foot still in the air. Checked per walk,
at both ends: how far each ankle jumps when the drawing changes.
  SNAP  an ankle jumps more than JUMP head widths at the change
--fix: the walk legs stay on after the last step while the feet close, one after the other (6 f each, the second starting 4 f later), onto the feet
of the standing card as painted; then the card takes over on the same pose. The start of a walk mirrors it. Short stands between two walks share the gap.
Order: after kneefix and after the standing cards are final (C's bl_stance), before armpose. The 6 f step is the low end of Rick's 6-12 f (Q21).
  python bpyrun.py -- X.blend walkjoin.py OUT.json [--fix OUT.blend]   env JUMP .15
"""
import bpy, sys, os, re, json, math
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import beancard, numpy as np
a = sys.argv[sys.argv.index('--') + 1:]; OUTJ = a[0]; FIX = a[a.index('--fix') + 1] if '--fix' in a else None
JUMP = float(os.environ.get('JUMP', .15)); O = bpy.data.objects; sc = bpy.context.scene; STEP, LAG, LIFT = 6, 4, .06
def ease(q): q = max(0., min(1., q)); return q * q * (3 - 2 * q)
def act(d):
    if not d.animation_data: d.animation_data_create()
    if not d.animation_data.action: d.animation_data.action = bpy.data.actions.new(d.name + 'Action')
    return d.animation_data.action
def hidec(o): return o.animation_data.action.fcurves.find('hide_render') if o and o.animation_data and o.animation_data.action else None
def shown(o, f): c = hidec(o); return not (c.evaluate(f) > .5 if c and len(c.keyframe_points) else o.hide_render)
def sethide(o, d):
    """d: frame -> hidden; the frames around the window keep their state"""
    for x in (o, O.get(o.name + '_SHW')):
        if not x: continue
        after = max(d) + 1; keep = not shown(x, after); c = hidec(x) or act(x).fcurves.new('hide_render')
        for f, v in sorted({**d, after: keep}.items()): k = c.keyframe_points.insert(f, float(v), options={'FAST'}); k.interpolation = 'CONSTANT'
        c.update()
_CL = {}
def cardlegs(o):
    """per painted leg: hip, ankle, toe in the card's own space"""
    im = beancard.image_of(o)
    if im.name not in _CL:
        A = beancard.raw(im)[:, :, 3] > .5; ys = np.nonzero(A.any(1))[0]; y0, y1 = int(ys.min()), int(ys.max()); h = y1 - y0
        def runs(y): d = np.flatnonzero(np.diff(np.r_[0, A[y].astype(np.int8), 0])); return list(zip(d[::2], d[1::2]))
        top = next((y for y in range(int(y0 + .95 * h), int(y0 + .5 * h), -2) if len(runs(y)) == 2), None); L = []
        if top:
            for r in runs(top):
                w = r[1] - r[0]; hip = ((r[0] + r[1]) / 2, y1); y = top; cur = r; path = [(y, r)]
                while y > y0:
                    nx = [q for q in runs(y - 1) if q[0] < cur[1] and q[1] > cur[0]]
                    if not nx: break
                    cx = sum(cur) / 2; cur = min(nx, key=lambda q: abs(min(max(cx, q[0]), q[1]) - cx)); y -= 1; path.append((y, cur))
                end = y; shin = [q for q in path if q[1][1] - q[1][0] < 1.5 * w]; an = shin[-1]; ax = sum(an[1]) / 2; foot = [q for q in path if q[0] <= end + 2 * w]
                xs = [v for q in foot for v in q[1]]; tx = max(xs, key=lambda v: abs(v - ax)); tx += (-w / 2 if tx > ax else w / 2); L.append((hip, (ax, end + w / 2), (tx, end + w / 2)))
        _CL[im.name] = (L, im.size[:])
    L, (W, H) = _CL[im.name]; vs = [v.co for v in o.data.vertices]; x0, x1 = min(v.x for v in vs), max(v.x for v in vs); z0, z1 = min(v.z for v in vs), max(v.z for v in vs)
    return [[o.matrix_world @ Vector((x0 + (x1 - x0) * x / W, 0, z0 + (z1 - z0) * y / H)) for x, y in l] for l in L]
def legpts(o, fo): return [o.matrix_world @ p.co.xyz for p in o.data.splines[0].points] + [fo.matrix_world @ fo.data.splines[0].points[1].co.xyz], o.data.splines[0].points[1].co.w
def tuck(ch, hip, an, kn, r=.012):
    """leg top behind the torso card, slid along the camera ray so it stays where it is on screen (a leg swung toward the camera drew over the apron)"""
    tv = next((x for x in O if x.type == 'MESH' and x.name.startswith(ch + '_') and re.search(r'_btop(_y[+-]\d+)?$', x.name) and not x.hide_render), None)
    if not tv: return hip
    n = (tv.matrix_world.to_3x3() @ tv.data.polygons[0].normal).normalized(); c = sum((tv.matrix_world @ Vector(v) for v in tv.bound_box), Vector()) / 8; cp = sc.camera.matrix_world.translation
    if (cp - c).dot(n) < 0: n = -n
    front = lambda p: (p - c).dot(n); want = -(r + .2 * max(0., front(an)) + .5 * max(0., front(kn))); ray = (hip - cp).normalized(); den = ray.dot(n)
    return hip + ray * ((want - front(hip)) / den) if front(hip) > want and abs(den) > .1 else hip
walks = {}
for o in O:
    m = re.match(r'(.*)_wleg([+-]1)(\.\d+)?$', o.name)
    if m and o.type == 'CURVE' and len(o.data.splines[0].points) == 3 and O.get(m.group(1) + '_wleg' + m.group(2) + 'F' + (m.group(3) or '')):
        walks.setdefault((m.group(1), m.group(3) or ''), {})[m.group(2)] = (o, O[m.group(1) + '_wleg' + m.group(2) + 'F' + (m.group(3) or '')])
ends = []
for (ch, suf), legs in sorted(walks.items()):
    c = hidec(legs['+1'][0]) if len(legs) == 2 else None
    if not c: continue
    ks = [(int(round(k.co[0])), k.co[1] > .5) for k in c.keyframe_points]; sw = [q for p, q in zip([(0, True)] + ks, ks) if p[1] != q[1]]
    cards = [x for x in O if x.type == 'MESH' and re.search(re.escape(ch) + r'_body_blegs', x.name) and not x.name.endswith('_SHW')]
    face = next((x for x in O if x.name.startswith(ch + '_d_') and x.type == 'MESH'), None); HW = face.dimensions.x * 810 / 1024 if face else .43
    for f, hid in sw:
        cf = f if hid else f - 1; card = next((x for x in cards if shown(x, cf)), None)
        if card: ends.append(dict(ch=ch, suf=suf, legs=legs, f=f, end=hid, card=card, HW=HW))
ends.sort(key=lambda e: (e['ch'], e['f'])); rep = []
def match(P, L):
    d = lambda p, l: (p[2] - l[1]).length
    return (0, 1) if d(P['+1'], L[0]) + d(P['-1'], L[1]) <= d(P['+1'], L[1]) + d(P['-1'], L[0]) else (1, 0)
for e in ends:
    wf, cf = (e['f'] - 1, e['f']) if e['end'] else (e['f'], e['f'] - 1)
    sc.frame_set(wf); P = {s: legpts(*e['legs'][s]) for s in ('+1', '-1')}; e['W'] = {s: P[s][1] for s in P}; e['P'] = {s: P[s][0] for s in P}; C0 = cardlegs(e['card'])
    sc.frame_set(cf); C1 = cardlegs(e['card'])
    if len(C1) != 2: rep.append(dict(char=e['ch'], f=e['f'], result='NOT READ')); e['skip'] = 1; continue
    k = match(e['P'], C1); e['k'] = dict(zip(('+1', '-1'), k)); e['off'] = {s: e['P'][s][0] - C0[e['k'][s]][0] for s in P}
    j = {s: round((e['P'][s][2] - C1[e['k'][s]][1]).length / e['HW'], 2) for s in P}; rep.append(dict(char=e['ch'] + e['suf'], f=e['f'], at='walk to stand' if e['end'] else 'stand to walk', jump_hw=j, result='SNAP' if max(j.values()) > JUMP else 'OK'))
for r in rep: print('  WALKJOIN', r)
bad = sum(r['result'] == 'SNAP' for r in rep); nr = sum(r['result'] == 'NOT READ' for r in rep)
print('WALKJOIN', 'FAIL' if bad else 'NOT READ' if nr else 'OK' if rep else 'NO WALKS', '%d changes, %d snaps, %d not read' % (len(rep), bad, nr)); json.dump(rep, open(OUTJ, 'w'), indent=1)
if FIX:
    N0 = STEP + LAG; shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else dict(shots or {})
    for i, e in enumerate(ends):
        if e.get('skip') or rep[i]['result'] == 'OK': continue
        nb = ends[i + 1] if e['end'] and i + 1 < len(ends) else ends[i - 1] if not e['end'] and i else None; S = next((v for v in shots.values() if v[0] <= e['f'] <= v[1]), (sc.frame_start, sc.frame_end + 1))
        room = abs(nb['f'] - e['f']) // 2 if nb and nb['ch'] == e['ch'] and nb['end'] != e['end'] else 999
        lim = S[1] - e['f'] - 1 if e['end'] else e['f'] - S[0] - 1; N = min(N0, room, lim)
        if N < 3:                       # the stand is only a frame or two long: show the walk legs in their nearest pose instead
            if lim < 0 or room < 3: print('  WALKJOIN no room at', e['ch'], e['f']); continue
            fr = list(range(e['f'], S[1] + 1)) if e['end'] else list(range(S[0], e['f']))
            for o, fo in e['legs'].values(): sethide(o, {f: False for f in fr}); sethide(fo, {f: False for f in fr})
            sethide(e['card'], {f: True for f in fr}); print('  WALKJOIN_FIX', e['ch'] + e['suf'], 'walk legs held on f%d-%d' % (fr[0], fr[-1])); continue
        fr = list(range(e['f'], e['f'] + N)) if e['end'] else list(range(e['f'] - N, e['f'])); far = fr[-1] + 1 if e['end'] else fr[0] - 1
        sc.frame_set(far); T = cardlegs(e['card']); d = {s: (e['P'][s][2] - T[e['k'][s]][1]).length for s in e['P']}; first = max(d, key=d.get); st, lag = N * STEP / N0, N * LAG / N0
        for f in fr:
            sc.frame_set(f); C = cardlegs(e['card']); Rc = sc.camera.matrix_world.to_3x3().col[0].normalized(); u = f - fr[0] + 1 if e['end'] else fr[-1] - f + 1        # u counts away from the walk
            for s, (o, fo) in e['legs'].items():
                q = ease((u - (0 if s == first else lag)) / st); kk = e['k'][s]; p = e['P'][s]; t = T[kk]
                of = e['off'][s]; hip = C[kk][0] + of - Rc * of.dot(Rc) * ease(u / N);      # only sideways: height and depth stay the walk's, or the leg top shows on the belly
                up = Vector((0, 0, LIFT * e['HW'] * 4 * q * (1 - q) if d[s] > .1 * e['HW'] else 0))
                an = p[2].lerp(t[1], q) + up; hip = tuck(e['ch'], hip, an, (hip + an) / 2 + (p[1] - (p[0] + p[2]) / 2) * (1 - q)); toe = p[3].lerp(t[2], q) + up; kn = (hip + an) / 2 + (p[1] - (p[0] + p[2]) / 2) * (1 - q)
                L0 = (p[1] - p[0]).length + (p[2] - p[1]).length; w = e['W'][s] + (1 - e['W'][s]) * q; iv, ivf = o.matrix_world.inverted(), fo.matrix_world.inverted()
                for ob, inv, ii, pt, ww in ((o, iv, 0, hip, 1.), (o, iv, 1, kn, w), (o, iv, 2, an, 1.), (fo, ivf, 0, an, 1.), (fo, ivf, 1, toe, 1.)):
                    l = inv @ pt; r_ = ob.data.splines[0].points[ii]; w0 = r_.co.w if ob is fo or ii != 1 else ww; r_.co = (l.x, l.y, l.z, w0); r_.keyframe_insert('co', frame=f)
        for s, (o, fo) in e['legs'].items():
            sethide(o, {f: False for f in fr}); sethide(fo, {f: False for f in fr})
        sethide(e['card'], {f: True for f in fr}); print('  WALKJOIN_FIX', e['ch'] + e['suf'], 'f%d-%d' % (fr[0], fr[-1]))
    nt = 0                                                  # the same on every walk frame
    for (ch, suf), legs in walks.items():
        c = hidec(legs['+1'][0]) if len(legs) == 2 else None
        if not c or not len(c.keyframe_points): continue
        for f in range(int(c.keyframe_points[0].co[0]), int(c.keyframe_points[-1].co[0])):
            if not shown(legs['+1'][0], f): continue
            sc.frame_set(f)
            for o, fo in legs.values():
                p = o.data.splines[0].points; h0 = o.matrix_world @ p[0].co.xyz; h1 = tuck(ch, h0, o.matrix_world @ p[2].co.xyz, o.matrix_world @ p[1].co.xyz)
                if (h1 - h0).length > 1e-4: l = o.matrix_world.inverted() @ h1; p[0].co = (l.x, l.y, l.z, p[0].co.w); p[0].keyframe_insert('co', frame=f); nt += 1
    print('  WALKJOIN_FIX leg tops put behind the torso on', nt, 'leg frames')
    for o in {x for e in ends for l in e['legs'].values() for x in l}:
        for c in (o.data.animation_data.action.fcurves if o.data.animation_data and o.data.animation_data.action else []): c.update()
    sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=FIX)
