"""C16 hats, group H3 (soft + period): beanie, toque, nightcap, crown, kettle, bicorne, tricorn, newsboy (+ flatcap, bandana).
Costume thread, Dec 7 2026. Each fn(name, D) -> main object; origin = band bottom centre, +Z up, front faces -Y; extra parts are
parented to it. No inverted-hull ink: ink comes from Freestyle on the hat collection (hatrig.py). Colours sampled from Rick crops
(/home/user/c16/hats/rkc/<name>.png), sRGB -> linear. Stripes / ribs are procedural (object coordinates), so they stay put when the
hat tumbles. Seat: hatrig 'fitted' (band bottom 0.32 D under the head top) unless SEAT below says otherwise."""
import bpy, bmesh, math
from mathutils import Vector
from hat3d_base import _mat, _lathe

SEAT = dict(beanie=0.32, toque=0.30, nightcap=0.32, crown=0.22, kettle=0.30, bicorne=0.28, tricorn=0.26, newsboy=0.28, flatcap=0.28, bandana=0.30)

def lin(c): return tuple((v / 255.0) ** 2.2 for v in c)
def M(name, c, rough=0.5, spec=0.4, metal=0.0, coat=0.0): return _mat(name, lin(c), rough, metal, spec, coat)

def _math(nt, op, a, b=None, clamp=False):
    n = nt.nodes.new('ShaderNodeMath'); n.operation = op; n.use_clamp = clamp
    for i, v in enumerate((a, b)):
        if v is None: continue
        if isinstance(v, (int, float)): n.inputs[i].default_value = v
        else: nt.links.new(v, n.inputs[i])
    return n.outputs[0]

