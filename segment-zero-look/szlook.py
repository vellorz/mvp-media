"""szlook.py: turns a finished street scene of ours into the "realistic setting" look studied from Segment Zero's December 2026 Shorts.
People, acting, props in hand and camera are left alone. What changes: house models, paving, surfaces, light, sky haze, lens blur, colour.
   python szlook.py SCENE.blend FRAME PERCENT OUT.png [hour=day|night] [samples=16] [save=OUT.blend]
All surfaces are made in Blender by code: nothing is downloaded, so there is no licence to track."""
import bpy, math, random, sys, numpy as np
from mathutils import Matrix, Vector

# ---------- node helper ----------
class G:
    def __init__(s, name):
        s.m = bpy.data.materials.new(name); s.m.use_nodes = True; s.m['sz'] = 1; s.t = s.m.node_tree; s.t.nodes.clear()
        s.out = s.n('OutputMaterial'); s.p = s.n('BsdfPrincipled'); s.t.links.new(s.p.outputs[0], s.out.inputs[0])
        s.obj = s.n('TexCoord').outputs['Object']; geo = s.n('NewGeometry'); s.isl = geo.outputs['Random Per Island']; s.pos = geo.outputs['Position']; s.nor = geo.outputs['Normal']
    def n(s, ty, **k):
        x = s.t.nodes.new('ShaderNode' + ty); [setattr(x, a, v) for a, v in k.items()]; return x
    def set(s, sock, v):
        if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, sock)
        else: sock.default_value = (*v, 1) if isinstance(v, tuple) and len(v) == 3 and sock.type == 'RGBA' else v
    def m_(s, op, a, b=0.0, c=0.0, clamp=False):
        x = s.n('Math', operation=op, use_clamp=clamp); [s.set(x.inputs[i], v) for i, v in enumerate((a, b, c))]; return x.outputs[0]
    def rng(s, v, a, b, c=0.0, d=1.0):
        x = s.n('MapRange', interpolation_type='SMOOTHSTEP'); [s.set(x.inputs[i], q) for i, q in enumerate((v, a, b, c, d))]; return x.outputs[0]
    def map(s, v, k, off=None):
        x = s.n('Mapping'); s.set(x.inputs[0], v); x.inputs['Scale'].default_value = k if isinstance(k, tuple) else (k,) * 3
        if off is not None: c = s.n('CombineXYZ'); [s.set(c.inputs[i], off) for i in range(3)]; s.set(x.inputs['Location'], c.outputs[0])
        return x.outputs[0]
    def noise(s, v, scale, det=4, rough=.6, dist=0.0):
        x = s.n('TexNoise'); s.set(x.inputs['Vector'], v)
        for k, q in (('Scale', scale), ('Detail', det), ('Roughness', rough), ('Distortion', dist)): x.inputs[k].default_value = q
        return x.outputs[0]
    def mix(s, f, a, b, bl='MIX'):
        x = s.n('Mix', data_type='RGBA', blend_type=bl); s.set(x.inputs[0], f); s.set(x.inputs[6], a); s.set(x.inputs[7], b); return x.outputs[2]
    def xyz(s, v): x = s.n('SeparateXYZ'); s.set(x.inputs[0], v); return x.outputs
    def hsv(s, c, h=.5, sat=1.0, v=1.0): x = s.n('HueSaturation'); s.set(x.inputs['Color'], c); s.set(x.inputs['Hue'], h); s.set(x.inputs['Saturation'], sat); s.set(x.inputs['Value'], v); return x.outputs[0]
    def bump(s, h, dist, strength=1.0, base=None):
        x = s.n('Bump'); x.inputs['Strength'].default_value = strength; x.inputs['Distance'].default_value = dist; s.set(x.inputs['Height'], h)
        if base is not None: s.set(x.inputs['Normal'], base)
        return x.outputs[0]
    def end(s, col, rough, nor=None, metal=0.0, spec=.4):
        s.set(s.p.inputs['Base Color'], col); s.set(s.p.inputs['Roughness'], rough); s.p.inputs['Metallic'].default_value = metal; s.p.inputs['Specular IOR Level'].default_value = spec
        if nor is not None: s.set(s.p.inputs['Normal'], nor)
        return s.m

_M = {}
def once(f):
    def w(*a):
        k = (f.__name__,) + a
        if k not in _M: _M[k] = f(*a)
        return _M[k]
    return w

