"""rk.py (videokit): surfaces and set parts built the way Rick builds them.
Rule 1: no big face is one sheet. Walls, floors, roofs, tables and carts are separate pieces (P = Pieces()) with dark gaps; every piece has its own tone, a soft gradient and a light edge.
Rule 2: every material is painted (paint(...)), never one flat colour.
Rule 3: outdoors has 5-6 layers: front grass/prop, action, wall/houses, fields, hills, torn clouds (sky_torn).
Rule 4: light is one warm shape against a cool rest (grade() adds contrast, colour and glow).
pc = place on the piece in metres with x along the grain, pn = the same from -1 to 1, both are mesh attributes written by Pieces."""
import bpy, bmesh, math, os, random, numpy as np
from mathutils import Vector, Matrix
import sets
from sets import link, obj, tube, lathe, empty, mats
from rig import noshadow
HERE = os.path.dirname(os.path.abspath(__file__))


# ---- node shorthand --------------------------------------------------------------------------------------------------------------------------
class G:
    def __init__(s, m): m.use_nodes = True; s.t = m.node_tree; s.N, s.L = s.t.nodes, s.t.links; s.N.clear()
    def n(s, ty, **k):
        x = s.N.new('ShaderNode' + ty)
        for a, v in k.items(): setattr(x, a, v)
        return x
    def set(s, sock, v):
        if isinstance(v, bpy.types.NodeSocket): s.L.new(v, sock)
        else: sock.default_value = (*v, 1) if isinstance(v, tuple) and len(v) == 3 and sock.type == 'RGBA' else v
    def m(s, op, a, b=None, c=None, clamp=False):
        x = s.n('Math', operation=op, use_clamp=clamp)
        for i, v in enumerate((a, b, c)):
            if v is not None: s.set(x.inputs[i], v)
        return x.outputs[0]
    def mul(s, a, b): return s.m('MULTIPLY', a, b)
    def add(s, a, b): return s.m('ADD', a, b)
    def rng(s, v, a, b, c, d, smooth=True):
        x = s.n('MapRange'); x.interpolation_type = 'SMOOTHSTEP' if smooth else 'LINEAR'
        for i, q in enumerate((v, a, b, c, d)): s.set(x.inputs[i], q)
        return x.outputs[0]
    def scl(s, v, k, off=None):
        x = s.n('Mapping'); s.set(x.inputs['Vector'], v); x.inputs['Scale'].default_value = k if isinstance(k, tuple) else (k,) * 3
        if off is not None: c = s.n('CombineXYZ'); [s.set(c.inputs[i], off) for i in range(3)]; s.L.new(c.outputs[0], x.inputs['Location'])
        return x.outputs[0]
    def noise(s, v, scale=1.0, det=3, rough=.55, dist=0.0):
        x = s.n('TexNoise'); s.set(x.inputs['Vector'], v); x.inputs['Scale'].default_value = scale; x.inputs['Detail'].default_value = det; x.inputs['Roughness'].default_value = rough; x.inputs['Distortion'].default_value = dist; return x.outputs[0]
    def mix(s, f, a, b, bl='MIX'):
        x = s.n('Mix', data_type='RGBA', blend_type=bl); s.set(x.inputs[0], f); s.set(x.inputs[6], a); s.set(x.inputs[7], b); return x.outputs[2]
    def grey(s, v): c = s.n('CombineColor'); [s.set(c.inputs[i], v) for i in range(3)]; return c.outputs[0]
    def xyz(s, v): x = s.n('SeparateXYZ'); s.set(x.inputs[0], v); return x.outputs


def paint(name, rgb, kind='stone', tone=.16, hue=.012, sat=1.0, dark=None, light=None, rough=None, metal=0.0, src='pc', scale=1.0, grain=1.0, edge=1.0, pattern=None, bump=1.0):
    """painted surface. kind: wood stone plaster metal cloth clay slate food. src='pc' for Pieces, 'obj' for lathes and single shapes.
    pattern = fn(g, vec, col) -> col lays a design (stripes, wallpaper, emblem) under the shading"""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m['rick_matched'] = 1; g = G(m); out = g.n('OutputMaterial'); p = g.n('BsdfPrincipled'); g.L.new(p.outputs[0], out.inputs[0]); geo = g.n('NewGeometry'); isl = geo.outputs['Random Per Island']
    if src == 'pc': v = g.n('Attribute', attribute_name='pc').outputs['Vector']; pn = g.xyz(g.n('Attribute', attribute_name='pn').outputs['Vector'])
    else: v = g.n('TexCoord').outputs['Object']; pn = None
    off = g.mul(isl, 57.0); v = g.scl(v, scale, off); c = rgb
    dk = dark or tuple(x * .42 for x in rgb); lt = light or tuple(min(1, x * 1.38 + .015) for x in rgb); col = g.mix(0.0, rgb, rgb); h = None
    if pattern: col = pattern(g, v, col); dk = g.mix(1.0, col, (.45, .42, .48), 'MULTIPLY'); lt = g.mix(1.0, col, (1.35, 1.32, 1.25), 'MULTIPLY')
    if kind == 'wood':
        x, y, z = g.xyz(v); w = g.noise(g.scl(v, (.9, 5.0, 5.0)), 1.0, 2, .5); a = g.add(g.mul(g.add(y, g.mul(z, .8)), 15.0), g.mul(w, 7.5)); r = g.m('PINGPONG', a, .5); r = g.m('MULTIPLY', r, 2.0); fine = g.noise(g.scl(v, (2.2, 70.0, 70.0)), 1.0, 2, .6)
        col = g.mix(g.mul(g.rng(r, .25, .95, 0, 1), .42 * grain), col, dk); col = g.mix(g.mul(g.rng(r, .22, .02, 0, 1), .30 * grain), col, lt); col = g.mix(g.mul(g.rng(fine, .60, .74, 0, 1), .45 * grain), col, dk)
        kn = g.n('TexVoronoi'); g.set(kn.inputs['Vector'], g.scl(v, (1.5, 5.0, 5.0))); kn.inputs['Scale'].default_value = 1.0; col = g.mix(g.mul(g.rng(kn.outputs[0], .20, .07, 0, 1), .75 * grain), col, dk); h = g.add(g.mul(r, -.25), g.mul(fine, -.5))
    elif kind in ('stone', 'plaster', 'clay', 'slate', 'food'):
        big = g.noise(v, {'stone': 3.2, 'plaster': 1.1, 'clay': 6.0, 'slate': 7.0, 'food': 14.0}[kind], 3, .55, .6); fine = g.noise(v, {'stone': 26, 'plaster': 9, 'clay': 40, 'slate': 34, 'food': 60}[kind], 3, .6)
        col = g.mix(g.mul(g.rng(big, .46, .70, 0, 1), .38 * grain), col, dk); col = g.mix(g.mul(g.rng(big, .50, .32, 0, 1), .42 * grain), col, lt); col = g.mix(g.mul(g.rng(fine, .60, .70, 0, 1), .30 * grain), col, dk); h = g.add(g.mul(big, .5), g.mul(fine, .3))
        if kind == 'stone': pit = g.noise(v, 11, 1, .4); col = g.mix(g.mul(g.rng(pit, .70, .74, 0, 1), .55 * grain), col, dk)
    elif kind == 'metal':
        big = g.noise(v, 5, 2, .5, .4); sc = g.noise(g.scl(v, (3, 40, 40)), 1, 2, .6); col = g.mix(g.mul(g.rng(big, .45, .68, 0, 1), .45 * grain), col, dk); col = g.mix(g.mul(g.rng(sc, .62, .72, 0, 1), .35 * grain), col, lt); h = g.mul(big, .3)
    elif kind == 'cloth':
        x, y, z = g.xyz(v); wv = g.mul(g.m('SINE', g.mul(g.add(x, z), 520.0)), g.m('SINE', g.mul(g.m('SUBTRACT', z, g.add(x, y)), 520.0))); big = g.noise(v, 4, 2, .5, .5); col = g.mix(g.mul(g.rng(big, .45, .70, 0, 1), .35 * grain), col, dk); col = g.mix(g.mul(g.rng(wv, .1, 1, 0, 1), .16 * grain), col, dk); h = g.mul(big, .6)
    k = g.rng(isl, 0, 1, 1 - tone, 1 + tone, False); col = g.mix(1.0, col, g.grey(k), 'MULTIPLY')
    if hue or sat != 1: hs = g.n('HueSaturation'); g.set(hs.inputs['Hue'], g.rng(g.m('FRACT', g.mul(isl, 7.31)), 0, 1, .5 - hue, .5 + hue, False)); hs.inputs['Saturation'].default_value = sat; g.set(hs.inputs['Color'], col); col = hs.outputs[0]
    if pn is not None and edge:
        ax, ay, az = [g.m('ABSOLUTE', q) for q in pn]; srt = [g.m('MAXIMUM', g.m('MINIMUM', ax, ay), g.m('MINIMUM', g.m('MAXIMUM', ax, ay), az))]      # the middle one of the three: near 1 only along edges
        e = srt[0]; col = g.mix(g.mul(g.rng(e, .86, .97, 0, 1), .38 * edge), col, lt); col = g.mix(g.mul(g.rng(e, .30, .90, 0, 1), (.07 if kind in ('stone', 'slate') else .20) * edge), col, dk); gr = g.rng(pn[2], -1, 1, .84, 1.12, False); col = g.mix(1.0, col, g.grey(gr), 'MULTIPLY')
    g.set(p.inputs['Base Color'], col); p.inputs['Roughness'].default_value = rough if rough is not None else {'wood': .62, 'stone': .85, 'plaster': .92, 'metal': .36, 'cloth': .95, 'clay': .75, 'slate': .55, 'food': .45}[kind]; p.inputs['Metallic'].default_value = metal; p.inputs['Specular IOR Level'].default_value = .35
    if h is not None and bump: b = g.n('Bump'); b.inputs[0].default_value = .45 * bump; b.inputs[1].default_value = .012; g.set(b.inputs['Height'], h); g.L.new(b.outputs[0], p.inputs['Normal'])
    return m


