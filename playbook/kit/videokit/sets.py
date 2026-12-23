"""sets.py (videokit): small building blocks for the painted 3D sets, on top of the shared set kit (mockrun-sets: mats, rick_tree, envfx).
Everything returns the object it made; nothing is hidden behind names, so a scene script reads like a prop list. Metres, z up, camera looks along +y."""
import bpy, bmesh, math, os, random, sys
from mathutils import Vector, Matrix
OC = os.environ.get('SETKIT', '/home/user/w/oc/mockrun-sets')
for p in (OC, OC + '/kit'):
    if p not in sys.path: sys.path.insert(0, p)
import mats, rick_tree, rickset, envfx
from rig import noshadow, put, fcs, keyxyz, track, flatmat
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'


def link(o, c=None): (c or bpy.context.scene.collection).objects.link(o); return o


def obj(name, bm, mat, loc=(0, 0, 0), rot=(0, 0, 0), par=None, smooth=None, bev=0.0):
    me = bpy.data.meshes.new(name); bm.normal_update(); bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new(name, me)); o.location = loc; o.rotation_euler = rot; o.parent = par
    for m in mat if isinstance(mat, (list, tuple)) else [mat]: me.materials.append(m)
    if smooth is not None:
        for f in me.polygons: f.use_smooth = True
        me.set_sharp_from_angle(angle=math.radians(smooth))
    if bev: b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 2; b.limit_method = 'ANGLE'
    return o


def box(size, mat, loc=(0, 0, 0), rot=(0, 0, 0), par=None, bev=.008, name='box', base=True):
    """loc = centre of the bottom face (base=True) or the middle"""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = Vector((v.co.x * size[0], v.co.y * size[1], (v.co.z + (.5 if base else 0)) * size[2]))
    return obj(name, bm, mat, loc, rot, par, bev=bev)


def lathe(prof, mat, loc=(0, 0, 0), rot=(0, 0, 0), par=None, seg=32, name='lathe', smooth=40):
    """prof = [(radius, z), ...] bottom to top"""
    bm = bmesh.new(); rings = [[bm.verts.new((r * math.cos(6.28318 * i / seg), r * math.sin(6.28318 * i / seg), z)) for i in range(seg)] if r > 1e-5 else [bm.verts.new((0, 0, z))] for r, z in prof]
    for a, b in zip(rings, rings[1:]):
        for i in range(seg):
            j = (i + 1) % seg; q = [a[i % len(a)], a[j % len(a)], b[j % len(b)], b[i % len(b)]]; q = [v for k, v in enumerate(q) if v not in q[:k]]
            if len(q) > 2: bm.faces.new(q)
    for r in (rings[0], rings[-1]) if tuple(prof[0]) != tuple(prof[-1]) else ():
        if len(r) > 1: bm.faces.new(r if r is rings[-1] else r[::-1])
    return obj(name, bm, mat, loc, rot, par, smooth)


def cyl(r, h, mat, loc=(0, 0, 0), rot=(0, 0, 0), par=None, seg=24, name='cyl', r2=None): return lathe([(r, 0), (r if r2 is None else r2, h)], mat, loc, rot, par, seg, name)


def tube(pts, r, mat, par=None, name='tube', closed=False, order=3, res=6):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 3; cu.use_fill_caps = True; cu.resolution_u = res; sp = cu.splines.new('NURBS' if order > 2 else 'POLY'); sp.points.add(len(pts) - 1)
    for p, q in zip(sp.points, pts): p.co = (*q, 1)
    if order > 2: sp.order_u = min(order, len(pts)); sp.use_endpoint_u = not closed
    sp.use_cyclic_u = closed; cu.materials.append(mat); o = link(bpy.data.objects.new(name, cu)); o.parent = par; return o


def rope_anim(o, fn, a, b):
    """key the points of a tube: fn(f) -> list of points"""
    cu = o.data; act = bpy.data.actions.new(o.name + 'p'); cu.animation_data_create().action = act; P = {f: fn(f) for f in range(a, b)}
    for j in range(len(P[a])):
        for c in range(3): put(act.fcurves.new(f'splines[0].points[{j}].co', index=c), {f: P[f][j][c] for f in P})


def empty(name, loc=(0, 0, 0), par=None): o = link(bpy.data.objects.new(name, None)); o.location = loc; o.parent = par; o.empty_display_size = .1; return o


