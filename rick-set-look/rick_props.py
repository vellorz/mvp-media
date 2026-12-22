"""rick_props.py: hand-held and moving props in Rick's newest look (semi-real, soft bevels, no ink lines, dark seams).

  gate_lock(M, parent)      rim lock with a real keyhole + the key that fits it
  strong_box(M, parent)     oak and iron box: hollow, hinged lid, hasp, staple, padlock and its key
  oven_door(M, parent)      iron oven door hinged at the bottom, with a bar to grip
  burnt_sign(M, parent)     BURNT ON PURPOSE sign board
  spoon_case(M, parent)     wooden spoon behind glass, DO NOT TOUCH
  install_gate / install_box / install_oven    swap the old objects in a journey blend for these, keeping names and motion

M is the world matrix of the part, parent an object or None. Each builder returns {name: object}. Every part faces -Y.
Children have an identity parent inverse, so turning a pivot turns everything on it.
Moving pieces and their limits are in LIMITS; the empties called *_GRIP are where the hand holds.
"""
import bpy, bmesh, math, os
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, 'fonts', 'AlfaSlabOne-Regular.ttf')      # SIL Open Font Licence
R = math.radians

LIMITS = {
    'GATE key':  'KEY_big: origin = tip, +Z to the bow, bit on +X. Seated: tip at KEY_SEAT. Slide only with the bit down, turn only while seated; to pull it out bring the bit back down (a full turn does).',
    'BOX lid':   'lid pivot rotation X: 0 shut, down to -1.92 open',
    'BOX hasp':  'BOX_hasp_pv rotation X: 0 down over the staple, -1.5 lifted',
    'BOX lock':  'BOX_lock_swing rotation X: 0 hanging, -0.9 tipped up so the underside faces us. BOX_lock_body location Z: 0 shut, -0.018 '
                 'open; only when open may it turn on Z (0 to 1.2). BOX_key location Z: 0 seated, +0.05 out (its +Z points down, out of the lock); slide at roll 0, turn (rotation Z) 0 to 1.57 while seated. '
                 'Over a table: tip to -0.92 to slide the key, settle to -0.62 to turn it (the key then shows side-on).',
    'OVEN door': 'pivot rotation X: 0 shut, 1.3 open',
}

# ---------------------------------------------------------------- materials (all tagged, rickify leaves them alone)
def _mat(name, rgb, rough=.5, metal=0.0, vary=.10, scale=9.0, grain=None, bump=0.0, emit=0.0):
    """one calm colour with a faint broad mottle; grain=(sx,sy,sz) stretches it into wood grain"""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; m['rick_matched'] = 1
    N, L = m.node_tree.nodes, m.node_tree.links; p = N['Principled BSDF']
    tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); nz = N.new('ShaderNodeTexNoise')
    mp.inputs['Scale'].default_value = grain or (1, 1, 1); nz.inputs['Scale'].default_value = scale; nz.inputs['Detail'].default_value = 3
    L.new(tc.outputs['Object'], mp.inputs[0]); L.new(mp.outputs[0], nz.inputs['Vector'])
    r = N.new('ShaderNodeValToRGB'); a, b = r.color_ramp.elements; a.position, b.position = .32, .68
    a.color = (*[c * (1 - vary) for c in rgb], 1); b.color = (*[min(1, c * (1 + vary)) for c in rgb], 1)
    L.new(nz.outputs['Fac'], r.inputs[0]); L.new(r.outputs[0], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = rough; p.inputs['Metallic'].default_value = metal
    if bump:
        bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .002
        L.new(nz.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs[0], p.inputs['Normal'])
    if emit:     # fire only glows: lit from outside it would wash out to cream
        for k in list(p.inputs['Base Color'].links): L.remove(k)
        p.inputs['Base Color'].default_value = (0, 0, 0, 1); p.inputs['Specular IOR Level'].default_value = 0
        L.new(r.outputs[0], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = emit
    return m

def brass():   return _mat('rp_brass', (.74, .43, .09), .34, .45, .08)
def iron():    return _mat('rp_iron', (.062, .064, .070), .46, .45, .16, 14)
def steel():   return _mat('rp_steel', (.36, .37, .39), .33, .6, .08)
def oak():     return _mat('rp_oak', (.185, .080, .030), .62, 0, .34, 6, (1.4, 10, 14), .25)
def oakdark(): return _mat('rp_oakdark', (.13, .058, .026), .66, 0, .30, 6, (1.4, 10, 14), .25)
def grip():    return _mat('rp_grip', (.40, .19, .07), .5, 0, .25, 5, (1.2, 12, 12), .2)
def dark():    return _mat('rp_dark', (.006, .005, .005), .95)
def felt():    return _mat('rp_felt', (.19, .018, .020), .95, 0, .12, 30)
def cream():   return _mat('rp_cream', (.80, .62, .36), .62, 0, .05, 3)
def red():     return _mat('rp_red', (.56, .022, .025), .38, 0, .06, 4)
def ink():     return _mat('rp_ink', (.070, .035, .024), .6)
def spoonwood(): return _mat('rp_spoon', (.62, .36, .15), .5, 0, .20, 5, (9, 9, 1.0), .15)

# ---------------------------------------------------------------- geometry
def _link(o, parent, at=(0, 0, 0), rot=(0, 0, 0)):
    bpy.context.scene.collection.objects.link(o)
    if parent: o.parent = parent; o.matrix_parent_inverse = Matrix.Identity(4)
    o.location = at; o.rotation_euler = rot; return o

def _empty(name, parent, at=(0, 0, 0), rot=(0, 0, 0), size=.03):
    o = bpy.data.objects.new(name, None); o.empty_display_size = size; return _link(o, parent, at, rot)

def _root(name, M, parent):
    o = _empty(name, None)
    if parent:
        bpy.context.view_layer.update(); o.parent = parent; o.matrix_parent_inverse = Matrix.Identity(4); M = parent.matrix_world.inverted() @ M
    o.matrix_local = M; return o

def _obj(name, bm, mat, parent, at=(0, 0, 0), rot=(0, 0, 0), smooth=40):
    me = bpy.data.meshes.new(name); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); me.materials.append(mat)
    for p in me.polygons: p.use_smooth = True
    me.set_sharp_from_angle(angle=R(smooth)); return _link(bpy.data.objects.new(name, me), parent, at, rot)

def _bevel(bm, w, seg=2, angle=30):
    if w: bmesh.ops.bevel(bm, geom=[e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > R(angle)], offset=w, segments=seg, profile=.6, affect='EDGES', clamp_overlap=True)

def _box(name, lo, hi, mat, parent, bev=.003, at=(0, 0, 0)):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); lo, hi = Vector(lo), Vector(hi)
    for v in bm.verts: v.co = Vector([(lo[i] + hi[i]) / 2 + v.co[i] * (hi[i] - lo[i]) for i in range(3)])
    _bevel(bm, bev); return _obj(name, bm, mat, parent, at)

