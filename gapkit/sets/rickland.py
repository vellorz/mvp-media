"""rickland.py - the far distance, sky and shadows that Rick has in 46 of 60 scenes and we had in 7 of 24 (Q, Dec 23).

    import rickland as rl
    rl.sky('noon')                      # painted two-tone clouds: noon, storm, sunset, dusk  (lens only; add your own fill light)
    rl.valley(y0=14, seed=3)            # patchwork fields with furrows and hedges, river, trees, rows of hills, mountains, haze
    rl.mud(60, 60)                      # wavy ground with puddles that mirror the sky
    rl.road(p0, p1, width=6)            # asphalt with lines, patches, gravel shoulder; lies on z = .02
    rl.shadow(kind, at, sun_dir)        # shadow of a thing outside the picture: 'tree', 'blinds', 'beams'
Everything is made from code with a seed: use a new seed and new colours in every video. bpy only, no files."""
import bpy, bmesh, math, random
from mathutils import Vector, noise

SKIES = {  # zenith, horizon, cloud lit, cloud shade, cover (0-1), size
    'noon': ((.035, .16, .62), (.50, .70, .93), (.90, .91, .94), (.36, .42, .58), .42, .8),
    'storm': ((.10, .22, .52), (.62, .70, .82), (.60, .64, .76), (.10, .11, .20), .62, 1.0),
    'sunset': ((.16, .20, .50), (1.0, .72, .42), (.98, .80, .54), (.30, .23, .34), .50, .9),
    'dusk': ((.012, .022, .09), (.10, .14, .30), (.22, .26, .42), (.05, .06, .15), .50, 1.2)}


class T:
    """short names for shader nodes"""
    def __init__(s, tree): s.t = tree; s.N, s.L = tree.nodes, tree.links
    def put(s, sock, v):
        if isinstance(v, bpy.types.NodeSocket): s.L.new(v, sock)
        elif v is not None: sock.default_value = (*v, 1) if hasattr(sock.default_value, '__len__') and len(sock.default_value) == 4 and len(v) == 3 else v
    def m(s, op, a, b=None, c=None, clamp=False):
        n = s.N.new('ShaderNodeMath'); n.operation = op; n.use_clamp = clamp
        for i, v in enumerate((a, b, c)): s.put(n.inputs[i], v) if v is not None else None
        return n.outputs[0]
    def mix(s, f, a, b, mode='MIX'):
        n = s.N.new('ShaderNodeMix'); n.data_type = 'RGBA'; n.blend_type = mode; s.put(n.inputs[0], f); s.put(n.inputs[6], a); s.put(n.inputs[7], b); return n.outputs[2]
    def step(s, x, a, b): n = s.N.new('ShaderNodeMapRange'); n.interpolation_type = 'SMOOTHSTEP'; s.put(n.inputs[0], x); n.inputs[1].default_value = a; n.inputs[2].default_value = b; return n.outputs[0]
    def noise(s, v, scale, detail=2, rough=.5, dist=0): n = s.N.new('ShaderNodeTexNoise'); s.put(n.inputs['Vector'], v); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = detail; n.inputs['Roughness'].default_value = rough; n.inputs['Distortion'].default_value = dist; return n.outputs[0]
    def xyz(s, v): n = s.N.new('ShaderNodeSeparateXYZ'); s.put(n.inputs[0], v); return n.outputs
    def vec(s, x, y, z=0): n = s.N.new('ShaderNodeCombineXYZ'); [s.put(n.inputs[i], q) for i, q in enumerate((x, y, z))]; return n.outputs[0]


def _mat(name, rough=.85):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = T(m.node_tree); p = t.N['Principled BSDF']; p.inputs['Roughness'].default_value = rough; p.inputs['Specular IOR Level'].default_value = .25; return m, t, p


