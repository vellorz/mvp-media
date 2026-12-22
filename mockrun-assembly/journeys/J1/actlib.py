"""actlib.py (J1): tools to pose one bean-cast person by hand, frame by frame, on a finished blend. Used by act_soldiers.py.
Picture plane of the person's root (it faces the camera): x right, y away, z up. w = -1 / +1 is the arm or leg on the viewer's left / right from the front."""
import bpy, re, math, os
from mathutils import Vector, Matrix
O = bpy.data.objects; sc = bpy.context.scene; rad = math.radians


def track(keys):
    """[(frame, value or tuple, ease)] -> f(frame). E smooth, S fast start, I slow start, L even, H hard switch"""
    ks = [(k[0], k[1] if isinstance(k[1], tuple) else (k[1],), k[2] if len(k) > 2 else 'E') for k in keys]
    def at(f):
        if f <= ks[0][0]: return ks[0][1]
        for (f0, v0, _), (f1, v1, m) in zip(ks, ks[1:]):
            if f <= f1:
                u = (f - f0) / (f1 - f0); u = {'E': u * u * (3 - 2 * u), 'S': 1 - (1 - u) ** 3, 'L': u, 'H': 0 if u < 1 else 1, 'I': u * u}[m]
                return tuple(p + (q - p) * u for p, q in zip(v0, v1))
        return ks[-1][1]
    return at


def keys(o, path, F, vals):
    """o's `path` = vals on the frames F (even steps), older keys inside F are dropped"""
    ad = o.animation_data or o.animation_data_create()
    if ad.action is None: ad.action = bpy.data.actions.new(o.name + '_act')
    elif ad.action.users > 1: ad.action = ad.action.copy()
    for i in range(len(vals[0])):
        fc = ad.action.fcurves.find(path, index=i)
        if fc: ad.action.fcurves.remove(fc)
        fc = ad.action.fcurves.new(path, index=i); fc.keyframe_points.add(len(F)); fc.keyframe_points.foreach_set('co', [z for f, v in zip(F, vals) for z in (f, v[i])])
        for k in fc.keyframe_points: k.interpolation = 'LINEAR'
        fc.update()


def vis(o, on):
    """visible exactly on the frames in `on`"""
    ad = o.animation_data or o.animation_data_create()
    if ad.action is None: ad.action = bpy.data.actions.new(o.name + '_vis')
    elif ad.action.users > 1: ad.action = ad.action.copy()
    fc = ad.action.fcurves.find('hide_render')
    if fc: ad.action.fcurves.remove(fc)
    fc = ad.action.fcurves.new('hide_render'); last = None
    for f in range(sc.frame_start - 1, sc.frame_end + 2):
        v = 0. if f in on else 1.
        if v != last: fc.keyframe_points.insert(f, v).interpolation = 'CONSTANT'; last = v
    fc.update()


def join(c, o, like):
    """o into c with the light-link state of `like`: a plain 'include' member in an exclude list turns that light off for the whole set"""
    c.objects.link(o); L = c.collection_objects; nm = [x.name for x in c.objects]; L[nm.index(o.name)].light_linking.link_state = L[nm.index(like.name)].light_linking.link_state


def link(o, like):
    for c in list(o.users_collection): c.objects.unlink(o)
    for c in like.users_collection: join(c, o, like)


def solve(S, H, side, L=.18, low=False):
    d = H - S; D = min(max(d.length, 1e-4), 2 * L * .995); h = math.sqrt(max(0, L * L - D * D / 4)); n = Vector((-d.z, 0, d.x)).normalized()
    return S + d * .5 + n * h * ((-1 if n.z > 0 else 1) if low or d.x * side < -.12 else (1 if n.x * side >= 0 else -1))


def perp(d): return Vector((-d.z, 0, d.x)).normalized()


def tube(name, bevel, n, order, mat, parent, like):
    d = bpy.data.curves.new(name, 'CURVE'); d.dimensions = '3D'; d.bevel_depth = bevel; d.bevel_resolution = 4; d.use_fill_caps = True; s = d.splines.new('NURBS'); s.points.add(n - 1); s.order_u = order; s.use_endpoint_u = True; s.resolution_u = 10
    o = bpy.data.objects.new(name, d); d.materials.append(mat); link(o, like); o.parent = parent; o.hide_render = True; return o