def _lathe(name, prof, mat, parent, at=(0, 0, 0), rot=(0, 0, 0), seg=28):
    """(radius, z) profile turned about Z"""
    bm = bmesh.new(); rings = []
    for r, z in prof: rings.append([bm.verts.new((0, 0, z))] if r < 1e-6 else [bm.verts.new((r * math.cos(t * math.tau / seg), r * math.sin(t * math.tau / seg), z)) for t in range(seg)])
    for a, b in zip(rings, rings[1:]):
        for i in range(seg):
            q = [a[i % len(a)], a[(i + 1) % len(a)], b[(i + 1) % len(b)], b[i % len(b)]]; q = list(dict.fromkeys(q))
            if len(q) > 2: bm.faces.new(q)
    for r in (rings[0], rings[-1]):
        if len(r) > 2: bm.faces.new(r)
    return _obj(name, bm, mat, parent, at, rot)

def _tube(name, pts, r, mat, parent, at=(0, 0, 0), rot=(0, 0, 0), closed=False, seg=14, flat=1.0):
    """round bar along a planar path; flat < 1 thins it out of the path's plane"""
    pts = [Vector(p) for p in pts]; n = len(pts); bm = bmesh.new(); rings = []
    nor = next(c for c in ((pts[i + 1] - pts[i]).cross(pts[i + 2] - pts[i + 1]) for i in range(n - 2)) if c.length > 1e-10).normalized() if n > 2 and any(((pts[i + 1] - pts[i]).cross(pts[i + 2] - pts[i + 1])).length > 1e-10 for i in range(n - 2)) else (pts[-1] - pts[0]).orthogonal().normalized()
    for i in range(n):
        d = (pts[(i + 1) % n] - pts[i - 1]) if closed else (pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]); s = d.normalized().cross(nor)
        rings.append([bm.verts.new(pts[i] + (s * math.cos(t * math.tau / seg) + nor * flat * math.sin(t * math.tau / seg)) * r) for t in range(seg)])
    for a, b in list(zip(rings, rings[1:])) + ([(rings[-1], rings[0])] if closed else []):
        for i in range(seg): bm.faces.new((a[i], a[(i + 1) % seg], b[(i + 1) % seg], b[i]))
    if not closed: bm.faces.new(rings[0]); bm.faces.new(rings[-1])
    return _obj(name, bm, mat, parent, at, rot)