def _haze(t, p, col, near, far, most=.80):
    """far things fade into the air colour, like all of Rick's distances"""
    out = next(n for n in t.N if n.type == 'OUTPUT_MATERIAL'); c = t.N.new('ShaderNodeCameraData'); f = t.m('MULTIPLY', t.m('POWER', t.step(c.outputs['View Distance'], near, far), .8), most)
    e = t.N.new('ShaderNodeEmission'); e.inputs[0].default_value = (*col, 1); mx = t.N.new('ShaderNodeMixShader'); t.put(mx.inputs[0], f); t.L.new(p.outputs[0], mx.inputs[1]); t.L.new(e.outputs[0], mx.inputs[2]); t.L.new(mx.outputs[0], out.inputs[0])


def _obj(name, verts, faces, mat, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.materials.append(mat); me.polygons.foreach_set('use_smooth', [smooth] * len(me.polygons)); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o


def sky(kind='noon', seed=0, turn=0, strength=1.0, fill=None, fill_strength=.6):
    """clouds painted on a ceiling high above, so they get flatter and closer together towards the horizon; two tones with a crisp edge"""
    zen, hor, lit, shade, cover, size = SKIES[kind] if isinstance(kind, str) else kind
    w = bpy.data.worlds.new('rl_sky'); bpy.context.scene.world = w; w.use_nodes = True; t = T(w.node_tree); bg = next(n for n in t.N if n.type == 'BACKGROUND'); out = next(n for n in t.N if n.type == 'OUTPUT_WORLD')
    g = t.N.new('ShaderNodeTexCoord'); x, y, z = t.xyz(g.outputs['Generated']); up = t.m('MAXIMUM', z, .0); d = t.m('ADD', up, .11); ca, sa = math.cos(turn), math.sin(turn)
    u = t.m('DIVIDE', t.m('ADD', t.m('MULTIPLY', x, ca), t.m('MULTIPLY', y, sa)), d); v = t.m('DIVIDE', t.m('SUBTRACT', t.m('MULTIPLY', y, ca), t.m('MULTIPLY', x, sa)), d); P = t.vec(u, v, seed * 7.3)
    k = 1.05 / size; n1 = t.noise(P, k, 5, .52, .5); n2 = t.noise(t.vec(t.m('ADD', u, .16 * size), t.m('ADD', v, -.22 * size), seed * 7.3), k, 5, .52, .5); th = .62 - .26 * cover
    body = t.step(n1, th, th + .035); thick = t.step(n1, th + .015, th + .075); side = t.step(t.m('SUBTRACT', n1, n2), -.035, .045); dark = t.m('MULTIPLY', thick, t.m('SUBTRACT', 1.0, t.m('MULTIPLY', side, .80)))
    base = t.mix(t.m('POWER', up, .55), hor, zen); cl = t.mix(dark, lit, shade); low = t.step(z, .0, .10); col = t.mix(t.m('MULTIPLY', body, t.m('ADD', .25, t.m('MULTIPLY', low, .75))), base, cl)
    t.put(bg.inputs[0], col); bg.inputs[1].default_value = strength
    if fill:
        b = t.N.new('ShaderNodeBackground'); b.inputs[0].default_value = (*fill, 1); b.inputs[1].default_value = fill_strength; lp = t.N.new('ShaderNodeLightPath'); mx = t.N.new('ShaderNodeMixShader'); see = t.m('MAXIMUM', lp.outputs['Is Camera Ray'], lp.outputs['Is Glossy Ray'])
        t.put(mx.inputs[0], see); t.L.new(b.outputs[0], mx.inputs[1]); t.L.new(bg.outputs[0], mx.inputs[2]); t.L.new(mx.outputs[0], out.inputs[0])
    return w


FIELDS = [(.075, .22, .025), (.13, .30, .04), (.44, .32, .07), (.055, .16, .03), (.20, .10, .055), (.36, .30, .09), (.10, .26, .03)]


def fieldmat(cols=FIELDS, cell=34, haze=(.55, .68, .85), near=60, far=520, name='rl_fields', seed=0):
    """patches of different crops: colour per patch, furrows in another direction in each, dark hedge between them"""
    m, t, p = _mat(name); g = t.N.new('ShaderNodeNewGeometry'); x, y, z = t.xyz(g.outputs['Position']); wob = t.m('MULTIPLY', t.m('SUBTRACT', t.noise(t.vec(x, y, seed), .02, 2), .5), cell * .9)
    P = t.vec(t.m('DIVIDE', t.m('ADD', x, wob), cell * 1.35), t.m('DIVIDE', t.m('ADD', y, wob), cell), seed * 3.1); V = t.N.new('ShaderNodeTexVoronoi'); V.distance = 'CHEBYCHEV'; V.voronoi_dimensions = '3D'; V.inputs['Randomness'].default_value = .62; V.inputs['Scale'].default_value = 1; t.put(V.inputs['Vector'], P)
    V2 = t.N.new('ShaderNodeTexVoronoi'); V2.distance = 'CHEBYCHEV'; V2.feature = 'F2'; V2.inputs['Randomness'].default_value = .62; V2.inputs['Scale'].default_value = 1; t.put(V2.inputs['Vector'], P); edge = t.m('SUBTRACT', V2.outputs[0], V.outputs[0])
    r1, r2, _ = t.xyz(V.outputs['Color']); r = t.N.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'; t.put(r.inputs[0], r1); e = r.color_ramp.elements
    while len(e) < len(cols): e.new(.5)
    for i, c in enumerate(cols): e[i].position = i / len(cols); e[i].color = (*c, 1)
    a = t.m('MULTIPLY', r2, 3.14); s = t.m('ADD', t.m('MULTIPLY', x, t.m('COSINE', a)), t.m('MULTIPLY', y, t.m('SINE', a))); fur = t.m('MULTIPLY', t.m('ADD', t.m('SINE', t.m('MULTIPLY', s, 3.2)), 1), .5); cd = t.N.new('ShaderNodeCameraData'); fade = t.m('SUBTRACT', 1, t.step(cd.outputs['View Distance'], 60, 260)); big = t.noise(t.vec(x, y, 5), .035, 3)
    c = t.mix(t.m('MULTIPLY', t.m('MULTIPLY', fur, t.step(r1, .28, .30)), t.m('MULTIPLY', fade, .42)), r.outputs[0], (.02, .03, .01), 'MIX'); c = t.mix(t.m('MULTIPLY', t.step(big, .42, .62), .30), c, (.16, .34, .05)); c = t.mix(t.m('SUBTRACT', 1, t.step(edge, .03, .07)), c, (.030, .085, .016)); t.put(p.inputs['Base Color'], c); _haze(t, p, haze, near, far); return m


def hillmat(low=(.045, .15, .022), high=(.12, .30, .045), haze=(.50, .65, .85), near=120, far=700, name='rl_hill', rock=None):
    """green slopes: light on the ridges, dark woods in the folds; rock = colour of bare tops"""
    m, t, p = _mat(name); g = t.N.new('ShaderNodeNewGeometry'); x, y, z = t.xyz(g.outputs['Position']); nz = t.xyz(g.outputs['Normal'])[2]; n = t.noise(t.vec(x, y, 0), .018, 4, .6); c = t.mix(t.step(t.m('ADD', nz, t.m('MULTIPLY', n, .35)), .92, 1.14), low, high); w = t.noise(t.vec(x, y, 9), .05, 3, .6); c = t.mix(t.m('MULTIPLY', t.step(w, .55, .60), .8), c, tuple(q * .45 for q in low))
    if rock: c = t.mix(t.step(t.m('ADD', t.m('MULTIPLY', z, .012), t.m('MULTIPLY', n, .5)), .75, .95), c, rock)
    t.put(p.inputs['Base Color'], c); _haze(t, p, haze, near, far); return m


def _tree(kind, mats, seed):
    """small far tree, 1 unit high: flat layered crown on a visible trunk, or a cone fir"""
    R = random.Random(seed); bm = bmesh.new(); L = []
    if kind == 'fir':
        for k in range(4): r = bmesh.ops.create_cone(bm, segments=9, radius1=.24 - .05 * k, radius2=.03, depth=.30, cap_ends=True); [setattr(v, 'co', v.co + Vector((0, 0, .30 + .18 * k))) for v in r['verts']]
    else:
        for k in range(6):
            r = bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1); a = R.uniform(0, 6.28); q = Vector((math.cos(a) * R.uniform(.05, .26), math.sin(a) * R.uniform(.05, .26), R.uniform(.62, .84))); s = R.uniform(.15, .25)
            for v in r['verts']: n = v.co.normalized(); v.co = q + Vector((n.x * s, n.y * s, n.z * s * .55)) * (1 + .16 * noise.noise(n * 3 + Vector((k, seed, 0))))
    for f in bm.faces: f.smooth = True
    r = bmesh.ops.create_cone(bm, segments=6, radius1=.030, radius2=.018, depth=.62, cap_ends=False); nv = set(r['verts'])
    for v in nv: v.co.z += .31
    for f in bm.faces:
        if all(v in nv for v in f.verts): f.material_index = 1
    me = bpy.data.meshes.new('rl_tree_' + kind); bm.to_mesh(me); bm.free(); [me.materials.append(x) for x in mats]; return me