DARK = lambda: mats.flat('rk_gap', (.018, .014, .018), 1.0)


def bybox(name, rgb): return paint(name, rgb)


# ---- pieces ----------------------------------------------------------------------------------------------------------------------------------
_S = np.array([(sx, sy, sz) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)], float)


def _cbox():
    """chamfered box topology: 24 corners, 26 faces, all pointing out"""
    idx = lambda i, a: i * 3 + a; F = []; code = {tuple(s): i for i, s in enumerate(_S)}
    for a in range(3):
        b, c = [q for q in range(3) if q != a]
        for s in (-1, 1): r = []; [r.append(idx(code[tuple({a: s, b: x, c: y}[q] for q in range(3))], a)) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; F.append(r)
    for a in range(3):
        b, c = [q for q in range(3) if q != a]
        for x in (-1, 1):
            for y in (-1, 1): p, q = code[tuple({a: -1, b: x, c: y}[t] for t in range(3))], code[tuple({a: 1, b: x, c: y}[t] for t in range(3))]; F.append([idx(p, b), idx(q, b), idx(q, c), idx(p, c)])
    for i in range(8): F.append([idx(i, 0), idx(i, 1), idx(i, 2)])
    co = np.array([[_S[i][q] * (1.0 if q == a else .9) for q in range(3)] for i in range(8) for a in range(3)]); G_ = []
    for f in F: P = co[f]; n = np.cross(P[1] - P[0], P[2] - P[0]); G_.append(f if n.dot(P.mean(0)) > 0 else f[::-1])
    return G_


_F = _cbox()


class Pieces:
    """many separate chamfered boards or blocks in one mesh. add(size, M): size = (x, y, z), x runs along the grain unless axis is given; M = Matrix or a location"""
    def __init__(s, seed=1): s.P, s.C, s.Nn, s.mi, s.R, s.k = [], [], [], [], random.Random(seed), 0
    def add(s, size, M=(0, 0, 0), rot=None, bev=.008, mat=0, axis=None, jit=0.0, taper=None):
        M = M if isinstance(M, Matrix) else Matrix.Translation(M)
        if rot: M = M @ Matrix.Rotation(rot[2], 4, 'Z') @ Matrix.Rotation(rot[1], 4, 'Y') @ Matrix.Rotation(rot[0], 4, 'X')
        if jit: M = M @ Matrix.Translation([s.R.uniform(-jit, jit) for _ in range(3)]) @ Matrix.Rotation(s.R.uniform(-jit, jit) * .8, 4, 'Y') @ Matrix.Rotation(s.R.uniform(-jit, jit) * .5, 4, 'X')
        h = np.array(size) / 2.; b = min(bev, h.min() * .8); co = np.zeros((24, 3))
        for i in range(8):
            for a in range(3): co[i * 3 + a] = _S[i] * (h - b); co[i * 3 + a][a] = _S[i][a] * h[a]
        n = co / h
        if taper: k = 1 - (1 - taper) * (n[:, 2:3] * .5 + .5); co[:, :2] *= k
        a = axis if axis is not None else int(np.argmax(size)); o = [a] + [q for q in range(3) if q != a]; R = np.array(M.to_3x3()); s.P.append(co @ R.T + np.array(M.translation)); s.C.append(co[:, o]); s.Nn.append(n); s.mi += [mat] * 26; return s
    def make(s, name, mat, par=None, loc=(0, 0, 0), rot=(0, 0, 0), c=None):
        n = len(s.P); me = bpy.data.meshes.new(name); V = np.concatenate(s.P); f4 = np.array(_F[:18]); f3 = np.array(_F[18:]); lp, ls = [], []
        loops = np.concatenate([np.concatenate([f4.ravel(), f3.ravel()]) + 24 * i for i in range(n)]); tot = np.tile(np.array([4] * 18 + [3] * 8), n); st = np.concatenate([[0], np.cumsum(tot)[:-1]])
        me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel()); me.loops.add(len(loops)); me.loops.foreach_set('vertex_index', loops); me.polygons.add(len(tot)); me.polygons.foreach_set('loop_start', st); me.polygons.foreach_set('loop_total', tot); me.polygons.foreach_set('material_index', np.array(s.mi, dtype=np.int32))
        for an, d in (('pc', s.C), ('pn', s.Nn)): at = me.attributes.new(an, 'FLOAT_VECTOR', 'POINT'); at.data.foreach_set('vector', np.concatenate(d).ravel())
        me.update(calc_edges=True); me.validate()
        for m in mat if isinstance(mat, (list, tuple)) else [mat]: me.materials.append(m)
        o = bpy.data.objects.new(name, me); (c or bpy.context.scene.collection).objects.link(o); o.parent = par; o.location = loc; o.rotation_euler = rot; return o


def inside(holes, x, z, m=0.0):
    """holes: ('arch', cx, half width, spring height) or ('rect', x0, x1, z0, z1)"""
    for q in holes:
        if q[0] == 'rect' and q[1] - m < x < q[2] + m and q[3] - m < z < q[4] + m: return True
        if q[0] == 'arch' and abs(x - q[1]) < q[2] + m and (z < q[3] or math.hypot(x - q[1], z - q[3]) < q[2] + m): return True
    return False


