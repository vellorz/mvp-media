# perf.py: whole-body acting for the card characters on a finished blend. Takes one character over for a frame range and keys, on every
# frame: root, hip height, lean, head, both arms (constant length, elbow out or down), planted feet with real knees, and the face / torso
# cards for each view. The far arm of an angled body is hidden unless a pose names it with far=True.
import bpy, math, os, re, sys, random, zlib
from mathutils import Vector, Matrix
H_ = os.path.dirname(os.path.abspath(__file__)); first = lambda *p: next((q for q in p if q and os.path.isdir(q)), p[-1])      # the playbook kit ($PB) has motion/ and charfix/ next to this folder
sys.path.insert(0, first(os.environ.get('MOTION'), H_ + '/../motion', '/home/user/w/8no9kp/mockrun/motion'))
from linklike import link_like
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
CF = first(os.environ.get('CHARFIX'), H_ + '/../charfix', '/home/user/w/8lsacm/charfix')
CARDS = [CF + '/kit_lisbon', CF + '/kit_draft']
O = bpy.data.objects
ARM, LEG, HIPDY = .45, .575, -.055          # drawn arm length, leg length, hip joint below the lean pivot
VIEW = {0: ('F', '+000'), 45: ('QR', '+045'), -45: ('QL', '-045'), 75: ('PR', '+075'), -75: ('PL', '-075')}


def rebind():
    global O; O = bpy.data.objects


def sm(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)


def track(keys, f):
    """eased value from [(frame, value), ...]; value = number or tuple"""
    if f <= keys[0][0]: return keys[0][1]
    for (a, va), (b, vb) in zip(keys, keys[1:]):
        if f < b:
            u = sm((f - a) / float(b - a))
            return tuple(x + (y - x) * u for x, y in zip(va, vb)) if isinstance(va, tuple) else va + (vb - va) * u
    return keys[-1][1]


def step(keys, f):
    v = keys[0][1]
    for a, x in keys:
        if f >= a: v = x
    return v


def card(kind, sub, name):
    for d in CARDS:
        p = os.path.join(d, sub, name)
        if os.path.exists(p): return p
    raise FileNotFoundError(name)


def setimg(o, path):
    n = os.path.basename(path); im = next((i for i in bpy.data.images if i.name == n and i.get('v2')), None)
    if im is None:      # always the kit's newest drawing: the blend may carry an older one under the same name
        if n in bpy.data.images: bpy.data.images[n].name = n[:-4] + '_old.png'
        im = bpy.data.images.load(path); im.name = n; im.pack(); im['v2'] = 1
    for s in o.material_slots:
        s.material = s.material.copy()
        for n in s.material.node_tree.nodes:
            if n.type == 'TEX_IMAGE' and not (n.image and re.search(r'(cut|mask|under)', n.image.name)): n.image = im


def curves(o, path, n):
    ad = o.animation_data or o.animation_data_create()
    if not ad.action: ad.action = bpy.data.actions.new(o.name + 'Action')
    elif ad.action.users > 1: ad.action = ad.action.copy()
    return [ad.action.fcurves.find(path, index=i) or ad.action.fcurves.new(path, index=i) for i in range(n)]


def put(fc, vals, a, b, interp='LINEAR'):
    """replace the keys of [a, b) with vals {frame: value}; what lies outside keeps its value on both sides"""
    had = len(fc.keyframe_points); lo, hi = (fc.evaluate(a - 1), fc.evaluate(b)) if had else (None, None)
    for k in [k for k in fc.keyframe_points if a - .5 <= k.co.x < b - .5][::-1]: fc.keyframe_points.remove(k, fast=True)
    if had:
        vals = dict(vals)
        if min(vals) == a: vals.setdefault(a - 1, lo)
        vals.setdefault(b, hi)
    for f, v in sorted(vals.items()): k = fc.keyframe_points.insert(f, v, options={'FAST'}); k.interpolation = interp
    fc.update()


def hide(o, on, a, b):
    """o renders only on the frames in `on` within [a, b); outside the range nothing changes"""
    put(curves(o, 'hide_render', 1)[0], {f: 0.0 if f in on else 1.0 for f in range(a, b)}, a, b, 'CONSTANT')