def ridge(y, h, width=900, depth=160, mat=None, seed=0, z=0, n=(170, 30), rough=1.0, peak=0, name='rl_ridge'):
    """a row of hills across the picture; peak > 0 makes mountain tops"""
    V, F = [], []; nx, ny = n
    for j in range(ny + 1):
        for i in range(nx + 1):
            X, Y = width * (i / nx - .5), depth * j / ny; e = math.sin(math.pi * min(1, j / ny * 1.0)) ** .8; q = Vector((X * .0075, Y * .011, seed * 5.7)); a = .55 + .75 * noise.noise(q) + .30 * noise.noise(q * 2.3) + rough * (.16 * (1 - abs(noise.noise(q * 4.6)) * 2) + .07 * noise.noise(q * 10))
            if peak: a += peak * max(0, noise.noise(Vector((X * .012, seed * 3.3, 1)))) ** 1.2 * (1 - abs(2 * j / ny - 1)) * 2
            V.append((X, y + Y, z + max(-1, h * e * a)))
    for j in range(ny):
        for i in range(nx): k = j * (nx + 1) + i; F.append((k, k + 1, k + nx + 2, k + nx + 1))
    return _obj(name, V, F, mat or hillmat())


def valley(y0=14, seed=0, z=-2.0, haze=(.55, .68, .86), fields=FIELDS, hills=((230, 34), (330, 62)), mountains=(470, 90), river=95, trees=170, width=900):
    """everything between the set and the sky, seen looking along +y. Returns the parts by name"""
    R = random.Random(seed); out = {}; fm = fieldmat(fields, haze=haze, seed=seed); g = lambda X, Y: z + 2.2 * noise.noise(Vector((X * .012, Y * .014, seed))) * min(1, max(0, Y - y0) / 40)
    nx, ny = 150, 70; V = [(width * (i / nx - .5), y0 + (260) * (j / ny) ** 1.5, 0) for j in range(ny + 1) for i in range(nx + 1)]; V = [(a, b, g(a, b)) for a, b, _ in V]; F = [(k, k + 1, k + nx + 2, k + nx + 1) for j in range(ny) for i in range(nx) for k in (j * (nx + 1) + i,)]; out['fields'] = _obj('rl_fields', V, F, fm)
    if river:
        rm, t, p = _mat('rl_river', .12); p.inputs['Base Color'].default_value = (.10, .25, .45, 1); p.inputs['Specular IOR Level'].default_value = .8; Y = lambda X: river + 16 * math.sin(X * .011 + seed) + 6 * math.sin(X * .031 + 2 * seed); bank, _, bp = _mat('rl_bank'); bp.inputs['Base Color'].default_value = (.32, .25, .12, 1)
        for nm, hw, dz, mt in (('rl_bank', 6.4, .20, bank), ('rl_river', 5.0, .32, rm)):
            V = [(X, Y(X) + q * hw, max(g(X, Y(X) - 6), g(X, Y(X)), g(X, Y(X) + 6)) + dz) for X in range(-450, 451, 6) for q in (-1, 1)]; out[nm] = _obj(nm, V, [(k, k + 2, k + 3, k + 1) for k in range(0, len(V) - 2, 2)], mt)
    lf, t, p = _mat('rl_leaf'); tn = t.noise(t.N.new('ShaderNodeNewGeometry').outputs['Position'], .9, 2); t.put(p.inputs['Base Color'], t.mix(t.step(tn, .4, .6), (.020, .075, .012), (.055, .165, .022))); _haze(t, p, haze, 60, 520); tr, _, p2 = _mat('rl_trunk'); p2.inputs['Base Color'].default_value = (.10, .055, .03, 1); M = [_tree(k, (lf, tr), s) for k, s in (('round', 1), ('round', 2), ('round', 3), ('fir', 4))]
    def plant(X, Y, s): o = bpy.data.objects.new('rl_tree', R.choice(M[:3]) if R.random() < .85 else M[3]); bpy.context.scene.collection.objects.link(o); o.location = (X, Y, g(X, Y) - .1); o.scale = (s * R.uniform(.9, 1.3), s, s); o.rotation_euler.z = R.uniform(0, 6.28)
    for i in range(trees):
        if i % 3 == 0 and river: X = R.uniform(-150, 150); plant(X, Y(X) + R.choice((-1, 1)) * R.uniform(8, 13), R.uniform(4, 7))      # along the water
        elif i % 3 == 1: X = R.uniform(-170, 170); b = R.uniform(140, 230); [plant(X + R.uniform(-9, 9), b + R.uniform(-4, 4), R.uniform(4, 7)) for _ in range(3)]      # small woods
        else: plant(R.uniform(-90, 90), y0 + R.uniform(22, 80), R.uniform(3, 6))
    for i, (y, h) in enumerate(hills): out['hill%d' % i] = ridge(y, h, mat=hillmat(haze=haze, name='rl_hill%d' % i), seed=seed + i, z=z - 3)
    if mountains: out['mountains'] = ridge(mountains[0], mountains[1], mat=hillmat((.05, .10, .07), (.13, .20, .16), haze, 200, 760, 'rl_mount', rock=(.30, .32, .38)), seed=seed + 11, z=z - 3, peak=1.1, rough=1.4, name='rl_mountains', width=1300)
    return out


