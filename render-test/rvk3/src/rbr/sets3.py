# ===== rvk3 sets (Reykjavik Christmas book flood, Dec 4 2026): true 3D sets (481/485), CC0 Poly Haven props (510-516, licences in ASSETS_LICENSES.md) =====
# exec'd by scene_rvk3.py after the helpers. Set letters: L lane (x 0), Y toy shop (x 100), A book shop (x 200), W harbour quay/customs/market (x 300),
# G print shop (x 400), D country road (x 500), N living room (x 600), F fisherman's cabin (x 700), M modern street (x 800).
PH = '/root/cc/ph/'
PROPLOG = []
def ph(model, name, loc, rotz_deg, size, axis='z', tag='', coll=None):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=f'{PH}{model}/{model}.gltf')
    new = [o for o in bpy.data.objects if o not in before]
    tc = coll or sc.collection
    root = bpy.data.objects.new(name, None); tc.objects.link(root)
    for o in new:
        for c in list(o.users_collection): c.objects.unlink(o)
        tc.objects.link(o)
        if o.parent is None: o.parent = root
        if o.type == 'MESH': o.name = f'{name}_{tag}{o.name}'; o.pass_index = 0; o['noink'] = 1
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for o in new if o.type == 'MESH' for c in o.bound_box]
    mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts))); mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    dim = {'x': mx.x - mn.x, 'y': mx.y - mn.y, 'z': mx.z - mn.z}[axis]; k = size / max(dim, 1e-4)
    for o in new:
        if o.parent is root: o.location -= Vector(((mn.x + mx.x) / 2, (mn.y + mx.y) / 2, mn.z))
    root.scale = (k, k, k); root.location = loc; root.rotation_euler = (0, 0, math.radians(rotz_deg))
    PROPLOG.append((model, name, round(k, 3))); return root
def stone(n, c, s, col=(206, 198, 184), rough=0.75, bv=0.02, coll=None):
    return box(n, c, s, flat('stone%d_%d' % (col[0], col[1]), lin(col), rough), coll=coll, bv=bv)
def sun3(name, rot, col, angle=1.5):
    bpy.ops.object.light_add(type='SUN', rotation=rot); s_ = bpy.context.object; s_.name = name; s_.data.angle = math.radians(angle); s_.data.color = col; s_.data.energy = 0.0; return s_
def building(n, x, y, w_, h_, img, depth=6.0, emit=0.22, roof=(150, 60, 50), rotz=0.0, snowroof=True):
    """3D house: wall block + painted facade card + gabled tin roof (+ snow cap); rotz=pi faces +y"""
    s_ = -1 if abs(rotz) < 1e-3 else 1
    yb = y - s_ * depth / 2
    box(n + '_blk', (x, yb, h_ / 2), (w_, depth, h_), flat(n + '_wall', lin((206, 190, 168)), 0.9), bv=0.02)
    o = card(n + '_fac', (x, y + s_ * 0.012, h_ / 2), w_, h_, img, emit=emit); o.rotation_euler = (0, 0, rotz)
    rm = flat('tinroof%d' % roof[0], lin(roof), 0.45, metal=0.3)
    for sd in (-1, 1):
        r_ = box(f'{n}_roof{sd}', (x, yb + sd * depth / 4, h_ + 0.75), (w_ + 0.3, depth / 2 * 1.12, 0.08), rm, bv=0.01); r_.rotation_euler = (math.radians(-sd * 28), 0, 0)
        if snowroof:
            s2 = box(f'{n}_snow{sd}', (x, yb + sd * depth / 4, h_ + 0.83), (w_ + 0.32, depth / 2 * 1.1, 0.1), flat('snowcap', lin((240, 244, 252)), 0.9), bv=0.04); s2.rotation_euler = (math.radians(-sd * 28), 0, 0)
    for sd in (-1, 1): box(f'{n}_gable{sd}', (x + sd * w_ / 2, yb, h_ + 0.4), (0.12, depth * 0.95, 0.8), flat(n + '_wall', lin((206, 190, 168)), 0.9), bv=0.01)
    return o
def bookstack(n, c, k, rotz=0.0, coll=None, seed=0):
    """a real 3D stack of k books (boxes with cloth colours, page edges) - hero/held books are meshes (510)"""
    rr = random.Random(seed); z = c[2]; out = []
    cols = [(150, 40, 44), (40, 70, 120), (50, 110, 70), (200, 160, 60), (110, 60, 110), (180, 90, 50)]
    for i in range(k):
        h = 0.035 + rr.random() * 0.02; w = 0.17 + rr.random() * 0.05; d = 0.23 + rr.random() * 0.04
        b = box(f'{n}_{i}', (c[0] + rr.uniform(-0.012, 0.012), c[1] + rr.uniform(-0.012, 0.012), z + h / 2), (w, d, h), flat('cloth%d' % i, lin(cols[(i + seed) % len(cols)]), 0.6), coll=coll, bv=0.004)
        b.rotation_euler = (0, 0, rotz + rr.uniform(-0.12, 0.12)); z += h; out.append(b)
    return out
def xtree(n, c, h, coll=None, lights=True):
    """stylised Christmas tree: 4 stacked cones + star + warm bulbs (fir_tree_01 is 465 MB, too heavy)"""
    g = flat('firgreen', lin((40, 96, 60)), 0.8)
    for i in range(4):
        r_ = 0.62 * h / 2.0 * (1 - i * 0.2); cyl(f'{n}_c{i}', (c[0], c[1], c[2] + 0.35 * h / 2 + i * 0.22 * h), r_, 0.36 * h, g, v=24, r2=0.04, coll=coll)
    cyl(f'{n}_trunk', (c[0], c[1], c[2] + 0.1), 0.06, 0.25, flat('trunk', lin((90, 60, 40)), 0.8), v=12, coll=coll)
    sph(f'{n}_star', (c[0], c[1], c[2] + h + 0.02), 0.07, flat('star', lin((255, 214, 90)), 0.3, emit=6.0), coll=coll).visible_shadow = False
    B = []
    if lights:
        rr = random.Random(len(n))
        for k in range(26):
            t = rr.random(); zz = c[2] + 0.1 * h + t * 0.82 * h; rad = 0.62 * h / 2.0 * (1 - t) * 0.92 + 0.03; a = rr.random() * 6.283
            if math.sin(a) > 0.6: continue
            col = rr.choice([(255, 210, 120), (255, 90, 80), (120, 200, 255), (255, 240, 200)])
            b = sph(f'{n}_bulb{k}', (c[0] + rad * math.cos(a), c[1] + rad * math.sin(a), zz), 0.022, flat('bulb%d' % col[0], lin(col), 0.3, emit=8.0), coll=coll); b.visible_shadow = False; B.append(b)
    return B
def frostwin(n, c, w, h, rotz=0.0, glow=0.9):
    """shop window: wooden frame, muntins, warm glass card"""
    fr = flat('winwood', lin((70, 46, 30)), 0.6)
    for sd in (-1, 1):
        box(f'{n}_fs{sd}', (c[0] + sd * w / 2, c[1], c[2]), (0.08, 0.12, h + 0.08), fr, bv=0.01)
        box(f'{n}_fh{sd}', (c[0], c[1], c[2] + sd * h / 2), (w + 0.08, 0.12, 0.08), fr, bv=0.01)
    box(f'{n}_mx', (c[0], c[1], c[2]), (0.04, 0.1, h), fr, bv=0.005); box(f'{n}_mz', (c[0], c[1], c[2]), (w, 0.1, 0.04), fr, bv=0.005)
    g = card(n + '_glass', (c[0], c[1] + 0.03, c[2]), w, h, 'win_night', emit=glow); g.rotation_euler = (0, 0, rotz); g.visible_shadow = False; return g
