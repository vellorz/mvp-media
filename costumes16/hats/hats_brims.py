"""C16 hat fork H2 (Dec 7 2026): Rick's BRIMMED hats as 3D meshes (bowler, tophatw, porkpie, ranger, sheriff, straw, bucket, cowboy).
Each fn(name, D) -> object; origin = band bottom centre, +Z up, front faces -Y; extra parts parented to it. D = head disc diameter (m).
Built on hat3d_base helpers (lathe, materials, hull 'ink' modifier); hatrig.py inks with Freestyle on the HATS collection.
Colours are sampled from Rick crops (sRGB) and converted to linear. Dimensions in D are by eye on the crops (HATS_NOTES_brims.md)."""
import bpy, bmesh, math
import hat3d_base as B

def lin(c): return tuple((v / 255.0) ** 2.2 for v in c)
def M(name, srgb, rough=0.5, metal=0.0, spec=0.5, coat=0.0): return B._mat(name, lin(srgb), rough=rough, metal=metal, spec=spec, coat=coat)

def tex_mat(name, srgb, srgb2, kind='weave', scale=60.0, rough=0.7):
    """procedural surface pattern mixed between two colours (straw weave = wave bands in two directions)"""
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes
    b = N['Principled BSDF']; b.inputs['Roughness'].default_value = rough
    for k in ('Specular IOR Level', 'Specular'):
        if k in b.inputs: b.inputs[k].default_value = 0.3; break
    tc = N.new('ShaderNodeTexCoord'); mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'
    mx.inputs[6].default_value = (*lin(srgb), 1); mx.inputs[7].default_value = (*lin(srgb2), 1)
    if kind == 'weave':
        w1 = N.new('ShaderNodeTexWave'); w1.wave_type = 'BANDS'; w1.bands_direction = 'X'; w1.inputs['Scale'].default_value = scale
        w2 = N.new('ShaderNodeTexWave'); w2.wave_type = 'BANDS'; w2.bands_direction = 'Y'; w2.inputs['Scale'].default_value = scale
        for w in (w1, w2): w.inputs['Distortion'].default_value = 0.0; nt.links.new(tc.outputs['Object'], w.inputs['Vector'])
        mul = N.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'
        nt.links.new(w1.outputs['Fac'], mul.inputs[0]); nt.links.new(w2.outputs['Fac'], mul.inputs[1])
        ramp = N.new('ShaderNodeMapRange'); ramp.inputs['From Min'].default_value = 0.15; ramp.inputs['From Max'].default_value = 0.7
        nt.links.new(mul.outputs[0], ramp.inputs['Value']); nt.links.new(ramp.outputs[0], mx.inputs[0])
    nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    return m

def lathe(name, prof, mats, matidx, segs=128):
    ob = B._lathe(name, prof, segs=segs, mats=mats, matidx=matidx)
    for p in ob.data.polygons: p.use_smooth = True
    es = ob.modifiers.new('edges', 'EDGE_SPLIT'); es.split_angle = math.radians(48); es.use_edge_sharp = False
    return ob

def finish(ob, D):
    B._outline(ob, 0.007 * D)   # hull kept for in-scene use; hatrig turns it off and inks with Freestyle
    for c in ob.children:
        if not any(m.name == 'ink' for m in c.modifiers): B._outline(c, 0.007 * D)
    return ob

def brim_curl(ob, rin, rout, side_up, front_dip=0.0, p=1.8, D=0.4):
    """lift the brim at the sides (x) and optionally dip it front/back (y), growing with the radius"""
    for v in ob.data.vertices:
        r = math.hypot(v.co.x, v.co.y)
        if r > rin * 1.02:
            t = min(1.0, (r - rin) / max(1e-6, rout - rin)) ** p; s = (v.co.x / r) ** 2
            v.co.z += side_up * t * s - front_dip * t * (1 - s)

def part(name, mesh_fn, mat, parent, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1)):
    mesh_fn(); o = bpy.context.object; o.name = name; o.location = loc; o.rotation_euler = rot; o.scale = scale
    o.data.materials.append(mat); o.parent = parent
    for p in o.data.polygons: p.use_smooth = True
    return o

