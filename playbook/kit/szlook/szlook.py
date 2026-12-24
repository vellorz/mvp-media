"""szlook.py: gives a finished scene of ours the realistic settings look (owner's yes, Dec 23 2026; studied from Segment Zero's December 2026 Shorts). Page: LOOK.md
People, acting, pictures, posters and camera path are left alone. What changes: houses, paving, stones, leaves, wear on every surface, light, haze, lens blur, colour.
   python -I szlook.py SCENE.blend FRAME PERCENT OUT.png [save=OUT.blend] [samples=16] [hour=day|dusk|night|eclipse|room|roomnight|jail] [focus=METRES] [sun=FACTOR] [clip=FIRST-LAST]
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
def joint(wet, rgb=(.34, .29, .235)):
    """earth between the setts; further off than the single setts reach it carries their pattern itself, dry, so that the end of the street is no mirror for the sky"""
    g = G('sz_joint'); a = g.noise(g.pos, 24.0, 5, .7); w = g.rng(g.noise(g.pos, .9, 4, .55, .4), .60 - .22 * wet, .72 - .20 * wet); near = g.mix(g.m_('MULTIPLY', w, wet), g.mix(a, (.060, .046, .031), (.170, .132, .088)), (.012, .010, .009)); far = g.rng(g.n('CameraData').outputs['View Distance'], 9.0, 13.5)
    v = g.n('TexVoronoi'); g.set(v.inputs['Vector'], g.pos); v.inputs['Scale'].default_value = 10.5; e = g.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); g.set(e.inputs['Vector'], g.pos); e.inputs['Scale'].default_value = 10.5; one = g.xyz(v.outputs['Color'])[0]; big = g.noise(g.pos, .5, 4)
    st = g.hsv(rgb, .5, .9, g.m_('MULTIPLY', g.rng(one, 0, 1, .60, 1.15), g.rng(big, .3, .7, .72, 1.05))); st = g.mix(g.rng(e.outputs[0], .10, .02), st, tuple(x * .28 for x in rgb))
    return g.end(g.mix(far, near, st), g.m_('MAXIMUM', g.m_('ADD', .9, g.m_('MULTIPLY', g.m_('MULTIPLY', w, wet), -.75)), g.m_('MULTIPLY', far, .92)), g.bump(a, .01), spec=.25)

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
    def add(s, size, M, mat, ch=.004, rough=0):
        x, y, z = (q / 2 for q in size); ch = min(ch, x * .45, y * .45, z * .45); v = []
        for sx in (-1, 1):
            for sy in (-1, 1):
                for sz in (-1, 1): v += [(sx * x, sy * (y - ch), sz * (z - ch)), (sx * (x - ch), sy * y, sz * (z - ch)), (sx * (x - ch), sy * (y - ch), sz * z)]
        v = np.array(v)
        if rough: v = v + np.repeat(np.random.default_rng(s.k).normal(0, rough, (8, 3)), 3, 0)
        M = np.array(M); s.V.append(v @ M[:3, :3].T + M[:3, 3]); s.F += [tuple(i + s.k for i in f) for f in BF]; s.M += [mat] * len(BF); s.k += 24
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
    n = 'szH_' + key + ('_lit' if night else ''); me = bpy.data.meshes.get(n)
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
        for q in range(8):      # boards under the tiles, narrower towards the ridge so that no corner sticks out
            u = (q + .5) / 8; add((sw + .06 - 2 * inset * (q + 1) / 8, .04, L / 8 + .02), 0, -.02 + inset * u, h + .05 + rz * u, 9, .001, Matrix.Rotation(-math.atan2(inset, rz), 4, 'X'))
        q = Vector((-inset, inset, rz)).to_track_quat('Z', 'Y').to_matrix().to_4x4()      # ridge tiles on the roof corner, over the cut ends of the rows
        for i in range(10): u = (i + .5) / 10; add((.105, .105, L / 10 * 1.35), sw / 2 + .045 - inset * u, -.045 + inset * u, h + .085 + rz * u, 3, .03, q)
    B.add((w - .24, d - .24, h), T0((0, 0, h / 2 + .01)), 9, .001); B.add((w - 1.0, d - 1.0, .05), T0((0, 0, h + .97)), 7)
    s = 1 if len(key) and key in ('w1', 'w4') else -1; cx = s * (w / 2 - .55); B.add((.34, .24, 1.0), T0((cx, .1, h + 1.0)), 0, .004); B.add((.40, .30, .05), T0((cx, .1, h + 1.5)), 1, .006); [B.add((.09, .09, .2), T0((cx + q, .1, h + 1.6)), 3, .02) for q in (-.09, .09)]
    return B.mesh(n, mats)

# ---------- paving ----------
def paving(spots, area, other, wet, rgb, seed=1, size=.092, reach=7.6):
    """small setts laid in shallow arcs (every fan 1.3 wide), each one tilted and worn a little differently; only as far as the lens can tell them apart"""
    R = np.random.default_rng(seed); g = np.array([-1, -.84, -.3, .3, .84, 1]); X, Y = np.meshgrid(g, g, indexing='ij'); r = (np.abs(X) ** 14 + np.abs(Y) ** 14) ** (1 / 14); k = np.maximum(np.abs(X), np.abs(Y)) / np.maximum(r, 1e-6); X, Y = X * np.where(r > 0, k, 1), Y * np.where(r > 0, k, 1); Z = .0075 * (1 - np.clip(X ** 8 + Y ** 8, 0, 2)); top = np.stack([X.ravel(), Y.ravel(), Z.ravel()], 1)
    rim = np.array([i * 6 + j for i, j in [(0, j) for j in range(6)] + [(i, 5) for i in range(1, 6)] + [(5, j) for j in range(4, -1, -1)] + [(i, 0) for i in range(4, 0, -1)]]); low = top[rim] * (1.0, 1.0, 1) - (0, 0, .055); base = np.concatenate([top, low]); nb = len(base)
    F = [(i * 6 + j, (i + 1) * 6 + j, (i + 1) * 6 + j + 1, i * 6 + j + 1) for i in range(5) for j in range(5)]; m = len(rim); F += [(rim[(q + 1) % m], rim[q], 36 + q, 36 + (q + 1) % m) for q in range(m)]; F = np.array(F)
    P = []; row = 0; S = np.array(spots); C = S[:, :2] + S[:, 2:] * (reach - 1.2); cx, cy = (C.min(0) + C.max(0)) / 2; rx, ry = np.ptp(C, 0) / 2 + reach; y = cy - ry
    while y < cy + ry:
        x = cx - rx + (row % 2) * size * .5
        while x < cx + rx: u = ((x / 1.3) % 1) * 2 - 1; P.append((x, y + .085 * (1 - u * u), -u * .80 * .92)); x += size * (1 + .0)
        y += size * .80; row += 1
    P = np.array(P); P = P[(np.linalg.norm(P[:, None, :2] - C[None], axis=2) < reach).any(1) & np.any([(P[:, 0] > a[0]) & (P[:, 0] < a[2]) & (P[:, 1] > a[1]) & (P[:, 1] < a[3]) for a in area], 0)]
    for a in other: P = P[~((P[:, 0] > a[0] - .04) & (P[:, 0] < a[2] + .04) & (P[:, 1] > a[1] - .04) & (P[:, 1] < a[3] + .04))]      # flagstones keep their own ground
    N = len(P)
    if not N: return
    a = np.arctan(P[:, 2]) * .55 * 0 + np.arctan(-2 * .085 * (((P[:, 0] / 1.3) % 1) * 2 - 1) * 2 / 1.3) + R.normal(0, .05, N); sx = size / 2 * R.uniform(.94, .995, N); sy = size / 2 * R.uniform(.92, .985, N) * np.cos(np.arctan(np.tan(a))) ** .5; tx, ty = R.normal(0, .035, N), R.normal(0, .035, N); hz = R.normal(-.008, .0026, N) + .006 * np.sin(P[:, 0] * 2.1) * np.sin(P[:, 1] * 1.7)
    bx, by, bz = base[:, 0][None] * sx[:, None], base[:, 1][None] * sy[:, None], base[:, 2][None]; V = np.stack([bx * np.cos(a)[:, None] - by * np.sin(a)[:, None] + P[:, 0][:, None], bx * np.sin(a)[:, None] + by * np.cos(a)[:, None] + P[:, 1][:, None], bz + bx * tx[:, None] + by * ty[:, None] + hz[:, None]], -1).reshape(-1, 3)
    A = (F[None] + (np.arange(N) * nb)[:, None, None]).reshape(-1, 4); me = bpy.data.meshes.new('sz_setts'); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.astype('f').ravel()); me.loops.add(A.size); me.loops.foreach_set('vertex_index', A.astype('i').ravel()); me.polygons.add(len(A)); me.polygons.foreach_set('loop_start', np.arange(0, A.size, 4, dtype='i')); me.polygons.foreach_set('use_smooth', np.ones(len(A), bool)); me.update(calc_edges=True); me.validate(); me.materials.append(sett(rgb, wet)); link(bpy.data.objects.new('sz_setts', me))
    v = [q for i, (x0, y0, x1, y1) in enumerate(sorted(set(tuple(round(k, 2) for k in a) for a in area))) for q in ((x0, y0, -.0115 - i * .0006), (x1, y0, -.0115 - i * .0006), (x1, y1, -.0115 - i * .0006), (x0, y1, -.0115 - i * .0006))]      # never two beds at one height: they would shade each other black
    me = bpy.data.meshes.new('sz_joint'); me.from_pydata(v, [], [(i, i + 1, i + 2, i + 3) for i in range(0, len(v), 4)]); me.materials.append(joint(wet, rgb)); link(bpy.data.objects.new('sz_joint', me))

def link(o): bpy.context.scene.collection.objects.link(o); return o

# ---------- light, air, lens, colour ----------
AIR = dict(day=dict(sun=(1.0, .80, .52), e=8.0, el=None, fill=(.34, .47, .92), fs=.95, haze=(.55, .60, .74), h0=5, h1=80, hmax=.80, soft=0, fstop=2.6, lift=(.985, .99, 1.03), gamma=(.985, 1.0, 1.03), gain=(1.035, 1.035, 1.02), sat=.93, glow=.06, thr=1.0),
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
    skip = ('RKC_', 'RK_ink', 'b_moon', 'b_star', 'cloud', 'af_glow', 'af_sun', 'af_moon', 'fl_halo', 'glint')
    for m in bpy.data.materials:
        if not m.use_nodes or m.name.startswith(skip) or not m.users: continue
        t = m.node_tree; o = next((n for n in t.nodes if n.type == 'OUTPUT_MATERIAL' and n.is_active_output), None)
        if not o or not o.inputs[0].is_linked: continue
        if any(n.type == 'BSDF_TRANSPARENT' for n in t.nodes): continue      # veils, smoke, cut-out cards: haze would fill their empty parts
        src = o.inputs[0].links[0].from_socket; N, L = t.nodes, t.links; al = src.node.inputs['Alpha'] if src.node.type == 'BSDF_PRINCIPLED' else None; cd = N.new('ShaderNodeCameraData'); mr = N.new('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP' if A['soft'] else 'LINEAR'; L.new(cd.outputs['View Distance'], mr.inputs[0]); mr.inputs[1].default_value = A['h0']; mr.inputs[2].default_value = A['h1']; pw = N.new('ShaderNodeMath'); pw.operation = 'POWER'; L.new(mr.outputs[0], pw.inputs[0]); pw.inputs[1].default_value = A.get('pow', .62)
        ml = N.new('ShaderNodeMath'); ml.operation = 'MULTIPLY'; L.new(pw.outputs[0], ml.inputs[0]); lp = N.new('ShaderNodeLightPath'); m2 = N.new('ShaderNodeMath'); m2.operation = 'MULTIPLY'; L.new(lp.outputs['Is Camera Ray'], m2.inputs[0]); m2.inputs[1].default_value = A['hmax']; L.new(m2.outputs[0], ml.inputs[1])
        if al and (al.is_linked or al.default_value < 1):      # see-through parts stay see-through
            m3 = N.new('ShaderNodeMath'); m3.operation = 'MULTIPLY'; L.new(ml.outputs[0], m3.inputs[0]); m3.inputs[1].default_value = al.default_value; ml = m3
            if al.is_linked: L.new(al.links[0].from_socket, m3.inputs[1])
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

def sky_ready(sc):
    """every scene gets a world with a background that is really used; an empty one gets a plain blue sky"""
    if not sc.world: sc.world = bpy.data.worlds.new('sz_sky')
    sc.world.use_nodes = True; t = sc.world.node_tree
    if not any(n.type == 'BACKGROUND' and n.outputs[0].is_linked for n in t.nodes): t.nodes.clear(); b = t.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value = (.20, .38, .75, 1); t.links.new(b.outputs[0], t.nodes.new('ShaderNodeOutputWorld').inputs[0]); print('NO SKY in this scene: plain blue put in, build a real one')

def world(sc, A):
    """sky for the lens stays painted, but sinks into haze at the horizon; the blue fill light comes from above"""
    t = sc.world.node_tree; N, L = t.nodes, t.links; bgs = [n for n in N if n.type == 'BACKGROUND' and n.outputs[0].is_linked]; cam = next((b for b in bgs if b.inputs[0].is_linked), bgs[0]); fill = next((b for b in bgs if b != cam and not b.inputs[0].is_linked), None); src = cam.inputs[0].links[0].from_socket if cam.inputs[0].is_linked else None
    if not fill:      # a sky with one background: the lens and mirrors keep it, the light comes from a second one
        to = [l.to_socket for l in cam.outputs[0].links]; fill = N.new('ShaderNodeBackground'); lp = N.new('ShaderNodeLightPath'); see = N.new('ShaderNodeMath'); see.operation = 'MAXIMUM'; L.new(lp.outputs['Is Camera Ray'], see.inputs[0]); L.new(lp.outputs['Is Glossy Ray'], see.inputs[1]); ms = N.new('ShaderNodeMixShader'); L.new(see.outputs[0], ms.inputs[0]); L.new(fill.outputs[0], ms.inputs[1]); L.new(cam.outputs[0], ms.inputs[2]); [L.new(ms.outputs[0], q) for q in to]
    ge = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); L.new(ge.outputs['Generated'], sx.inputs[0]); mr = N.new('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'; L.new(sx.outputs[2], mr.inputs[0]); mr.inputs[1].default_value = .02; mr.inputs[2].default_value = .42; mr.inputs[3].default_value = .85 * A.get('sky', 1); mr.inputs[4].default_value = 0
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L.new(mr.outputs[0], mx.inputs[0]); mx.inputs[6].default_value = cam.inputs[0].default_value; src and L.new(src, mx.inputs[6]); mx.inputs[7].default_value = (*A['haze'], 1); L.new(mx.outputs[2], cam.inputs[0]); fill.inputs[0].default_value = (*A['fill'], 1); fill.inputs[1].default_value = A['fs']

# ---------- everything that is not a street: walls, rooms, land, plants, props ----------
SKIP = ('af_glow', 'af_sun', 'af_moon', 'RKC_', 'RK_ink', 'sz_', 'pic_', 'anc_', 'bn_', 'b_moon', 'b_star', 'cloud', 'rl_', 'fl_halo', 'glint', 'cheek', 'chim', 'cs0', 'cs1', 'cs2')
KIND = (('leaf', ('leaf', 'ivy', 'bush', 'clump', 'hedge', 'stem', 'cactus', 'fleaf', 'c_leaf')), ('petal', ('bloom', 'fl0', 'fl1', 'fl2', 'flpet', 'vk_fl', 'fd_fl')), ('land', ('turf', 'soil', 'sand', 'grass', 'field', 'hay', 'straw', 'peb', 'dust', 'l_col', 'pbf')),
        ('water', ('wat', 'sea', 'riv', 'shal', 'puddle', 'pud', 'surf', 'pumpw')), ('metal', ('iron', 'brass', 'gold', 'gilt', 'steel', 'copper', 'tin', 'chrome', 'bris', 'rail', 'silver', 'nail', 'st_ir', 'coachcu')),
        ('cloth', ('velvet', 'curt', 'drape', 'carpet', 'linen', 'canvas', 'sack', 'rug', 'cloth', 'tick', 'quilt', 'sheet', 'scarf', 'sh', 'gores', 'cush', 'plume', 'feather', 'fur', 'tr_seat', 'strap', 'leather', 'string', 'cord')),
        ('food', ('fd_', 'sausage', 'crust', 'fat', 'pea', 'turnip', 'icing', 'cherry', 'wax', 'ch_skin')), ('paper', ('pages', 'paper', 'hallp', 'damask', 'pap', 'chart', 'book', 'sign', 'map', 'poster', 'm_land')),
        ('stone', ('stone', 'wall', 'brick', 'quoin', 'kerb', 'cob', 'sett', 'slab', 'temp', 'quay', 'plaster', 'stucco', 'cell', 'jail', 'facest', 'pumpst', 'st_fl', 'trim', 'claytile', 'slate')),
        ('wood', ('wood', 'oak', 'plank', 'floor', 'beam', 'joist', 'deal', 'trunk', 'bark', 'stage', 'shelf', 'counter', 'case', 'hull', 'fbox', 'lad', 'chair', 'frame', 'shut', 'door', 'riser', 'barrel', 'tub', 'box', 'boat', 'fl4', 'fl5', 'ceil', 'wain', 'st_gn', 'st_cr', 'tr_', 'shopgreen', 'prosc')))
def kind(n):
    n = n.lower()
    for k, w in KIND:
        if n.startswith(w) or any(len(x) > 3 and x in n for x in w): return k
    return 'thing'

#         tone  specks streaks crevice edges  bump   rough  sat
WEAR = {'wood':  (.42, .28, .55, .80, .45, .0022, (.38, .72), .92), 'stone': (.45, .45, .00, .85, .30, .0050, (.62, .95), .85), 'metal': (.35, .30, .00, .75, .50, .0008, (.22, .55), .95),
        'cloth': (.30, .20, .00, .70, .00, .0012, (.80, 1.0), .94), 'paper': (.11, .08, .00, .45, .00, .0004, (.65, .90), .88), 'thing': (.30, .24, .00, .70, .30, .0010, (.35, .65), .94),
        'land':  (.50, .45, .00, .00, .00, .0100, (.80, 1.0), .80), 'leaf': (.35, .15, .00, .00, .00, .0006, (.42, .70), .74), 'petal': (.20, .10, .00, .00, .00, .0004, (.55, .75), .90), 'food': (.22, .22, .00, .55, .00, .0010, (.25, .60), .96)}

def weather():
    """wear on every surface that is left: uneven tone, specks, streaks along the grain, dirt where things meet, rubbed edges, a real shine that changes over the surface. Colours and drawings stay"""
    n = 0
    for m in list(bpy.data.materials):
        if not m.use_nodes or not m.users or m.name.startswith(SKIP) or m.get('sz'): continue
        t = m.node_tree; N, L = t.nodes, t.links; p = next((x for x in N if x.type == 'BSDF_PRINCIPLED'), None); k = kind(m.name)
        if not p or (p.inputs['Emission Strength'].default_value > .3 and max(p.inputs['Emission Color'].default_value[:3]) > .05) or p.inputs['Alpha'].is_linked or p.inputs['Transmission Weight'].default_value > .3: continue
        g = G.__new__(G); g.m, g.t = m, t; tc = g.n('TexCoord').outputs['Object']; geo = g.n('NewGeometry'); isl = geo.outputs['Random Per Island']; m['sz'] = 1; n += 1
        bc = p.inputs['Base Color']; col = bc.links[0].from_socket if bc.is_linked else tuple(bc.default_value[:3]); nor = p.inputs['Normal'].links[0].from_socket if p.inputs['Normal'].is_linked else None
        if k == 'water':
            a = g.noise(g.map(geo.outputs['Position'], (1.0, 2.2, 1.0)), 2.2, 4, .6, .4); g.set(p.inputs['Roughness'], .06); g.set(p.inputs['Normal'], g.bump(a, .05, .55, nor)); p.inputs['Specular IOR Level'].default_value = .8; g.set(bc, g.hsv(col, .5, .82, .72)); continue
        tone, spk, stk, crev, edge, bmp, ro, sat = WEAR[k]; own = m.name.startswith('wp_'); tone, spk, stk = (v * (.3 if own else 1) for v in (tone, spk, stk)); o = g.map(geo.outputs['Position'] if k == 'land' else tc, 1.0, g.m_('MULTIPLY', isl, 19.0)); f0 = .8 if k == 'land' else 3.2; a = g.noise(o, f0, 5, .62); b = g.noise(o, f0 * 9, 4, .68); f = g.noise(o, 60.0 if k == 'land' else 130.0, 2, .7)
        c = g.hsv(col, g.rng(isl, 0, 1, .47, .53) if k == 'leaf' else .5, sat, g.m_('MULTIPLY', g.rng(a, .30, .72, 1 - tone, 1 + tone * .42), g.rng(isl, 0, 1, .80, 1.16) if k in ('leaf', 'stone', 'wood') else 1.0))
        dirt = g.hsv(col, .5, .75, .34); c = g.mix(g.m_('MULTIPLY', g.rng(b, .54, .74), spk), c, dirt); c = g.mix(g.m_('MULTIPLY', g.rng(f, .56, .78), spk * .8), c, dirt)
        if 'grass' in m.name: c = g.mix(g.rng(isl, .55, 1.0, 0, .75), g.hsv(c, .475, .80, .92), (.30, .235, .085))
        elif k == 'land': c = g.mix(g.m_('MULTIPLY', g.rng(g.noise(o, 2.7, 5, .7), .52, .66), .45), c, (.20, .135, .07))
        if stk:      # long thin scratches along the longest way of the thing
            s = g.noise(g.map(o, (42.0, 42.0, 1.6)), 1.0, 3, .6); s2 = g.noise(g.map(o, (1.6, 42.0, 42.0)), 1.0, 3, .6); c = g.mix(g.m_('MULTIPLY', g.rng(g.m_('MINIMUM', s, s2), .44, .58), stk * .6), c, dirt)
        if crev:
            ao = g.n('AmbientOcclusion', samples=1); ao.inputs['Distance'].default_value = .16; g.set(ao.inputs['Normal'], geo.outputs['Normal']); c = g.mix(g.m_('MULTIPLY', g.rng(g.m_('ADD', ao.outputs['AO'], g.m_('MULTIPLY', b, .25)), .92, .42), crev * .8), c, g.mix(.5, dirt, (.045, .032, .022)))
        if edge:
            ai = g.n('AmbientOcclusion', samples=1, inside=True, only_local=True); ai.inputs['Distance'].default_value = .018; e = g.m_('MULTIPLY', g.rng(ai.outputs['AO'], .80, .45), g.rng(b, .40, .62)); c = g.mix(g.m_('MULTIPLY', e, edge), c, g.hsv(col, .5, .72, 1.75) if k != 'wood' else g.mix(.55, g.hsv(col, .5, .8, 1.6), (.42, .28, .16)))
        g.set(bc, c); g.set(p.inputs['Roughness'], g.rng(b, .28, .74, *ro)); g.set(p.inputs['Normal'], g.bump(g.m_('ADD', b, g.m_('MULTIPLY', f, .3)), bmp, .8, nor))
        if k == 'metal': p.inputs['Metallic'].default_value = max(.65, p.inputs['Metallic'].default_value)
        if k == 'cloth': p.inputs['Sheen Weight'].default_value = .35; p.inputs['Specular IOR Level'].default_value = .15
        if k == 'leaf': p.inputs['Transmission Weight'].default_value = 0; p.inputs['Subsurface Weight'].default_value = 0
    return n

def islands(me):
    """loose pieces of a mesh: list of vertex index arrays"""
    n = len(me.vertices); e = np.empty(len(me.edges) * 2, 'i'); me.edges.foreach_get('vertices', e); e = e.reshape(-1, 2); l = np.arange(n)
    while True:
        q = l.copy(); m = np.minimum(l[e[:, 0]], l[e[:, 1]]); np.minimum.at(l, e[:, 0], m); np.minimum.at(l, e[:, 1], m); l = l[l]
        if (q == l).all(): break
    o = np.argsort(l, kind='stable'); return np.split(o, np.flatnonzero(np.diff(l[o])) + 1)

def squared(o, mat, ch):
    """pillow-shaped blocks, slabs and boards become cut stone and sawn wood: flat faces, narrow worn edges, corners not quite true. Pieces that are no box (arch stones) stay as they are"""
    me = o.data
    if me.get('sz_done'): return
    co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); B = Boxes(); ang = np.radians(np.arange(0, 90, 3)); ca, sa = np.cos(ang), np.sin(ang); keep = []
    for ix in islands(me):
        v = co[ix]
        if len(ix) < 8: keep.append(ix); continue
        x = v[:, :1] * ca + v[:, 1:2] * sa; y = -v[:, :1] * sa + v[:, 1:2] * ca; A = np.ptp(x, 0) * np.ptp(y, 0); i = 0 if A[0] < A.min() * 1.02 + 1e-9 else int(A.argmin()); a = ang[i]; q = np.stack([x[:, i], y[:, i], v[:, 2]], 1); lo, hi = q.min(0), q.max(0); sz = np.maximum(hi - lo, 1e-4); cor = np.array([[(lo, hi)[a_][0], (lo, hi)[b_][1], (lo, hi)[c_][2]] for a_ in (0, 1) for b_ in (0, 1) for c_ in (0, 1)])
        if (np.abs((q[None] - cor[:, None]) / sz).max(2).min(1) > .30).any(): keep.append(ix); continue
        big = min(sz); B.add(tuple(sz * (1 - .012)), Matrix.Rotation(a, 4, 'Z') @ Matrix.Translation(tuple((lo + hi) / 2)), 0, min(ch, big * .2), min(.0035, big * .02))
    if len(keep) > .4 * (len(B.V) + len(keep)) or not B.V: return
    nm = B.mesh('sz_sq_' + me.name, [mat])
    if keep:      # carry the odd pieces over
        k = np.zeros(len(co), bool); k[np.concatenate(keep)] = True; new = np.cumsum(k) - 1; V = co[k].tolist(); F = [tuple(int(new[i]) for i in p.vertices) for p in me.polygons if k[p.vertices[0]]]; n0 = len(nm.vertices); A = [tuple(v.co) for v in nm.vertices]; Q = [tuple(p.vertices) for p in nm.polygons]
        nm.clear_geometry(); nm.from_pydata(A + V, [], Q + [tuple(i + n0 for i in f) for f in F]); nm.update()
    nm['sz_done'] = 1; o.data = nm

def base(m):
    """the plain colour of one of our painted materials"""
    p = next((x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED'), None); mx = next((x for x in m.node_tree.nodes if x.type == 'MIX' and x.data_type == 'RGBA'), None)
    s = mx.inputs[6] if mx and not mx.inputs[6].is_linked and p.inputs[0].is_linked else p.inputs[0]; return tuple(s.default_value[:3])

@once
def leafmat(rgb):
    g = G('sz_leafcard'); v = g.rng(g.isl, 0, 1, .45, 1.45); h = g.rng(g.m_('FRACT', g.m_('MULTIPLY', g.isl, 13.7)), 0, 1, .455, .525); c = g.hsv(rgb, h, .82, v); t = g.n('BsdfTranslucent'); g.set(t.inputs[0], g.hsv(c, .47, 1.1, 1.6)); mx = g.n('MixShader'); mx.inputs[0].default_value = .35; g.end(c, .48, spec=.4); g.t.links.new(g.p.outputs[0], mx.inputs[1]); g.t.links.new(t.outputs[0], mx.inputs[2]); g.t.links.new(mx.outputs[0], g.out.inputs[0]); return g.m

@once
def core():
    """the dark inside of a crown, seen only between the leaves"""
    g = G('sz_core'); return g.end((.012, .022, .006), .95, spec=.1)

def leafy(o, size, dens):
    """balls of green become foliage: thousands of single folded leaves on and just above the old surface, the old shape stays inside as the dark heart"""
    me = o.data
    if me.get('sz_done'): return
    me.calc_loop_triangles(); nt = len(me.loop_triangles)
    if not nt: return
    co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); t = np.empty(nt * 3, 'i'); me.loop_triangles.foreach_get('vertices', t); T = co[t.reshape(-1, 3)]; cr = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); ar = np.linalg.norm(cr, axis=1) / 2; R = np.random.default_rng(len(co)); n = int(min(90000, max(300, ar.sum() / size ** 2 * dens)))
    i = R.choice(nt, n, p=ar / ar.sum()); u = R.random((n, 2)); u = np.where(u.sum(1, keepdims=True) > 1, 1 - u, u); P = T[i, 0] + (T[i, 1] - T[i, 0]) * u[:, :1] + (T[i, 2] - T[i, 0]) * u[:, 1:]; nr = cr[i] / np.maximum(ar[i, None] * 2, 1e-9); P = P + nr * R.uniform(-.2, 1.3, (n, 1)) * size
    d = nr * .5 + R.normal(0, .6, (n, 3)) + (0, 0, -.15); d /= np.linalg.norm(d, axis=1)[:, None]; s = np.cross(d, nr + R.normal(0, .5, (n, 3))); s /= np.maximum(np.linalg.norm(s, axis=1)[:, None], 1e-6); up = np.cross(s, d); L_ = size * R.uniform(.6, 1.35, (n, 1)); w = L_ * .30
    V = np.stack([P, P + d * L_ * .45 + s * w + up * w * .45, P + d * L_, P + d * L_ * .45 - s * w + up * w * .45, P + d * L_ * .5], 1).reshape(-1, 3); k = np.arange(n)[:, None] * 5; F = np.concatenate([k + (0, 1, 4), k + (1, 2, 4), k + (2, 3, 4), k + (3, 0, 4)]).reshape(-1, 3)
    q = bpy.data.meshes.new('sz_leaves'); q.vertices.add(len(V)); q.vertices.foreach_set('co', V.astype('f').ravel()); q.loops.add(F.size); q.loops.foreach_set('vertex_index', F.astype('i').ravel()); q.polygons.add(len(F)); q.polygons.foreach_set('loop_start', np.arange(0, F.size, 3, dtype='i')); q.update(calc_edges=True); m = next(m for m in me.materials if m); b = base(m); q.materials.append(leafmat(b if b[1] > max(b[0], b[2]) * 1.15 else (.085, .165, .032))); me['sz_done'] = 1; me['sz_leaves'] = q.name
    for i in range(len(me.materials)): me.materials[i] = core()

def ground_spots(sc):
    """where the lens stands and looks, over the whole scene: (x, y, forward x, forward y)"""
    f = sc.frame_current; out = []
    for q in np.linspace(sc.frame_start, sc.frame_end, 5): sc.frame_set(int(q)); M = sc.camera.matrix_world; d = M.to_quaternion() @ Vector((0, 0, -1)); d.z = 0; d.normalize(); out.append((M.translation.x, M.translation.y, d.x, d.y))
    sc.frame_set(f); return out

def lead(sc):
    """who the scene is about: nearest whole person near the middle of the picture. Focus follows this person"""
    from bpy_extras.object_utils import world_to_camera_view as wc
    best = None
    for o in sc.objects:
        if o.name.split('.')[0].endswith('_root') and not o.hide_render:
            p = o.matrix_world.translation + Vector((0, 0, .9)); v = wc(sc, sc.camera, p)
            if v.z > .4 and -.05 < v.x < 1.05 and -.4 < v.y < 1.2:
                q = v.z * (1 + 1.3 * abs(v.x - .5))
                if not best or q < best[0]: best = (q, o, v.z)
    return best

def moving(l, path): return bool(l.animation_data and l.animation_data.action and any(c.data_path == path for c in l.animation_data.action.fcurves))

def scale(l, path, q):
    """times q, also when the value moves during the scene (sunset, eclipse, flickering candle)"""
    setattr(l, path, getattr(l, path) * q)
    if moving(l, path):
        for c in l.animation_data.action.fcurves:
            if c.data_path == path:
                for k in c.keyframe_points: k.co.y *= q; k.handle_left.y *= q; k.handle_right.y *= q

def looks(sc, xs, ys):
    """what the lens meets on a grid of picture points (-1..1 from the middle, 1 = edge): [(distance, material)]"""
    dg = bpy.context.evaluated_depsgraph_get(); M = sc.camera.matrix_world; q = M.to_quaternion(); o = M.translation; c = sc.camera.data; tx = c.sensor_width / 2 / c.lens; ty = tx; w, h = sc.render.resolution_x, sc.render.resolution_y; tx, ty = (tx * w / h, ty) if h > w else (tx, ty * h / w); out = []
    for x in xs:
        for y in ys:
            d = q @ Vector((x * tx, y * ty, -1)); d.normalize(); p = o; ob = None
            for _ in range(6):      # through panes, veils and glows to the thing behind
                ok, at, n, i, ob, _m = sc.ray_cast(dg, p, d)
                if not ok: break
                me = ob.evaluated_get(dg).data; m = me.materials[me.polygons[i].material_index] if hasattr(me, 'polygons') and i < len(me.polygons) and len(me.materials) else None
                if m and (m.name.startswith(('af_glow', 'haze', 'fl_halo')) or 'glass' in m.name): p = at + d * .002; continue
                out.append(((at - o).length, m)); break
    return out

def middle(sc):
    """no person in the picture: the distance of the thing in the middle"""
    v = sorted(a for a, _ in looks(sc, (-.3, -.15, 0, .15, .3), (-.24, -.12, 0, .12, .24))); return v[len(v) // 4] if v else 60.0

def pale(sc):
    """how much less sun a light ground needs (sand, bare boards, snow): 1 = none"""
    v = [sum(a * b for a, b in zip(base(m), (.21, .72, .07))) for _, m in looks(sc, (-.8, -.4, 0, .4, .8), (-.9, -.7, -.5)) if m and m.use_nodes and not m.name.startswith(('RKC_', 'RK_ink')) and any(n.type == 'BSDF_PRINCIPLED' for n in m.node_tree.nodes) and kind(m.name) in ('land', 'wood', 'thing', 'stone')]
    return min(1.0, max(.5, .15 / sorted(v)[len(v) // 2])) if len(v) > 5 else 1.0

def hour_of(sc):
    """read the time of day and place from the scene's own lamps"""
    dg = bpy.context.evaluated_depsgraph_get(); c = sc.camera.matrix_world.translation; f = sc.camera.matrix_world.to_quaternion() @ Vector((0, 0, -1)); hits = sum(sc.ray_cast(dg, c + f * q, Vector((0, 0, 1)), distance=7)[0] for q in (.05, 1.2, 2.4)); suns = [o.data for o in sc.objects if o.type == 'LIGHT' and o.data.type == 'SUN' and not o.hide_render]
    if not suns: return 'jail' if any(o.type == 'LIGHT' and o.data.type == 'AREA' and o.data.color[2] > o.data.color[0] * 1.3 for o in sc.objects) else 'room'
    s = max(suns, key=lambda q: q.energy); r, g, b = s.color; e = max(n.inputs[1].default_value for n in sc.world.node_tree.nodes if n.type == 'BACKGROUND')
    if b > r: return 'roomnight' if hits >= 2 else 'night'
    if e < .5: return 'eclipse'
    return 'dusk' if g < .75 else 'day'