def water_mat(name='water8', base=(18, 62, 74)):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; Lk = nt.links.new
    bs = N['Principled BSDF']; bs.inputs['Base Color'].default_value = (*lin(base), 1); bs.inputs['Roughness'].default_value = 0.07
    bs.inputs['Specular IOR Level'].default_value = 0.7
    tc = N.new('ShaderNodeTexCoord'); nz = N.new('ShaderNodeTexNoise'); nz.noise_dimensions = '4D'; nz.inputs['Scale'].default_value = 1.6; nz.inputs['Detail'].default_value = 6
    Lk(tc.outputs['Object'], nz.inputs['Vector'])
    wv = N.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value = 0.35; wv.inputs['Distortion'].default_value = 6; Lk(tc.outputs['Object'], wv.inputs['Vector'])
    ad = N.new('ShaderNodeMath'); ad.operation = 'ADD'; Lk(nz.outputs['Fac'], ad.inputs[0]); Lk(wv.outputs['Fac'], ad.inputs[1])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.35; bp.inputs['Distance'].default_value = 0.4; Lk(ad.outputs[0], bp.inputs['Height']); Lk(bp.outputs['Normal'], bs.inputs['Normal'])
    for f_, w_ in ((0, 0.0), (END, END / 45.0)):   # the swell moves (owner liked the Cape Cod water)
        nz.inputs['W'].default_value = w_; nz.inputs['W'].keyframe_insert('default_value', frame=f_)
        wv.inputs['Phase Offset'].default_value = w_ * 2.0; wv.inputs['Phase Offset'].keyframe_insert('default_value', frame=f_)
    if nt.animation_data and nt.animation_data.action:
        for fc in nt.animation_data.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
    return m
SNOWM = surf('snow_rvk', 'snow_rvk', (4, 4))
# ======================= world (sky seen by camera = screen-space gradient; lighting = flat colour) =======================
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; BG = w.node_tree.nodes['Background']
BG.inputs['Color'].default_value = (*lin((150, 176, 214)), 1); BG.inputs['Strength'].default_value = 0.45
_wn = w.node_tree.nodes; _wl = w.node_tree.links; _tc = _wn.new('ShaderNodeTexCoord'); _sxw = _wn.new('ShaderNodeSeparateXYZ'); _wl.new(_tc.outputs['Window'], _sxw.inputs[0])
_cr = _wn.new('ShaderNodeValToRGB'); _wl.new(_sxw.outputs['Y'], _cr.inputs['Fac']); _e = _cr.color_ramp.elements
_e[0].position = 0.55; _e[0].color = (*lin((250, 196, 150)), 1); _e[1].position = 1.0; _e[1].color = (*lin((40, 60, 140)), 1); _m = _e.new(0.78); _m.color = (*lin((150, 150, 210)), 1)
_bg2 = _wn.new('ShaderNodeBackground'); _wl.new(_cr.outputs['Color'], _bg2.inputs['Color'])
_lp = _wn.new('ShaderNodeLightPath'); _mx = _wn.new('ShaderNodeMixShader'); _wl.new(_lp.outputs['Is Camera Ray'], _mx.inputs['Fac'])
_wl.new(BG.outputs[0], _mx.inputs[1]); _wl.new(_bg2.outputs[0], _mx.inputs[2]); _wl.new(_mx.outputs[0], _wn['World Output'].inputs['Surface'])
for f_, s_ in ((0, 0.45), (1261, 0.12), (1449, 0.3), (1507, 0.1)):   # night shots: low sky fill
    BG.inputs['Strength'].default_value = s_; BG.inputs['Strength'].keyframe_insert('default_value', frame=f_)
def gradsky(n, loc, w_, h_, cols):
    """sky card painted in screen space (rule 485 backdrop): warm horizon -> deep zenith"""
    o = card(n, loc, w_, h_, 'sky_dusk', emit=1.0); o.visible_shadow = False; o['fly'] = 1
    m = bpy.data.materials.new(n + '_grad'); m.use_nodes = True; N = m.node_tree.nodes; Lk = m.node_tree.links.new; N.clear()
    tc = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); rp = N.new('ShaderNodeValToRGB'); em = N.new('ShaderNodeEmission'); ou = N.new('ShaderNodeOutputMaterial')
    Lk(tc.outputs['Window'], sx.inputs[0]); Lk(sx.outputs['Y'], rp.inputs['Fac']); Lk(rp.outputs['Color'], em.inputs['Color']); Lk(em.outputs[0], ou.inputs['Surface'])
    el = rp.color_ramp.elements; el[0].position = cols[0][0]; el[0].color = (*lin(cols[0][1]), 1); el[1].position = cols[-1][0]; el[1].color = (*lin(cols[-1][1]), 1)
    for p_, c_ in cols[1:-1]: e_ = el.new(p_); e_.color = (*lin(c_), 1)
    o.data.materials.clear(); o.data.materials.append(m); return o
# ======================= SET L: snowy old-town lane at dusk (x=0) - hook: kids at the empty toy window, the bookseller at his door =======================
LX = 0
box('L_ground', (LX, -2, -0.05), (70, 30, 0.1), SNOWM, bv=0)['noink'] = 1
box('L_road', (LX, -2.2, 0.0), (70, 3.4, 0.02), surf('cobbles_slz', 'cobbles_slz', (3, 3), rough=0.35), bv=0)['noink'] = 1   # wet cobbles, low roughness: the reflective hero surface (420)
for i, (x, img, h) in enumerate(((-14, 'facR0', 7.5), (-7.5, 'facR1', 8.5), (7.5, 'facR3', 8.0), (14, 'facR4', 7.0), (-21, 'facR2', 8.0), (21, 'facR0', 7.5))):
    building(f'L_b{i}', LX + x, 1.0, 6.4, h, img, roof=((150, 50, 46), (60, 90, 110), (200, 160, 60), (70, 110, 80), (150, 50, 46), (60, 90, 110))[i])
building('L_toyshop', LX - 1.0, 1.0, 6.0, 8.0, 'facR2', roof=(60, 90, 110))   # toy shop (left) + book shop share one long front
TOYWIN = frostwin('L_toywin', (LX - 2.0, 0.93, 1.4), 1.6, 1.3)
card('L_toysign', (LX - 2.0, 0.92, 2.55), 1.4, 0.32, 'sign_langs', emit=0.5, ink=True)
box('L_bookdoor', (LX + 1.3, 0.96, 1.1), (1.0, 0.1, 2.2), flat('doorgreen', lin((40, 90, 70)), 0.5), bv=0.02)
card('L_booksign', (LX + 1.3, 0.92, 2.55), 1.5, 0.32, 'sign_bokabud', emit=0.5, ink=True)
for i, x in enumerate((-9, -3.8, 4.6, 10)):
    ph('street_lamp_01', f'L_lamp{i}', (LX + x, -0.3, 0), 0, 3.8, 'z')
LAMPL = []
for i, x in enumerate((-9, -3.8, 4.6, 10)):
    LAMPL.append(plight(f'L_lampglow{i}', (LX + x, -0.3, 3.45), 140, (1.0, 0.72, 0.42), 0.15, 'POINT', shadow=False))