def text(s, size, mat, loc, rot=(math.pi / 2, 0, 0), par=None, depth=.004, maxw=None, font=FONT, fill=None):
    """lettering. fill=(width, height) of the free face of the sign: the word is grown until it fills 88 % of the width or 74 % of the height, and stretched up to a third in the other direction (owner, Dec 23: text fills its sign)"""
    cu = bpy.data.curves.new('t', 'FONT'); cu.body = s; cu.size = size; cu.extrude = depth; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.font = bpy.data.fonts.load(font, check_existing=True); cu.materials.append(mat); o = link(bpy.data.objects.new('text', cu)); o.location = loc; o.rotation_euler = rot; o.parent = par
    if fill:
        bpy.context.view_layer.update(); P = [v for v in o.bound_box]; w = max(v[0] for v in P) - min(v[0] for v in P); h = max(v[1] for v in P) - min(v[1] for v in P); kx, ky = fill[0] * .88 / w, fill[1] * .74 / h; k = min(kx, ky); o.scale = (min(kx, k * 1.33), min(ky, k * 1.33), 1); cu.offset = 0; o['sign'] = fill; return o
    if maxw: bpy.context.view_layer.update(); w = o.dimensions.x; k = min(1, maxw / w) if w else 1; o.scale = (k,) * 3
    return o


def ground(size, mat, loc=(0, 0, 0), sub=1): bpy.ops.mesh.primitive_grid_add(x_subdivisions=sub, y_subdivisions=sub, size=1, location=loc); o = bpy.context.object; o.scale = (*size, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.data.materials.append(mat); return o


def land(w, d, h, mat, loc=(0, 0, 0), n=80, name='land'):
    """soft ground: h(x, y) -> height, in local metres"""
    bm = bmesh.new(); V = [[bm.verts.new((w * (i / n - .5), d * (j / n - .5), h(w * (i / n - .5), d * (j / n - .5)))) for i in range(n + 1)] for j in range(n + 1)]
    for j in range(n):
        for i in range(n): bm.faces.new((V[j][i], V[j][i + 1], V[j + 1][i + 1], V[j + 1][i]))
    return obj(name, bm, mat, loc, smooth=60)


def image_mat(name, path, gain=None, rough=.6, alpha=False):
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N['Principled BSDF']; t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(path, check_existing=True); t.image.pack(); L.new(t.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = rough; p.inputs['Specular IOR Level'].default_value = .2
    if alpha: L.new(t.outputs[1], p.inputs['Alpha'])
    if gain: L.new(t.outputs[0], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = gain
    return m


def panel(w, h, mat, loc=(0, 0, 0), rot=(0, 0, 0), par=None, name='panel'):
    """upright picture plane, centre at loc, facing -y"""
    bm = bmesh.new(); uv = bm.loops.layers.uv.new(); f = bm.faces.new([bm.verts.new(v) for v in ((-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2))])
    for l, q in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[uv].uv = q
    return obj(name, bm, mat, loc, rot, par)


def stripes(name, cols, n, axis='ANGLE', rough=.75, bump=0.0, scale=1.0):
    """gores of a balloon (ANGLE around z) or bands along X / Y / Z, soft lit cloth"""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N['Principled BSDF']; tc = N.new('ShaderNodeTexCoord'); s = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], s.inputs[0])
    if axis == 'ANGLE': a = N.new('ShaderNodeMath'); a.operation = 'ARCTAN2'; L.new(s.outputs[0], a.inputs[0]); L.new(s.outputs[1], a.inputs[1]); src = a.outputs[0]; k = n / 6.283185
    else: src = s.outputs[axis]; k = n
    q = N.new('ShaderNodeMath'); q.operation = 'MULTIPLY_ADD'; q.inputs[1].default_value = k; q.inputs[2].default_value = 100.0; L.new(src, q.inputs[0]); f = N.new('ShaderNodeMath'); f.operation = 'FLOORED_MODULO'; f.inputs[1].default_value = len(cols); L.new(q.outputs[0], f.inputs[0])
    r = N.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'; dv = N.new('ShaderNodeMath'); dv.operation = 'DIVIDE'; dv.inputs[1].default_value = len(cols); L.new(f.outputs[0], dv.inputs[0]); L.new(dv.outputs[0], r.inputs[0]); e = r.color_ramp.elements
    while len(e) < len(cols): e.new(.5)
    for i, c in enumerate(cols): e[i].position = i / len(cols); e[i].color = (*c, 1)
    fr = N.new('ShaderNodeMath'); fr.operation = 'FRACT'; L.new(q.outputs[0], fr.inputs[0]); pp = N.new('ShaderNodeMath'); pp.operation = 'PINGPONG'; pp.inputs[1].default_value = .5; L.new(fr.outputs[0], pp.inputs[0]); mr = N.new('ShaderNodeMapRange'); mr.inputs[2].default_value = .10; mr.inputs[3].default_value = .62; L.new(pp.outputs[0], mr.inputs[0])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1; L.new(r.outputs[0], mx.inputs[6]); L.new(mr.outputs[0], mx.inputs[7]); L.new(mx.outputs[2], p.inputs['Base Color']); p.inputs['Roughness'].default_value = rough
    if bump: b = N.new('ShaderNodeBump'); b.inputs[0].default_value = bump; b.inputs[1].default_value = .1; L.new(pp.outputs[0], b.inputs['Height']); L.new(b.outputs[0], p.inputs['Normal'])
    return m


def wicker(name='vk_wicker', rgb=(.42, .23, .09)):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N['Principled BSDF']; tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); L.new(tc.outputs['UV'], mp.inputs[0]); b = N.new('ShaderNodeTexBrick'); b.offset = .5; b.inputs['Scale'].default_value = 1
    b.inputs['Brick Width'].default_value = .105; b.inputs['Row Height'].default_value = .019; b.inputs['Mortar Size'].default_value = .0035; b.inputs['Mortar Smooth'].default_value = .8; b.inputs['Color1'].default_value = (*rgb, 1); b.inputs['Color2'].default_value = (*[c * .68 for c in rgb], 1); b.inputs['Mortar'].default_value = (*[c * .16 for c in rgb], 1); L.new(mp.outputs[0], b.inputs[0]); L.new(b.outputs[0], p.inputs['Base Color'])
    bp = N.new('ShaderNodeBump'); bp.invert = True; bp.inputs[0].default_value = .8; bp.inputs[1].default_value = .01; L.new(b.outputs[1], bp.inputs['Height']); L.new(bp.outputs[0], p.inputs['Normal']); p.inputs['Roughness'].default_value = .7; return m