def wall(name, w, h, mat, holes=(), t=.30, row=(.30, .38, .24), bw=(.45, .95), par=None, loc=(0, 0, 0), rot=(0, 0, 0), seed=1, gap=.009, both=True, jit=.003, crenel=0.0, bev=.006):
    """wall of cut blocks in three row heights, running along x from 0 to w, front face at y = 0; arches get their own ring of stones; crenel = height of the battlements"""
    P = Pieces(seed); R = P.R; z = 0; i = 0; D = Pieces()
    while z < h - .02:
        rh = min(row[i % len(row)], h - z); x = -R.uniform(0, bw[0]); i += 1
        while x < w:
            b = R.uniform(*bw); x0, x1 = max(x, 0), min(x + b, w); x += b
            if x1 - x0 < .10: continue
            segs = [(x0, x1)]
            if holes:      # cut the block where it meets an opening
                n = max(4, int((x1 - x0) / .03)); xs = [x0 + (x1 - x0) * k / n for k in range(n + 1)]; ok = [not (inside(holes, q, z + .02, .02) or inside(holes, q, z + rh - .02, .02) or inside(holes, q, z + rh / 2, .02)) for q in xs]; segs = []; st = None
                for q, k in zip(xs + [None], ok + [False]):
                    if k and st is None: st = q
                    if not k and st is not None: segs.append((st, last)); st = None
                    if q is not None: last = q
            for a, b_ in segs:
                if b_ - a > .05: P.add((b_ - a - gap, t, rh - gap), ((a + b_) / 2, t / 2, z + rh / 2), bev=bev, jit=jit)
        z += rh
    for q in holes:
        if q[0] == 'arch':
            r = q[2]; n = max(7, int(3.1416 * r / .30)) | 1
            bm_ = bmesh.new()      # wedge stones that meet in a true curve
            for k in range(n):
                a0, a1 = math.pi * k / n + .012, math.pi * (k + 1) / n - .012; r1 = r + .27 + (.03 if k == n // 2 else 0); V_ = [bm_.verts.new((q[1] + R1 * math.cos(a_), y_, q[3] + R1 * math.sin(a_))) for y_ in (-.045, t * .5) for R1, a_ in ((r - .012, a0), (r1, a0), (r1, (a0 + a1) / 2), (r1, a1), (r - .012, a1), (r - .012, (a0 + a1) / 2))]
                bm_.faces.new(V_[:6]); bm_.faces.new(V_[6:][::-1]); [bm_.faces.new((V_[i_], V_[6 + i_], V_[6 + (i_ + 1) % 6], V_[(i_ + 1) % 6])) for i_ in range(6)]
            bmesh.ops.recalc_face_normals(bm_, faces=bm_.faces); ring_ = obj(name + '_ring', bm_, mat, bev=.014, smooth=40)
            for s in (-1, 1):
                for k in range(int(q[3] / .34)): P.add((.26 if k % 2 else .34, t + .08, .34 - gap), (q[1] + s * (r + (.13 if k % 2 else .17)), t / 2 - .03, .34 * k + .17), bev=bev)
    if crenel:
        P.add((w, t + .16, .16), (w / 2, t / 2, h + .08), bev=.03); x = .35
        while x < w - .3: P.add((.62, t * .9, crenel), (x, t / 2, h + .16 + crenel / 2), bev=.03, jit=.008); P.add((.72, t + .08, .10), (x, t / 2, h + .21 + crenel), bev=.025, jit=.006); x += 1.08
    if not holes: D.add((w - .04, t * .7, h - .03), (w / 2, t / 2, h / 2))
    else:
        nx = max(2, int(w / .12)); nz = max(2, int(h / .12))
        for a in range(nx):
            run = None
            for k in range(nz + 1):
                x_, z_ = w * (a + .5) / nx, h * (k + .5) / nz; on = k < nz and not inside(holes, x_, z_, .13)
                if on and run is None: run = k
                if not on and run is not None: D.add((w / nx + .002, t * .7, h * (k - run) / nz), (x_, t / 2, h * (run + k) / 2 / nz), bev=0.0001); run = None
    e = empty(name, loc, par); e.rotation_euler = rot; P.make(name + '_blocks', mat, e); D.make(name + '_joint', DARK(), e)
    for o_ in [o_ for o_ in bpy.data.objects if o_.name.startswith(name + '_ring') and o_.parent is None]: o_.parent = e
    return e


def boards(name, w, h, mat, bw=.16, t=.03, par=None, loc=(0, 0, 0), rot=(0, 0, 0), along='x', seed=1, nails=True, gap=.006, lens=None, jit=.0025):
    """a floor or wall of separate boards in the local xy plane (top at z = 0), boards run along `along`; lens = board length (short boards with staggered ends)"""
    P = Pieces(seed); R = P.R; L_, W_ = (w, h) if along == 'x' else (h, w); y = 0; i = 0; NL = Pieces()
    while y < W_ - .01:
        b = min(bw * R.uniform(.82, 1.18), W_ - y); x = -R.uniform(0, lens) if lens else 0
        while x < L_ - .001:
            q = (lens * R.uniform(.8, 1.2) if lens else L_); x0, x1 = max(0, x), min(L_, x + q); x += q
            if x1 - x0 < .05: continue
            c = ((x0 + x1) / 2 - L_ / 2, y + b / 2 - W_ / 2, -t / 2); s = (x1 - x0 - gap * .6, b - gap, t)
            if along == 'y': c, s = (c[1], c[0], c[2]), (s[1], s[0], s[2])
            P.add(s, c, bev=min(.006, t * .3), jit=jit, axis=0 if along == 'x' else 1)
            if nails:
                for xx in (x0 + .05, x1 - .05):
                    for yy in (.28, .72): d = (xx - L_ / 2, y + b * yy - W_ / 2, .001); d = d if along == 'x' else (d[1], d[0], d[2]); NL.add((.011, .011, .006), d, bev=.003)
        y += b; i += 1
    e = empty(name, loc, par); e.rotation_euler = rot; P.make(name + '_boards', mat, e); D = Pieces(); D.add((w - .01, h - .01, .01), (0, 0, -t - .002), bev=.001); D.make(name + '_under', DARK(), e)
    if nails and NL.P: NL.make(name + '_nails', mats.flat('rk_nail', (.05, .045, .05), .4, .6), e)
    return e


def flags(name, w, d, mat, loc=(0, 0, 0), size=(.55, .95), row=(.42, .62), seed=1, gap=.016, avoid=None, jit=.006, bump=.0, par=None, rot=(0, 0, 0)):
    """floor of loose laid stone slabs, top at z = 0; avoid = fn(x, y) -> True where no stone lies"""
    P = Pieces(seed); R = P.R; y = -d / 2
    while y < d / 2:
        r = R.uniform(*row); x = -w / 2 - R.uniform(0, size[0])
        while x < w / 2:
            b = R.uniform(*size)
            if not (avoid and avoid(x + b / 2, y + r / 2)): P.add((b - gap, r - gap, .08), (x + b / 2, y + r / 2, -.04 + R.uniform(-bump, bump)), bev=.012, jit=jit)
            x += b
        y += r
    e = empty(name, loc, par); e.rotation_euler = rot; P.make(name + '_slabs', mat, e); o = sets.ground((w + .6, d + .6), DARK(), (0, 0, -.03)) if not avoid else None
    if o: o.parent = e
    return e


# ---- wheels, guns, loads -----------------------------------------------------------------------------------------------------------------------
IRON = lambda: paint('rk_iron', (.055, .060, .072), 'metal', src='obj', rough=.38, metal=.55, light=(.30, .32, .36))
BRASS = lambda: paint('rk_brass', (.62, .36, .07), 'metal', src='obj', rough=.26, metal=.75, light=(1.0, .78, .32), dark=(.20, .09, .015))
OAK = lambda: paint('rk_oak', (.36, .185, .070), 'wood')
OAKR = lambda: paint('rk_oak_round', (.36, .185, .070), 'wood', src='obj')
SACK = lambda: paint('rk_sack', (.56, .43, .24), 'cloth', src='obj', tone=.20, light=(.78, .64, .40))


def wheel(r=.55, spokes=12, par=None, loc=(0, 0, 0), wood=None, width=.07, hub=.085):
    """spoked wheel standing in the local xz plane, axle along y, hub with cap, iron tyre, tapered spokes, bolts. Returns an empty that may turn about y"""
    e = empty('wheel', loc, par); wd = wood or OAKR(); ir = IRON(); rot = (math.pi / 2, 0, 0); w = width / 2
    lathe([(r, -w), (r, w), (r - .022, w), (r - .022, -w), (r, -w)], ir, rot=rot, par=e, seg=48, name='tyre')
    lathe([(r - .020, -w * .9), (r - .020, w * .9), (r - .085, w * .8), (r - .095, 0), (r - .085, -w * .8), (r - .020, -w * .9)], wd, rot=rot, par=e, seg=48, name='rim', smooth=30)
    lathe([(hub * .55, -w * 2.3), (hub * .8, -w * 2.2), (hub, -w * 1.1), (hub * 1.12, 0), (hub, w * 1.1), (hub * .8, w * 2.2), (hub * .55, w * 2.3)], wd, rot=rot, par=e, seg=24, name='hub', smooth=50)
    for y in (-w * 2.35, w * 2.0): lathe([(hub * .82, 0), (hub * .82, .018), (0, .018)], ir, (0, y + .018, 0), rot, e, 20, 'hubring')
    for s in (-1, 1): lathe([(hub * .42, 0), (hub * .40, .03), (hub * .22, .045), (0, .045)], BRASS(), (0, s * w * 2.3, 0), (math.pi / 2 * -s, 0, 0), e, 18, 'hubcap', 60)
    for i in range(spokes):
        a = 6.28318 * i / spokes; q = empty('sp', (0, 0, 0), e); q.rotation_euler = (0, a, 0); l = lathe([(.026, hub * .9), (.020, hub + .05), (.0145, r * .62), (.021, r - .10), (.026, r - .085)], wd, par=q, seg=10, name='spoke', smooth=60); l.scale = (1, .8, 1); lathe([(.007, 0), (0, .006)], BRASS(), (0, -w * .86, r - .055), (math.pi / 2, 0, 0), q, 8, 'bolt')
    return e


def cannon(loc=(0, 0, 0), rz=0.0, s=1.0, elev=9.0, shield=False, par=None):
    """field gun of 1870: barrel of brass with rings along +y, cheeks and a trail beam that ends in a plate on the ground, axle through both hubs, elevating screw, chains, rammer. Wheels stand on z = 0"""
    e = empty('CANNON', loc, par); e.rotation_euler = (0, 0, rz); e.scale = (s,) * 3; r = .58; ir, br, ok = IRON(), BRASS(), OAK(); P = Pieces(3)
    W = [wheel(r, 12, e, (sx * .52, 0, r)) for sx in (-1, 1)]
    for q in W: q.rotation_euler = (0, 0, math.pi / 2)
    lathe([(.040, -.62), (.040, .62)], ir, (0, 0, r), (0, math.pi / 2, 0), e, 18, 'axle'); P.add((.80, .15, .15), (0, 0, r), bev=.02)
    for sx in (-1, 1):      # cheeks: they rise in front and run back to the trail
        P.add((1.16, .075, .24), Matrix.Translation((sx * .165, -.16, r + .08)) @ Matrix.Rotation(math.pi / 2, 4, 'Z') @ Matrix.Rotation(math.radians(-14), 4, 'Y'), bev=.018); P.add((.40, .080, .20), Matrix.Translation((sx * .165, .10, r + .24)) @ Matrix.Rotation(math.pi / 2, 4, 'Z'), bev=.018)
    a, b = Vector((0, -.45, r - .04)), Vector((0, -2.05, .085)); d = b - a; T = Matrix.Translation((a + b) / 2) @ d.to_track_quat('X', 'Z').to_matrix().to_4x4(); P.add((d.length, .20, .17), T, bev=.022)
    P.make('carriage', ok, e); I = Pieces(5)
    for t in (.12, .5, .88): I.add((.07, .215, .185), Matrix.Translation(a + d * t) @ d.to_track_quat('X', 'Z').to_matrix().to_4x4(), bev=.006)
    I.add((.34, .035, .26), Matrix.Translation(b + Vector((0, -.03, .035))) @ Matrix.Rotation(math.radians(-16), 4, 'X'), bev=.008)
    for sx in (-1, 1): I.add((.10, .10, .035), (sx * .165, .16, r + .355), bev=.01); [I.add((.03, .014, .03), (sx * .208, y, r + z), bev=.006) for y, z in ((.10, .26), (-.10, .10), (-.40, .02))]
    I.make('ironwork', ir, e); tube([b + Vector((0, -.02, .16)), b + Vector((-.09, -.10, .20)), b + Vector((0, -.18, .16)), b + Vector((.09, -.10, .20)), b + Vector((0, -.02, .16))], .016, ir, e, 'eye')
    g = empty('BARREL', (0, .14, r + .36), e); g.rotation_euler = (math.radians(elev - 90), 0, 0)      # +z of the gun looks along +y
    lathe([(0, -.92), (.030, -.90), (.045, -.86), (.030, -.82), (.055, -.80), (.135, -.76), (.150, -.72), (.150, -.68), (.138, -.66), (.132, -.30), (.146, -.28), (.146, -.22), (.126, -.20), (.108, .40), (.120, .42), (.120, .46), (.104, .48), (.090, 1.02), (.112, 1.10), (.118, 1.15), (.108, 1.17), (.060, 1.17), (.056, .60), (0, .60)], br, par=g, seg=36, name='gun', smooth=38)
    lathe([(.045, -.24), (.045, .24)], br, (0, 0, .02), (0, math.pi / 2, 0), g, 18, 'trunnion'); tube([(0, .118, -.25), (0, .19, -.20), (0, .19, -.08), (0, .118, -.03)], .014, br, g, 'dolphin')
    lathe([(.022, 0), (.022, .30)], ir, (0, -.46, r + .02), par=e, seg=14, name='screw'); lathe([(.07, 0), (.07, .02), (.02, .03)], ir, (0, -.46, r + .06), par=e, seg=8, name='screwwheel')
    lathe([(.017, 0), (.017, 1.5)], OAKR(), (.27, -1.62, .42), (math.radians(-88), 0, 0), e, 12, 'rammer'); lathe([(.05, 0), (.062, .05), (.05, .16), (0, .17)], SACK(), (.27, -.12, .475), (math.radians(-88), 0, 0), e, 16, 'ramhead')
    if shield: S = Pieces(9); [S.add((.17, .02, .62), (x, .30, r + .28), bev=.006, axis=2) for x in (-.36, -.18, .18, .36)]; S.make('shield', ir, e)
    e['wheels'] = 2; return e, g, W


def sandbag(M, k=0, par=None, mat=None):
    """one sack: a pinched, sagging bag with a tied corner seam. Three shared shapes"""
    me = bpy.data.meshes.get(f'rk_bag{k % 3}')
    if not me:
        bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=22, v_segments=12, radius=1); R = random.Random(k); ph = R.uniform(0, 6)
        for v in bm.verts:
            x, y, z = v.co; q = lambda a, n: math.copysign(abs(a) ** n, a); v.co = Vector((q(x, .62) * .30, q(y, .66) * .155, q(z, .80) * .085)); v.co.z += .012 * math.sin(v.co.x * 11 + ph) * math.cos(v.co.y * 13) - (.012 if z > 0 and abs(x) < .4 else 0); v.co.y *= 1 + .08 * math.sin(v.co.x * 9 + ph)
        me = bpy.data.meshes.new(f'rk_bag{k % 3}'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.materials.append(mat or SACK())
    o = link(bpy.data.objects.new('sandbag', me)); o.matrix_world = M; o.parent = par; return o


def bagwall(p0, p1, rows=3, par=None, seed=1, w=.56, gapx=None):
    """staggered sandbag wall between two points"""
    R = random.Random(seed); p0, p1 = Vector(p0), Vector(p1); d = p1 - p0; n = int(d.length / w); u = d.normalized(); a = math.atan2(u.y, u.x)
    for r in range(rows):
        for i in range(n + (r % 2 == 0)): q = p0 + u * (w * (i + .5 * (r % 2)) + R.uniform(-.02, .02)); sandbag(Matrix.Translation((q.x, q.y, q.z + .075 + r * .135)) @ Matrix.Rotation(a + R.uniform(-.10, .10), 4, 'Z') @ Matrix.Rotation(R.uniform(-.05, .05), 4, 'Y'), R.randrange(3), par)


def crate(size, loc, rz=0.0, par=None, label=None, open_=False, wood=None, seed=1, lid=0.0):
    """slatted ammunition or cargo box: boards with gaps, corner posts, cleats, nails, stencil; open_ leaves the lid off"""
    e = empty('crate', loc, par); e.rotation_euler = (0, 0, rz); w, d, h = size; P = Pieces(seed); t = .022; n = max(2, round(h / .13)); bh = h / n
    for sy in (-1, 1):
        for i in range(n): P.add((w, t, bh - .008), (0, sy * (d / 2 - t / 2), bh * (i + .5)), bev=.004, jit=.002)
        for sx in (-1, 1): P.add((.055, .018, h - .004), (sx * (w / 2 - .035), sy * (d / 2 + .008), h / 2), bev=.004, axis=2)
    for sx in (-1, 1):
        for i in range(n): P.add((t, d - 2 * t, bh - .008), (sx * (w / 2 - t / 2), 0, bh * (i + .5)), bev=.004, axis=1, jit=.002)
        P.add((.018, .055, h - .004), (sx * (w / 2 + .008), 0, h / 2), bev=.004, axis=2)
    P.add((w - .03, d - .03, .015), (0, 0, .012)); m = max(2, round(d / .13))
    if not open_: [P.add((w + .01, d / m - .008, t), (0, d * ((i + .5) / m - .5), h + t / 2), bev=.004, jit=.002) for i in range(m)]
    P.make('crate', wood or paint('rk_deal', (.50, .295, .125), 'wood'), e); D = Pieces(); D.add((w - .045, d - .045, h - .03 if not open_ else .02), (0, 0, h / 2 if not open_ else .03), bev=.001); D.make('crate_dark', DARK(), e)
    if label:      # the word sits on ONE broad board nailed between the corner posts, never across the gaps between the slats
        bw, bz = w - .135, min(.30, h * .52); q = Pieces(seed + 7); q.add((bw, .016, bz), (0, -d / 2 - .007, h * .5), bev=.004); q.make('crate_label', wood or paint('rk_deal2', (.62, .40, .19), 'wood'), e)
        import food
        for sx in (-1, 1):
            for sz in (-1, 1): food.blob(.0065, IRON(), (sx * (bw / 2 - .016), -d / 2 - .015, h * .5 + sz * (bz / 2 - .016)), par=e, bump=0)
        sets.text(label, bz * .7, mats.flat('rk_stencil', (.045, .028, .02), .9), (0, -d / 2 - .0165, h * .5), par=e, depth=.0008, fill=(bw - .05, bz))
    return e


def shell(loc, rot=(0, 0, 0), s=1.0, par=None): e = empty('shell', loc, par); e.rotation_euler = rot; e.scale = (s,) * 3; lathe([(0, 0), (.058, 0), (.062, .012), (.058, .024), (.058, .25), (.054, .26)], BRASS(), par=e, seg=20, name='case', smooth=40); lathe([(.052, .25), (.055, .30), (.050, .36), (.034, .43), (.012, .475), (0, .48)], IRON(), par=e, seg=20, name='tip', smooth=60); return e


# ---- houses ------------------------------------------------------------------------------------------------------------------------------------
def housemesh(key, w, d, floors, wallc, shut, roofc=(.13, .16, .23), seed=1, fh=1.05, shop=False, lit=.25, flowers=True, near=False, door=None):
    """a town house as ONE mesh to be placed many times: stone courses, quoins, framed windows with glazing bars, slatted shutters, sills with flower boxes, cornice with teeth, slate mansard with dormers, brick chimneys with pots. Front is -y, bottom at z = 0"""
    k = f'rkH_{key}'; me = bpy.data.meshes.get(k)
    if me: return me
    P = Pieces(seed); R = P.R; h = floors * fh; M = [paint(f'rk_wall_{key}', wallc, 'stone', tone=.10, grain=.8), paint('rk_trim', (.72, .64, .50), 'stone', tone=.08, grain=.7), paint(f'rk_shut_{key}', shut, 'wood', grain=.6, tone=.10), paint('rk_slate%s' % (roofc,), roofc, 'slate', tone=.30, light=(.34, .38, .48)), paint('rk_brick', (.46, .15, .07), 'clay', tone=.25), DARK(), glass(), glass(True), paint('rk_pot', (.55, .22, .10), 'clay'), mats.flat('rk_rail', (.03, .035, .04), .5, .5), paint('rk_leafy', (.09, .26, .03), 'food', light=(.35, .55, .08)), paint('rk_bloom', (.75, .05, .07), 'food', hue=.09, light=(1, .35, .35)), paint('rk_frame', (.80, .76, .66), 'wood', grain=.3)]
    P.add((w - .05, d - .05, h), (0, 0, h / 2), bev=.001, mat=5)
    for side, (sw, off, a) in enumerate(((w, d / 2, 0), (d, w / 2, math.pi / 2), (w, d / 2, math.pi), (d, w / 2, -math.pi / 2))):
        T = Matrix.Rotation(a, 4, 'Z') @ Matrix.Translation((0, -off, 0)); nw = max(1, int(round((sw - .2) / .82))); ww, wh = .40, .62; H = []
        for f in range(floors):
            for i in range(nw):
                x = sw * ((i + .5) / nw - .5); z = f * fh + .24
                if side == 0 and f == 0 and door is not None and i == door % nw: H.append((x - .27, x + .27, 0, .99, -1, i))
                else: H.append((x - ww / 2, x + ww / 2, z, z + wh, f, i))
        z = 0; j = 0; rh = .175
        while z < h - .02:
            x = -sw / 2 - R.uniform(0, .3)
            while x < sw / 2:
                b = R.uniform(.34, .62); x0, x1 = max(x, -sw / 2), min(x + b, sw / 2); x += b; cut = [(x0, x1)]
                for q in H:
                    if q[2] < z + rh * .8 and q[3] > z + rh * .2: cut = [s for a_, b_ in cut for s in ((a_, min(b_, q[0])), (max(a_, q[1]), b_)) if s[1] - s[0] > .03]
                for a_, b_ in cut: P.add((b_ - a_ - .005, .05, rh - .005), T @ Matrix.Translation(((a_ + b_) / 2, .0, z + rh / 2)), bev=.0028, mat=0, axis=0)
            if j % 2 == 0: [P.add((.19 if j % 4 else .13, .07, rh * 2 - .007), T @ Matrix.Translation((s * (sw / 2 - .06), -.012, z + rh)), bev=.005, mat=1) for s in (-1, 1)]
            z += rh; j += 1
        for x0, x1, z0, z1, f, i in H:
            if f < 0:      # panelled door, stone frame, step, lamp above
                xc = (x0 + x1) / 2; [P.add((.128, .03, .80), T @ Matrix.Translation((xc + (q - 1.5) * .132, .02, .40)), bev=.006, mat=2, axis=2) for q in range(4)]; [P.add((.21, .02, .26), T @ Matrix.Translation((xc + s * .125, .0, zz)), bev=.010, mat=2, axis=2) for s in (-1, 1) for zz in (.22, .58)]; P.add((.50, .012, .13), T @ Matrix.Translation((xc, .02, .90)), bev=.002, mat=7); P.add((.54, .04, .04), T @ Matrix.Translation((xc, .005, .81)), bev=.008, mat=1)
                [P.add((.10, .09, 1.02), T @ Matrix.Translation((xc + s * .31, -.012, .51)), bev=.012, mat=1, axis=2) for s in (-1, 1)]; P.add((.80, .13, .10), T @ Matrix.Translation((xc, -.03, 1.05)), bev=.014, mat=1); P.add((.78, .26, .07), T @ Matrix.Translation((xc, -.12, .035)), bev=.014, mat=1); P.add((.030, .05, .030), T @ Matrix.Translation((xc + .20, -.02, .43)), bev=.010, mat=8); continue
            xc, zc = (x0 + x1) / 2, (z0 + z1) / 2; on = R.random() < lit; P.add((ww, .01, wh), T @ Matrix.Translation((xc, .035, zc)), bev=.001, mat=7 if on else 6)
            for s in (-1, 1): P.add((.035, .04, wh), T @ Matrix.Translation((xc + s * (ww / 2 - .017), .015, zc)), bev=.005, mat=12, axis=2)
            for zz in (z0 + .017, zc + .06, z1 - .017): P.add((ww, .03, .028), T @ Matrix.Translation((xc, .017, zz)), bev=.004, mat=12)
            P.add((.026, .03, wh), T @ Matrix.Translation((xc, .017, zc)), bev=.004, mat=12, axis=2); P.add((ww + .16, .13, .05), T @ Matrix.Translation((xc, -.045, z0 - .025)), bev=.010, mat=1); P.add((ww + .12, .07, .085), T @ Matrix.Translation((xc, -.022, z1 + .043)), bev=.010, mat=1); P.add((.085, .09, .12), T @ Matrix.Translation((xc, -.03, z1 + .05)), bev=.010, mat=1, axis=2)
            if side in (0, 2) or near:
                for s in (-1, 1):
                    c = xc + s * (ww / 2 + .105); [P.add((.022, .03, wh), T @ Matrix.Translation((c + q * .083, -.036, zc)), bev=.004, mat=2, axis=2) for q in (-1, 1)]
                    for q in range(7): P.add((.15, .022, wh / 7 - .012), T @ Matrix.Translation((c, -.034, z0 + wh * (q + .5) / 7)) @ Matrix.Rotation(.35, 4, 'X'), bev=.003, mat=2)
            if flowers and side == 0 and f > 0 and R.random() < .45:
                P.add((ww + .06, .11, .085), T @ Matrix.Translation((xc, -.12, z0 + .02)), bev=.008, mat=8)
                for q in range(15): u = .5 if q % 2 else -.5; P.add((.05,) * 3, T @ Matrix.Translation((xc + (q / 14 - .5) * ww, -.12 - R.uniform(0, .05), z0 + .08 + R.uniform(0, .06))) @ Matrix.Rotation(R.uniform(0, 3), 4, (R.random(), R.random(), 1)), bev=.018, mat=10 if q % 3 else 11)
        for zz, o, q in ((h - .03, .05, .06), (h + .04, .10, .07), (fh - .02, .035, .05)): P.add((sw + o * 2, .10 + o, q), T @ Matrix.Translation((0, -.0, zz)), bev=.012, mat=1)
        n = int(sw / .13); [P.add((.055, .09, .06), T @ Matrix.Translation((sw * ((i + .5) / n - .5), -.05, h - .085)), bev=.006, mat=1) for i in range(n)]
        rz, inset = .86, .34; L = math.hypot(rz, inset); nr = 7      # slates, one by one
        for r in range(nr):
            u = (r + .5) / nr; ww_ = sw + .10 - 2 * inset * u; n = max(3, int(ww_ / .17)); st = .5 * (r % 2)
            for i in range(n + (r % 2)):
                x = ww_ * ((i + .5 - st * 1.0) / n - .5)
                if abs(x) > ww_ / 2: continue
                P.add((min(ww_ / n, .5) - .006, .022, L / nr * 1.25), T @ Matrix.Translation((x, -.05 + inset * u, h + .08 + rz * u)) @ Matrix.Rotation(-math.atan2(inset, rz) + .05, 4, 'X'), bev=.005, mat=3, axis=2)
        if side in (0, 2):
            for i in range(max(1, nw - 1) if nw > 1 else 1):
                x = sw * ((i + .5) / max(1, nw - 1) - .5) if nw > 1 else 0; y, z = .02, h + .13; P.add((.36, .34, .46), T @ Matrix.Translation((x, y + .13, z + .23)), bev=.010, mat=1); P.add((.24, .02, .34), T @ Matrix.Translation((x, y - .045, z + .24)), bev=.002, mat=7 if R.random() < lit else 6); [P.add((.022, .03, .34), T @ Matrix.Translation((x + q, y - .055, z + .24)), bev=.003, mat=12, axis=2) for q in (-.115, 0, .115)]; P.add((.26, .03, .022), T @ Matrix.Translation((x, y - .055, z + .26)), bev=.003, mat=12)
                for q in (-1, 1): P.add((.25, .42, .025), T @ Matrix.Translation((x + q * .105, y + .10, z + .53)) @ Matrix.Rotation(q * .62, 4, 'Y'), bev=.006, mat=3, axis=1)
    P.add((w - .55, d - .55, .06), (0, 0, h + .96), bev=.012, mat=1); P.add((w - .62, d - .62, .85), (0, 0, h + .50), bev=.01, mat=5)
    for i in range(1 if seed % 2 else 0 if seed % 3 else 1):
        cx, cy = (w / 2 - .42) * (1 - 2 * i), d * .16; ch = R.uniform(.55, .85); n = int(ch / .075)
        P.add((.36, .22, ch), (cx, cy, h + .95 + ch / 2), bev=.001, mat=5)
        for r in range(n):
            for sx, sy, lx, ly in ((0, -1, .39, .05), (0, 1, .39, .05), (1, 0, .05, .25), (-1, 0, .05, .25)):
                L_ = max(lx, ly); m = 3 if L_ > .3 else 2; ofs = (r % 2) * .5
                for q in range(m): t_ = L_ * ((q + .5) / m - .5) + (ofs - .25) * L_ / m * .4; P.add((L_ / m - .010, .035, .066) if lx > ly else (.035, L_ / m - .010, .066), (cx + sx * .185 + (t_ if lx > ly else 0), cy + sy * .115 + (0 if lx > ly else t_), h + .99 + r * .075), bev=.006, mat=4)
        P.add((.46, .32, .07), (cx, cy, h + 1.0 + n * .075), bev=.012, mat=1); [P.add((.085, .085, .20), (cx + q, cy, h + 1.12 + n * .075), bev=.022, mat=8, axis=2, taper=.8) for q in (-.11, .11)]
    o = P.make(k, M); me = o.data; me.name = k; bpy.data.objects.remove(o); return me


def glass(lit=False):
    n = 'rk_glass_lit' if lit else 'rk_glass'; m = bpy.data.materials.get(n)
    if m: return m
    m = bpy.data.materials.new(n); g = G(m); o = g.n('OutputMaterial'); p = g.n('BsdfPrincipled'); g.L.new(p.outputs[0], o.inputs[0]); pn = g.xyz(g.n('Attribute', attribute_name='pn').outputs['Vector']); u = g.rng(g.add(pn[2], g.mul(pn[0], .5)), -1.2, 1.2, 0, 1); isl = g.n('NewGeometry').outputs['Random Per Island']
    if lit: c = g.mix(u, (1.0, .42, .10), (1.0, .72, .30)); g.set(p.inputs['Emission Color'], c); g.set(p.inputs['Emission Strength'], g.rng(isl, 0, 1, .8, 1.6)); p.inputs['Base Color'].default_value = (.1, .05, .02, 1)
    else:
        c = g.mix(u, (.015, .025, .055), (.16, .27, .42)); band = g.m('PINGPONG', g.add(g.mul(pn[0], .8), g.mul(pn[2], .6)), .9); c = g.mix(g.mul(g.rng(band, .62, .70, 0, 1), .45), c, (.45, .58, .70)); g.set(p.inputs['Base Color'], c)
    p.inputs['Roughness'].default_value = .18; return m


def place(me, loc, rz=0.0, s=1.0, name=None, par=None): o = link(bpy.data.objects.new(name or me.name, me)); o.location = loc; o.rotation_euler = (0, 0, rz); o.scale = (s,) * 3 if not isinstance(s, tuple) else s; o.parent = par; return o


# ---- land and sky -----------------------------------------------------------------------------------------------------------------------------
def turf(name='rk_turf', dark=(.040, .095, .014), mid=(.085, .185, .022), light=(.19, .31, .045), soil=(.21, .115, .055), path=None, scale=1.0):
    """ground under and beyond the blades: two clear greens in torn patches, bare soil spots; path = fn(g, x, y) -> 0..1 where the track runs"""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m['rick_matched'] = 1; g = G(m); o = g.n('OutputMaterial'); p = g.n('BsdfPrincipled'); g.L.new(p.outputs[0], o.inputs[0]); v = g.n('TexCoord').outputs['Object']; x, y, z = g.xyz(v); a = g.noise(v, .16 * scale, 4, .6, 1.2); b = g.noise(v, .9 * scale, 4, .65, .8); f = g.noise(v, 14 * scale, 3, .7)
    c = g.mix(g.rng(g.add(g.mul(a, .65), g.mul(b, .35)), .46, .54, 0, 1), dark, mid); c = g.mix(g.rng(b, .53, .60, 0, 1), c, light); c = g.mix(g.mul(g.rng(f, .50, .66, 0, 1), .55), c, dark); c = g.mix(g.mul(g.rng(g.noise(v, 1.7 * scale, 4, .7), .58, .64, 0, 1), .75), c, tuple(q * .8 for q in soil))
    if path: s = path(g, x, y); e = g.add(s, g.mul(g.add(g.noise(v, 2.2, 4, .7), -.5), .55)); sc = g.mix(g.rng(g.noise(v, 7, 4, .7), .42, .62, 0, 1), soil, tuple(q * 1.75 for q in soil)); sc = g.mix(g.rng(g.noise(v, 24, 2, .6), .62, .70, 0, 1), sc, tuple(q * .4 for q in soil)); rut = g.rng(g.m('ABSOLUTE', g.m('SUBTRACT', s, .80)), .02, .16, 1, 0); sc = g.mix(g.mul(rut, .6), sc, tuple(q * .45 for q in soil)); cr = g.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); g.set(cr.inputs['Vector'], g.scl(v, 5.0)); sc = g.mix(g.mul(g.rng(cr.outputs[0], .035, .0, 0, 1), .55), sc, tuple(q * .3 for q in soil)); c = g.mix(g.rng(e, .40, .52, 0, 1), c, sc)
    g.set(p.inputs['Base Color'], c); p.inputs['Roughness'].default_value = .95; p.inputs['Specular IOR Level'].default_value = .1; bp = g.n('Bump'); bp.inputs[0].default_value = .5; bp.inputs[1].default_value = .05; g.set(bp.inputs['Height'], f); g.L.new(bp.outputs[0], p.inputs['Normal']); return m