for i in range(8): sph(f'L_drift{i}', (LX - 9 + i * 2.6, 0.55 + R.uniform(-0.1, 0.1), 0.0), 0.45 + R.uniform(0, 0.25), flat('snowdrift', lin((236, 240, 250)), 0.9), sc_=(1.6, 0.7, 0.4))
ph('wooden_bucket_01', 'L_bucket', (LX + 2.4, 0.5, 0), 20, 0.42, 'z'); ph('Lantern_01', 'L_lantern', (LX + 0.6, 0.62, 0), 0, 0.42, 'z')
for i, x in enumerate((-12, -4.5, 4, 12)): building(f'L_n{i}', LX + x, -5.6, 6.4, 7.5, f'facR{(i + 1) % 5}', rotz=math.pi, roof=((70, 110, 80), (150, 50, 46), (200, 160, 60), (60, 90, 110))[i])
card('L_esja', (LX, 60, 6), 150, 22, 'esja_day', emit=0.7).visible_shadow = False
gradsky('L_sky', (LX, 70, 22), 200, 46, [(0.5, (250, 186, 140)), (0.72, (200, 150, 190)), (1.0, (44, 56, 130))])
SUNL = sun3('sunL', (math.radians(80), 0, math.radians(-30)), (1.0, 0.66, 0.42), 2.0)   # dusk: low warm sun raking down the lane
T_SUNL = DS.sun_target(SUNL)
# ======================= SET Y: toy shop interior (x=100) - bare shelves, one rubber duck, a cobweb =======================
YX = 100
room(YX, 6.0, 5.6, 3.2, surf('wp_shop', 'wp_shop', (2, 2)), surf('wood_rvk', 'wood_rvk', (1.6, 1.6)), win=('L', 0.2, 1.6, 0.9, 2.4))
KEY_Y = spot_at('Y_key', (YX - 4.2, 0.2, 2.6), (YX + 0.2, 0.5, 0.3), 1800, col=(0.9, 0.85, 1.0), angle=60)
plight('Y_fill', (YX + 1.0, -2.2, 2.5), 110, (1.0, 0.86, 0.7), 3.0, 'AREA', shadow=False).rotation_euler = (math.radians(70), 0, math.radians(160))
ph('wooden_display_shelves_01', 'Y_shelfA', (YX - 1.3, 2.6, 0), 90, 2.0, 'z'); ph('wooden_bookshelf_worn', 'Y_shelfB', (YX + 1.4, 2.45, 0), 0, 1.4, 'x')
box('Y_counter', (YX + 0.6, 0.9, 0.5), (2.0, 0.6, 1.0), flat('counterwood', lin((120, 80, 50)), 0.6), bv=0.02)
ph('rubber_duck_toy', 'Y_duck', (YX - 1.3, 2.3, 1.02), 200, 0.14, 'z')
ph('CashRegister_01', 'Y_register', (YX + 1.1, 0.9, 1.0), 180, 0.42, 'x')
ph('wall_clock', 'Y_clock', (YX - 0.1, 2.74, 2.4), 0, 0.42, 'z')
COBWEB = card('Y_cobweb', (YX - 1.85, 2.55, 2.4), 0.6, 0.6, 'cobweb', emit=0.3); COBWEB['noink'] = 1
T_Y = DS.lamp_target(KEY_Y, 'SHT_Y')
# ======================= SET A: the bookseller's shop (x=200) - book walls, register, lamp; bright (S10) and dim (S12) =======================
AX = 200
room(AX, 6.8, 6.0, 3.4, surf('wp_shop', 'wp_shop', (2, 2)), surf('wood_rvk', 'wood_rvk', (1.6, 1.6)), win=('R', 0.3, 1.6, 0.9, 2.5))
KEY_A = spot_at('A_key', (AX + 4.4, 0.3, 2.6), (AX + 0.2, 0.6, 0.3), 2200, angle=60)
plight('A_fill', (AX - 1.0, -2.4, 2.6), 140, (0.92, 0.9, 1.0), 3.5, 'AREA', shadow=False).rotation_euler = (math.radians(70), 0, math.radians(200))
for i, x in enumerate((-2.3, -0.8, 0.7)): ph('wooden_bookshelf_worn', f'A_shelf{i}', (AX + x, 2.7, 0), 0, 1.4, 'x')
for i, x in enumerate((-2.3, -0.8, 0.7)):
    for j, z in enumerate((0.35, 0.8, 1.25, 1.7)):
        for b_ in range(7):
            box(f'A_bk{i}_{j}_{b_}', (AX + x - 0.55 + b_ * 0.16, 2.62, z + 0.13), (0.06 + (b_ % 3) * 0.015, 0.2, 0.26 - (b_ % 2) * 0.04),
                flat('spine%d' % ((i + j + b_) % 6), lin([(150, 40, 44), (40, 70, 120), (50, 110, 70), (200, 160, 60), (110, 60, 110), (180, 90, 50)][(i + j + b_) % 6]), 0.6), bv=0.004)['noink'] = 1
box('A_counter', (AX + 1.6, 1.0, 0.5), (1.6, 0.6, 1.0), flat('counterwood', lin((120, 80, 50)), 0.6), bv=0.02)
ph('CashRegister_01', 'A_register', (AX + 1.9, 1.0, 1.0), 180, 0.42, 'x')
ph('vintage_oil_lamp', 'A_oillamp', (AX + 1.2, 1.05, 1.0), 0, 0.45, 'z')
ph('book_encyclopedia_set_01', 'A_encyc', (AX + 2.1, 2.7, 1.0), 0, 0.6, 'x')
ph('painted_wooden_cabinet', 'A_cabinet', (AX + 2.6, 2.7, 0), 0, 1.2, 'x')
ph('mantel_clock_01', 'A_mclock', (AX + 2.6, 2.7, 1.33), 0, 0.34, 'x')
PHOTO = frame_pic('A_photo', (AX - 3.32, 0.6, 1.75), 0.9, 0.62, 'sea', rotz=math.pi / 2)   # the framed harbour photo (S12 dive)
bpy.data.objects['A_photo_fr'].rotation_euler = (0, 0, math.pi / 2); bpy.data.objects['A_photo_fr'].location = (AX - 3.34, 0.6, 1.75)
CALA = []
for k, y in enumerate((1946, 1951, 1957, 1963)): CALA.append(card(f'A_cal{y}', (AX - 1.55, 2.98, 2.45), 0.5, 0.62, f'cal{y}', emit=0.35, ink=True))
TOWER = []   # the #1 book tower (scale-breaking chart, rule 424): grows in S10
for k in range(14):
    b = box(f'A_tower{k}', (AX - 0.2, 1.2, 0.06 + k * 0.12), (0.5, 0.36, 0.11), flat('tower%d' % (k % 6), lin([(150, 40, 44), (40, 70, 120), (50, 110, 70), (200, 160, 60), (110, 60, 110), (180, 90, 50)][k % 6]), 0.55), bv=0.008); TOWER.append(b)
