"""fittings.py - what makes Rick's props read as real things: a second and third material that contrasts hard, fasteners, joints. (Q, Dec 23)

Measured on 287 near or middle props of Rick: 4 clearly different colours, light-dark range 68 (ours 2 to 3 colours, 29 to 55), big ones 8 parts.
These are building pieces, not finished props: design a new prop for each story and dress it with them. bpy only. Everything returns the object.

    box = plank_box(1.2, .8, .7)                     # boards with dark gaps, posts at the corners
    for x in (-.35, .35): strap(box, x, .8, .7)      # iron strap with bolts
    wheel(.45, 12, loc=(0, .3, .45))                 # tapered spokes, hub, iron tyre with bolts"""
import bpy, bmesh, math, random
from mathutils import Vector, Matrix

PAL = {'wood': (.42, .20, .075), 'pale': (.62, .40, .19), 'iron': (.022, .024, .030), 'steel': (.42, .47, .54), 'brass': (.78, .47, .09), 'rope': (.60, .44, .22), 'red': (.55, .03, .02), 'cream': (.82, .74, .55), 'gap': (.018, .010, .006), 'rust': (.30, .09, .03)}


def mat(kind, col=None, grain=True):
    """flat-toned like Rick's: one calm colour, faint long streaks on wood, a sharp but small highlight on metal"""
    c = col or PAL[kind]; n = 'ft_%s_%s' % (kind, '_'.join('%.2f' % x for x in c)); m = bpy.data.materials.get(n)
    if m: return m
    m = bpy.data.materials.new(n); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N['Principled BSDF']; p.inputs['Base Color'].default_value = (*c, 1); metal = kind in ('iron', 'steel', 'brass'); p.inputs['Roughness'].default_value = .34 if metal else .72; p.inputs['Metallic'].default_value = .55 if kind in ('steel', 'brass') else 0; p.inputs['Specular IOR Level'].default_value = .5 if metal else .25
    if kind in ('wood', 'pale') and grain:
        g = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.6, 26, 26); t = N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 1.4; t.inputs['Detail'].default_value = 3; r = N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .36; r.color_ramp.elements[0].color = (*(x * .50 for x in c), 1); r.color_ramp.elements[1].position = .52; r.color_ramp.elements[1].color = (*c, 1)
        o = N.new('ShaderNodeObjectInfo'); h = N.new('ShaderNodeHueSaturation'); mr = N.new('ShaderNodeMapRange'); mr.inputs[3].default_value = .78; mr.inputs[4].default_value = 1.18; L.new(o.outputs['Random'], mr.inputs[0]); L.new(mr.outputs[0], h.inputs['Value']); L.new(g.outputs['Object'], mp.inputs[0]); L.new(mp.outputs[0], t.inputs[0]); L.new(t.outputs[0], r.inputs[0]); L.new(r.outputs[0], h.inputs['Color']); L.new(h.outputs[0], p.inputs['Base Color'])
    return m


def _link(name, bm, m, par=None, M=None, bev=0, smooth=False):
    me = bpy.data.meshes.new(name); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); me.materials.append(m); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.matrix_basis = M or Matrix(); o.parent = par
    if bev: b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 2; b.limit_method = 'ANGLE'
    me.polygons.foreach_set('use_smooth', [bool(smooth or bev)] * len(me.polygons))
    if smooth or bev: me.set_sharp_from_angle(angle=math.radians(40))
    return o


def _to(p, d):
    """matrix that puts local z along d at p"""
    return Matrix.Translation(Vector(p)) @ Vector(d).normalized().to_track_quat('Z', 'Y').to_matrix().to_4x4()


def block(size, m, loc=(0, 0, 0), par=None, rot=None, bev=.008, taper=1, name='ft_block'):
    """box; its long side should be local x so that wood grain runs along it. taper narrows the +x end"""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: k = taper if v.co.x > 0 else 1; v.co = Vector((v.co.x * size[0], v.co.y * size[1] * k, v.co.z * size[2] * k))
    return _link(name, bm, m, par, Matrix.Translation(Vector(loc)) @ (rot.to_4x4() if rot else Matrix()), min(bev, min(size) * .3))