@once
def plaster(rgb):
    """old lime plaster: big pale and dark clouds, rain streaks, dirt near the ground, brick showing through, fine sand grain"""
    g = G('sz_plaster'); o = g.obj; z = g.xyz(o)[2]
    big = g.noise(o, 1.3, 4); mid = g.noise(o, 6.0, 5, .65); fine = g.noise(o, 95.0, 3, .7); streak = g.noise(g.map(o, (9.0, 9.0, .7)), 1.0, 4, .6)
    c = g.mix(g.rng(big, .35, .68), tuple(x * .72 for x in rgb), tuple(min(1, x * 1.18) for x in rgb)); c = g.mix(g.m_('MULTIPLY', g.rng(streak, .52, .74), .50), c, tuple(x * .40 for x in rgb), 'MIX')
    c = g.mix(g.m_('MULTIPLY', g.rng(mid, .50, .75), .35), c, tuple(x * .55 for x in rgb)); c = g.mix(g.m_('MULTIPLY', g.rng(fine, .45, .75), .22), c, tuple(x * .5 for x in rgb))
    c = g.mix(g.m_('MULTIPLY', g.rng(g.m_('ADD', z, g.m_('MULTIPLY', mid, .8)), 1.25, .35), .62), c, (.085, .070, .055))
    br = g.n('TexBrick'); u = g.n('CombineXYZ'); x_ = g.xyz(o); g.set(u.inputs[0], g.m_('ADD', x_[0], x_[1])); g.set(u.inputs[1], z); g.set(br.inputs['Vector'], u.outputs[0])
    for k, v in (('Color1', (.30, .115, .060, 1)), ('Color2', (.20, .070, .040, 1)), ('Mortar', (.30, .26, .21, 1)), ('Scale', 1.0), ('Mortar Size', .006), ('Mortar Smooth', .3), ('Brick Width', .155), ('Row Height', .050)): br.inputs[k].default_value = v
    gone = g.rng(g.m_('ADD', g.noise(o, 2.1, 6, .62), g.m_('MULTIPLY', z, -.012)), .655, .672); c = g.mix(gone, c, g.mix(g.m_('MULTIPLY', mid, .5), br.outputs[0], (.1, .06, .04)))
    h = g.m_('ADD', g.m_('MULTIPLY', fine, .22), g.m_('MULTIPLY', mid, .9)); h = g.m_('ADD', h, g.m_('MULTIPLY', gone, g.m_('ADD', -1.6, g.m_('MULTIPLY', br.outputs[1], -.7))))
    return g.end(c, g.rng(mid, .3, .8, .72, .95), g.bump(h, .010, .85), spec=.25)

@once
def stone(rgb, wear=1.0):
    """cut sandstone: each block its own tone, pores, dark weathering"""
    g = G('sz_stone'); o = g.map(g.obj, 1.0, g.m_('MULTIPLY', g.isl, 31.0)); a = g.noise(o, 5.0, 5, .65); f = g.noise(o, 70.0, 3, .7); po = g.n('TexVoronoi'); g.set(po.inputs['Vector'], o); po.inputs['Scale'].default_value = 60.0
    c = g.mix(g.rng(a, .3, .72), tuple(x * .50 for x in rgb), tuple(min(1, x * 1.15) for x in rgb)); c = g.hsv(c, .5, 1.0, g.rng(g.isl, 0, 1, .74, 1.14)); c = g.mix(g.m_('MULTIPLY', g.rng(f, .5, .78), .4 * wear), c, tuple(x * .35 for x in rgb))
    pits = g.rng(po.outputs[0], .22, .05); h = g.m_('ADD', g.m_('MULTIPLY', f, .30), g.m_('ADD', a, g.m_('MULTIPLY', pits, -.35))); return g.end(c, g.rng(f, .3, .8, .62, .9), g.bump(h, .007, .8), spec=.3)

@once
def sett(rgb, wet, scale=1.0):
    """granite setts: rounded by feet, polished tops, dust or water between"""
    g = G('sz_sett'); o = g.map(g.obj, 1.0, g.m_('MULTIPLY', g.isl, 53.0)); a = g.noise(o, 14.0, 4, .6); f = g.noise(o, 160.0, 2, .7); w = g.noise(g.pos, .9, 4, .55, .4); dirt = g.noise(g.pos, 2.6, 5, .65)
    c = g.hsv(rgb, g.rng(g.isl, 0, 1, .47, .53), g.rng(g.isl, 0, 1, .55, 1.35), g.rng(g.m_('FRACT', g.m_('MULTIPLY', g.isl, 7.31)), 0, 1, .55, 1.35)); c = g.mix(g.m_('MULTIPLY', g.rng(a, .4, .75), .5), c, tuple(x * .42 for x in rgb)); c = g.mix(g.m_('MULTIPLY', g.rng(f, .55, .75), .5), c, tuple(min(1, x * 1.9) for x in rgb))
    c = g.mix(g.m_('MULTIPLY', g.rng(dirt, .50, .72), .45), c, (.115, .085, .055)); wetm = g.m_('MULTIPLY', g.rng(w, .60 - .22 * wet, .72 - .20 * wet), min(1, wet)); c = g.mix(wetm, c, g.hsv(c, .5, 1.1, .48))
    ro = g.m_('ADD', g.rng(a, .3, .75, .50, .74), g.m_('MULTIPLY', wetm, -.46), clamp=True); return g.end(c, ro, g.bump(g.m_('ADD', a, g.m_('MULTIPLY', f, .22)), .006, .75), spec=.5)

@once
def joint(wet):
    g = G('sz_joint'); a = g.noise(g.pos, 24.0, 5, .7); w = g.rng(g.noise(g.pos, .9, 4, .55, .4), .60 - .22 * wet, .72 - .20 * wet); c = g.mix(a, (.022, .016, .010), (.105, .078, .048)); return g.end(g.mix(g.m_('MULTIPLY', w, wet), c, (.012, .010, .009)), g.m_('ADD', .9, g.m_('MULTIPLY', g.m_('MULTIPLY', w, wet), -.75)), g.bump(a, .01), spec=.4)

