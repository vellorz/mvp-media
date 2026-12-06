# ===== ams4 sets (Amsterdam Sinterklaas steamboat, full rebuild Dec 6 2026): exec'd by scene_ams4.py after the helpers =====
# Rule 516 inventory first: the Amsterdam ams/ams3 set builders (canal, schoolroom, harbour, storybook sea, rooftops, living room, steamer,
# horse cards, poster set) reused and rescaled to human size (rule 477: facade cards x1.65 so painted doors read 2.1 m, storeys 3.2 m);
# CC0 Poly Haven props (rules 510-517, licences in ASSETS_LICENSES.md) fill the gaps.
# Set letters / x: A 1850 canal (0), B schoolroom (300), C 1850 harbour + cafe (600), E storybook sea (900), F night rooftops (1200),
# C2 modern harbour (1500), J modern living room (1800), H 1850 hearth room (2100), G gadget shed (2400), A2 modern canal at night (3000).
PH = '/root/cc/ph/'
PROPLOG = []
def ph(model, name, loc, rotz_deg, size, axis='z', tag='', coll=None):
    if not os.path.exists(f'{PH}{model}/{model}.gltf'): print('PH_MISSING', model, name); return None
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=f'{PH}{model}/{model}.gltf')
    new = [o for o in bpy.data.objects if o not in before]
    tc = coll or L.C_SET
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
def sun3(name, rot, col, angle=1.5):
    bpy.ops.object.light_add(type='SUN', rotation=rot); s_ = bpy.context.object; s_.name = name; s_.data.angle = math.radians(angle); s_.data.color = col; s_.data.energy = 0.0
    for c_ in list(s_.users_collection): c_.objects.unlink(s_)
    L.C_SET.objects.link(s_); return s_
def skydome(n, c, rad, h, img, z0=-20, rep=5):
    bm = bmesh.new(); seg = 72; lo = []; hi = []
    for i in range(seg + 1):
        a = 2 * math.pi * i / seg; lo.append(bm.verts.new((c[0] + rad * math.cos(a), c[1] + rad * math.sin(a), z0))); hi.append(bm.verts.new((c[0] + rad * math.cos(a), c[1] + rad * math.sin(a), z0 + h)))
    for i in range(seg): bm.faces.new((lo[i], hi[i], hi[i + 1], lo[i + 1]))
    me = bpy.data.meshes.new(n); bm.to_mesh(me); bm.free(); uv = me.uv_layers.new()
    for p in me.polygons:
        for li in p.loop_indices:
            v = me.vertices[me.loops[li].vertex_index].co; a = math.atan2(v.y - c[1], v.x - c[0]) % (2 * math.pi); uv.data[li].uv = (a / (2 * math.pi) * rep, (v.z - z0) / h)
    for p in me.polygons:
        us = [uv.data[li].uv[0] for li in p.loop_indices]
        if max(us) - min(us) > rep / 2:
            for li in p.loop_indices:
                if uv.data[li].uv[0] < rep / 2: uv.data[li].uv = (uv.data[li].uv[0] + rep, uv.data[li].uv[1])
    o = bpy.data.objects.new(n, me); L.C_NOI.objects.link(o); m = card_mat(img, img, emit=1.0); me.materials.append(m); o['fly'] = 1; o['noink'] = 1
    m.node_tree.nodes['Image Texture'].extension = 'REPEAT'
    o.visible_diffuse = False; o.visible_glossy = False; o.visible_transmission = False; o.visible_volume_scatter = False; o.visible_shadow = False
    return o
def skycard(n, loc, face_, w, h, img, emit=1.0):
    s_ = plane(n, loc, w, h, card_mat(img, img, emit=emit), coll=L.C_NOI, face=face_); s_['fly'] = 1; s_['noink'] = 1; s_.visible_shadow = False; return s_
def grid(n, cx, cy, w, d, res, hf, m, z0=0.0):
    bm = bmesh.new(); nx, ny = res
    vs = [[bm.verts.new((cx - w / 2 + w * i / (nx - 1), cy - d / 2 + d * j / (ny - 1), z0 + hf(cx - w / 2 + w * i / (nx - 1), cy - d / 2 + d * j / (ny - 1)))) for i in range(nx)] for j in range(ny)]
    for j in range(ny - 1):
        for i in range(nx - 1): bm.faces.new((vs[j][i], vs[j][i + 1], vs[j + 1][i + 1], vs[j + 1][i]))
    me = bpy.data.meshes.new(n); bm.to_mesh(me); bm.free(); uv = me.uv_layers.new()
    for p in me.polygons:
        for li in p.loop_indices:
            v = me.vertices[me.loops[li].vertex_index].co; uv.data[li].uv = ((v.x - cx) / 6.0, (v.y - cy) / 6.0)
    o = bpy.data.objects.new(n, me); L.C_SET.objects.link(o); me.materials.append(m); o['noink'] = 1; return o
def water(n, cx, cy, w, d, img, amp=0.12, speed=0.22, z=0.0, res=70, rough=0.12):
    """owner liked the Cape Cod water: painted texture + rolling wave modifiers; low roughness so lamps and sky reflect (478)"""
    m = card_mat('w_' + img, img, emit=0.3, rough=rough); m.node_tree.nodes['Image Texture'].extension = 'REPEAT'
    o = grid(n, cx, cy, w, d, (res, res), lambda x, y: z, m)
    for k, (h, wd, sp) in enumerate([(amp, 9.0, speed), (amp * 0.6, 4.2, speed * 1.3)]):
        md = o.modifiers.new(f'wave{k}', 'WAVE'); md.height = h; md.width = wd; md.speed = sp; md.narrowness = 1.2; md.use_normal = False
        md.start_position_x = cx - 60 + k * 90; md.start_position_y = cy - 40 - k * 70; md.time_offset = -200; md.lifetime = 0
    o.visible_shadow = False; return o
IRON = flat('iron', lin((52, 58, 62)), 0.5, metal=0.4)
WOOD = flat('wood', lin((150, 104, 66)), 0.8); DWOOD = flat('dwood', lin((104, 70, 46)), 0.8)
FW, FH = 3.6 * 1.65, 9.6 * 1.65   # rule 477: painted canal-house fronts at human size (door 2.1 m, storey ~3.2 m)
def gablehouse(n, x, y, img, face_='-Y', depth=9.0, emit=0.25):
    sgn = 1 if face_ == '-Y' else -1
    box(n + '_blk', (x, y + sgn * depth / 2, 6.0), (FW - 0.02, depth, 12.0), flat('hwall', lin((150, 96, 74)), 0.9), bv=0.0)['noink'] = 1
    return card(n + '_fac', (x, y - sgn * 0.01, FH / 2), FW, FH, img, rotz=(0 if face_ == '-Y' else math.pi), emit=emit)
