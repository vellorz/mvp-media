"""food.py - a table people want to sit at: cloth, bread, cheese, soup, roast, fruit, bottle, candle, cutlery. (Q, Dec 23)

INFERRED: Rick's 4 newest videos show no laid table, only cups, a mug and a map table. The style (calm colours, one dark or bright edge on
everything, a second colour on each thing, soft wobble in the shape) is taken from those and from his props in general.
Units are metres at the characters' size; every piece stands on z = 0 at `at`. Vary seed, scale and choice in every video."""
import bpy, bmesh, math, random
from mathutils import Vector, Matrix, noise
from fittings import mat, turned, block, _link, _to

C = {'crust': (.46, .19, .045), 'crumb': (.88, .66, .34), 'cheese': (.86, .55, .08), 'rind': (.55, .10, .03), 'soup': (.62, .16, .03), 'china': (.88, .87, .82), 'blue': (.04, .12, .40), 'meat': (.42, .13, .035), 'fat': (.72, .36, .12), 'leaf': (.07, .26, .03), 'apple': (.62, .04, .025), 'grape': (.16, .02, .13), 'glass': (.03, .12, .05), 'wax': (.90, .84, .66), 'cloth': (.85, .82, .74), 'wine': (.25, .01, .02)}


def fm(k, rough=.6): m = mat('food_' + k, C[k]); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = rough; return m


def two(a, b):
    """material a that turns into the colour of b where the body is painted"""
    n = a.name + '+' + b.name; m = bpy.data.materials.get(n)
    if m: return m
    m = a.copy(); m.name = n; N, L = m.node_tree.nodes, m.node_tree.links; p = N['Principled BSDF']; x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; t = N.new('ShaderNodeAttribute'); t.attribute_name = 'two'; r = N.new('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; r.inputs[1].default_value = .35; r.inputs[2].default_value = .65; L.new(t.outputs['Fac'], r.inputs[0]); L.new(r.outputs[0], x.inputs[0])
    for k, q in ((6, a), (7, b)): x.inputs[k].default_value = q.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value
    L.new(x.outputs[2], p.inputs['Base Color']); return m


ramp = lambda v, w: min(1, max(0, .5 + v / w))      # soft step: 0 below -w/2, 1 above w/2


def blob(size, m, at=(0, 0, 0), par=None, wob=.06, seed=0, freq=2.2, shape=None, paint=None, sub=4, rot=0, name='food'):
    """soft round body; shape(n) -> factor along the direction n; paint(n) -> 0..1 blends to the second colour"""
    ms = [m] if not isinstance(m, (list, tuple)) else [two(*m)]; bm = bmesh.new(); la = bm.verts.layers.float.new('two'); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1); N = {}
    for v in bm.verts: n = v.co.normalized(); N[v] = n; k = 1 + wob * noise.noise(n * freq + Vector((seed * 3.7, 0, 0))); k *= shape(n) if shape else 1; v.co = Vector((n.x * size[0] * k, n.y * size[1] * k, n.z * size[2] * k))
    if paint:
        for v in bm.verts: v[la] = float(paint(N[v]))
    lo = min(v.co.z for v in bm.verts)
    for v in bm.verts: v.co.z -= lo
    o = _link(name, bm, ms[0], par, Matrix.Translation(Vector(at)) @ Matrix.Rotation(rot, 4, 'Z'), 0, True); return o


def cloth(w, d, drop=.30, at=(0, 0, 0), m=None, trim=None, seed=0):
    """table cloth with hanging folds and a coloured border; top at z of `at`"""
    m = m or fm('cloth', .85); trim = trim or fm('blue', .8); nx, ny = 120, 90; bm = bmesh.new(); W, D = w + 2 * drop, d + 2 * drop; V = []
    for j in range(ny + 1):
        for i in range(nx + 1):
            x, y = W * (i / nx - .5), D * (j / ny - .5); ox, oy = max(0, abs(x) - w / 2), max(0, abs(y) - d / 2); o = math.hypot(ox, oy) if ox and oy else ox + oy; sag = min(o, drop * 1.12); f = .032 * min(1, o / .12) * math.sin((y if ox > oy else x) * 21 + 2.2 * noise.noise(Vector((x * 2, y * 2, seed)))); px, py = math.copysign(min(abs(x), w / 2), x), math.copysign(min(abs(y), d / 2), y); out = .02 + f + .10 * o
            if ox or oy: a = Vector((math.copysign(ox, x), math.copysign(oy, y))).normalized(); px += a.x * out; py += a.y * out
            V.append(bm.verts.new((px, py, .004 - sag)))
    for j in range(ny):
        for i in range(nx):
            k = j * (nx + 1) + i; f = bm.faces.new((V[k], V[k + 1], V[k + nx + 2], V[k + nx + 1])); x, y = W * ((i + .5) / nx - .5), D * ((j + .5) / ny - .5); e = min(W / 2 - abs(x), D / 2 - abs(y)); f.material_index = int(.03 < e < .065)
    o = _link('food_cloth', bm, m, None, Matrix.Translation(Vector(at)), 0, True); o.data.materials.append(trim); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .006; return o