@once
def wood(rgb, paint=1):
    """painted boards: grain runs along z, paint worn at random"""
    g = G('sz_wood'); o = g.map(g.obj, 1.0, g.m_('MULTIPLY', g.isl, 17.0)); gr = g.noise(g.map(o, (55.0, 55.0, 3.0)), 1.0, 4, .65); w = g.noise(o, 9.0, 5, .7); c = g.mix(g.rng(gr, .3, .7), tuple(x * .55 for x in rgb), tuple(min(1, x * 1.2) for x in rgb)); c = g.hsv(c, .5, 1.0, g.rng(g.isl, 0, 1, .75, 1.2))
    if paint: c = g.mix(g.rng(g.m_('ADD', w, g.m_('MULTIPLY', gr, .25)), .74, .80), c, (.23, .15, .085))
    return g.end(c, g.rng(gr, .2, .8, .42, .70), g.bump(gr, .004, .7), spec=.4)

@once
def tile(rgb):
    g = G('sz_tile'); o = g.map(g.obj, 1.0, g.m_('MULTIPLY', g.isl, 23.0)); a = g.noise(o, 16.0, 4, .65); moss = g.noise(g.pos, 1.6, 5, .65); c = g.hsv(rgb, g.rng(g.isl, 0, 1, .485, .515), 1.0, g.rng(g.isl, 0, 1, .55, 1.3)); c = g.mix(g.m_('MULTIPLY', g.rng(a, .45, .75), .55), c, tuple(x * .3 for x in rgb)); c = g.mix(g.m_('MULTIPLY', g.rng(moss, .56, .7), .55), c, (.07, .085, .035)); return g.end(c, .78, g.bump(a, .006, .7), spec=.3)

@once
def metal(rgb, ro):
    g = G('sz_metal'); a = g.noise(g.obj, 30.0, 4, .65); return g.end(g.mix(g.rng(a, .5, .75), rgb, (.10, .045, .02)), g.rng(a, .3, .75, ro, ro + .3), g.bump(a, .002, .5), metal=.75, spec=.5)

@once
def pane(lit, night):
    """window glass: a real mirror for the sky; behind it a dim room or a lamp-lit curtain"""
    g = G('sz_pane'); r = g.m_('FRACT', g.m_('MULTIPLY', g.isl, 91.7)); fold = g.noise(g.map(g.obj, (34.0, 34.0, 1.2)), 1.0, 2, .5); z = g.noise(g.obj, 1.1, 1)
    if lit:
        c = g.mix(fold, (.95, .30, .055), (1.0, .60, .20)); g.set(g.p.inputs['Emission Color'], c); g.set(g.p.inputs['Emission Strength'], g.m_('MULTIPLY', g.rng(r, 0, 1, .7, 2.4), g.rng(fold, .25, .75, .55, 1.25))); return g.end((.03, .015, .008), .12, spec=.5)
    c = g.mix(g.m_('MULTIPLY', g.rng(r, .55, .56), g.rng(fold, .3, .7, .4, 1.0)), (.010, .012, .016), (.20, .185, .16)); wob = g.noise(g.obj, 5.0, 2); return g.end(c, .045, g.bump(wob, .006, .35), spec=1.0)

# ---------- boxes with a thin crisp edge, collected in numpy ----------
class Boxes:
    def __init__(s): s.V, s.F, s.M, s.k = [], [], [], 0
    def add(s, size, M, mat, ch=.004):
        x, y, z = (q / 2 for q in size); ch = min(ch, x * .45, y * .45, z * .45); v = []
        for sx in (-1, 1):
            for sy in (-1, 1):
                for sz in (-1, 1): v += [(sx * x, sy * (y - ch), sz * (z - ch)), (sx * (x - ch), sy * y, sz * (z - ch)), (sx * (x - ch), sy * (y - ch), sz * z)]
        M = np.array(M); s.V.append(np.array(v) @ M[:3, :3].T + M[:3, 3]); s.F += [tuple(i + s.k for i in f) for f in BF]; s.M += [mat] * len(BF); s.k += 24
    def mesh(s, name, mats):
        me = bpy.data.meshes.new(name); me.from_pydata(np.concatenate(s.V).tolist(), [], s.F); [me.materials.append(m) for m in mats]; me.polygons.foreach_set('material_index', s.M); me.update(); return me

def _faces():
    """faces of a chamfered box, wound outwards; vertices are numbered 3 to a corner: x face, y face, z face"""
    c = {}; p = []; k = 0
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1): c[sx, sy, sz] = k; k += 3; p += [(sx, sy * .8, sz * .8), (sx * .8, sy, sz * .8), (sx * .8, sy * .8, sz)]
    F = []
    for a in range(3):
        for q in (-1, 1): F.append([c[t] + a for t in c if t[a] == q])
        b, d = [i for i in range(3) if i != a]
        for u in (-1, 1):
            for w in (-1, 1): F.append([c[t] + o for t in c if t[b] == u and t[d] == w for o in (b, d)])
    F += [[k, k + 1, k + 2] for k in c.values()]; R = []
    for f in F:      # order each face round its middle, outward
        P = np.array([p[i] for i in f]); m = P.mean(0); e = P[0] - m; e /= np.linalg.norm(e); n = m / np.linalg.norm(m); w = np.cross(n, e); R.append(tuple(f[i] for i in np.argsort([math.atan2((q - m) @ w, (q - m) @ e) for q in P])))
    return R