def key_points(o, F, pts):
    d = o.data; d.animation_data_create(); d.animation_data.action = bpy.data.actions.new(o.name + '_pts')
    for i in range(len(pts[0])):
        for ax in range(3):
            fc = d.animation_data.action.fcurves.new(f'splines[0].points[{i}].co', index=ax); fc.keyframe_points.add(len(F)); fc.keyframe_points.foreach_set('co', [z for f, p in zip(F, pts) for z in (f, p[i][ax])])
            for k in fc.keyframe_points: k.interpolation = 'LINEAR'
            fc.update()
        d.splines[0].points[i].co[3] = 1.


def ink(name, c):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*c, 1); u = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0], u.inputs[0]); return m


def ground(x, y, z=.6):
    """floor height under (x, y), characters and effects skipped"""
    dg = bpy.context.evaluated_depsgraph_get(); o_ = Vector((x, y, z))
    for _ in range(14):
        hit, loc, nrm, _i, ob, _m = sc.ray_cast(dg, o_, Vector((0, 0, -1)))
        if not hit: return 0.
        if any(c.name.startswith(('CHR_', 'SHC_', 'FX', 'BUB')) for c in ob.users_collection) or ob.name.startswith(('S0', 'recipe', 'KEY', 'GATE_leaf', 'fx')) or nrm.z < .5: o_ = loc - Vector((0, 0, .002)); continue
        return loc.z
    return 0.


