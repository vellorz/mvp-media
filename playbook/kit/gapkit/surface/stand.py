"""stand.py - things stand on the ground: they are let down until they rest, and get the foot Rick gives them. (Q, Dec 23; owner: "floating trees, one of the biggest mistakes so far, must never happen again")
Rick, 60 feet in 14 videos (study N1): a dark strip about 7 pixels thick at the foot, or a base, grass or a cast shadow. Trees flare into roots in a ring of soil, poles have a shoe, crates press the grass.

    import stand
    stand.settle(tree, 'tree', seed=3)        # tree: a mesh object, or an empty with parts; ground: everything else under it (or ground=[objects])
    stand.settle(column, 'pillar'); stand.settle(pole, 'post'); stand.settle(crate, 'box'); stand.settle(rock, 'rock')
    stand.settle_all({'ft': 'tree', 'column': 'pillar', 'crate': 'box'})        # by the beginning of the name, for a whole scene
Returns how far the thing was moved. Raises an error when there is no ground under it: then build the ground first. After every move of a thing in the plan: settle it again.
kinds: tree, pillar, post, box, rock, bush. dress=False: only let down. On a paved floor (by its name or its material's) no soil and no grass; tufts=16 forces grass."""
import bpy, math, os, re, sys, random
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
AIR = ('haze', 'cloud', 'sky', 'smoke', 'puff', 'fx_', 'rl_shadow', 'light', 'glow', 'blade', 'grass_tuft', 'leaf', 'leaves', 'bird')

PAVED = re.compile(r'floor|paving|pavement|street|road|kerb|quay|slab|cobble|tile|plank|brick|stone|deck|calcada|plaza|board|concrete|marble', re.I)


def _parts(o): return [q for q in [o] + list(o.children_recursive) if q.type in ('MESH', 'CURVE', 'SURFACE') and not q.hide_render]


def _mesh(o, dg):
    e = o.evaluated_get(dg); me = e.to_mesh(); me.calc_loop_triangles(); v = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', v); t = np.empty(len(me.loop_triangles) * 3, int); me.loop_triangles.foreach_get('vertices', t); M = np.array(o.matrix_world); v = v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]; e.to_mesh_clear(); return v, t.reshape(-1, 3)


def _mat(name, c, rough=.95):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; N, K = m.node_tree.nodes, m.node_tree.links; p = N['Principled BSDF']; p.inputs['Roughness'].default_value = rough; n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 9; n.inputs['Detail'].default_value = 5; g = N.new('ShaderNodeNewGeometry'); K.new(g.outputs['Position'], n.inputs['Vector'])
    x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; l = [(q / 255) ** 2.2 for q in c]; x.inputs[6].default_value = (*[q * .55 for q in l], 1); x.inputs[7].default_value = (*[min(1, q * 1.35) for q in l], 1); r = N.new('ShaderNodeMapRange'); r.inputs[1].default_value = .38; r.inputs[2].default_value = .62; K.new(n.outputs[0], r.inputs[0]); K.new(r.outputs[0], x.inputs[0]); K.new(x.outputs[2], p.inputs['Base Color']); return m


def _obj(name, V, F, mats, idx=None, par=None, smooth=False):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V], [], F); [me.materials.append(m) for m in mats]
    if idx: [setattr(p, 'material_index', i) for p, i in zip(me.polygons, idx)]
    if smooth: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    if par: o.parent = par; o.matrix_parent_inverse = par.matrix_world.inverted()
    return o


def _ground(skip, near, dg, ground=None):
    V, T, W, n = [], [], [], 0; lo, hi = near
    for o in (ground or bpy.context.scene.objects):
        if o in skip or o.type not in ('MESH', 'CURVE', 'SURFACE') or o.hide_render or any(k in o.name.lower() for k in AIR) or o.name.startswith('foot_'): continue
        b = [o.matrix_world @ Vector(c) for c in o.bound_box]
        if o.type == 'MESH' and (max(p.x for p in b) < lo[0] or min(p.x for p in b) > hi[0] or max(p.y for p in b) < lo[1] or min(p.y for p in b) > hi[1]): continue
        v, t = _mesh(o, dg)
        if len(t): V.append(v); T.append(t + n); n += len(v); W += [o.name + ' ' + ' '.join(m.material.name for m in o.material_slots if m.material)] * len(t)
    return (BVHTree.FromPolygons(np.vstack(V).tolist(), np.vstack(T).tolist()) if V else None), W


