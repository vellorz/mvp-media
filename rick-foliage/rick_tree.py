"""rick_tree.py: foliage built the way Rick's newest videos build it. Import this for every plant in every set.

What Rick's plants are made of (crops of #22, #24, #35):
  near broadleaf (#24)  lumpy clumps whose surface is packed with leaf-sized pebbles, lime where the sun lands and almost
                        black underneath; loose flat six-sided leaves in little groups; thin sprigs off the edge; sky gaps
  street tree (#35)     smooth-edged mossy puffs stacked like a bonsai, lime tops, black undersides, 6-9 thin bare stems
  far tree / shrub (#22) a few plain lumps with a dark underside on a short trunk. Plain lumps are right ONLY far away
  grass (#22, #24)      real blades, dark at the root and yellow-green at the tip, never a flat green sheet near the lens

  tree(base=(x, y, z_soil), crown_z=2.6, crown_w=1.5)     -> trunk; clumps and leaves are its children
  bush('name', (x, y, z_bottom), w=.45, h=.42)            -> clumps; the leaves are its child
  hedge('name', (x0, y0, z), (x1, y1, z), w=.5, h=.7)     -> clumps; the leaves are its child
  street_tree(base, height=4.5, crown_w=2.6)              -> trunk; the puffs are its child
  cypress('name', base, height=8, r=.6)                   -> clumps; the sprays are its child
  far_tree_mesh(k)                                        -> one of 4 shared low-cost meshes, 1 m wide, 1.3 m tall, origin at the foot
  tuft_mesh(k, tall=False)                                -> one of 4 shared grass tufts
  grass('name', [(x0, y0, x1, y1), ...], z, per_m2=70)    -> one mesh of tufts over the rectangles

Every material is tagged rick_matched (rickify leaves it alone) and every object ['foliage'] = kind (foliagecheck reads it).
"""
import bpy, bmesh, math, random
import numpy as np
from mathutils import Vector, noise

GREEN, LEAF, BARK = (0.19, 0.38, 0.026), (0.40, 0.66, 0.05), (0.15, 0.10, 0.065)
CYPRESS, CYPRESS_LEAF = (0.045, 0.125, 0.028), (0.12, 0.26, 0.045)
GRASS_ROOT, GRASS_TIP = (0.035, 0.12, 0.012), (0.36, 0.62, 0.055)


# ---------------------------------------------------------------- materials
def _mat(name, build):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; m['rick_matched'] = 1
    build(m.node_tree.nodes, m.node_tree.links, m.node_tree.nodes['Principled BSDF']); return m


def _math(N, L, op, a, b=None, clamp=False):
    n = N.new('ShaderNodeMath'); n.operation = op; n.use_clamp = clamp
    for i, v in enumerate((a, b)):
        if v is None: continue
        if hasattr(v, 'links'): L.new(v, n.inputs[i])
        else: n.inputs[i].default_value = v
    return n.outputs[0]


def _range(N, L, v, a, b, c, d):
    n = N.new('ShaderNodeMapRange'); L.new(v, n.inputs['Value'])
    for k, x in zip(('From Min', 'From Max', 'To Min', 'To Max'), (a, b, c, d)): n.inputs[k].default_value = x
    return n.outputs[0]


