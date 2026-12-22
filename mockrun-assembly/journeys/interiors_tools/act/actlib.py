# actlib.py: whole-body acting on a finished journey blend (revision notes, Dec 22).
# A character is driven by tracks (root, whole, lean, tilt, head, hands in world or body space, turn, face), baked one key per frame.
# Rules built in: body turned = far arm hidden, layers change only on the turn frame; front view = both arms; elbows stay outside the body.
import bpy, math, os, json, random
from mathutils import Vector, Matrix
KIT = '/home/user/j/kit'
O = None
def bind(): global O; O = bpy.data.objects; return O
def ease(u): return u * u * (3 - 2 * u)
class Track:
    """keys [(frame, value[, 'L'])]; smooth between keys, 'L' = straight (hits)"""
    def __init__(s, keys): s.k = sorted(keys, key=lambda k: k[0])
    def __call__(s, f):
        k = s.k
        if f <= k[0][0]: return k[0][1]
        for a, b in zip(k, k[1:]):
            if f <= b[0]:
                u = (f - a[0]) / float(b[0] - a[0]); u = u if len(b) > 2 else ease(u)
                return a[1].lerp(b[1], u) if isinstance(a[1], Vector) else a[1] + (b[1] - a[1]) * u
        return k[-1][1]
def T(*keys): return Track([(k[0], Vector(k[1]) if isinstance(k[1], (tuple, list)) else k[1]) + tuple(k[2:]) for k in keys])
def own_action(o):
    o.animation_data_create()
    if o.animation_data.action and o.animation_data.action.users > 1: o.animation_data.action = o.animation_data.action.copy()
def clear(o, paths, a=None, b=None):
    if not (o.animation_data and o.animation_data.action): return
    for fc in list(o.animation_data.action.fcurves):
        if fc.data_path in paths:
            if a is None: o.animation_data.action.fcurves.remove(fc)
            else:
                for k in reversed([k for k in fc.keyframe_points if a <= k.co.x < b]): fc.keyframe_points.remove(k)
def vis(o, ranges, F0, F1):
    own_action(o); clear(o, ('hide_render',)); o.hide_render = True; o.keyframe_insert('hide_render', frame=F0 - 1)
    for a, b in ranges:
        o.hide_render = False; o.keyframe_insert('hide_render', frame=a); o.hide_render = True; o.keyframe_insert('hide_render', frame=b)
    for fc in o.animation_data.action.fcurves:
        if fc.data_path == 'hide_render':
            for k in fc.keyframe_points: k.interpolation = 'CONSTANT'
    o['vis'] = json.dumps([[a, b - 1] for a, b in ranges])
def bake(o, path, vals):
    """vals {frame: value}"""
    n = len(next(iter(vals.values()))); act = o.animation_data_create().action or bpy.data.actions.new(o.name + '_act'); o.animation_data.action = act
    fs = sorted(vals)
    for i in range(n):
        fc = act.fcurves.find(path, index=i) or act.fcurves.new(path, index=i); b0 = len(fc.keyframe_points); fc.keyframe_points.add(len(fs))
        for j, f in enumerate(fs):
            k = fc.keyframe_points[b0 + j]; k.co = (f, vals[f][i]); k.interpolation = 'LINEAR'
        fc.update()
def swap_img(o, path):
    m = o.material_slots[0].material.copy(); o.material_slots[0].material = m
    im = bpy.data.images.load(path, check_existing=True)
    for nd in m.node_tree.nodes:
        if nd.type == 'TEX_IMAGE': nd.image = im
def dup_card(src, name, path):
    if name in O: return O[name]
    o = src.copy(); o.data = src.data.copy(); o.name = name
    for c in src.users_collection: c.objects.link(o)
    if o.animation_data and o.animation_data.action: o.animation_data.action = o.animation_data.action.copy()
    swap_img(o, path); return o
def runs(seq, end):
    seq = sorted(seq); R = {}
    for i, (f, k) in enumerate(seq):
        b = seq[i + 1][0] if i + 1 < len(seq) else end
        if b > f: R.setdefault(k, []).append((f, b))
    return R