def lamp(n, loc, night=True, energy=160):
    """1850 canal lamp at human scale (rule 477: 3.6 m): post, cage, warm light"""
    cyl(n + '_post', (loc[0], loc[1], loc[2] + 1.6), 0.055, 3.2, IRON, v=10); cyl(n + '_base', (loc[0], loc[1], loc[2] + 0.2), 0.13, 0.4, IRON, v=10)
    box(n + '_cage', (loc[0], loc[1], loc[2] + 3.4), (0.3, 0.3, 0.4), flat('lampglass', lin((255, 214, 140)), 0.3, emit=(6.0 if night else 0.6)), bv=0.02)
    cyl(n + '_cap', (loc[0], loc[1], loc[2] + 3.68), 0.22, 0.14, IRON, v=10, r2=0.04)
    return plight(n + '_L', (loc[0], loc[1] - 0.25, loc[2] + 3.25), energy if night else 0.0, (1.0, 0.76, 0.48), 0.12)
def bollard(n, loc):
    cyl(n, (loc[0], loc[1], loc[2] + 0.35), 0.15, 0.7, flat('bollard', lin((40, 40, 44)), 0.5), v=14, r2=0.12); sph(n + '_t', (loc[0], loc[1], loc[2] + 0.72), 0.16, flat('bollard', lin((40, 40, 44)), 0.5))
def bikes(P, X, xs, y):
    for i, x in enumerate(xs):
        bx = X + x
        for dx in (-0.48, 0.48):
            bpy.ops.mesh.primitive_torus_add(major_radius=0.33, minor_radius=0.025, location=(bx + dx, y, 0.36), rotation=(math.radians(90), 0, 0)); t_ = bpy.context.object; t_.name = f'{P}bike{i}w{dx}'; t_.data.materials.append(IRON)
            for c_ in list(t_.users_collection): c_.objects.unlink(t_)
            L.C_SET.objects.link(t_)
        cyl(f'{P}bike{i}f', (bx, y, 0.58), 0.025, 0.96, flat('bikef%d' % i, lin([(40, 40, 46), (150, 40, 40), (40, 80, 140), (60, 110, 70)][i % 4]), 0.5), v=8, rot=(0, math.radians(90), 0))
        cyl(f'{P}bike{i}s', (bx - 0.2, y, 0.72), 0.02, 0.3, IRON, v=8); cyl(f'{P}bike{i}h', (bx + 0.42, y, 0.8), 0.02, 0.4, IRON, v=8)
SETTS = surf('setts', 'setts', (2, 2)); SETTSW = surf('settsW', 'settsW', (2, 2), rough=0.3); QSTONE = surf('quaystone', 'quaystone', (3, 3)); QBRICK = surf('quaybrick', 'quaybrick', (2, 2)); PLANK = surf('quayplank', 'quayplank', (2, 2))
SNOWM = surf('snowg', 'snow', (3, 3))
# ======================= world: lighting colour per shot (the sky the camera sees is each set's painted dome) =======================
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; BG = w.node_tree.nodes['Background']
# ======================= SET A: 1850 canal street (x 0); S01 day, S06 day, S14 snowy day =======================
def canal_street(X, night=False):
    P = 'A2_' if night else 'A_'
    water(P + 'canal', X, 0, 130, 7.0, 'canal', amp=0.04, speed=0.12, z=-0.7, res=70, rough=0.08)
    for sy in (-1, 1):
        box(P + f'quay{sy}', (X, sy * 5.5, -0.05), (130, 4.0, 0.1), SETTSW if night else SETTS, bv=0)['noink'] = 1
        box(P + f'wall{sy}', (X, sy * 3.5, -0.45), (130, 0.24, 0.9), QBRICK, bv=0)
        box(P + f'edge{sy}', (X, sy * 3.5, 0.03), (130, 0.4, 0.08), flat('quayedge', lin((150, 146, 140)), 0.7), bv=0.01)
    imgs = ['ch0', 'ch1', 'ch2', 'ch3', 'ch4', 'ch5', 'ch6', 'ch7']
    for i in range(19):
        x = -9 * FW + i * FW
        im = imgs[(i * 3) % 8] if i != 10 else 'chshop'
        gablehouse(P + f'hN{i}', X + x, 7.5, im + ('N' if night else ''), emit=(0.45 if night else 0.25))
        gablehouse(P + f'hS{i}', X + x, -7.5, imgs[(i * 5 + 2) % 8] + ('N' if night else ''), face_='+Y', emit=(0.45 if night else 0.25))
    BX_ = X - 3 * FW - FW / 2   # arched bridge between two houses
    box(P + 'bridge', (BX_, 0, 0.55), (3.2, 7.4, 0.3), QSTONE, bv=0.03)
    for sx in (-1, 1): box(P + f'brail{sx}', (BX_ + sx * 1.5, 0, 0.95), (0.2, 7.4, 0.5), QBRICK, bv=0.02)
    for sy in (-1, 1): box(P + f'bpier{sy}', (BX_, sy * 2.8, -0.2), (3.2, 1.0, 1.1), QBRICK, bv=0.02)
    LMP = [lamp(P + f'lamp{i}', (X + x, 3.85, 0.0), night=night) for i, x in enumerate([-22, -11, 0.5, 12, 23])]
    for i, x in enumerate([-16, -5, 6, 17]): bollard(P + f'bol{i}', (X + x, 3.75, 0.0))
    for i, x in enumerate([-26, -6, 14]):
        ph('ship_pinnace', P + f'boat{i}', (X + x, 2.4 if i != 1 else -2.4, -0.75), 0 if i != 1 else 180, 6.0, 'x')
    skydome(P + 'sky', (X, 0), 140, 100, 'sky_nightR' if night else 'sky_winter', z0=-10, rep=3)
    return LMP
LAMPA = canal_street(0)
SHOPX = -9 * FW + 10 * FW   # house 10 = the 1850 bookshop (chshop), north row
TEACH_X = SHOPX - 2 * FW   # the teacher's house; gable stone with the year (rules 327/424/534)
card('A_yr', (TEACH_X - 1.2, 7.48, 4.2), 1.5, 0.7, 'yr1850', emit=0.35, ink=True)
for i, (x, y) in enumerate([(SHOPX + 2.2, 4.6), (SHOPX + 2.8, 4.9), (SHOPX - 12, 5.2)]): ph('Barrel_01', f'A_brl{i}', (x, y, 0), i * 40, 0.9, 'z')
ph('wooden_crate_01', 'A_crate0', (SHOPX - 11.2, 5.0, 0), 20, 0.6, 'z'); ph('wicker_basket_01', 'A_basket', (SHOPX + 1.6, 6.9, 0), 0, 0.45, 'z')
ph('painted_wooden_bench', 'A_bench', (TEACH_X + 4.0, 6.8, 0), 180, 1.6, 'x')
ph('wooden_bucket_01', 'A_bucket', (TEACH_X - 3.0, 6.9, 0), 0, 0.4, 'z')
# the bookshop counter at the open door (S14: the bookseller hands the book over the counter to the queue on the quay)
box('A_counter', (SHOPX + 0.4, 6.9, 0.5), (2.0, 0.6, 1.0), DWOOD, bv=0.02); box('A_countertop', (SHOPX + 0.4, 6.9, 1.02), (2.2, 0.7, 0.05), WOOD, bv=0.01)
SHOPWIN_A = card('A_shopbooks', (SHOPX - 1.4, 7.47, 1.4), 1.6, 1.0, 'book_cover', emit=0.3, ink=True)
for i_ in range(5): card(f'A_winbook{i_}', (SHOPX - 2.0 + i_ * 0.3, 7.46, 1.25), 0.24, 0.33, 'book_cover', emit=0.35, ink=True)
SNOWA = []   # S14 "That winter": snow lies on the quay (visible only in S14)
for i in range(10):
    o = sph(f'A_drift{i}', (SHOPX - 14 + i * 3.1, 6.9 + R.uniform(-0.2, 0.2), 0.0), 0.5 + R.uniform(0, 0.3), flat('snowdrift', lin((236, 240, 250)), 0.85), sc_=(1.8, 0.7, 0.35)); SNOWA.append(o)