BF = _faces()

# ---------- a town house ----------
HOUSES = {'w1': (2.5, 2.0, 3), 'w2': (2.2, 2.0, 4), 'w3': (2.9, 2.0, 3), 'w4': (2.3, 2.0, 3), 'w5': (2.6, 2.0, 4)}
WALL = {'w1': (.52, .36, .17), 'w2': (.47, .27, .19), 'w3': (.36, .37, .27), 'w4': (.55, .47, .34), 'w5': (.30, .36, .42)}
SHUT = {'w1': (.035, .105, .085), 'w2': (.17, .055, .030), 'w3': (.23, .19, .11), 'w4': (.035, .085, .15), 'w5': (.24, .045, .035)}
ROOF = {'w1': (.27, .085, .045), 'w2': (.23, .075, .04), 'w3': (.085, .090, .105), 'w4': (.28, .095, .05), 'w5': (.095, .10, .12)}

def house(key, night):
    """stone ground floor, plaster above, windows set DEEP in the wall, thin glazing bars, slatted shutters, moulded cornice, gutter and rain pipe, tiles one by one. Front is -y, like housemesh()"""
    n = 'szH_' + key + ('n' if night else ''); me = bpy.data.meshes.get(n)
    if me: return me
    w, d, fl = HOUSES[key]; fh = 1.05; h = fl * fh; R = random.Random(key); B = Boxes(); T0 = Matrix.Translation; tst = (.42, .36, .27)
    mats = [plaster(WALL[key]), stone(tst), wood(SHUT[key]), tile(ROOF[key]), pane(0, night), pane(1, night), wood((.52, .48, .40)), metal((.05, .055, .06), .4), stone(tuple(x * .62 for x in tst)), wood((.10, .05, .025), 0)]
    for side, (sw, off, a) in enumerate(((w, d / 2, 0), (d, w / 2, math.pi / 2), (w, d / 2, math.pi), (d, w / 2, -math.pi / 2))):
        T = Matrix.Rotation(a, 4, 'Z') @ T0((0, -off, 0)); nw = max(1, round((sw - .2) / .80)); ww, wh, dp = .36, .60, .085; add = lambda s, x, y, z, m, ch=.004, r=None: B.add(s, T @ T0((x, y, z)) @ (r or Matrix()), m, ch)
        xs = [sw * ((i + .5) / nw - .5) for i in range(nw)]; door = R.randrange(nw) if side == 0 else -1
        for f in range(fl):
            m0 = 8 if f == 0 else 0; z0 = f * fh; holes = [(x - (.23 if (f, i) == (0, door) else ww / 2), x + (.23 if (f, i) == (0, door) else ww / 2), z0 + (0 if (f, i) == (0, door) else .25), z0 + (.88 if (f, i) == (0, door) else .25 + wh), (f, i) == (0, door)) for i, x in enumerate(xs)]
            e = [-sw / 2] + [q for a_ in holes for q in a_[:2]] + [sw / 2]
            if f:      # plaster: whole piers between the windows, then above and below them
                for q in range(0, len(e), 2): add((e[q + 1] - e[q], .12, fh), (e[q] + e[q + 1]) / 2, .06, z0 + fh / 2, 0, .001)
                for a_ in holes: add((a_[1] - a_[0], .12, a_[2] - z0), (a_[0] + a_[1]) / 2, .06, (a_[2] + z0) / 2, 0, .001); add((a_[1] - a_[0], .12, z0 + fh - a_[3]), (a_[0] + a_[1]) / 2, .06, (a_[3] + z0 + fh) / 2, 0, .001)
            else:      # ground floor: ashlar blocks with drawn-in joints
                add((sw, .02, fh), 0, .13, fh / 2, 9, .001); rh = fh / 6
                for r in range(6):
                    zz = rh * (r + .5); cut = [(-sw / 2, sw / 2)]
                    for a_ in holes:
                        if a_[2] - .02 < zz < a_[3] + .02: cut = [s_ for p, q in cut for s_ in ((p, min(q, a_[0])), (max(p, a_[1]), q)) if s_[1] - s_[0] > .02]
                    for p, q in cut:
                        m = max(1, round((q - p) / .36)); st = [p + (q - p) * (j + (.25 if r % 2 and 0 < j < m and m > 1 else 0)) / m for j in range(m + 1)]
                        for u, v in zip(st, st[1:]): add((v - u - .008, .115 + R.uniform(0, .006), rh - .008), (u + v) / 2, .055, zz, 8 if r else 8, .006)
            for x0, x1, a0, a1, dr in holes:
                x = (x0 + x1) / 2; zc = (a0 + a1) / 2; wd = x1 - x0; hh = a1 - a0
                if dr:
                    add((wd, .03, hh), x, .10, zc, 2)
                    for s in (-1, 1): add((.055, .05, hh), x + s * (wd / 2 - .027), .08, zc, 2); [add((.13, .02, .24), x + s * .085, .078, zz, 2, .008) for zz in (.20, .50)]; add((.085, .19, .92), x + s * (wd / 2 + .042), .035, .46, 1, .006)
                    add((wd - .1, .01, .14), x, .08, .775, 5 if night or R.random() < .3 else 4, .001); add((wd, .04, .025), x, .075, .69, 2); add((wd + .22, .24, .085), x, .01, a1 + .05, 1, .010); add((wd + .28, .28, .025), x, -.01, a1 + .105, 1, .005); add((wd + .30, .34, .055), x, -.10, .027, 1, .010); add((.018, .03, .018), x + .15, .055, .42, 7, .005); continue
                lit = R.random() < (.42 if night else 0); add((wd, .008, hh), x, dp + .022, zc, 5 if lit else 4, .001)
                for s in (-1, 1): add((.026, .03, hh), x + s * (wd / 2 - .013), dp, zc, 6); add((.05, .15, hh + .07), x + s * (wd / 2 + .025), .045, zc, 1, .005)
                for zz in (a0 + .013, a0 + hh * .64, a1 - .013): add((wd, .028, .022), x, dp, zz, 6, .003)
                add((.024, .032, hh), x, dp - .002, zc, 6, .003); [add((wd, .014, .010), x, dp + .004, a0 + hh * q, 6, .002) for q in (.32,)]
                add((wd + .17, .21, .032), x, .0, a0 - .017, 1, .007); add((wd + .12, .16, .03), x, .01, a0 - .045, 1, .005); add((wd + .12, .16, .055), x, .035, a1 + .03, 1, .005)
                if f: add((wd + .20, .22, .022), x, .0, a1 + .068, 1, .004); add((wd + .15, .18, .025), x, .02, a1 + .10, 1, .004)
                if f and side in (0, 2):
                    for s in (-1, 1):
                        c = x + s * (wd / 2 + .055 + wd / 4); sv = wd / 2 - .012; [add((.022, .020, hh), c + q * (sv / 2 - .011), -.012, zc, 2, .003) for q in (-1, 1)]; [add((sv, .020, .026), c, -.012, zz, 2, .003) for zz in (a0 + .013, zc, a1 - .013)]; ns = 19
                        for j in range(ns): add((sv - .04, .004, hh / ns * 1.15), c, -.011, a0 + hh * (j + .5) / ns, 2, .001, Matrix.Rotation(.62, 4, 'X'))
        for zz, o, q in ((fh, .05, .050), (fh + .035, .075, .022), (h - .13, .045, .05), (h - .02, .09, .06), (h + .025, .14, .035)): add((sw + o * 2, .12 + o, q), 0, .06 - o / 2 - .0, zz, 1, .006)
        nd = int(sw / .11); [add((.045, .09, .05), sw * ((i + .5) / nd - .5), -.035, h - .078, 1, .004) for i in range(nd)]
        if side in (0, 2):
            add((sw + .20, .075, .012), 0, -.115, h + .045, 7); add((sw + .20, .010, .055), 0, -.150, h + .070, 7, .003)      # gutter and rain pipe
            for q in (sw / 2 - .035,): add((.040, .040, h - .10), q, -.045, h / 2 + .02, 7, .016); [add((.055, .055, .018), q, -.045, zz, 7, .008) for zz in (.5, 1.5, 2.5, 3.5) if zz < h]
        rz, inset = .90, .52; L = math.hypot(rz, inset); nr = 13
        for r in range(nr):
            u = (r + .5) / nr; wr = sw + .16 - 2 * inset * u; m = max(3, int(wr / .105)); 
            for i in range(m + r % 2): 
                x = wr * ((i + .5 - .5 * (r % 2)) / m - .5)
                if abs(x) < wr / 2: add((wr / m - .004, .016, L / nr * 1.45), x + R.uniform(-.003, .003), -.07 + inset * u + R.uniform(-.004, .004), h + .07 + rz * u, 3, .005, Matrix.Rotation(-math.atan2(inset, rz) + .09, 4, 'X'))
        add((sw - .3, .04, L), 0, -.02 + inset * .5, h + .05 + rz / 2, 9, .001, Matrix.Rotation(-math.atan2(inset, rz), 4, 'X'))
    B.add((w - .24, d - .24, h), T0((0, 0, h / 2 + .01)), 9, .001); B.add((w - 1.0, d - 1.0, .05), T0((0, 0, h + .97)), 7)
    s = 1 if len(key) and key in ('w1', 'w4') else -1; cx = s * (w / 2 - .55); B.add((.34, .24, 1.0), T0((cx, .1, h + 1.0)), 0, .004); B.add((.40, .30, .05), T0((cx, .1, h + 1.5)), 1, .006); [B.add((.09, .09, .2), T0((cx + q, .1, h + 1.6)), 3, .02) for q in (-.09, .09)]
    return B.mesh(n, mats)