def stripe_mat(name, c1, c2, mode='ang', freq=12.0, duty=0.5, rough=0.55, spec=0.35, metal=0.0, axis=(1.0, 0.0, 1.0), soft=0.0):
    """two-colour stripes on object coords. mode 'ang' = around Z (ribs, panels), 'lin' = along axis (dot with axis), 'rad' = distance
    from the Z axis (concentric). c2 covers `duty` of each period."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sp.inputs[0])
    x, y, z = sp.outputs[0], sp.outputs[1], sp.outputs[2]
    if mode == 'ang': ph = _math(nt, 'MULTIPLY', _math(nt, 'ARCTAN2', y, x), freq / (2 * math.pi))
    elif mode == 'rad': ph = _math(nt, 'MULTIPLY', _math(nt, 'SQRT', _math(nt, 'ADD', _math(nt, 'MULTIPLY', x, x), _math(nt, 'MULTIPLY', y, y))), freq)
    else: ph = _math(nt, 'MULTIPLY', _math(nt, 'ADD', _math(nt, 'ADD', _math(nt, 'MULTIPLY', x, axis[0]), _math(nt, 'MULTIPLY', y, axis[1])), _math(nt, 'MULTIPLY', z, axis[2])), freq)
    fr = _math(nt, 'FRACT', ph)
    f = _math(nt, 'LESS_THAN', fr, duty)
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'
    nt.links.new(f, mx.inputs['Factor'])
    for s in mx.inputs:
        if s.identifier == 'A_Color': s.default_value = (*lin(c1), 1)
        if s.identifier == 'B_Color': s.default_value = (*lin(c2), 1)
    out = [o for o in mx.outputs if o.identifier == 'Result_Color'][0]
    nt.links.new(out, b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    for k in ('Specular IOR Level', 'Specular'):
        if k in b.inputs: b.inputs[k].default_value = spec; break
    return m

def _obj(name, bm, mats, parent=None, smooth=True):
    me = bpy.data.meshes.new(name); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
    for m in mats: me.materials.append(m)
    for p in me.polygons: p.use_smooth = smooth
    if parent: ob.parent = parent
    return ob

def _sphere(name, r, loc, mat, parent, scale=(1, 1, 1), sub=3, smooth=True):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
    for v in bm.verts: v.co = Vector((v.co.x * scale[0] + loc[0], v.co.y * scale[1] + loc[1], v.co.z * scale[2] + loc[2]))
    return _obj(name, bm, [mat], parent, smooth)

def _disc(name, r, loc, mat, parent, thick, rot_x=90.0, n=48):
    """flat round disc (badge / cockade), axis along -Y when rot_x=90"""
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=r, radius2=r, depth=thick)
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=__import__('mathutils').Matrix.Rotation(math.radians(rot_x), 3, 'X'))
    bmesh.ops.translate(bm, verts=bm.verts, vec=Vector(loc))
    return _obj(name, bm, [mat], parent, smooth=False)

def _tube(name, pts, radii, mat, parent, segs=48, cap=True):
    """sweep a circle along a polyline (in the XZ plane or general), radius per point; returns object"""
    bm = bmesh.new(); rings = []
    for i, (p, r) in enumerate(zip(pts, radii)):
        p = Vector(p); t = (Vector(pts[min(i + 1, len(pts) - 1)]) - Vector(pts[max(i - 1, 0)])).normalized()
        up = Vector((0, 1, 0)) if abs(t.y) < 0.9 else Vector((1, 0, 0)); n1 = t.cross(up).normalized(); n2 = t.cross(n1).normalized()
        rings.append([bm.verts.new(p + r * (math.cos(2 * math.pi * k / segs) * n1 + math.sin(2 * math.pi * k / segs) * n2)) for k in range(segs)])
    for a, b in zip(rings, rings[1:]):
        for k in range(segs): bm.faces.new((a[k], a[(k + 1) % segs], b[(k + 1) % segs], b[k]))
    if cap:
        tip = bm.verts.new(Vector(pts[-1]) + (Vector(pts[-1]) - Vector(pts[-2])).normalized() * radii[-1] * 0.5)
        for k in range(segs): bm.faces.new((rings[-1][k], rings[-1][(k + 1) % segs], tip))
        bm.faces.new(rings[0][::-1])
    return _obj(name, bm, [mat], parent)

def _bez(p0, p1, p2, p3, n):
    out = []
    for i in range(n + 1):
        t = i / n; a = (1 - t) ** 3; b = 3 * (1 - t) ** 2 * t; c = 3 * (1 - t) * t * t; d = t ** 3
        out.append(tuple(a * p0[k] + b * p1[k] + c * p2[k] + d * p3[k] for k in range(3)))
    return out

def _empty_root(name):
    ob = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(ob); return ob

# ----------------------------------------------------------------------------------------------------------------------------------
def beanie(name='beanie', D=0.40, col=(212, 142, 30)):
    """Rick #23 4.8 s mustard knit beanie: rounded dome 1.05 D wide, 0.20 D above the head top, vertical knit ribs; a folded ribbed
    cuff 0.17 D tall with a step at the fold; sits low (cuff bottom ~0.32 D under the head top, clear of the brows)."""
    dk = tuple(int(v * 0.80) for v in col)
    prof = [(0, 0.60 * D), (0.18 * D, 0.585 * D), (0.34 * D, 0.52 * D), (0.44 * D, 0.40 * D), (0.49 * D, 0.28 * D), (0.50 * D, 0.20 * D),
            (0.535 * D, 0.195 * D), (0.545 * D, 0.17 * D), (0.548 * D, 0.03 * D), (0.535 * D, 0.0), (0.50 * D, 0.0)]
    knit = stripe_mat(name + '_knit', col, dk, 'ang', 34, 0.30, rough=0.85, spec=0.2)
    cuff = stripe_mat(name + '_cuff', tuple(int(v * 0.95) for v in col), dk, 'ang', 46, 0.36, rough=0.85, spec=0.2)
    return _lathe(name, prof, segs=128, mats=[knit, cuff], matidx=lambda i: 0 if i < 5 else 1)

def toque(name='toque', D=0.40):
    """Rick #04 48.3 s chef toque: straight pleated white band 0.82 D wide (slight flare) with a cuff ring, then a puffy cloud top
    1.0 D wide with soft lobes; 0.80 D above the head top (G130). Pleats = faint grey vertical lines."""
    prof = [(0, 0.92 * D), (0.24 * D, 0.915 * D), (0.43 * D, 0.87 * D), (0.535 * D, 0.78 * D), (0.535 * D, 0.69 * D), (0.47 * D, 0.62 * D),
            (0.425 * D, 0.60 * D), (0.42 * D, 0.57 * D), (0.395 * D, 0.13 * D), (0.405 * D, 0.125 * D), (0.41 * D, 0.01 * D), (0.395 * D, 0.0)]
    band = stripe_mat(name + '_pleat', (246, 246, 250), (196, 196, 212), 'ang', 22, 0.08, rough=0.7, spec=0.25)
    puff = M(name + '_puff', (252, 252, 252), rough=0.75, spec=0.25); cuffm = M(name + '_cuff', (244, 244, 248), rough=0.7, spec=0.25)
    ob = _lathe(name, prof, segs=128, mats=[puff, band, cuffm], matidx=lambda i: 0 if i < 7 else (1 if i < 8 else 2))
    for v in ob.data.vertices:   # lobes on the puff (6 bulges) and a slight lean of the puff over the front
        if v.co.z > 0.61 * D:
            a = math.atan2(v.co.y, v.co.x); k = 1 + 0.05 * math.cos(6 * a) * min(1, (v.co.z - 0.61 * D) / (0.10 * D))
            v.co.x *= k; v.co.y *= k
    for p in ob.data.polygons: p.use_smooth = True
    return ob

def nightcap(name='nightcap', D=0.40):
    """Rick #10 13.8 s nightcap: wide light cuff band (1.06 D, 0.16 D tall) with two red lines; the cone rises ~0.3 D then flops to
    viewer-right and hangs past the head edge, ending in a red pompom at about eye height; red/white diagonal stripes on the cone."""
    cuffm = stripe_mat(name + '_cuff', (214, 212, 216), (196, 70, 80), 'lin', 1 / (0.055 * D), 0.16, rough=0.8, spec=0.2, axis=(0, 0, 1))
    prof = [(0.50 * D, 0.17 * D), (0.535 * D, 0.165 * D), (0.545 * D, 0.10 * D), (0.54 * D, 0.01 * D), (0.52 * D, 0.0), (0.50 * D, 0.0), (0.50 * D, 0.17 * D)]
    ob = _lathe(name, prof, segs=128, mats=[cuffm])
    body = stripe_mat(name + '_cone', (242, 234, 232), (206, 70, 82), 'lin', 1 / (0.13 * D), 0.50, rough=0.8, spec=0.2, axis=(0.75, 0.0, 0.66))
    cl = _bez((0, 0, 0.12 * D), (0, 0, 0.62 * D), (0.62 * D, 0, 0.70 * D), (0.66 * D, 0, -0.10 * D), 40)
    rr = [max(0.03 * D, 0.515 * D * (1 - i / 40) ** 1.15) for i in range(41)]
    _tube(name + '_cone', cl, rr, body, ob, segs=64)
    pom = _sphere(name + '_pom', 0.075 * D, (0.66 * D, -0.01 * D, -0.15 * D), M(name + '_pomm', (200, 40, 52), rough=0.9, spec=0.1), ob, sub=1, smooth=False)
    return ob

def crown(name='crown', D=0.40):
    """Rick #17 1.3 s red king's crown: open gold band 0.94 D wide, 0.20 D tall, 10 spikes (5 face the viewer) 0.33 D tall with pearl
    balls on the tips; red/blue round jewels set in the band front; sits on the head top (band bottom ~0.22 D under the top)."""
    gold = M(name + '_gold', (214, 160, 44), rough=0.32, spec=0.6, metal=0.65)
    R0, R1, H = 0.455 * D, 0.475 * D, 0.20 * D
    prof = [(R0, H), (R1, H), (R1 + 0.006 * D, 0.10 * D), (R1, 0.0), (R0, 0.0), (R0, H)]
    ob = _lathe(name, prof, segs=128, mats=[gold])
    for p in ob.data.polygons: p.use_smooth = True
    pearl = M(name + '_pearl', (255, 244, 232), rough=0.3, spec=0.6)
    for k, deg in enumerate((-66, -33, 0, 33, 66)):   # Rick #17: five broad spikes, all on the front, bases touching
        a = -math.pi / 2 + math.radians(deg); da = math.radians(16.5)
        bm = bmesh.new(); vs = []
        for rr_ in (R0 + 0.004 * D, R1):
            p1 = (rr_ * math.cos(a - da), rr_ * math.sin(a - da), H - 0.01 * D); p2 = (rr_ * math.cos(a + da), rr_ * math.sin(a + da), H - 0.01 * D)
            tip = ((rr_ + 0.03 * D) * math.cos(a), (rr_ + 0.03 * D) * math.sin(a), H + 0.38 * D)
            vs.append([bm.verts.new(p1), bm.verts.new(tip), bm.verts.new(p2)])
        a_, b_ = vs
        bm.faces.new(a_); bm.faces.new(b_[::-1])
        for i in range(3): bm.faces.new((a_[i], a_[(i + 1) % 3], b_[(i + 1) % 3], b_[i]))
        _obj(name + f'_sp{k}', bm, [gold], ob, smooth=False)
        _sphere(name + f'_pl{k}', 0.038 * D, ((R1 + 0.035 * D) * math.cos(a), (R1 + 0.035 * D) * math.sin(a), H + 0.40 * D), pearl, ob, sub=2)
    jm = [M(name + '_ruby', (196, 30, 44), rough=0.15, spec=0.8), M(name + '_sapph', (40, 70, 190), rough=0.15, spec=0.8)]
    for j, da in enumerate((-0.62, -0.31, 0.0, 0.31, 0.62)):
        a = -math.pi / 2 + da
        _sphere(name + f'_jw{j}', 0.036 * D, ((R1 + 0.005 * D) * math.cos(a), (R1 + 0.005 * D) * math.sin(a), 0.10 * D), jm[j % 2], ob, scale=(1, 0.6, 1), sub=2)
    return ob

def kettle(name='kettle', D=0.40):
    """Rick #22 9.8 s kettle helmet: round steel dome 1.0 D wide, 0.26 D above the head top, faint vertical segment seams, a gold band
    with a row of dark rivets and a narrow flat brim (1.14 D); a red fan crest (lighter arcs) on a gold knob, facing the viewer."""
    steel = stripe_mat(name + '_steel', (168, 178, 196), (120, 128, 146), 'ang', 8, 0.025, rough=0.28, spec=0.7, metal=0.6)
    bandm = M(name + '_band', (214, 166, 60), rough=0.3, spec=0.6, metal=0.6)
    prof = [(0, 0.58 * D)] + [(0.50 * D * math.sin(t), 0.08 * D + 0.50 * D * math.cos(t)) for t in [math.radians(a) for a in range(10, 91, 10)]] + \
           [(0.505 * D, 0.08 * D), (0.52 * D, 0.075 * D), (0.52 * D, 0.025 * D), (0.57 * D, 0.02 * D), (0.575 * D, 0.0), (0.50 * D, 0.0)]
    n = len(prof)
    ob = _lathe(name, prof, segs=128, mats=[steel, bandm], matidx=lambda i: 0 if i < 10 else 1)
    for p in ob.data.polygons: p.use_smooth = True
    riv = M(name + '_riv', (60, 44, 30), rough=0.4, spec=0.5, metal=0.5)
    for k in range(-4, 5):
        a = -math.pi / 2 + k * 0.30
        _sphere(name + f'_rv{k}', 0.018 * D, (0.523 * D * math.cos(a), 0.523 * D * math.sin(a), 0.05 * D), riv, ob, sub=1)
    _sphere(name + '_knob', 0.06 * D, (0, -0.10 * D, 0.555 * D), bandm, ob, sub=2)
    # fan crest: half-disc in the XZ plane, thickness 0.07 D, concentric lighter arcs
    crest = stripe_mat(name + '_crest', (206, 36, 44), (240, 96, 96), 'lin', 1 / (0.07 * D), 0.18, rough=0.6, spec=0.3, axis=(0, 0, 1))
    # v2 (Dec 7 20:40Z, after the owner's bicorne note): a lens-thick plume instead of a flat half-disc, so it keeps volume at 3/4:
    # half-thickness 0.09 D at the knob thinning to a rounded rim, swept back with height like a feather plume.
    bm = bmesh.new(); NT, NR = 36, 10; cz = 0.58 * D; rx, rz = 0.24 * D, 0.44 * D
    def cp(t, r, side):
        x = -rx * r * math.cos(t); z = cz + rz * r * math.sin(t)
        h = 0.09 * D * (1 - r ** 2) ** 0.5 + 0.012 * D
        return (x, side * h + 0.10 * D * r * math.sin(t), z)
    Fr = [[bm.verts.new(cp(math.pi * i / NT, j / NR, -1)) for j in range(NR)] for i in range(NT + 1)]
    Bk = [[bm.verts.new(cp(math.pi * i / NT, j / NR, +1)) for j in range(NR)] for i in range(NT + 1)]
    Rim = [bm.verts.new(cp(math.pi * i / NT, 1.0, 0)) for i in range(NT + 1)]
    for i in range(NT):
        for j in range(NR - 1):
            bm.faces.new((Fr[i][j], Fr[i][j + 1], Fr[i + 1][j + 1], Fr[i + 1][j]))
            bm.faces.new((Bk[i][j], Bk[i + 1][j], Bk[i + 1][j + 1], Bk[i][j + 1]))
        bm.faces.new((Fr[i][NR - 1], Rim[i], Rim[i + 1], Fr[i + 1][NR - 1]))
        bm.faces.new((Bk[i][NR - 1], Bk[i + 1][NR - 1], Rim[i + 1], Rim[i]))
        bm.faces.new((Fr[i][0], Fr[i + 1][0], Bk[i + 1][0], Bk[i][0]))   # flat base on the dome
    for side in (Fr, Bk):                                                   # close the two straight ends
        col0 = [side[0][j] for j in range(NR)] + [Rim[0]]
        col1 = [side[NT][j] for j in range(NR)] + [Rim[NT]]
    for e in (0, NT):
        for j in range(NR - 1):
            bm.faces.new((Fr[e][j], Bk[e][j], Bk[e][j + 1], Fr[e][j + 1]))
        bm.faces.new((Fr[e][NR - 1], Bk[e][NR - 1], Rim[e]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    c = _obj(name + '_crest', bm, [crest], ob, smooth=True)
    c.rotation_euler = (0, math.radians(-8), 0); c.location = (0.04 * D, 0, -0.07 * D)
    return ob

def _shape_mesh(name, outline_xz, depth, mat, parent, bend=0.0):
    """extruded 2D outline (x,z points, CCW) with thickness `depth` along Y, then curved back by `bend` (y += bend*x^2)."""
    bm = bmesh.new(); f_ = [bm.verts.new((x, -depth / 2, z)) for x, z in outline_xz]; b_ = [bm.verts.new((x, depth / 2, z)) for x, z in outline_xz]
    bm.faces.new(f_[::-1]); bm.faces.new(b_)
    n = len(f_)
    for i in range(n): bm.faces.new((f_[i], f_[(i + 1) % n], b_[(i + 1) % n], b_[i]))
    for v in bm.verts: v.co.y += bend * v.co.x * v.co.x
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    return _obj(name, bm, [mat], parent, smooth=False)

def bicorne(name='bicorne', D=0.40):
    """Rick #04 8.3 s navy captain's bicorne worn athwart, v2 (owner 20:19Z: v1 slab read as a flat sheet at 3/4). Two flaps (front +
    back) that meet in a rounded fold along the top edge and spread apart at the base round the crown, like a real bicorne, so the
    3/4 view shows a wedge with depth. Crescent 1.45 D wide, pointed tips, 0.62 D tall; gold piping on the top fold and both base
    edges; red-white-red cockade on the front flap, left of centre."""
    navy = M(name + '_navy', (16, 34, 118), rough=0.45, spec=0.45)
    gold = M(name + '_gold', (240, 204, 120), rough=0.3, spec=0.6, metal=0.5)
    W, Ht, NU, NT = 0.74 * D, 0.62 * D, 48, 14
    bend = 0.35 / D
    def zt(u): return 0.06 * D + Ht * max(0.0, 1 - abs(u) ** 1.7) ** 0.85
    def zb(u): return 0.06 * D + 0.10 * D * abs(u) ** 2.2 - 0.06 * D * (1 - u * u)
    def h0(u): return 0.36 * D * max(0.0, 1 - abs(u) ** 2.4) ** 0.6 + 0.012 * D      # half gap between the flaps at the base
    def P(u, t, side):
        """point on flap `side` (-1 front, +1 back) at span u, height fraction t (0 base, 1 fold)"""
        z = zb(u) + (zt(u) - zb(u)) * t
        h = h0(u) * (1 - t) ** 1.25 + 0.018 * D * math.sin(math.pi * min(t, 1.0) ** 0.5) * (1 - abs(u) ** 4)
        x = W * u
        return Vector((x, side * h + bend * x * x, z))
    us = [math.copysign(abs(-1 + 2 * i / NU) ** 0.9, -1 + 2 * i / NU) for i in range(NU + 1)]
    ts = [j / NT for j in range(NT + 1)]
    bm = bmesh.new()
    F = [[bm.verts.new(P(u, t, -1)) for t in ts[:-1]] for u in us]
    B = [[bm.verts.new(P(u, t, +1)) for t in ts[:-1]] for u in us]
    R = [bm.verts.new(P(u, 1.0, 0)) for u in us]          # top fold ridge
    for i in range(NU):
        for j in range(NT - 1):
            bm.faces.new((F[i][j], F[i + 1][j], F[i + 1][j + 1], F[i][j + 1]))
            bm.faces.new((B[i][j], B[i][j + 1], B[i + 1][j + 1], B[i + 1][j]))
        bm.faces.new((F[i][NT - 1], F[i + 1][NT - 1], R[i + 1], R[i]))
        bm.faces.new((B[i][NT - 1], R[i], R[i + 1], B[i + 1][NT - 1]))
        bm.faces.new((F[i][0], B[i][0], B[i + 1][0], F[i + 1][0]))   # underside (hidden by the head)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    root = _obj(name, bm, [navy], None, smooth=True)
    sub = root.modifiers.new('sub', 'SUBSURF'); sub.levels = 1; sub.render_levels = 1
    # gold piping: top fold + front and back base edges
    ue = [0.965 * (-1 + 2 * i / 60) for i in range(61)]
    ridge = [tuple(P(u, 1.0, 0) + Vector((0, 0, 0.004 * D))) for u in ue]
    _tube(name + '_tp', ridge, [0.030 * D] * len(ridge), gold, root, segs=12, cap=True)
    for side, nm in ((-1, 'bf'), (1, 'bb')):
        pts = [tuple(P(u, 0.02, side)) for u in ue]
        _tube(name + '_' + nm, pts, [0.028 * D] * len(pts), gold, root, segs=12, cap=True)
    # cockade on the front flap surface, tilted with the flap
    red = M(name + '_red', (214, 30, 40), rough=0.4, spec=0.4); wht = M(name + '_wht', (250, 250, 250), rough=0.5, spec=0.3)
    cu, ct = 0.11, 0.58
    c0 = P(cu, ct, -1); c1 = P(cu, ct + 0.05, -1)
    lean = math.degrees(math.atan2(c1.y - c0.y, c1.z - c0.z))     # flap leans back (+y going up)
    for r_, m_, dy in ((0.14, red, 0.006), (0.065, wht, 0.012)):
        _disc(name + f'_ck{r_}', r_ * D, (c0.x, c0.y - dy * D, c0.z), m_, root, 0.008 * D, rot_x=90.0 - lean)
    return root

def tricorn(name='tricorn', D=0.40):
    """Rick #15 13.3 s pirate tricorn (H4 rebuild, smooth shell): a low dark-grey dome crown inside a thin brim that is turned up on
    three sides; from the front the brim reads as a wide smile (1.5 D tip to tip) sweeping up to two tips at the sides, with a low
    front point; gold binding on the brim edge; white skull badge on the front of the crown."""
    import bmesh as _bm
    felt = M(name + '_felt', (58, 56, 62), rough=0.45, spec=0.45, coat=0.15); gold = M(name + '_gold', (228, 186, 64), rough=0.3, spec=0.6, metal=0.5)
    cr = 0.40 * D; bw = 0.38 * D
    # crown: low dome (lathe), sits inside the brim ring
    prof = [(0, 0.50 * D), (0.20 * D, 0.49 * D), (0.34 * D, 0.43 * D), (0.43 * D, 0.30 * D), (0.46 * D, 0.14 * D), (0.46 * D, 0.0), (0.0, 0.0)]
    root = _lathe(name, prof, segs=128, mats=[felt])
    for v in root.data.vertices: v.co.y *= 0.82   # v3: crown is an oval dome, deeper side-to-side than front-to-back (Rick #15)
    for p in root.data.polygons: p.use_smooth = True
    # brim: parametric surface (angle a, radial t 0..1), corners at front (-90 deg) and the two back corners (+/-30 deg from +Y)
    corners = [-math.pi / 2, math.pi / 2 - math.radians(60), math.pi / 2 + math.radians(60)]
    NA, NT = 180, 10; TH = 0.018 * D
    bm = _bm.new(); top = []; bot = []
    def P(a, t):
        # v2: Rick's front view = a low smile in front sweeping up to two high tips at the sides; the back is raised moderately
        sx = abs(math.cos(a)) ** 1.6                      # 1 at the sides, 0 front/back
        front = max(0.0, -math.sin(a))                    # 1 at the front point
        r = cr + bw * t * (1.0 + 0.45 * sx ** 3 + 0.10 * front)   # v3: tips run out to points
        up = (t ** 1.6) * (0.02 + 0.30 * sx ** 1.3 + 0.12 * max(0.0, math.sin(a))) * D
        r -= 0.05 * D * sx * t * t                        # tips curl a little back in
        return r * math.cos(a), r * math.sin(a), 0.03 * D + up - 0.02 * D * front * t
    for i in range(NA):
        a = 2 * math.pi * i / NA; rt = []; rb = []
        for j in range(NT + 1):
            x, y, z = P(a, j / NT); rt.append(bm.verts.new((x, y, z + TH / 2))); rb.append(bm.verts.new((x, y, z - TH / 2)))
        top.append(rt); bot.append(rb)
    for i in range(NA):
        k = (i + 1) % NA
        for j in range(NT):
            bm.faces.new((top[i][j], top[k][j], top[k][j + 1], top[i][j + 1]))
            bm.faces.new((bot[i][j + 1], bot[k][j + 1], bot[k][j], bot[i][j]))
        bm.faces.new((top[i][NT], top[k][NT], bot[k][NT], bot[i][NT]))
        bm.faces.new((bot[i][0], bot[k][0], top[k][0], top[i][0]))
    brim = _obj(name + '_brim', bm, [felt], root, smooth=True)
    # gold binding along the brim edge
    edge = []
    for i in range(NA + 1):
        x, y, z = P(2 * math.pi * (i % NA) / NA, 1.0); edge.append((x, y, z))
    _tube(name + '_bind', edge, [0.014 * D] * len(edge), gold, root, segs=10, cap=False)
    # skull badge on the crown front
    sk = M(name + '_skull', (246, 244, 238), rough=0.5, spec=0.3); ink = M(name + '_skd', (30, 22, 28), rough=0.6, spec=0.2)
    _sphere(name + '_sk', 0.085 * D, (0, -0.375 * D, 0.30 * D), sk, root, scale=(1, 0.45, 0.95), sub=2)
    for x in (-0.026, 0.026): _sphere(name + f'_ske{x}', 0.018 * D, (x * D, -0.414 * D, 0.31 * D), ink, root, scale=(1, 0.5, 1), sub=1)
    return root

def newsboy(name='newsboy', D=0.40):
    """Rick #03 0.3 s newsboy cap: soft flat crown 1.15 D wide, 0.28 D tall, overhanging the front, blue/white radial panels from a
    covered top button; a short dark-blue peak under the front edge."""
    st = stripe_mat(name + '_pan', (52, 70, 130), (226, 232, 240), 'ang', 20, 0.5, rough=0.75, spec=0.25)
    prof = [(0, 0.34 * D), (0.22 * D, 0.335 * D), (0.44 * D, 0.30 * D), (0.59 * D, 0.22 * D), (0.625 * D, 0.14 * D), (0.585 * D, 0.07 * D),
            (0.51 * D, 0.03 * D), (0.49 * D, 0.0), (0.47 * D, 0.0)]
    ob = _lathe(name, prof, segs=160, mats=[st])
    for v in ob.data.vertices:   # crown slides forward and droops over the peak
        f = max(0.0, v.co.z / (0.34 * D)); v.co.y -= 0.10 * D * f
        if v.co.y < -0.3 * D: v.co.z -= 0.03 * D * f
    for p in ob.data.polygons: p.use_smooth = True
    blue = M(name + '_blue', (44, 58, 104), rough=0.6, spec=0.3)
    _sphere(name + '_btn', 0.05 * D, (0, -0.10 * D, 0.345 * D), blue, ob, scale=(1, 1, 0.5), sub=2)
    bm = bmesh.new(); seg = 24; up, lo = [], []
    for i in range(seg + 1):
        t = math.pi * i / seg; x = 0.36 * D * math.cos(t); y = -0.44 * D - 0.20 * D * math.sin(t); z = 0.02 * D - 0.10 * (abs(y) - 0.44 * D)
        up.append(bm.verts.new((x, y, z + 0.012 * D))); lo.append(bm.verts.new((x, y, z)))
    bm.faces.new(up); bm.faces.new(lo[::-1])
    for i in range(seg): bm.faces.new((up[i], up[i + 1], lo[i + 1], lo[i]))
    bm.faces.new((up[-1], up[0], lo[0], lo[-1]))
    _obj(name + '_peak', bm, [blue], ob)
    return ob

def _dots_mat(name, base, dot, freq, rad=0.2, rough=0.6, spec=0.3):
    """polka dots: white dots on a 3D object-coordinate grid (cell = 1/freq m), dot radius `rad` of the cell"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord'); sc_ = nt.nodes.new('ShaderNodeVectorMath'); sc_.operation = 'SCALE'; sc_.inputs['Scale'].default_value = freq
    nt.links.new(tc.outputs['Object'], sc_.inputs[0])
    fr = nt.nodes.new('ShaderNodeVectorMath'); fr.operation = 'FRACTION'; nt.links.new(sc_.outputs[0], fr.inputs[0])
    sb = nt.nodes.new('ShaderNodeVectorMath'); sb.operation = 'SUBTRACT'; sb.inputs[1].default_value = (0.5, 0.5, 0.5); nt.links.new(fr.outputs[0], sb.inputs[0])
    ln = nt.nodes.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; nt.links.new(sb.outputs[0], ln.inputs[0])
    f = _math(nt, 'LESS_THAN', ln.outputs['Value'], rad + 0.25)
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(f, mx.inputs['Factor'])
    for s in mx.inputs:
        if s.identifier == 'A_Color': s.default_value = (*lin(base), 1)
        if s.identifier == 'B_Color': s.default_value = (*lin(dot), 1)
    nt.links.new([o for o in mx.outputs if o.identifier == 'Result_Color'][0], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough
    for k in ('Specular IOR Level', 'Specular'):
        if k in b.inputs: b.inputs[k].default_value = spec; break
    return m

def _tweed_mat(name, base, rough=0.85):
    """flat-cap tweed: base colour broken by fine light/dark speckle (noise), Rick #05 5.8 s"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 260.0; nz.inputs['Detail'].default_value = 2.0
    cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = 0.45; cr.color_ramp.elements[1].position = 0.56
    cr.color_ramp.elements[0].color = (*lin(tuple(int(v * 0.72) for v in base)), 1); cr.color_ramp.elements[1].color = (*lin(tuple(min(255, int(v * 1.25)) for v in base)), 1)
    nt.links.new(nz.outputs['Fac'], cr.inputs[0]); nt.links.new(cr.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough
    for k in ('Specular IOR Level', 'Specular'):
        if k in b.inputs: b.inputs[k].default_value = 0.2; break
    return m

def flatcap(name='flatcap', D=0.40, col=(126, 94, 72)):
    """Rick #05 5.8 s flat cap: low wedge crown 1.12 D wide, highest at the back (0.22 D) and sloping down to a front edge that
    overhangs a short peak; brown tweed speckle; sits low (band ~0.28 D under the head top)."""
    tw = _tweed_mat(name + '_tw', col)
    prof = [(0, 0.34 * D), (0.25 * D, 0.33 * D), (0.46 * D, 0.28 * D), (0.575 * D, 0.17 * D), (0.58 * D, 0.07 * D), (0.53 * D, 0.01 * D), (0.49 * D, 0.0)]
    ob = _lathe(name, prof, segs=160, mats=[tw])
    for v in ob.data.vertices:   # wedge: front lower and pulled forward, back higher
        fz = max(0.0, v.co.z / (0.34 * D)); yy = v.co.y / (0.56 * D)
        v.co.z -= 0.06 * D * fz * max(0.0, -yy); v.co.y -= 0.09 * D * fz
    for p in ob.data.polygons: p.use_smooth = True
    dk = M(name + '_peak', tuple(int(v * 0.78) for v in col), rough=0.8, spec=0.2)
    bm = bmesh.new(); seg = 24; up, lo = [], []
    for i in range(seg + 1):
        t = math.pi * i / seg; x = 0.38 * D * math.cos(t); y = -0.45 * D - 0.17 * D * math.sin(t); z = 0.03 * D - 0.12 * (abs(y) - 0.45 * D)
        up.append(bm.verts.new((x, y, z + 0.012 * D))); lo.append(bm.verts.new((x, y, z)))
    bm.faces.new(up); bm.faces.new(lo[::-1])
    for i in range(seg): bm.faces.new((up[i], up[i + 1], lo[i + 1], lo[i]))
    bm.faces.new((up[-1], up[0], lo[0], lo[-1]))
    _obj(name + '_peak', bm, [dk], ob)
    return ob

def bandana(name='bandana', D=0.40, base=(212, 44, 40), dot=(250, 250, 250)):
    """Rick #15 9.3 s pirate bandana: red cloth with white polka dots wrapped tight over the head top (1.06 D, 0.18 D above the
    top), a knot on the viewer-right side with two short tails."""
    cloth = _dots_mat(name + '_cl', base, dot, 1 / (0.115 * D), rad=-0.04)
    prof = [(0, 0.50 * D), (0.20 * D, 0.49 * D), (0.36 * D, 0.43 * D), (0.47 * D, 0.31 * D), (0.525 * D, 0.16 * D), (0.535 * D, 0.03 * D), (0.52 * D, 0.0), (0.50 * D, 0.0)]
    ob = _lathe(name, prof, segs=128, mats=[cloth])
    for p in ob.data.polygons: p.use_smooth = True
    _sphere(name + '_knot', 0.085 * D, (0.53 * D, 0.02 * D, 0.10 * D), cloth, ob, scale=(0.8, 1, 1), sub=2)
    for dz, ang in ((0.08, -20), (-0.02, -55)):
        a = math.radians(ang); p0 = (0.56 * D, 0.03 * D, 0.10 * D + dz * D)
        pts = [(p0[0] + 0.20 * D * t * math.cos(a), p0[1], p0[2] + 0.20 * D * t * math.sin(a)) for t in (0, 0.33, 0.66, 1.0)]
        t_ = _tube(name + f'_tail{ang}', pts, [0.05 * D, 0.045 * D, 0.035 * D, 0.012 * D], cloth, ob, segs=16)
        for v in t_.data.vertices: v.co.y = p0[1] + (v.co.y - p0[1]) * 0.35   # flat ribbon
    return ob
