# ===== sth8 (owner animatic notes Dec 4, item 8 + decision card: 5 new locations): new sets + props, new outdoor suns =====
exec(open('/root/cc/src/rb/props_c.py').read())   # sth7 props (armchair moved off the heater, owner item 4)
def stone(n, c, s, col=(206, 198, 184), rough=0.75, bv=0.02, coll=None):
    return box(n, c, s, flat('stone%d' % col[0], lin(col), rough), coll=coll, bv=bv)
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
def sun8(name, rot, col, angle=1.5):
    bpy.ops.object.light_add(type='SUN', rotation=rot); s_ = bpy.context.object; s_.name = name; s_.data.angle = math.radians(angle); s_.data.color = col; return s_
# ======================= SET N: harbour quay (x=800), sunny, a merchant ship moored; money rains on total strangers =======================
NX = 800
box('N_quay', (NX, -3.0, -0.25), (60, 11, 0.5), surf('quay8', 'quay8', (2.5, 2.5)), bv=0)['noink'] = 1
stone('N_edge', (NX, 2.6, -0.2), (60, 0.5, 0.6), (172, 164, 150))
for i in range(-5, 6): stone(f'N_edgeblk{i}', (NX + i * 2.5, 2.88, -0.75), (2.42, 0.1, 0.9), (150, 142, 128))
WATER = plane('N_water', (NX, 40.0, -1.2), 160, 75, water_mat(), horiz=True); WATER['noink'] = 1
for i, x in enumerate((-6.0, -1.5, 3.0, 7.5)): cyl(f'N_bollard{i}', (NX + x, 2.3, 0.25), 0.16, 0.5, flat('iron', lin((52, 62, 58)), 0.6), v=16); sph(f'N_bollcap{i}', (NX + x, 2.3, 0.52), 0.19, flat('iron', lin((52, 62, 58)), 0.6), sc_=(1, 1, 0.5))
ph('dutch_ship_large_01', 'N_ship', (NX + 2.0, 9.5, -1.6), 180, 26.0, 'x')
ph('modular_wooden_pier', 'N_pier', (NX - 17.0, 11.0, -1.4), 0, 19.0, 'y')
ph('wooden_barrels_01', 'N_barrels', (NX + 4.9, 0.1, 0), 15, 3.6, 'x')
for i, (x, y, r_, m_) in enumerate(((-4.7, 1.2, 10, 'wooden_crate_01'), (-3.4, 1.5, 80, 'wooden_crate_02'), (-4.7, 1.2, 10, 'wooden_crate_01'), (-6.2, -1.6, 5, 'wooden_crate_02'))):
    ph(m_, f'N_crate{i}', (NX + x, y, 0.352 if i == 2 else 0), r_, 0.83 if 'crate_01' in m_ else 0.53, 'x')   # r50b propcheck: crate_02 was 2.3x oversize; the stack sits exactly on the crate below
cyl('N_buoypost', (NX - 1.0, 2.25, 0.7), 0.06, 1.4, flat('postwood', lin((110, 76, 48)), 0.8), v=10)
ph('lifebuoy', 'N_lifebuoy', (NX - 1.0, 2.18, 0.65), 0, 0.75, 'z')
for i, x in enumerate((-14, -7, 0, 7, 14)): building(f'N_ware{i}', NX + x, -8.6, 7.0, 9.0 + (i % 2) * 2, f'facP{(i + 2) % 3}', depth=5.0).rotation_euler = (0, 0, math.pi)
sky_n = card('N_sky', (NX, 70, 14), 220, 50, 'sky_sth', emit=1.0); sky_n.visible_shadow = False; sky_n['fly'] = 1
SUNN = sun8('sunN', (math.radians(42), 0, math.radians(-140)), (1.0, 0.95, 0.86))
# ======================= SET V: Sanremo villa terrace (x=900), Mediterranean noon, striped parasol, sea below =======================
VX = 900
box('V_floor', (VX, 0, -0.05), (14, 10, 0.1), surf('wood_sth', 'wood_sth', (1, 1)), bv=0)['noink'] = 1
_terr = flat('terracotta', lin((196, 112, 76)), 0.8)
for i in range(-6, 7):
    for j in range(-4, 4): box(f'V_tile{i}_{j}', (VX + i * 1.0, j * 1.0 + 0.5, 0.005), (0.97, 0.97, 0.02), _terr, bv=0.004)['noink'] = 1