def hills(name, y0, w, height, seed=1, col=((.030, .13, .020), (.17, .36, .035)), rock=None, depth=60, n=150, haze=(.45, .62, .82), k=.25, z0=0.0, cx=0.0):
    """a ridge with torn light and dark greens and optional bare rock tops, paler and bluer with k"""
    from mathutils import noise as N
    bm = bmesh.new(); nd = 34; V = []
    for j in range(nd + 1):
        r = []
        for i in range(n + 1):
            x = w * (i / n - .5); u = j / nd; e = math.sin(math.pi * min(1, u * .62 + .0)) ** 1.1; q = N.fractal(Vector((x * 3.2 / w * 3, u * 1.6 + seed * 9.1, seed)), .9, 2.1, 6); q2 = abs(N.noise(Vector((x * 26 / w, u * 5, seed + 4)))); r.append(bm.verts.new((x, u * depth, max(0, height * e * (.62 + .60 * q) - height * .12 * q2 * e))))
        V.append(r)
    for j in range(nd):
        for i in range(n): bm.faces.new((V[j][i], V[j][i + 1], V[j + 1][i + 1], V[j + 1][i]))
    m = bpy.data.materials.new(name); g = G(m); o = g.n('OutputMaterial'); p = g.n('BsdfPrincipled'); g.L.new(p.outputs[0], o.inputs[0]); v = g.n('TexCoord').outputs['Object']; x, y, z = g.xyz(v); s = 60. / w; a = g.noise(g.scl(v, (s * .10, s * .10, s * .35)), 1, 5, .62, 1.4); b = g.noise(g.scl(v, s * .9), 1, 4, .7)
    c = g.mix(g.rng(a, .47, .53, 0, 1), col[0], col[1]); c = g.mix(g.mul(g.rng(b, .52, .62, 0, 1), .6), c, col[0])
    if rock: st = g.noise(g.scl(v, (s * 1.2, s * 1.2, s * .15)), 1, 4, .7); rc = g.mix(g.rng(st, .42, .58, 0, 1), tuple(q * .5 for q in rock), rock); c = g.mix(g.rng(g.add(z, g.mul(a, height * .5)), height * .78, height * .86, 0, 1), c, rc)
    c = g.mix(k, c, haze); g.set(p.inputs['Base Color'], c); p.inputs['Roughness'].default_value = 1; p.inputs['Specular IOR Level'].default_value = 0; g.set(p.inputs['Emission Color'], haze); p.inputs['Emission Strength'].default_value = k * .35; ob = obj(name, bm, m, (cx, y0, z0), smooth=50); return ob