def mud(w=60, d=60, loc=(0, 0, 0), col=((.17, .075, .032), (.33, .165, .075)), wet=.44, seed=0, bump=.16, n=230, tracks=2, scraps=160):
    """trampled ground: soft waves; the low places hold water that mirrors the sky, with a dark wet rim;
    wheel tracks, stones and splinters lie on it. The mesh is finest along the front edge, so put the camera there (small y)"""
    m, t, p = _mat('rl_mud'); o3 = t.N.new('ShaderNodeTexCoord').outputs['Object']; x, y, z = t.xyz(o3); n1 = t.noise(o3, .9, 3); c = t.mix(t.step(n1, .35, .65), col[0], col[1]); pool = -bump * (1 - wet) * .8; rim = t.step(z, pool - .005, pool + .07); c = t.mix(rim, tuple(q * .35 for q in col[0]), c); t.put(p.inputs['Base Color'], c); t.put(p.inputs['Roughness'], t.m('ADD', .30, t.m('MULTIPLY', rim, .55)))
    b = t.N.new('ShaderNodeBump'); b.inputs[0].default_value = .75; b.inputs[1].default_value = .09; t.put(b.inputs['Height'], t.noise(o3, 3.2, 6, .62)); t.L.new(b.outputs[0], p.inputs['Normal']); R = random.Random(seed); TR = [(R.uniform(-3, 3), R.uniform(-.25, .25), R.uniform(0, 6)) for _ in range(tracks)]
    def H(X, Y):
        h = bump * (1.5 * noise.noise(Vector((X * .22, Y * .30, seed))) + .6 * noise.noise(Vector((X * .8, Y * .9, seed + 4))) + .28 * noise.noise(Vector((X * 2.6, Y * 2.6, seed + 8))))
        for x0, sl, ph in TR:
            for q in (-.72, .72):
                e = X - (x0 + sl * (Y + d / 2) + .5 * math.sin(Y * .16 + ph) + q); h += bump * (-.55 * math.exp(-(e / .10) ** 2) + .28 * math.exp(-((abs(e) - .20) / .07) ** 2)) * (.7 + .3 * math.sin(Y * 9))
        return h
    sx = lambda u: math.copysign(abs(u) ** 1.7, u); V = [(w / 2 * sx(2 * i / n - 1), d * ((j / n) ** 2.2 - .5), 0) for j in range(n + 1) for i in range(n + 1)]; V = [(a, b_, H(a, b_)) for a, b_, _ in V]; g = _obj('rl_mud', V, [(k, k + 1, k + n + 2, k + n + 1) for j in range(n) for i in range(n) for k in (j * (n + 1) + i,)], m); g.location = loc
    sm, st, sp = _mat('rl_stone', .8); sp.inputs['Base Color'].default_value = (*(min(1, q * 1.5 + .05) for q in col[1]), 1); wd, _, wp = _mat('rl_splinter', .8); wp.inputs['Base Color'].default_value = (.42, .27, .12, 1); V, F, MI = [], [], []
    for i in range(scraps):
        X, Y = R.gauss(0, 4.5), -d / 2 + abs(R.gauss(0, 9)) + .8; Z = H(X, Y); a = R.uniform(0, 6.28); long = i % 3 == 0; l, b_, c_ = (R.uniform(.06, .22), .018, .012) if long else (R.uniform(.02, .07),) * 3; k = len(V)
        for u in (-1, 1):
            for v in (-1, 1):
                for h_ in (-.5, 1): V.append((X + (u * l * math.cos(a) - v * b_ * math.sin(a)) * R.uniform(.7, 1), Y + (u * l * math.sin(a) + v * b_ * math.cos(a)) * R.uniform(.7, 1), Z + c_ * h_ * (R.uniform(.6, 1))))
        F += [(k, k + 1, k + 3, k + 2), (k + 4, k + 6, k + 7, k + 5), (k, k + 4, k + 5, k + 1), (k + 2, k + 3, k + 7, k + 6), (k + 1, k + 5, k + 7, k + 3), (k, k + 2, k + 6, k + 4)]; MI += [int(long)] * 6
    o = _obj('rl_scraps', V, F, sm, False); o.data.materials.append(wd); o.data.polygons.foreach_set('material_index', MI); o.location = loc
    wm, t, p = _mat('rl_puddle', .03); p.inputs['Base Color'].default_value = (.06, .05, .05, 1); p.inputs['Metallic'].default_value = .85; p.inputs['Base Color'].default_value = (.80, .80, .84, 1); q = _obj('rl_water', [(-w / 2, -d / 2, pool), (w / 2, -d / 2, pool), (w / 2, d / 2, pool), (-w / 2, d / 2, pool)], [(0, 1, 2, 3)], wm); q.location = loc; return g