def _plate(name, loops, y0, y1, mat, parent, bev=.002, at=(0, 0, 0)):
    """flat plate in the XZ plane from y0 (front) to y1 (back); loops[0] = outline, the others are real holes"""
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'
    for lp in loops:
        s = cu.splines.new('POLY'); s.points.add(len(lp) - 1); s.use_cyclic_u = True
        for q, (x, z) in zip(s.points, lp): q.co = (x, z, 0, 1)
    h = (y1 - y0) / 2; cu.bevel_depth = bev; cu.bevel_resolution = 1; cu.offset = -bev; cu.extrude = h - bev
    t = bpy.data.objects.new(name + '_t', cu); bpy.context.scene.collection.objects.link(t)
    me = bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(t); bpy.data.curves.remove(cu)
    me.transform(Matrix.Translation((0, (y0 + y1) / 2, 0)) @ Matrix.Rotation(R(90), 4, 'X'))
    bm = bmesh.new(); bm.from_mesh(me); bpy.data.meshes.remove(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    return _obj(name, bm, mat, parent, at)

def _cut(o, *tools):
    """subtract closed tool objects (deleted afterwards); mesh edited in place"""
    for t in tools:
        md = o.modifiers.new('c', 'BOOLEAN'); md.object = t; md.solver = 'EXACT'
    bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    o.modifiers.clear(); old = o.data; o.data = me; me.name = old.name; bpy.data.meshes.remove(old)
    for t in tools: bpy.data.objects.remove(t)
    while len(me.materials) > 1: me.materials.pop()
    for p in me.polygons: p.material_index = 0
    return o

def _rrect(x0, x1, z0, z1, r, n=6):
    out = []
    for cx, cz, a in ((x1 - r, z1 - r, 0), (x0 + r, z1 - r, 90), (x0 + r, z0 + r, 180), (x1 - r, z0 + r, 270)):
        out += [(cx + r * math.cos(R(a + 90 * i / n)), cz + r * math.sin(R(a + 90 * i / n))) for i in range(n + 1)]
    return out

def _keyhole(r, w, d, n=22):
    """round hole at (0,0) with a slot going down to z = -d"""
    a0 = math.asin(w / 2 / r); lp = [(r * math.sin(a0 + (math.tau - 2 * a0) * i / n), -r * math.cos(a0 + (math.tau - 2 * a0) * i / n)) for i in range(n + 1)]
    return lp + [(-w / 2, -d), (w / 2, -d)]

def _studs(name, pts, r, mat, parent, axis='Y'):
    """domed rivet heads standing on a face; axis Y = facing -Y, Z = facing up"""
    bm = bmesh.new(); seg = 12
    for p in pts:
        prof = [(1, 0), (.92, .28), (.62, .55), (0, .68)]; rg = []
        for k, h in prof:
            ring = [Vector((k * math.cos(t * math.tau / seg), k * math.sin(t * math.tau / seg), h)) * r for t in range(seg)] if k else [Vector((0, 0, h * r))]
            rg.append([bm.verts.new(Vector(p) + (Vector((v.x, -v.z, v.y)) if axis == 'Y' else v)) for v in ring])
        for a, b in zip(rg, rg[1:]):
            for i in range(seg): bm.faces.new(list(dict.fromkeys([a[i], a[(i + 1) % seg], b[(i + 1) % len(b)], b[i % len(b)]])))
    return _obj(name, bm, mat, parent)

def _key(prefix, parent, at, rot, shaft, bit_x, bit_t, bit_z, collar, bow_z, bow_r, wire, mat, names=None):
    """key: origin = tip, +Z to the bow, bit on +X. The bow lies in the bit's plane, so the turn is easy to see."""
    nm = names or (prefix, prefix + '_bit', prefix + '_bow')
    end = bow_z - bow_r + wire * .4; c = collar
    k = _lathe(nm[0], [(0, 0), (shaft * .8, 0), (shaft, shaft * .25), (shaft, c - shaft * .5), (shaft * 1.55, c), (shaft * 1.55, c + shaft * .7), (shaft * 1.05, c + shaft * 1.1), (shaft, end - shaft * 1.7),
                       (shaft * 1.45, end - shaft * 1.2), (shaft * 1.45, end - shaft * .5), (shaft * .9, end), (0, end)], mat, parent, at, rot)
    z0, z1 = bit_z; h = z1 - z0; x0 = shaft * .5; X = bit_x; n = (X - shaft) * .42     # bit with two real notches
    pr = [(x0, z0), (X, z0), (X, z0 + h * .30), (X - n, z0 + h * .30), (X - n, z0 + h * .46), (X, z0 + h * .46), (X, z1), (x0, z1)]
    b = _plate(nm[1], [pr], -bit_t / 2, bit_t / 2, mat, k, min(.0015, bit_t * .16))
    w = _tube(nm[2], [(bow_r * math.cos(t * math.tau / 40), 0, bow_z + bow_r * math.sin(t * math.tau / 40)) for t in range(40)], wire, mat, k, closed=True, flat=.75)
    return k, b, w

# ---------------------------------------------------------------- 1. gate lock and key (metres; the numbers that make them fit)
GK = dict(shaft=.0145, bit_x=.0480, bit_t=.0120, bit_z=(.006, .038), collar=.062, bow_z=.196, bow_r=.040, wire=.0105)
GH = dict(r=.0180, w=.0170, d=.0530)             # keyhole: 3.5 mm round the shaft, 2.5 mm each side of the bit, 5 mm under it
KEY_SEAT = .058                                  # how far the tip goes in; the bit is then wholly behind the 14 mm front

def gate_lock(M, parent=None, key=True):
    """origin = keyhole axis on the front of the brass plate; the case is 64 mm deep, so its back sits on the door 64 mm behind"""
    r = _root('GATE_lock', M, parent); out = {'root': r}
    W, zb, zt = .092, -.150, .170; hole = _keyhole(GH['r'], GH['w'], GH['d'])
    case = [(-W, zb + .02), (-W + .02, zb), (W - .02, zb), (W, zb + .02), (W, zt - .02), (W - .02, zt), (-W + .02, zt), (-W, zt - .02)]
    out['front'] = _plate('GATE_lockplate', [case, hole], .006, .014, iron(), r, .002)
    inner = [(x * .93, z * .95) for x, z in case]
    out['rim'] = _plate('GATE_lockrim', [[(x * .985, z * .99) for x, z in case], inner], .0135, .064, iron(), r, .001)
    out['back'] = _box('GATE_lockback', (-W * .95, .061, zb * .96), (W * .95, .0635, zt * .96), dark(), r, 0)
    arch = [(.044 * math.cos(R(a)), .028 + .044 * math.sin(R(a))) for a in range(0, 181, 12)]
    out['escutcheon'] = _plate('GATE_escutcheon', [arch + [(-.044, -.052), (-.030, -.078), (0, -.092), (.030, -.078), (.044, -.052)], _keyhole(GH['r'] + .002, GH['w'] + .004, GH['d'] + .003)], 0, .0065, brass(), r, .0022)
    _studs('GATE_lockrivets', [(sx * .070, .006, z) for sx in (-1, 1) for z in (zb + .032, .012, zt - .032)], .0115, iron(), r)
    _studs('GATE_escutcheon_pins', [(0, .0, .058), (0, .0, -.077)], .0055, brass(), r)
    out['seat'] = _empty('GATE_KEY_SEAT', r, (0, KEY_SEAT, 0), (R(90), R(90), 0))      # copy these transforms to the key for "fully in, bit down"
    if key:
        k, b, w = _key('KEY_big', r, (0, KEY_SEAT, 0), (R(90), R(90), 0), **GK, mat=brass(), names=('KEY_big', 'KEY_bit', 'KEY_bow'))
        out.update(key=k, bit=b, bow=w, grip=_empty('KEY_GRIP', k, (0, 0, GK['bow_z'])))
    return out

# ---------------------------------------------------------------- 2. strong box, hasp, padlock and key
PK = dict(shaft=.0036, bit_x=.0102, bit_t=.0040, bit_z=(.0025, .0135), collar=.0225, bow_z=.0590, bow_r=.0160, wire=.0042)
PH = dict(r=.0046, w=.0056, d=.0114)
PK_SEAT = .0205                                  # tip this far above the padlock's underside
BOX = dict(w=.36, d=.24, h=.18, lid=.03, lid_over=.005, staple_z=.135)

def strong_box(M, parent=None, lid_pv=None):
    """origin = middle of the box's floor. Same outer size as the old S2_ironbox. lid_pv: use this empty as the lid hinge (it keeps its keys)."""
    r = _root('BOX_root', M, parent); o = {'root': r}; w, d, h, T = BOX['w'] / 2, BOX['d'] / 2, BOX['h'], .016; mid = h / 2; g = .0018
    # walls: two oak boards each, a dark strip behind the gap
    o['front'] = _box('S2_ironbox', (-w, -d, 0), (w, -d + T, mid - g), oak(), r)
    _box('BOX_front2', (-w, -d, mid + g), (w, -d + T, h), oak(), r)
    for n, s in (('back', 1),):
        _box('BOX_back', (-w, d - T, 0), (w, d, h), oak(), r)
    for n, s in (('L', -1), ('R', 1)):
        for i, (a, b) in enumerate(((0, mid - g), (mid + g, h))): _box('BOX_side%s%d' % (n, i), (min(s * w, s * (w - T)), -d + T, a), (max(s * w, s * (w - T)), d - T, b), oak(), r)
    _box('BOX_gap', (-w + .004, -d + .004, .006), (w - .004, -d + T + .001, h - .006), dark(), r, 0)
    for s in (-1, 1): _box('BOX_gap%d' % s, (min(s * (w - .004), s * (w - T - .001)), -d + .01, .006), (max(s * (w - .004), s * (w - T - .001)), d - .01, h - .006), dark(), r, 0)
    q = T + .001; o['inside'] = _box('BOX_floor', (-w + q, -d + q, .010), (w - q, d - T, .016), felt(), r, 0)
    for n, a, b in (('f', (-w + q, -d + q, .016), (w - q, -d + q + .003, h - .012)), ('b', (-w + q, d - T - .003, .016), (w - q, d - T, h - .012)),
                    ('l', (-w + q, -d + q, .016), (-w + q + .003, d - T, h - .012)), ('r', (w - q - .003, -d + q, .016), (w - q, d - T, h - .012))): _box('BOX_lining_' + n, a, b, felt(), r, 0)
    # iron: two straps, a foot band, corner angles
    for i, x in enumerate((-.128, .128)):
        _box('S2_ironbox_band%d' % i, (x - .014, -d - .0045, .0), (x + .014, -d + .001, h - .001), iron(), r, .0015)
        _studs('BOX_bandstuds%d' % i, [(x, -d - .0045, z) for z in (.028, .072, .108, .152)], .0062, iron(), r)
    _box('BOX_foot', (-w - .003, -d - .0035, -.001), (w + .003, d + .003, .012), iron(), r, .002)
    for s in (-1, 1): _box('BOX_corner%d' % s, (min(s * (w + .003), s * (w - .018)), -d - .0035, .010), (max(s * (w + .003), s * (w - .018)), -d + .02, h - .001), iron(), r, .0015)
    # lid
    hinge = (0, d, h)
    if lid_pv is None: lid_pv = _empty('S2_ironbox_lid_pv', r, hinge)
    ov, L = BOX['lid_over'], lid_pv; D = BOX['d']; t = BOX['lid']; o['lid_pv'] = L
    o['lid'] = _box('S2_ironbox_lid', (-w - ov, -D - ov, .0015), (w + ov, -D / 2 - g, t), oak(), L, .004)
    _box('BOX_lid2', (-w - ov, -D / 2 + g, .0015), (w + ov, ov, t), oak(), L, .004)
    _box('BOX_lid_lining', (-w + .02, -D + .02, -.0005), (w - .02, -.02, .003), felt(), L, 0); _box('BOX_lid_gap', (-w, -D / 2 - .006, .004), (w, -D / 2 + .006, t - .004), dark(), L, 0)
    for i, x in enumerate((-.128, .128)):
        _box('BOX_lidband%d' % i, (x - .014, -D - ov - .003, .003), (x + .014, ov + .002, t + .003), iron(), L, .0015)
        _studs('BOX_lidstuds%d' % i, [(x, -D - ov - .003, t / 2 + .001)], .0062, iron(), L); _studs('BOX_lidtop%d' % i, [(x, y, t + .003) for y in (-.21, -.12, -.03)], .0062, iron(), L, 'Z')
    # hasp: a hinged strap with a slot, which drops over the staple
    hz = .0215; hy = -D - ov - .0045
    _box('BOX_hasp_leaf', (-.021, -D - ov - .0025, .004), (.021, -D - ov + .001, t - .002), iron(), L, .001)
    hp = _empty('BOX_hasp_pv', L, (0, hy, hz)); o['hasp_pv'] = hp; sz = BOX['staple_z'] - h - hz
    _tube('BOX_hasp_barrel', [(-.019, 0, 0), (.019, 0, 0)], .0042, iron(), hp)
    strap = [(-.016, -.001), (-.016, sz - .008)] + [(-.016 * math.cos(R(a)), sz - .012 - .018 * math.sin(R(a))) for a in range(0, 181, 15)] + [(.016, sz - .008), (.016, -.001)]
    o['hasp'] = _plate('S2_ironbox_hasp', [strap[::-1], _rrect(-.0062, .0062, sz - .0165, sz + .0165, .005)], -.0042, -.0002, steel(), hp, .0009)
    # staple on the box front
    yf = -d; sy = -d - .0325; hh = .0117; wr = .0030; Z = BOX['staple_z']
    _plate('BOX_staple_plate', [_rrect(-.019, .019, Z - .026, Z + .026, .005)], -d - .0028, -d + .001, iron(), r, .0008)
    o['staple'] = _tube('BOX_staple', [(0, yf, Z - hh)] + [(0, sy + hh - hh * math.sin(R(a)), Z - hh * math.cos(R(a))) for a in range(0, 181, 15)] + [(0, yf, Z + hh)], wr, steel(), r)
    # padlock. BOX_lock_swing sits on the shackle's top bar where it rests on the staple
    sr, sw = .0190, .0052; by = -d - .0225
    s = _empty('BOX_lock_swing', r, (0, by, Z - hh + wr + sw + .0012)); o['lock_swing'] = s
    ll, sl = .066, .046       # long and short leg ends below the bar
    o['shackle'] = _tube('BOX_shackle', [(-sr, 0, -ll)] + [(-sr * math.cos(R(a)), 0, -sr + sr * math.sin(R(a))) for a in range(0, 181, 12)] + [(sr, 0, -sl)], sw, steel(), s)
    pv = _empty('BOX_lock_body', s, (-sr, 0, 0)); o['lock_body'] = pv      # turns on the long leg
    top, bot, bw, bd = -.034, -.098, .036, .0155
    outline = _rrect(-bw, bw, bot, top, .011)
    b = _plate('S2_ironbox_padlock', [outline], -bd, bd, brass(), pv, .0035, (sr, 0, 0)); o['padlock'] = b
    cut = [_lathe('c1', [(.0118, bot + .004), (.0118, bot + .0275)], brass(), pv, (sr, 0, 0)),
           _lathe('c2', [(sw + .0007, top - .034), (sw + .0007, top + .01)], brass(), pv, (0, 0, 0)), _lathe('c3', [(sw + .0007, top - .014), (sw + .0007, top + .01)], brass(), pv, (2 * sr, 0, 0))]
    kh = _plate('c4', [_keyhole(PH['r'], PH['w'], PH['d'])], -.02, .02, brass(), pv, 0)
    kh.data.transform(Matrix.Translation((0, 0, bot)) @ Matrix.Rotation(R(-90), 4, 'Z') @ Matrix.Rotation(R(90), 4, 'X')); kh.location = (sr, 0, 0); cut.append(kh)   # slot runs along +X on the underside
    _cut(b, *cut); b.data.set_sharp_from_angle(angle=R(35))
    _plate('BOX_lock_face', [_rrect(-bw + .008, bw - .008, bot + .010, top - .010, .006), _rrect(-bw + .011, bw - .011, bot + .013, top - .013, .004)], -bd - .0012, -bd + .002, brass(), pv, .0005, (sr, 0, 0))
    _studs('BOX_lock_pins', [(sx * (bw - .0055), -bd, z) for sx in (-1, 1) for z in (bot + .0055, top - .0055)], .0024, steel(), pv).location = (sr, 0, 0)
    ks = _empty('BOX_key_seat', pv, (sr, 0, bot + PK_SEAT), (R(180), 0, 0)); o['key_seat'] = ks        # key's +Z points down, out of the lock
    kp = _empty('BOX_key', ks); o['key'] = kp
    k, bt, bo = _key('BOX_key_m', kp, (0, 0, 0), (0, 0, 0), **PK, mat=steel()); o.update(key_mesh=k, key_bit=bt, key_bow=bo, key_grip=_empty('BOX_KEY_GRIP', kp, (0, 0, PK['bow_z'])), lid_grip=_empty('BOX_LID_GRIP', L, (.06, -D - ov, t)))
    return o

# ---------------------------------------------------------------- 3. oven door
def oven_door(M, parent=None, names=('S2_bigoven2_door_drop', 'S2_bigoven2_door', 'S2_bigoven2_handle')):
    """origin = the hinge pins' axis at the bottom, 14 mm in front of the oven, middle of the door; .60 wide, .48 high. The vents are real holes, so the fire shows through."""
    r = _root(names[0], M, parent); o = {'pivot': r}; W, H = .30, .48
    vents = [_rrect(x - .011, x + .011, .085, .215, .010) for x in (-.15, -.09, -.03, .03, .09, .15)]
    o['door'] = _plate(names[1], [_rrect(-W, W, 0, H, .022)] + vents, -.020, .006, iron(), r, .004)
    _plate(names[1] + '_rim', [_rrect(-W + .004, W - .004, .004, H - .004, .020), _rrect(-W + .046, W - .046, .046, H - .046, .012)], -.028, -.019, iron(), r, .003)
    _plate(names[1] + '_bead', [_rrect(-.185, .185, .062, .238, .016), _rrect(-.177, .177, .070, .230, .012)], -.024, -.019, brass(), r, .0015)
    _studs(names[1] + '_studs', [(x, -.028, z) for z in (.025, H - .025) for x in (-.27, -.135, 0, .135, .27)] + [(s * .277, -.028, z) for s in (-1, 1) for z in (.14, .245, .35)], .0088, iron(), r)
    for i, x in enumerate((-.19, .19)): _tube(names[1] + '_hinge%d' % i, [(x - .04, 0, 0), (x + .04, 0, 0)], .0115, iron(), r)
    z, y = .368, -.082
    for i, x in enumerate((-.205, .205)):
        _plate(names[2] + '_foot%d' % i, [_rrect(x - .021, x + .021, z - .034, z + .034, .009)], -.026, -.0195, iron(), r, .002)
        _tube(names[2] + '_arm%d' % i, [(x, -.022, z), (x, y + .022, z), (x, y + .008, z), (x * .985, y, z), (x * .90, y, z)], .0105, iron(), r)
        _lathe(names[2] + '_cap%d' % i, [(0, -.009), (.0195, -.009), (.0215, -.005), (.0215, .005), (.0195, .009), (0, .009)], brass(), r, (math.copysign(.172, x), y, z), (0, R(90), 0))
    n = 14; prof = [(0, -.168), (.0165, -.168)] + [(.0165 + .0045 * math.sin(math.pi * i / n), -.160 + .320 * i / n) for i in range(n + 1)] + [(.0165, .168), (0, .168)]
    o['handle'] = _lathe(names[2], prof, grip(), r, (0, y, z), (0, R(90), 0)); o['grip'] = _empty('OVEN_GRIP', r, (.12, y, z)); return o

# ---------------------------------------------------------------- lettering
def _text(name, s, x0, x1, z0, z1, y, mat, parent, depth=.003):
    """slab letters stretched to fill the box x0..x1, z0..z1, the way Rick's sign lines do"""
    cu = bpy.data.curves.new(name, 'FONT'); cu.body = s; cu.font = bpy.data.fonts.load(FONT, check_existing=True); cu.extrude = .01; cu.space_character = 1.04
    t = bpy.data.objects.new(name + '_t', cu); bpy.context.scene.collection.objects.link(t)
    me = bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(t); bpy.data.curves.remove(cu)
    xs = [v.co.x for v in me.vertices]; zs = [v.co.y for v in me.vertices]; a, b, c, e = min(xs), max(xs), min(zs), max(zs)
    for v in me.vertices: v.co = (x0 + (v.co.x - a) / (b - a) * (x1 - x0), y - depth * (v.co.z / .01 * .5 + .5), z0 + (v.co.y - c) / (e - c) * (z1 - z0))
    bm = bmesh.new(); bm.from_mesh(me); bpy.data.meshes.remove(me); return _obj(name, bm, mat, parent)

# ---------------------------------------------------------------- 4. sign
def burnt_sign(M, parent=None, w=.60, h=.74, wires=True):
    """origin = middle of the board's back. Built like Rick's DON'T HIT THIS TREE board: fat red rounded frame, cream panel, slab letters."""
    r = _root('SIGN_burnt', M, parent); W, H = w / 2, h / 2; f = .10 * w; q = f + .004
    _plate('SIGN_board', [_rrect(-W + f * .5, W - f * .5, -H + f * .5, H - f * .5, .06 * w)], -.018, 0, cream(), r, .001)
    _plate('SIGN_frame', [_rrect(-W, W, -H, H, .11 * w), _rrect(-W + f, W - f, -H + f, H - f, .05 * w)], -.042, 0, red(), r, .009)
    a = f + .022 * w; _plate('SIGN_line', [_rrect(-W + a, W - a, -H + a, H - a, .035 * w), _rrect(-W + a + .006 * w, W - a - .006 * w, -H + a + .006 * w, H - a - .006 * w, .030 * w)], -.0192, -.017, ink(), r, .0002)
    x = W - f - .062 * w; y = -.0175
    _text('SIGN_t1', 'BURNT', -x, x, .105 * h, .365 * h, y, red(), r); _text('SIGN_t2', 'ON', -.12 * w, .12 * w, -.045 * h, .065 * h, y, ink(), r); _text('SIGN_t3', 'PURPOSE', -x, x, -.340 * h, -.095 * h, y, ink(), r)
    for s in (-1, 1): _box('SIGN_dash%d' % s, (min(s * .17 * w, s * x), -.0205, .003 * h), (max(s * .17 * w, s * x), -.0175, .019 * h), red(), r, .0005)
    _studs('SIGN_nails', [(sx * (W - f * .5), -.042, sz * (H - f * .5)) for sx in (-1, 1) for sz in (-1, 1)], .011 * w / .6, brass(), r)
    if wires:
        for s in (-1, 1): _tube('SIGN_wire%d' % s, [(s * (W - f * .9), -.012, H - .004), (0, -.012, H + .17 * h)], .0035, iron(), r)
        _studs('SIGN_hook', [(0, -.006, H + .17 * h)], .016, iron(), r)
    return {'root': r}

# ---------------------------------------------------------------- 5. spoon behind glass
def spoon_case(M, parent=None, w=.34, h=.66):
    """origin = middle of the back; hang it on a wall"""
    r = _root('SPOONCASE', M, parent); W, H = w / 2, h / 2; f = .034; D = .075; pz = -H + f; ph = .092
    _plate('SPOONCASE_frame', [_rrect(-W, W, -H, H, .012), _rrect(-W + f, W - f, -H + f, H - f, .004)], -D, 0, oakdark(), r, .005)
    _plate('SPOONCASE_lip', [_rrect(-W + f - .002, W - f + .002, -H + f - .002, H - f + .002, .004), _rrect(-W + f + .006, W - f - .006, -H + f + .006, H - f - .006, .003)], -D + .008, -D + .020, brass(), r, .002)
    _box('SPOONCASE_felt', (-W + f - .003, -.012, -H + f - .003), (W - f + .003, -.002, H - f + .003), felt(), r, 0)
    # spoon: turned handle, flattened bowl hollowed on the front
    sp = _empty('SPOONCASE_spoon', r, (0, -.034, .050), (0, R(9), 0)); sp.scale = (1.32, 1.1, 1.22); L = .20
    _lathe('SPOON_handle', [(0, L), (.0095, L), (.0125, L - .008), (.0115, L - .03), (.0085, L - .12), (.0080, 0), (.0100, -.045), (.0130, -.075), (0, -.078)], spoonwood(), sp)
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=36, v_segments=22, radius=1)
    for v in bm.verts:
        x, y, z = v.co; k = 1 - .10 * z; y2 = y if y > 0 else y * .35 + 1.15 * max(0, 1 - (x * x + z * z) / .62)     # front face pushed in = the hollow
        v.co = (x * .043 * k, y2 * .0165, -.118 + z * .060)
    _obj('SPOON_bowl', bm, spoonwood(), sp, smooth=60)
    for i, z in enumerate((.125, .005)):
        c = _tube('SPOONCASE_clip%d' % i, [(-.017, .025, z), (-.017, -.004, z)] + [(-.017 * math.cos(R(a)), -.004 - .012 * math.sin(R(a)), z) for a in range(20, 161, 20)] + [(.017, -.004, z), (.017, .025, z)], .0036, brass(), sp)
    # glass: clear with a soft shine; two pale streaks make it read as glass
    g = bpy.data.materials.get('rp_glass')
    if not g:
        g = bpy.data.materials.new('rp_glass'); g.use_nodes = True; g['rick_matched'] = 1; N, K = g.node_tree.nodes, g.node_tree.links; N.remove(N['Principled BSDF'])
        tr = N.new('ShaderNodeBsdfTransparent'); gl = N.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .06; mx = N.new('ShaderNodeMixShader'); mx.inputs[0].default_value = .05
        K.new(tr.outputs[0], mx.inputs[1]); K.new(gl.outputs[0], mx.inputs[2]); em = N.new('ShaderNodeEmission'); em.inputs['Color'].default_value = (.85, .93, 1, 1); em.inputs['Strength'].default_value = .8
        tc = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); K.new(tc.outputs['Object'], sx.inputs[0]); ad = N.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = .55; K.new(sx.outputs['Z'], ad.inputs[0]); 
        ng = N.new('ShaderNodeMath'); ng.operation = 'MULTIPLY'; ng.inputs[1].default_value = -1; K.new(sx.outputs['X'], ng.inputs[0]); K.new(ng.outputs[0], ad.inputs[2])
        ra = N.new('ShaderNodeMapRange'); ra.inputs['From Min'].default_value = -.35; ra.inputs['From Max'].default_value = .35; K.new(ad.outputs[0], ra.inputs[0])
        cr = N.new('ShaderNodeValToRGB'); cr.color_ramp.interpolation = 'CONSTANT'; e = cr.color_ramp.elements; e[0].position = 0; e[0].color = (0, 0, 0, 1); e[1].position = .60; e[1].color = (.20,) * 3 + (1,)
        for p, v in ((.68, 0), (.70, .13), (.725, 0)): c = e.new(p); c.color = (v, v, v, 1)
        K.new(ra.outputs[0], cr.inputs[0]); m2 = N.new('ShaderNodeMixShader'); K.new(cr.outputs[0], m2.inputs[0]); K.new(mx.outputs[0], m2.inputs[1]); K.new(em.outputs[0], m2.inputs[2]); K.new(m2.outputs[0], N['Material Output'].inputs['Surface'])
    pane = _box('SPOONCASE_glass', (-W + f - .001, -D + .0125, -H + f - .001), (W - f + .001, -D + .0135, H - f + .001), g, r, 0); pane.visible_shadow = False
    _plate('SPOONCASE_plaque', [_rrect(-W + .012, W - .012, pz - .024, pz - .024 + ph, .010)], -D - .010, -D + .010, cream(), r, .003)
    a = W - .030; _text('SPOONCASE_t1', 'DO NOT', -a, a, pz + .026, pz + .057, -D - .0095, red(), r, .002); _text('SPOONCASE_t2', 'TOUCH', -a, a, pz - .014, pz + .017, -D - .0095, red(), r, .002)
    _studs('SPOONCASE_pins', [(s * (W - .020), -D - .010, pz - .024 + ph / 2) for s in (-1, 1)], .0050, brass(), r)
    return {'root': r, 'spoon': sp}