ARM = .358
class Actor:
    def __init__(s, name, kind, F0, F1): s.n, s.kind, s.F0, s.F1 = name, kind, F0, F1; s.near = {}
    def o(s, x): return O[s.n + '_' + x]
    def turns(s, seq):
        """[(frame, yaw)]: + faces picture right. yaw 0 = both arms, else the far arm is off"""
        s.turn = seq; F0, F1 = s.F0, s.F1; bt = s.o('btop')
        R = runs(seq, F1); cards = {0: bt}
        for y in R:
            if y: cards[y] = dup_card(bt, '%s_btop_y%+04d' % (s.n, y), '%s/bodycards/%s_btop_y%+04d.png' % (KIT, s.kind, y))
        for y, o in cards.items(): vis(o, R.get(y, []), F0, F1)
        for side in (1, -1):   # turned to the right: the arm on the picture's left (-1) is the near one
            on = []
            for y, rr in R.items():
                if abs(y) < 22 or (y > 0) == (side == -1): on += rr
            on = sorted(on); m = []
            for a, b in on:
                if m and m[-1][1] == a: m[-1] = (m[-1][0], b)
                else: m.append((a, b))
            s.near[side] = m
            for x in ('n3%d', 'n3cap%d', 'h3%d_hand'): vis(s.o(x % side), m, F0, F1)
    def opens(s, side, ranges):
        """open hand card instead of the mitten"""
        h, w = s.o('h3%d_hand' % side), s.o('h3%d_hand_open' % side); keep = []
        for a, b in s.near[side]:
            c = a
            for x, y in sorted(ranges):
                if x < b and y > a: keep.append((c, max(c, x))); c = min(b, y)
            keep.append((c, b))
        vis(h, [r for r in keep if r[1] > r[0]], s.F0, s.F1); vis(w, ranges, s.F0, s.F1)
    def yaw(s, f):
        y = 0
        for a, v in s.turn:
            if a <= f: y = v
        return y
    def faces(s, seq, blinks=()):
        """[(frame, key)] key = card name after monk_h_, with @QL etc."""
        F0, F1 = s.F0, s.F1; q = list(seq)
        def at(f): return [k for a, k in sorted(seq) if a <= f][-1]
        for b in blinks:
            k = at(b); base, _, v = k.partition('@'); bk = base.split('+')[0] + '+blink@' + (v or 'F')
            if os.path.exists('%s/face2cards/%s_h_%s.png' % (KIT, s.kind, bk)): q = [x for x in q if not b <= x[0] < b + 3] + [(b, bk), (b + 3, at(b + 3))]
            else: print('NO BLINK', bk)
        R = runs(q, F1); src = next(o for o in O if o.name.startswith(s.n + '_d_') and not o.name.endswith('_SHW'))
        for k, rr in R.items(): vis(dup_card(src, '%s_d_%s' % (s.n, k), '%s/face2cards/%s_h_%s.png' % (KIT, s.kind, k)), rr, F0, F1)
        for o in O:
            if o.name.startswith(s.n + '_d_') and not o.name.endswith('_SHW') and o.name[len(s.n) + 3:] not in R: vis(o, [], F0, F1)
    def play(s, root=None, whole=None, lean=None, tilt=None, head=None, htilt=None, sh=None, hands=None, elbow=None, seed=1):
        """hands {side: [(f0, f1, fn)]}: fn(f, M) -> body-space Vector; M = lean matrix. world point: M.inverted() @ P
        sh {side: Track of shoulder offsets}; elbow {side: Track of +1 (outside) .. -1}"""
        sc = bpy.context.scene; F0, F1 = s.F0, s.F1; r, w, l, hp = O[s.n], s.o('whole'), s.o('lean'), s.o('hp')
        l0 = Vector((0, 0, .638)); hp0 = Vector((0, 0, .352)); ap0 = {1: Vector((.057, -.030, .296)), -1: Vector((-.057, -.030, .290))}
        for o in [r, w, l, hp] + [s.o(p % d) for d in (1, -1) for p in ('ap%d', 'b3%d', 'b3b%d', 'h3%d')]:
            own_action(o); clear(o, ('location', 'rotation_euler'))
        clear(w, ('scale',)); w.scale = (1, 1, 1); g = random.Random(seed); ph = [g.uniform(0, 6.28) for _ in range(4)]
        B = {}
        def put(o, p, f, v): B.setdefault((o.name, p), {})[f] = tuple(v)
        for f in range(F0, F1):   # body first
            br = .0035 * math.sin(2 * math.pi * f / 44 + ph[0]); sw = .004 * math.sin(2 * math.pi * f / 63 + ph[1])
            if root: put(r, 'location', f, root(f))
            put(w, 'location', f, whole(f) if whole else (0, 0, 0))
            put(l, 'location', f, l0 + (lean(f) if lean else Vector()) + Vector((sw, 0, br)))
            put(l, 'rotation_euler', f, (0, math.radians(tilt(f) if tilt else 0), 0))
            put(hp, 'location', f, hp0 + (head(f) if head else Vector()) + Vector((0, 0, br * .6)))
            put(hp, 'rotation_euler', f, (0, math.radians(htilt(f) if htilt else 0), 0))
        for (n, p), v in B.items(): bake(O[n], p, v)
        B = {}; s.reach = {}
        for f in range(F0, F1):
            sc.frame_set(f); M = l.matrix_world.copy(); y = s.yaw(f)
            for d in (1, -1):
                a = ap0[d].copy()
                if abs(y) >= 22: a.x = d * (.057 - min(.040, abs(y) * .0011)) if (y > 0) == (d == -1) else a.x * .5; a.y = -.045
                if sh and d in sh: a += sh[d](f)
                tgt = None
                for q0, q1, fn in hands[d]:
                    if q0 <= f < q1: tgt = fn(f, M)
                if tgt is None: tgt = a + Vector((d * .11, -.09, -.28))
                v = tgt - a; L = v.length; s.reach[(f, d)] = L
                if L > .39: tgt = a + v * (.39 / L); v = tgt - a; L = .39
                k = elbow[d](f) if elbow and d in elbow else 1.0; side = Vector((d * k, 0, -.7)); u = v.normalized(); nrm = side - u * side.dot(u)
                nrm = nrm.normalized() if nrm.length > .05 else Vector((0, 0, -1)); bow = .62 * math.sqrt(max(0, ARM ** 2 - L ** 2)) + .008
                put(s.o('ap%d' % d), 'location', f, a); put(s.o('h3%d' % d), 'location', f, tgt)
                e1, e2 = a + v * .30 + nrm * bow, a + v * .70 + nrm * bow; e1.y = min(e1.y, -.055); e2.y = min(e2.y, -.055)   # elbow never sinks behind the body
                put(s.o('b3%d' % d), 'location', f, e1); put(s.o('b3b%d' % d), 'location', f, e2)
        for (n, p), v in B.items(): bake(O[n], p, v)
        bad = {d: [f for f in range(F0, F1) if s.reach[(f, d)] > .392 and any(a <= f < b for a, b in s.near[d])] for d in (1, -1)}
        print('REACH over .39:', {d: (len(b), b[:12], round(max([s.reach[(f, d)] for f in b] or [0]), 3)) for d, b in bad.items()})
    def twins(s):
        for o in O:
            if o.name.startswith(s.n) and o.name.endswith('_SHW'):
                t = O.get(o.name[:-4])
                if t and t.animation_data and t.animation_data.action: o.animation_data_create(); o.animation_data.action = t.animation_data.action.copy() if o.name == s.n + '_SHW' else t.animation_data.action   # the twin's root keeps its own copy: shadowfix keys its turn there