def _clump_mat(rgb, pebble=17.0, depth=0.02, under=0.22):
    """leaf-sized domes: bright middle, dark seam; the whole surface falls to near black where it faces down.
    pebble = domes per metre, depth = their relief in metres."""
    def b(N, L, p):
        tc = N.new('ShaderNodeTexCoord')
        wob = N.new('ShaderNodeTexNoise'); wob.inputs['Scale'].default_value = pebble * .5; L.new(tc.outputs['Object'], wob.inputs['Vector'])
        mx = N.new('ShaderNodeVectorMath'); mx.operation = 'MULTIPLY_ADD'; L.new(wob.outputs['Color'], mx.inputs[0])
        mx.inputs[1].default_value = (.9 / pebble,) * 3; L.new(tc.outputs['Object'], mx.inputs[2])
        v = N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = pebble; L.new(mx.outputs[0], v.inputs['Vector'])
        d2 = _math(N, L, 'MULTIPLY', v.outputs['Distance'], v.outputs['Distance'])
        shade = _range(N, L, d2, .05, .50, 1.0, .40)
        cell = N.new('ShaderNodeSeparateColor'); L.new(v.outputs['Color'], cell.inputs[0])
        shade = _math(N, L, 'MULTIPLY', shade, _range(N, L, cell.outputs[0], 0, 1, .72, 1.25))
        g = N.new('ShaderNodeNewGeometry'); s = N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'], s.inputs[0])   # smooth normal: no facets
        shade = _math(N, L, 'MULTIPLY', shade, _range(N, L, s.outputs['Z'], -.55, .60, under, 1.15))
        h = N.new('ShaderNodeHueSaturation'); h.inputs['Color'].default_value = (*rgb, 1); L.new(shade, h.inputs['Value'])
        L.new(h.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .7; p.inputs['Specular IOR Level'].default_value = .25
        bp = N.new('ShaderNodeBump'); bp.invert = True; bp.inputs['Strength'].default_value = .85; bp.inputs['Distance'].default_value = depth
        L.new(d2, bp.inputs['Height']); L.new(bp.outputs[0], p.inputs['Normal'])
    return b


def _leaf_mat(rgb):
    def b(N, L, p):
        g = N.new('ShaderNodeNewGeometry'); h = N.new('ShaderNodeHueSaturation'); h.inputs['Color'].default_value = (*rgb, 1)
        L.new(_range(N, L, g.outputs['Random Per Island'], 0, 1, .55, 1.2), h.inputs['Value'])
        L.new(_range(N, L, g.outputs['Random Per Island'], 0, 1, .515, .49), h.inputs['Hue'])
        L.new(h.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .6
        t = N.new('ShaderNodeBsdfTranslucent'); L.new(h.outputs[0], t.inputs['Color'])
        mx = N.new('ShaderNodeMixShader'); mx.inputs[0].default_value = .35
        L.new(p.outputs[0], mx.inputs[1]); L.new(t.outputs[0], mx.inputs[2])
        L.new(mx.outputs[0], N['Material Output'].inputs['Surface'])
    return b


def _bark_mat(rgb):
    def b(N, L, p):
        # the grooves are in the mesh; this only darkens their floor and runs long streaks up the trunk
        tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (22, 22, 1.6)
        L.new(tc.outputs['Object'], mp.inputs['Vector']); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.0
        n.inputs['Detail'].default_value = 1.0; L.new(mp.outputs[0], n.inputs['Vector'])
        ao = N.new('ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value = .05; ao.only_local = True; ao.samples = 4
        h = N.new('ShaderNodeHueSaturation'); h.inputs['Color'].default_value = (*rgb, 1)
        L.new(_math(N, L, 'MULTIPLY', _range(N, L, n.outputs[0], .35, .65, .65, 1.35), _range(N, L, ao.outputs['AO'], .35, 1, .30, 1)), h.inputs['Value'])
        L.new(h.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .85
    return b


def _grass_mat(root, tip):
    def b(N, L, p):
        a = N.new('ShaderNodeAttribute'); a.attribute_name = 'gh'; sc = N.new('ShaderNodeSeparateColor'); L.new(a.outputs['Color'], sc.inputs[0])
        r = N.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].color = (*root, 1); e[1].color = (*tip, 1); e[1].position = .85
        L.new(sc.outputs[0], r.inputs[0]); h = N.new('ShaderNodeHueSaturation'); L.new(r.outputs[0], h.inputs['Color'])
        L.new(_range(N, L, sc.outputs[1], 0, 1, .70, 1.2), h.inputs['Value']); L.new(_range(N, L, sc.outputs[1], 0, 1, .52, .485), h.inputs['Hue'])
        L.new(h.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .6
        # lit like the lawn it stands on, not like a thin card: normals lean to straight up
        g = N.new('ShaderNodeNewGeometry'); v = N.new('ShaderNodeVectorMath'); v.operation = 'MULTIPLY_ADD'; L.new(g.outputs['Normal'], v.inputs[0])
        v.inputs[1].default_value = (.5,) * 3; v.inputs[2].default_value = (0, 0, 1); nn = N.new('ShaderNodeVectorMath'); nn.operation = 'NORMALIZE'
        L.new(v.outputs[0], nn.inputs[0]); L.new(nn.outputs[0], p.inputs['Normal'])
    return b


def sway(o, amp, by_height=False):
    """slow breeze: grass tips (by_height) or whole leaves drift by up to amp metres; roots and clumps stay put"""
    key = 'rk_sway_grass' if by_height else 'rk_sway_leaf'; g = bpy.data.node_groups.get(key)
    if g is None:
        g = bpy.data.node_groups.new(key, 'GeometryNodeTree'); N, L = g.nodes, g.links
        for d in ('INPUT', 'OUTPUT'): g.interface.new_socket('Geometry', in_out=d, socket_type='NodeSocketGeometry')
        g.interface.new_socket('Amp', in_out='INPUT', socket_type='NodeSocketFloat')
        gi, go, sp = N.new('NodeGroupInput'), N.new('NodeGroupOutput'), N.new('GeometryNodeSetPosition')
        t = N.new('GeometryNodeInputSceneTime'); pos = N.new('GeometryNodeInputPosition'); nz = N.new('ShaderNodeTexNoise'); nz.noise_dimensions = '4D'
        nz.inputs['Scale'].default_value = .9 if by_height else 2.2; nz.inputs['Detail'].default_value = 0
        L.new(pos.outputs[0], nz.inputs['Vector']); L.new(_math(N, L, 'MULTIPLY', t.outputs['Seconds'], .55), nz.inputs['W'])
        c = N.new('ShaderNodeVectorMath'); c.operation = 'SUBTRACT'; L.new(nz.outputs['Color'], c.inputs[0]); c.inputs[1].default_value = (.5, .5, .5)
        w = _math(N, L, 'MULTIPLY', gi.outputs['Amp'], 3.0)
        if by_height:
            a = N.new('GeometryNodeInputNamedAttribute'); a.data_type = 'FLOAT_COLOR'; a.inputs['Name'].default_value = 'gh'
            q = N.new('FunctionNodeSeparateColor'); L.new(a.outputs['Attribute'], q.inputs[0]); w = _math(N, L, 'MULTIPLY', w, _math(N, L, 'POWER', q.outputs[0], 1.6))
        m = N.new('ShaderNodeVectorMath'); m.operation = 'SCALE'; L.new(c.outputs[0], m.inputs[0]); L.new(w, m.inputs['Scale'])
        L.new(gi.outputs['Geometry'], sp.inputs['Geometry']); L.new(m.outputs[0], sp.inputs['Offset']); L.new(sp.outputs[0], go.inputs[0])
    md = o.modifiers.new('rk_sway', 'NODES'); md.node_group = g; md[g.interface.items_tree['Amp'].identifier] = amp; return o


# ---------------------------------------------------------------- mesh helpers
def _tube(V, F, pts, r0, r1, seg=14, ridge=0.0, rnd=None):
    """tapered tube through pts; ridge = depth of lengthwise bark grooves as a share of the radius"""
    base = len(V); n = len(pts); ph = rnd.uniform(0, 6) if rnd else 0
    for i, c in enumerate(pts):
        d = (pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]).normalized()
        a = d.orthogonal().normalized() if abs(d.z) < .9 else (Vector((1, 0, 0)) - d * d.x).normalized(); b = d.cross(a)
        r = r0 + (r1 - r0) * i / (n - 1)
        for k in range(seg):
            t = 2 * math.pi * k / seg
            q = r * (1 - ridge * (k % 2) * (0.7 + 0.3 * math.sin(3 * t + ph + i * .4)))
            V.append(c + a * q * math.cos(t) + b * q * math.sin(t))
    for i in range(n - 1):
        for k in range(seg):
            s, e = base + i * seg, base + (i + 1) * seg; k2 = (k + 1) % seg
            F.append((s + k, s + k2, e + k2, e + k))
    F.append(tuple(base + (n - 1) * seg + k for k in range(seg)))


def _bez(a, b, c, n):
    return [a * (1 - t) ** 2 + b * 2 * t * (1 - t) + c * t * t for t in (i / (n - 1) for i in range(n))]


def _obj(name, V, F, mat, coll, parent=None, smooth=True, kind='leaf'):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V], [], F); me.validate(); me.materials.append(mat)
    me.polygons.foreach_set('use_smooth', [smooth] * len(me.polygons))
    o = bpy.data.objects.new(name, me); coll.objects.link(o); o['foliage'] = kind
    if parent: o.parent = parent
    return o


def _layout(rnd, C, w, h, n, r_share, low=-.72):
    """clump centres on an uneven shell; best-of-12 spacing keeps sky gaps between them"""
    cl = []
    for _ in range(n):
        best = None
        for _ in range(12):
            z = rnd.uniform(low, 1); a = rnd.uniform(0, 2 * math.pi); q = math.sqrt(1 - z * z); s = rnd.uniform(.66, .86)
            p = C + Vector((q * math.cos(a) * w / 2, q * math.sin(a) * w / 2, z * h / 2)) * s
            d = min([(p - c).length for c, _ in cl] or [9])
            if best is None or d > best[0]: best = (d, p)
        cl.append((best[1], w * rnd.uniform(*r_share)))
    return cl


def _lumps(name, rnd, cl, mat, coll, parent, squash=.88, big=.34, small=.13, sub=4, kind='clump'):
    bm = bmesh.new()
    for c, r in cl:
        o = Vector((rnd.uniform(0, 50),) * 3)
        for v in bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1.0)['verts']:
            d = v.co.normalized(); k = 1 + big * noise.noise(d * 1.6 + o) + small * noise.noise(d * 5 + o)
            v.co = c + Vector((d.x, d.y, d.z * squash)) * r * k
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(mat)
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    o = bpy.data.objects.new(name, me); coll.objects.link(o); o.parent = parent; o['foliage'] = kind
    return o


