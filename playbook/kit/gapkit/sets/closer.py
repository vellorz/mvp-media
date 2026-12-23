"""closer.py - the far end of a street, so the set never stops in the picture. (Q, Dec 23; owner on Lisbon 0:42: "you can see where the terrain ends")
Rick, 26 wide pictures in 12 videos: none ends by accident. The ground runs on behind the last big thing for 9 to 25 % of the picture's height and then meets houses, a hill, a bend, haze.

    import closer
    closer.street_end((x, y, 0), rot=90, width=7, kind='bend', seed=4, houses=[(226,170,96), (188,82,60)])   # stands at the place where the street stops
    closer.house(6, 9, loc=(..), rot=0, base=(214,150,120), seed=8)                                            # one painted house front, 3 floors
    closer.veil((x, y, 0), rot=90, width=40, height=14, colour=(.95, .72, .55), strength=.35)                   # haze before the far houses, in the colour of the sky at the horizon
kind: 'bend'    the street turns away: a house front stands across, turned, its neighbours go on round the corner
      'square'  a small square: a row of fronts across, a church tower behind, a well or tree on it (your own prop)
      'steps'   the street climbs: a flight of steps between two walls, a house on top
      'gate'    an arch over the street with more street and a hill behind it
rot: the direction in which you look down the street, in degrees (0 = along +y, 90 = along -x). Light things (lamps, washing, people) come on top; the closer itself is background."""
import bpy, bmesh, math, os, sys, random
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'surface')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wallpaint as wp

FAR = 110                                                                # pixels per metre: nobody comes close to a closer
HOUSES = [(226, 170, 96), (188, 88, 64), (214, 192, 152), (150, 170, 152), (222, 150, 112), (172, 158, 178)]


def _plain(name, c, rough=.8, glow=0):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']; l = [(x / 255) ** 2.2 for x in c]; p.inputs['Base Color'].default_value = (*l, 1); p.inputs['Roughness'].default_value = rough
    if glow: p.inputs['Emission Color'].default_value = (*l, 1); p.inputs['Emission Strength'].default_value = glow
    return m


def _empty(name, loc=(0, 0, 0), rot=0, par=None):
    e = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(e); e.location = loc; e.rotation_euler[2] = math.radians(rot); e.parent = par; return e


def _join(E):
    "all meshes under E become one object, so a street has tens of objects and not thousands"
    bpy.context.view_layer.update(); L = [o for o in E.children_recursive if o.type == 'MESH']; em = [o for o in E.children_recursive if o.type == 'EMPTY']
    if len(L) < 2: return
    with bpy.context.temp_override(active_object=L[0], object=L[0], selected_objects=L, selected_editable_objects=L): bpy.ops.object.join()
    o = L[0]; M = o.matrix_world.copy(); o.parent = E; o.matrix_parent_inverse.identity(); o.matrix_basis = E.matrix_world.inverted() @ M; o.name = E.name + '_mesh'
    for e in em: bpy.data.objects.remove(e)


def _roof(w, z, d, hgt, par, seed, base):
    "rows of tiles, each row a step of its own"
    V, F = [], []; n = max(4, int(math.hypot(d, hgt) / .28)); R = random.Random(seed); m = int((w + .3) / .22)
    for i in range(n):
        y0, y1, z0, z1 = -.32 + d * i / n, -.32 + d * (i + 1.25) / n, z + hgt * i / n, z + hgt * (i + 1.25) / n
        for j in range(m):
            x0 = -w / 2 - .15 + (w + .3) * j / m + (.11 if i % 2 else 0); x1 = x0 + (w + .3) / m * .94; k = len(V); t = .05 + R.uniform(0, .018); V += [(x0, y0, z0 + t), (x1, y0, z0 + t), (x1, y1, z1), (x0, y1, z1), (x0, y0, z0 - .01), (x1, y0, z0 - .01)]; F += [(k, k + 1, k + 2, k + 3), (k + 4, k + 5, k + 1, k)]
    me = bpy.data.meshes.new('cl_roof'); me.from_pydata(V, [], F); c = [_plain('cl_claytile_%d_%d' % (seed % 5, q), [min(255, x * f) for x in base], .9) for q, f in enumerate((.82, 1.0, 1.16))]; [me.materials.append(x) for x in c]
    for a in range(0, len(F), 2): q = R.choice((0, 1, 1, 2)); me.polygons[a].material_index = me.polygons[a + 1].material_index = q
    o = bpy.data.objects.new('cl_roof', me); bpy.context.scene.collection.objects.link(o); o.parent = par; return o