def torn_sky(path, seed=3, zen=(.022, .125, .43), mid=(.13, .36, .72), hor=(.68, .82, .92), lit=(1.0, .985, .96), shade=(.42, .50, .68), cover=.57, w=3072, warm=None):
    """draws a full sky (upper half matters) of torn, wind-blown clouds on deep blue and saves it as png; clouds shrink toward the horizon"""
    if os.path.exists(path): return path
    from scipy import ndimage as nd
    from PIL import Image
    R = np.random.default_rng(seed); S = 1024
    def tile(b):      # periodic noise by spectrum
        f = np.fft.fftfreq(S) * S; r = np.hypot(*np.meshgrid(f, f)); r[0, 0] = 1; a = r ** -b; a[r < 3] = 0; q = np.fft.ifft2(np.fft.fft2(R.standard_normal((S, S))) * a).real; return (q - q.mean()) / q.std()
    A, B, W1, W2 = tile(2.1), tile(1.25), tile(2.4), tile(2.4); h = w // 2; v = (np.arange(h) + .5) / h; el = (0.5 - v) * np.pi; az = (np.arange(w) + .5) / w * 2 * np.pi
    def smp(T, x, y): return nd.map_coordinates(T, [y % S, x % S], order=1, mode='wrap')
    img = np.zeros((h, w, 3), np.float32)
    for j0 in range(0, h, 128):
        e = el[j0:j0 + 128][:, None]; t = np.clip(np.sin(e), 0, 1); base = np.where((t < .28)[..., None], np.array(hor) + (np.array(mid) - np.array(hor)) * np.clip(t / .28, 0, 1)[..., None] ** .8, np.array(mid) + (np.array(zen) - np.array(mid)) * np.clip((t - .28) / .72, 0, 1)[..., None]); base = np.broadcast_to(base, (len(e), w, 3))
        q = 1 / (.34 + .9 * np.clip(np.sin(e), 0, 1)) ** .8; x = np.broadcast_to(az[None] * 2 * S / (2 * np.pi), (len(e), w)); y = np.broadcast_to(np.sin(np.clip(e, 0, 2)) ** .75 * 620, x.shape); wx, wy = smp(W1, x, y) * 34, smp(W2, x, y) * 26; n = smp(A, x + wx, y + wy) * .92 + smp(B, x * 3 + wx * 2, y * 3 + wy * 2) * .20; th = (.5 - cover) * 2.2
        a = np.clip((n - th) / 1.25, 0, 1); a = a * a * (3 - 2 * a); n2 = smp(A, x + wx + 9, y + wy + 12) * .92; k = np.clip((n - n2) * .55 + .72 - np.clip(n - th - .9, 0, 2) * .28, 0, 1)[..., None]; c = np.array(shade) + (np.array(lit) - np.array(shade)) * k; a = (a * np.clip((t - .015) / .06, 0, 1))[..., None]; q = base * (1 - a) + c * a
        if warm is not None: g_ = np.clip(1 - t / .35, 0, 1)[..., None] ** 1.5; q = q * (1 - g_ * .75) + (q * .35 + np.array(warm) * .75) * g_ * .75
        img[j0:j0 + 128] = q
    for c in range(3): img[..., c] = nd.gaussian_filter(img[..., c], 1.6)
    s = np.where(img <= .0031308, img * 12.92, 1.055 * np.clip(img, 1e-6, 1) ** (1 / 2.4) - .055); Image.fromarray((np.clip(s, 0, 1) * 255).astype('uint8')).save(path); return path