HEX = ((-1, 0), (-.45, .62), (.4, .6), (1, 0), (.4, -.6), (-.45, -.62))


def _leaf(V, F, rnd, p, nrm, s, shape=HEX):
    t = rnd.uniform(0, 2 * math.pi); a = nrm.orthogonal().normalized(); a = a * math.cos(t) + nrm.cross(a) * math.sin(t); b = nrm.cross(a)
    i0 = len(V); V += [p + (a * x + b * y) * s + nrm * (.18 * s * (1 - x * x)) for x, y in shape]; F.append(tuple(range(i0, i0 + len(shape))))


def _crown(name, rnd, cl, C, leaves, leaf, coll, parent, green, leaf_rgb, mats, sprigs=2, pebble=None):
    """clump mesh + loose-leaf mesh; returns the clump object (the leaves' parent when parent is None)"""
    pb = pebble or round(.62 / leaf, 1); tag = f'{mats}_clump_{pb:g}'
    co = _lumps(name + 'clumps', rnd, cl, _mat(tag, _clump_mat(green, pb, .34 / pb)), coll, parent)
    V, F = [], []
    for c, r in cl:      # tight little groups on the outer side of each clump, bare pebbled surface between them
        out = (c - C).normalized(); left = leaves
        while left > 0:
            d = Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(.35, 1))).normalized()
            if d.dot(out) < -.15: continue
            g = rnd.randint(4, 9); left -= g; lift = rnd.choice((1.02, 1.05, 1.10, 1.28))
            for _ in range(g):
                e = (d + Vector([rnd.gauss(0, .16) for _ in range(3)])).normalized(); p = c + e * r * (lift + rnd.uniform(0, .12))
                _leaf(V, F, rnd, p, (e + Vector([rnd.gauss(0, .42) for _ in range(3)])).normalized(), leaf * rnd.uniform(.7, 1.25))
        for _ in range(sprigs):   # thin shoots standing off the silhouette with a few leaves up their length
            d = (out + Vector([rnd.gauss(0, .45) for _ in range(3)]) + Vector((0, 0, .5))).normalized(); ln = leaf * rnd.uniform(4, 7)
            a = c + d * r * .9; m = a + d * ln * .6; e = m + (d + Vector((rnd.gauss(0, .3), rnd.gauss(0, .3), .25))).normalized() * ln * .5
            pts = _bez(a, m, e, 5); _tube(V, F, pts, leaf * .055, leaf * .03, 4)
            for q in pts[1:]:
                for _ in range(2):
                    n = (d + Vector([rnd.gauss(0, .7) for _ in range(3)])).normalized()
                    _leaf(V, F, rnd, q + n * leaf * .5, n, leaf * rnd.uniform(.55, .9))
    sway(_obj(name + 'leaves', V, F, _mat(mats + '_leaf', _leaf_mat(leaf_rgb)), coll, parent or co, smooth=False), leaf * .30)
    return co