# ---------------------------------------------------------------- bowler (Rick #03 14.3 s / #23 24.5 s)
def bowler(name='bowler', D=0.40, felt=(20, 18, 22), band=(104, 102, 110)):
    """round glossy black dome ~0.92 D wide, 0.46 D tall over the band; brim 1.40 D curled up hard at the sides; grey band 0.07 D"""
    # v4 (Dec 14, Rick #03 t16.6 measured in head widths): brim 1.11 HW (ours was 1.28), crown .83 HW, crown .31 HW tall,
    # brim a thick (~.08 HW) gently curled band, not thin up-turned wings
    cw = 0.50 * D; bw = 0.64 * D; h = 0.54 * D; t = 0.045 * D
    prof = [(0.0, h), (0.20 * D, h - 0.02 * D), (0.35 * D, h - 0.08 * D), (0.46 * D, h - 0.20 * D), (0.505 * D, h - 0.34 * D),
            (cw, 0.075 * D), (cw, 0.0), (cw + 0.02 * D, -t), (bw * 0.95, -t), (bw, -t * 0.4), (bw * 0.995, t * 0.5),
            (bw * 0.93, t * 0.5), (cw + 0.01 * D, t * 0.5), (cw * 0.96, t * 0.5), (0.0, 0.04 * D)]
    F = M(name + '_felt', felt, rough=0.28, spec=0.45, coat=0.25); G = M(name + '_band', band, rough=0.5)   # v3: less coat (v2 mirrored the sky grey)
    I = M(name + '_inner', (30, 20, 22), rough=0.9)
    n = len(prof)
    ob = lathe(name, prof, [F, G, I], lambda i: 1 if i == 5 else (2 if i >= n - 3 else 0))
    brim_curl(ob, cw, bw, 0.07 * D, 0.015 * D, p=2.0)
    return finish(ob, D)

# ---------------------------------------------------------------- white top hat (Rick #23 20.8 s rich man)
def tophatw(name='tophatw', D=0.40, felt=(240, 238, 232), band=(28, 26, 30), brimc=(30, 28, 34)):
    """white crown 0.84 D wide at the band, 0.88 D at the top, 0.72 D tall; black band 0.11 D; black brim 1.30 D, sides curled"""
    cw, ct, ch, bw = 0.42 * D, 0.44 * D, 0.72 * D, 0.65 * D
    prof = [(0.0, ch), (ct * 0.97, ch), (ct, ch - 0.012 * D), (ct * 0.99, ch * 0.55), (cw, 0.11 * D), (cw, 0.0),
            (cw + 0.02 * D, -0.025 * D), (bw * 0.93, -0.022 * D), (bw, 0.012 * D), (bw * 0.99, 0.04 * D), (bw * 0.9, 0.022 * D),
            (cw, 0.022 * D), (cw * 0.97, 0.022 * D), (0.0, 0.05 * D)]
    F = M(name + '_felt', felt, rough=0.35, spec=0.45, coat=0.2); K = M(name + '_band', band, rough=0.4, spec=0.5)
    R = M(name + '_brim', brimc, rough=0.3, spec=0.6, coat=0.3); I = M(name + '_inner', (40, 30, 30), rough=0.9)
    n = len(prof)
    def mi(i):
        if i == 4: return 1
        if 5 <= i <= 10: return 2
        if i >= n - 3: return 3
        return 0
    ob = lathe(name, prof, [F, K, R, I], mi)
    brim_curl(ob, cw, bw, 0.14 * D, 0.0, p=2.0)
    return finish(ob, D)

# ---------------------------------------------------------------- porkpie (Rick #05 0.3 s bettor; PERCHED, G130)
def porkpie(name='porkpie', D=0.40, crown=(112, 72, 44), band=(228, 208, 160), brimc=(104, 70, 46), top=(70, 44, 30)):
    """perched: brim 0.66 D wide, crown 0.48 D wide, 0.21 D tall incl. a cream band 0.09 D with a brown pinstripe on top;
    flat 'telescope' top with a recessed dent ring (dark rim, lighter floor)"""
    cw, bw, ch = 0.24 * D, 0.33 * D, 0.21 * D
    prof = [(0.0, ch - 0.035 * D), (cw * 0.80, ch - 0.035 * D), (cw * 0.86, ch), (cw, ch - 0.004 * D), (cw * 1.005, 0.135 * D),
            (cw * 1.01, 0.09 * D), (cw * 1.015, 0.012 * D), (cw * 1.02, 0.0), (cw + 0.012 * D, -0.012 * D), (bw * 0.94, -0.012 * D),
            (bw, 0.004 * D), (bw * 0.98, 0.018 * D), (cw * 1.02, 0.014 * D), (cw * 0.96, 0.014 * D), (0.0, 0.03 * D)]
    T = M(name + '_top', top, rough=0.6); C = M(name + '_crown', crown, rough=0.55, spec=0.4)
    Bd = M(name + '_band', band, rough=0.45, spec=0.5); R = M(name + '_brim', brimc, rough=0.55); I = M(name + '_inner', (40, 28, 22), rough=0.9)
    n = len(prof)
    def mi(i):
        if i <= 1: return 0
        if i in (2, 3): return 1
        if i == 4: return 1           # brown crown above the band (Rick: brown upper half)
        if i == 5: return 2           # cream band 0.09-0.115... recoloured below
        if i == 6: return 2
        if 7 <= i <= 11: return 3
        return 4
    ob = lathe(name, prof, [T, C, Bd, R, I], mi)
    # the stripe: recolour a thin ring of band faces just under the crown top edge
    st = M(name + '_stripe', (120, 80, 48), rough=0.5); ob.data.materials.append(st); si = len(ob.data.materials) - 1
    for p in ob.data.polygons:
        z = p.center.z
        if p.material_index == 2 and (z > 0.10 * D or z < 0.03 * D): p.material_index = si
    brim_curl(ob, cw, bw, 0.03 * D, 0.0, p=2.0)
    return finish(ob, D)