for i in range(-12, 13):
    cyl(f'V_bal{i}', (VX + i * 0.5, 4.6, 0.45), 0.07, 0.8, flat('marble', lin((236, 230, 218)), 0.35), v=12, r2=0.045)
box('V_rail', (VX, 4.6, 0.92), (12.6, 0.3, 0.1), flat('marble', lin((236, 230, 218)), 0.35), bv=0.02)
box('V_railbase', (VX, 4.6, 0.04), (12.6, 0.32, 0.08), flat('marble', lin((236, 230, 218)), 0.35), bv=0.02)
box('V_villa', (VX, -5.2, 3.0), (14, 0.4, 6.0), surf('wp_villa', 'wp_villa', (2, 1)), bv=0.02)['noink'] = 1
for i, x in enumerate((-4.5, 4.5)):
    card(f'V_arch{i}', (VX + x, -4.98, 1.4), 1.4, 2.6, 'dev_door', emit=0.3)
SEA = plane('V_sea', (VX, 60.0, -9.0), 220, 110, water_mat('sea8', (30, 92, 120)), horiz=True); SEA['noink'] = 1
sky_v = card('V_sky', (VX, 110, 14), 260, 60, 'sky_paris', emit=1.0); sky_v.visible_shadow = False; sky_v['fly'] = 1
ph('outdoor_table_chair_set_01', 'V_set', (VX - 1.6, 2.2, 0), 90, 1.83, 'y')
table('V_table', (VX + 0.2, 1.3), 1.6, 1.0, 0.76, top=flat('marbletop', lin((240, 236, 226)), 0.25), leg=flat('iron', lin((52, 62, 58)), 0.6))
cyl('V_pole', (VX + 0.2, 1.3, 1.25), 0.03, 2.5, flat('iron', lin((52, 62, 58)), 0.6), v=10)
PARA = cyl('V_parasol', (VX + 0.2, 1.3, 2.45), 1.5, 0.45, surf('stripes', 'stripes', (1, 1)), v=32, r2=0.03)
ph('tea_set_01', 'V_teaset', (VX + 0.1, 1.35, 0.79), -20, 0.45, 'x')
for i, (x, y) in enumerate(((0.55, 1.1), (0.62, 1.18), (0.5, 1.22))): ph('lemon', f'V_lemon{i}', (VX + x, y, 0.79), 30 * i, 0.09, 'z')
for i, x in enumerate((-5.6, 5.6)): ph('potted_plant_02', f'V_plant{i}', (VX + x, 3.8, 0), 40 * i, 1.4, 'z')
for i, x in enumerate((-3.2, 3.6)): ph('planter_box_01', f'V_planter{i}', (VX + x, 4.1, 0), 0, 1.0, 'x')
ph('ceramic_vase_02', 'V_vase', (VX + 2.4, 4.2, 0.98), 0, 0.42, 'z')
SUNV = sun8('sunV', (math.radians(50), 0, math.radians(-60)), (1.0, 0.92, 0.78), 1.0)
# ======================= SET K: court steps (x=1000), cool overcast morning, wide stone stairs, columns, the great door =======================
KX = 1000
box('K_ground', (KX, -4, -0.05), (60, 16, 0.1), surf('court8', 'court8', (2.2, 2.2), rough=0.6), bv=0)['noink'] = 1
for k in range(8): stone(f'K_step{k}', (KX, 1.0 + k * 0.42, 0.09 + k * 0.18), (14 - k * 0.3, 0.42 + (8 - k) * 0.0, 0.18), (210 - k * 3, 204 - k * 3, 192 - k * 3), bv=0.01)
stone('K_porch', (KX, 6.6, 0.75), (14, 4.0, 1.5), (204, 198, 186))
for k in range(6): cyl(f'K_col{k}', (KX - 5.0 + k * 2.0, 5.3, 1.5 + 3.5), 0.42, 7.0, flat('stonecolK', lin((222, 216, 204)), 0.55), v=24)
stone('K_entab', (KX, 5.3, 8.85), (13.0, 1.4, 0.7), (214, 208, 196)); stone('K_pedi', (KX, 5.3, 9.6), (11.0, 1.2, 0.8), (214, 208, 196))
stone('K_wall', (KX, 8.2, 5.0), (16, 0.6, 10.0), (190, 182, 168))
ph('large_castle_door', 'K_door', (KX, 7.88, 1.5), 0, 3.6, 'z')
card('K_sign', (KX, 4.58, 8.85), 5.2, 0.55, 'sign_hall', emit=0.4, ink=True)
for i, x in enumerate((-6.4, 6.4)): stone(f'K_plinth{i}', (KX + x, 0.8, 0.6), (1.2, 1.2, 1.2), (196, 190, 178)); ph('gothic_statue', f'K_statue{i}', (KX + x, 0.8, 1.2), 180 if i else 0, 1.5, 'z')
for i, x in enumerate((-2.2, 2.2)): ph('lion_head', f'K_lion{i}', (KX + x, 7.84, 3.3), 0, 0.55, 'z')
for i, x in enumerate((-11, 11)): building(f'K_side{i}', KX + x, 7.0, 7.0, 11.0, f'facS{(i + 3) % 5}', roof=(60, 70, 80))
sky_k = card('K_sky', (KX, 60, 16), 200, 50, 'sky_sth', emit=0.9); sky_k.visible_shadow = False; sky_k['fly'] = 1
SUNK = sun8('sunK', (math.radians(38), 0, math.radians(-115)), (0.86, 0.92, 1.0), 6.0)
# ======================= SET B: bank vault (x=1100): steel deposit wall, the round vault door, caged lamp key =======================
BX = 1100
room(BX, 7.0, 7.0, 3.2, surf('deposit', 'deposit', (3, 2)), surf('vault8', 'vault8', (2.4, 2.4), rough=0.3), win=None, ceil_col=(120, 122, 128))
VD = cyl('B_vaultdoor', (BX + 1.4, -0.55, 1.5), 1.35, 0.42, flat('vaultsteel', lin((128, 132, 138)), 0.22, metal=0.85), v=48, rot=(math.radians(90), 0, 0))
for k_, a_ in enumerate((0, 120, 240)):
    sp = cyl(f'B_spoke{k_}', (0, 0, 0), 0.05, 1.1, flat('brassV', lin((196, 160, 80)), 0.3, metal=0.8), v=10); sp.parent = VD; sp.location = (0, 0.35, 0); sp.rotation_euler = (0, math.radians(a_), 0)