class Perf:
    def __init__(s, ch, kind, a, b, cam, size=1.0, girth=1.0):
        s.ch, s.kind, s.a, s.b, s.cam, s.size, s.girth = ch, kind, a, b, cam, size, girth
        s.root, s.lean, s.whole, s.hp = O[ch], O[ch + '_lean'], O[ch + '_whole'], O[ch + '_hp']
        s.T = dict(x=[(a, s.root.location.x)], y=[(a, s.root.location.y)], z=[(a, 0.0)], lean=[(a, 0.0)], hip=[(a, 0.0)], hx=[(a, 0.0)],
                   head=[(a, (0.0, 0.0, 0.0))], yaw=[(a, 0)], face=[(a, 'neutral')], legyaw=None)
        s.arm = {1: [(a, ('hang',))], -1: [(a, ('hang',))]}
        s.skin = None; s.feet = None; s.walks = []; s.far = []; s.show = [(a, b)]; s.breath = 1.0; s.warn = []

    def set(s, **k): s.T.update(k); return s

    def near(s, f):
        y = step(s.T['yaw'], f); return 0 if y == 0 else (-1 if y > 0 else 1)

    # ---- feet: planted spots and steps -----------------------------------------------------------------------------------------------
    def plan_feet(s):
        """feet = {side: [(lift, land, x, y), ...]}; walks add alternating steps so that the body passes over each planted foot"""
        P = {k: list(v) for k, v in (s.feet or {}).items()}
        for k in (1, -1): P.setdefault(k, [(s.a - 9, s.a - 8, s.T['x'][0][1] + k * .055, s.T['y'][0][1])])
        for (w0, w1, per, lead, end) in s.walks:
            for n in range(int(math.ceil((w1 - w0) / float(per))) + 1):
                t = w0 + n * per; k = lead if n % 2 == 0 else -lead; at = min(w1, t + per * 1.35)
                last = t + per >= w1; x, y = track(s.T['x'], w1 if last else at), track(s.T['y'], w1 if last else at)
                if last: x += end.get(k, k * .05)
                P[k].append((t, min(t + per, w1 + 3), x, y))
        for k in P: P[k].sort()
        s.P = P

    def foot(s, k, f):
        """world x, y, height, swing progress of a foot"""
        pl = s.P[k]; cur = pl[0]
        for i, st in enumerate(pl):
            if f >= st[1]: cur = st
            elif f > st[0]:
                u = (f - st[0]) / float(st[1] - st[0]); d = math.hypot(st[2] - cur[2], st[3] - cur[3]); e = sm(u)
                return cur[2] + (st[2] - cur[2]) * e, cur[3] + (st[3] - cur[3]) * e, min(.13, .035 + .22 * d) * math.sin(math.pi * u), u
        return cur[2], cur[3], 0.0, None

    # ---- arms ------------------------------------------------------------------------------------------------------------------------
    def target(s, k, spec, f, yaw, L, S):
        """hand point in lean space. specs: ('hang',) | ('hip',) | ('at', x, z) body axes | ('w', fn) world point at frame f"""
        t = spec[0]; sgn = k
        if t == 'hang':
            sw = 0.0
            for (w0, w1, per, lead, end) in s.walks:
                if w0 <= f <= w1:
                    ph = (f - w0) / float(per) * math.pi; sw = .13 * k * lead * math.cos(ph) * (1 if step(s.T['yaw'], f) >= 0 else -1) * min(1, (f - w0) / 3., (w1 - f) / 4. + .3)
            if yaw == 0: return Vector((S.x + sgn * (.075 + abs(sw) * .3), S.y, S.z - .325))
            return Vector((S.x + sgn * .035 + sw, S.y, S.z - .345 + abs(sw) * .25))
        if t == 'hip': return Vector((S.x + sgn * .055, S.y, S.z - .235)) if yaw == 0 else Vector((S.x + .04, S.y, S.z - .225))
        if t == 'at': return Vector((spec[1], S.y, spec[2]))
        if t == 'w':   # the point in the arm's plane that covers the world point for the lens; in front of the prop, never inside it
            P = spec[1](f); C = s.cam.matrix_world.translation; R = s.root.matrix_world; inv = R.inverted()
            c, p = inv @ C, inv @ P; y = min(S.y - .01, p.y - .02) if not (len(spec) > 2 and spec[2] == 'plane') else S.y - .01
            return L.inverted() @ (R @ c.lerp(p, (y - c.y) / (p.y - c.y)))
        raise ValueError(t)

    def shoulder(s, k, yaw):
        if yaw == 0: return Vector((k * .072 * s.girth, -.03, .285))
        nr = -1 if yaw > 0 else 1; fwd = 1 if yaw > 0 else -1
        return Vector((-fwd * .012, -.035, .285)) if k == nr else Vector((fwd * .062, .03, .285))

    # ---- bake ------------------------------------------------------------------------------------------------------------------------
    def bake(s):
        a, b = s.a, s.b; sc = bpy.context.scene; ch = s.ch; T = s.T; fr = range(a, b); s.plan_feet()
        rnd = random.Random(zlib.crc32(ch.encode())); p1, p2, w1, w2 = rnd.uniform(0, 6.28), rnd.uniform(0, 6.28), rnd.uniform(24, 31), rnd.uniform(37, 49)
        on = {f for f in fr if any(x <= f < y for x, y in s.show)}
        hz = {}
        for f in fr:
            br = s.breath * (.004 * math.sin(6.283 * f / w1 + p1)); bob = 0.0
            for (w0, wE, per, lead, end) in s.walks:
                if w0 <= f <= wE: bob += .020 * math.cos(2 * math.pi * (f - w0) / float(per)) * -1 * min(1, (wE - f) / 4.) - .012
            hz[f] = track(T['hip'], f) + br + bob
        put(curves(s.root, 'location', 3)[0], {f: track(T['x'], f) for f in fr}, a, b)
        put(curves(s.root, 'location', 3)[1], {f: track(T['y'], f) for f in fr}, a, b)
        put(curves(s.root, 'location', 3)[2], {f: track(T['z'], f) for f in fr}, a, b)
        W = curves(s.whole, 'location', 3); WS = curves(s.whole, 'scale', 3)
        for c in W: put(c, {f: 0.0 for f in fr}, a, b)
        for i, c in enumerate(WS): put(c, {f: s.size for f in fr}, a, b)
        LO = curves(s.lean, 'location', 3); LR = curves(s.lean, 'rotation_euler', 3)
        for i, c in enumerate(LO): put(c, {f: (track(T['hx'], f), 0.0, .646 + hz[f])[i] for f in fr}, a, b)
        for i, c in enumerate(LR): put(c, {f: (0.0, math.radians(track(T['lean'], f) + s.breath * .9 * math.sin(6.283 * f / w2 + p2)), 0.0)[i] for f in fr}, a, b)
        HL = curves(s.hp, 'location', 3); HR = curves(s.hp, 'rotation_euler', 3)
        for i, c in enumerate(HL): put(c, {f: (track(T['head'], f)[0], 0.0, .352 + track(T['head'], f)[1])[i] for f in fr}, a, b)
        for i, c in enumerate(HR): put(c, {f: (0.0, math.radians(track(T['head'], f)[2]), 0.0)[i] for f in fr}, a, b)
        keys = {n + str(k): {} for n in ('ap', 'b3', 'b3b', 'h3') for k in (1, -1)}; legs = {1: {}, -1: {}}; armon = {1: set(), -1: set()}
        up = Vector((0, 0, 1))
        for f in fr:
            sc.frame_set(f); L = s.lean.matrix_world.copy(); R = s.root.matrix_world.copy(); yaw = step(T['yaw'], f); nr = s.near(f)
            for k in (1, -1):
                S = s.shoulder(k, yaw); ks = s.arm[k]; i = max([j for j, x in enumerate(ks) if x[0] <= f] or [0])
                H = s.target(k, ks[i][1], f, yaw, L, S)
                if i + 1 < len(ks) and (len(ks[i + 1]) < 3 or f >= ks[i + 1][0] - ks[i + 1][2]):
                    n = ks[i + 1]; d = n[2] if len(n) > 2 else n[0] - ks[i][0]; u = sm((f - (n[0] - d)) / float(d))
                    H1 = s.target(k, n[1], f, yaw, L, S); a0, a1 = H - S, H1 - S   # the hand swings on an arc about the shoulder, so the arm never shrinks
                    r = a0.length + (a1.length - a0.length) * u; q = a0.lerp(a1, u); H = S + q.normalized() * (q.length * .45 + r * .55) if q.length > .02 else S + q
                    H.y = (S + q).y
                D = H - S; dist = math.hypot(D.x, D.z)
                if dist > .52: s.warn.append((f, k, round(dist, 2)))
                out = Vector((k if nr == 0 else (-1 if yaw > 0 else 1) * .5, 0, -.9)); perp = Vector((-D.z, 0, D.x)).normalized() if dist > 1e-4 else Vector((k, 0, 0))
                if nr and k == nr and D.z > -.12: out = Vector((0, 0, -1))
                if perp.dot(out) < 0: perp = -perp
                sag = 0.0
                for _ in range(80):
                    q1, q2 = S + D * .33 + perp * sag, S + D * .70 + perp * sag * .85
                    if (q1 - S).length + (q2 - q1).length + (H - q2).length >= ARM: break
                    sag += .003
                for n, v in (('ap', S), ('b3', q1), ('b3b', q2), ('h3', H)): keys[n + str(k)][f] = v
                if nr == 0 or k == nr or any(x <= f < y and q == k for q, x, y in s.far): armon[k].add(f)
            ly = yaw; fwd = 0 if ly == 0 else (1 if ly > 0 else -1)
            for k in (1, -1):
                x, y, h, u = s.foot(k, f); g = track(T['z'], f) + .016
                hx = k * (.048 if fwd == 0 else .026) * s.girth; hipP = L @ Vector((hx, .034 + (0 if k != nr else -.004), HIPDY))       # the whole tube starts behind the coat, or its top shows on the cloth like an opening
                toe = Vector((fwd or k * .55, 0, 0)); X = (R.to_3x3() @ Vector((1, 0, 0))).normalized(); Yb = (R.to_3x3() @ Vector((0, 1, 0))).normalized()
                ank = Vector((x, y, g + h)) + Yb * (.014 if k != nr else .006); t = ank + X * toe.x * .085 + up * (-.03 * math.sin(math.pi * u) if u and u < .6 else .02 * math.sin(math.pi * u) if u else 0)
                t.z = max(t.z, g); d = ank - hipP; dl = d.length; LG = LEG * s.size if fwd else min(LEG * s.size, dl * 1.012); bend = .5 * math.sqrt(max(0.0, LG * LG - dl * dl)) if dl < LG else 0.0
                side = X * (fwd or k * .8); kn = hipP.lerp(ank, .5) + (side - d.normalized() * side.dot(d.normalized())).normalized() * min(bend, .34)
                if dl > LG * 1.08: s.warn.append((f, 'leg', k, round(dl, 2)))
                legs[k][f] = (hipP, hipP.lerp(kn, .72), kn, kn.lerp(ank, .28), ank, t)
        for n, v in keys.items():
            for i, c in enumerate(curves(O[ch + '_' + n], 'location', 3)): put(c, {f: p[i] for f, p in v.items()}, a, b)
        s.legs(legs, on); s.cards(on, armon)
        if s.warn: print('PERF WARN', ch, s.warn[:12], len(s.warn))
        print('PERF', ch, a, b, 'feet', {k: len(v) for k, v in s.P.items()})

    def legs(s, legs, on):
        src = O[s.ch + '_n31']; R = src.data.bevel_depth
        for k in (1, -1):
            for n, idx in ((f'{s.ch}_wleg{k:+d}', (0, 1, 2, 3, 4)), (f'{s.ch}_wleg{k:+d}F', (4, 5))):
                o = O.get(n)
                if o is None or o.get('perf') is None:
                    if o: bpy.data.objects.remove(o)
                    cu = bpy.data.curves.new(n, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = R * (1.12 if n.endswith('F') else 1); cu.bevel_resolution = 4; cu.use_fill_caps = True; cu.resolution_u = 12
                    sp = cu.splines.new('POLY' if n.endswith('F') else 'NURBS'); sp.points.add(len(idx) - 1)
                    if not n.endswith('F'): sp.order_u = 3; sp.use_endpoint_u = True
                    o = bpy.data.objects.new(n, cu); link_like(o, src); cu.materials.append(src.data.materials[0]); o['perf'] = 1; o.visible_shadow = src.visible_shadow
                    o.hide_render = True; o.keyframe_insert('hide_render', frame=1300)
                ad = o.data.animation_data or o.data.animation_data_create()
                if not ad.action: ad.action = bpy.data.actions.new(n + 'pts')
                for j, i in enumerate(idx):
                    for c in range(4):
                        dp = f'splines[0].points[{j}].co'; fc = ad.action.fcurves.find(dp, index=c) or ad.action.fcurves.new(dp, index=c)
                        put(fc, {f: (tuple(legs[k][f][i]) + (1.0,))[c] for f in legs[k]}, s.a, s.b)
                hide(o, on, s.a, s.b)
        for n in ('', 'cap'):   # the old drawn legs are off
            for o in [o for o in O if re.match(re.escape(s.ch) + r'_(body_blegs|legstub)', o.name)]: hide(o, set(), s.a, s.b)

    def cards(s, on, armon):
        ch, kind = s.ch, s.kind; V, B = {}, {}
        for f in range(s.a, s.b):
            v = VIEW[step(s.T['yaw'], f)]; V.setdefault((step(s.T['face'], f), v[0]), set()).add(f); B.setdefault(v[1], set()).add(f)
        src = min((o for o in O if o.name.startswith(ch + '_d_') and not o.name.endswith('_SHW')), key=lambda o: ('~' in o.name or '+' in o.name, o.name))
        for o in [o for o in O if o.name.startswith(ch + '_d_') and not o.name.endswith('_SHW')]: hide(o, set(), s.a, s.b)
        for (key, v), fs in V.items():
            n = f'{ch}_d_{key}~{v}'; o = O.get(n)       # worn.py reads the view from this name
            if o is not None and not o.get('v2'): o.name = f'{ch}_d_old{key}~{v}'; o = None
            if o is None:
                o = src.copy(); o.data = src.data.copy(); o.name = n; o['v2'] = 1; link_like(o, src); p = card(kind, 'face2cards', f'{kind}_h_{key}@{v}.png'); setimg(o, s.skin(p, key) if s.skin else p)
                o.animation_data_clear(); o.hide_render = True; o.keyframe_insert('hide_render', frame=1300)
            hide(o, fs & on, s.a, s.b)
        bs = O[ch + '_btop']
        for o in [o for o in O if o.name.startswith(ch + '_btop') and not o.name.endswith('_SHW')]: hide(o, set(), s.a, s.b)
        for v, fs in B.items():
            n = f'{ch}_btop_y{v}'; o = O.get(n)       # the checks read the angle from this name
            if o is not None and not o.get('v2'): o.name = n.replace('_btop', '_oldtop'); hide(o, set(), s.a, s.b); o = None
            if o is None:
                o = bs.copy(); o.data = bs.data.copy(); o.name = n; o['v2'] = 1; link_like(o, bs); setimg(o, card(kind, 'bodycards', f'{kind}_btop_y{v}.png'))
                o.animation_data_clear(); o.scale = (s.girth, 1, 1); o.hide_render = True; o.keyframe_insert('hide_render', frame=1300)
            hide(o, fs & on, s.a, s.b)
        for k in (1, -1):
            for n in (f'_n3{k}', f'_h3{k}_hand'): hide(O[ch + n], armon[k] & on, s.a, s.b)
            for n in (f'_h3{k}_hand_open', f'_noodle{k}', f'_n3cap{k}', f'_arm{k}_armS', f'_arm{k}_arm'):
                if O.get(ch + n): hide(O[ch + n], set(), s.a, s.b)
        s.twin(on)
        for n in ('_head', '_shadow'):
            if O.get(ch + n): hide(O[ch + n], on, s.a, s.b)
        for n in ('_body',):
            if O.get(ch + n): hide(O[ch + n], set(), s.a, s.b)

    def twin(s, on):
        """the hidden shadow twin takes the pose of its owner; legs and arms are round tubes and throw their own shadow"""
        for o in [o for o in O if o.name.startswith(s.ch) and o.name.endswith('_SHW')]:
            src = O.get(o.name[:-4])
            if src is None or o.name == s.ch + '_SHW': continue
            if o.type == 'EMPTY' and src.type == 'EMPTY' and src.animation_data and src.animation_data.action:
                o.animation_data_create(); o.animation_data.action = src.animation_data.action
            if o.type == 'MESH': hide(o, on if re.search(r'_(btop|head)_SHW$', o.name) else set(), s.a, s.b)
        for n in ('_wleg+1', '_wleg-1', '_wleg+1F', '_wleg-1F', '_n31', '_n3-1'):
            if O.get(s.ch + n): O[s.ch + n].visible_shadow = False       # shadowfix.py gives them shadow twins