box('A_toypile', (AX - 1.25, 1.25, 0.12), (0.4, 0.3, 0.24), flat('toybox', lin((200, 190, 170)), 0.7), bv=0.02)
ph('rubber_duck_toy', 'A_duck', (AX - 1.25, 1.25, 0.24), 160, 0.12, 'z')
card('A_no1', (AX - 0.2, 0.98, 1.95), 0.42, 0.42, 'fx_pop', emit=0.5)
T_A = DS.lamp_target(KEY_A, 'SHT_A')
# ======================= SET W: harbour quay (x=300): customs gate (W-8), ship, fish-market stall (W+8); day (S03-S05) and foggy night (S13) =======================
WX = 300
box('W_quay', (WX, -3.0, -0.25), (70, 12, 0.5), surf('cobbles_slz', 'cobbles_slz', (2.5, 2.5), rough=0.5), bv=0)['noink'] = 1
box('W_snow', (WX, -7.5, 0.02), (70, 3, 0.06), SNOWM, bv=0)['noink'] = 1
stone('W_edge', (WX, 2.8, -0.2), (70, 0.5, 0.6), (150, 146, 140))
WATER = plane('W_water', (WX, 40.0, -1.2), 180, 75, water_mat('waterW', (22, 52, 70)), horiz=True); WATER['noink'] = 1
for i, x in enumerate((-12.0, -4.0, 3.5, 11.0)): cyl(f'W_bollard{i}', (WX + x, 2.4, 0.25), 0.16, 0.5, flat('iron', lin((52, 62, 58)), 0.6), v=16); sph(f'W_bollcap{i}', (WX + x, 2.4, 0.52), 0.19, flat('iron', lin((52, 62, 58)), 0.6), sc_=(1, 1, 0.5))
ph('dutch_ship_large_01', 'W_ship', (WX - 2.0, 10.5, -1.6), 180, 28.0, 'x')
ph('modular_wooden_pier', 'W_pier', (WX + 16.0, 10.0, -1.4), 0, 16.0, 'y')
ph('lifebuoy', 'W_lifebuoy', (WX + 1.2, 2.3, 0.65), 0, 0.75, 'z'); cyl('W_buoypost', (WX + 1.2, 2.38, 0.7), 0.06, 1.4, flat('postwood', lin((110, 76, 48)), 0.8), v=10)
ph('ocean_buoy', 'W_seabuoy', (WX + 9.0, 18.0, -1.3), 0, 2.2, 'z'); ph('lateral_sea_marker', 'W_marker', (WX - 15.0, 16.0, -1.3), 0, 3.0, 'z')
for i, x in enumerate((-16, -8.5, 0, 8.5, 16)): building(f'W_ware{i}', WX + x, -9.4, 7.0, 7.0 + (i % 2) * 1.5, f'facN{i % 3}', depth=5.0, rotz=math.pi, roof=((150, 50, 46), (60, 90, 110), (200, 160, 60), (70, 110, 80), (150, 50, 46))[i])
# customs gate (W-8): hut, striped barrier arm (pivot empty), sign TOLLUR, gift crates with stencilled toys
CX_ = WX - 8.0
box('W_hut', (CX_ - 2.2, 0.4, 1.2), (1.8, 1.6, 2.4), flat('hutred', lin((170, 50, 44)), 0.6), bv=0.03)
box('W_hutroof', (CX_ - 2.2, 0.4, 2.48), (2.1, 1.9, 0.14), flat('tinroof60', lin((60, 70, 80)), 0.45, metal=0.3), bv=0.02)
card('W_tollur', (CX_ - 2.2, -0.42, 2.1), 1.3, 0.3, 'sign_tollur', emit=0.5, ink=True)
cyl('W_barpost', (CX_ - 1.1, -0.5, 0.55), 0.1, 1.1, flat('iron', lin((52, 62, 58)), 0.6), v=12)
BARP = empty('W_barpivot', (CX_ - 1.1, -0.5, 1.05))
BAR = box('W_bar', (0, 0, 0), (3.6, 0.1, 0.1), surf('stripes', 'fx_check', (0.4, 0.4)), bv=0.01); BAR.parent = BARP; BAR.location = (1.8, 0, 0)
BAR.data.materials.clear(); BAR.data.materials.append(flat('barred', lin((200, 40, 40)), 0.4))
for k in range(4): box(f'W_barw{k}', (0, 0, 0), (0.42, 0.11, 0.11), flat('barwhite', lin((240, 236, 226)), 0.4), bv=0.005).parent = BAR; bpy.data.objects[f'W_barw{k}'].location = (-1.35 + k * 0.9, 0, 0)
GCR = []
for i, (x, y) in enumerate(((0.2, -0.2), (1.2, 0.3), (0.6, 0.9))):
    ph('wooden_crate_01', f'W_gcrate{i}', (CX_ + x, y, 0), 10 * i, 0.7, 'x'); GCR.append(bpy.data.objects[f'W_gcrate{i}'])
    card(f'W_gcratelbl{i}', (CX_ + x, y - 0.36, 0.36), 0.46, 0.3, 'crate_toys', emit=0.35, ink=True)
ph('wooden_military_crate', 'W_mcrate', (CX_ + 2.6, 1.6, 0), 0, 1.1, 'x')
YEAR40 = card('W_yearboard', (CX_ - 2.2, -0.42, 1.4), 0.9, 0.7, 'cal1943', emit=0.4, ink=True)   # 1940s year marker (327)
# crane: post + jib + hook (swings a gift crate back aboard in S03)
cyl('W_cranepost', (CX_ + 4.2, 2.0, 2.5), 0.18, 5.0, flat('craneyel', lin((210, 170, 50)), 0.5), v=12)
JIBP = empty('W_jibpivot', (CX_ + 4.2, 2.0, 4.9))
JIB = box('W_jib', (0, 0, 0), (0.22, 5.0, 0.22), flat('craneyel', lin((210, 170, 50)), 0.5), bv=0.02); JIB.parent = JIBP; JIB.location = (0, 2.2, 0)
HOOKC = empty('W_hookc', (0, 4.4, -0.1), parent=JIBP); cyl('W_cable', (0, 0, -0.9), 0.012, 1.8, flat('cable', lin((40, 40, 40)), 0.6), v=6).parent = HOOKC
bpy.data.objects['W_cable'].location = (0, 0, -0.9)
CRANECR = box('W_cranecrate', (0, 0, -2.1), (0.7, 0.7, 0.6), flat('cratewood', lin((150, 110, 70)), 0.8), bv=0.02); CRANECR.parent = HOOKC; CRANECR.location = (0, 0, -2.1)
card('W_cranecratelbl', (0, -0.36, 0), 0.46, 0.3, 'crate_toys', emit=0.35, ink=True).parent = CRANECR; bpy.data.objects['W_cranecratelbl'].location = (0, -0.36, 0)
# fish-market stall (W+8): awning, fish barrels, ice table, the bookseller's crate of books
MX_ = WX + 8.0
for sx in (-1, 1): cyl(f'W_stallpost{sx}', (MX_ + sx * 1.4, 0.9, 1.15), 0.05, 2.3, flat('postwood', lin((110, 76, 48)), 0.8), v=10)
AWN = box('W_awning', (MX_, 0.55, 2.35), (3.2, 1.0, 0.06), flat('awnblue', lin((40, 90, 150)), 0.7), bv=0.01); AWN.rotation_euler = (math.radians(-14), 0, 0)
box('W_icetable', (MX_ + 0.7, 1.0, 0.45), (1.6, 0.8, 0.9), flat('icetable', lin((200, 214, 224)), 0.3), bv=0.02)
for k in range(5): card(f'W_fish{k}', (MX_ + 0.1 + k * 0.28, 1.0, 0.92), 0.34, 0.12, 'fx_splash', emit=0.3).rotation_euler = (math.radians(90), 0, 0)
ph('wooden_barrels_01', 'W_barrels', (MX_ + 2.6, 0.8, 0), 15, 2.4, 'x')
ph('wicker_basket_01', 'W_basket', (MX_ - 0.9, 0.2, 0), 0, 0.5, 'x')
ph('wooden_crate_02', 'W_bookcrate', (MX_ - 1.2, 1.0, 0), 5, 0.6, 'x')
ph('fishermans_hat', 'W_hat', (MX_ + 1.3, 0.95, 0.91), 30, 0.32, 'x')
gradsky('W_sky', (WX, 80, 18), 240, 50, [(0.55, (236, 226, 214)), (0.8, (170, 196, 226)), (1.0, (70, 110, 180))])
gradsky('W_skyN', (WX, 79.5, 18), 240, 50, [(0.55, (80, 70, 120)), (0.8, (30, 40, 96)), (1.0, (8, 12, 44))])   # night sky, S20-S22 (relight3)
card('W_esja', (WX, 70, 4), 190, 22, 'esja_day', emit=0.75).visible_shadow = False
SUNW = sun3('sunW', (math.radians(62), 0, math.radians(-130)), (1.0, 0.92, 0.80), 1.5)
T_SUNW = DS.sun_target(SUNW)
# night (S13): harbour lamps (keys) + fog cards
LAMPW = []
for i, x in enumerate((-11.0, -5.5, 0.5)):
    ph('street_lamp_02', f'W_nlamp{i}', (WX + x, 1.9, 0), 0, 4.2, 'z')
    LAMPW.append(plight(f'W_lampkey{i}', (WX + x, 1.6, 3.9), 0.0, (1.0, 0.74, 0.44), 0.12, 'POINT', shadow=True))
FOG = []
for i in range(6):
    f_ = card(f'W_fog{i}', (WX - 16 + i * 5.5, 4.0 + (i % 2) * 3.0, 1.6), 9.0, 3.2, 'fx_steam', emit=0.25); f_.visible_shadow = False; f_['noink'] = 1; FOG.append(f_)
ROLLS = []
for k in range(3):   # giant paper rolls (S13) - 3D hero props (cylinders with a wound edge)
    rl = cyl(f'W_roll{k}', (0, 0, 0), 0.55, 1.4, flat('paperroll', lin((236, 228, 210)), 0.75), v=40, rot=(0, math.radians(90), 0))
    cyl(f'W_rollcore{k}', (0, 0, 0), 0.12, 1.42, flat('rollcore', lin((150, 110, 70)), 0.8), v=20, rot=(0, math.radians(90), 0)).parent = rl
    rl.location = (CX_ + 10 + k * 2.0, -2.5, 0.55); ROLLS.append(rl)