def plate(at, r=.13, par=None): turned([(r * .55, 0), (r * .62, .006), (r, .020), (r * 1.01, .026), (r * .70, .016), (.001, .013)], fm('china', .2), at, (0, 0, 1), par, 40, 'food_plate'); return turned([(r * .985, .0255), (r * .985, .0285), (r * .90, .0245), (r * .90, .021)], fm('blue', .3), at, (0, 0, 1), par, 40, 'food_rim', True)


def loaf(at, l=.34, rot=0, seed=0, cuts=4):
    """bread with slashes that show the light crumb"""
    def cut(n): x = n.x * (cuts + .2) * .62 + n.y * .35; return min(ramp(n.z - .30, .1), ramp(.82 - abs(n.x), .06), ramp(.16 - abs(x - round(x)), .10), ramp(.62 - abs(n.y), .1))
    return blob((l / 2, l * .20, l * .17), [fm('crust', .55), fm('crumb', .8)], at, None, .09, seed, 2.5, lambda n: 1 + .05 * cut(n), cut, 6, rot, 'food_loaf')


def slices(at, rot=0, n=3, s=.075, seed=0):
    R = random.Random(seed)
    for i in range(n): M = Matrix.Translation(Vector(at)) @ Matrix.Rotation(rot, 4, 'Z') @ Matrix.Translation((i * .042, R.uniform(-.008, .008), .016 + i * .008)) @ Matrix.Rotation(.24, 4, 'Y'); [turned([(s * q, a), (s * q, b)], fm(k, .7), (0, 0, 0), (0, 0, 1), None, 26, 'food_slice').__setattr__('matrix_basis', M) for k, q, a, b in (('crust', 1, 0, .018), ('crumb', .90, -.001, .0195))]


def cheese(at, r=.13, h=.085, gap=.9, rot=0):
    """wheel with a wedge cut out; red rind, yellow inside with holes"""
    seg = 40; A = [rot + gap + (6.28319 - gap) * i / seg for i in range(seg + 1)]; bm = bmesh.new(); lo, hi = [bm.verts.new((r * math.cos(a), r * math.sin(a), 0)) for a in A], [bm.verts.new((r * math.cos(a), r * math.sin(a), h)) for a in A]; c0, c1 = bm.verts.new((0, 0, 0)), bm.verts.new((0, 0, h))
    for i in range(seg): bm.faces.new((lo[i], lo[i + 1], hi[i + 1], hi[i])); bm.faces.new((c1, hi[i], hi[i + 1])); bm.faces.new((c0, lo[i + 1], lo[i]))
    for x in ((c0, lo[0], hi[0], c1), (c0, c1, hi[-1], lo[-1])): bm.faces.new(x).material_index = 1
    o = _link('food_cheese', bm, fm('rind', .45), None, Matrix.Translation(Vector(at)), 0, True); o.data.materials.append(fm('cheese', .5))
    for a, s in ((A[0], 1), (A[-1], -1)):
        for q, z, k in ((.35, .35, .010), (.62, .62, .014), (.80, .28, .009), (.5, .80, .008)): d = Vector((math.cos(a), math.sin(a), 0)); nrm = Vector((math.sin(a), -math.cos(a), 0)) * s; turned([(k, 0), (.001, .0012)], mat('food_hole', (.46, .24, .02)), Vector(at) + d * r * q + Vector((0, 0, h * z)), nrm, None, 14, 'food_hole')
    m2 = Matrix.Rotation(rot + gap * .35, 4, 'Z'); bm = bmesh.new(); g = gap * .55; P = [(0, 0)] + [(r * math.cos(g * (i / 6 - .5)), r * math.sin(g * (i / 6 - .5))) for i in range(7)]; a_, b_ = [bm.verts.new((x, y, 0)) for x, y in P], [bm.verts.new((x, y, h)) for x, y in P]; bm.faces.new(b_); bm.faces.new(a_[::-1])
    for i in range(len(P)): f = bm.faces.new((a_[i], a_[(i + 1) % len(P)], b_[(i + 1) % len(P)], b_[i])); f.material_index = int(i in (0, len(P) - 1))
    w = _link('food_wedge', bm, fm('rind', .45), None, Matrix.Translation(Vector(at)) @ m2 @ Matrix.Translation((r * .55, 0, 0)), 0, False); w.data.materials.append(fm('cheese', .5)); return o