# ---------- paving ----------
def paving(cx, cy, rx, ry, wet, rgb, seed=1, size=.092):
    """small setts laid in shallow arcs (every fan 1.3 wide), each one tilted and worn a little differently; only as far as the lens can tell them apart"""
    R = np.random.default_rng(seed); g = np.array([-1, -.84, -.3, .3, .84, 1]); X, Y = np.meshgrid(g, g, indexing='ij'); r = (np.abs(X) ** 14 + np.abs(Y) ** 14) ** (1 / 14); k = np.maximum(np.abs(X), np.abs(Y)) / np.maximum(r, 1e-6); X, Y = X * np.where(r > 0, k, 1), Y * np.where(r > 0, k, 1); Z = .0075 * (1 - np.clip(X ** 8 + Y ** 8, 0, 2)); top = np.stack([X.ravel(), Y.ravel(), Z.ravel()], 1)
    rim = np.array([i * 6 + j for i, j in [(0, j) for j in range(6)] + [(i, 5) for i in range(1, 6)] + [(5, j) for j in range(4, -1, -1)] + [(i, 0) for i in range(4, 0, -1)]]); low = top[rim] * (1.0, 1.0, 1) - (0, 0, .055); base = np.concatenate([top, low]); nb = len(base)
    F = [(i * 6 + j, (i + 1) * 6 + j, (i + 1) * 6 + j + 1, i * 6 + j + 1) for i in range(5) for j in range(5)]; m = len(rim); F += [(rim[(q + 1) % m], rim[q], 36 + q, 36 + (q + 1) % m) for q in range(m)]; F = np.array(F)
    P = []; row = 0; y = cy - ry
    while y < cy + ry:
        x = cx - rx + (row % 2) * size * .5
        while x < cx + rx: u = ((x / 1.3) % 1) * 2 - 1; P.append((x, y + .085 * (1 - u * u), -u * .80 * .92)); x += size * (1 + .0)
        y += size * .80; row += 1
    P = np.array(P); N = len(P); a = np.arctan(P[:, 2]) * .55 * 0 + np.arctan(-2 * .085 * (((P[:, 0] / 1.3) % 1) * 2 - 1) * 2 / 1.3) + R.normal(0, .05, N); sx = size / 2 * R.uniform(.90, .975, N); sy = size / 2 * R.uniform(.86, .95, N) * np.cos(np.arctan(np.tan(a))) ** .5; tx, ty = R.normal(0, .035, N), R.normal(0, .035, N); hz = R.normal(-.008, .0026, N) + .006 * np.sin(P[:, 0] * 2.1) * np.sin(P[:, 1] * 1.7)
    bx, by, bz = base[:, 0][None] * sx[:, None], base[:, 1][None] * sy[:, None], base[:, 2][None]; V = np.stack([bx * np.cos(a)[:, None] - by * np.sin(a)[:, None] + P[:, 0][:, None], bx * np.sin(a)[:, None] + by * np.cos(a)[:, None] + P[:, 1][:, None], bz + bx * tx[:, None] + by * ty[:, None] + hz[:, None]], -1).reshape(-1, 3)
    A = (F[None] + (np.arange(N) * nb)[:, None, None]).reshape(-1, 4); me = bpy.data.meshes.new('sz_setts'); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.astype('f').ravel()); me.loops.add(A.size); me.loops.foreach_set('vertex_index', A.astype('i').ravel()); me.polygons.add(len(A)); me.polygons.foreach_set('loop_start', np.arange(0, A.size, 4, dtype='i')); me.polygons.foreach_set('use_smooth', np.ones(len(A), bool)); me.update(calc_edges=True); me.validate(); me.materials.append(sett(rgb, wet)); link(bpy.data.objects.new('sz_setts', me))
    me = bpy.data.meshes.new('sz_joint'); q = 60; me.from_pydata([(-q, -q, -.013), (q, -q, -.013), (q, q, -.013), (-q, q, -.013)], [], [(0, 1, 2, 3)]); me.materials.append(joint(wet)); link(bpy.data.objects.new('sz_joint', me))