# ======================= SET G: print shop (x=400): the hand press (hero prop, 3D, 0 px ink), type cases, hanging lamp =======================
GX = 400
room(GX, 6.8, 6.0, 3.4, surf('wp_print', 'wp_print', (2, 2)), surf('wood_dark', 'wood_dark', (2, 2)), win=('L', 0.4, 1.8, 0.9, 2.6))
KEY_G = spot_at('G_key', (GX - 4.4, 0.4, 2.7), (GX + 0.2, 0.6, 0.3), 2300, col=(0.96, 0.94, 0.9), angle=60)
plight('G_fill', (GX + 1.5, -2.4, 2.6), 130, (1.0, 0.9, 0.8), 3.0, 'AREA', shadow=False).rotation_euler = (math.radians(70), 0, math.radians(160))
IRON = flat('pressiron', lin((40, 44, 48)), 0.28, metal=0.7); BRASSP = flat('pressbrass', lin((190, 150, 70)), 0.25, metal=0.8)
PRX = GX + 0.4
for sx in (-1, 1): box(f'G_pressside{sx}', (PRX + sx * 0.55, 1.6, 0.95), (0.14, 0.5, 1.9), IRON, bv=0.02)
box('G_presstop', (PRX, 1.6, 1.95), (1.3, 0.5, 0.18), IRON, bv=0.02); box('G_pressbed', (PRX, 1.4, 0.85), (1.2, 1.2, 0.12), IRON, bv=0.01)
PLATEN = box('G_platen', (PRX, 1.4, 1.25), (0.9, 0.7, 0.1), BRASSP, bv=0.01)
SCREW = cyl('G_screw', (PRX, 1.6, 1.6), 0.07, 0.6, BRASSP, v=16)
LEVP = empty('G_leverpivot', (PRX + 0.1, 1.6, 1.7)); LEV = cyl('G_lever', (0, 0, 0), 0.035, 1.1, IRON, v=10, rot=(0, math.radians(90), 0)); LEV.parent = LEVP; LEV.location = (0.55, 0, 0)
sph('G_leverknob', (1.1, 0, 0), 0.06, BRASSP).parent = LEVP; bpy.data.objects['G_leverknob'].location = (1.1, 0, 0)
STACKG = bookstack('G_paperstack', (PRX - 0.2, 1.1, 0.91), 6, seed=4)   # paper stack on the press bed (match cut from the book stack)
JOURN = plane('G_journal', (PRX + 0.15, 1.15, 0.915), 0.3, 0.42, card_mat('cat1944', 'cat1944', emit=0.35), horiz=True); JOURN['noink'] = 1   # Journal of Books (hero macro)
ph('drawer_cabinet', 'G_typecase', (GX - 2.2, 2.7, 0), 0, 1.2, 'x'); ph('metal_tool_chest', 'G_toolchest', (GX + 2.5, 2.6, 0), 0, 0.9, 'x')
ph('wooden_table_02', 'G_table', (GX + 2.0, 0.6, 0), 90, 1.5, 'x'); ph('wooden_ladder', 'G_ladder', (GX - 3.0, 1.4, 0), 70, 2.4, 'z')
ph('hanging_industrial_lamp', 'G_hlamp', (GX + 0.4, 1.4, 2.4), 0, 0.9, 'z')
G_LAMP = plight('G_lampkey', (GX + 0.4, 1.4, 2.35), 0.0, (1.0, 0.8, 0.55), 0.08)
CALG = card('G_cal1944', (GX + 1.2, 2.98, 2.2), 0.5, 0.62, 'cal1944', emit=0.35, ink=True)
card('G_sign', (GX - 0.6, 2.98, 2.75), 1.6, 0.36, 'sign_prent', emit=0.45, ink=True)
for k in range(10):   # hung drying sheets (2D cards on a line, thin paper = card, 510)
    s_ = card(f'G_sheet{k}', (GX - 2.6 + k * 0.5, 0.6, 2.55), 0.36, 0.48, 'cat1944', emit=0.3); s_.rotation_euler = (0, 0, math.radians(R.uniform(-6, 6)))
cyl('G_line', (GX - 0.35, 0.6, 2.82), 0.006, 5.2, flat('cord', lin((30, 26, 24)), 0.8), v=6, rot=(0, math.radians(90), 0))
T_G = DS.lamp_target(KEY_G, 'SHT_G')
# ======================= SET D: snowy country road (x=500): turf houses + tin houses with red mailboxes, Esja behind; low winter sun =======================
DX = 500
box('D_ground', (DX, 0, -0.05), (120, 80, 0.1), SNOWM, bv=0)['noink'] = 1
box('D_road', (DX, -1.0, 0.0), (120, 2.6, 0.02), flat('roadslush', lin((150, 146, 150)), 0.4), bv=0)['noink'] = 1
MBOX = []
for i, (x, img, h) in enumerate(((-12, 'facV0', 5.2), (-4, 'facV1', 5.6), (4, 'facV2', 5.0), (12, 'facV3', 5.4), (20, 'facV4', 5.2))):
    building(f'D_h{i}', DX + x, 3.6, 5.0, h, img, depth=5.0, roof=((150, 50, 46), (60, 90, 110), (70, 110, 80), (200, 160, 60), (150, 50, 46))[i])
    cyl(f'D_mbpost{i}', (DX + x - 1.2, 0.8, 0.5), 0.04, 1.0, flat('postwood', lin((110, 76, 48)), 0.8), v=8)
    mb = box(f'D_mbox{i}', (DX + x - 1.2, 0.8, 1.1), (0.34, 0.24, 0.26), flat('mbred', lin((190, 44, 40)), 0.35), bv=0.03); MBOX.append(mb)
    box(f'D_mbslot{i}', (DX + x - 1.2, 0.675, 1.15), (0.22, 0.01, 0.03), flat('slot', lin((20, 16, 16)), 0.6), bv=0)