SNOWA.append(box('A_snowquay', (SHOPX, 5.5, 0.0), (60, 4.0, 0.012), SNOWM, bv=0)); SNOWA[-1]['noink'] = 1
SUNA = sun3('sunA', (math.radians(58), 0, math.radians(-30)), (1.0, 0.9, 0.76), 1.5); T_SUNA = DS.sun_target(SUNA)
# ======================= SET A2: the same canal today at night (x 3000): S16 square end, S25 bookshop with the poster =======================
AX2 = 3000
LAMPA2 = canal_street(AX2, night=True)
SH2 = AX2 + SHOPX
box('A2_shopwin', (SH2, 7.46, 1.45), (2.8, 0.06, 1.9), flat('shopglow', lin((255, 176, 96)), 0.4, emit=1.2), bv=0.0)['noink'] = 1
PH_ = 1.30; PW_ = PH_ * 2 / 3; PZ = 1.55; PXc = SH2 + 0.55; PYc = 7.40   # rule 546: poster 0200 whole with its border, >= 35 % of frame height in S25
box('poster_frame', (PXc, PYc + 0.03, PZ), (PW_ + 0.12, 0.04, PH_ + 0.12), flat('pframe', lin((246, 236, 214)), 0.35, emit=0.9), bv=0.01)
pmat = bpy.data.materials.new('poster'); N_, L_ = L.nodes(pmat); pp_ = N_['Principled BSDF']; it_ = N_.new('ShaderNodeTexImage'); it_.image = bpy.data.images.load('/root/cc/poster_2k.png'); it_.interpolation = 'Cubic'
L_.new(it_.outputs['Color'], pp_.inputs['Base Color']); L_.new(it_.outputs['Color'], pp_.inputs['Emission Color']); pp_.inputs['Emission Strength'].default_value = 0.25; pp_.inputs['Roughness'].default_value = 1.0; pp_.inputs['Specular IOR Level'].default_value = 0.0
POSTER = plane('poster', (PXc, PYc, PZ), PW_, PH_, pmat, coll=L.C_NOI, face='-Y'); POSTER['noink'] = 1
box('A2_bookstand', (SH2 - 0.75, 7.3, 0.8), (0.5, 0.3, 0.06), DWOOD, bv=0.005)
OLDBOOK = card('A2_oldbook', (SH2 - 0.75, 7.3, 1.12), 0.42, 0.574, 'book_cover', emit=0.4, ink=True); OLDBOOK.rotation_euler = (math.radians(-8), 0, 0)
card('A2_sign', (SH2, 7.482, 3.6), 2.8, 0.57, 'sign_boek', emit=0.6, ink=True)
SHOPL = plight('A2_shopL', (SH2, 6.4, 2.3), 90, (1.0, 0.82, 0.6), 0.3)
for i_, dx in enumerate((-0.95, -0.2, 1.05)): box(f'A2_mull{i_}', (SH2 + dx, 7.42, 1.45), (0.06, 0.02, 1.92), DWOOD, bv=0.0)
box('A2_transom', (SH2, 7.42, 2.1), (2.82, 0.02, 0.06), DWOOD, bv=0.0); box('A2_sill', (SH2, 7.3, 0.47), (3.0, 0.26, 0.08), DWOOD, bv=0.01)
bikes('A2_', AX2, [SHOPX - 3.4, SHOPX - 2.6, SHOPX + 4.0, SHOPX + 4.8, -20.4, -19.6], 4.4)
ph('modular_street_seating', 'A2_seat', (AX2 - 24.0, 6.8, 0), 180, 2.2, 'x'); ph('metal_trash_can', 'A2_bin', (AX2 - 20.5, 6.9, 0), 0, 0.9, 'z')
ph('potted_plant_02', 'A2_plant0', (SH2 + 2.0, 7.0, 0), 0, 0.9, 'z'); ph('potted_plant_02', 'A2_plant1', (SH2 - 2.1, 7.0, 0), 50, 0.8, 'z')
ph('street_lamp_02', 'A2_mlamp0', (AX2 - 27.0, 4.2, 0), 0, 4.2, 'z'); ph('street_lamp_02', 'A2_mlamp1', (AX2 - 17.0, 4.2, 0), 0, 4.2, 'z')
_pm = bpy.data.materials.new('puddle'); _pm.use_nodes = True; _pn = _pm.node_tree.nodes['Principled BSDF']; _pn.inputs['Base Color'].default_value = (*lin((18, 24, 44)), 1)
_pn.inputs['Roughness'].default_value = 0.06; _pn.inputs['Metallic'].default_value = 0.2; _pn.inputs['Specular IOR Level'].default_value = 0.8
PUD = cyl('A2_puddle', (SH2 + 0.6, 5.4, 0.004), 1.0, 0.008, _pm, v=40); PUD.scale = (1.5, 0.75, 1.0); PUD['noink'] = 1; PUD.visible_shadow = False
SQL = [plight(f'A2_sqL{i}', (AX2 + x, 4.2, 4.0), 260, (1.0, 0.78, 0.5), 0.2) for i, x in enumerate((-27.0, -17.0))]
SQL[1].name = 'A2N_key'; SHOPL.name = 'A2S_key'
# ======================= SET B: schoolroom 1850 (x 300): S02 dusk, S07 winter day, S11 night lamp, S15 bright day =======================
BXs = 300; WB = surf('schoolwall', 'school_wall', (3, 3)); FB = surf('schoolfloor', 'schoolfloor', (2, 2))
box('B_floor', (BXs, 0, -0.05), (9, 7.5, 0.1), FB, bv=0)['noink'] = 1
box('B_back', (BXs, 3.3, 1.7), (9, 0.2, 3.4), WB, bv=0)['noink'] = 1; box('B_right', (BXs + 4.6, 0, 1.7), (0.2, 7.5, 3.4), WB, bv=0)['noink'] = 1
box('B_front', (BXs, -3.85, 1.7), (9, 0.1, 3.4), WB, bv=0)['noink'] = 1
for nm_, (yc, ys) in (('B_lwA', (-2.65, 2.2)), ('B_lwB', (0.2, 0.9)), ('B_lwC', (2.95, 0.9))): box(nm_, (BXs - 4.6, yc, 1.7), (0.2, ys, 3.4), WB, bv=0)['noink'] = 1
for k, yc in enumerate((-0.95, 1.6)):   # two real window openings in the left wall (the camera flies out of / into them)
    box(f'B_wlo{k}', (BXs - 4.6, yc, 0.45), (0.2, 1.6, 0.9), WB, bv=0)['noink'] = 1; box(f'B_whi{k}', (BXs - 4.6, yc, 3.05), (0.2, 1.6, 0.7), WB, bv=0)['noink'] = 1
    for dz in (0.9, 1.6, 2.7): box(f'B_wf{k}{dz}', (BXs - 4.6, yc, dz), (0.22, 1.6, 0.06), DWOOD, bv=0.0)
    for dy in (-0.8, 0.0, 0.8): box(f'B_wm{k}{dy}', (BXs - 4.6, yc + dy, 1.8), (0.22, 0.06, 1.8), DWOOD, bv=0.0)