hub = cyl('B_hub', (0, 0, 0), 0.18, 0.1, flat('brassV', lin((196, 160, 80)), 0.3, metal=0.8), v=24); hub.parent = VD; hub.location = (0, 0, 0.26)
VDHINGE = empty('B_hinge', (BX + 1.4 - 1.35, -0.55, 1.5)); VD.parent = VDHINGE; VD.location = (1.35, 0, 0)
stone('B_doorring', (BX + 1.4, -0.35, 1.5), (3.0, 0.1, 3.0), (90, 92, 98))
for i, x in enumerate((-2.0, -1.2)): ph('wooden_military_crate', f'B_crate{i}', (BX + x, 2.6, 0.46 * i), 0, 1.24, 'x')
ph('treasure_chest', 'B_chest', (BX + 2.2, 2.6, 0), -15, 0.96, 'x')
KEY_B = plight('B_key', (BX - 1.0, 1.0, 2.7), 700, (1.0, 0.86, 0.62), 0.05)
cyl('B_lampcage', (BX - 1.0, 1.0, 2.85), 0.16, 0.3, flat('cage', lin((40, 40, 44)), 0.5), v=12)
sph('B_bulb', (BX - 1.0, 1.0, 2.75), 0.06, flat('bulb', lin((255, 230, 170)), 0.3, emit=12.0)).visible_shadow = False
plight('B_fill', (BX, -2.8, 2.4), 120, (0.8, 0.92, 1.0), 4.0, 'AREA', shadow=False).rotation_euler = (math.radians(75), 0, 0)
T_B = DS.lamp_target(KEY_B, 'SHT_B')
# ======================= SET R: royal study (x=1200): crimson damask, the king's desk, grandfather clock, bust, chandelier, window key =======================
RRX = 1200
room(RRX, 7.0, 6.5, 3.6, surf('wp_royal', 'wp_royal', (3, 3)), surf('wood_dark', 'wood_dark', (2, 2)), win=('R', 0.4, 1.8, 0.9, 2.8))
KEY_R = spot_at('R_key', (RRX + 4.6, 0.4, 2.7), (RRX + 0.2, 0.6, 0.3), 2500, angle=60)
plight('R_fill', (RRX - 1.0, -2.4, 2.6), 150, (0.92, 0.9, 1.0), 3.5, 'AREA', shadow=False).rotation_euler = (math.radians(70), 0, math.radians(200))
table('R_desk', (RRX, 1.1), 1.9, 0.95, 0.78, top=flat('deskleather', lin((60, 90, 60)), 0.5), leg=flat('dwoodR', lin((70, 40, 26)), 0.5))
ph('vintage_grandfather_clock_01', 'R_clock', (RRX - 2.7, 2.95, 0), 0, 2.2, 'z')
ph('ClassicConsole_01', 'R_console', (RRX + 1.6, 2.95, 0), 0, 1.54, 'x'); ph('marble_bust_01', 'R_bust', (RRX + 1.6, 2.95, 0.95), 0, 0.55, 'z')
ph('GothicCommode_01', 'R_commode', (RRX - 1.2, 2.95, 0), 0, 1.2, 'x')
ph('Chandelier_01', 'R_chand', (RRX, 1.0, 2.75), 0, 0.8, 'z')
ph('wooden_candlestick', 'R_candle', (RRX - 0.7, 1.35, 0.81), 0, 0.24, 'z')
ph('mantel_clock_01', 'R_mclock', (RRX - 1.2, 2.95, 1.21), 0, 0.36, 'x')
ph('brass_goblets', 'R_goblets', (RRX + 0.75, 1.4, 0.81), 0, 0.36, 'x')
frame_pic('R_portrait', (RRX - 0.2, 3.18, 2.2), 0.8, 0.95, 'king_h_proud', frame_col=(196, 160, 80))
for i, x in enumerate((-0.8, 0.8)):
    cu = card(f'R_curtain{i}', (RRX + 3.3, 0.4 + x * 1.25, 1.9), 0.7, 3.4, 'curtain', rotz=math.pi / 2, emit=0.15); cu.visible_shadow = True