def basket(par=None, w=1.25, d=.80, h=.56):
    """open wicker basket, floor at z = 0 of the parent; returns its parts"""
    m = wicker(); O = []; n = 40
    def ring(z, g=0.0): return [Vector((math.copysign(abs(math.cos(t)) ** .45, math.cos(t)) * (w / 2 + g), math.copysign(abs(math.sin(t)) ** .45, math.sin(t)) * (d / 2 + g), z)) for t in (6.28318 * i / n for i in range(n))]
    for g, nm in ((0, 'out'), (-.035, 'in')):
        bm = bmesh.new(); uv = bm.loops.layers.uv.new(); a, b = [bm.verts.new(v) for v in ring(0, g - .03)], [bm.verts.new(v) for v in ring(h, g)]; u = [0.0]
        for i in range(n): u.append(u[-1] + (b[(i + 1) % n].co - b[i].co).length)
        for i in range(n):
            f = bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
            for l, q in zip(f.loops, ((u[i], 0), (u[i + 1], 0), (u[i + 1], h), (u[i], h))): l[uv].uv = q
        O.append(obj('basket_' + nm, bm, m, par=par, smooth=50))
    bm = bmesh.new(); bm.faces.new([bm.verts.new(v) for v in ring(.02, -.03)]); O.append(obj('basket_floor', bm, m, par=par)); rim = mats.flat('vk_rim', (.20, .085, .03), .6)
    O += [tube(ring(h, -.015), .030, rim, par, 'basket_rim', True), tube(ring(.03, -.02), .024, rim, par, 'basket_foot', True)]
    c = lambda sx, z: Vector((sx * .855 * (w / 2), -.855 * (d / 2), z)) if sx else Vector((0, -d / 2, z)); O += [tube([c(sx, .03), c(sx, h)], .016, rim, par, 'basket_post', order=2) for sx in (-1, 0, 1)]; return O