def link(o): bpy.context.scene.collection.objects.link(o); return o

# ---------- light, air, lens, colour ----------
AIR = dict(day=dict(sun=(1.0, .80, .52), e=8.0, el=30, fill=(.34, .47, .92), fs=.95, haze=(.55, .60, .74), h0=5, h1=80, hmax=.80, soft=0, fstop=2.6, lift=(.985, .99, 1.03), gamma=(.985, 1.0, 1.03), gain=(1.035, 1.035, 1.02), sat=.93, glow=.06, thr=1.0),
           night=dict(sun=(.42, .60, 1.0), e=2.6, el=42, fill=(.12, .21, .56), fs=.85, haze=(.085, .125, .30), h0=4, h1=46, hmax=.66, soft=0, fstop=1.3, lift=(.98, .99, 1.03), gamma=(.97, 1.0, 1.05), gain=(1.09, 1.05, 1.0), sat=1.05, glow=.30, thr=.85))

def air(sc, A, focus):
    c = sc.camera.data; c.dof.use_dof = True; c.dof.focus_object = None; c.dof.focus_distance = focus; c.dof.aperture_fstop = A['fstop']; c.dof.aperture_blades = 0
    t = sc.node_tree; N, L = t.nodes, t.links; N.clear(); new = lambda ty: N.new('CompositorNode' + ty); r = new('RLayers')
    gl = new('Glare'); gl.glare_type = 'FOG_GLOW'; gl.quality = 'MEDIUM'; gl.threshold = A['thr']; gl.size = 8; gl.mix = A['glow'] - 1; L.new(r.outputs['Image'], gl.inputs[0])
    cb = new('ColorBalance'); cb.correction_method = 'LIFT_GAMMA_GAIN'; cb.lift, cb.gamma, cb.gain = A['lift'], A['gamma'], A['gain']; L.new(gl.outputs[0], cb.inputs[1])
    hs = new('HueSat'); hs.inputs['Saturation'].default_value = A['sat']; L.new(cb.outputs[0], hs.inputs['Image'])
    em = new('EllipseMask'); em.width, em.height = .95, .98; bl = new('Blur'); bl.filter_type = 'FAST_GAUSS'; bl.use_relative = True; bl.factor_x = bl.factor_y = 34; L.new(em.outputs[0], bl.inputs[0]); mv = new('MapRange'); mv.inputs[3].default_value = .72; mv.inputs[4].default_value = 1; L.new(bl.outputs[0], mv.inputs[0]); mx = new('MixRGB'); mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1; L.new(hs.outputs[0], mx.inputs[1]); L.new(mv.outputs[0], mx.inputs[2])
    L.new(mx.outputs[0], new('Composite').inputs[0])