# ---------------------------------------------------------------- swapping them into the journey blends
def _drop(*names):
    for n in names:
        o = bpy.data.objects.get(n)
        if o: bpy.data.objects.remove(o)

def _swap_mesh(old, new):
    """old keeps its name, parent and motion and takes the new shape"""
    old.data = new.data; new_name = new.name; bpy.data.objects.remove(new); return old

def _show_like(objs, ref):
    """same render visibility (also when keyed) as the object they replace"""
    act = ref.animation_data.action if ref and ref.animation_data else None
    fc = {c.data_path: c for c in act.fcurves if c.data_path in ('hide_render', 'hide_viewport')} if act else {}
    for o in objs:
        for p in ('hide_render', 'hide_viewport'):
            setattr(o, p, getattr(ref, p))
            for k in (fc[p].keyframe_points if p in fc else ()): setattr(o, p, bool(k.co[1] > .5)); o.keyframe_insert(p, frame=k.co[0])
        if o.animation_data and o.animation_data.action:
            for c in o.animation_data.action.fcurves:
                if c.data_path in ('hide_render', 'hide_viewport'):
                    for k in c.keyframe_points: k.interpolation = 'CONSTANT'

def cuts(move, fixed, frames):
    """finished shot check: frames where a mesh of `move` cuts into a mesh of `fixed` -> {frame: [(moving, fixed), ...]}"""
    from mathutils.bvhtree import BVHTree; out = {}
    tr = lambda o: BVHTree.FromPolygons([o.matrix_world @ v.co for v in o.data.vertices], [p.vertices[:] for p in o.data.polygons])
    for f in frames:
        bpy.context.scene.frame_set(f); A = [(o.name, tr(o)) for o in move if o.type == 'MESH' and not o.hide_render]; B = [(o.name, tr(o)) for o in fixed if o.type == 'MESH' and not o.hide_render]
        h = [(a, b) for a, x in A for b, y in B if x.overlap(y)]
        if h: out[f] = h
    return out