AIR['dusk'] = dict(AIR['day'], sun=(1.0, .50, .22), e=6.0, el=None, fill=(.36, .36, .74), fs=.72, haze=(.62, .47, .52), h0=5, h1=80, hmax=.72, fstop=2.4, sat=.95, glow=.12, lift=(1.0, .985, 1.02), gain=(1.03, 1.02, 1.02))
AIR['eclipse'] = dict(AIR['night'], sun=None, e=1.35, el=None, fs=1.25, haze=(.10, .13, .24), hmax=.6, fstop=2.0, glow=.20)
AIR['land'] = dict(AIR['day'], name='land', e=5.6, h0=8, h1=170, hmax=.66, pow=.95)
AIR['duskland'] = dict(AIR['dusk'], name='duskland', h0=8, h1=130, hmax=.70, pow=.95)
AIR['room'] = dict(AIR['day'], sun=None, e=1.0, el=None, sky=0, key=2.4, fill=(.30, .38, .76), fs=.80, haze=(.30, .27, .25), h0=3, h1=22, hmax=.20, fstop=1.8, sat=.96, glow=.14, thr=.9, gain=(1.03, 1.02, 1.0))
AIR['roomnight'] = dict(AIR['night'], sky=0, key=1.6, fs=.6, h0=6, hmax=.45, fstop=1.6)