def sky(kind='day', rz=0.0, strength=1.0, fill=(.42, .56, .92), fs=.62, **k):
    os.makedirs(HERE + '/cards/sky', exist_ok=True); p = torn_sky(f'{HERE}/cards/sky/{kind}.png', **k); w = bpy.context.scene.world or bpy.data.worlds.new('W'); bpy.context.scene.world = w; g = G(w); o = g.n('OutputWorld'); tc = g.n('TexCoord'); mp = g.n('Mapping'); mp.inputs['Rotation'].default_value[2] = rz; g.L.new(tc.outputs['Generated'], mp.inputs[0]); e = g.n('TexEnvironment'); e.image = bpy.data.images.load(p, check_existing=True); e.image.pack(); g.L.new(mp.outputs[0], e.inputs[0]); a, b = g.n('Background'), g.n('Background'); g.L.new(e.outputs[0], a.inputs[0]); a.inputs[1].default_value = strength; b.inputs[0].default_value = (*fill, 1); b.inputs[1].default_value = fs; lp = g.n('LightPath'); mx = g.n('MixShader'); g.L.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); g.L.new(b.outputs[0], mx.inputs[1]); g.L.new(a.outputs[0], mx.inputs[2]); g.L.new(mx.outputs[0], o.inputs[0]); return w