def soup(at, r=.095):
    turned([(r * .45, 0), (r * .5, .012), (r * .85, .040), (r, .075), (r * 1.04, .078), (r * .95, .072), (r * .80, .042), (.001, .030)], fm('china', .2), at, (0, 0, 1), None, 40, 'food_bowl'); turned([(r * 1.035, .070), (r * 1.05, .077), (r * 1.0, .081), (r * .97, .077)], fm('blue', .3), at, (0, 0, 1), None, 40, 'food_rim', True); turned([(r * .93, .058), (r * .93, .0655), (.001, .067)], fm('soup', .18), at, (0, 0, 1), None, 32, 'food_soup'); R = random.Random(int(r * 1e4))
    for i in range(9): a, q = R.uniform(0, 6.28), R.uniform(.1, .72) * r; block((.020, .015, .012), fm('crumb' if i % 3 else 'leaf'), Vector(at) + Vector((q * math.cos(a), q * math.sin(a), .068)), None, Matrix.Rotation(R.uniform(0, 3), 3, 'Z'), .003, name='food_bit')


def roast(at, s=1.0, rot=0):
    """bird on a plate: shining brown skin with a lighter breast, legs with white bones, herbs and potatoes round it"""
    plate(at, .19 * s); B = Vector(at) + Vector((0, 0, .022)); M = Matrix.Rotation(rot, 4, 'Z'); blob((.125 * s, .088 * s, .075 * s), [fm('meat', .25), fm('fat', .25)], B, None, .05, 1, 2, lambda n: 1 + .10 * max(0, n.x) - .06 * max(0, 1 - abs(n.y) * 9) * max(0, n.z), lambda n: min(ramp(n.z - .55, .5), ramp(n.x + .35, .4)), 5, rot, 'food_bird')
    for q in (-1, 1): p = B + (M @ Vector((-.055 * s, q * .066 * s, .052 * s))); d = M @ Vector((-.82, q * .30, .50)); turned([(.001, -.035 * s), (.034 * s, -.015 * s), (.040 * s, .010 * s), (.028 * s, .050 * s), (.013 * s, .085 * s)], fm('meat', .25), p, d, None, 20, 'food_leg'); turned([(.008 * s, .08 * s), (.008 * s, .112 * s), (.016 * s, .118 * s), (.014 * s, .130 * s), (.001, .132 * s)], fm('china', .5), p, d, None, 14, 'food_bone'); blob((.045 * s, .018 * s, .030 * s), fm('meat', .25), B + (M @ Vector((.035 * s, q * .088 * s, .03 * s))), None, .1, 3, 2, rot=rot + q * .3)
    R = random.Random(5)
    for i in range(11): a = 6.283 * i / 11 + R.uniform(-.1, .1); p = Vector(at) + Vector((.148 * s * math.cos(a), .148 * s * math.sin(a), .017)); blob((.027 * s, .021 * s, .019 * s), fm('crumb', .4), p, None, .12, i, 2, rot=a) if i % 3 else [turned([(.001, 0), (.013 * s, .02 * s), (.001, .058 * s)], fm('leaf'), p + Vector((0, 0, .006)), (math.cos(a + k * .8 - .8), math.sin(a + k * .8 - .8), .55), None, 8, 'food_leaf') for k in range(3)]


def fruit(at, r=.12, seed=0):
    """footed bowl with apples and grapes that hang over the edge"""
    b = mat('brass'); turned([(r * .5, 0), (r * .48, .012), (r * .12, .03), (r * .12, .06), (r * .6, .085), (r, .125), (r * 1.03, .13), (r * .92, .12), (.001, .10)], b, at, (0, 0, 1), None, 36, 'food_dish'); R = random.Random(seed); A = Vector(at)
    for i in range(6): a = 6.283 * i / 5; q = 0 if i == 5 else r * .58; p = A + Vector((q * math.cos(a), q * math.sin(a), .115 + (.055 if i == 5 else 0))); blob((.043, .043, .040), [fm('apple', .22), mat('food_apple2', (.75, .42, .05))], p, None, .05, i, 1.6, lambda n: 1 - .28 * max(0, n.z - .82) * 5, lambda n, s=i: ramp(noise.noise(Vector((n.x * 1.3, n.y * 1.3, n.z * .4 + s * 5.1))) - .15, .5) * .8, 4, name='food_apple'); turned([(.003, 0), (.0035, .028)], mat('wood'), p + Vector((0, 0, .070)), (.25, .1, 1), None, 8, 'food_stalk')
    a0 = -1.2
    for i in range(26): t = i / 26; w = .030 * (1 - t * .65); p = A + Vector((math.cos(a0) * r * (.80 + .42 * min(1, t * 2)), math.sin(a0) * r * (.80 + .42 * min(1, t * 2)), .155 - .12 * t)) + Vector((R.gauss(0, w), R.gauss(0, w * .7), R.gauss(0, .008))); blob((.0135,) * 3, fm('grape', .2), p, None, 0, i, sub=2, name='food_grape')