def settle(o, kind='box', ground=None, dress=True, seed=0, sink=None, soil=(104, 74, 48), grass=(74, 122, 44), stone=(176, 162, 140), tufts=None):
    "see the top of the file. sink: how deep it goes in, in metres (None: 2 % of its height, at least 1 cm; a flat floor carries it at 0 with sink=0)"
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); P = _parts(o)
    if not P: raise ValueError(o.name + ' has no shape')
    A = np.vstack([_mesh(q, dg)[0] for q in P]); z0, z1 = A[:, 2].min(), A[:, 2].max(); low = A[A[:, 2] < z0 + max(.01, .03 * (z1 - z0))]; c = (low.max(0) + low.min(0))[:2] / 2; r = float(max(.02, np.hypot(*(low[:, :2] - c).T).max()))
    pad = r * 3 + .5; tree, own = _ground(set(P) | {o}, (c - pad, c + pad), dg, ground)
    if tree is None: raise RuntimeError(f'{o.name}: no ground under it. Build the ground first')
    top = z1 + 30
    def g(x, y, frm=None):
        h = tree.ray_cast(Vector((x, y, top if frm is None else frm)), Vector((0, 0, -1))); return h[0].z if h[0] is not None else None
    start = min(z1, z0 + max(1.2, .5 * (z1 - z0)))                                                             # not the awning or the crown over it: look from half its own height
    F = [g(c[0] + a * r, c[1] + b * r, start) for a, b in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7))]; F = [q for q in F if q is not None]
    if not F: F = [q for q in [g(*c)] if q is not None]
    if not F: raise RuntimeError(f'{o.name}: no ground under it. Build the ground first')
    h = tree.ray_cast(Vector((*c, start)), Vector((0, 0, -1))); under = own[h[2]] if h[0] is not None else ''
    s = sink if sink is not None else max(.01, .02 * (z1 - z0)) if kind != 'box' else .006
    want = (min(F) if kind != 'box' or max(F) - min(F) < .04 else (min(F) + max(F)) / 2) - s; dz = want - z0
    M = o.matrix_world.copy(); M.translation.z += dz; o.matrix_world = M; bpy.context.view_layer.update()
    if abs(o.matrix_world.translation.z - M.translation.z) > 1e-3: raise RuntimeError(f'{o.name} is held by keys or a constraint: move the keys by {dz:.3f} m')
    if dress: _foot(o, kind, c, r, g, z0 + dz + s, z1 - z0, seed, soil, grass, stone, tufts, bool(PAVED.search(under)))
    return dz