def grade(sat=.92, contrast=1.06, glow=.35, thr=1.0, vig=.16):
    """last look step in the compositor: glow round bright things, a little contrast and colour, darker corners"""
    sc = bpy.context.scene; sc.use_nodes = True; t = sc.node_tree; N, L = t.nodes, t.links; N.clear(); r = N.new('CompositorNodeRLayers'); gl = N.new('CompositorNodeGlare'); gl.glare_type = 'FOG_GLOW'; gl.threshold = thr; gl.size = 7; gl.mix = glow - 1; gl.quality = 'MEDIUM'; hs = N.new('CompositorNodeHueSat'); hs.inputs['Saturation'].default_value = sat; bc = N.new('CompositorNodeBrightContrast'); bc.inputs['Contrast'].default_value = (contrast - 1) * 10; bc.use_premultiply = False
    em = N.new('CompositorNodeEllipseMask'); em.width, em.height = 1.05, 1.05; bl = N.new('CompositorNodeBlur'); bl.filter_type = 'FAST_GAUSS'; bl.use_relative = True; bl.factor_x = bl.factor_y = 32; mv = N.new('CompositorNodeMapRange'); mv.inputs[3].default_value = 1 - vig; mv.inputs[4].default_value = 1; mx = N.new('CompositorNodeMixRGB'); mx.blend_type = 'MULTIPLY'; cp = N.new('CompositorNodeComposite')
    L.new(r.outputs[0], gl.inputs[0]); L.new(gl.outputs[0], hs.inputs['Image']); L.new(hs.outputs[0], bc.inputs[0]); L.new(em.outputs[0], bl.inputs[0]); L.new(bl.outputs[0], mv.inputs[0]); L.new(bc.outputs[0], mx.inputs[1]); L.new(mv.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], cp.inputs[0])