def haze(A):
    """air between the lens and things: every surface fades to the haze colour with distance. Done in the surface, so edges stay clean under lens blur"""
    skip = ('RKC_', 'RK_ink', 'b_moon', 'b_star', 'cloud')
    for m in bpy.data.materials:
        if not m.use_nodes or m.name.startswith(skip) or not m.users: continue
        t = m.node_tree; o = next((n for n in t.nodes if n.type == 'OUTPUT_MATERIAL' and n.is_active_output), None)
        if not o or not o.inputs[0].is_linked: continue
        src = o.inputs[0].links[0].from_socket; N, L = t.nodes, t.links; cd = N.new('ShaderNodeCameraData'); mr = N.new('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP' if A['soft'] else 'LINEAR'; L.new(cd.outputs['View Distance'], mr.inputs[0]); mr.inputs[1].default_value = A['h0']; mr.inputs[2].default_value = A['h1']; pw = N.new('ShaderNodeMath'); pw.operation = 'POWER'; L.new(mr.outputs[0], pw.inputs[0]); pw.inputs[1].default_value = .62
        ml = N.new('ShaderNodeMath'); ml.operation = 'MULTIPLY'; L.new(pw.outputs[0], ml.inputs[0]); lp = N.new('ShaderNodeLightPath'); m2 = N.new('ShaderNodeMath'); m2.operation = 'MULTIPLY'; L.new(lp.outputs['Is Camera Ray'], m2.inputs[0]); m2.inputs[1].default_value = A['hmax']; L.new(m2.outputs[0], ml.inputs[1])
        e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = (*A['haze'], 1); mx = N.new('ShaderNodeMixShader'); L.new(ml.outputs[0], mx.inputs[0]); L.new(src, mx.inputs[1]); L.new(e.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], o.inputs[0])

@once
def lampglass():
    g = G('sz_lampglass'); g.set(g.p.inputs['Emission Color'], (1.0, .50, .15)); g.p.inputs['Emission Strength'].default_value = 7.0; return g.end((.1, .05, .02), .2)

def lantern(M, watt):
    """small wrought-iron wall lantern; watt = 0 leaves the light out"""
    B = Boxes(); T = Matrix.Translation; B.add((.03, .012, .16), T((0, -.006, .05)), 0, .003); B.add((.012, .19, .012), T((0, -.10, .10)), 0, .003); B.add((.10, .10, .010), T((0, -.19, -.045)), 0, .003); B.add((.13, .13, .018), T((0, -.19, .078)), 0, .006); B.add((.07, .07, .03), T((0, -.19, .098)), 0, .01); B.add((.074, .074, .11), T((0, -.19, .015)), 1, .003)
    for x in (-1, 1):
        for y in (-1, 1): B.add((.010, .010, .12), T((x * .042, -.19 + y * .042, .015)), 0, .002)
    o = link(bpy.data.objects.new('sz_lantern', B.mesh('sz_lantern', [metal((.035, .036, .040), .35), lampglass()]))); o.matrix_world = M
    if watt: l = bpy.data.lights.new('sz_lantern', 'POINT'); l.energy = watt; l.color = (1, .50, .16); l.shadow_soft_size = .06; q = link(bpy.data.objects.new('sz_lantern_light', l)); q.matrix_world = M @ T((0, -.27, .0))

def drain(x, y, rz):
    """iron drain cover, worn bright"""
    B = Boxes(); T = Matrix.Translation; [B.add((.30, .018, .02), T((0, q * .034 - .10, .004)), 0, .004) for q in range(7)]; [B.add((.022, .26, .024), T((q * .15, 0, .004)), 0, .004) for q in (-1, 0, 1)]; B.add((.34, .28, .01), T((0, 0, -.006)), 1); o = link(bpy.data.objects.new('sz_drain', B.mesh('sz_drain', [metal((.07, .072, .078), .3), joint(.9)]))); o.location = (x, y, 0); o.rotation_euler = (0, 0, rz)