class Actor:
    cuts = (215, 261)
    """P[f] = dict(pos world Vector, body (x, z, tilt), head (x, z, tilt), yaw, hand {-1: (x, z) | world Vector, 1: ...}, foot {-1: world Vector + lift, 1: ...}, face)"""
    def __init__(s, C, kind, cam, FR, KIT, faces, hats=None):
        s.C, s.kind, s.F, s.KIT, s.faces, s.hats = C, kind, FR, KIT, faces, hats; s.root = O[C]; s.lean, s.hp = O[C + '_lean'], O[C + '_hp']; s.btop = next(O[n] for n in (C + '_btop', C + '_btop_y+030', C + '_btop_y-030') if n in O)
        s.LZ, s.HZ = O[C + '_lean_SHW'].location.z, .352; s.cam = {}
        for f in FR: sc.frame_set(f); s.cam[f] = cam.matrix_world.translation.copy()
    def axes(s, f, p):
        t = s.cam[f] - p; t.z = 0; t.normalize(); return Vector((-t.y, t.x, 0)), -t
    def local(s, f, p, w):
        """world point -> the root's picture-plane frame (root at p)"""
        X, Y = s.axes(f, p); d = w - p; return Vector((d.dot(X), d.dot(Y), d.z))
    def to_body(s, q, b):
        """root frame -> torso empty (undo its move and tilt)"""
        d = q - Vector((b[0], 0, s.LZ + b[1])); return Matrix.Rotation(-rad(b[2]), 3, 'Y') @ d
    def from_body(s, q, b): return Matrix.Rotation(rad(b[2]), 3, 'Y') @ Vector(q) + Vector((b[0], 0, s.LZ + b[1]))
    def world(s, f, p, q): X, Y = s.axes(f, p); return p + X * q.x + Y * q.y + Vector((0, 0, q.z))
    def near(s, f): y = int(round(s.P[f]['yaw'] / 15.) * 15); return -1 if y > 16 else 1 if y < -16 else 0
    def torso(s, y, sfx):
        nm = s.C + '_btop' + ('' if y == 0 else '_y%+04d' % y) + sfx
        if nm in O: return O[nm]
        src = next(O[n] for n in (s.C + '_btop_y+030' + sfx, s.C + '_btop_y-030' + sfx, s.C + '_btop' + sfx) if n in O); o = src.copy(); o.data = src.data.copy(); o.name = nm; o.animation_data_clear()
        for c in src.users_collection: join(c, o, src)
        for sl in o.material_slots:
            sl.material = sl.material.copy()
            for n in sl.material.node_tree.nodes:
                if n.type == 'TEX_IMAGE' and 'btop' in (n.image.filepath + n.image.name): n.image = bpy.data.images.load(f'{s.KIT}/bodycards/{s.kind}_btop_y{y:+04d}.png', check_existing=True)
        return o
    def card(s, src, nm, png, on, dy=0):
        o = src.copy(); o.data = src.data.copy(); o.name = nm; o.animation_data_clear(); o.hide_render = True; link(o, src); m = src.material_slots[0].material.copy(); o.material_slots[0].material = m; o.location.y += dy; o.scale = s.dscale
        for n in m.node_tree.nodes:
            if n.type == 'TEX_IMAGE': n.image = bpy.data.images.load(png, check_existing=True)
        vis(o, on); return o
    def build(s, P, SHOW, swap_y=None):
        """write every key; SHOW = frames he is on set"""
        s.P = P; F, C = s.F, s.C; on = set(SHOW)
        keys(s.root, 'location', F, [tuple(P[f]['pos']) for f in F])
        for sfx in ('', '_SHW'):
            o = O[C + '_whole' + sfx]; o.rotation_mode = 'XYZ'; keys(o, 'location', F, [(0, 0, 0)] * len(F)); keys(o, 'rotation_euler', F, [(0, 0, 0)] * len(F)); keys(o, 'scale', F, [(1, 1, 1)] * len(F))
            o = O[C + '_lean' + sfx]; o.rotation_mode = 'XYZ'; keys(o, 'location', F, [(P[f]['body'][0], 0, s.LZ + P[f]['body'][1]) for f in F]); keys(o, 'rotation_euler', F, [(0, rad(P[f]['body'][2]), 0) for f in F]); keys(o, 'scale', F, [(1, 1, 1)] * len(F))
            o = O[C + '_hp' + sfx]; o.rotation_mode = 'XYZ'; keys(o, 'location', F, [(P[f]['head'][0], 0, s.HZ + P[f]['head'][1]) for f in F]); keys(o, 'rotation_euler', F, [(0, rad(P[f]['head'][2]), 0) for f in F]); keys(o, 'scale', F, [(1, 1, 1)] * len(F))
        Y = {f: int(round(P[f]['yaw'] / 15.) * 15) for f in F}
        for sfx in ('', '_SHW'):
            for y in set(Y.values()): s.torso(y, sfx)
            for o in [o for o in O if re.fullmatch(re.escape(C) + r'_btop(_y[+-]\d+)?' + sfx, o.name)]:
                m = re.search(r'_y([+-]\d+)', o.name); y = int(m.group(1)) if m else 0; vis(o, {f for f in F if Y[f] == y} & on)
                if o.animation_data.action.fcurves.find('scale'): [o.animation_data.action.fcurves.remove(c) for c in list(o.animation_data.action.fcurves) if c.data_path != 'hide_render']
                o.scale = (1, 1, 1); o.location = (0, 0, -.075); o.rotation_euler = (0, 0, 0)
        view = lambda f: (lambda y: 'B' if abs(y) > 130 else 'F' if abs(y) < 22 else ('QR' if y > 0 else 'QL') if abs(y) < 75 else ('PR' if y > 0 else 'PL'))(P[f]['yaw'])
        FV = {f: ('back' if view(f) == 'B' else P[f]['face'], view(f)) for f in F}; old = [o for o in O if o.name.startswith(C + '_d_') and o.type in ('MESH', 'EMPTY')]; tm = next(o for o in old if o.type == 'MESH' and not o.name.endswith('_SHW')); s.dscale = (1, 1, 1)
        for o in old: vis(o, set())
        for k, v in sorted(set(FV.values())): s.card(tm, f'{C}_d_act_{k}~{v}', next(p for p in (f'{d}/{s.kind}_h_{k}@{v}.png' for d in s.faces) if os.path.exists(p)), {f for f in F if FV[f] == (k, v)} & on).location = (0, -.012, tm.location.z)
        if s.hats:
            for v in sorted({v for _, v in FV.values()}):
                o = s.card(tm, f'{C}_hat~{v}', f'{s.hats}/{v}_hat.png', {f for f in F if FV[f][1] == v} & on); o.rotation_mode = 'XYZ'; z = tm.location.z
                keys(o, 'location', F, [(P[f]['hat'][0], -.016, z + P[f]['hat'][1]) for f in F]); keys(o, 'rotation_euler', F, [(0, rad(P[f]['hat'][2]), 0) for f in F])
        for n in ('_head', '_head_SHW'):
            if C + n in O: vis(O[C + n], on)
        s.hands = {}; T = O[C + '_n31'].data.materials[0]
        for w in (-1, 1):
            E = [O[C + n % w] for n in ('_ap%d', '_b3%d', '_b3b%d', '_h3%d')]; K = [[], [], [], []]
            RAW, EL = {}, {}
            for f in F:
                p = P[f]; h = p['hand'][w]; S = Vector((w * .062 * math.cos(rad(p['yaw'])), 0, .285)); q = s.to_body(s.local(f, p['pos'], Vector(h)), p['body']) if len(h) == 3 else Vector((h[0], 0, h[1])); H = Vector((q.x, 0, q.z)); RAW[f] = (solve(S, H, w, p.get('arm', .18), p.get('low', False)) - (S + H) / 2).dot(perp(H - S))
            for f in F:                                          # elbow path without snaps, never across a cut
                a_ = max([c for c in s.cuts if c <= f] or [F[0]]); b_ = min([c for c in s.cuts if c > f] or [F[-1] + 1]) - 1; W_ = [(g, 3 - abs(g - f)) for g in range(max(a_, f - 2), min(b_, f + 2) + 1)]; EL[f] = sum(RAW[g] * k for g, k in W_) / sum(k for _, k in W_)
            for f in F:
                p = P[f]; nr = s.near(f); h = p['hand'][w]; S = Vector((w * .062 * math.cos(rad(p['yaw'])), 0, .285)); y = -.052 if nr in (w, 0) else .03
                if len(h) == 3: q = s.to_body(s.local(f, p['pos'], Vector(h)), p['body']); yh = min(q.y, 9)
                else: q = Vector((h[0], 0, h[1])); yh = (y - .034 if nr in (w, 0) else y) + .003 * w      # hand cards never at one depth
                H = Vector((q.x, 0, q.z)); e = (S + H) / 2 + perp(H - S) * EL[f]; s.hands[(f, w)] = Vector((H.x, yh, H.z))
                if (H - S).length > 2 * p.get('arm', .18) + .01: print('REACH', C, f, w, round((H - S).length, 3))
                ym = y if len(h) == 2 else (y + yh) / 2
                for k, (v, yy) in enumerate(((S, -.022 if y < 0 else .02), (e + (S - e) * .22, y), (e + (H - e) * .22, ym), (H, yh))): K[k].append((v.x, yy, v.z))
            for o, v in zip(E, K): keys(o, 'location', F, v)
            show = {f for f in F if s.near(f) in (0, w)} & on
            for n in ('_n3%d', '_h3%d_hand', '_n3cap%d', '_h3%d_hand_SHW'):
                if C + n % w in O: vis(O[C + n % w], show)
            for n in ('_h3%d_hand_open', '_noodle%d', '_h3%d_hand_open_SHW'):
                if C + n % w in O: vis(O[C + n % w], set())
            O[C + '_n3%d' % w].data.bevel_depth = .0128
            o = O[C + '_h3%d_hand' % w]; o.scale = (1, 1, 1)
        for o in list(O):
            if re.match(re.escape(C) + r'_(wleg|body)', o.name): vis(o, set())
        for w in (-1, 1):
            leg, foot = tube(f'{C}_actleg{w:+d}', .0137, 3, 3, T, s.root, s.btop), tube(f'{C}_actfoot{w:+d}', .0158, 3, 3, T, s.root, s.btop); A, B = [], []
            for f in F:
                p = P[f]; b, y = p['body'], p['yaw']; q = p['foot'][w]; lift, heel = p['lift'][w]; turn = 1 if y > 7 else -1 if y < -7 else w
                g = s.local(f, p['pos'], q); hip = s.from_body((w * .042 * (1 if abs(y) < 45 else .5), 0, -.07), b); hip.y = .006
                ank = Vector((g.x, g.y, g.z + .028 + lift + heel)); toe = Vector((g.x + turn * .098, g.y - .012, g.z + .0158 + .7 * lift)); Lg = p.get('leg', .282)
                d = ank - hip; D = min(math.hypot(d.x, d.z), 2 * Lg * .9995); h = math.sqrt(max(0, Lg * Lg - D * D / 4)); mid = (hip + ank) / 2 + Vector((turn * h * (1.15 if abs(y) > 7 else .5), 0, 0)); A.append((hip, mid, ank)); B.append((ank, ank.lerp(toe, .35), toe))
            key_points(leg, F, A); key_points(foot, F, B); vis(leg, on); vis(foot, on)