# ---------------------------------------------------------------- shared campaign/cowboy body
def _western(name, D, felt, bandc, cw, ch, bw, crease, pinch, side_up, front_dip, rough=0.6, edge=None, felt2=None):
    prof = [(0.0, ch - crease), (0.10 * D, ch - crease * 0.6), (0.20 * D, ch - 0.01 * D), (cw * 0.96, ch - 0.06 * D), (cw * 1.0, ch * 0.55),
            (cw * 1.04, 0.085 * D), (cw * 1.05, 0.0), (cw + 0.03 * D, -0.018 * D), (bw * 0.95, -0.02 * D), (bw, 0.0), (bw * 0.99, 0.016 * D),
            (bw * 0.94, 0.012 * D), (cw * 1.06, 0.012 * D), (cw * 1.0, 0.012 * D), (0.0, 0.04 * D)]
    F = M(name + '_felt', felt, rough=rough, spec=0.35); Bd = M(name + '_band', bandc, rough=0.55)
    I = M(name + '_inner', (60, 40, 30), rough=0.9); E = M(name + '_edge', edge or felt, rough=rough * 0.8)
    U = M(name + '_under', felt2 or tuple(int(v * 0.72) for v in felt), rough=rough)
    n = len(prof)
    def mi(i):
        if i == 5: return 1
        if i in (6, 7): return 4            # brim underside darker (Rick: shade under the brim)
        if i == 8: return 4
        if i in (9, 10): return 3           # light edge glint
        if i >= n - 3: return 2
        return 0
    ob = lathe(name, prof, [F, Bd, I, E, U], mi)
    for v in ob.data.vertices:
        r = math.hypot(v.co.x, v.co.y)
        if r < cw * 1.02 and v.co.z > ch * 0.45:   # crown: front pinch (narrower toward the top front) + centre crease
            k = (v.co.z - ch * 0.45) / (ch * 0.55)
            if v.co.y < 0: v.co.x *= 1.0 - pinch * k * (-v.co.y / max(1e-6, r))
            v.co.z -= crease * 0.6 * k * math.exp(-(v.co.x / (0.10 * D)) ** 2)
    brim_curl(ob, cw * 1.05, bw, side_up, front_dip, p=1.7)
    return ob

# ---------------------------------------------------------------- cowboy (Rick #07 10.0 s, tan cattleman)
def cowboy(name='cowboy', D=0.40):
    """cream/tan felt; crown 0.54 D wide, 0.42 D tall, centre crease + front pinch (two humps from the front); brim 1.78 D, nearly flat
    with the tips curling up; brown band with a light stripe; light brim top, darker underside"""
    ob = _western(name, D, felt=(232, 212, 160), bandc=(150, 106, 62), cw=0.27 * D, ch=0.47 * D, bw=0.92 * D, crease=0.08 * D,
                  pinch=0.26, side_up=0.14 * D, front_dip=0.03 * D, rough=0.62, edge=(246, 232, 196), felt2=(196, 170, 120))
    st = M(name + '_stripe', (232, 196, 140), rough=0.5); ob.data.materials.append(st); si = len(ob.data.materials) - 1
    for p in ob.data.polygons:
        if p.material_index == 1 and p.center.z > 0.055 * D: p.material_index = si
    return finish(ob, D)