for i in range(14): sph(f'D_drift{i}', (DX - 16 + i * 2.6, 1.4 + R.uniform(-0.2, 0.2), 0), 0.5 + R.uniform(0, 0.3), flat('snowdrift', lin((236, 240, 250)), 0.9), sc_=(1.8, 0.8, 0.4))
for i, x in enumerate((-16, -8, 0, 8, 16, 24)): cyl(f'D_fence{i}', (DX + x, 1.2, 0.5), 0.05, 1.0, flat('postwood', lin((110, 76, 48)), 0.8), v=8)
card('D_esja', (DX, 55, 7), 170, 26, 'esja_day', emit=0.8).visible_shadow = False
gradsky('D_sky', (DX, 70, 22), 220, 50, [(0.5, (250, 206, 160)), (0.75, (170, 190, 230)), (1.0, (50, 80, 170))])
gradsky('D_skyN', (DX, 69.5, 22), 220, 50, [(0.5, (70, 60, 120)), (0.75, (24, 34, 90)), (1.0, (6, 10, 40))])   # night sky, shown on S14 only (relight3)
SUND = sun3('sunD', (math.radians(74), 0, math.radians(-60)), (1.0, 0.8, 0.6), 1.2)
T_SUND = DS.sun_target(SUND)
# ======================= SET N: family living room (x=600): sofa, armchair, coffee table, tree (lights on at "That night"), masonry heater =======================
NX = 600
room(NX, 7.0, 6.4, 3.2, surf('wp_living', 'wp_living', (2, 2)), surf('wood_rvk', 'wood_rvk', (1.6, 1.6)), win=('B', NX + 1.9, 1.4, 1.0, 2.4))   # room() 'along' is world x on back walls
KEY_N = plight('N_key', (NX - 0.9, 0.9, 2.2), 380, (1.0, 0.78, 0.5), 0.12)   # the floor lamp is the key (evening); goes out at "That night"
cyl('N_lampstand', (NX - 0.9, 0.9, 0.85), 0.025, 1.7, flat('brass', lin((176, 136, 64)), 0.35, metal=0.6), v=10); cyl('N_lampbase', (NX - 0.9, 0.9, 0.02), 0.18, 0.04, flat('brass', lin((176, 136, 64)), 0.35, metal=0.6), v=20)
NLS = cyl('N_lampshade', (NX - 0.9, 0.9, 1.8), 0.24, 0.28, flat('lampshadeN', lin((246, 200, 130)), 0.6, emit=3.0), v=24, r2=0.13)
plight('N_fill', (NX + 1.0, -2.4, 2.5), 120, (0.9, 0.9, 1.0), 3.5, 'AREA', shadow=False).rotation_euler = (math.radians(70), 0, math.radians(160))
ph('Sofa_01', 'N_sofa', (NX - 0.2, 2.2, 0), 0, 2.3, 'x', tag='sofa_'); ph('ArmChair_01', 'N_armchair', (NX + 2.3, 1.4, 0), -60, 1.0, 'z', tag='sofa_')
ph('CoffeeTable_01', 'N_coffeetable', (NX - 0.1, 0.9, 0), 0, 1.1, 'x', tag='table_top')
ph('scandinavian_masonry_heater', 'N_heater', (NX - 2.9, 2.6, 0), 30, 2.3, 'z'); ph('vintage_grandfather_clock_01', 'N_gclock', (NX + 2.9, 2.85, 0), 0, 2.1, 'z')
ph('throw_pillows_01', 'N_pillows', (NX - 0.2, 2.3, 0.45), 0, 1.3, 'x'); ph('brass_candleholders', 'N_candles', (NX + 0.2, 0.9, 0.42), 0, 0.3, 'z')
ph('standing_picture_frame_01', 'N_photo', (NX - 0.4, 0.85, 0.42), 200, 0.22, 'z')
TREEB = xtree('N_tree', (NX + 2.4, 2.6, 0), 2.3)
TREEL = plight('N_treekey', (NX + 2.2, 2.1, 1.5), 0.0, (1.0, 0.72, 0.42), 0.35)
NJ = plane('N_journal', (NX - 0.3, 0.88, 0.425), 0.3, 0.42, card_mat('cat1944n', 'cat1944', emit=0.35), horiz=True); NJ['noink'] = 1
GIFTS = []
for k, (x, y, col) in enumerate(((1.7, 2.0, 'wrap_red'), (2.0, 1.75, 'wrap_green'), (2.7, 1.9, 'wrap_red'), (1.5, 1.6, 'wrap_green'))):
    g = box(f'N_gift{k}', (NX + x, y, 0.13), (0.34, 0.26, 0.24), surf(col, col, (0.5, 0.5)), bv=0.01); GIFTS.append(g)
card('N_snowwin', (NX + 1.9, 3.5, 1.7), 1.8, 1.8, 'win_night', emit=0.8).visible_shadow = False
T_N = DS.lamp_target(KEY_N, 'SHT_N')
# ======================= SET F: fisherman's cabin (x=700): wood walls, porthole window, stove, boots, nets =======================
FX = 700
room(FX, 5.0, 4.6, 2.8, surf('wood_rvk', 'wood_rvk', (1.2, 1.2)), surf('wood_dark', 'wood_dark', (1.6, 1.6)), win=None, ceil_col=(150, 110, 80))
PORT = cyl('F_porthole', (FX - 1.2, 2.32, 1.6), 0.38, 0.1, flat('brassV', lin((196, 160, 80)), 0.3, metal=0.8), v=40, rot=(math.radians(90), 0, 0))
PORTG = card('F_portglass', (FX - 1.2, 2.25, 1.6), 0.6, 0.6, 'sea', emit=0.9); PORTG.visible_shadow = False
KEY_F = plight('F_key', (FX + 0.6, 0.6, 2.2), 420, (1.0, 0.76, 0.48), 0.06)
ph('vintage_oil_lamp', 'F_oillamp', (FX + 0.6, 0.9, 0.76), 0, 0.42, 'z')
ph('round_wooden_table_01', 'F_table', (FX + 0.6, 0.9, 0), 0, 0.9, 'x', tag='table_top')
ph('wooden_stool_01', 'F_stool', (FX - 0.4, 0.5, 0), 0, 0.5, 'z'); ph('rubber_boots', 'F_boots', (FX + 1.9, 1.9, 0), 20, 0.4, 'z')
ph('Barrel_01', 'F_barrel', (FX + 1.9, 1.2, 0), 0, 0.8, 'z'); ph('seadogs_compass', 'F_compass', (FX + 0.75, 0.75, 0.78), 0, 0.14, 'x')
ph('fishermans_hat', 'F_hat', (FX - 1.9, 2.2, 1.6), 0, 0.34, 'x')
plight('F_fill', (FX, -2.0, 2.2), 70, (0.8, 0.9, 1.0), 3.0, 'AREA', shadow=False).rotation_euler = (math.radians(70), 0, 0)
T_F = DS.lamp_target(KEY_F, 'SHT_F')
# ======================= SET M: modern Reykjavik street at night (x=800): shop windows, string lights, crowd; the bookshop window with the poster =======================
MX = 800
box('M_ground', (MX, -2, -0.05), (80, 30, 0.1), surf('cobbles_slz', 'cobbles_slz', (3, 3), rough=0.25), bv=0)['noink'] = 1   # wet street, reflective (420)
for i, (x, img) in enumerate(((-14, 'facRN0'), (-7, 'facRN1'), (7, 'facRN3'), (14, 'facRN4'), (-21, 'facRN2'), (21, 'facRN0'))):
    building(f'M_b{i}', MX + x, 1.0, 7.0, 8.0, img, emit=0.45, roof=((60, 90, 110), (150, 50, 46), (70, 110, 80), (200, 160, 60), (60, 90, 110), (150, 50, 46))[i])
building('M_bookshop', MX, 1.0, 7.0, 8.5, 'facRN2', emit=0.45, roof=(150, 50, 46))
# the bookshop window: real opening with a lit interior box behind it (poster on easel inside, payoff)
# rvk3 stills r0: the block and the facade card were solid, so the window showed paint and the poster sat inside a wall. Cut a real opening + room.
def _cut(n_, c_, d_):
    bpy.ops.mesh.primitive_cube_add(size=1, location=c_); k_ = bpy.context.object; k_.name = n_; k_.scale = d_; k_.hide_render = True; k_.hide_viewport = True; k_.display_type = 'WIRE'; k_['noink'] = 1; return k_   # r2: no ink hull on cutters
_cw = _cut('M_cut_win', (MX - 0.6, 1.0, 1.45), (2.42, 0.6, 1.72)); _ci = _cut('M_cut_room', (MX - 0.6, 2.25, 1.45), (3.4, 2.3, 2.9))
for ob_ in (bpy.data.objects['M_bookshop_blk'], bpy.data.objects['M_bookshop_fac']):
    for ct_ in ((_cw, _ci) if ob_.name.endswith('_blk') else (_cw,)):
        md_ = ob_.modifiers.new('cut_' + ct_.name, 'BOOLEAN'); md_.operation = 'DIFFERENCE'; md_.solver = 'FAST'; md_.object = ct_   # EXACT hung the build 45 min
        try: md_.use_hole_tolerant = True
        except Exception: pass
SHOPWIN = frostwin('M_shopwin', (MX - 0.6, 0.93, 1.45), 2.4, 1.7, glow=0.0); SHOPWIN.hide_render = True
_SIM = flat('shopint', lin((240, 200, 150)), 0.9, emit=0.4)   # hollow lit room (was a solid box hiding the easel)
for nm_, c_, d_ in (('back', (MX - 0.6, 3.35, 1.4), (3.4, 0.1, 2.9)), ('floor', (MX - 0.6, 2.25, -0.02), (3.4, 2.3, 0.04)), ('ceil', (MX - 0.6, 2.25, 2.88), (3.4, 2.3, 0.06)),
                    ('sideL', (MX - 2.33, 2.25, 1.4), (0.06, 2.3, 2.9)), ('sideR', (MX + 1.13, 2.25, 1.4), (0.06, 2.3, 2.9))):
    box('M_shopint_' + nm_, c_, d_, _SIM, bv=0)['noink'] = 1