def house(w=6, h=9, loc=(0, 0, 0), rot=0, base=None, seed=0, wall='plaster', lit=.25, roof=(168, 84, 58), shutter=None, door=True, par=None, px=FAR):
    "a painted front with windows set in, shutters, sills, a door, cornice, tiled roof and chimney; front to -y before rot. px=300 when it stands near the camera. lit: share of windows with light behind them"
    R = random.Random(seed); base = base or HOUSES[seed % 6]; E = _empty('cl_house', loc, rot, par); fl = max(2, round(h / 3)); fh = h / fl; cols = max(1, int(w / 1.9)); cw = w / cols; ww, wh = min(1.0, cw * .5), fh * .52; holes = []; dc = R.randrange(cols) if door else -1
    for f in range(fl):
        for c in range(cols): x = -w / 2 + cw * (c + .5); holes.append((x, .08, 1.05, 2.1) if f == 0 and c == dc else (x, f * fh + fh * .30, ww, wh))
    W = wp.wall(wall, w, h, base=base, seed=seed, foot='plinth', holes=holes, px=px); W.parent = E; st = _plain('cl_stone', (206, 196, 178)); fr = _plain('cl_frame', (236, 230, 214)); gl = _plain('cl_glass', (54, 66, 88), .25); gw = _plain('cl_glow', (255, 206, 124), .5, 1.6); sc = shutter or R.choice([(46, 92, 74), (58, 84, 122), (120, 58, 46), (92, 72, 52)]); sm = _plain('cl_shut_%d_%d_%d' % tuple(sc), sc); dk = _plain('cl_slat_%d_%d_%d' % tuple(sc), [x * .55 for x in sc]); dm = _plain('cl_door', [x * .8 for x in sc])
    def B(nm, a, b, c, p, m, bev=.008): o = wp._box(nm, a, b, c, p, m, bev); o.parent = E; return o
    for x, z, a, b in holes:
        isd = z < .1; B('cl_reveal', a, .04, b, (x, .16, z), dm if isd else (gw if R.random() < lit else gl), 0)
        for q in (-1, 1): B('cl_jamb', .10, .10, b + .1, (x + q * (a / 2 + .05), -.03, z), st)
        B('cl_lintel', a + .34, .13, .16, (x, -.04, z + b), st)
        if isd: B('cl_step', a + .5, .34, .09, (x, -.17, 0), st); B('cl_bar', .03, .03, b, (x, .12, z), dk, 0); B('cl_bar', a, .03, .05, (x, .12, z + b * .72), dk, 0); continue
        B('cl_sill', a + .34, .20, .07, (x, -.07, z - .07), st); B('cl_bar', .045, .04, b, (x, .12, z), fr, 0); B('cl_bar', a, .04, .045, (x, .12, z + b * .55), fr, 0)
        if R.random() < .85:
            for q in (-1, 1):
                sx = x + q * (a / 2 + .10 + a * .25); B('cl_shutter', a * .48, .05, b, (sx, -.055, z), sm)
                for k in range(6): B('cl_slat', a * .36, .02, b * .05, (sx, -.085, z + b * (.10 + .14 * k)), dk, 0)
    B('cl_cornice', w + .24, .34, .20, (0, -.12, h), st); B('cl_band', w + .04, .07, .10, (0, -.03, fh), st)
    for q in (-1, 1):                                                       # side walls up to the slope of the roof: where the neighbour is lower, a house is seen and not a front
        x0, x1 = q * (w / 2 - .10), q * (w / 2 + .004); S = [(.02, 0), (2.25, 0), (2.25, h + 1.62), (.02, h + .22)]; V = [(x, y, z) for x in (x0, x1) for y, z in S]; me = bpy.data.meshes.new('cl_side'); me.from_pydata(V, [], [(0, 1, 2, 3), (7, 6, 5, 4)] + [(i, i + 4, (i + 1) % 4 + 4, (i + 1) % 4) for i in range(4)]); me.validate()
        o = bpy.data.objects.new('cl_side', me); bpy.context.scene.collection.objects.link(o); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); wp.dress(o, wall, base, seed=seed + 3, w=3, h=h + 2, px=px); o.parent = E
    _roof(w, h + .2, 2.4, 1.5, E, seed, roof); cx = R.uniform(-.3, .3) * w; c = wp.wall('brick', .7, 1.7, loc=(cx, 1.1, h + .75), seed=seed, foot=None, thick=.6, px=FAR); c.parent = E; B('cl_cap', .86, .76, .12, (cx, 1.4, h + 2.45), st)
    _join(E); return E