def bottle(at, h=.32, m=None, text=True):
    r = h * .125; turned([(r * .9, 0), (r, .01), (r, h * .58), (r * .85, h * .66), (r * .36, h * .76), (r * .34, h * .93), (r * .44, h * .935), (r * .44, h * .965), (r * .30, h * .97)], m or fm('glass', .08), at, (0, 0, 1), None, 32, 'food_bottle'); turned([(r * .25, h * .96), (r * .27, h * 1.02), (.001, h * 1.021)], mat('pale'), at, (0, 0, 1), None, 16, 'food_cork'); turned([(r * 1.012, h * .20), (r * 1.012, h * .48)], fm('wax', .8), at, (0, 0, 1), None, 32, 'food_label') if text else None; [turned([(r * 1.022, z), (r * 1.022, z + h * .018)], fm('rind'), at, (0, 0, 1), None, 32, 'food_labelrim') for z in (h * .22, h * .44)] if text else None


def glass(at, h=.15, full=True):
    m = bpy.data.materials.get('food_clear')
    if not m: m = bpy.data.materials.new('food_clear'); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (.85, .92, .95, 1); p.inputs['Alpha'].default_value = .30; p.inputs['Roughness'].default_value = .03
    turned([(h * .24, 0), (h * .24, .004), (h * .03, .012), (h * .03, h * .42), (h * .20, h * .55), (h * .25, h * .75), (h * .22, h), (h * .21, h), (h * .235, h * .75), (h * .18, h * .56), (.001, h * .46)], m, at, (0, 0, 1), None, 32, 'food_glass'); turned([(.001, h * .47), (h * .17, h * .565), (h * .225, h * .74), (.001, h * .745)], fm('wine', .1), at, (0, 0, 1), None, 32, 'food_wine') if full else None


def candle(at, h=.24, watt=3.0):
    """brass holder, wax with drips, flame that lights the table"""
    b = mat('brass'); turned([(.055, 0), (.06, .008), (.02, .022), (.014, .05), (.024, .06), (.014, .075), (.014, h * .45), (.034, h * .47), (.036, h * .50), (.018, h * .50)], b, at, (0, 0, 1), None, 30, 'food_holder'); turned([(.014, h * .49), (.014, h * .98), (.010, h), (.001, h * .99)], fm('wax', .5), at, (0, 0, 1), None, 20, 'food_candle'); A = Vector(at)
    for a, l in ((.4, .05), (2.1, .03), (4.4, .065)): turned([(.001, 0), (.0045, .006), (.003, l), (.001, l + .003)], fm('wax', .5), A + Vector((.0135 * math.cos(a), .0135 * math.sin(a), h * .985 - l)), (0, 0, 1), None, 8, 'food_drip')
    e = bpy.data.materials.get('food_flame')
    if not e: e = bpy.data.materials.new('food_flame'); e.use_nodes = True; p = e.node_tree.nodes['Principled BSDF']; p.inputs['Emission Color'].default_value = (1, .62, .18, 1); p.inputs['Emission Strength'].default_value = 5
    f = turned([(.001, 0), (.009, .012), (.0075, .024), (.001, .052)], e, A + Vector((0, 0, h * 1.0)), (0, 0, 1), None, 14, 'food_flame'); f.visible_shadow = False; l = bpy.data.lights.new('candle', 'POINT'); l.energy = watt; l.color = (1, .62, .28); l.shadow_soft_size = .02; o = bpy.data.objects.new('candle', l); bpy.context.scene.collection.objects.link(o); o.location = A + Vector((0, 0, h + .05)); return o


def cutlery(at, rot=0, s=1.0):
    """fork left, knife right of a plate"""
    M = Matrix.Translation(Vector(at)) @ Matrix.Rotation(rot, 4, 'Z'); st = mat('steel'); wd = mat('wood')
    def p(size, loc, m): o = block(size, m, (0, 0, 0), None, None, .002, name='food_cutlery'); o.matrix_basis = M @ Matrix.Translation(Vector(loc) * s); o.scale = (s,) * 3
    p((.016, .095, .010), (-.165, -.05, .006), wd); p((.008, .05, .005), (-.165, .015, .006), st); p((.028, .012, .005), (-.165, .042, .006), st); [p((.004, .045, .004), (-.165 + q, .068, .006), st) for q in (-.011, -.0037, .0037, .011)]; p((.016, .095, .010), (.165, -.05, .006), wd); p((.020, .125, .003), (.167, .055, .006), st)
