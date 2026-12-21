"""rick_tree.py: small leafy tree built the way Rick's newest trees are (#24, frames 001-007).

What his trees are made of: dark, lumpy leaf clumps with sky showing between them, a loose scatter of
bright flat leaves in little groups on and just off the clumps, visible dark branches, ridged bark.

  tree(base=(x, y, z_soil), crown_z=2.6, crown_w=1.5)  -> trunk object; clumps and leaves are its children
  bush('name', (x, y, z_bottom), w=0.45, h=0.42)        -> clumps object; the leaves are its child

The trunk's origin is the base; children are in trunk-local coordinates with no parent inverse.
"""
import bpy, bmesh, math, random
from mathutils import Vector, noise


def _mat(name, build):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; m['rick_matched'] = 1   # rickify leaves it alone
    build(m.node_tree.nodes, m.node_tree.links, m.node_tree.nodes['Principled BSDF']); return m


def _clump_mat(rgb):
    def b(N, L, p):
        tc = N.new('ShaderNodeTexCoord'); v = N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 26
        L.new(tc.outputs['Object'], v.inputs['Vector'])
        r = N.new('ShaderNodeValToRGB'); e = r.color_ramp.elements      # leaf-sized cells: lit middles, dark gaps
        e[0].position = 0.10; e[0].color = (*[c * 1.35 for c in rgb], 1)
        e[1].position = 0.75; e[1].color = (*[c * 0.45 for c in rgb], 1)
        L.new(v.outputs['Distance'], r.inputs[0]); L.new(r.outputs[0], p.inputs['Base Color'])
        bp = N.new('ShaderNodeBump'); bp.invert = True; bp.inputs['Strength'].default_value = 0.6; bp.inputs['Distance'].default_value = 0.015
        L.new(v.outputs['Distance'], bp.inputs['Height']); L.new(bp.outputs[0], p.inputs['Normal'])
        p.inputs['Roughness'].default_value = 0.75
    return b


def _leaf_mat(rgb):
    def b(N, L, p):
        g = N.new('ShaderNodeNewGeometry'); h = N.new('ShaderNodeHueSaturation'); h.inputs['Color'].default_value = (*rgb, 1)
        r = N.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value = 0.65; r.inputs['To Max'].default_value = 1.25
        L.new(g.outputs['Random Per Island'], r.inputs['Value']); L.new(r.outputs[0], h.inputs['Value'])
        L.new(h.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = 0.6
        t = N.new('ShaderNodeBsdfTranslucent'); L.new(h.outputs[0], t.inputs['Color'])
        mx = N.new('ShaderNodeMixShader'); mx.inputs[0].default_value = 0.35
        L.new(p.outputs[0], mx.inputs[1]); L.new(t.outputs[0], mx.inputs[2])
        L.new(mx.outputs[0], N['Material Output'].inputs['Surface'])
    return b


def _bark_mat(rgb):
    def b(N, L, p):
        p.inputs['Base Color'].default_value = (*rgb, 1); p.inputs['Roughness'].default_value = 0.85
    return b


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


def _obj(name, V, F, mat, coll, parent=None, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V], [], F); me.validate(); me.materials.append(mat)
    me.polygons.foreach_set('use_smooth', [smooth] * len(me.polygons))
    o = bpy.data.objects.new(name, me); coll.objects.link(o)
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