# ---------------------------------------------------------------- plants
def tree(name='gt_olive', base=(0, 0, 0), crown_z=2.6, crown_w=1.5, crown_h=1.25, trunk_r=0.10, seed=5, n_clumps=22,
         leaves=70, leaf=0.040, coll=None, green=GREEN, leaf_rgb=LEAF, bark=BARK):
    """leaves = loose leaves per clump, leaf = leaf half-length in metres"""
    rnd = random.Random(seed); coll = coll or bpy.context.scene.collection
    C = Vector((0, 0, crown_z - base[2])); fork = Vector((0.02, 0, C.z - crown_h * .52))
    cl = _layout(rnd, C, crown_w, crown_h, n_clumps, (.105, .165))
    V, F = [], []
    foot = [Vector((0, 0, -.03)), Vector((0, 0, trunk_r * .5))]   # root flare, Rick's trunks spread at the ground
    _tube(V, F, foot, trunk_r * 1.75, trunk_r * 1.25, 32, .30, rnd); F.pop()
    _tube(V, F, _bez(Vector((0, 0, trunk_r * .4)), Vector((-.05, .02, fork.z * .5)), fork, 9), trunk_r * 1.25, trunk_r * .78, 32, .30, rnd)
    for c, r in sorted(cl, key=lambda t: t[0].z)[::2]:
        mid = fork.lerp(c, .5) + Vector((0, 0, -.05)); _tube(V, F, _bez(fork - Vector((0, 0, .06)), mid, c, 6), trunk_r * .42, trunk_r * .13, 10, .22, rnd)
    tk = _obj(name + 'trunk', V, F, _mat(name + '_bark', _bark_mat(bark)), coll, smooth=False, kind='trunk'); tk.location = base
    _crown(name, rnd, cl, C, leaves, leaf, coll, tk, green, leaf_rgb, 'rk_bush')
    return tk