def road(p0, p1, width=6.0, z=.02, line=(.80, .55, .05), edge=(.80, .80, .78), seed=0):
    """asphalt with a double middle line, white edge lines, darker repair patches, a crack, gravel on both sides"""
    p0, p1 = Vector((*p0[:2], 0)), Vector((*p1[:2], 0)); d = (p1 - p0).normalized(); s = Vector((-d.y, d.x, 0)); L = (p1 - p0).length; R = random.Random(seed)
    am, t, p = _mat('rl_asphalt', .8); o3 = t.N.new('ShaderNodeNewGeometry').outputs['Position']; t.put(p.inputs['Base Color'], t.mix(t.step(t.noise(o3, .35, 3), .4, .62), (.060, .058, .064), (.105, .100, .105))); b = t.N.new('ShaderNodeBump'); b.inputs[0].default_value = .30; b.inputs[1].default_value = .02; t.put(b.inputs['Height'], t.noise(o3, 34, 2)); t.L.new(b.outputs[0], p.inputs['Normal'])
    gm, t, p = _mat('rl_gravel', .9); o3 = t.N.new('ShaderNodeNewGeometry').outputs['Position']; V = t.N.new('ShaderNodeTexVoronoi'); V.inputs['Scale'].default_value = 16; t.put(V.inputs['Vector'], o3); t.put(p.inputs['Base Color'], t.mix(t.step(V.outputs[0], .25, .6), (.36, .30, .23), (.13, .10, .08))); b = t.N.new('ShaderNodeBump'); b.inputs[0].default_value = .5; b.inputs[1].default_value = .03; b.invert = True; t.put(b.inputs['Height'], V.outputs[0]); t.L.new(b.outputs[0], p.inputs['Normal'])
    def paint(n, c, r=.6): q, _, pp = _mat(n, r); pp.inputs['Base Color'].default_value = (*c, 1); return q
    def strip(a, b, x0, x1, dz, mt, nm): return _obj(nm, [tuple(p0 + d * a + s * x0 + Vector((0, 0, z + dz))), tuple(p0 + d * b + s * x0 + Vector((0, 0, z + dz))), tuple(p0 + d * b + s * x1 + Vector((0, 0, z + dz))), tuple(p0 + d * a + s * x1 + Vector((0, 0, z + dz)))], [(0, 1, 2, 3)], mt)
    h = width / 2; strip(0, L, -h - 1.3, h + 1.3, -.012, gm, 'rl_gravel'); strip(0, L, -h, h, 0, am, 'rl_asphalt'); yl, wl, pm = paint('rl_yellow', line), paint('rl_white', edge), paint('rl_patch', (.035, .034, .038), .7)
    for x in (-.16, .08): strip(0, L, x, x + .09, .005, yl, 'rl_line')
    for x in (-h + .22, h - .32): strip(0, L, x, x + .10, .005, wl, 'rl_line')
    for i in range(int(L / 9)): a, x = R.uniform(0, L - 3), R.uniform(-h + .5, h - 1.8); strip(a, a + R.uniform(1.2, 3), x, x + R.uniform(.7, 1.2), .003, pm, 'rl_patch')
    for i in range(int(L / 7)):
        a, x = R.uniform(0, L - 2), -h + .3; pts = [(a, x)]
        while x < h - .4 and len(pts) < 14: x += R.uniform(.2, .6); a += R.uniform(-.25, .25); pts.append((a, x))
        V = [tuple(p0 + d * (q + e) + s * r + Vector((0, 0, z + .004))) for q, r in pts for e in (-.012, .012)]; _obj('rl_crack', V, [(k, k + 1, k + 3, k + 2) for k in range(0, len(V) - 2, 2)], pm)


