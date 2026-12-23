"""rig.py (videokit): one clean rig for the card characters, built from the drawings, nothing taken over from old blends.
Head and body are flat drawings that always face the lens; arms and legs are round ink tubes with constant length; every frame is keyed.
Light on the drawings is painted by one shared node group (set per shot with light()), so there is no noise and no black card.
Floor shadows come from hidden solid bodies and from the tubes themselves.
Units: metres of the set; an adult is about 1.30 high. A character's local +x is screen right, local -y points at the lens.
Character angle (yaw): 0 front, 45/-45 three-quarter to screen right/left, 75/-75 side, 180 back."""
import json, bpy, math, os, random, re, zlib, armrule, numpy as np
from mathutils import Vector, Matrix
CF = os.environ.get('CHARFIX', '/home/user/w/cf/charfix')
KITS = [os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cards'), CF + '/kit_new', CF + '/kit_draft', CF + '/kit_lisbon', CF + '/kit_cast2', CF + '/views19']
INK = (.028, .017, .022)
HERE_FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dancing-script.woff')      # handwriting (open licence, see the file beside it)
VIEW = {0: ('F', '+000'), 45: ('QR', '+045'), -45: ('QL', '-045'), 75: ('PR', '+075'), -75: ('PL', '-075'), 180: ('B', '+180')}
ARM, LEG, HIPDY, PIV, NECK, TUBE = .31, .575, -.055, .646, .352, .0180


def sm(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)


def track(keys, f):
    """eased value of [(frame, value[, 'lin'|'out'|'in'|'over'])]; the mode belongs to the move that ARRIVES at that key"""
    if f <= keys[0][0]: return keys[0][1]
    for k0, k1 in zip(keys, keys[1:]):
        a, va, b, vb = k0[0], k0[1], k1[0], k1[1]
        if f < b:
            t = (f - a) / float(b - a); m = k1[2] if len(k1) > 2 else ''
            u = t if m == 'lin' else 1 - (1 - t) ** 2.4 if m == 'out' else t ** 2.4 if m == 'in' else (1 + 2.2 * (t - 1) ** 3 + 1.2 * (t - 1) ** 2) if m == 'over' else sm(t)
            return tuple(x + (y - x) * u for x, y in zip(va, vb)) if isinstance(va, (tuple, list)) else va + (vb - va) * u
    return keys[-1][1]


def step(keys, f):
    v = keys[0][1]
    for k in keys:
        if f >= k[0]: v = k[1]
    return v


def coll(name, parent=None):
    c = bpy.data.collections.get(name) or bpy.data.collections.new(name); p = parent or bpy.context.scene.collection
    if c.name not in [x.name for x in p.children] and not any(c.name in [y.name for y in q.children] for q in bpy.data.collections): p.children.link(c)
    return c


def fcs(o, path, n=1):
    ad = o.animation_data or o.animation_data_create()
    if not ad.action: ad.action = bpy.data.actions.new(o.name)
    return [ad.action.fcurves.find(path, index=i) or ad.action.fcurves.new(path, index=i) for i in range(n)]


def put(fc, d, const=False):
    """bulk keys {frame: value}; runs of one value are thinned to their ends"""
    F = sorted(d); keep = [f for i, f in enumerate(F) if i in (0, len(F) - 1) or (abs(d[F[i - 1]] - d[f]) > 1e-6) or (not const and abs(d[F[i + 1]] - d[f]) > 1e-6)]
    fc.keyframe_points.clear(); fc.keyframe_points.add(len(keep)); co = [x for f in keep for x in (f, d[f])]; fc.keyframe_points.foreach_set('co', co)
    for k in fc.keyframe_points: k.interpolation = 'CONSTANT' if const else 'LINEAR'
    fc.update()


def keyxyz(o, path, d):
    for i, c in enumerate(fcs(o, path, 3)): put(c, {f: v[i] for f, v in d.items()})


def show(o, on, lo, hi):
    """o renders on the frames in `on` only"""
    d = {f: 0.0 if f in on else 1.0 for f in range(lo, hi)}; d[lo - 1] = 1.0; d[hi] = 1.0; put(fcs(o, 'hide_render')[0], d, True); o.hide_render = True


# ---- painted light -------------------------------------------------------------------------------------------------------------------------
def lightgroup():
    g = bpy.data.node_groups.get('RK_LIGHT')
    if g: return g
    g = bpy.data.node_groups.new('RK_LIGHT', 'ShaderNodeTree'); N, L = g.nodes, g.links
    I = g.interface; I.new_socket('Color', in_out='INPUT', socket_type='NodeSocketColor'); I.new_socket('Round', in_out='INPUT', socket_type='NodeSocketVector'); I.new_socket('Face', in_out='INPUT', socket_type='NodeSocketFloat')
    I.new_socket('Color', in_out='OUTPUT', socket_type='NodeSocketColor'); gi, go = N.new('NodeGroupInput'), N.new('NodeGroupOutput')
    def val(n, v): x = N.new('ShaderNodeValue'); x.name = n; x.outputs[0].default_value = v; return x.outputs[0]
    def rgb(p, v):
        c = N.new('ShaderNodeCombineColor')
        for i, a in enumerate('RGB'): L.new(val(p + a, v[i]), c.inputs[i])
        return c.outputs[0]
    d = N.new('ShaderNodeCombineXYZ')
    for i, (a, v) in enumerate((('X', -.6), ('Y', -.5), ('Z', .6))): L.new(val('L' + a, v), d.inputs[i])
    vt = N.new('ShaderNodeVectorTransform'); vt.vector_type = 'NORMAL'; vt.convert_from, vt.convert_to = 'OBJECT', 'WORLD'; L.new(gi.outputs['Round'], vt.inputs[0])
    nn, dn = N.new('ShaderNodeVectorMath'), N.new('ShaderNodeVectorMath'); nn.operation = dn.operation = 'NORMALIZE'; L.new(vt.outputs[0], nn.inputs[0]); L.new(d.outputs[0], dn.inputs[0])
    dt = N.new('ShaderNodeVectorMath'); dt.operation = 'DOT_PRODUCT'; L.new(nn.outputs[0], dt.inputs[0]); L.new(dn.outputs[0], dt.inputs[1])
    mr = N.new('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'; mr.inputs['From Min'].default_value = -.55; mr.inputs['From Max'].default_value = .45; L.new(dt.outputs['Value'], mr.inputs[0])
    lit, shB, shF = rgb('LIT', (1.04, 1.0, .95)), rgb('SHB', (.52, .53, .62)), rgb('SHF', (.74, .76, .85))
    def mix(f, a, b, bl='MIX'):
        m = N.new('ShaderNodeMix'); m.data_type = 'RGBA'; m.blend_type = bl
        if isinstance(f, float): m.inputs[0].default_value = f
        else: L.new(f, m.inputs[0])
        L.new(a, m.inputs[6]); L.new(b, m.inputs[7]); return m.outputs[2]
    sh = mix(gi.outputs['Face'], shB, shF); L.new(mix(1.0, gi.outputs['Color'], mix(mr.outputs[0], sh, lit), 'MULTIPLY'), go.inputs[0]); return g


def light(f, d, lit=(1.04, 1.0, .95), body=(.52, .53, .62), face=(.74, .76, .85)):
    """light on every character from frame f on: d = direction TOWARDS the lamp (world), colours multiply the drawing"""
    g = lightgroup(); d = Vector(d).normalized()
    for n, v in [('LX', d.x), ('LY', d.y), ('LZ', d.z)] + [(p + a, c[i]) for p, c in (('LIT', lit), ('SHB', body), ('SHF', face)) for i, a in enumerate('RGB')]:
        s = g.nodes[n].outputs[0]; s.default_value = v; s.keyframe_insert('default_value', frame=f)
    for fc in g.animation_data.action.fcurves:
        for k in fc.keyframe_points: k.interpolation = 'CONSTANT'


def cardmat(path, face=0.0, gain=1.0, round_=(0, 0, 1, 1)):
    if 'face2cards' in path: import facefix; path = facefix.clean(path)
    if '_btop' in path: import facefix; path = facefix.hem(path)
    n = 'RKC_' + os.path.basename(path); m = bpy.data.materials.get(n)
    if m: return m
    m = bpy.data.materials.new(n); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; N.clear()
    tx = N.new('ShaderNodeTexImage'); im = bpy.data.images.load(path, check_existing=True); im.pack(); tx.image = im; tx.extension = 'CLIP'
    tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeVectorMath'); mp.operation = 'SUBTRACT'; mp.inputs[1].default_value = (round_[0], 0, round_[1]); dv = N.new('ShaderNodeVectorMath'); dv.operation = 'DIVIDE'; dv.inputs[1].default_value = (round_[2], 1, round_[3])
    ad = N.new('ShaderNodeVectorMath'); ad.operation = 'ADD'; ad.inputs[1].default_value = (0, -.75, 0); L.new(tc.outputs['Object'], mp.inputs[0]); L.new(mp.outputs[0], dv.inputs[0]); L.new(dv.outputs[0], ad.inputs[0])
    g = N.new('ShaderNodeGroup'); g.node_tree = lightgroup(); L.new(tx.outputs[0], g.inputs['Color']); L.new(ad.outputs[0], g.inputs['Round']); g.inputs['Face'].default_value = face
    em = N.new('ShaderNodeEmission'); em.inputs[1].default_value = gain; L.new(g.outputs[0], em.inputs[0]); tr = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader'); out = N.new('ShaderNodeOutputMaterial')
    L.new(tx.outputs[1], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0]); m.use_backface_culling = False; return m


def flatmat(name, rgb, gain=1.0):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; N.clear(); e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = (*rgb, 1); e.inputs[1].default_value = gain; o = N.new('ShaderNodeOutputMaterial'); L.new(e.outputs[0], o.inputs[0]); return m


def quad(name, w, h, mat, c):
    me = bpy.data.meshes.new(name); me.from_pydata([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new()
    for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[i].uv = q
    me.materials.append(mat); o = bpy.data.objects.new(name, me); c.objects.link(o); noshadow(o); return o


def noshadow(o): o.visible_shadow = o.visible_diffuse = o.visible_glossy = o.visible_transmission = False


def ball(name, c, sc):
    me = bpy.data.meshes.new(name); import bmesh; bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=10, radius=1); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); c.objects.link(o); o.scale = sc
    o.visible_camera = o.visible_diffuse = o.visible_glossy = o.visible_transmission = False; return o


def find(sub, name):
    for d in KITS:
        p = os.path.join(d, sub, name)
        if os.path.exists(p): return p
    raise FileNotFoundError(name)


def thick(p, px=9):
    """the same card with a heavier ink line round the outside, like Rick's (a third thicker than the traced one); made once, kept in cards/thick"""
    q = os.path.join(KITS[0], 'thick', os.path.basename(p))
    if not os.path.exists(q):
        from PIL import Image, ImageFilter
        im = Image.open(p).convert('RGBA'); a = im.getchannel('A'); g = a.filter(ImageFilter.MaxFilter(2 * px + 1)).filter(ImageFilter.GaussianBlur(1.6)); o = Image.new('RGBA', im.size, (46, 30, 38, 0)); o.putalpha(g); o.alpha_composite(im); o.putalpha(g); os.makedirs(os.path.dirname(q), exist_ok=True); o.save(q + '.%d.tmp.png' % os.getpid()); os.replace(q + '.%d.tmp.png' % os.getpid(), q)
    return q


ACT = []      # every baked person, for check.py


class Hand(dict):
    """hand positions per frame. Asking for a hand whose arm is hidden behind the body is a FLOATING PROP: reported when the blend is saved (HIDDEN)"""
    LOG = {}

    ASK = None      # hold() listens here: every hand a prop asks for on a frame is a hand that holds it

    def __getitem__(s, f):
        if Hand.ASK is not None: Hand.ASK.add(s.tag)
        if f not in s.on: Hand.LOG.setdefault(s.tag, set()).add(f)
        return dict.__getitem__(s, f)


class Actor:
    """a = Actor('scientist', head='baker3', body='extra3'); a.set(x=[...], ...); a.arm[1] = [...]; a.walk(...); a.bake(f0, f1, cam)
    tracks: x y z lean(deg, + to screen right) hip(+-height) hx head(dx, dz, deg) yaw face size; arms per side 1 = screen right, -1 = screen left (front view)
    arm key = (frame, spec[, frames the move takes]); specs: ('hang',) ('hip',) ('at', x, z) in body space ('w', fn(f)->world point) ('b', x, z) same as at, mirrored to the facing side"""
    def __init__(s, name, head, body=None, size=1.0, girth=1.0, seed=None):
        s.n, s.hk, s.bk, s.size, s.girth = name, head, body or head, size, girth; s.c = coll('CAST'); s.rnd = random.Random(zlib.crc32((name + str(seed or '')).encode()))
        s.T = dict(x=[(0, 0.0)], y=[(0, 0.0)], z=[(0, 0.0)], lean=[(0, 0.0)], hip=[(0, 0.0)], hx=[(0, 0.0)], head=[(0, (0.0, 0.0, 0.0))], yaw=[(0, 0)], face=[(0, 'neutral')], turn=[(0, 0.0)])
        s.arm = {1: [(0, ('hang',))], -1: [(0, ('hang',))]}; s.feet = {}; s.walks = []; s.far = []; s.span = None; s.breath = 1.0; s.warn = []; s.worn = []; s.blinks = True; s.rel = None; s.legpose = []; s.hand = {1: 'hand', -1: 'hand'}; s.nolegs = []; s.hats = []; s.plant = []
        e = lambda n, p=None: s._empty(n, p); s.root = e('root'); s.lean = e('lean', s.root); s.hp = e('hp', s.lean); s.h = {k: e(f'h{k:+d}', s.lean) for k in (1, -1)}

    def _empty(s, n, p):
        o = bpy.data.objects.new(f'{s.n}_{n}', None); o.empty_display_size = .05; s.c.objects.link(o); o.parent = p; return o

    def hat(s, png, w, z=.29, dx=0.0, tilt=0.0, stiff=.16, damp=.72, frames=None, y=-.016):
        """a drawn hat that sits on the head and hops, tips and settles after the head (spring). w = width in metres of the card, z = height of its bottom edge over the neck"""
        s.hats.append((png, w, z, dx, tilt, stiff, damp, frames, y)); return s

    def bakehats(s, a, b, on):
        for i, (png, w, z, dx, tilt, st, da, fr, yy) in enumerate(s.hats):
            p = os.path.join(KITS[0], 'hats', png + '.png'); im = bpy.data.images.load(p, check_existing=True); h = w * im.size[1] / im.size[0]; o = quad(f'{s.n}_hat{i}_{png}', w, h, cardmat(p, 0.0, 1.0, (0, 0, w * .5, h * .7)), s.c); o.parent = s.hp; L, Ro = {}, {}; py = s.HM[a].translation.z; v = 0.0; u = 0.0; px = s.T['x']; q = 0.0; qv = 0.0; lx = track(px, a); vz0 = 0.0
            for f in range(a, b):
                nz = s.HM[f].translation.z; vz = nz - py; py = nz; jump = abs(vz) > .25; acc = 0.0 if jump else vz - vz0; vz0 = 0.0 if jump else vz; v = (v - acc) * da - st * u; u += v
                if u < 0: u, v = 0.0, abs(v) * .35
                x = track(px, f); dxv = x - lx; lx = x; qv = (qv - dxv * 60 * .12 - q * .10) * .80; q += qv; q = max(-9, min(9, q)); L[f] = (dx + s.hatoff[0], yy - i * .003, z + h / 2 + min(u, .10)); Ro[f] = (0, math.radians(tilt + q + u * 60), 0)
            keyxyz(o, 'location', L); keyxyz(o, 'rotation_euler', Ro); vis = {f for f in on if fr is None or any(x <= f < y for x, y in fr)}; show(o, vis, a, b)

    hatoff = (0.0, 0.0)

    KIN = dict(happy='content', content='happy', smile='happy', open_smile='happy', grin='happy', cheesy_grin='happy', laugh='happy', innocent='smile', proud='content', smug='smug_grin', smug_grin='smug', deadpan='side_eye', side_eye='deadpan', neutral='side_eye', skeptical='deadpan', annoyed='side_eye', determined='stern', stern='determined', angry='determined', angry_teeth='angry', shout='angry_teeth', shock='surprise', surprise='shock', stunned='surprise', terrified='worried', panic='terrified', worried='nervous', nervous='worried', squeeze='wince', wince='squeeze', effort='squeeze', starstruck='open_smile', sad='worried', sad_tears='sad', dazed='surprise', look_up='surprise', look_down='content', fired_up='grin', eager='smile', queasy='worried', sigh='annoyed', whistle='content', blink='content')

    def stir(s, F, a, b):
        """nobody freezes: a face held longer than 42 frames changes to its nearest kin and back, every 20 to 32 frames (Rick: middle 21, 90 % under 63)"""
        i = a
        while i < b:
            j = i
            while j < b and F[j] == F[i]: j += 1
            k = s.KIN.get(F[i])
            if j - i > 42 and k and s.has(k, F, i):
                q = i + s.rnd.randint(20, 30); on = True
                while q < j - 8:
                    n = min(j, q + s.rnd.randint(18, 28)); n = j if j - n < 10 else n
                    if on:
                        for f in range(q, n): F[f] = k
                    on = not on; q = n
            i = j

    OWN = {}      # {actor: {face: face}}: a lead keeps one own face; other moods fall back on it (Rick: 2 to 9 faces per lead)

    def own(s, n): return s.OWN.get(s.n, {}).get(n, n)

    def set(s, **k):
        if 'face' in k: k['face'] = [(t[0], s.own(t[1])) + tuple(t[2:]) for t in k['face']]
        s.T.update(k); return s

    hops, hopt = (), None
    ground = None      # f(x, y): height of the ground under each foot (a slope)

    def hopat(s, f):
        """hops = [(take-off frame, height, frames in the air)]: crouch, push-off, knees tucked in the air, soft landing. Returns lift, hip change, foot tuck"""
        dz = dh = tk = 0.0; f = s.hopt(f) if s.hopt else f
        for t, h, n in s.hops:
            d = .035 + .30 * h; u = (f - t) / float(n)
            if t - 7 <= f < t: dh = min(dh, -d * (sm((f - t + 7) / 4.) if f < t - 2 else 1 - .55 * (f - t + 3) / 3.))
            elif 0 <= u < 1: dz = 4 * h * u * (1 - u); dh = .02 * (1 - u) * (u > 0); tk = (.05 + .28 * h) * math.sin(math.pi * u) ** 1.3
            elif t + n <= f < t + n + 9: v = f - t - n; dh = min(dh, -d * (sm((v + 1.2) / 3.) if v < 3 else 1 - sm((v - 3) / 6.)))
        return dz, dh, tk

    def walk(s, f0, f1, per=8, lead=1, end=None): s.walks.append((f0, f1, per, lead, end or {})); return s

    def talk(s, words, base, shapes='DOLTPDTO', every=4):
        """mouth moves on [(f0, f1), ...] over the face `base`; closed between"""
        base = s.own(base)
        F = s.T['face'] = list(s.T['face']); i = 0; own = all(os.path.exists(os.path.join(KITS[-3], 'face2cards', f'{s.hk}_h_{base}+t{c}@F.png')) for c in 'DO'); name = (lambda c: f'{base}+t{c}') if own else (lambda c: dict(D='talk_D', O='talk_o', L='talk_lens', T='talk_teeth', P='talk_pursed')[c])
        for a, b in words:
            f = a
            while f < b: F.append((f, name(shapes[i % len(shapes)]))); i += 1; f += every + (i % 2)
            F.append((b, base))
        F.sort(key=lambda t: t[0]); return s

    # feet -------------------------------------------------------------------------------------------------------------------------------------
    def plan_feet(s, a):
        P = {k: list(v) for k, v in s.feet.items()}; x0, y0 = track(s.T['x'], a), track(s.T['y'], a); v = step(s.T['yaw'], a)
        for k in (1, -1): P.setdefault(k, []); P[k].insert(0, (a - 99, a - 98, x0 + k * .055 * s.size, y0))
        for (w0, w1, per, lead, end) in s.walks:
            for n in range(int(math.ceil((w1 - w0) / float(per))) + 1):
                t = w0 + n * per; k = lead if n % 2 == 0 else -lead; at = min(w1, t + per * 1.35); last = t + per >= w1; X = w1 if last else at; x, y = track(s.T['x'], X), track(s.T['y'], X)
                if last: x += end.get(k, k * .05)
                P[k].append((t, min(t + per, w1 + 3), x, y))
        for t in s.plant:
            for k in P: P[k].append((t - 1, t, track(s.T['x'], t) + k * .055 * s.size, track(s.T['y'], t)))
        for k in P: P[k].sort()
        s.P = P

    def foot(s, k, f):
        pl = s.P[k]; cur = pl[0]
        for st in pl:
            if f >= st[1]: cur = st
            elif f > st[0]:
                u = (f - st[0]) / float(st[1] - st[0]); d = math.hypot(st[2] - cur[2], st[3] - cur[3]); e = sm(u); return cur[2] + (st[2] - cur[2]) * e, cur[3] + (st[3] - cur[3]) * e, min(.13, .035 + .22 * d) * math.sin(math.pi * u), u
        return cur[2], cur[3], 0.0, None

    # arms -------------------------------------------------------------------------------------------------------------------------------------
    def shoulder(s, k, yaw):
        g = s.girth
        if yaw in (0, 180): return Vector((k * .100 * g, -.03 if yaw == 0 else -.028, .268))
        nr = -1 if yaw > 0 else 1; fwd = 1 if yaw > 0 else -1; return Vector((-fwd * .058 * g, -.035, .272)) if k == nr else Vector((fwd * .085 * g, .03, .272))

    def target(s, k, sp, f, yaw, S, W, cam):
        t = sp[0]; fr = yaw in (0, 180); fwd = 1 if yaw > 0 else -1
        if t == 'hang':
            sw = 0.0
            for (w0, w1, per, lead, end) in s.walks:
                if w0 <= f <= w1: sw = .15 * k * lead * math.cos((f - w0) / float(per) * math.pi) * (1 if yaw >= 0 else -1) * min(1, (f - w0) / 3., (w1 - f) / 4. + .3)
            return Vector((S.x + k * (.075 + abs(sw) * .3), S.y, S.z - .26)) if fr else Vector((S.x + k * .035 + sw, S.y, S.z - .275 + abs(sw) * .25))
        if t == 'hip': return Vector((S.x + k * .055, S.y, S.z - .235)) if fr else Vector((S.x + fwd * .04, S.y, S.z - .225))
        if t == 'at': return Vector((sp[1], S.y, sp[2]))
        if t == 'b': return Vector((sp[1] * (fwd if not fr else k), S.y, sp[2]))
        if t == 'w':        # covers the world point for the lens, in the arm's own plane
            inv = W.inverted(); c, p = inv @ cam, inv @ Vector(sp[1](f) if callable(sp[1]) else sp[1]); return c.lerp(p, (S.y - .012 - c.y) / (p.y - c.y))
        if t == 'r':        # really reaches the world point, also toward or away from the lens: a hand ON a table, a sill, a wheel
            return W.inverted() @ Vector(sp[1](f) if callable(sp[1]) else sp[1])
        raise ValueError(t)

    def edge(s, yaw, z, fw):
        """half width of the drawn body at height z (body space) on the side it faces; 0 above the collar and below the hem"""
        C = s.__dict__.setdefault('_edge', {})
        if yaw not in C:
            im = bpy.data.images.load(find('bodycards', f'{s.bk}_btop_y{VIEW[yaw][1]}.png'), check_existing=True); w, h = im.size; A = np.empty(w * h * 4, 'f'); im.pixels.foreach_get(A); C[yaw] = A.reshape(h, w, 4)[..., 3] > .5
        A = C[yaw]; h, w = A.shape; r = int(((z + .075) / 1.128 + .5) * h)
        if not 0 <= r < h: return 0.0
        i = np.where(A[max(0, r - 6):r + 7].any(0))[0]; return 0.0 if not len(i) else max(0.0, ((i.max() if fw > 0 else w - 1 - i.min()) / w - .5) * .80 * s.girth)

    def armpts(s, k, f, yaw, W, cam):
        S = s.shoulder(k, yaw); ks = s.arm.get(k) or [(0, ('hang',))]; i = max([j for j, x in enumerate(ks) if x[0] <= f] or [0]); H = s.target(k, ks[i][1], f, yaw, S, W, cam)
        if i + 1 < len(ks):
            n = ks[i + 1]; d = n[2] if len(n) > 2 else min(9, n[0] - ks[i][0]); u = (f - (n[0] - d)) / float(d)
            if u > 0:
                u = sm(u); H1 = s.target(k, n[1], f, yaw, S, W, cam); a0, a1 = H - S, H1 - S; r = a0.length + (a1.length - a0.length) * u; q = a0.lerp(a1, u); y = q.y; H = S + (q.normalized() * (q.length * .45 + r * .55) if q.length > .02 else q); H.y = S.y + y
        if yaw not in (0, 180) and k != (-1 if yaw > 0 else 1):      # far arm: it works behind the body, the hand is only seen once it is past the outline (owner, Dec 23)
            fw = 1 if yaw > 0 else -1; e = s.edge(yaw, H.z, fw)
            if e and any(q == k and x0 <= f < x1 for q, x0, x1 in s.far) and fw * H.x < e + .055: H = Vector((fw * (e + .055), H.y, H.z))
        D = H - S; dist = math.hypot(D.x, D.z); mx = armrule.LONGEST * .95
        if dist > mx: s.warn.append((f, 'arm', k, round(dist, 2))); H = S + D * (mx / dist); H.y = S.y + D.y; D = H - S; dist = mx
        fr = yaw in (0, 180); nr = 0 if fr else (-1 if yaw > 0 else 1); out = Vector((k if fr else (-1 if yaw > 0 else 1) * .5, 0, -.9)); pr = Vector((-D.z, 0, D.x)).normalized() if dist > 1e-4 else Vector((k, 0, 0))
        if nr and k == nr and D.z > -.12: out = Vector((0, 0, -1))
        s.elb = float(armrule.want((S.x, S.z), (H.x, H.z), k if fr else (-1 if yaw > 0 else 1)))      # the elbow goes where Rick puts it (armrule.py)
        return s.elbow(S, D, H, pr, 1.0 if s.elb >= 0 else -1.0)

    def elbow(s, S, D, H, pr, side):
        sag = 0.0
        for _ in range(90):
            q1, q2 = S + D * .33 + pr * sag, S + D * .70 + pr * sag * .85
            if (q1 - S).length + (q2 - q1).length + (H - q2).length >= ARM: break
            sag += .003
        return S, S + D * .33 + pr * sag * side, S + D * .70 + pr * sag * .85 * side, H

    def sides(s, E):
        """E = {frame: (how clearly the elbow points out, direction facing)}: one steady side per pose; a real change of side takes 7 frames, short flickers are dropped"""
        out = {}; F = sorted(E); segs = []
        for f in F:
            if segs and segs[-1][-1] == f - 1 and E[f][1] == E[f - 1][1]: segs[-1].append(f)
            else: segs.append([f])
        for g in segs:
            v = []; c = 1 if sum(E[f][0] for f in g[:8]) >= 0 else -1
            for f in g:
                if E[f][0] * c < -.35: c = -c
                v.append(c)
            R = []
            for i, x in enumerate(v):
                if R and R[-1][0] == x: R[-1][2] = i
                else: R.append([x, i, i])
            while len(R) > 1:
                j = min(range(len(R)), key=lambda q: R[q][2] - R[q][1])
                if R[j][2] - R[j][1] >= 13: break
                n = R[j - 1] if j and (j == len(R) - 1 or R[j - 1][2] - R[j - 1][1] >= R[j + 1][2] - R[j + 1][1]) else R[j + 1]; R[j][0] = n[0]; Q = []
                for r in R:
                    if Q and Q[-1][0] == r[0]: Q[-1][2] = r[2]
                    else: Q.append(r)
                R = Q
            w = [r[0] for r in R for _ in range(r[1], r[2] + 1)]
            for i, f in enumerate(g): z = w[max(0, i - 3):i + 4]; out[f] = sum(z) / len(z)
        return out

    # bake -------------------------------------------------------------------------------------------------------------------------------------
    def bake(s, a, b, cam):
        """cam(f) -> world position of the lens on frame f"""
        T = s.T; fr = range(a, b); s.a, s.b = a, b; s.plan_feet(a); R = s.rnd; p1, p2, w1, w2 = R.uniform(0, 6.28), R.uniform(0, 6.28), R.uniform(24, 31), R.uniform(37, 49); on = {f for f in fr if s.span is None or any(x <= f < y for x, y in s.span)}
        rt, rr, ll, lr, hl, hr = {}, {}, {}, {}, {}, {}; H = {1: {}, -1: {}}; HA = {1: {}, -1: {}}; arms = {1: {}, -1: {}}; legs = {1: {}, -1: {}}; armon = {1: set(), -1: set()}; s.M = {}; s.HM = {}; s.HW = {1: Hand(), -1: Hand()}; prev = None; tuck = {}; RAW = {1: {}, -1: {}}
        for k in (1, -1): s.HW[k].on, s.HW[k].tag = armon[k], (s.n if hasattr(s, 'n') else '?', k)
        for f in fr:
            C = Vector(cam(f)); x, y, z = track(T['x'], f), track(T['y'], f), track(T['z'], f); pos = Vector((x, y, z))
            if s.rel: M0 = s.rel(f); pos = M0 @ pos
            d = C - pos; ang = math.atan2(d.y, d.x) + math.pi / 2
            if prev is not None: ang += 2 * math.pi * round((prev - ang) / (2 * math.pi))
            prev = ang; bob = 0.0; yaw = step(T['yaw'], f)
            for (w0, wE, per, lead, end) in s.walks:
                if w0 <= f <= wE: bob += -.024 * math.cos(2 * math.pi * (f - w0) / float(per)) * min(1, (wE - f) / 4.) - .010
            dz_, dh_, tuck[f] = s.hopat(f); pos.z += dz_; hz = track(T['hip'], f) + dh_ + s.breath * .004 * math.sin(6.283 * f / w1 + p1) + bob; le = track(T['lean'], f) + s.breath * .9 * math.sin(6.283 * f / w2 + p2); hd = track(T['head'], f)
            rt[f] = tuple(pos); rr[f] = (0, 0, ang); ll[f] = (track(T['hx'], f), 0, PIV + hz); lr[f] = (0, math.radians(le), 0); hl[f] = (hd[0], 0, NECK + hd[1]); hr[f] = (0, math.radians(hd[2]), 0)
            RM = Matrix.Translation(pos) @ Matrix.Rotation(ang, 4, 'Z') @ Matrix.Scale(s.size, 4) @ Matrix.Rotation(math.radians(track(T['turn'], f)), 4, 'Y'); W = RM @ Matrix.Translation(ll[f]) @ Matrix.Rotation(lr[f][1], 4, 'Y'); s.M[f] = W; s.HM[f] = W @ Matrix.Translation(hl[f]) @ Matrix.Rotation(hr[f][1], 4, 'Y')
            nr = 0 if yaw in (0, 180) else (-1 if yaw > 0 else 1)
            for k in (1, -1):
                S, q1, q2, h = s.armpts(k, f, yaw, W, C); RAW[k][f] = (S, h, s.elb, yaw); H[k][f] = tuple(h); s.HW[k][f] = W @ h
                if nr == 0 or k == nr or any(q == k and x0 <= f < x1 for q, x0, x1 in s.far): armon[k].add(f)
            fwd = 0 if yaw in (0, 180) else (1 if yaw > 0 else -1); X = (RM.to_3x3() @ Vector((1, 0, 0))).normalized(); Yb = (RM.to_3x3() @ Vector((0, 1, 0))).normalized(); up = Vector((0, 0, 1)); g0 = pos.z + .016
            lp = next((p for p in s.legpose if p[0] <= f < p[1]), None)
            for k in (1, -1):
                hipP = W @ Vector((k * (.048 if fwd == 0 else .026) * s.girth, .040 + (0 if k != nr else -.006), HIPDY)); LG0 = LEG * s.size
                if lp:      # hand-set legs in body-root space: {side: (knee, ankle, toe direction)}
                    kn, ank, td = lp[2][k]; kn, ank = RM @ Vector(kn), RM @ Vector(ank); t = ank + (RM.to_3x3() @ Vector(td)).normalized() * .085 * s.size
                else:
                    if s.rel: fx = pos + X * (k * .055 * s.size); fx, fy, h, u = fx.x, fx.y, 0.0, None
                    else: fx, fy, h, u = s.foot(k, f)
                    tx = fwd or k * .55; g0 = (s.ground(fx, fy) if s.ground else pos.z) + .016; ank = Vector((fx, fy, g0 + h)) + Yb * (.040 if k != nr else .032); t = ank + X * tx * .085 * s.size + up * (-.03 * math.sin(math.pi * u) if u and u < .6 else .02 * math.sin(math.pi * u) if u else 0); t.z = max(t.z, g0)
                    if tuck[f]: ank.z += tuck[f] * s.size; t = ank + X * tx * .07 * s.size - up * .05 * s.size * min(1, tuck[f] * 12)      # toes hang in the air
                    elif u is None and ank.z < g0 + .001 and (hipP - ank).length > LG0 * 1.015: ank.z += min(.075 * s.size, (hipP - ank).length - LG0 * 1.015)      # up on the toes, not a longer leg
                    d = ank - hipP; dl = d.length; LG = LG0 if fwd else min(LG0, dl * 1.012 + max(0.0, LG0 - dl - .015 * s.size) * .8); bend = .5 * math.sqrt(max(0.0, LG * LG - dl * dl)) if dl < LG else 0.0; sd = X * (fwd or k * .8); dn = d.normalized(); kn = hipP.lerp(ank, .5) + (sd - dn * sd.dot(dn)).normalized() * min(bend, .34)
                    if dl > LG0 * 1.10: s.warn.append((f, 'leg', k, round(dl / LG0, 2)))
                legs[k][f] = (hipP, hipP.lerp(kn, .72), kn, kn.lerp(ank, .28), ank, t)
        for k in (1, -1):      # no hand jumps: a move of more than .16 in one frame is spread over 7 to 9 frames
            q = RAW[k]; J = [f for f in range(a + 1, b) if (q[f][1] - q[f][0] - q[f - 1][1] + q[f - 1][0]).length > .16]; G = []
            for f in J:
                if G and f - G[-1][1] <= 4: G[-1][1] = f
                else: G.append([f, f])
            for x, y in G:
                u0, u1 = max(a, x - 4), min(b - 1, y + 3); h0, h1 = q[u0][1].copy(), q[u1][1].copy()
                for f in range(u0 + 1, u1): S, h, e, yw = q[f]; h = h0.lerp(h1, sm((f - u0) / float(u1 - u0))); q[f] = (S, h, e, yw); H[k][f] = tuple(h); s.HW[k][f] = s.M[f] @ h
        for k in (1, -1):
            sd = s.sides({f: v[2:] for f, v in RAW[k].items()})
            for x0, x1, v_ in getattr(s, 'side', {}).get(k, ()): sd.update({f: v_ for f in sd if x0 <= f < x1})      # s.side = {arm: [(from, to, +1/-1)]} pins the elbow to one side
            for f, (S, h, _, _) in RAW[k].items():
                D = h - S; pr = Vector((-D.z, 0, D.x)); pr = pr.normalized() if pr.length > 1e-4 else Vector((k, 0, 0)); S, q1, q2, h = s.elbow(S, D, h, pr, sd[f]); arms[k][f] = [s.M[f] @ p for p in (S, q1, q2, h)]; e = h - q2; HA[k][f] = (0, math.atan2(-e.x, -e.z), 0)
        for f in fr:      # s.behind = [(from, to)]: seen from the back, both arms work on the far side of the body
            if any(x <= f < y for x, y in getattr(s, 'behind', ())):
                o_ = s.M[f].to_3x3() @ Vector((0, .085, 0))
                for k in (1, -1): arms[k][f] = [p + o_ for p in arms[k][f]]; H[k][f] = (H[k][f][0], H[k][f][1] + .085, H[k][f][2]); s.HW[k][f] = Vector(dict.__getitem__(s.HW[k], f)) + o_
        keyxyz(s.root, 'location', rt); keyxyz(s.root, 'rotation_euler', rr); s.root.scale = (s.size,) * 3; keyxyz(s.lean, 'location', ll); keyxyz(s.lean, 'rotation_euler', lr); keyxyz(s.hp, 'location', hl); keyxyz(s.hp, 'rotation_euler', hr)
        if len(T['turn']) > 1 or T['turn'][0][1]: keyxyz(s.root, 'rotation_euler', {f: (0, 0, rr[f][2]) for f in fr}); s.root.rotation_mode = 'YXZ'; put(fcs(s.root, 'rotation_euler', 3)[1], {f: math.radians(track(T['turn'], f)) for f in fr})
        s.AP, s.LP, s.AON, s.on = arms, legs, armon, on; s.camfn, s.HAng = cam, HA; ACT.append(s)
        s.cards(a, b, on, armon, H, HA); ink = flatmat('RK_ink', INK); lon = on - {f for x, y in s.nolegs for f in range(x, y)}
        for k in (1, -1):
            s.tube(f'arm{k:+d}', {f: arms[k][f] for f in fr}, TUBE, ink, armon[k] & on, a, b); e_ = ball(f'{s.n}_arm{k:+d}_contact0', s.c, (TUBE * s.size * 1.0,) * 3); e_.data.materials.clear(); e_.data.materials.append(ink); e_.hide_render = False; e_.visible_camera = True; e_.visible_shadow = e_.visible_diffuse = e_.visible_glossy = False; keyxyz(e_, 'location', {f: tuple(arms[k][f][0]) for f in fr}); show(e_, armon[k] & on, a, b); s.tube(f'leg{k:+d}', {f: legs[k][f][:5] for f in fr}, TUBE, ink, lon, a, b); s.tube(f'foot{k:+d}', {f: legs[k][f][4:] for f in fr}, TUBE * 1.12, ink, lon, a, b, poly=True)
        for n, p, loc, sc in (('SHb', s.lean, (0, 0, .13), (.125 * s.girth, .10, .20)), ('SHh', s.hp, (0, 0, .19), (.205, .18, .205))):
            o = bpy.data.objects.get(f'{s.n}_{n}') or ball(f'{s.n}_{n}', s.c, sc); o.parent = p; o.location = loc; show(o, on, a, b)
        s.bakehats(a, b, on)
        for w in s.worn: w(s, a, b, on)
        if s.warn: print('RIG WARN', s.n, s.warn[:8], len(s.warn))
        return s

    def tube(s, n, P, r, mat, on, a, b, poly=False):
        n = f'{s.n}_{n}'; pts = next(iter(P.values())); cu = bpy.data.curves.new(n, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r * s.size; cu.bevel_resolution = 4; cu.use_fill_caps = True; cu.resolution_u = 10
        sp = cu.splines.new('POLY' if poly else 'NURBS'); sp.points.add(len(pts) - 1)
        if not poly: sp.order_u = 3; sp.use_endpoint_u = True
        o = bpy.data.objects.new(n, cu); s.c.objects.link(o); cu.materials.append(mat); o.visible_diffuse = o.visible_glossy = False; cu.animation_data_create().action = bpy.data.actions.new(n + 'p')
        for j in range(len(pts)):
            sp.points[j].co = (*pts[j], 1)
            for c in range(3): put(cu.animation_data.action.fcurves.new(f'splines[0].points[{j}].co', index=c), {f: P[f][j][c] for f in P})
        show(o, on, a, b); return o

    def cards(s, a, b, on, armon, H, HA):
        V, B = {}, {}; nb = a + s.rnd.randint(18, 60)
        F = {f: step(s.T['face'], f) for f in range(a, b)}; s.stir(F, a, b)
        if s.blinks:        # a 4-frame blink every 2 to 4 s where the face has one drawn and no word is being spoken
            while nb < b - 6:
                k = F[nb]
                if all(F[q] == k for q in range(nb - 3, nb + 7)) and '+' not in k and s.has(k + '+blink', F, nb):
                    for q, x in ((0, '+blinkhalf'), (1, '+blink'), (2, '+blink'), (3, '+blinkhalf')): F[nb + q] = k + x
                nb += s.rnd.randint(55, 115)
        for f in range(a, b):
            y = step(s.T['yaw'], f); v = VIEW[y]; V.setdefault((F[f] if y != 180 else 'back', v[0]), set()).add(f); B.setdefault(v[1], set()).add(f)
        for (k, v), fs in V.items():
            o = quad(f'{s.n}_d_{k}~{v}', .55, .55, cardmat(thick(find('face2cards', f'{s.hk}_h_{k}@{v}.png')), 1.0, 1.0, (0, 0, .22, .22)), s.c); o.parent = s.hp; o.location = (0, -.012, .186); show(o, fs & on, a, b)
        for v, fs in B.items():
            o = quad(f'{s.n}_btop_y{v}', .80, 1.128, cardmat(find('bodycards', f'{s.bk}_btop_y{v}.png'), 0.0, 1.0, (0, .20, .15, .24)), s.c); o.parent = s.lean; o.location = (0, 0, -.075); o.scale = (s.girth, 1, 1); show(o, fs & on, a, b)
        for k in (1, -1):
            o = quad(f'{s.n}_hand{k:+d}', .226, .508, cardmat(find('bodycards', f'{s.bk}_{s.hand[k]}{"_L" if k < 0 else ""}.png'), 0.0), s.c); s.hcard = getattr(s, 'hcard', {}); s.hcard[k] = o; o.parent = s.h[k]; o.location = (0, 0, 0); q = s._empty(f'hr{k:+d}', s.h[k]); o.parent = q; o.location = (0, -.002, .148); keyxyz(s.h[k], 'location', H[k]); keyxyz(q, 'rotation_euler', HA[k]); show(o, armon[k] & on, a, b)

    def has(s, k, F, f):
        try: find('face2cards', f'{s.hk}_h_{k}@{VIEW[step(s.T["yaw"], f)][0]}.png'); return True
        except FileNotFoundError: return False


CONTACTS = {}      # (prop, person, side) -> frames, filled by hold()


def contacts(shot):
    """who holds what, for limbchecks.sh: written into the blend as scene property gate_contacts"""
    E = []
    for (prop, n, k), F in CONTACTS.items():
        s = next((x for x in ACT if x.n == n), None); F = sorted(f for f in F if s and f in s.on and f in s.AON[k]); r = []
        for f in F:
            if r and f == r[-1][1] + 1: r[-1][1] = f
            else: r.append([f, f])
        E += [dict(shot=shot, char=n, hand='h3%d' % k, prop=prop, grab=x, release=y, kind='hold', far=any(q == k and p <= x < z for q, p, z in s.far)) for x, y in r if y - x >= 2]
    one = {}      # a cover and its pages, a picture and its board: one hand, one thing
    for e in E: one.setdefault((e['char'], e['hand'], e['grab'], e['release']), e)
    return list(one.values())


TOUCH = []      # rows for touchcheck.py that no grip() knows of: sitting, pressing, wearing


def touch(kind, who, object_, f0, f1, why, part=None, against=None, **k): TOUCH.append(dict(kind=kind, who=getattr(who, 'n', who), part=part or ('seat' if kind == 'sit' else 'both'), object=object_, against=against, f0=f0, f1=f1, why=why, **k))


def touchrows(C, old=None):
    """scene property gate_touch: every hold as a grip row, plus the rows written with touch()"""
    return (json.loads(old) if old else []) + TOUCH + [dict(kind='grip', who=e['char'], part=e['hand'], object=e['prop'], against=None, f0=e['grab'], f1=e['release'], why='holds it') for e in C if not e.get('far')]


def solid(o):
    """a prop and everything parented to it as one ray-castable shape in its own space (real mesh points: the bounding box of a new mesh is stale)"""
    from mathutils.bvhtree import BVHTree
    V, T, st = [], [], [(o, Matrix())]
    while st:
        q, m = st.pop()
        if q.type in ('MESH', 'CURVE') and q.data:
            me = q.data if q.type == 'MESH' else q.to_mesh(); n = len(V); V += [m @ v.co for v in me.vertices]; T += [[n + i for i in p.vertices] for p in me.polygons]
            if q.type == 'CURVE': q.to_mesh_clear()
        st += [(c, m @ c.matrix_parent_inverse @ c.matrix_basis) for c in q.children]
    return BVHTree.FromPolygons(V, T) if T else None


def fists(o, M, G, far=.12):
    """hand AND forearm are drawn in front of the handle they hold. One side for the whole hold: a wide prop (book, sheet, tray) keeps the hand behind it on every frame, a narrow one gets the hand and the last piece of the arm in front on every frame. `far` = the most the arm may come forward; only explicit numbers force a wide prop"""
    B = solid(o); force = far != .12
    if not B: return
    for (n, k), F in G.items():
        s = next((x for x in ACT if x.n == n), None)
        if not s or k not in getattr(s, 'hcard', {}): continue
        D, wide, seen = {}, 0, 0
        for f in F:
            if f not in s.M: continue
            R = s.M[f].to_3x3(); x, y = (R @ Vector((1, 0, 0))).normalized(), (R @ Vector((0, 1, 0))).normalized(); h = Vector(dict.__getitem__(s.HW[k], f)); I = M[f].inverted_safe(); I3 = I.to_3x3()
            def hit(u, w):
                p = h + (x * u + Vector((0, 0, w))) * s.size - y * .6; d = I3 @ y; r = B.ray_cast(I @ p, d.normalized())
                return .6 - (M[f] @ r[0] - p).dot(y) if r[0] else None
            near = [hit(u, w) for u, w in ((0, 0), (.035, 0), (-.035, 0), (0, .035), (0, -.035))]; ring_ = [hit(.10 * math.cos(q * .785), .10 * math.sin(q * .785)) for q in range(8)]
            near = [v for v in near if v is not None and -.05 < v <= far]
            if near: seen += 1; D[f] = max(near); wide += sum(v is not None for v in ring_) >= 7
        if seen < 3 or (wide > .5 * seen and not force): continue
        K = s.__dict__.setdefault('fk', {}).setdefault(k, {}); Fs = sorted(f for f in F if f in s.M)
        E = {f: max([0.] + [D[g] for g in range(f - 6, f + 7) if g in D]) + .045 * s.size for f in Fs}      # .045 = the arm's own thickness and a thicker end of the prop
        for f in Fs:
            if f not in D and not any(g in D for g in range(f - 6, f + 7)): E[f] = 0.
        E = {f: sum(E.get(f + q, E[f]) for q in range(-2, 3)) / 5. for f in Fs}
        for f in Fs: K[f] = max(K.get(f, 0.), E[f])
        forward(s, k, K)


def forward(s, k, K):
    """bring the hand card and the forearm toward the lens by K[f] metres; the shoulder stays where it is"""
    T_ = range(s.a, s.b); U = {}
    for f in T_: h = Vector(dict.__getitem__(s.HW[k], f)); U[f] = (Vector(s.camfn(f)) - h).normalized() if hasattr(s, 'camfn') else -(s.M[f].to_3x3() @ Vector((0, 1, 0))).normalized()      # straight at the lens: under a camera that looks down, "level and forward" slid the hand off the pen
    def loc(f):
        v = s.M[f].to_3x3().inverted() @ (U[f] * K.get(f, 0.)); v = Matrix.Rotation(-s.HAng[k][f][1], 3, 'Y') @ v if hasattr(s, 'HAng') else v; return (v.x, -.002 + v.y, .148 + v.z)
    keyxyz(s.hcard[k], 'location', {f: loc(f) for f in T_})
    fc = bpy.data.objects[f'{s.n}_arm{k:+d}'].data.animation_data.action.fcurves; base = s.__dict__.setdefault('armbase', {})
    n = 4; w = (0., 1., 1., 1.); wf = (0., 0., 0., 1.); farf = {f for q, x, y in getattr(s, 'far', []) if q == k for f in range(x, y)}      # near arm: all of it passes the prop on the lens side; far arm: only the wrist comes round the edge, nothing in front of the coat
    if k not in base: base[k] = {(j, c): {f: fc.find(f'splines[0].points[{j}].co', index=c).evaluate(f) for f in T_} for j in range(n) for c in range(3)}
    for j in range(1, n):
        for c in range(3): put(fc.find(f'splines[0].points[{j}].co', index=c), {f: v + K.get(f, 0.) * (wf if f in farf else w)[j] * U[f][c] for f, v in base[k][j, c].items()})


def hold(o, a, b, fn, fist=True):
    """key a prop on every frame: fn(f) -> world matrix. fist=False: the hand stays behind (it only touches or carries from below); fist=.4: a prop held that far in front"""
    o.rotation_mode = 'QUATERNION'; L, Q, S, p = {}, {}, {}, None; MM, G = {}, {}
    for f in range(a, b):
        Hand.ASK = set(); MM[f] = fn(f); l, q, s = MM[f].decompose(); [G.setdefault(t, set()).add(f) for t in Hand.ASK]; [CONTACTS.setdefault((o.name, *t), set()).add(f) for t in Hand.ASK]; Hand.ASK = None
        if p and p.dot(q) < 0: q = -q
        L[f], Q[f], S[f], p = l, q, s, q
    if fist and G: fists(o, MM, G, .12 if fist is True else fist)
    keyxyz(o, 'location', L); keyxyz(o, 'scale', S)
    for i, c in enumerate(fcs(o, 'rotation_quaternion', 4)): put(c, {f: q[i] for f, q in Q.items()})


class Cam:
    CFG = {}      # per part: orbit (degrees round the look-at), lift (metres), zoom, shift, enter / leave = (frames, (eye, look, lens) or 'in' / 'out' / 'up' / 'down' / 'left' / 'right', strength)
    """one camera with cuts: shot(f0, f1, [(frame, position, look-at, lens), ...]); shots without keys at the seams are plain cuts"""
    def __init__(s): s.sh = []
    def shot(s, a, b, keys, roll=None): s.sh.append((a, b, keys, roll)); return s
    def at(s, f):
        S = next((x for x in s.sh if x[0] <= f < x[1]), s.sh[-1] if f >= s.sh[-1][1] else s.sh[0]); K = S[2]; g = lambda i: track([(k[0], k[i]) + tuple(k[4:5]) for k in K], f); return s.fly(f, Vector(g(1)), Vector(g(2)), g(3))
    def fly(s, f, P, A, z):
        """the camera never cuts dead: it leaves a view in the direction of the next one and arrives with the same speed"""
        c = s.CFG
        if not c: return P, A, z
        a, b = s.sh[0][0], s.sh[-1][1]; d = P - A
        if c.get('shift'): P, A = P + Vector(c['shift']), A + Vector(c['shift'])
        if c.get('orbit') or c.get('zoom'): d = Matrix.Rotation(math.radians(c.get('orbit', 0)), 3, 'Z') @ d * c.get('zoom', 1.0); P = A + d
        P = P + Vector((0, 0, c.get('lift', 0))); A = A + Vector((0, 0, c.get('tilt', 0)))
        for w in ('enter', 'leave'):
            if w not in c: continue
            n, to = c[w][:2]; k = c[w][2] if len(c[w]) > 2 else 1.0; u = max(0.0, 1 - (f - a) / float(n)) if w == 'enter' else max(0.0, 1 - (b - f) / float(n))
            if u <= 0: continue
            if not isinstance(to, str): e = u * u * (3 - 2 * u) if k == 1.0 else u * u; P, A, z = P.lerp(Vector(to[0]), e), A.lerp(Vector(to[1]), e), z + (to[2] - z) * e; continue
            e = u * u; d = P - A; L = d.length; rt = Vector((-d.y, d.x, 0)).normalized()
            if '+' in to:      # 'in+right': toward the next place and past the one it leaves, the way Rick's flights go; counts as a travel in depth
                to, sd = to.split('+'); v = rt * (.40 if sd == 'right' else -.40) * k * L * e; P, A = P + v * .5, A + v; d = P - A
            if to == 'in': P = A + d * (1 - .55 * k * e)
            elif to == 'out': P = A + d * (1 + 1.1 * k * e)
            else: v = {'up': Vector((0, 0, 1)), 'down': Vector((0, 0, -1)), 'left': -rt, 'right': rt}[to] * .55 * k * L * e; P, A = P + v * .5, A + v
        return P, A, z
    def pos(s, f): return s.at(f)[0]
    def dump(s):
        """first and last view of the part as planned, so a neighbour can fly from or to it (cams.py: 'prev' / 'next')"""
        c, s.CFG = s.CFG, {k: v for k, v in s.CFG.items() if k not in ('enter', 'leave')}; a, b = s.sh[0][0], s.sh[-1][1]; d = {k: [list(q) if hasattr(q, "__len__") else q for q in s.at(f)] for k, f in (('first', a), ('last', b - 1))}; s.CFG = c; os.makedirs('camdump', exist_ok=True); json.dump(d, open('camdump/%s_%s.json' % (a, b), 'w'))
    def bake(s, name='CAM'):
        s.dump()
        cd = bpy.data.cameras.new(name); cd.sensor_width = 36; cd.sensor_fit = 'AUTO'; cd.clip_start = .02; cd.clip_end = 3000; o = bpy.data.objects.new(name, cd); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera = o; o.rotation_mode = 'QUATERNION'; L, Q, Z = {}, {}, {}; p = None
        for a, b, K, roll in s.sh:
            for f in range(a, b):
                P, A, z = s.at(f); q = (A - P).to_track_quat('-Z', 'Y')
                if roll: q = q @ Matrix.Rotation(math.radians(track(roll, f)), 3, 'Z').to_quaternion()
                if p and p.dot(q) < 0: q = -q
                L[f], Q[f], Z[f], p = P, q, z, q
        keyxyz(o, 'location', L)
        for i, c in enumerate(fcs(o, 'rotation_quaternion', 4)): put(c, {f: q[i] for f, q in Q.items()})
        put(fcs(cd, 'lens')[0], Z); s.o = o; return o


def scene(f0, f1, res=(1080, 1920), spp=16):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.render.fps = 30; sc.frame_start, sc.frame_end = f0, f1 - 1; sc.render.resolution_x, sc.render.resolution_y = res; sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'Medium High Contrast'
    c = sc.cycles; c.samples = spp; c.use_denoising = True; c.max_bounces = 5; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transparent_max_bounces = 48; c.use_light_tree = False; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; sc.render.use_persistent_data = True; return sc