c_ = box('B_ceil', (BXs, 0, 3.45), (9, 7.5, 0.1), flat('ceil', lin((214, 200, 178)), 0.9), bv=0); c_['noink'] = 1
for k in range(4): box(f'B_beam{k}', (BXs - 3.4 + k * 2.2, 0, 3.32), (0.22, 7.5, 0.18), DWOOD, bv=0.01)
# outside the windows: the snowy canal backdrop (S07 "winter visit": the camera pans to the window and snow)
OUTB = card('B_outside', (BXs - 9.0, 0.3, 2.2), 12, 6.0, 'amsfar', rotz=math.radians(-90), emit=0.9)
OUTBN = card('B_outsideN', (BXs - 8.98, 0.3, 2.2), 12, 6.0, 'amsfarN', rotz=math.radians(-90), emit=0.7)
BOARD = card('B_board', (BXs - 0.8, 3.18, 1.9), 2.6, 1.52, 'board_1850', emit=0.2, ink=True)
ph('standing_chalkboard_01', 'B_easelboard', (BXs + 3.4, 2.4, 0), 200, 1.7, 'z')
box('B_desk', (BXs + 2.4, -1.1, 0.76), (1.5, 0.8, 0.06), DWOOD, bv=0.01)
for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)): box(f'B_deskleg{sx}{sy}', (BXs + 2.4 + sx * 0.69, -1.1 + sy * 0.34, 0.37), (0.06, 0.06, 0.74), DWOOD, bv=0.005)
box('B_deskfront', (BXs + 2.4, -1.47, 0.43), (1.4, 0.03, 0.6), DWOOD, bv=0.005)
PG = plane('B_page', (BXs + 2.4, -1.12, 0.792), 0.56, 0.4, card_mat('book_sketch', 'book_sketch', emit=0.3), horiz=True); PG['noink'] = 1
PG2 = plane('B_page2', (BXs + 2.4, -1.12, 0.793), 0.56, 0.4, card_mat('book_horse', 'book_horse', emit=0.3), horiz=True); PG2['noink'] = 1
INK = cyl('B_inkpot', (BXs + 2.95, -0.9, 0.83), 0.05, 0.1, flat('inkpot', lin((30, 30, 40)), 0.3), v=12)
OLAMP = ph('vintage_oil_lamp', 'B_oillamp', (BXs + 1.85, -0.85, 0.79), 0, 0.42, 'z')
ph('book_encyclopedia_set_01', 'B_books', (BXs + 2.9, -1.3, 0.79), 10, 0.3, 'x')
ph('wooden_bookshelf_worn', 'B_shelf', (BXs + 4.25, 0.6, 0), 270, 1.6, 'y')
BDESKS = []
for r_ in range(2):
    for c2 in range(3):
        x = BXs - 2.6 + c2 * 1.7; y = -0.3 + r_ * 1.25
        ph('SchoolDesk_01', f'B_sdesk{r_}{c2}', (x, y, 0), 180, 1.0, 'x'); BDESKS.append((x, y))
ph('mantel_clock_01', 'B_clock', (BXs + 4.0, 3.05, 1.6), 180, 0.35, 'z')
box('B_clockshelf', (BXs + 4.0, 3.1, 1.58), (0.6, 0.3, 0.04), DWOOD, bv=0.005)
box('B_shelf2', (BXs - 3.0, 3.1, 1.3), (1.0, 0.3, 0.04), DWOOD, bv=0.005)
cyl('B_stove', (BXs + 3.9, 2.6, 0.6), 0.34, 1.2, IRON, v=20); cyl('B_pipe', (BXs + 3.9, 2.6, 2.4), 0.08, 2.4, IRON, v=10)
SONG = card('B_song', (BXs + 0.9, 3.17, 1.55), 1.2, 0.857, 'song', emit=0.3, ink=True)
B_KEY = spot_at('B_key', (BXs - 6.5, -0.9, 2.6), (BXs + 1.0, 0.2, 0.2), 2600, col=(1.0, 0.86, 0.66), size=0.15, angle=55)
plight('B_fill', (BXs + 1.0, -3.0, 2.8), 160, (0.95, 0.92, 0.9), 3.0, 'AREA', shadow=False).rotation_euler = (math.radians(70), 0, math.radians(180))
BN_KEY = plight('BN_key', (BXs + 1.85, -0.85, 1.25), 0.0, (1.0, 0.7, 0.4), 0.05)   # the oil lamp on the desk (S11 night)
# ======================= SET C: 1850 harbour (x 600): S03, S04, S05 cafe, S17/S18 snowy dusk =======================
CX = 600
def harbour(X, modern=False):
    P = 'C2_' if modern else 'C_'
    water(P + 'water', X, -40, 170, 80, 'harbour', amp=0.16, speed=0.25, z=-0.9, rough=0.1)
    box(P + 'quay', (X, 6, -0.25), (130, 12, 0.5), QSTONE if not modern else SETTS, bv=0)['noink'] = 1
    box(P + 'quaywall', (X, -0.05, -0.75), (130, 0.3, 1.0), QBRICK, bv=0)
    box(P + 'deck', (X, 1.0, 0.02), (130, 2.0, 0.06), PLANK, bv=0)['noink'] = 1
    imgs = ['ch2', 'ch4', 'ch6', 'ch0', 'ch3', 'ch5', 'ch1', 'ch7']
    for i in range(15): gablehouse(P + f'wh{i}', X - 7 * FW + i * FW, 11.5, imgs[i % 8], emit=0.25)
    for i, x in enumerate([-16, -8, 0, 8, 16]): bollard(P + f'bol{i}', (X + x, 0.5, 0.0))
    skycard(P + 'far', (X, -78, 5), '+Y', 230, 62, 'amsfar', emit=0.8)
    skydome(P + 'sky', (X, 0), 150, 120, 'sky_winter', z0=-10, rep=3)