def shadow(kind, at, sun, size=6.0, away=14.0, seed=0):
    """a thing outside the picture throws its shadow on the spot `at`. sun = direction TOWARDS the sun. The thing itself is never seen."""
    R = random.Random(seed); S = Vector(sun).normalized(); c = Vector(at) + S * away; q = S.to_track_quat('Z', 'Y'); V, F = [], []
    def quad(x, y, w, h, a=0):
        k = len(V); ca, sa = math.cos(a), math.sin(a)
        for u, v in ((-w, -h), (w, -h), (w, h), (-w, h)): V.append(tuple(c + q @ Vector((x + (u * ca - v * sa) / 2, y + (u * sa + v * ca) / 2, 0))))
        F.append((k, k + 1, k + 2, k + 3))
    if kind == 'blinds': [quad(0, size * (i / 15 - .5), size, size / 32) for i in range(16)]
    elif kind == 'beams': [quad(size * (i / 4 - .5), 0, size / 14, size * 1.6, .12) for i in range(5)]
    else:
        for k in range(7):
            a, r = R.uniform(0, 6.28), R.uniform(.1, .42) * size
            for i in range(110): quad(math.cos(a) * r + R.gauss(0, size * .11), math.sin(a) * r + R.gauss(0, size * .11), size * R.uniform(.03, .06), size * R.uniform(.02, .035), R.uniform(0, 3))
        quad(0, -size * .6, size * .07, size * 1.2, .06); quad(size * .2, -size * .1, size * .03, size * .6, -.8); quad(-size * .2, -size * .05, size * .03, size * .6, .8)
    m, _, _ = _mat('rl_gobo'); o = _obj('rl_shadow_' + kind, V, F, m, False)
    for a in ('visible_camera', 'visible_glossy', 'visible_diffuse', 'visible_transmission'): setattr(o, a, False)
    return o