def veil(loc, rot=0, width=40, height=14, colour=(.95, .75, .6), strength=.3):
    "a see-through sheet of haze: thick at the ground, gone at the top; put one or two between the last near house and the far end"
    me = bpy.data.meshes.new('haze'); me.from_pydata([(-width / 2, 0, -.5), (width / 2, 0, -.5), (width / 2, 0, height), (-width / 2, 0, height)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(name='UVMap')
    for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[i].uv = q
    m = bpy.data.materials.new('haze_veil'); m.use_nodes = True; N, K = m.node_tree.nodes, m.node_tree.links; N.clear(); O = N.new('ShaderNodeOutputMaterial'); X = N.new('ShaderNodeMixShader'); T = N.new('ShaderNodeBsdfTransparent'); e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = (*colour, 1); U = N.new('ShaderNodeUVMap'); S = N.new('ShaderNodeSeparateXYZ'); M = N.new('ShaderNodeMapRange'); M.interpolation_type = 'SMOOTHSTEP'; M.inputs[1].default_value = 0; M.inputs[2].default_value = 1; M.inputs[3].default_value = strength; M.inputs[4].default_value = 0
    K.new(U.outputs[0], S.inputs[0]); K.new(S.outputs[1], M.inputs[0]); K.new(M.outputs[0], X.inputs[0]); K.new(T.outputs[0], X.inputs[1]); K.new(e.outputs[0], X.inputs[2]); K.new(X.outputs[0], O.inputs[0]); me.materials.append(m); o = bpy.data.objects.new('haze', me); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler[2] = math.radians(rot)
    for a in ('visible_shadow', 'visible_diffuse', 'visible_glossy'): setattr(o, a, False)
    return o


def _floor(w, d, loc, par, base, seed, name='ground_closer'):
    me = bpy.data.meshes.new(name); me.from_pydata([(-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, d, 0), (-w / 2, d, 0)], [], [(0, 1, 2, 3)]); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); wp.dress(o, 'stone', base, seed=seed, wear=.5, px=160); o.parent = par; o.location = loc; return o


def _tower(loc, par, seed, h=17):
    t = _empty('cl_tower', loc, 0, par)
    for r in range(4): w = wp.wall('stone', 3.4 if r % 2 == 0 else 2.94, h, loc=[(0, -1.7, 0), (1.7, 0, 0), (0, 1.7, 0), (-1.7, 0, 0)][r], rot=90 * r, base=(196, 184, 162), seed=seed + r, foot='plinth', cap=True, px=FAR, holes=[(0, h * .74, 1.0, 2.2)]); w.parent = t
    V = [(-2, -2, h + .1), (2, -2, h + .1), (2, 2, h + .1), (-2, 2, h + .1), (0, 0, h + 4.4)]; me = bpy.data.meshes.new('cl_spire'); me.from_pydata(V, [], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)]); o = bpy.data.objects.new('cl_spire', me); bpy.context.scene.collection.objects.link(o); wp.dress(o, 'brick', (92, 106, 134), seed=seed, w=4, h=5, px=FAR); o.parent = t; return t