harbour(CX)
for i, (x, y) in enumerate([(-6, 3.0), (-5.3, 3.4), (9, 2.8)]): ph('Barrel_01', f'C_brl{i}', (CX + x, y, 0), i * 30, 0.9, 'z')
for i, (x, y) in enumerate([(-4.2, 3.2), (10.4, 3.0)]): ph('wooden_crate_02', f'C_crt{i}', (CX + x, y, 0), i * 25, 0.65, 'z')
ph('wooden_barrels_01', 'C_barrels', (CX + 13.5, 4.0, 0), 0, 1.2, 'z'); ph('vintage_suitcase', 'C_case', (CX + 2.6, 3.6, 0), 15, 0.6, 'x')
ph('dutch_ship_medium', 'C_ship', (CX - 30, -22, -1.2), 70, 22, 'x')
# cafe terrace on the quay (S05): awning, three tables, chairs, menu board
CAFE = CX - 22.0
box('C_awning', (CAFE, 8.6, 3.0), (6.0, 2.4, 0.06), flat('awning', lin((170, 40, 46)), 0.7), bv=0.01).rotation_euler = (math.radians(-12), 0, 0)
for i_ in range(6): box(f'C_awstripe{i_}', (CAFE - 2.5 + i_ * 1.0, 8.58, 3.03), (0.45, 2.42, 0.02), flat('awningw', lin((240, 232, 214)), 0.7), bv=0.0).rotation_euler = (math.radians(-12), 0, 0)
CAFE_T = [(CAFE - 1.6, 6.4), (CAFE + 0.9, 6.8), (CAFE + 2.9, 5.5)]
for i_, (x, y) in enumerate(CAFE_T): ph('round_wooden_table_01', f'C_ctab{i_}', (x, y, 0), i_ * 30, 0.76, 'z')
for i_, (x, y, rz) in enumerate([(CAFE - 2.3, 6.3, 90), (CAFE - 0.9, 6.5, 270), (CAFE + 0.2, 6.9, 90), (CAFE + 3.6, 5.5, 270)]): ph('WoodenChair_01', f'C_cch{i_}', (x, y, 0), rz, 0.95, 'z')
ph('tea_set_01', 'C_tea', (CAFE - 1.6, 6.4, 0.76), 0, 0.3, 'x')
ph('Lantern_01', 'C_lantern', (CAFE + 2.9, 5.5, 0.76), 0, 0.35, 'z')
C_LAMPS = [lamp(f'C_lamp{i}', (CX + x, 2.2, 0.0), night=True, energy=0.0) for i, x in enumerate([-14, -4, 6])]
C_LAMPS[1].name = 'CN_key'
SUNC = sun3('sunC', (math.radians(55), 0, math.radians(-140)), (1.0, 0.92, 0.80), 1.5); T_SUNC = DS.sun_target(SUNC)
SNOWC = [sph(f'C_drift{i}', (CX - 8 + i * 2.6, 9.0 + R.uniform(-0.3, 0.3), 0.0), 0.5 + R.uniform(0, 0.3), flat('snowdrift', lin((236, 240, 250)), 0.85), sc_=(1.8, 0.7, 0.35)) for i in range(8)]
SNOWC.append(box('C_snowquay', (CX, 6, 0.004), (60, 10, 0.01), SNOWM, bv=0)); SNOWC[-1]['noink'] = 1
CBENCH = ph('painted_wooden_bench', 'C_bench', (CX - 2.0, 4.6, 0), 0, 1.6, 'x')
# ---- the paddle steamer (ams asset): hull, rail, red-banded funnel, paddle boxes with the sunburst, turning wheels, smoke ----
WHEELS = []
def steamer(n, loc, heading=0.0, flags=False, book=False):
    root = empty(n, loc); root.rotation_euler = (0, 0, heading)
    HULL = flat('hull' + ('B' if book else ''), lin((34, 32, 40) if not book else (40, 60, 110)), 0.5); RED = flat('hullred', lin((170, 40, 40)), 0.6); WHITE = flat('rail', lin((236, 232, 222)), 0.6)
    bm = bmesh.new(); Lh = 14.0; Bh = 3.0; pts = [(-Lh / 2, -Bh / 2), (Lh / 2 - 2.6, -Bh / 2), (Lh / 2, 0), (Lh / 2 - 2.6, Bh / 2), (-Lh / 2, Bh / 2), (-Lh / 2 - 0.4, 0)]
    vb = [bm.verts.new((x * 0.92, y * 0.8, -0.9)) for x, y in pts]; vt = [bm.verts.new((x, y, 0.9)) for x, y in pts]
    bm.faces.new(vb[::-1]); bm.faces.new(vt)
    for i in range(len(pts)): j = (i + 1) % len(pts); bm.faces.new((vb[i], vb[j], vt[j], vt[i]))
    me = bpy.data.meshes.new(n + '_hull'); bm.to_mesh(me); bm.free(); h = bpy.data.objects.new(n + '_hull', me); L.C_SET.objects.link(h); me.materials.append(HULL); h.parent = root
    for sy in (-1, 1):
        b = box(n + f'_stripe{sy}', (0, sy * 1.52, 0.5), (11.0, 0.04, 0.18), RED, bv=0); b.parent = root
        rl = box(n + f'_rail{sy}', (-0.6, sy * 1.42, 1.25), (11.5, 0.06, 0.08), WHITE, bv=0); rl.parent = root
        for k in range(12): p_ = cyl(n + f'_rp{sy}{k}', (-6 + k * 1.0, sy * 1.42, 1.08), 0.03, 0.36, WHITE, v=6); p_.parent = root
        pb = cyl(n + f'_pbox{sy}', (0.4, sy * 1.75, 0.95), 1.25, 0.5, flat('pboxc', lin((236, 232, 222)), 0.6), v=28, rot=(math.radians(90), 0, 0)); pb.parent = root
        pc = card(n + f'_pboxc{sy}', (0.4, sy * 2.01, 1.5), 2.4, 1.5, 'paddlebox', emit=0.3, ink=True, face_=('-Y' if sy < 0 else '+Y'), coll=L.C_SET); pc.parent = root
        wh = empty(n + f'_wheel{sy}', (0.4, sy * 1.75, 0.95), root)
        for k in range(8):
            sp = box(n + f'_paddle{sy}{k}', (0, 0, 0), (0.12, 0.44, 1.1), DWOOD, bv=0.0); sp.parent = wh; a = k * math.pi / 4; sp.location = (math.cos(a) * 0.75, 0, math.sin(a) * 0.75); sp.rotation_euler = (0, -a, 0)
        WHEELS.append(wh)
    dk = box(n + '_deck', (-0.4, 0, 0.92), (12.4, 2.8, 0.06), PLANK, bv=0); dk.parent = root; dk['noink'] = 1
    cab = box(n + '_cabin', (-3.2, 0, 1.5), (3.4, 2.0, 1.1), WHITE, bv=0.03); cab.parent = root
    for sy in (-1, 1):
        for k in range(4): wc = card(n + f'_cw{sy}{k}', (-4.5 + k * 0.9, sy * 1.011, 1.55), 0.42, 0.42, 'winglow', emit=0.5, face_=('-Y' if sy < 0 else '+Y'), coll=L.C_SET); wc.parent = root
    fn = cyl(n + '_funnel', (0.6, 0, 2.6), 0.36, 3.2, flat('funnel', lin((30, 28, 34)), 0.5), v=20); fn.parent = root
    bd = cyl(n + '_fband', (0.6, 0, 3.7), 0.37, 0.4, RED, v=20); bd.parent = root
    ms = cyl(n + '_mast', (4.6, 0, 2.6), 0.06, 3.4, DWOOD, v=8); ms.parent = root
    fl = card(n + '_flag', (5.05, 0, 4.0), 0.9, 0.55, 'wrap0' if not flags else 'wrap4', emit=0.3, coll=L.C_SET); fl.parent = root
    if flags:
        fg = card(n + '_garland', (0, 0, 3.2), 12.0, 1.0, 'flags', emit=0.5, coll=L.C_SET); fg.parent = root
    root['funnel'] = (0.6, 0, 4.3); return root
def spin_wheels(f0, f1, rate=0.12):
    for wh in WHEELS:
        krot(wh, f0, (0, 0, 0)); krot(wh, f1, (0, rate * (f1 - f0), 0))
        for fc in wh.animation_data.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