def _foot(o, kind, c, r, g, frm, H, seed, soil, grass, stone, tufts, paved=False):
    # frm: height of the ground at the foot; what hangs or stands higher (a washing line, a fence) is not ground
    R = random.Random(seed + 5); lim = max(.12, .9 * r); at = lambda x, y: (lambda z: z if z is not None and z > frm - lim else frm)(g(x, y, frm + lim)); mats = [m for q in _parts(o) for m in q.data.materials if m]
    if kind == 'tree':                                                      # roots that run out into the ground
        V, F = [], []; n = R.randint(6, 8); rr = min(r, .16 * H)
        for k in range(n):
            a = 2 * math.pi * (k + R.uniform(-.25, .25)) / n; L = rr * R.uniform(1.5, 2.5); w = rr * R.uniform(.34, .5); hh = min(.10 * H, rr * 2.2) * R.uniform(.7, 1.1); u = Vector((math.cos(a), math.sin(a), 0)); v = Vector((-u.y, u.x, 0)); b = len(V); S = 6
            for i in range(S + 1):
                t = i / S; p = Vector((*c, 0)) + u * (rr * .55 + L * t) + v * math.sin(t * 3 + k) * w * .35; z = at(p.x, p.y); hq = hh * (1 - t) ** 2.2; wq = w * (1 - .72 * t)
                for q, e in ((-1, -.03), (-.55, hq * .62), (0, hq + .012 * (1 - t)), (.55, hq * .62), (1, -.03)): V.append((*(p + v * q * wq)[:2], z + e - .012 * t))
            for i in range(S):
                for j in range(4): x = b + i * 5 + j; F.append((x, x + 5, x + 6, x + 1))
        bark = [m for m in mats if any(k in m.name.lower() for k in ('trunk', 'bark', 'wood', 'stem'))] or [_mat('foot_bark', (92, 66, 46))]; _obj('foot_roots', V, F, bark[:1], None, o, True)
    if kind in ('tree', 'bush', 'post', 'pillar', 'rock'):                   # a ring of loose soil that covers the seam
        a_, b_ = (r * .5, min(r, .16 * H) * 2.3 + .10) if kind == 'tree' else (r * .6, r * 1.45 + .05); V, F = [], []; n, m = 40, 6; hh = min(.05, .22 * b_)
        for i in range(m + 1):
            for k in range(n):
                t = i / m; w = 2 * math.pi * k / n; q = a_ + (b_ - a_) * t * (1 + .22 * math.sin(3 * w + seed) * t + .12 * math.sin(7 * w + 2 * seed) * t); x, y = c[0] + q * math.cos(w), c[1] + q * math.sin(w); V.append((x, y, at(x, y) + hh * (1 - t) ** .8 * (1 + .25 * math.sin(5 * w)) - (.012 if i == m else 0)))
        F = [(i * n + k, (i + 1) * n + k, (i + 1) * n + (k + 1) % n, i * n + (k + 1) % n) for i in range(m) for k in range(n)]
        if kind != 'pillar' and not (paved and kind != 'tree'): _obj('foot_soil', V, F, [_mat('foot_soil_%d_%d_%d' % tuple(soil), soil)], None, o, True)
    if kind == 'pillar':                                                    # two worn slabs and some rubble
        z = min(at(c[0] + a * r, c[1] + b * r) for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1), (0, 0))); import wallpaint as wp
        for w, h, d in ((r * 3.0, .12 * r + .05, 0), (r * 2.45, .12 * r + .04, .12 * r + .05)): q = wp._box('foot_slab', w, w, h + .10 * (d == 0), (*c, z + d - .10 * (d == 0)), None, .012); bpy.context.view_layer.update(); wp.dress(q, 'plaster', stone, seed=seed, w=2, h=2, wear=.3, px=160); q.parent = o; q.matrix_parent_inverse = o.matrix_world.inverted()
    if kind == 'post':                                                      # a collar of stone round the pole
        V, F = [], []; n = 9
        for k in range(n):
            w = 2 * math.pi * (k + R.uniform(-.15, .15)) / n; d = r * 1.25 + .03; x, y = c[0] + d * math.cos(w), c[1] + d * math.sin(w); s = (r * .55 + .022) * R.uniform(.8, 1.25); z = at(x, y); b = len(V); V += [(x + s * math.cos(q) * (1 if e < 1 else .62), y + s * math.sin(q) * (1 if e < 1 else .62), z - .02 + e * s * .9) for e in (0, .55, 1) for q in [w + i * math.pi / 3 for i in range(6)]]; F += [(b + e * 6 + i, b + e * 6 + (i + 1) % 6, b + e * 6 + 6 + (i + 1) % 6, b + e * 6 + 6 + i) for e in (0, 1) for i in range(6)] + [tuple(b + 12 + i for i in range(6))]
        _obj('foot_stones', V, F, [_mat('foot_stone_%d_%d_%d' % tuple(stone), stone)], None, o)
    # pebbles, and grass that leans against the foot (tufts=0 on paving)
    b_ = {'tree': min(r, .16 * H) * 2.4 + .1, 'pillar': r * 2.3}.get(kind, r * 1.35 + .04); V, F = [], []
    for k in range(14):
        w = R.uniform(0, 6.28); d = b_ * R.uniform(.85, 1.5); x, y = c[0] + d * math.cos(w), c[1] + d * math.sin(w); s = R.uniform(.010, .030) * (1 + min(1.2, r)); z = at(x, y); b = len(V); V += [(x + s * math.cos(q), y + s * math.sin(q) * .8, z - .004) for q in [i * 1.047 for i in range(6)]] + [(x + s * .5 * math.cos(q), y + s * .4 * math.sin(q), z + s * .75) for q in [i * 1.047 for i in range(6)]]; F += [(b + i, b + (i + 1) % 6, b + 6 + (i + 1) % 6, b + 6 + i) for i in range(6)] + [tuple(b + 6 + i for i in range(6))]
    _obj('foot_pebbles', V, F, [_mat('foot_stone_%d_%d_%d' % tuple(stone), stone)], None, o)
    n = tufts if tufts is not None else 0 if paved else 16
    if not n: return
    V, F, I = [], [], []
    for k in range(n):
        w = 2 * math.pi * (k + R.uniform(-.4, .4)) / n; d = b_ * R.uniform(.80, 1.12); X, Y = c[0] + d * math.cos(w), c[1] + d * math.sin(w); z = at(X, Y); S = min(.24, .08 + .07 * H) * R.uniform(.7, 1.2)
        for j in range(9):
            a = R.uniform(0, 6.28); x, y = X + R.gauss(0, S * .16), Y + R.gauss(0, S * .16); h = S * R.uniform(.55, 1.1); l = Vector((math.cos(a), math.sin(a), 0)) * h * R.uniform(.15, .55); v = Vector((-math.sin(a), math.cos(a), 0)) * S * .045; b = len(V)
            for t in (0, .5, 1): p = Vector((x, y, z - .015)) + l * t * t + Vector((0, 0, h * (t - .18 * t * t))); q = v * (1 - .88 * t); V += [p - q, p + q]
            F += [(b, b + 1, b + 3, b + 2), (b + 2, b + 3, b + 5, b + 4)]; m = R.randrange(3); I += [m, m]
    _obj('foot_grass_tuft', V, F, [_mat('foot_grass%d_%d_%d_%d' % (i, *grass), [min(255, q * f) for q in grass], .8) for i, f in enumerate((.75, 1.0, 1.3))], I, o)


def settle_all(kinds, **kw):
    "kinds: {beginning of the name: kind}. Every top-level thing whose name fits; returns {name: metres moved}, biggest first"
    done = {}
    for o in list(bpy.context.scene.objects):
        k = next((v for a, v in kinds.items() if o.name.startswith(a)), None)
        if k and not (o.parent and any(o.parent.name.startswith(a) for a in kinds)) and _parts(o): done[o.name] = round(settle(o, k, seed=len(done), **kw), 3)
    return dict(sorted(done.items(), key=lambda q: -abs(q[1])))