def balloon(par, R=3.0, z=6.4, cols=((.86, .78, .58), (.74, .10, .06)), gores=24, w=1.25, d=.80, h=.56):
    """gas balloon: envelope, net, hoop, ropes down to the basket corners. Moves with par (basket floor)"""
    pr = []; n = 26
    for i in range(n + 1):
        t = math.pi * i / n; r = R * math.sin(t); y = -R * math.cos(t); k = max(0, -y / R); y -= k ** 2 * R * .28; r *= 1 - .10 * k; pr.append((max(r, .16 if i == 0 else 0.0), y))
    env = lathe(pr, stripes('vk_gores', cols, gores, bump=.5), (0, 0, z), par=par, seg=72, name='envelope', smooth=80); net = mats.flat('vk_net', (.24, .16, .08), .9); O = [env]
    at = lambda q, a: Vector((q[0] * 1.004 * math.cos(a), q[0] * 1.004 * math.sin(a), z + q[1])); hoop = 2.05; H = [Vector((.42 * math.cos(6.28318 * i / 16), .42 * math.sin(6.28318 * i / 16), hoop)) for i in range(16)]
    for i in range(12): a = 6.28318 * i / 12 + .13; O.append(tube([at(q, a) for q in pr[n::-1] if q[1] > -R * .80] + [Vector((.42 * math.cos(a), .42 * math.sin(a), hoop))], .012, net, par, 'net', order=3))
    for k in (13, 17, 21): O.append(tube([at(pr[k], 6.28318 * i / 40) for i in range(40)], .010 if k != 13 else .022, net, par, 'net', True))
    O.append(tube(H, .035, mats.flat('vk_rim', (.20, .085, .03), .6), par, 'hoop', True)); O.append(lathe([(.16, 0), (.13, -.0), (.12, .55)], mats.cloth('vk_neck', (.70, .62, .44)), (0, 0, z - R * 1.28 - .5), par=par, name='neck', seg=20))
    for sx in (-1, 1):
        for sy in (-1, 1): O.append(tube([Vector((sx * (w / 2 - .06), sy * (d / 2 - .05), h)), Vector((sx * .33, sy * .27, hoop))], .013, net, par, 'stay', order=2))
    return O


def crate(size, loc, rz=0.0, par=None, label=None, rgb=(.44, .25, .10)):
    """boarded box with a frame; loc = middle of the bottom"""
    e = empty('crate', loc, par); e.rotation_euler = (0, 0, rz); w, d, h = size; m = mats.planks('vk_crate', rgb, .11, 'Z'); f = mats.flat('vk_crframe', tuple(c * 1.25 for c in rgb), .7); t = .035; box((w - .02, d - .02, h - .01), m, (0, 0, .005), par=e, name='crate_core')
    for sy in (-1, 1):
        for z in (t / 2, h - t / 2): box((w + .012, t * .7, t * 1.4), f, (0, sy * (d / 2 - .004), z - t * .7), par=e, bev=.004)
        for sx in (-1, 1): box((t * 1.4, t * .7 + .004, h), f, (sx * (w / 2 - .012), sy * (d / 2 - .002), 0), par=e, bev=.004)
    for sx in (-1, 1):
        for z in (t / 2, h - t / 2): box((t * .7, d - .03, t * 1.3), f, (sx * (w / 2 - .002), 0, z - t * .66), par=e, bev=.004)
    if label: text(label, h * .30, mats.flat('vk_stencil', (.05, .03, .02), .9), (0, -d / 2 - .001, h * .5), par=e, depth=.001, maxw=w * .72)
    return e


def lamp_post(loc, h=2.7, lit=True, watt=60, col=(1, .62, .25)):
    ir = mats.flat('vk_iron', (.045, .055, .055), .5, .3); e = empty('lamp', loc); lathe([(.13, 0), (.13, .10), (.09, .14), (.07, .32), (.04, .40), (.032, h - .1), (.07, h - .06), (.07, h)], ir, par=e, seg=20, name='lpost'); g = mats.emit('vk_lampglass', (1, .66, .28), 5.0 if lit else .2)
    q = lathe([(.075, h), (.13, h + .30), (0, h + .30)], g, par=e, seg=4, name='lglass', smooth=10); q.visible_shadow = False; lathe([(.165, h + .30), (.05, h + .42), (.02, h + .50), (0, h + .50)], ir, par=e, seg=4, name='lcap', smooth=10)
    for i in range(4): a = math.pi / 2 * i; tube([Vector((.078 * math.cos(a), .078 * math.sin(a), h)), Vector((.135 * math.cos(a), .135 * math.sin(a), h + .30))], .009, ir, e, order=2)
    if lit: l = bpy.data.lights.new('lamp', 'POINT'); l.energy = watt; l.color = col; l.shadow_soft_size = .10; o = link(bpy.data.objects.new('lamp', l)); o.parent = e; o.location = (0, 0, h + .18)
    return e