def bush(name, loc, w=0.45, h=0.42, n_clumps=7, leaves=45, leaf=0.028, seed=1, coll=None, green=GREEN, leaf_rgb=LEAF, mats='rk_bush'):
    """the same foliage without a trunk, for pots and beds; loc = bottom centre. Returns the clumps (parent of the leaves)."""
    rnd = random.Random(seed); coll = coll or bpy.context.scene.collection; C = Vector((0, 0, h * .48))
    cl = _layout(rnd, C, w, h, n_clumps, (.19, .27), -.35) + [(Vector((0, 0, h * .12)), w * .26)]   # the last one roots it: no gap over the pot
    co = _crown(name, rnd, cl, C, leaves, leaf, coll, None, green, leaf_rgb, mats, sprigs=1)
    co.location = loc; return co


def hedge(name, a, b, w=.5, h=.7, leaves=60, leaf=.032, seed=1, coll=None, green=GREEN, leaf_rgb=LEAF, mats='rk_bush'):
    """clipped but lumpy row from a to b (bottom centre line)"""
    rnd = random.Random(seed); coll = coll or bpy.context.scene.collection; a, b = Vector(a), Vector(b); d = b - a; ln = d.length
    s = d.normalized().cross(Vector((0, 0, 1))); cl = []; r = w * .42; n = max(2, int(ln / (r * 1.15)))
    for i in range(n):
        for z in ([.30, .74] if h > w * 1.1 else [.55]):
            p = d * ((i + .5 + rnd.uniform(-.2, .2)) / n) + s * rnd.uniform(-.12, .12) * w + Vector((0, 0, h * z)); cl.append((p, r * rnd.uniform(.88, 1.12)))
    co = _crown(name, rnd, cl, d * .5 + Vector((0, 0, -h)), leaves, leaf, coll, None, green, leaf_rgb, mats, sprigs=1)
    co.location = a; return co