def turned(prof, m, p=(0, 0, 0), d=(0, 0, 1), par=None, seg=28, name='ft_turned', ring=False):
    """lathe: [(radius, height), ...] turned round the direction d; ends are closed with a lid, ring=True joins last to first instead (a hoop)"""
    bm = bmesh.new(); R = [[bm.verts.new((r * math.cos(6.28319 * i / seg), r * math.sin(6.28319 * i / seg), h)) for i in range(seg)] for r, h in prof]
    for a, b in zip(R, R[1:] + (R[:1] if ring else [])):
        for i in range(seg): bm.faces.new((a[i], a[(i + 1) % seg], b[(i + 1) % seg], b[i]))
    for q in () if ring else (R[0], R[-1]): bm.faces.new(q)
    return _link(name, bm, m, par, _to(p, d), 0, True)


def bolts(points, normal, r=.016, m=None, par=None):
    """round heads that stand proud, each with a dark washer ring"""
    m = m or mat('steel'); k = mat('iron')
    for p in points: turned([(r * 1.5, 0), (r * 1.5, r * .22), (r * .9, r * .24)], k, p, normal, par, 12, 'ft_washer'); turned([(r, r * .1), (r * .95, r * .5), (r * .55, r * .85), (.0005, r * .95)], m, p, normal, par, 12, 'ft_bolt')


def plank_box(w, d, h, m=None, post=None, par=None, board=.13, gap=.012, lid=True, seed=0):
    """crate or chest: every side from separate boards with a dark gap, thick corner posts, rails. Stands on z = 0, open side needs lid=False"""
    m = m or mat('pale'); post = post or mat('wood'); R = random.Random(seed); e = bpy.data.objects.new('ft_box', None); bpy.context.scene.collection.objects.link(e); e.parent = par; block((w - .05, d - .05, h - .05), mat('gap'), (0, 0, h / 2), e, bev=0, name='ft_dark') if lid else None
    n = max(2, round((h - .02) / board)); b = (h - .02) / n; ry = Matrix.Rotation(math.pi / 2, 3, 'Z')
    for k in range(n):
        z = .01 + b * (k + .5)
        for s in (-1, 1): block((w - .06, .024, b - gap), m, (R.uniform(-.006, .006), s * (d / 2 - .012), z), e, Matrix.Rotation(R.uniform(-.006, .006), 3, 'Y')); block((d - .06, .024, b - gap), m, (s * (w / 2 - .012), 0, z), e, ry)
    for x in (-1, 1):
        for y in (-1, 1): block((h + .03, .07, .07), post, (x * (w / 2 - .012), y * (d / 2 - .012), h / 2), e, Matrix.Rotation(-math.pi / 2, 3, 'Y'), .010)
    if lid:
        n = max(2, round(d / board)); b = d / n
        for k in range(n): block((w + .06, b - gap, .03), m, (0, -d / 2 + b * (k + .5), h + .017), e)
    return e


def strap(box, x, d, h, m=None, wide=.075, r=.017):
    """iron strap over front, top and back of a box of depth d and height h, bolted"""
    m = m or mat('iron'); t = .010; block((h + .04, wide, t), m, (x, -d / 2 - .030, h / 2 + .01), box, Matrix.Rotation(-math.pi / 2, 3, 'Y') @ Matrix.Rotation(math.pi / 2, 3, 'X'), .003); block((wide, d + .10, t), m, (x, 0, h + .040), box, bev=.003); block((h + .04, wide, t), m, (x, d / 2 + .030, h / 2 + .01), box, Matrix.Rotation(-math.pi / 2, 3, 'Y') @ Matrix.Rotation(math.pi / 2, 3, 'X'), .003)
    bolts([(x, -d / 2 - .036, z) for z in (h * .14, h * .5, h * .86)], (0, -1, 0), r, None, box); bolts([(x, y, h + .046) for y in (-d * .3, d * .3)], (0, 0, 1), r, None, box)


def corners(box, w, d, h, m=None, a=.16):
    """iron or brass plates on the 4 front corners"""
    m = m or mat('brass')
    for sx in (-1, 1):
        for z in (a * .45, h - a * .45): block((a, .012, a), m, (sx * (w / 2 - a * .40), -d / 2 - .032, z), box, bev=.004); bolts([(sx * (w / 2 - a * .40) + q * a * .3, -d / 2 - .039, z + q * a * .3) for q in (-1, 1)], (0, -1, 0), .010, mat('iron'), box)


def bands(prof_r, zs, p, d, m=None, par=None, wide=.05, out=.012):
    """rings round something turned: prof_r(z) = its radius at height z"""
    for z in zs: r = prof_r(z); turned([(r - .005, z - wide / 2), (r + out, z - wide / 2 + .006), (r + out, z + wide / 2 - .006), (r - .005, z + wide / 2)], m or mat('brass'), p, d, par, 32, 'ft_band', True)