def sun(d, energy=4.0, col=(1, .93, .80), angle=.02): l = bpy.data.lights.new('sun', 'SUN'); l.energy = energy; l.color = col; l.angle = angle; o = link(bpy.data.objects.new('sun', l)); o.rotation_euler = Vector(d).to_track_quat('Z', 'Y').to_euler(); return o


def sky(zen, hor, strength=1.0, glow=None, fill=None, fill_strength=.5):
    """gradient sky for the lens; optional even fill light in another colour for the scene"""
    w = rickset.sky_grad(zen, hor, strength, sun_glow=glow)
    if fill:
        N, L = w.node_tree.nodes, w.node_tree.links; out = next(n for n in N if n.type == 'OUTPUT_WORLD'); s = out.inputs[0].links[0].from_socket; b = N.new('ShaderNodeBackground'); b.inputs[0].default_value = (*fill, 1); b.inputs[1].default_value = fill_strength; lp = N.new('ShaderNodeLightPath'); mx = N.new('ShaderNodeMixShader'); L.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); L.new(b.outputs[0], mx.inputs[1]); L.new(s, mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0])
    return w


def cloud(loc, size=40, seed=1, lit=(1, 1, 1), shade=(.55, .62, .75), emit=.25, n=16, flat=.5): return rickset.stylised_cloud(loc, size, n, seed, flat, rickset.puff_mat(f'puff{lit}{shade}{emit}', lit, shade, emit))


def arcade(x0, x1, y, wall, trim, z1=5.5, bays=5, glow=(1, .50, .17), lit=.55, door=None):
    """long wall with arched windows set back in it, base course, cornice; faces -y"""
    w = (x1 - x0) / bays; aw = w * .52; hh = z1 * .50; sill = 1.0; n = 14; gl = mats.emit('vk_winglow', glow, lit); fr = mats.flat('vk_winframe', (.05, .10, .08), .5)
    for b in range(bays):
        cx = x0 + w * (b + .5); s = 0.0 if door == b else sill; bm = bmesh.new(); arc = [Vector((aw / 2 * math.cos(math.pi * i / n), 0, s + hh + aw / 2 * math.sin(math.pi * i / n))) for i in range(n + 1)]; top = [Vector((w / 2 - w * i / n, 0, z1)) for i in range(n + 1)]
        F = [[Vector((w / 2, 0, 0)), Vector((w / 2, 0, z1)), arc[0], Vector((aw / 2, 0, s)), Vector((aw / 2, 0, 0))], [Vector((-w / 2, 0, z1)), Vector((-w / 2, 0, 0)), Vector((-aw / 2, 0, 0)), Vector((-aw / 2, 0, s)), arc[-1]]] + [[top[i], top[i + 1], arc[i + 1], arc[i]] for i in range(n)]
        if s: F.append([Vector((-aw / 2, 0, 0)), Vector((aw / 2, 0, 0)), Vector((aw / 2, 0, s)), Vector((-aw / 2, 0, s))])
        for f in F: bm.faces.new([bm.verts.new(v) for v in f])
        rim = [Vector((aw / 2, 0, s))] + arc + [Vector((-aw / 2, 0, s))]
        for p, q in zip(rim, rim[1:]): bm.faces.new([bm.verts.new(v) for v in (p, q, q + Vector((0, .28, 0)), p + Vector((0, .28, 0)))])
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); obj('wall', bm, wall, (cx, y, 0)); bm = bmesh.new(); bm.faces.new([bm.verts.new(v + Vector((0, .20, 0))) for v in rim]); obj('pane', bm, gl, (cx, y, 0))
        tube([v + Vector((0, -.02, 0)) for v in rim], .075, trim, name='surround', order=2).location = (cx, y, 0)
        for dx in (-aw / 6, aw / 6): box((.035, .04, hh + aw * .42), fr, (cx + dx, y + .17, s))
        for z in (s + hh * .5, s + hh): box((aw, .04, .035), fr, (cx, y + .168, z))
        box((.42, .16, z1), trim, (cx - w / 2, y - .06, 0), name='pier')
    box((x1 - x0 + .4, .24, .45), trim, ((x0 + x1) / 2, y - .10, 0), name='plinth'); box((x1 - x0 + .6, .42, .26), trim, ((x0 + x1) / 2, y - .06, z1), name='cornice'); box((x1 - x0 + .5, .30, .5), wall, ((x0 + x1) / 2, y, z1 + .26), name='parapet')