def funnel_puffs(n, root, shot, f0, f1, every=10, img='fx_steam', size=0.9, rise=2.6, drift=(-1.2, 0)):
    """smoke from the funnel top: grows, rises, drifts; source = funnel, landing = fades in the sky (rule 382); flat FX cards (422)"""
    rr = random.Random(sum(map(ord, n))); fx_ = root['funnel']; k = 0
    for f in range(f0, f1, every):
        sc.frame_set(f)
        o = plane(f'{n}_p{k}', (0, 0, 0), size, size, fx_mat(img), coll=C(shot)); o['noink'] = 1; o['fx'] = 1; o.visible_shadow = False; o.pass_index = 6
        tc = o.constraints.new('LOCKED_TRACK'); tc.target = L.CAM[shot]; tc.track_axis = 'TRACK_NEGATIVE_Y'; tc.lock_axis = 'LOCK_Z'
        du = rr.randint(34, 46); base = root.matrix_world @ Vector(fx_)
        for j in range(0, du + 1, 2):
            t = j / du; s_ = 0.5 + 1.4 * t; o.scale = (s_, s_, s_); o.keyframe_insert('scale', frame=f + j)
            o.location = (base.x + drift[0] * t * 3 + rr.uniform(-0.05, 0.05), base.y + drift[1] * t * 3, base.z + rise * t); o.keyframe_insert('location', frame=f + j)
        o.cycles.use_motion_blur = False; vis(o, [(f, f + du)]); k += 1
STEAM1 = steamer('C_steamer', (CX + 30, -6.0, -0.2), heading=math.pi)
# ======================= SET E: storybook sea (x 900): painted sea, Spain coast with orange trees, storybook harbour + pier =======================
EX = 900
water('E_sea', EX, 0, 220, 170, 'seabook', amp=0.22, speed=0.3, z=-0.4, res=80, rough=0.3)
skycard('E_spain', (EX - 40, 62, 6), '-Y', 190, 51, 'spain', emit=0.85); skycard('E_city', (EX + 60, -72, 4), '+Y', 210, 57, 'amsfar', emit=0.85)
skydome('E_sky', (EX, 0), 160, 120, 'sky_book', z0=-10, rep=3)
EPX = EX + 40   # storybook pier
box('E_pier', (EPX, 5.5, 0.0), (14, 4, 0.3), PLANK, bv=0.02)['noink'] = 1
for k in range(8): cyl(f'E_pile{k}', (EPX - 6.5 + k * 1.85, 3.6, -0.6), 0.14, 1.6, DWOOD, v=8)
for i in range(6): gablehouse(f'E_h{i}', EPX - 2.5 * FW + i * FW, 9.0, ['ch1', 'ch5', 'ch2', 'ch6', 'ch0', 'ch4'][i], emit=0.4)
box('E_quay', (EPX, 8.0, -0.05), (40, 3.0, 0.3), QSTONE, bv=0)['noink'] = 1
EFLAGS = card('E_flags', (EPX, 5.2, 3.6), 12.0, 1.5, 'flags', emit=0.5); EFLAGS.visible_shadow = False
for sx in (-1, 1): cyl(f'E_flagpole{sx}', (EPX + sx * 6.0, 5.2, 1.9), 0.06, 3.8, DWOOD, v=8)
STEAMB = steamer('E_steamer', (EX - 30, -2.0, -0.2), heading=0.0, book=True)
SUNE_ = sun3('sunE', (math.radians(50), 0, math.radians(-40)), (1.0, 0.94, 0.82), 2.0); T_SUNE = DS.sun_target(SUNE_)
# ======================= SET F: night rooftops (x 1200): ridges along x =======================
FX = 1200; PANT = surf('pantile', 'pantile', (1.5, 1.5))
for i in range(12):
    x = FX - 22 + i * 4.0; hgt = 9.6 + (i % 3) * 0.3
    box(f'F_blk{i}', (x, 0, hgt / 2), (4.0, 7.0, hgt), flat('fwall', lin((120, 76, 60)), 0.9), bv=0.0)['noink'] = 1
    bm = bmesh.new(); xs = (x - 2.0, x + 2.0)
    v = [bm.verts.new(p) for p in [(xs[0], -3.6, hgt), (xs[1], -3.6, hgt), (xs[1], 0, hgt + 2.2), (xs[0], 0, hgt + 2.2), (xs[0], 3.6, hgt), (xs[1], 3.6, hgt)]]
    bm.faces.new((v[0], v[1], v[2], v[3])); bm.faces.new((v[3], v[2], v[5], v[4])); bm.faces.new((v[0], v[3], v[4])); bm.faces.new((v[1], v[5], v[2]))
    me = bpy.data.meshes.new(f'F_roof{i}'); bm.to_mesh(me); bm.free(); uv = me.uv_layers.new()
    for p in me.polygons:
        for li in p.loop_indices: co = me.vertices[me.loops[li].vertex_index].co; uv.data[li].uv = (co.x / 2.0, (co.y + co.z) / 2.0)
    o = bpy.data.objects.new(f'F_roof{i}', me); L.C_SET.objects.link(o); me.materials.append(PANT)
    card(f'F_fac{i}', (x, -3.61, hgt / 2), 4.0, hgt, ['ch0N', 'ch2N', 'ch4N', 'ch6N', 'ch1N', 'ch3N'][i % 6], emit=0.5)
    if i % 2 == 0: box(f'F_chim{i}', (x + 0.8, -0.9, hgt + 2.4), (0.6, 0.6, 1.4), QBRICK, bv=0.02)
    box(f'F_ridge{i}', (x, 0, hgt + 2.24), (4.0, 0.3, 0.12), flat('ridge', lin((90, 60, 50)), 0.8), bv=0.01)