def banner(w, h, field, crest, trim=(.85, .60, .10), par=None, loc=(0, 0, 0), rot=(0, 0, 0), design=None, name='banner'):
    """hanging cloth with folds, trim, an emblem and a fringe; design = png path of the emblem (drawn), else a sun-and-moon crest"""
    from PIL import Image, ImageDraw
    p = f'{HERE}/cards/pics/bn_{name}.png'; W, H_ = 400, int(400 * h / w)
    if not os.path.exists(p):
        u = lambda c: tuple(int(255 * (12.92 * x if x <= .0031 else 1.055 * x ** (1 / 2.4) - .055)) for x in c); im = Image.new('RGB', (W * 2, H_ * 2), u(field)); d = ImageDraw.Draw(im); d.rectangle((24, 24, W * 2 - 24, H_ * 2 - 24), outline=u(trim), width=16); d.rectangle((52, 52, W * 2 - 52, H_ * 2 - 52), outline=u(trim), width=5)
        if design: design(d, W * 2, H_ * 2, u(crest), u(trim), u(field))
        im.resize((W, H_), Image.LANCZOS).save(p)
    o = sets.panel(w, h, sets.image_mat('bn_' + name, p, rough=.9), loc, rot, par, name); bpy.context.view_layer.objects.active = o; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.subdivide_edges(bm, edges=bm.edges, cuts=14, use_grid_fill=True)
    for v in bm.verts: v.co.y += .018 * math.sin(v.co.x / w * 15) * (.4 + .6 * (.5 - v.co.z / h))
    bm.to_mesh(o.data); bm.free(); o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); fr = Pieces(2); n = int(w / .028); [fr.add((.018, .012, .075), (w * ((i + .5) / n - .5), 0, -h / 2 - .035), bev=.003, axis=2) for i in range(n)]; fr.make('fringe', paint('rk_gold_thread', trim, 'cloth'), o); lathe([(.018, -w / 2 - .07), (.018, w / 2 + .07)], OAKR(), (0, 0, h / 2 + .01), (0, math.pi / 2, 0), o, 14, 'rod'); return o


def flamecard(n=3):
    """three drawn flames, three tones each (deep orange, yellow, pale core) with soft edges"""
    from PIL import Image, ImageDraw, ImageFilter
    for i in range(n):
        p = f'{HERE}/cards/pics/flame{i}.png'
        if os.path.exists(p): continue
        R = random.Random(i + 3); im = Image.new('RGBA', (512, 768)); d = ImageDraw.Draw(im); tongues = [(256 + R.uniform(-20, 20), 740, 150, R.uniform(560, 680), R.uniform(-60, 60))] + [(256 + s * R.uniform(80, 120), 742, 90, R.uniform(260, 420), s * R.uniform(-10, 70)) for s in (-1, 1)] + [(256 + s * 40, 742, 100, R.uniform(330, 520), s * R.uniform(20, 90)) for s in (-1, 1)]
        for k, c in ((1.0, (255, 84, 14, 255)), (.70, (255, 176, 28, 255)), (.40, (255, 244, 190, 255))):
            for x, y, w, h, l in tongues:
                L_, R_ = [], []
                for q in range(31): u = q / 30.; r = w * k * math.sin(math.pi * min(1, u * .82 + .18)) ** .9 * (1 - u) ** .55; cx = x + l * u ** 1.6 + 16 * math.sin(u * 7 + i * 2 + x) * u; yy = y - h * (k ** .75) * u; L_.append((cx - r, yy)); R_.append((cx + r, yy))
                d.polygon(L_ + R_[::-1], fill=c)
        im.filter(ImageFilter.GaussianBlur(2.2)).save(p)


def fire(loc, w=.5, a=0, b=1, par=None, watt=40, logs=True, seed=0):
    """log fire: drawn flame changing shape every 3 frames and leaning, burning logs, ring of stones, glow, flickering lamp"""
    flamecard(); from rig import cardmat, keyxyz, show; e = empty('FIRE', loc, par); R = random.Random(seed)
    for i in range(3):
        m = bpy.data.materials.get(f'rk_flame{i}')
        if not m:
            m = bpy.data.materials.new(f'rk_flame{i}'); g = G(m); o = g.n('OutputMaterial'); t = g.n('TexImage'); t.image = bpy.data.images.load(f'{HERE}/cards/pics/flame{i}.png', check_existing=True); t.image.pack(); em = g.n('Emission'); em.inputs[1].default_value = 1.7; g.L.new(t.outputs[0], em.inputs[0]); tr = g.n('BsdfTransparent'); mx = g.n('MixShader'); g.L.new(t.outputs[1], mx.inputs[0]); g.L.new(tr.outputs[0], mx.inputs[1]); g.L.new(em.outputs[0], mx.inputs[2]); g.L.new(mx.outputs[0], o.inputs[0])
        q = sets.panel(w, w * 1.5, m, (0, 0, w * .70), par=e, name=f'flame{i}'); noshadow(q); fr = {f for f in range(a, b) if ((f - a) // 3 + seed) % 3 == i}; show(q, fr, a, b); keyxyz(q, 'scale', {f: (1 + .06 * math.sin(f * 1.3), 1, 1 + .10 * math.sin(f * .9 + 1)) for f in range(a, b)})
    if logs:
        [tube([(math.cos(t) * w * .62, math.sin(t) * w * .40, .03), (-math.cos(t) * w * .1, 0, w * .26)], w * .075, paint('rk_burnt', (.10, .055, .035), 'wood', src='obj', light=(.55, .13, .03)), e, 'log') for t in (.2, 1.5, 2.8, 4.1, 5.3)]; P = Pieces(seed + 1); [P.add((w * .22, w * .17, w * .15), Matrix.Translation((math.cos(t) * w * .78, math.sin(t) * w * .62, w * .05)) @ Matrix.Rotation(t, 4, 'Z') @ Matrix.Rotation(R.uniform(-.3, .3), 4, 'X'), bev=w * .045) for t in [6.283 * i / 11 for i in range(11)]]; P.make('firestones', paint('rk_firestone', (.30, .28, .28), 'stone', tone=.25), e)
    if watt: l = bpy.data.lights.new('fire', 'POINT'); l.color = (1, .50, .16); l.energy = watt; l.shadow_soft_size = w * .4; o = link(bpy.data.objects.new('fire', l)); o.parent = e; o.location = (0, -.05, w * .8); from rig import fcs, put; put(_efc(l), {f: watt * (1 + .14 * math.sin(f * 1.7) + .08 * math.sin(f * 3.1)) for f in range(a, b)})
    return e


def _efc(l): l.animation_data_create(); l.animation_data.action = bpy.data.actions.new('fireglow'); return l.animation_data.action.fcurves.new('energy')