def street_end(loc, rot=0, width=7, kind='bend', seed=0, houses=None, ground=(176, 158, 134), wall='plaster', height=9.5, far=True, lit=.25):
    "see the top of the file. loc: the middle of the street where it stops. The new ground begins half a metre before that place and lies 5 mm lower"
    H = houses or HOUSES; R = random.Random(seed); E = _empty('street_end', loc, rot); hc = lambda i: H[i % len(H)]; hh = lambda: height * R.uniform(.85, 1.18); _floor(60, 46, (0, -.5, -.005), E, ground, seed + 1)
    def row(x0, y, n, r, i0=0, w=6.2, s=1):
        c, a = math.cos(math.radians(r)), math.sin(math.radians(r))
        for i in range(n): house(w - .02, hh(), (x0 + s * i * w * c, y + s * i * w * a, 0), r, hc(i0 + i), seed * 13 + i0 + i, wall, lit, par=E)
    if kind == 'bend':
        row(-width * .15, 12.5, 3, -24, 0); row(-width * .15 - 6.2, 12.5 + 2.75, 3, -24, 4, s=-1)          # across the street, turned, so its lines lead round the corner
        row(-width / 2 - .2, 3.2, 2, 90, 7); row(width / 2 + .2, 3.2, 1, -90, 9)
    elif kind == 'square':
        row(-18.6, 22, 7, 0, 0); _tower((R.uniform(-7, 7), 31, 0), E, seed)
        for q in (-1, 1): house(8, hh(), (q * 14, 15, 0), -90 * q, hc(5 + q), seed + 40 + q, wall, lit, par=E)
        row(-width / 2 - 3.2, 3.0, 1, 0, 8, s=-1); row(width / 2 + 3.2, 3.0, 1, 0, 10)
    elif kind == 'steps':
        st = _plain('cl_stair', (186, 172, 150)); n = 16
        for i in range(n): o = wp._box('cl_stair', width, .42, .17 * (i + 1), (0, 3.4 + .40 * i, 0), None, .015); o.parent = E; bpy.context.view_layer.update(); wp.dress(o, 'stone', [min(255, x * 1.08) for x in ground], seed=seed + i, w=max(3, width), h=3, wear=.5, px=160)
        top = .17 * n; o = wp._box('cl_landing', width + 22, 12, top, (0, 3.4 + .4 * n + 5.8, 0), None, .01); o.parent = E; bpy.context.view_layer.update(); wp.dress(o, 'stone', ground, seed=seed + 60, wear=.6, px=FAR)
        for q in (-1, 1): row(q * (width / 2 + .1), 3.2, 1, -90 * q, 6 + q); w = wp.wall('stone', 6.6, top + 1.0, loc=(q * (width / 2 + .02), 6.6, 0), rot=-90 * q, base=(170, 160, 146), seed=seed + q + 2, cap=True, px=FAR); w.parent = E
        for i in range(-2, 3): house(6.1, hh() * .85, (i * 6.2 + 1.4, 3.4 + .4 * n + 5.0, top), 0, hc(i + 3), seed + 50 + i, wall, lit, par=E)
    elif kind == 'gate':
        a = width * .30; z = 1.9; wl = wp.wall('stone', width + 9, 7.2, loc=(0, 6, 0), base=(168, 158, 146), seed=seed, cap=True, thick=1.3, px=FAR, holes=[(0, 0, 2 * a, z + a)]); wl.parent = E; n = 13; P = lambda r, t, y: (math.cos(t) * r, y, z + math.sin(t) * r)
        def arc(nm, pts, y0, y1, base, sd):                                         # a flat shape in x and z, y0 to y1 deep
            V = [(x, y0, q) for x, _, q in pts] + [(x, y1, q) for x, _, q in pts]; k = len(pts); F = [tuple(range(k)), tuple(range(2 * k - 1, k - 1, -1))] + [(i, i + k, (i + 1) % k + k, (i + 1) % k) for i in range(k)]
            me = bpy.data.meshes.new(nm); me.from_pydata(V, [], F); me.validate(); o = bpy.data.objects.new(nm, me); bpy.context.scene.collection.objects.link(o); wp.dress(o, 'stone', base, seed=sd, w=3, h=3, px=FAR); o.parent = E
        for q in (-1, 1):
            C = [P(a, math.pi / 2 - q * math.pi / 2 * i / 10, 0) for i in range(11)]
            for u, v in zip(C, C[1:]): arc('cl_spandrel', [u, v, (v[0], 0, z + a), (u[0], 0, z + a)], 6.0, 7.3, (168, 158, 146), seed)      # fills the corners over the arch
        for i in range(n): t0, t1 = math.pi * (i + .04) / n, math.pi * (i + .96) / n; arc('cl_arch', [P(a - .02, t0, 0), P(a + .46, t0, 0), P(a + .46, t1, 0), P(a - .02, t1, 0)], 5.90, 7.35, [206 - 12 * (i % 3), 192 - 12 * (i % 3), 168 - 10 * (i % 3)], seed + i)
        row(-width / 2 - .4, 11, 3, 90, 2); row(width / 2 + .4, 11, 3, -90, 6); row(-6.2, 31, 3, 0, 10)
        for q in (-1, 1): row(q * (width / 2 + .1), 2.9, 1, -90 * q, 12 + q)
    else: raise ValueError(kind)
    if far:                                                                     # hills over the roofs, so no gap between two houses shows an empty edge
        import rickland
        g = rickland.ridge(48, 17, width=260, depth=60, seed=seed, z=-1, mat=rickland.hillmat(name='rl_hill_end%d' % seed, near=30, far=260)); g.parent = E
    return E