def wheel(r=.5, spokes=12, loc=(0, 0, 0), axis=(0, 1, 0), par=None, wood=None, tyre=None, wide=.075):
    """wooden wheel: rim, iron tyre, tapered spokes, hub with cap and bolts. Centre at loc"""
    wood = wood or mat('wood'); tyre = tyre or mat('iron'); e = bpy.data.objects.new('ft_wheel', None); bpy.context.scene.collection.objects.link(e); e.parent = par; e.matrix_basis = _to(loc, axis); w = wide / 2
    for a, b, h, m in ((r * .84, r * .955, w, wood), (r * .955, r, w * 1.08, tyre)):
        bm = bmesh.new(); seg = 48; R = [[bm.verts.new((q * math.cos(6.28319 * i / seg), q * math.sin(6.28319 * i / seg), z)) for i in range(seg)] for q, z in ((a, -h), (b, -h), (b, h), (a, h))]
        for A, B in zip(R, R[1:] + R[:1]):
            for i in range(seg): bm.faces.new((A[i], A[(i + 1) % seg], B[(i + 1) % seg], B[i]))
        _link('ft_rim', bm, m, e, None, 0, True)
    for i in range(spokes): t = 6.28319 * i / spokes; block((r * .72, r * .105, wide * .62), wood, (math.cos(t) * r * .50, math.sin(t) * r * .50, 0), e, Matrix.Rotation(t, 3, 'Z'), .006, .62, 'ft_spoke')
    turned([(r * .16, -wide), (r * .20, -wide * .5), (r * .20, wide * .5), (r * .15, wide), (r * .15, wide * 1.1)], wood, (0, 0, 0), (0, 0, 1), e); [turned([(r * q, z), (r * q, z + wide * .22)], tyre, (0, 0, 0), (0, 0, 1), e) for q, z in ((.205, -wide * .72), (.205, wide * .50))]; [turned([(r * .09, 0), (r * .09, wide * .5), (r * .05, wide * .8), (.001, wide * .82)], mat('steel'), (0, 0, s * wide), (0, 0, s), e, 16) for s in (-1, 1)]
    bolts([(math.cos(6.28319 * (i + .5) / 6) * r * .90, math.sin(6.28319 * (i + .5) / 6) * r * .90, w) for i in range(6)], (0, 0, 1), r * .026, mat('steel'), e); return e


def wrap(p0, p1, r, turns=6, m=None, par=None, thick=.011):
    """cord wound round a pole or handle between p0 and p1"""
    m = m or mat('rope'); d = Vector(p1) - Vector(p0); cu = bpy.data.curves.new('ft_wrap', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = thick; cu.bevel_resolution = 2; s = cu.splines.new('POLY'); n = turns * 16; s.points.add(n)
    for i in range(n + 1): t = i / n; s.points[i].co = ((r + thick * .6) * math.cos(6.28319 * turns * t), (r + thick * .6) * math.sin(6.28319 * turns * t), d.length * t, 1)
    cu.materials.append(m); o = bpy.data.objects.new('ft_wrap', cu); bpy.context.scene.collection.objects.link(o); o.parent = par; o.matrix_basis = _to(p0, d); return o


def plate(text, size, loc, par=None, back=None, ink=None, w=None, h=None, font=None):
    """label as a plate of its own: board, rim, raised letters, 2 screws. Faces -y"""
    back = back or mat('cream'); ink = ink or mat('iron'); w = w or size * (len(text) * .72 + 1); h = h or size * 1.9; block((w + .03, .012, h + .03), mat('iron'), loc, par, bev=.004); block((w, .016, h), back, (loc[0], loc[1] - .004, loc[2]), par, bev=.004); cu = bpy.data.curves.new('ft_text', 'FONT'); cu.body = text; cu.size = size; cu.extrude = .004; cu.align_x = cu.align_y = 'CENTER'
    if font: cu.font = bpy.data.fonts.load(font, check_existing=True)
    cu.materials.append(ink); o = bpy.data.objects.new('ft_text', cu); bpy.context.scene.collection.objects.link(o); o.parent = par; o.rotation_euler = (math.pi / 2, 0, 0); o.location = (loc[0], loc[1] - .014, loc[2]); bpy.context.view_layer.update(); k = min(1, (w - .05) / max(.01, o.dimensions.x)); o.scale = (k,) * 3; bolts([(loc[0] + s * (w / 2 - .018), loc[1] - .012, loc[2]) for s in (-1, 1)], (0, -1, 0), .007, None, par); return o