def _crown(name, rnd, cl, C, leaves, leaf, coll, parent, green, leaf_rgb, mats):
    """clump mesh + loose-leaf mesh; returns the clump object (the leaves' parent when parent is None)"""
    bm = bmesh.new()
    for c, r in cl:
        o = Vector((rnd.uniform(0, 50),) * 3)
        for v in bmesh.ops.create_icosphere(bm, subdivisions=4, radius=1.0)['verts']:
            d = v.co.normalized(); k = 1 + .34 * noise.noise(d * 1.6 + o) + .13 * noise.noise(d * 5 + o)
            v.co = c + Vector((d.x, d.y, d.z * .88)) * r * k
    me = bpy.data.meshes.new(name + 'clumps'); bm.to_mesh(me); bm.free(); me.materials.append(_mat(mats + '_clump', _clump_mat(green)))
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    co = bpy.data.objects.new(name + 'clumps', me); coll.objects.link(co); co.parent = parent
    V, F = [], []
    shape = ((-1, 0), (-.45, .62), (.4, .6), (1, 0), (.4, -.6), (-.45, -.62))
    for c, r in cl:      # small groups on the outer side of each clump, some standing clear of it
        out = (c - C).normalized(); left = leaves
        while left > 0:
            d = Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(.35, 1))).normalized()
            if d.dot(out) < -.15: continue
            g = rnd.randint(3, 7); left -= g; lift = rnd.choice((1.04, 1.08, 1.12, 1.35))
            for _ in range(g):
                e = (d + Vector([rnd.gauss(0, .17) for _ in range(3)])).normalized(); p = c + e * r * (lift + rnd.uniform(0, .14))
                nrm = (e + Vector([rnd.gauss(0, .42) for _ in range(3)])).normalized(); t = rnd.uniform(0, 2 * math.pi)
                a = nrm.orthogonal().normalized(); a = a * math.cos(t) + nrm.cross(a) * math.sin(t); b = nrm.cross(a)
                s = leaf * rnd.uniform(.7, 1.2); i0 = len(V)
                V += [p + (a * x + b * y) * s + nrm * (.18 * s * (1 - x * x)) for x, y in shape]; F.append(tuple(range(i0, i0 + 6)))
    _obj(name + 'leaves', V, F, _mat(mats + '_leaf', _leaf_mat(leaf_rgb)), coll, parent or co, smooth=False)
    return co


GREEN, LEAF, BARK = (0.075, 0.16, 0.022), (0.42, 0.62, 0.055), (0.14, 0.09, 0.055)


def tree(name='gt_olive', base=(0, 0, 0), crown_z=2.6, crown_w=1.5, crown_h=1.25, trunk_r=0.10, seed=5, n_clumps=22,
         leaves=95, leaf=0.040, coll=None, green=GREEN, leaf_rgb=LEAF, bark=BARK):
    """leaves = loose leaves per clump, leaf = leaf half-length in metres"""
    rnd = random.Random(seed); coll = coll or bpy.context.scene.collection
    C = Vector((0, 0, crown_z - base[2])); fork = Vector((0.02, 0, C.z - crown_h * .52))
    cl = _layout(rnd, C, crown_w, crown_h, n_clumps, (.105, .165))
    V, F = [], []
    _tube(V, F, _bez(Vector((0, 0, -.03)), Vector((-.05, .02, fork.z * .5)), fork, 9), trunk_r * 1.15, trunk_r * .78, 32, .30, rnd)
    for c, r in sorted(cl, key=lambda t: t[0].z)[::2]:
        mid = fork.lerp(c, .5) + Vector((0, 0, -.05)); _tube(V, F, _bez(fork - Vector((0, 0, .06)), mid, c, 6), trunk_r * .42, trunk_r * .13, 8)
    tk = _obj(name + 'trunk', V, F, _mat(name + '_bark', _bark_mat(bark)), coll, smooth=False); tk.location = base   # flat faces show the bark grooves
    _crown(name, rnd, cl, C, leaves, leaf, coll, tk, green, leaf_rgb, name)
    return tk


def bush(name, loc, w=0.45, h=0.42, n_clumps=7, leaves=55, leaf=0.028, seed=1, coll=None, green=GREEN, leaf_rgb=LEAF, mats='rk_bush'):
    """the same foliage without a trunk, for pots and beds; loc = bottom centre. Returns the clumps (parent of the leaves)."""
    rnd = random.Random(seed); coll = coll or bpy.context.scene.collection; C = Vector((0, 0, h * .48))
    co = _crown(name, rnd, _layout(rnd, C, w, h, n_clumps, (.19, .27), -.35), C, leaves, leaf, coll, None, green, leaf_rgb, mats)
    co.location = loc; return co