def street_tree(name='rk_street', base=(0, 0, 0), height=4.5, crown_w=2.6, puffs=9, stems=8, seed=3, coll=None, green=(0.17, 0.40, 0.022), bark=(.10, .075, .06)):
    """Rick #35 city tree: mossy bonsai puffs with lime tops on a fan of thin bare stems"""
    rnd = random.Random(seed); coll = coll or bpy.context.scene.collection; ch = crown_w * .55; C = Vector((0, 0, height - ch * .5))
    cl = _layout(rnd, C, crown_w * .95, ch, puffs, (.17, .25), -.45); r0 = height * .022; fork = Vector((0, 0, height * .28)); V, F = [], []
    _tube(V, F, _bez(Vector((0, 0, -.05)), Vector((.03, 0, fork.z * .5)), fork, 6), r0 * 1.6, r0 * .9, 18, .25, rnd)
    for i in range(stems):
        c = cl[i % len(cl)][0] + Vector((rnd.uniform(-.1, .1), rnd.uniform(-.1, .1), 0)); _tube(V, F, _bez(fork - Vector((0, 0, height * .05)), fork.lerp(c, .5), c, 6), r0 * .55, r0 * .25, 8)
    tk = _obj(name + 'trunk', V, F, _mat(name + '_bark', _bark_mat(bark)), coll, smooth=False, kind='trunk'); tk.location = base
    _lumps(name + 'clumps', rnd, cl, _mat('rk_moss', _clump_mat(green, 30, .012, .03)), coll, tk, squash=.62, big=.22, small=.10)
    return tk


def cypress(name, base, height=8.0, r=.6, seed=1, coll=None, green=CYPRESS, leaf_rgb=CYPRESS_LEAF, spray=.11):
    """tall dark column of overlapping upright tufts, for walls and hills (no smooth cones)"""
    rnd = random.Random(seed); coll = coll or bpy.context.scene.collection; cl = []; z = .3 * r; i = 0
    prof = lambda t: r * min(1, .55 + 2.2 * t) * (1 - t ** 2.6) ** .75
    while z < height * .97:
        q = max(prof(z / height), r * .10); n = 3 if q > r * .4 else 1
        for k in range(n):
            a = i * 2.4 + k * 2.094; off = q * .42 if n > 1 else 0
            cl.append((Vector((math.cos(a) * off, math.sin(a) * off, z + rnd.uniform(-.1, .1) * r)), q * rnd.uniform(.60, .72)))
        z += q * .62; i += 1
    co = _lumps(name + 'clumps', rnd, cl, _mat('rk_cypress_clump', _clump_mat(green, 9, .035, .35)), coll, None, squash=1.55, big=.25, small=.16, sub=3)
    V, F = [], []
    for c, q in cl:      # flat upright sprays hugging the column
        for _ in range(int(26 * q / r) + 6):
            a = rnd.uniform(0, 6.283); d = Vector((math.cos(a), math.sin(a), rnd.uniform(-.2, .5))).normalized()
            if d.x * c.x + d.y * c.y < -.02: continue
            p = c + Vector((d.x, d.y, d.z * 1.5)) * q * rnd.uniform(.95, 1.10); s = spray * rnd.uniform(.7, 1.3)
            up = (Vector((0, 0, 1)) + d * rnd.uniform(.05, .4)).normalized(); side = up.cross(d).normalized(); i0 = len(V)
            V += [p - side * s * .18, p + side * s * .18, p + up * s * .7 + side * s * .26, p + up * s * 1.6, p + up * s * .7 - side * s * .26]; F.append(tuple(range(i0, i0 + 5)))
    _obj(name + 'leaves', V, F, _mat('rk_cypress_leaf', _leaf_mat(leaf_rgb)), coll, co, smooth=False)
    co.location = base; return co