for k in range(3): box(f'M_shopshelf{k}', (MX - 1.75 + k * 1.25, 3.05, 1.1), (1.0, 0.3, 2.2), flat('shelfwood', lin((120, 80, 50)), 0.6), bv=0.01)
EASELM = flat('easel', lin((120, 80, 46)), 0.7)
for sx in (-1, 1): box(f'M_easel_leg{sx}', (MX - 0.4 + sx * 0.3, 1.75, 0.82), (0.05, 0.05, 1.64), EASELM, bv=0.005).rotation_euler = (math.radians(-8), math.radians(sx * 9), 0)
box('M_easel_ledge', (MX - 0.4, 1.66, 0.6), (0.8, 0.1, 0.04), EASELM, bv=0.005)
POSTER_IMG = '/root/cc/tex/poster_reykjavik.png'
pw, ph_ = 0.66, 0.99
PST = plane('M_poster', (MX - 0.4, 1.6, 0.62 + ph_ / 2 + 0.02), pw, ph_, card_mat('poster', POSTER_IMG, emit=0.45), coll=L.C_NOI, face='-Y'); PST['noink'] = 1
PST.rotation_euler = (math.radians(-8), 0, 0)
box('M_poster_back', (MX - 0.4, 1.625, 0.62 + ph_ / 2 + 0.02), (pw + 0.04, 0.02, ph_ + 0.04), flat('posterback', lin((60, 50, 44)), 0.8), bv=0).rotation_euler = (math.radians(-8), 0, 0)
bookstack('M_winstack', (MX + 0.5, 1.5, 0.0), 12, seed=9); bookstack('M_winstack2', (MX - 1.5, 1.6, 0.0), 9, seed=11)
card('M_sign', (MX - 0.2, 0.9, 3.05), 1.8, 0.4, 'sign_jbf', emit=0.6, ink=True)
plight('M_shoplight', (MX - 0.6, 1.6, 2.3), 260, (1.0, 0.82, 0.55), 1.2, 'AREA', shadow=False).rotation_euler = (0, 0, 0)
BULBS = []
for j in range(3):   # string lights across the street
    for k in range(28):
        x = MX - 12 + k * 0.9; z = 4.4 - 0.5 * math.sin(math.pi * (k % 14) / 14.0) - 0.0
        b = sph(f'M_sbulb{j}_{k}', (x, -1.2 - j * 2.2, z), 0.05, flat('sbulb%d' % (k % 3), lin([(255, 214, 120), (255, 120, 100), (140, 210, 255)][k % 3]), 0.3, emit=9.0)); b.visible_shadow = False; BULBS.append(b)
for i, x in enumerate((-10, -3.5, 3.5, 10)):
    ph('street_lamp_02', f'M_lamp{i}', (MX + x, -0.2, 0), 0, 4.0, 'z')
LAMPM = [plight(f'M_lampkey{i}', (MX + x, -0.4, 3.7), 220, (1.0, 0.78, 0.5), 0.12, 'POINT', shadow=True) for i, x in enumerate((-10, -3.5, 3.5, 10))]
ph('modular_street_seating', 'M_bench', (MX + 5.6, -0.1, 0), 0, 2.0, 'x'); ph('CoffeeCart_01', 'M_cart', (MX - 5.4, -0.4, 0), 20, 1.6, 'x')
ph('metal_trash_can', 'M_bin', (MX + 2.6, -0.2, 0), 0, 0.9, 'z'); ph('planter_box_01', 'M_planter', (MX - 2.6, 0.2, 0), 0, 1.1, 'x')
xtree('M_tree', (MX + 4.0, 0.2, 0), 3.2)
for i, x in enumerate((-12, -4.5, 4.5, 12)): building(f'M_n{i}', MX + x, -6.0, 7.0, 8.0, f'facRN{(i + 2) % 5}', emit=0.45, rotz=math.pi)
gradsky('M_sky', (MX, 70, 22), 220, 50, [(0.5, (60, 50, 110)), (0.75, (30, 40, 100)), (1.0, (10, 14, 50))])
card('M_esja', (MX, 60, 5), 170, 22, 'esja_night', emit=0.6).visible_shadow = False
T_M = DS.lamp_target(LAMPM[2], 'SHT_M')
T_WN = DS.lamp_target(LAMPW[1], 'SHT_WN')