# ---------------------------------------------------------------- ranger (Rick #23 1.8 s prospector, campaign hat + lamp badge)
def ranger(name='ranger', D=0.40):
    """olive-brown campaign hat: crown 0.74 D wide, 0.36 D tall, rounded with a soft centre crease; brim 1.76 D, flat, slight side curl,
    light edge glint; dark band 0.08 D; gold miner's lamp badge (ring + white lens + small block below) centred on the crown front"""
    ob = _western(name, D, felt=(122, 96, 58), bandc=(70, 52, 34), cw=0.37 * D, ch=0.36 * D, bw=0.90 * D, crease=0.02 * D,
                  pinch=0.0, side_up=0.09 * D, front_dip=0.02 * D, rough=0.55, edge=(196, 170, 120), felt2=(92, 70, 42))
    gold = M(name + '_gold', (226, 170, 50), rough=0.3, metal=0.6); white = M(name + '_lens', (250, 246, 230), rough=0.2)
    yb = -0.37 * D * 1.03
    part(name + '_badge', lambda: bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.075 * D, depth=0.03 * D), gold, ob,
         loc=(0, yb, 0.20 * D), rot=(math.pi / 2, 0, 0))
    part(name + '_lens', lambda: bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.045 * D, depth=0.035 * D), white, ob,
         loc=(0, yb - 0.006 * D, 0.20 * D), rot=(math.pi / 2, 0, 0))
    part(name + '_lamp', lambda: bpy.ops.mesh.primitive_cube_add(size=1), gold, ob, loc=(0, yb + 0.004 * D, 0.10 * D), scale=(0.06 * D, 0.03 * D, 0.06 * D))
    return finish(ob, D)

# ---------------------------------------------------------------- sheriff (Rick #24 22.3 s, brown cowboy + sunglasses on the crown)
def sheriff(name='sheriff', D=0.40):
    """brown felt cowboy: crown 0.62 D wide, 0.40 D tall, pinched; brim 1.55 D curled up at the sides, dipped front; dark band;
    gold-rimmed aviator sunglasses with amber lenses resting on the crown front"""
    ob = _western(name, D, felt=(118, 78, 46), bandc=(62, 40, 26), cw=0.36 * D, ch=0.42 * D, bw=0.80 * D, crease=0.025 * D,
                  pinch=0.0, side_up=0.16 * D, front_dip=0.04 * D, rough=0.5, edge=(170, 120, 76), felt2=(84, 54, 32))
    gold = M(name + '_rim', (214, 168, 70), rough=0.25, metal=0.8); lens = M(name + '_lens', (240, 190, 80), rough=0.1, spec=0.8)
    y = -0.36 * D * 1.02
    for sx in (-1, 1):
        part(name + '_ring%d' % sx, lambda: bpy.ops.mesh.primitive_torus_add(major_radius=0.095 * D, minor_radius=0.013 * D, major_segments=40, minor_segments=10),
             gold, ob, loc=(sx * 0.12 * D, y - 0.01 * D, 0.15 * D), rot=(math.pi / 2 + 0.25, 0, 0))
        part(name + '_glass%d' % sx, lambda: bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=0.088 * D, depth=0.008 * D), lens, ob,
             loc=(sx * 0.12 * D, y - 0.01 * D, 0.15 * D), rot=(math.pi / 2 + 0.25, 0, 0))
    part(name + '_bridge', lambda: bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.008 * D, depth=0.05 * D), gold, ob,
         loc=(0, y - 0.03 * D, 0.19 * D), rot=(0, math.pi / 2, 0))
    return finish(ob, D)

# ---------------------------------------------------------------- straw (Rick #05 17.8 s farmer)
def straw(name='straw', D=0.40):
    """wide woven straw: brim 1.92 D, flat with the rim drooping a little; low dome crown 0.62 D wide, 0.30 D tall; blue band 0.09 D
    with a lighter blue stripe; three straw strands poking up from the crown top"""
    cw, ch, bw = 0.32 * D, 0.34 * D, 0.96 * D
    prof = [(0.0, ch), (0.15 * D, ch - 0.015 * D), (0.25 * D, ch - 0.06 * D), (0.31 * D, ch - 0.13 * D), (cw, 0.13 * D),
            (cw * 1.01, 0.065 * D), (cw * 1.02, 0.0), (cw + 0.02 * D, -0.010 * D), (bw * 0.96, -0.03 * D), (bw, -0.027 * D),
            (bw * 0.99, -0.017 * D), (bw * 0.94, -0.02 * D), (cw * 1.03, 0.012 * D), (cw, 0.012 * D), (0.0, 0.04 * D)]
    S = tex_mat(name + '_straw', (238, 208, 116), (196, 156, 70), scale=90.0)
    Bd = M(name + '_band', (40, 100, 196), rough=0.5); Bl = M(name + '_band2', (110, 170, 232), rough=0.5)
    U = tex_mat(name + '_under', (206, 170, 92), (170, 130, 60), scale=90.0); I = M(name + '_inner', (120, 90, 50), rough=0.9)
    n = len(prof)
    def mi(i):
        if i == 4: return 2
        if i == 5: return 1
        if i in (6, 7): return 3
        if i >= n - 3: return 4
        return 0
    ob = lathe(name, prof, [S, Bd, Bl, U, I], mi)
    brim_curl(ob, cw, bw, -0.05 * D, 0.05 * D, p=2.2)   # Rick's straw brim droops at the rim
    sm = M(name + '_strand', (236, 206, 100), rough=0.6)
    for k, (ax, ay) in enumerate(((-0.25, 0.05), (0.0, 0.0), (0.25, -0.05))):
        part(name + '_s%d' % k, lambda: bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.016 * D, depth=0.22 * D), sm, ob,
             loc=(ax * 0.20 * D, 0, ch + 0.09 * D), rot=(ay, ax, 0))
    return finish(ob, D)