def _tree(o): return [o] + [x for c in o.children for x in _tree(c)]

def install_gate(at=None):
    """gate set or J1 blend: new lock on the right leaf at the old keyhole (or at world (x, z) = at); KEY_big keeps its keyframes."""
    O = bpy.data.objects; bpy.context.view_layer.update(); leaf = O['GATE_leafR']; hole = O.get('GATE_keyhole')
    c = sum((hole.matrix_world @ Vector(v) for v in hole.bound_box), Vector()) / 8; x, z = at or (c.x, c.z)
    lz = leaf.matrix_world.translation; back = min((leaf.matrix_world @ Vector(v)).y for v in leaf.bound_box) if abs(leaf.matrix_world.to_euler().z) < .01 else lz.y - .06
    _drop(*[o.name for o in O if o.name.startswith(('GATE_lock', 'GATE_keyhole', 'GATE_escutcheon'))])
    old = {n: O.get(n) for n in ('KEY_big', 'KEY_bit', 'KEY_bow')}
    for n, o in old.items():
        if o: o.name = n + '_old'
    p = gate_lock(Matrix.Translation((x, back - .064, z)), leaf); k = p['key']
    if old['KEY_big']:
        kb = old['KEY_big']; kb.name = 'x'; nk = k.name; 
        for ch in list(k.children): ch.parent = kb; ch.matrix_parent_inverse = Matrix.Identity(4)
        _swap_mesh(kb, k); kb.name = 'KEY_big'; p['key'] = kb; ref = old['KEY_bow']
        if ref: _show_like([p['bit'], p['bow']], ref)
        _drop('KEY_bit_old', 'KEY_bow_old'); p['bit'].name = 'KEY_bit'; p['bow'].name = 'KEY_bow'
    if O.get('MARK_lock'): O['MARK_lock'].matrix_world = Matrix.Translation((x, back - .064, z))
    return p