RIDGE = lambda x: 9.6 + (int((x - (FX - 24)) // 4.0) % 3) * 0.3 + 2.3
skycard('F_moon', (FX + 8, 60, 30), '-Y', 14, 14, 'moon', emit=2.0); skycard('F_city', (FX, 80, 6), '-Y', 230, 62, 'amsfarN', emit=0.7)
skydome('F_sky', (FX, 0), 150, 120, 'sky_nightR', z0=-10, rep=3)
F_KEY = plight('F_key', (FX + 8, 30, 30), 26000, (0.62, 0.72, 1.0), 2.5)   # moon key (S12)
# ======================= SET C2: modern harbour on arrival day (x 1500): flags, welcome sign, lamps, crowd =======================
C2X = 1500
harbour(C2X, modern=True)
f_ = card('C2_flags', (C2X, 1.6, 3.4), 14.0, 1.75, 'flags', emit=0.5); f_.visible_shadow = False
for sx in (-1, 1): cyl(f'C2_flagpole{sx}', (C2X + sx * 7.0, 1.6, 1.8), 0.05, 3.6, IRON, v=8)
card('C2_welkom', (C2X, 11.48, 4.4), 5.2, 1.07, 'sign_welkom', emit=0.6, ink=True)
for i, x in enumerate([-12, -4, 4, 12]): ph('street_lamp_02', f'C2_mlamp{i}', (C2X + x, 2.4, 0), 0, 4.2, 'z')
ph('lifebuoy', 'C2_buoy', (C2X + 9.5, 0.4, 0.4), 0, 0.7, 'z'); ph('modular_street_seating', 'C2_seat', (C2X - 9.0, 6.0, 0), 0, 2.2, 'x')
ph('metal_trash_can', 'C2_bin', (C2X - 6.5, 6.1, 0), 0, 0.9, 'z')
GANG = box('C2_gangway', (C2X + 1.5, -0.6, 0.45), (1.2, 3.2, 0.08), PLANK, bv=0.01); GANG.rotation_euler = (math.radians(-14), 0, 0)
STEAM2 = steamer('C2_steamer', (C2X + 30, -4.6, -0.2), heading=math.pi, flags=True)
SUNC2 = sun3('sunC2', (math.radians(56), 0, math.radians(-140)), (1.0, 0.93, 0.82), 1.5); T_SUNC2 = DS.sun_target(SUNC2)
# ======================= SET J: modern living room (x 1800): calendar wall, presents, a real window to the night street =======================
JX = 1800; WJ = surf('homewall', 'home_wall', (3, 3)); FJ = surf('homefloor', 'homefloor', (2, 2)); BRK = surf('fireb', 'fireb', (1.5, 1.5))
box('J_floor', (JX, 0, -0.05), (8, 6.5, 0.1), FJ, bv=0)['noink'] = 1
box('J_back', (JX, 3.0, 1.55), (8, 0.2, 3.1), WJ, bv=0)['noink'] = 1; box('J_right', (JX + 4.1, 0, 1.55), (0.2, 6.5, 3.1), WJ, bv=0)['noink'] = 1
box('J_front', (JX, -3.35, 1.55), (8, 0.1, 3.1), WJ, bv=0)['noink'] = 1
box('J_lwA', (JX - 4.1, -2.0, 1.55), (0.2, 2.5, 3.1), WJ, bv=0)['noink'] = 1; box('J_lwB', (JX - 4.1, 2.1, 1.55), (0.2, 1.7, 3.1), WJ, bv=0)['noink'] = 1
box('J_wlo', (JX - 4.1, 0.0, 0.45), (0.2, 2.5, 0.9), WJ, bv=0)['noink'] = 1; box('J_whi', (JX - 4.1, 0.0, 2.85), (0.2, 2.5, 0.5), WJ, bv=0)['noink'] = 1
for dy in (-1.2, 0.0, 1.2): box(f'J_wm{dy}', (JX - 4.1, dy, 1.75), (0.22, 0.07, 1.7), flat('winwhite', lin((236, 232, 222)), 0.5), bv=0.0)
box('J_wsill', (JX - 3.95, 0.0, 0.88), (0.35, 2.6, 0.06), flat('winwhite', lin((236, 232, 222)), 0.5), bv=0.0)
c_ = box('J_ceil', (JX, 0, 3.15), (8, 6.5, 0.1), flat('ceilJ', lin((220, 210, 190)), 0.9), bv=0); c_['noink'] = 1
# outside the window: the night street of lit windows (S24 pull-out), other families visible as silhouettes in their windows
for i in range(5): gablehouse(f'J_out{i}', JX - 14.0, -8.0 + i * FW * 0.0 + (i - 2) * FW, ['ch0N', 'ch3N', 'ch5N', 'ch1N', 'ch6N'][i], face_='-Y', emit=0.6).rotation_euler = (0, 0, math.radians(-90))
box('J_street', (JX - 9.5, 0, -0.06), (10, 40, 0.1), SETTSW, bv=0)['noink'] = 1
skydome('J_sky', (JX - 10, 0), 80, 70, 'sky_nightR', z0=-10, rep=3)
box('J_fire', (JX + 1.6, 2.8, 0.8), (1.8, 0.5, 1.6), BRK, bv=0.02); box('J_mantel', (JX + 1.6, 2.55, 1.62), (2.2, 0.45, 0.12), DWOOD, bv=0.02)
box('J_hole', (JX + 1.6, 2.53, 0.48), (1.0, 0.04, 0.8), flat('hearthdark', lin((26, 18, 18)), 0.9), bv=0.0)['noink'] = 1
CAL4 = card('J_cal4', (JX - 1.6, 2.886, 1.7), 0.6, 0.76, 'cal4', emit=0.35, ink=True); CAL5 = card('J_cal5', (JX - 1.6, 2.891, 1.7), 0.6, 0.76, 'cal5', emit=0.35, ink=True)
ph('Sofa_01', 'J_sofa', (JX + 1.3, -1.4, 0), 0, 2.1, 'x'); ph('CoffeeTable_01', 'J_ctable', (JX + 1.2, -0.1, 0), 0, 1.0, 'x')
ph('ArmChair_01', 'J_arm', (JX - 2.5, 1.6, 0), 140, 0.9, 'x'); ph('potted_plant_02', 'J_plant', (JX + 3.6, 2.5, 0), 0, 1.1, 'z')
box('J_rug', (JX, 0.6, 0.01), (3.4, 2.4, 0.02), flat('rug', lin((150, 50, 50)), 0.95), bv=0.0)['noink'] = 1
GIFTS = []
for i, (x, y, s_) in enumerate([(-0.6, 1.4, 0.42), (0.2, 1.7, 0.34), (0.8, 1.2, 0.5), (-1.2, 0.9, 0.3), (1.3, 0.8, 0.36)]):
    GIFTS.append(box(f'J_gift{i}', (JX + x, y, s_ / 2), (s_, s_ * 0.9, s_), surf(f'wrap{i}', f'wrap{i}', (1, 1)), bv=0.01))
J_KEY = plight('J_key', (JX - 1.0, -0.6, 2.5), 420, (1.0, 0.8, 0.55), 0.12)
plight('J_fill', (JX + 1.5, -2.6, 2.6), 120, (0.95, 0.9, 1.0), 3.0, 'AREA', shadow=False).rotation_euler = (math.radians(70), 0, math.radians(180))
JW_L = [plight(f'J_outwin{i}', (JX - 13.2, (i - 2) * FW, 2.5), 220, (1.0, 0.72, 0.45), 0.6, shadow=False) for i in range(5)]
# ======================= SET H: 1850 hearth room (x 2100): the chimney flue opens into the hearth (S13), a cat on the rug =======================
HX = 2100
box('H_floor', (HX, 0, -0.05), (6, 5, 0.1), FB, bv=0)['noink'] = 1
box('H_back', (HX, 2.5, 1.5), (6, 0.2, 3.0), WB, bv=0)['noink'] = 1
for sx in (-1, 1): box(f'H_side{sx}', (HX + sx * 3.1, 0, 1.5), (0.2, 5, 3.0), WB, bv=0)['noink'] = 1
box('H_ceil', (HX, 0, 3.05), (6, 5, 0.1), flat('ceil', lin((214, 200, 178)), 0.9), bv=0)['noink'] = 1
for sx in (-1, 1): box(f'H_jamb{sx}', (HX + sx * 0.75, 2.2, 0.6), (0.4, 0.5, 1.2), BRK, bv=0.02)
box('H_lintel', (HX, 2.2, 1.3), (1.9, 0.5, 0.25), BRK, bv=0.02); box('H_mantel', (HX, 1.95, 1.48), (2.2, 0.4, 0.1), DWOOD, bv=0.02)
box('H_breast', (HX, 2.25, 2.25), (1.9, 0.45, 1.5), BRK, bv=0.02)
box('H_hole', (HX, 2.43, 0.6), (1.1, 0.04, 1.2), flat('hearthdark', lin((22, 16, 16)), 0.9), bv=0.0)['noink'] = 1
box('H_hearthstone', (HX, 1.7, 0.03), (2.2, 0.8, 0.06), QSTONE, bv=0.01)
for sx in (-1, 1):   # the flue shaft above the hearth (the camera follows the parcel down it)
    box(f'H_flue{sx}', (HX + sx * 0.5, 2.2, 5.5), (0.12, 0.8, 8.0), BRK, bv=0.0)['noink'] = 1
box('H_flueB', (HX, 2.62, 5.5), (1.1, 0.12, 8.0), BRK, bv=0.0)['noink'] = 1
for k in range(3): box(f'H_log{k}', (HX - 0.25 + k * 0.25, 2.25, 0.12), (0.18, 0.5, 0.14), DWOOD, bv=0.03)
HFL = sph('H_flame', (HX, 2.25, 0.3), 0.2, flat('flameH', lin((255, 170, 70)), 0.3, emit=4.0), sc_=(1.4, 0.6, 1.0)); HFL['noink'] = 1
H_KEY = plight('H_key', (HX, 1.7, 0.6), 260, (1.0, 0.6, 0.3), 0.06)
plight('H_fill', (HX + 1.2, -1.8, 2.4), 70, (0.7, 0.75, 1.0), 2.5, 'AREA', shadow=False).rotation_euler = (math.radians(70), 0, math.radians(180))
ph('Rockingchair_01', 'H_rock', (HX - 1.8, 0.8, 0), 40, 1.0, 'z'); ph('wooden_candlestick', 'H_candle', (HX - 0.6, 1.95, 1.53), 0, 0.3, 'z')
ph('wooden_stool_01', 'H_stool', (HX + 1.6, 0.9, 0), 0, 0.45, 'z')
box('H_rug', (HX, 0.6, 0.01), (2.6, 1.6, 0.02), flat('rugH', lin((120, 60, 40)), 0.95), bv=0.0)['noink'] = 1
_wm = flat('clog', lin((222, 186, 110)), 0.6); box('H_clog', (HX - 0.7, 1.55, 0.07), (0.14, 0.3, 0.12), _wm, bv=0.04)   # the shoe by the hearth (easter egg, rule 405)
cyl('H_carrot', (HX - 0.7, 1.6, 0.16), 0.03, 0.24, flat('carrot', lin((236, 120, 30)), 0.6), v=10, rot=(math.radians(70), 0, 0), r2=0.004)
# the cat (2D card, NEW): sits on the rug, startles (S13)
# ======================= SET G: gadget junk shed (x 2400): old gadgets, the steam contraption that falls apart (S19) =======================
GX = 2400
box('G_floor', (GX, 0, -0.05), (7, 5.5, 0.1), PLANK, bv=0)['noink'] = 1
for nm_, c__, s__ in (('G_back', (GX, 2.75, 1.6), (7, 0.2, 3.2)), ('G_l', (GX - 3.5, 0, 1.6), (0.2, 5.5, 3.2)), ('G_r', (GX + 3.5, 0, 1.6), (0.2, 5.5, 3.2))):
    box(nm_, c__, s__, surf('shedwall', 'quayplank', (1.5, 1.5)), bv=0)['noink'] = 1
box('G_ceil', (GX, 0, 3.25), (7, 5.5, 0.1), DWOOD, bv=0)['noink'] = 1
for i, (m_, x, y, rz, s_, ax) in enumerate([('old_tyre', -2.6, 2.0, 0, 0.8, 'x'), ('rusted_wheel_rim_01', -2.0, 2.3, 30, 0.6, 'x'), ('spinning_wheel_01', 2.4, 1.9, 200, 1.1, 'z'),
                                          ('vintage_radio_transceiver', -1.0, 2.2, 0, 0.45, 'x'), ('vintage_microscope', 1.4, 2.3, 180, 0.4, 'z'), ('old_drill_press', 2.9, 0.3, 270, 1.4, 'z'),
                                          ('metal_tool_chest', -2.9, 0.4, 90, 0.7, 'z'), ('filmstrip_projector_8mm', 0.2, 2.3, 180, 0.35, 'x'), ('vintage_electric_kettle', -1.6, 1.2, 0, 0.3, 'z'),
                                          ('Television_01', 0.9, 2.3, 180, 0.6, 'x'), ('boombox', -0.4, 1.5, 20, 0.45, 'x'), ('wooden_crate_02', -0.9, 2.2, 0, 0.6, 'z'), ('wooden_crate_01', 0.5, 2.3, 10, 0.55, 'z')]):
    z0 = 0.6 if m_ in ('vintage_radio_transceiver', 'filmstrip_projector_8mm', 'Television_01', 'vintage_microscope') else 0.0
    ph(m_, f'G_p{i}', (GX + x, y, z0), rz, s_, ax)
box('G_shelf', (GX + 0.4, 2.35, 0.58), (3.6, 0.6, 0.04), WOOD, bv=0.01)
G_KEY = spot_at('G_key', (GX - 5.5, -1.2, 2.6), (GX, 0.6, 0.3), 2200, col=(1.0, 0.92, 0.78), size=0.12, angle=55)
box('G_win', (GX - 3.5, -0.8, 1.9), (0.22, 1.2, 1.0), flat('shedwin', lin((210, 226, 240)), 0.4, emit=1.5), bv=0.0)['noink'] = 1
plight('G_fill', (GX + 1.0, -2.3, 2.4), 90, (0.9, 0.9, 1.0), 2.5, 'AREA', shadow=False).rotation_euler = (math.radians(70), 0, math.radians(180))
# ---- outdoor suns light only while their set is on screen (filled by the shot header's SUNPLAN) ----
def sunplan(plan, energy):
    for sn_, rngs_ in plan.items():
        so_ = bpy.data.objects[sn_]; so_.data.energy = 0.0; so_.data.keyframe_insert('energy', frame=-1)
        for a_, b_ in rngs_:
            so_.data.energy = energy[sn_]; so_.data.keyframe_insert('energy', frame=a_); so_.data.energy = 0.0; so_.data.keyframe_insert('energy', frame=b_ + 1)
        for fc in so_.data.animation_data.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
T_A2N = DS.lamp_target(SQL[1], 'SHT_A2N'); T_A2S = DS.lamp_target(SHOPL, 'SHT_A2S'); T_B = DS.lamp_target(B_KEY, 'SHT_B'); T_BN = DS.lamp_target(BN_KEY, 'SHT_BN')
T_CN = DS.lamp_target(C_LAMPS[1], 'SHT_CN'); T_F = DS.lamp_target(F_KEY, 'SHT_F'); T_J = DS.lamp_target(J_KEY, 'SHT_J'); T_H = DS.lamp_target(H_KEY, 'SHT_H'); T_G = DS.lamp_target(G_KEY, 'SHT_G')
print('SETS_AMS4_OK props', len(PROPLOG), 'classes', len(set(p[0] for p in PROPLOG)))