# ---------------------------------------------------------------- bucket (Rick #11 7.3 s fisherman, lures)
def bucket(name='bucket', D=0.40):
    """olive bucket hat: crown 0.92 D wide, 0.48 D tall, rounded top; dark olive band 0.08 D; short brim sloping DOWN to 1.48 D;
    five fishing lures (glossy two-colour capsules with a white hook) on the crown and band"""
    cw, ch, bw = 0.52 * D, 0.52 * D, 0.82 * D
    prof = [(0.0, ch), (0.20 * D, ch - 0.01 * D), (0.36 * D, ch - 0.05 * D), (0.44 * D, ch - 0.14 * D), (cw, 0.17 * D),
            (cw * 1.01, 0.09 * D), (cw * 1.02, 0.0), (cw + 0.01 * D, -0.015 * D), (bw * 0.96, -0.11 * D), (bw, -0.12 * D),
            (bw * 0.99, -0.10 * D), (bw * 0.95, -0.095 * D), (cw * 1.02, 0.01 * D), (cw * 0.98, 0.01 * D), (0.0, 0.04 * D)]
    F = M(name + '_cloth', (124, 134, 52), rough=0.75, spec=0.3); Bd = M(name + '_band', (78, 84, 36), rough=0.8)
    U = M(name + '_under', (92, 100, 38), rough=0.8); I = M(name + '_inner', (60, 64, 30), rough=0.9)
    n = len(prof)
    def mi(i):
        if i == 5: return 1
        if i in (6, 7, 8): return 0 if i == 7 else 2
        if i >= n - 3: return 3
        return 0
    ob = lathe(name, prof, [F, Bd, U, I], mi)
    wh = M(name + '_hook', (246, 246, 246), rough=0.3)
    lures = [((46, 120, 220), (130, 210, 240), -0.20, 0.30), ((60, 170, 60), (180, 230, 90), 0.28, 0.34),
             ((236, 90, 50), (250, 190, 70), -0.32, 0.12), ((240, 120, 160), (250, 210, 220), -0.05, 0.08), ((250, 150, 40), (250, 220, 120), 0.18, 0.10)]
    for k, (c1, c2, u, z) in enumerate(lures):
        a = math.asin(max(-0.95, min(0.95, u / 0.52))); r = cw * (0.98 if z > 0.15 else 1.04) if z < 0.4 else cw
        x, y = r * math.sin(a), -r * math.cos(a)
        body = part(name + '_l%d' % k, lambda: bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=1), M(name + '_lc%d' % k, c1, rough=0.15, spec=0.8, coat=0.8), ob,
                    loc=(x, y - 0.03 * D, z * D), rot=(0, 0.3 * (1 if k % 2 else -1), -a), scale=(0.10 * D, 0.035 * D, 0.045 * D))
        part(name + '_lt%d' % k, lambda: bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=1), M(name + '_lt%d' % k, c2, rough=0.2, spec=0.6), ob,
             loc=(x + 0.04 * D * math.cos(a), y - 0.045 * D, z * D + 0.01 * D), rot=(0, 0, -a), scale=(0.03 * D, 0.02 * D, 0.022 * D))
        part(name + '_h%d' % k, lambda: bpy.ops.mesh.primitive_torus_add(major_radius=0.018 * D, minor_radius=0.004 * D, major_segments=16, minor_segments=6), wh, ob,
             loc=(x, y - 0.05 * D, z * D - 0.05 * D), rot=(math.pi / 2, 0, -a))
    return finish(ob, D)