T_R = DS.lamp_target(KEY_R, 'SHT_R')
# ======================= SET G: ministry office (x=1300): green stripes, long desk, cabinets, telephone clock, window key from the left =======================
GX = 1300
room(GX, 7.5, 6.5, 3.4, surf('wp_ministry', 'wp_ministry', (3, 3)), surf('wood_sth', 'wood_sth', (2, 2)), win=('L', 0.5, 1.8, 0.9, 2.6))
KEY_G = spot_at('G_key', (GX - 4.6, 0.5, 2.7), (GX + 0.2, 0.6, 0.3), 2300, col=(0.92, 0.96, 1.0), angle=60)
plight('G_fill', (GX + 1.5, -2.4, 2.6), 130, (1.0, 0.9, 0.8), 3.0, 'AREA', shadow=False).rotation_euler = (math.radians(70), 0, math.radians(160))
table('G_desk', (GX, 0.95), 3.2, 1.1, 0.76, top=flat('gdesk', lin((96, 62, 40)), 0.45))
ph('painted_wooden_cabinet', 'G_cabinet', (GX + 2.6, 2.95, 0), 0, 1.19, 'x')
ph('wooden_bookshelf_worn', 'G_shelf', (GX - 2.4, 2.95, 0), 0, 1.37, 'x')
ph('vintage_telephone_wall_clock', 'G_phone', (GX + 1.0, 3.12, 1.6), 0, 0.5, 'z')
for i, x in enumerate((-0.9, 0.9)): ph('dining_chair_02', f'G_chair{i}', (GX + x, 1.9, 0), 180, 0.97, 'z')
cyl('G_lampbase', (GX - 1.1, 1.2, 0.8), 0.08, 0.04, flat('brass', lin((176, 136, 64)), 0.35, metal=0.6), v=16)
cyl('G_lampshade', (GX - 1.1, 1.2, 1.12), 0.07, 0.36, flat('greenglass', lin((40, 120, 70)), 0.2, emit=1.5), v=20, rot=(0, math.radians(90), 0))
ph('vintage_oil_lamp', 'G_oil', (GX + 1.3, 1.25, 0.79), 0, 0.5, 'z')
card('G_flag', (GX - 0.4, 3.16, 2.3), 1.1, 0.7, 'sign_bank', emit=0.3, ink=True)
T_G = DS.lamp_target(KEY_G, 'SHT_G')
# extra props for the sth7 sets (owner item 4: more real 3D objects per set)
ph('vintage_grandfather_clock_01', 'T_clock', (TX + 3.2, 2.95, 0), 0, 2.1, 'z')
ph('lantern_chandelier_01', 'C_lantern', (CX + 1.8, 0.8, 2.5), 0, 0.7, 'z')
ph('wine_bottles_01', 'C_bottles', (CX - 2.6, 1.2, 1.1), 90, 0.68, 'x')
ph('ornate_mirror_01', 'C_mirror', (CX - 1.6, 3.13, 1.8), 0, 0.74, 'z')
ph('vintage_oil_lamp', 'O_oillamp', (OX - 0.75, 2.05, 0.93), 0, 0.5, 'z')
ph('pocket_watch', 'O_watch', (OX + 0.0, 1.62, 0.95), 30, 0.08, 'z')
ph('fancy_picture_frame_01', 'H_frameA', (HX - 4.4, 4.86, 2.6), 0, 1.2, 'x')
# ---- outdoor suns: each sun lights only while its set is on screen (the sth7 Q/X keys are replaced) ----
SUNPLAN = {'sunQ': [(454, 564), (642, 732)], 'sunN': [(130, 180)], 'sunV': [(310, 464)], 'sunK': [(554, 652)], 'sunX': [(1772, END)]}
SUNE = {'sunQ': 6.0, 'sunN': 5.6, 'sunV': 6.4, 'sunK': 3.6, 'sunX': 4.9}
for sn_, rngs_ in SUNPLAN.items():
    so_ = bpy.data.objects[sn_]; so_.data.animation_data_clear(); so_.data.energy = 0.0; so_.data.keyframe_insert('energy', frame=0)
    for a_, b_ in rngs_:
        so_.data.energy = SUNE[sn_]; so_.data.keyframe_insert('energy', frame=a_); so_.data.energy = 0.0; so_.data.keyframe_insert('energy', frame=b_ + 1)
    for fc in so_.data.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
T_SUNN = DS.sun_target(SUNN); T_SUNV = DS.sun_target(SUNV); T_SUNK = DS.sun_target(SUNK)
SUN_OF = {'S03': 'sunN', 'S05': 'sunV', 'S06': 'sunQ', 'S07': 'sunK', 'S08': 'sunQ', 'S20': 'sunX'}
print('SETS8_OK', len(PROPLOG))