AIR['jail'] = dict(AIR['room'], fill=(.20, .28, .66), fs=.62, haze=(.05, .07, .15), hmax=.30, thr=.95)      # a dark room with the moon at its window

SETTS = ('cob', 'cobn', 'cobst', 'farcob', 'farcobn', 'b_nsett', 'b_sett')

def apply(hour='auto'):
    sc = bpy.context.scene; sky_ready(sc); hour = hour_of(sc) if hour == 'auto' else hour; night = hour in ('night', 'roomnight', 'eclipse', 'jail'); A = AIR[hour]; wet = .95 if night else .55; cam = sc.camera.matrix_world.translation.copy(); spots = ground_spots(sc); print('HOUR', hour)
    area = []; tall = {}; under = []; other = []; box2 = lambda o: (lambda q: (min(v.x for v in q), min(v.y for v in q), max(v.x for v in q), max(v.y for v in q)))([o.matrix_world @ Vector(c) for c in o.bound_box])
    for o in list(sc.objects):
        b = o.name.split('.')[0]; mn = o.data.materials[0].name.split('.')[0] if o.type == 'MESH' and len(o.data.materials) and o.data.materials[0] else ''
        if b.startswith('rkH_'):
            k = b[4:]
            if k not in HOUSES or k not in WALL:
                x = np.array(o.bound_box); w_, d_, h_ = np.ptp(x, 0); m = {q.name.split('_')[1].split('(')[0]: q for q in o.data.materials if q and q.name.startswith(('rk_wall', 'rk_shut', 'rk_slate'))}; old = HOUSES.get(k[:2], (0, 0, 0)); HOUSES[k] = (w_ - .22, d_ - .36, old[2] or max(1, round((h_ - 1.9) / 1.05))); WALL[k] = WALL.get(k[:2]) or tuple(v * .68 for v in base(m['wall'])); SHUT[k] = SHUT.get(k[:2]) or tuple(v * .75 for v in base(m['shut'])); r = m['slate'].name.split('(')[-1].split(')')[0].split(','); ROOF[k] = ROOF.get(k[:2]) or tuple(float(v) * .78 for v in r)
            o.data = house(k, night); tall[o.name] = k
        elif mn in SETTS:
            if not o.hide_render: area.append(box2(o))
            o.hide_render = True
        elif b == 'Grid' and mn == 'rk_gap': under.append(o)
        elif mn == 'b_star': o.hide_render = True      # small bright balls turn into big discs under lens blur
        elif o.type != 'MESH' or not mn: continue
        elif b.endswith('_blocks') or b in ('tower', 'church', 'yardwall', 'quoins'): squared(o, stone(tuple(v * .72 for v in base(o.data.materials[0]))), .012)
        elif b.endswith('_slabs'):
            if not o.hide_render: other.append(box2(o))
            squared(o, stone(tuple(v * .70 for v in base(o.data.materials[0]))), .010)
        elif b.endswith('_boards'): squared(o, o.data.materials[0], .003)
        elif 'clump' in mn and 'leaf' not in b: leafy(o, .046 if 'far' in mn else .030, 2.6)
    sun = pale(sc) if hour == 'day' and not area else 1.0
    if hour in ('day', 'dusk') and not any(a[0] < x + dx * 2.5 < a[2] and a[1] < y + dy * 2.5 < a[3] and min(a[2] - a[0], a[3] - a[1]) > 5 for a in area for x, y, dx, dy in spots): A = AIR[{'day': 'land', 'dusk': 'duskland'}[hour]]      # open country: clear near air, haze only far off
    for o in under:      # the dark bed under the old setts; a bed under flagstones stays
        a = box2(o); o.hide_render = any(min(a[2], q[2]) - max(a[0], q[0]) > .8 * (a[2] - a[0]) and min(a[3], q[3]) - max(a[1], q[1]) > .8 * (a[3] - a[1]) for q in area)
    if area:
        paving(spots, area, other, wet, (.245, .225, .205) if night else (.34, .29, .235))
    for o in list(sc.objects):
        if o.type == 'MESH' and o.data.get('sz_leaves') and not o.hide_render:
            q = link(bpy.data.objects.new('sz_leaves', bpy.data.meshes[o.data['sz_leaves']])); q.parent = o; q.matrix_parent_inverse.identity()
    swap = {'kerbst': stone((.36, .33, .28)), 'pumpst': stone((.38, .35, .29)), 'ck_stone': stone((.42, .37, .29)), 'vk_barrel': wood((.27, .135, .055), 0), 'tubw': wood((.25, .12, .05), 0), 'vk_iron': metal((.035, .036, .040), .35), 'rk_iron': metal((.035, .036, .040), .35), 'ck_slate': tile((.10, .11, .135))}
    for o in sc.objects:
        if o.type in ('MESH', 'CURVE'):
            for s in o.material_slots:
                if s.material and s.material.name.split('.')[0] in swap: s.material = swap[s.material.name.split('.')[0]]
    for o in sc.objects:
        if o.type == 'LIGHT':
            l = o.data
            if l.type == 'SUN':
                if A['sun'] and not moving(l, 'color'): l.color = A['sun']
                scale(l, 'energy', A['e'] / l.energy if A['sun'] and not moving(l, 'energy') else {'night': 2.4, 'roomnight': 2.4, 'eclipse': 1.35}.get(hour, 2.0))
                l.angle = .03; scale(l, 'energy', float(OPT.get('sun', sun)))
                if A['el']: o.rotation_euler[0] = math.radians(90 - A['el']) if o.rotation_euler[0] >= 0 else -math.radians(90 - A['el'])
            elif l.type == 'AREA': scale(l, 'energy', A.get('key', 1.45) if o.name.startswith('key') else 1.0)
            elif l.energy > 2: scale(l, 'energy', 1.45); r, g, b = l.color; l.color = (r, g * .90, b * .78)
    for n, k in tall.items():      # wall lanterns down the street, lamps burn by day too, as his do
        o = sc.objects[n]; w, d, fl = HOUSES[k]; far = (o.matrix_world.translation.to_2d() - cam.to_2d()).length
        if far < 24 and hour in ('day', 'dusk', 'night') and area and 'land' not in A.get('name', ''):
            for sd in (0, 1, 3) if far > 6 else (0,):
                T = Matrix.Rotation((0, math.pi / 2, 0, -math.pi / 2)[sd], 4, 'Z') @ Matrix.Translation((.0 if sd else -.02, -(d if sd in (0, 2) else w) / 2, 1.30)); M = o.matrix_world @ T; nn = M.to_3x3() @ Vector((0, -1, 0))
                if nn.dot(cam - M.translation) > 0: lantern(M, 30 if night else 0)
    if hour == 'room' and tall:      # by day the town outside the window stands in bright air, in the colour of the sky at the horizon
        im = next((n.image for n in sc.world.node_tree.nodes if n.type == 'TEX_ENVIRONMENT' and n.image), None); q = np.array(AIR['day']['haze'])
    if hour == 'room' and tall and im:
        px = np.empty(im.size[0] * im.size[1] * 4, 'f'); im.pixels.foreach_get(px); px = px.reshape(im.size[1], -1, 4); q = px[int(im.size[1] * .52):int(im.size[1] * .60), ::16, :3].reshape(-1, 3).mean(0); q = q if im.is_float or im.colorspace_settings.name == 'Non-Color' else ((q + .055) / 1.055) ** 2.4
    if hour == 'room' and tall: A = dict(A, haze=tuple(float(v) * .85 for v in q), h0=5, h1=18, hmax=.42, pow=.8)
    print('WORN', weather()); world(sc, A); haze(A)
    who = lead(sc); f = float(OPT['focus']) if 'focus' in OPT else who[2] if who else middle(sc); print('LEAD', who[1].name if who else 'nobody, focus on the middle', round(f, 2), 'SUN x', round(sun, 2)); air(sc, A if who else dict(A, fstop=max(8, A['fstop'])), f)
    if not who and 'focus' not in OPT:      # the focus follows whatever is in the middle, softly
        f0 = sc.frame_current; d = sc.camera.data.dof
        for q in sorted(set(list(range(sc.frame_start, sc.frame_end, 12)) + [f0, sc.frame_end])): sc.frame_set(q); d.focus_distance = middle(sc); d.keyframe_insert('focus_distance', frame=q)
        sc.frame_set(f0)
    if who and 'focus' not in OPT:      # the focus walks with the lead
        e = link(bpy.data.objects.new('sz_focus', None)); e.parent = who[1]; e.location = (0, 0, .9); sc.camera.data.dof.focus_object = e
    c = sc.cycles; c.samples = int(OPT.get('samples', 16)); c.max_bounces = 6; c.diffuse_bounces = 3; c.glossy_bounces = 3; c.use_denoising = True; c.sample_clamp_indirect = 4

OPT = {}
if __name__ == '__main__':
    import time
    a = [x for x in sys.argv[1:] if '=' not in x]; OPT.update(x.split('=', 1) for x in sys.argv[1:] if '=' in x); bpy.ops.wm.open_mainfile(filepath=a[0]); sc = bpy.context.scene; sc.frame_set(int(a[1])); t = time.time(); apply(OPT.get('hour', 'auto')); print('BUILD', round(time.time() - t, 1)); sc.render.resolution_percentage = int(a[2]); sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = a[3]
    if 'clip' in OPT:      # clip=FIRST-LAST: a run of frames into the folder OUT
        import os; f0, f1 = map(int, OPT['clip'].split('-')); sc.render.use_persistent_data = True; os.makedirs(a[3], exist_ok=True)
        for f in range(f0, f1 + 1):
            p = f'{a[3]}/f{f:05d}.png'
            if not os.path.exists(p): sc.frame_set(f); sc.render.filepath = p; bpy.ops.render.render(write_still=True)
        sys.exit()
    if 'save' in OPT: bpy.ops.wm.save_as_mainfile(filepath=OPT['save'])
    t = time.time(); bpy.ops.render.render(write_still=True); print('RENDER', round(time.time() - t, 1))
