"""flora.py: field flowers with a stem, two leaves and real petals. meadow(points, size) puts one instanced mesh per colour on the ground."""
import bpy, math, random
from mathutils import Vector
from rk import paint
from sets import link

COLS = ((.80, .05, .03), (.90, .86, .74), (.92, .62, .06))


def _mesh(i, lean=.12):
    name = 'wildflower%d' % i
    if name in bpy.data.meshes: return bpy.data.meshes[name]
    V, F, M = [], [], []; H = .17
    def strip(P, w, m):
        n = len(V); V.extend([(p[0] - w, p[1], p[2]) for p in P] + [(p[0] + w, p[1], p[2]) for p in P]); k = len(P)
        for j in range(k - 1): F.append((n + j, n + k + j, n + k + j + 1, n + j + 1)); M.append(m)
    stem = [Vector((lean * H * (u / 4.) ** 2, 0, H * u / 4.)) for u in range(5)]; strip(stem, .0035, 0)
    for s in (-1, 1):
        n = len(V); V.extend([(0, 0, .045), (s * .022, -.004, .075), (s * .045, -.002, .080), (s * .020, .0, .055)]); F.append((n, n + 1, n + 2, n + 3)); M.append(0)
    c = Vector((lean * H, -.004, H)); np_ = 7 if i % 3 == 1 else 5; r = .030 if i % 3 == 1 else .027
    for k in range(np_):                                    # petals tilted toward the lens, each its own shape
        a = 6.283 * k / np_ + .3; d = Vector((math.cos(a), -.35 * math.sin(a) - .05, math.sin(a) * .92)); t = Vector((-math.sin(a), 0, math.cos(a))) * (.0125 if np_ == 5 else .0075); n = len(V)
        V.extend([tuple(c + d * .004), tuple(c + d * r * .6 + t), tuple(c + d * r + t * .55), tuple(c + d * r - t * .55), tuple(c + d * r * .6 - t)]); F.append((n, n + 1, n + 2, n + 3, n + 4)); M.append(1)
    n = len(V); V.extend([tuple(c + Vector((.0085 * math.cos(6.283 * k / 8), -.006, .0085 * math.sin(6.283 * k / 8)))) for k in range(8)]); F.append(tuple(range(n, n + 8))); M.append(2)
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V], [], F)
    me.materials.append(paint('flstem', (.13, .28, .05), 'food', src='obj')); me.materials.append(paint('flpet%d' % (i % 3), COLS[i % 3], 'food', src='obj', rough=.6)); me.materials.append(paint('fleye%d' % (i % 3), ((.05, .03, .03), (.92, .62, .08), (.45, .20, .03))[i % 3], 'food', src='obj'))
    for p, m in zip(me.polygons, M): p.material_index = m
    return me


def meadow(P, s=1.0, seed=3):
    """P = [(x, y[, z])]: flowers of three kinds, sizes and turns vary, small groups of one kind"""
    R = random.Random(seed)
    for i, p in enumerate(P):
        o = link(bpy.data.objects.new('flower', _mesh((i // 3) % 3))); o.location = (p[0], p[1], p[2] if len(p) > 2 else 0); k = s * R.uniform(.75, 1.25); o.scale = (k, k, k * R.uniform(.9, 1.25)); o.rotation_euler = (R.uniform(-.1, .1), R.uniform(-.15, .15), R.uniform(-.7, .7))


def stillwater(name, a=(.03, .13, .17), b=(.12, .33, .37), sx=.55, sy=2.6):
    """quiet water seen from the bank: long soft streaks that lie across the view, a few light glints; no wave pattern"""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m['rick_matched'] = 1; m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N['Principled BSDF']; p.inputs['Roughness'].default_value = .30; p.inputs['Specular IOR Level'].default_value = .35
    tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (sx, sy, 1); L.new(tc.outputs['Object'], mp.inputs[0]); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.0; n.inputs['Detail'].default_value = 3; n.inputs['Distortion'].default_value = .6; L.new(mp.outputs[0], n.inputs['Vector']); r = N.new('ShaderNodeValToRGB'); E = r.color_ramp.elements; E[0].position = .36; E[0].color = (*a, 1); E[1].position = .62; E[1].color = (*b, 1); g = E.new(.72); g.color = (min(1, b[0] * 3.2), min(1, b[1] * 1.9), min(1, b[2] * 1.9), 1); L.new(n.outputs[0], r.inputs[0]); L.new(r.outputs[0], p.inputs['Base Color']); return m