def far_tree_mesh(k=0, green=(0.13, 0.31, 0.035)):
    """background tree (Rick #22 hills): 12-14 merged uneven lumps, dark below, short trunk. 1 m wide, 1.3 m tall, foot at the origin.
    Share it between objects and scale them. Not for anything nearer than about 12 m."""
    key = f'rk_fartree{k % 4}'; me = bpy.data.meshes.get(key)
    if me: return me
    rnd = random.Random(70 + k % 4); tmp = bpy.data.collections.new('rk_tmp')
    cl = _layout(rnd, Vector((0, 0, .84)), .80, .72, 12 + k % 3, (.20, .31), -.6)
    o = _lumps(key, rnd, cl, _mat('rk_far_clump', _clump_mat(green, 11, .05, .10)), tmp, None, squash=.75, big=.55, small=.30, sub=3)
    V, F = [], []; _tube(V, F, [Vector((0, 0, -.12)), Vector((.01, 0, .25)), Vector((0, 0, .6))], .055, .035, 7)
    me = o.data; bm = bmesh.new(); bm.from_mesh(me); vs = [bm.verts.new(v) for v in V]
    for f in F: bm.faces.new([vs[i] for i in f]).material_index = 1
    bm.to_mesh(me); bm.free(); me.materials.append(_mat('rk_far_bark', _bark_mat((.10, .065, .04)))); bpy.data.objects.remove(o); bpy.data.collections.remove(tmp)
    me.name = key; return me


# ---------------------------------------------------------------- grass
def _blades(rng, n, spread, h_lo, h_hi, w):
    """n curved blades: 5 vertices each. Returns vertices (n, 5, 3) and the blade's (height share, random) per vertex."""
    a = rng.uniform(0, 2 * np.pi, n); d = spread * np.sqrt(rng.uniform(0, 1, n)); bx, by = d * np.cos(a), d * np.sin(a)
    h = rng.uniform(h_lo, h_hi, n); la = a + rng.normal(0, .8, n); ln = h * rng.uniform(.12, .55, n); lx, ly = ln * np.cos(la), ln * np.sin(la)
    t = rng.uniform(0, np.pi, n); wx, wy = w * np.cos(t), w * np.sin(t); o = np.zeros(n)
    P = np.stack([np.stack([bx - wx, by - wy, o - .01], 1), np.stack([bx + wx, by + wy, o - .01], 1),
                  np.stack([bx + wx * .8 + lx * .35, by + wy * .8 + ly * .35, h * .58], 1), np.stack([bx - wx * .8 + lx * .35, by - wy * .8 + ly * .35, h * .58], 1),
                  np.stack([bx + lx, by + ly, h], 1)], 1)
    G = np.zeros((n, 5, 4), np.float32); G[..., 0] = (0, 0, .58, .58, 1); G[..., 1] = rng.uniform(0, 1, n)[:, None]; G[..., 3] = 1
    return P, G