# ======================= SET K: farm kitchen (x=900): long table, enamel pots, stove, the Journal open with circled titles =======================
KX = 900
room(KX, 6.4, 5.8, 3.0, surf('wp_parson', 'wp_parson', (2, 2)), surf('wood_dark', 'wood_dark', (1.6, 1.6)), win=('R', 0.6, 1.4, 1.0, 2.3))
KEY_K = spot_at('K_key', (KX + 4.2, 0.6, 2.5), (KX + 0.2, 0.6, 0.3), 1700, col=(0.85, 0.88, 1.0), angle=60)
plight('K_fill', (KX - 1.0, -2.2, 2.4), 110, (1.0, 0.8, 0.6), 3.0, 'AREA', shadow=False).rotation_euler = (math.radians(70), 0, math.radians(200))
KLAMP = plight('K_lamp', (KX, 1.1, 1.6), 140, (1.0, 0.72, 0.45), 0.05, 'POINT', shadow=False)
ph('dining_table', 'K_table', (KX, 1.1, 0), 0, 1.9, 'x', tag='table_top'); ph('vintage_oil_lamp', 'K_oil', (KX + 0.1, 1.25, 0.76), 0, 0.42, 'z')
for i, (x, rz) in enumerate(((-0.6, 0), (0.6, 0))): ph('WoodenChair_01', f'K_chair{i}', (KX + x, 1.9, 0), 180 + rz, 0.95, 'z')
ph('barrel_stove', 'K_stove', (KX - 2.4, 2.3, 0), 0, 1.1, 'z'); ph('pot_enamel_01', 'K_pot', (KX - 2.4, 2.3, 1.1), 0, 0.3, 'x')
ph('jug_01', 'K_jug', (KX + 0.75, 1.0, 0.76), 0, 0.25, 'z'); ph('wooden_bowl_01', 'K_bowl', (KX - 0.6, 0.95, 0.76), 0, 0.28, 'x')
for i in range(3): ph('food_apple_01', f'K_apple{i}', (KX - 0.6 + i * 0.06, 0.95 + (i % 2) * 0.05, 0.8), 40 * i, 0.08, 'z')
ph('wooden_cutting_board', 'K_board', (KX - 1.2, 2.55, 0.9), 0, 0.4, 'x'); ph('wall_clock', 'K_clock', (KX + 1.4, 2.84, 2.2), 0, 0.36, 'z')
KJ = plane('K_journal', (KX - 0.05, 0.95, 0.765), 0.42, 0.3, card_mat('cat1944k', 'cat1944', emit=0.35), horiz=True); KJ['noink'] = 1
KPEN = cyl('K_pencil', (KX + 0.12, 0.9, 0.775), 0.006, 0.17, flat('pencil', lin((230, 190, 50)), 0.5), v=8, rot=(0, math.radians(90), math.radians(30)))
T_K = DS.lamp_target(KEY_K, 'SHT_K')
# ======================= SET O: customs office at night (x=1000): desk, the rule book, the stamp, filing cabinet, green lamp =======================
OX = 1000
room(OX, 5.6, 5.2, 3.0, surf('wp_palace', 'wp_palace', (2, 2)), surf('wood_rvk', 'wood_rvk', (1.6, 1.6)), win=('L', 0.4, 1.4, 1.0, 2.3))
KEY_O = plight('O_key', (OX + 0.5, 1.0, 1.35), 260, (0.9, 1.0, 0.8), 0.05)   # green desk lamp = key
cyl('O_lampbase', (OX + 0.5, 1.1, 0.8), 0.08, 0.04, flat('brass', lin((176, 136, 64)), 0.35, metal=0.6), v=16)
cyl('O_lampshade', (OX + 0.5, 1.1, 1.12), 0.07, 0.36, flat('greenglass', lin((40, 120, 70)), 0.2, emit=1.5), v=20, rot=(0, math.radians(90), 0))
plight('O_fill', (OX, -2.0, 2.3), 60, (0.6, 0.7, 1.0), 3.0, 'AREA', shadow=False).rotation_euler = (math.radians(70), 0, 0)
ph('metal_office_desk', 'O_desk', (OX, 1.2, 0), 0, 1.6, 'x', tag='desk_top'); ph('vintage_cabinet_01', 'O_cab', (OX + 2.1, 2.3, 0), 0, 1.0, 'x')
ph('drawer_cabinet', 'O_files', (OX - 2.0, 2.3, 0), 0, 1.1, 'x'); ph('vintage_telephone_wall_clock', 'O_phone', (OX + 0.9, 2.56, 1.7), 0, 0.5, 'z')
ph('clipboard', 'O_clip', (OX - 0.55, 1.05, 0.76), 20, 0.3, 'x'); ph('vintage_stapler', 'O_stapler', (OX + 0.2, 1.35, 0.76), 0, 0.16, 'x')
RULEB = bookstack('O_rulebook', (OX - 0.15, 1.05, 0.755), 1, seed=3)[0]; RULEB.scale = (2.2, 1.6, 2.0)
RPAGE = plane('O_rulepage', (OX - 0.15, 1.05, 0.81), 0.4, 0.3, card_mat('sheet_qO', 'sheet_q', emit=0.35), horiz=True); RPAGE['noink'] = 1
STAMP = cyl('O_stamp', (OX + 0.35, 0.9, 0.82), 0.04, 0.09, flat('stampwood', lin((120, 70, 40)), 0.5), v=16)
sph('O_stampknob', (OX + 0.35, 0.9, 0.9), 0.035, flat('stampwood', lin((120, 70, 40)), 0.5)).parent = STAMP; bpy.data.objects['O_stampknob'].location = (0, 0, 0.07)
card('O_map', (OX - 0.8, 2.56, 1.8), 1.1, 0.8, 'sea', emit=0.3, ink=True)
T_O = DS.lamp_target(KEY_O, 'SHT_O')
# ======================= SET H: modern hallway (x=1100), today: front door with a brass mail slot, doormat, coat hooks, boots, plant =======================
HX = 1100
room(HX, 4.4, 5.0, 2.8, surf('school_wall', 'school_wall', (2, 2)), surf('wood_rvk', 'wood_rvk', (1.4, 1.4)), win=None, ceil_col=(236, 232, 224))
box('H_door', (HX, 2.42, 1.05), (1.0, 0.08, 2.1), flat('doorblue', lin((40, 70, 120)), 0.4), bv=0.02)
box('H_slot', (HX, 2.37, 1.0), (0.3, 0.02, 0.06), flat('pressbrass', lin((190, 150, 70)), 0.25, metal=0.8), bv=0.004)
box('H_mat', (HX, 1.9, 0.01), (1.0, 0.6, 0.02), flat('matred', lin((150, 60, 50)), 0.95), bv=0.005)['noink'] = 1
ph('modern_wooden_cabinet', 'H_cab', (HX - 1.5, 1.6, 0), 90, 1.0, 'x'); ph('potted_plant_04', 'H_plant', (HX + 1.6, 2.0, 0), 0, 1.2, 'z')
ph('rubber_boots', 'H_boots', (HX + 0.9, 2.1, 0), 0, 0.4, 'z'); ph('modern_ceiling_lamp_01', 'H_lampPH', (HX, 1.0, 2.4), 0, 0.5, 'z')
KEY_H = plight('H_key', (HX, 1.0, 2.3), 420, (1.0, 0.9, 0.78), 0.1)
HJ = bookstack('H_jdrop', (HX, 1.85, 0.02), 1, seed=8)[0]
T_H = DS.lamp_target(KEY_H, 'SHT_H')
# ======================= SET P: harbour promenade at night (x=1200), today: a glass concert hall (honeycomb glass, reflective, 512) over the water =======================
PX = 1200
box('P_ground', (PX, -2, -0.05), (80, 20, 0.1), surf('cobbles_slz', 'cobbles_slz', (3, 3), rough=0.2), bv=0)['noink'] = 1
PW = plane('P_water', (PX, -30.0, -1.0), 160, 40, water_mat('waterP', (14, 30, 54)), horiz=True); PW['noink'] = 1
GLASS = bpy.data.materials.new('hallglass'); GLASS.use_nodes = True; _gp = GLASS.node_tree.nodes['Principled BSDF']
_gp.inputs['Base Color'].default_value = (0.35, 0.55, 0.8, 1); _gp.inputs['Roughness'].default_value = 0.03; _gp.inputs['Transmission Weight'].default_value = 0.93; _gp.inputs['IOR'].default_value = 1.5
_gp.inputs['Emission Color'].default_value = (0.3, 0.6, 1.0, 1); _gp.inputs['Emission Strength'].default_value = 0.0
for i in range(16):
    for j in range(6):
        g = box(f'P_glass{i}_{j}', (PX - 12 + i * 1.6 + (0.8 if j % 2 else 0), 6.0, 0.9 + j * 1.75), (1.5, 0.12, 1.65), GLASS, bv=0.01); g['noink'] = 1
box('P_hallbody', (PX, 9.0, 5.5), (28, 5.6, 11.0), flat('hallin', lin((40, 70, 120)), 0.4, emit=0.8), bv=0)['noink'] = 1
PLAMP = []
for i, x in enumerate((-8, -2, 4, 10)):
    ph('street_lamp_02', f'P_lamp{i}', (PX + x, 1.5, 0), 0, 4.0, 'z')
    PLAMP.append(plight(f'P_lampkey{i}', (PX + x, 1.3, 3.7), 260, (1.0, 0.78, 0.5), 0.12, 'POINT', shadow=True))
ph('modular_street_seating', 'P_bench', (PX - 4.8, 1.0, 0), 0, 2.0, 'x'); ph('metal_trash_can', 'P_bin', (PX + 6.6, 1.2, 0), 0, 0.9, 'z')
ph('planter_pot_clay', 'P_pot', (PX + 1.0, 2.2, 0), 0, 0.8, 'z')
gradsky('P_sky', (PX, 70, 20), 220, 50, [(0.5, (90, 60, 120)), (0.75, (40, 50, 110)), (1.0, (10, 14, 50))])
card('P_esja', (PX, -60, 5), 170, 22, 'esja_night', emit=0.6).rotation_euler = (0, 0, math.pi)
T_P = DS.lamp_target(PLAMP[1], 'SHT_P')
# ======================= boat at the market quay (W): the fisherman's boat moored beside the stall =======================
ph('ship_pinnace', 'W_boat', (MX_ + 3.6, 4.4, -0.9), 90, 7.5, 'y')
# night key aliases (contact shadows + ink side for night outdoor shots read '<ROOM>_key')
LAMPW[1].name = 'WN_key'; LAMPM[2].name = 'MN_key'; PLAMP[1].name = 'PN_key'
DMOON = plight('DN_key', (DX - 6.0, -4.0, 6.0), 0.0, (0.6, 0.7, 1.0), 2.0, 'POINT', shadow=True)
WINGLOW = [plight(f'D_winglow{i}', (DX + x, 3.3, 1.6), 0.0, (1.0, 0.75, 0.45), 0.4, 'POINT', shadow=False) for i, x in enumerate((-12, -4, 4, 12, 20))]

# ---- outdoor suns light only while their set is on screen ----
SUNPLAN = {'sunL': [(0, 132), (1067, 1124)], 'sunW': [(180, 546)], 'sunD': [(686, 777)]}
SUNE = {'sunL': 3.2, 'sunW': 5.4, 'sunD': 4.2}
for sn_, rngs_ in SUNPLAN.items():
    so_ = bpy.data.objects[sn_]; so_.data.energy = 0.0; so_.data.keyframe_insert('energy', frame=-1)
    for a_, b_ in rngs_:
        so_.data.energy = SUNE[sn_]; so_.data.keyframe_insert('energy', frame=a_); so_.data.energy = 0.0; so_.data.keyframe_insert('energy', frame=b_ + 1)
    for fc in so_.data.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
print('SETS3_OK props', len(PROPLOG), 'classes', len(set(p[0] for p in PROPLOG)))