def between(*keys):
    """hand path through (frame, fn(f, M)) points: blends the moving targets, so a world contact and a body rest pose can follow each other"""
    def fn(f, M):
        if f <= keys[0][0]: return keys[0][1](f, M)
        for a, b in zip(keys, keys[1:]):
            if f <= b[0]:
                u = (f - a[0]) / float(b[0] - a[0]); lin = len(b) > 2 and b[2] == 'L'; arc = b[3] if len(b) > 3 else 0
                p = a[1](f, M).lerp(b[1](f, M), u if lin else ease(u)); p.z += arc * math.sin(math.pi * u); return p
        return keys[-1][1](f, M)
    return fn
def W(p): p = Vector(p); return lambda f, M: M.inverted() @ p
def B(*p): v = Vector(p); return lambda f, M: v.copy()
def camera(cam, F0, F1, keys):
    """[(frame, pos, target, width in m at the target)]"""
    for idb, ps in ((cam, ('location', 'rotation_euler')), (cam.data, ('lens', 'shift_x', 'shift_y'))): own_action(idb); clear(idb, ps, F0, F1)
    tp, tt, tw = [T(*[(k[0], k[i]) for k in keys]) for i in (1, 2, 3)]; L, R, N, Z = {}, {}, {}, {}; pe = None
    for f in range(F0, F1):
        p, t = tp(f), tt(f); e = (t - p).to_track_quat('-Z', 'Y').to_euler('XYZ', pe) if pe else (t - p).to_track_quat('-Z', 'Y').to_euler('XYZ'); pe = e
        L[f], R[f], N[f], Z[f] = tuple(p), tuple(e), (20.25 * (t - p).length / tw(f),), (0.0,)
    cam.rotation_mode = 'XYZ'; bake(cam, 'location', L); bake(cam, 'rotation_euler', R)
    act = cam.data.animation_data_create().action or bpy.data.actions.new('camdata'); cam.data.animation_data.action = act
    for path, V in (('lens', N), ('shift_x', Z), ('shift_y', Z)):
        fc = act.fcurves.find(path) or act.fcurves.new(path)
        for f, v in V.items(): k = fc.keyframe_points.insert(f, v[0]); k.interpolation = 'LINEAR'
        fc.update()
    for i in (F1 - 1,):
        for a in (cam.animation_data.action, act):
            for fc in a.fcurves:
                for k in fc.keyframe_points:
                    if k.co.x == i: k.interpolation = 'CONSTANT'