def install_box():
    """J5 blend: replaces S2_ironbox and its old key; the lid hinge, the tip empty and their keyframes stay"""
    O = bpy.data.objects; sc = bpy.context.scene; tip = O.get('S20_box_tip'); lid = O['S2_ironbox_lid_pv']; ref = O['S2_ironbox']; bpy.context.view_layer.update()
    bb = [ref.matrix_world @ Vector(v) for v in ref.bound_box]; inv = tip.matrix_world if tip else Matrix.Identity(4)
    c = Vector(((min(v.x for v in bb) + max(v.x for v in bb)) / 2, (min(v.y for v in bb) + max(v.y for v in bb)) / 2, min(v.z for v in bb)))
    new_ref = ref.name; ref.name = 'old_box'
    kill = [o.name for o in O if o.type == 'MESH' and (o.name.startswith('S2_ironbox') or o.name in ('S20_box_inside', 'S20_key', 'S20_key_bow', 'key_S20', 'keybow_S20'))]; _drop(*kill)
    p = strong_box(Matrix.Translation(c), tip, lid); _show_like([o for o in _tree(p['root']) + _tree(lid)[1:]], ref); _drop('old_box'); return p

def _firebox(name, x, y, z0, z1, parent, w=.25, deep=.55):
    """what you see with the door open: sooty walls, burning logs on a bed of embers"""
    r = _root(name, Matrix.Translation((x, y, z0)), parent); h = z1 - z0; soot = _mat('rp_soot', (.045, .022, .015), .9, 0, .5, 9)
    glow = _mat('rp_ember', (1.0, .16, .012), .8, 0, .75, 26, emit=2.6); log = _mat('rp_log', (.055, .022, .012), .9, 0, .5, 12)
    for n, a, b in (('floor', (-w, 0, -.012), (w, deep, 0)), ('top', (-w, 0, h), (w, deep, h + .012)), ('back', (-w, deep, -.01), (w, deep + .012, h + .01)),
                    ('l', (-w - .012, 0, -.01), (-w, deep, h + .01)), ('r', (w, 0, -.01), (w + .012, deep, h + .01))): _box(name + '_' + n, a, b, soot, r, 0)
    _box(name + '_embers', (-w + .02, .10, 0), (w - .02, deep - .05, .028), glow, r, .012)
    for i, (x0, yy, zz, a) in enumerate(((0, .20, .055, 6), (.03, .34, .060, -9), (-.02, .27, .118, 24))): _lathe(name + '_log%d' % i, [(0, -.17), (.030, -.17), (.034, -.16), (.034, .16), (.030, .17), (0, .17)], log, r, (x0, yy, zz), (0, R(90), R(a)), 14)
    fl = [_mat('rp_flame%d' % i, c, .9, 0, .08, 5, emit=e) for i, (c, e) in enumerate((((1.0, .16, 0), .85), ((1.0, .36, 0), .95), ((1.0, .66, .10), 1.0)))]      # flat flames: red-orange, orange, yellow heart
    for i, (fx, fy, s) in enumerate(((-.17, .30, .75), (-.095, .20, 1.05), (-.01, .33, 1.30), (.075, .22, .95), (.155, .31, 1.10))):
        for k, (sc, m) in enumerate(zip((1, .66, .36), fl)):
            bm = bmesh.new(); row = []
            for j in range(15):
                t = j / 14; hw = .056 * s * sc * math.sin(math.pi * min(1, t ** .62)) ** .9 + 1e-4; c = .020 * s * math.sin(4.2 * t + 1.7 * i) * t; zz = .022 + .235 * s * sc * t
                row.append((bm.verts.new((c - hw, 0, zz)), bm.verts.new((c + hw, 0, zz))))
            for p, q in zip(row, row[1:]): bm.faces.new((p[0], p[1], q[1], q[0]))
            _obj(name + '_flame%d%d' % (i, k), bm, m, r, (fx, fy - .004 * k, 0)).visible_shadow = False
    ld = bpy.data.lights.new(name + '_light', 'POINT'); ld.energy = 9; ld.color = (1, .42, .12); ld.shadow_soft_size = .08; _link(bpy.data.objects.new(name + '_light', ld), r, (0, .16, h * .62))
    return r