def world(sc, A):
    """sky for the lens stays painted, but sinks into haze at the horizon; the blue fill light comes from above"""
    t = sc.world.node_tree; N, L = t.nodes, t.links; env = next(n for n in N if n.type == 'TEX_ENVIRONMENT'); bgs = [n for n in N if n.type == 'BACKGROUND']; cam = next(b for b in bgs if b.inputs[0].is_linked); fill = next(b for b in bgs if not b.inputs[0].is_linked)
    ge = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); L.new(ge.outputs['Generated'], sx.inputs[0]); mr = N.new('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'; L.new(sx.outputs[2], mr.inputs[0]); mr.inputs[1].default_value = .02; mr.inputs[2].default_value = .42; mr.inputs[3].default_value = .85; mr.inputs[4].default_value = 0
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L.new(mr.outputs[0], mx.inputs[0]); L.new(env.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (*A['haze'], 1); L.new(mx.outputs[2], cam.inputs[0]); fill.inputs[0].default_value = (*A['fill'], 1); fill.inputs[1].default_value = A['fs']

def apply(hour='day'):
    sc = bpy.context.scene; night = hour == 'night'; A = AIR[hour]; wet = .95 if night else .55
    for o in list(sc.objects):
        b = o.name.split('.')[0]
        if b.startswith('rkH_'): o.data = house(b[4:6], night)
        elif b in ('paving_slabs', 'Grid') or (o.type == 'MESH' and any(m and m.name.startswith(('farcob', 'b_nsett', 'cob')) for m in o.data.materials)): bpy.data.objects.remove(o)
    for o in sc.objects:
        if any(m and m.name == 'b_star' for m in getattr(o.data, 'materials', []) or []): o.hide_render = True      # small bright balls turn into big discs under lens blur
    cam = sc.camera.matrix_world.translation; paving(cam.x + .8, cam.y + 7.2, 6.8, 7.4, wet, (.245, .225, .205) if night else (.34, .29, .235))
    swap = {'kerbst': stone((.36, .33, .28)), 'pumpst': stone((.38, .35, .29)), 'ck_stone': stone((.42, .37, .29)), 'vk_barrel': wood((.27, .135, .055), 0), 'tubw': wood((.25, .12, .05), 0), 'vk_iron': metal((.035, .036, .040), .35), 'rk_iron': metal((.035, .036, .040), .35), 'ck_slate': tile((.10, .11, .135))}
    for o in sc.objects:
        if o.type in ('MESH', 'CURVE'):
            for s in o.material_slots:
                if s.material and s.material.name in swap: s.material = swap[s.material.name]
    for o in sc.objects:
        if o.type == 'LIGHT':
            if o.data.type == 'SUN': o.data.energy, o.data.color, o.data.angle = A['e'], A['sun'], .03; o.rotation_euler[0] = math.radians(90 - A['el'])
            elif o.name.startswith('lamp'): o.data.energy *= 1.15; o.data.color = (1, .52, .17)
    for i, o in enumerate([o for o in sc.objects if o.name.startswith('rkH_')]):      # wall lanterns down the street, lamps burn by day too, as his do
        k = o.name[4:6]; w, d, fl = HOUSES[k]; far = (o.matrix_world.translation.to_2d() - cam.to_2d()).length
        if far < 24:
            for sd in (0, 1, 3) if far > 6 else (0,):
                T = Matrix.Rotation((0, math.pi / 2, 0, -math.pi / 2)[sd], 4, 'Z') @ Matrix.Translation((.0 if sd else -.02, -(d if sd in (0, 2) else w) / 2 - .0, 1.30 if sd == 0 else 1.30)); M = o.matrix_world @ T; n = M.to_3x3() @ Vector((0, -1, 0))
                if n.dot(cam - M.translation) > 0: lantern(M, 30 if night else 0)
    f_ = sc.camera.matrix_world.to_quaternion() @ Vector((0, 0, -1)); r_ = Vector((f_.y, -f_.x, 0)); p_ = cam + f_ * 3.3 + r_ * .80; drain(p_.x, p_.y, math.atan2(-f_.x, f_.y) + .5)
    world(sc, A); haze(A); air(sc, A, float(OPT.get('focus', 2.6)))
    c = sc.cycles; c.samples = int(OPT.get('samples', 16)); c.max_bounces = 6; c.diffuse_bounces = 3; c.glossy_bounces = 3; c.use_denoising = True; c.sample_clamp_indirect = 4

OPT = {}
if __name__ == '__main__':
    import time
    a = [x for x in sys.argv[1:] if '=' not in x]; OPT.update(x.split('=', 1) for x in sys.argv[1:] if '=' in x); bpy.ops.wm.open_mainfile(filepath=a[0]); sc = bpy.context.scene; sc.frame_set(int(a[1])); t = time.time(); apply(OPT.get('hour', 'day')); print('BUILD', round(time.time() - t, 1)); sc.render.resolution_percentage = int(a[2]); sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = a[3]
    if 'clip' in OPT:      # clip=FIRST-LAST: a run of frames into the folder OUT
        import os; f0, f1 = map(int, OPT['clip'].split('-')); sc.render.use_persistent_data = True; os.makedirs(a[3], exist_ok=True)
        for f in range(f0, f1 + 1):
            p = f'{a[3]}/f{f:05d}.png'
            if not os.path.exists(p): sc.frame_set(f); sc.render.filepath = p; bpy.ops.render.render(write_still=True)
        sys.exit()
    if 'save' in OPT: bpy.ops.wm.save_as_mainfile(filepath=OPT['save'])
    t = time.time(); bpy.ops.render.render(write_still=True); print('RENDER', round(time.time() - t, 1))