def _blade_mesh(name, P, G):
    n = len(P); i = np.arange(n)[:, None] * 5; me = bpy.data.meshes.new(name)
    loops = np.concatenate([i + (0, 1, 2, 3), i + (3, 2, 4)], 1).ravel(); start = (np.arange(n)[:, None] * 7 + (0, 4)).ravel()
    me.vertices.add(n * 5); me.vertices.foreach_set('co', P.astype(np.float32).ravel()); me.loops.add(len(loops)); me.loops.foreach_set('vertex_index', loops.astype(np.int32))
    me.polygons.add(n * 2); me.polygons.foreach_set('loop_start', start.astype(np.int32)); me.update(calc_edges=True)
    at = me.color_attributes.new('gh', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', G.ravel())
    me.materials.append(_mat('rk_grass', _grass_mat(GRASS_ROOT, GRASS_TIP))); return me


def tuft_mesh(k=0, tall=False):
    """one clump of 26 blades, about 25 cm across; tall = foreground grass"""
    key = f'rk_tuft{"_tall" if tall else ""}{k % 4}'; me = bpy.data.meshes.get(key)
    if me: return me
    P, G = _blades(np.random.default_rng(11 + k % 4 + 9 * tall), 26, .10, *((.16, .42) if tall else (.09, .24)), .007); return _blade_mesh(key, P, G)


def grass(name, rects, z, per_m2=70, height=(.07, .19), seed=1, coll=None, avoid=()):
    """dense lawn of real blades in one mesh. rects = (x0, y0, x1, y1); per_m2 = tufts of 9 blades per square metre
    (70 near the lens, 25 past 8 m); avoid = (x0, y0, x1, y1) boxes left bare, one per prop standing there. Clumps thin out in soft patches."""
    rng = np.random.default_rng(seed); Ps, Gs = [], []
    for x0, y0, x1, y1 in rects:
        n = int((x1 - x0) * (y1 - y0) * per_m2); c = np.stack([rng.uniform(x0, x1, n), rng.uniform(y0, y1, n)], 1)
        thick = np.array([noise.noise(Vector((x * 1.4, y * 1.4, seed))) for x, y in c]); keep = rng.uniform(-.55, .35, n) < thick
        e = np.arange(0, 2 * (x1 - x0 + y1 - y0), .055); w_, h_ = x1 - x0, y1 - y0   # a full rim, so no bare cut edge shows
        rim = np.array([(x0 + t, y0) if t < w_ else (x1, y0 + t - w_) if t < w_ + h_ else (x1 - (t - w_ - h_), y1) if t < 2 * w_ + h_ else (x0, y1 - (t - 2 * w_ - h_)) for t in e])
        rim += rng.normal(0, .022, rim.shape); c = np.concatenate([c, rim]); thick = np.concatenate([thick, rng.uniform(-.4, .1, len(rim))]); keep = np.concatenate([keep, np.ones(len(rim), bool)])
        for ax0, ay0, ax1, ay1 in avoid: keep &= (c[:, 0] < ax0) | (c[:, 0] > ax1) | (c[:, 1] < ay0) | (c[:, 1] > ay1)
        c, thick = c[keep], thick[keep]; n = len(c)
        if not n: continue
        P, G = _blades(rng, n * 9, .055, *height, .0055); k = np.repeat(np.arange(n), 9)
        P[..., 2] *= (1 + .8 * np.clip(thick, -.4, .5))[k][:, None]; P[..., :2] += c[k][:, None]
        P[..., 0] = np.clip(P[..., 0], x0 - .08, x1 + .08); P[..., 1] = np.clip(P[..., 1], y0 - .08, y1 + .08); P[..., 2] += z; Ps.append(P); Gs.append(G)
    if not Ps: return None
    o = bpy.data.objects.new(name, _blade_mesh(name, np.concatenate(Ps), np.concatenate(Gs))); (coll or bpy.context.scene.collection).objects.link(o); o['foliage'] = 'grass'; return sway(o, .030, True)