def install_oven(which=2, frame=None):
    """bakery or J5 blend: the oven's side-hinged door becomes the bottom-hinged one (new pivot S2_bigovenN_door_drop, closed), and the
    solid block behind it gets a real opening with a fire in it. frame = one where the oven is visible (S19 starts at 1357)."""
    n = 'S2_bigoven%d' % which; O = bpy.data.objects; sc = bpy.context.scene
    if frame is not None: sc.frame_set(frame)
    bpy.context.view_layer.update(); fr = O[n + '_doorframe']; bb = [fr.matrix_world @ Vector(v) for v in fr.bound_box]
    x = (min(v.x for v in bb) + max(v.x for v in bb)) / 2; y = min(v.y for v in bb); z0, z1 = min(v.z for v in bb), max(v.z for v in bb); body = O[n + '_body']
    _drop(*[o.name for o in O if o.name.startswith((n + '_door', n + '_handle', n + '_mouthglow', n + '_seamglow')) and o != fr])
    for o in (body, fr): _cut(o, _box('cut', (x - .25, y - .1, z0 + .05), (x + .25, y + .62, z1 - .05), iron(), None, 0))
    f = _firebox(n + '_firebox', x, y + .004, z0 + .05, z1 - .05, O[n], .249)
    p = oven_door(Matrix.Translation((x, y - .014, z0 + .01)), O[n], (n + '_door_drop', n + '_door', n + '_handle')); _show_like(_tree(p['pivot'])[1:] + _tree(f)[1:], body); return p
