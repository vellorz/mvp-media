# j7_build.py (journey J7 = S22-S24, Lisbon mock run, present day). Built on track B's mt_build helpers (j78_common).
#   python j7_build.py RIG.blend KITDIR NOW.blend VAULT.blend SHOP.blend WORDS.json KITMAP.json OUT.blend
# S22 street_NOW: 12 crowd copies queue at MARK_queue_0..11 facing the shop door (4 hold tart boxes), a Lisbon tram passes
#     on the near rails (K follow 'tram' 1607-1675): it rolls up the street toward the camera and brakes beside the queue. Camera cam_S22
#     looks DOWN the queue (yaw 60, hero = one person, crowd_4: a whole-queue hero box makes place() diverge).
# S23 VAULT set (rotated -90 so its door wall faces the camera): baker pushes the open door shut, turns the key on 'secret';
#     door carries a PRIVADO plaque (K crash 1738 on the door). Own camera cam_S23 (whip join).
# S24 SHOP set: baker1 presses dough into the tins (callback to S10), baker2 pulls the tray of burnt-top tarts out of the oven,
#     the customer grins. Own camera cam_S24 (K frame_spec insert = builder pose; a shared camera would be cleared by
#     rickframe.place_journeys and hold the S23 pose). Interiors use the B/S grade (Standard + MHC) with per-shot exposure keys.
import bpy, sys, os, json, math, random
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import j78_common as J
from j78_common import key_hide, kloc, add_char, show_char, face_seq, ground, idle, hand_drift, set_yaw, turnkeys, mat, box, cyl

A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
RIG, KIT, NOW, VAULT, SHOP, WORDS, KITMAP, OUT = [os.path.abspath(x) for x in A[:8]]
words = json.load(open(WORDS)); kmap = json.load(open(KITMAP))['cast']
def wf(w, after=0):
    for x in words:
        f = int(round(x['start'] * 30))
        if f >= after and x['word'].lower().strip('.,!?\'"').startswith(w): return f
    raise KeyError(w)
SH = {'S22': (1585, 1697), 'S23': (1697, 1799), 'S24': (1799, 1876)}
F0, F1 = 1585, 1876
sc = J.setup(RIG, KIT, F0, F1); O = bpy.data.objects
EXPO = {'S22': float(os.environ.get('EXPO22', '0.0')), 'S23': float(os.environ.get('EXPO23', '0.45')), 'S24': float(os.environ.get('EXPO24', '-0.25'))}

# ---------------- sets ----------------
ntop, nroot, nworld = J.append_set(NOW, {'SET_STREET', 'LIGHTS', 'FX', 'FX_SRC', 'MARKS'}, 'NOW', (0, 0, 0))
with bpy.data.libraries.load(VAULT) as (s_, d_): vcols = set(s_.collections)
with bpy.data.libraries.load(SHOP) as (s_, d_): scols = set(s_.collections)
print('INTERIOR_COLS', vcols, scols)
vtop, vroot, _ = J.append_set(VAULT, vcols, 'VAULT', (100, 0, 0), -90.0)
stop, sroot, _ = J.append_set(SHOP, scols, 'SHOP', (200, 0, 0), 0.0)
sc.world = nworld
for n in ('LL_chr_cards', 'LL_chr_only', 'LL_twins'):
    if n not in bpy.data.collections: sc.collection.children.link(bpy.data.collections.new(n))
    elif bpy.data.collections[n].name not in sc.collection.children: sc.collection.children.link(bpy.data.collections[n])
def V(root, x, y, z=0.0):
    bpy.context.view_layer.update(); return root.matrix_world @ Vector((x, y, z))
def inset(top, pref):
    """object of this set whose name starts with pref (appended copies may carry .001)"""
    for o in top.all_objects:
        if o.name == pref or (o.name.startswith(pref + '.') and o.name[len(pref) + 1:].isdigit()): return o
    raise KeyError(pref)
for o in list(stop.all_objects):   # S19 wheeled ovens never show in S24
    if o.name.startswith('S2_bigoven'): o.hide_render = True; o.hide_viewport = True
# lights only inside their own shot
for top, rng in ((ntop, [SH['S22']]), (vtop, [SH['S23']]), (stop, [SH['S24']])):
    for o in list(top.all_objects):
        if o.type == 'LIGHT': key_hide(o, rng)
# per-shot exposure (CONSTANT keys)
for s, (a, b) in SH.items():
    sc.view_settings.exposure = EXPO[s]; sc.view_settings.keyframe_insert('exposure', frame=a)
for fc in sc.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'

# ---------------- cameras ----------------
c22 = J.camera('cam_S22', loc=(4.5, -8.0, 1.2), target=(4.5, 1.3, 1.0), lens=24)
c24 = J.camera('cam_S24', loc=V(sroot, -0.55, 0.62, 1.75), target=V(sroot, -0.82, 2.75, 0.98), lens=28)
c23 = J.camera('cam_S23', loc=V(vroot, 1.0, 1.4, 1.0), target=V(vroot, -1.3, 1.2, 1.0), lens=24)   # own camera: S22's follow offsets are held to the camera's last frame
c24.data.keyframe_insert('lens', frame=SH['S24'][0]); c24.data.lens = 31; c24.data.keyframe_insert('lens', frame=SH['S24'][1]); c24.data.lens = 28   # mild push; K's chain is off here (it pushed into baker1 and lost the customer)
CAM = {'S22': c22, 'S23': c23, 'S24': c24}; J.G['CAM'] = CAM
for k, (a, b) in SH.items():
    m = sc.timeline_markers.new(k, frame=a); m.camera = CAM[k]
sc.camera = c22
for o in list(stop.all_objects) + list(vtop.all_objects):   # steam / smoke cards face the shot camera
    for cn in o.constraints:
        if hasattr(cn, 'target') and cn.target is not None and cn.target.type == 'CAMERA': cn.target = c24 if o.name in stop.all_objects else c23
PROPS = bpy.data.collections.new('PROPS_J7'); sc.collection.children.link(PROPS)
CONTACTS = []; TURN = {}; LOG = []

# =============== S22: modern queue + tram ===============
a, b = SH['S22']
YAWS = [-60, -75, -45, -90, -30, -60, -15, -45, -75, -60, -30, -45]
FACESET = ['neutral', 'content', 'happy', 'smile', 'blink', 'grin', 'surprise', 'back']
g = random.Random(2222); crowd = []; f_tram = 1607
for i in range(12):
    mk = J.wloc('MARK_queue_%d' % i); kind = kmap['S22']['crowd_%d' % (i + 1)]
    ch = add_char('S22_crowd_%d' % (i + 1), kind, 'S22', (mk.x, mk.y, ground(mk.x, mk.y)), FACESET)
    show_char(ch, (a, b)); crowd.append(ch)
    y0 = YAWS[i]; keys = [[a, y0]]
    if i in (3, 6, 9):   # three heads turn to the passing tram (towards camera) and back
        t0 = f_tram + 8 + 6 * (i // 3)
        keys += [[t0, y0], [t0 + 3, y0 / 2.0], [t0 + 6, 0], [t0 + 30, 0], [t0 + 33, y0 / 2.0], [t0 + 36, y0]]
    keys.append([b, y0]); TURN[ch['inst']] = turnkeys(keys); set_yaw(ch, keys)
    seq = [(a, g.choice(['neutral', 'content', 'smile'])), (a + g.randint(10, 20), 'blink')]
    f = a + 24
    while f < b - 6:
        seq.append((f, g.choice(['content', 'happy', 'smile', 'neutral'])))
        if g.random() < 0.5: seq.append((f + g.randint(14, 20), 'blink')); seq.append((f + g.randint(22, 24), g.choice(['content', 'smile'])))
        f += g.randint(28, 40)
    if i in (3, 6, 9): seq.append((f_tram + 16 + 6 * (i // 3), 'surprise')); seq.append((f_tram + 30 + 6 * (i // 3), 'happy'))
    face_seq(ch, [x for x in seq if x[0] < b], b)
    idle(ch, a, b, 900 + i)
    hold = i in (1, 4, 7, 10)
    if hold:   # tart box (white card box, blue band) held in the right mitten
        bxo = box('S22_tartbox_%d' % (i + 1), (0, 0.006, -0.02), (0.17, 0.11, 0.07), mat('j7_box_white', (0.92, 0.90, 0.84), 0.6), PROPS, 0.004)
        box('S22_tartbox_band_%d' % (i + 1), (0, 0, 0), (0.172, 0.112, 0.022), mat('j7_box_blue', (0.08, 0.22, 0.55), 0.5), PROPS, 0, parent=bxo)
        h = ch['objs'][ch['inst'] + '_h31']
        cpo = bxo.constraints.new('CHILD_OF'); cpo.target = h; cpo.inverse_matrix = Matrix.Identity(4)
        key_hide(bxo, [(a, b)])
        CONTACTS.append({'shot': 'S22', 'char': ch['inst'], 'hand': 'h31', 'prop': bxo.name, 'grab': a, 'release': b - 1, 'kind': 'hold'})
    for hd in (('h3-1',) if hold else ('h31', 'h3-1')):
        if ch['inst'] + '_' + hd in ch['objs']: hand_drift(ch, hd, a, b, 1300 + i * 7 + len(hd))
# tram: Lisbon yellow/cream single car on the near rails (street.py NOW rails ry -0.8), passes left -> right
TR = bpy.data.objects.new('S22_tram', None); PROPS.objects.link(TR)
yel, crm, dk, gl, gr = mat('j7_tram_yellow', (0.93, 0.68, 0.06), 0.45), mat('j7_tram_cream', (0.90, 0.86, 0.74), 0.5), mat('j7_tram_dark', (0.06, 0.06, 0.07), 0.6), mat('j7_tram_glass', (0.10, 0.14, 0.18), 0.12), mat('j7_tram_roof', (0.32, 0.33, 0.34), 0.6)
box('S22_tram_low', (0, 0, 0.98), (8.4, 2.2, 1.24), yel, PROPS, 0.05, TR)
box('S22_tram_up', (0, 0, 2.05), (8.3, 2.14, 0.92), crm, PROPS, 0.05, TR)
box('S22_tram_roof', (0, 0, 2.58), (8.0, 1.96, 0.2), gr, PROPS, 0.06, TR)
for k in range(6):
    for sy in (-1, 1):
        box('S22_tram_win', (-3.3 + k * 1.32, sy * 1.085, 2.06), (1.0, 0.03, 0.66), gl, PROPS, 0.01, TR)
for sx in (-1, 1):
    box('S22_tram_bogie', (sx * 2.6, 0, 0.30), (2.0, 1.7, 0.36), dk, PROPS, 0.03, TR)
    box('S22_tram_endwin', (sx * 4.165, 0, 2.06), (0.03, 1.6, 0.66), gl, PROPS, 0.01, TR)
    cyl('S22_tram_lamp', (sx * 4.22, 0, 1.12), 0.09, 0.05, mat('j7_tram_lamp', (1.0, 0.95, 0.8), 0.3, 2.0), PROPS, (0, math.pi / 2, 0), 16, TR)
cyl('S22_tram_pole', (1.2, 0, 3.4), 0.025, 2.2, dk, PROPS, (0, math.radians(-62), 0), 8, TR)
box('S22_tram_band', (0, 0, 1.52), (8.44, 2.24, 0.06), mat('j7_tram_band', (0.55, 0.10, 0.06), 0.5), PROPS, 0.01, TR)
ry = -0.8 + float(os.environ.get('TRAM_DY', '0.0'))
x0, x1 = float(os.environ.get('TRAM_X0', '-30')), float(os.environ.get('TRAM_X1', '-3'))
kloc(TR, a, Vector((x0, ry, 0.0)), 'CONSTANT'); kloc(TR, f_tram, Vector((x0, ry, 0.0)), 'BEZIER'); kloc(TR, 1675, Vector((x1, ry, 0.0)), 'CONSTANT')
for o in [TR] + list(TR.children_recursive): key_hide(o, [(a, b)]) if o.type == 'MESH' else None
LOG.append('S22 tram = builder primitive (yellow/cream boxes), no library tram model: INFERRED look')

# =============== S23: vault door marked private, key turns on 'secret' ===============
a, b = SH['S23']
f_sec = wf('secret', a)
bk = add_char('S23_baker', kmap['S23']['baker_1'], 'S23', V(vroot, -1.15, 1.6, 0), ['determined', 'side_eye', 'smug', 'blink', 'content', 'neutral'])
bk['root'].location.z = ground(bk['root'].location.x, bk['root'].location.y)
show_char(bk, (a, b))
# he notices us in the doorway, turns, shuts the door, locks it on 'secret', then looks at us again (lead's idea pass)
k23 = [[a, -15], [a + 11, -15], [a + 14, -38], [a + 17, -60], [f_sec + 9, -60], [f_sec + 12, -38], [f_sec + 15, -15], [b, -15]]; TURN['S23_baker'] = turnkeys(k23); set_yaw(bk, k23)
face_seq(bk, [(a, 'neutral'), (a + 4, 'blink'), (a + 7, 'side_eye'), (a + 14, 'determined'), (a + 30, 'blink'), (a + 33, 'determined'), (f_sec - 14, 'side_eye'), (f_sec + 2, 'smug')], b)
idle(bk, a, b, 2323, 0.012)
# the lantern table stood between camera and baker (stills): slide it to the side wall; tame the door leak light; wall behind the open door
for o in vtop.all_objects:
    if o.parent == vroot and o.name.startswith(('S2_vault_table', 'S2_ironbox', 'S2_recipe_paper', 'S2_vault_lantern', 'S2_vault_halo')): o.location.y += 0.52
    if o.type == 'LIGHT' and o.name.startswith('S2_vault_door_leak'): o.data.energy *= 0.2
box('S23_passage_wall', (-1.95, 0.9, 1.1), (0.05, 2.4, 2.6), mat('j7_passage', (0.20, 0.13, 0.08), 0.9), PROPS, 0, vroot)
for o in vtop.all_objects:
    if 'frontwall' in o.name: o.visible_camera = True   # after the crash the camera saw past the open side into the sky
door = inset(vtop, 'S2_vault_door'); pv = inset(vtop, 'S2_vault_door_pv'); kh = inset(vtop, 'S2_vault_keyhole')
door.name = 'S23_private_door'   # K subject private_door (children: straps, rivets, lock plate, keyhole, ring)
f_push0, f_push1 = a + 17, a + 29
pv.rotation_mode = 'XYZ'
pv.rotation_euler = (0, 0, math.radians(-25)); pv.keyframe_insert('rotation_euler', frame=a); pv.keyframe_insert('rotation_euler', frame=f_push0)
pv.rotation_euler = (0, 0, 0); pv.keyframe_insert('rotation_euler', frame=f_push1)
# PRIVADO plaque on the inner face (door local: inner face x +0.04)
pl = box('S23_plaque', (0.048, 0.0, 0.52), (0.012, 0.40, 0.13), mat('j7_plaque', (0.85, 0.80, 0.66), 0.5), PROPS, 0.003, door)
cu = bpy.data.curves.new('S23_privado', 'FONT'); cu.body = 'PRIVADO'; cu.size = 0.075; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
tx = bpy.data.objects.new('S23_privado', cu); PROPS.objects.link(tx); tx.data.materials.append(mat('j7_ink', (0.05, 0.03, 0.02), 0.7))
tx.parent = door; tx.matrix_parent_inverse = Matrix.Identity(4); tx.location = (0.0565, 0.0, 0.52); tx.rotation_euler = (math.pi / 2, 0, math.pi / 2)
# key in the lock: pivot on the keyhole axis (door normal = door local +x), shaft + bow ring
bpy.context.view_layer.update()
kp_ = bpy.data.objects.new('S23_key_pv', None); PROPS.objects.link(kp_); kp_.parent = door; kp_.matrix_parent_inverse = Matrix.Identity(4)
kp_.location = kh.location + Vector((0.004, 0, 0)) if kh.parent == door else door.matrix_world.inverted() @ kh.matrix_world.translation
brass = mat('j7_brass', (0.78, 0.58, 0.22), 0.3, 0, 0.9)
cyl('S23_key_shaft', (0.03, 0, 0), 0.006, 0.06, brass, PROPS, (0, math.pi / 2, 0), 10, kp_)
bpy.ops.mesh.primitive_torus_add(major_radius=0.022, minor_radius=0.006, location=(0, 0, 0)); bow = bpy.context.active_object
bow.name = 'S23_key_bow'; [c_.objects.unlink(bow) for c_ in list(bow.users_collection)]; PROPS.objects.link(bow); bow.data.materials.append(brass)
bow.parent = kp_; bow.matrix_parent_inverse = Matrix.Identity(4); bow.location = (0.082, 0, 0); bow.rotation_euler = (math.pi / 2, 0, 0)
kp_.rotation_mode = 'XYZ'
for f, ang in ((a, 0), (f_sec - 9, 0), (f_sec + 3, 90), (b, 90)):
    kp_.rotation_euler = (math.radians(ang), 0, 0); kp_.keyframe_insert('rotation_euler', frame=f)
CONTACTS += [{'shot': 'S23', 'char': 'S23_baker', 'hand': 'h31', 'prop': 'S23_private_door', 'grab': f_push0, 'release': f_push1 + 1, 'kind': 'push',
              'hw': [{'f0': f_push0, 'f1': f_push1 + 1, 'prop': 'S23_private_door', 'off': [0.075, 0.34, 0.10]}]},
             {'shot': 'S23', 'char': 'S23_baker', 'hand': 'h31', 'prop': 'S23_key_bow', 'grab': f_sec - 14, 'release': f_sec + 10, 'kind': 'hold',
              'hw': [{'f0': f_sec - 14, 'f1': f_sec + 10, 'prop': 'S23_key_pv', 'off': [0.10, 0.0, 0.012]}]}]
hand_drift(bk, 'h3-1', a, b, 2324, 0.025)
key_hide(pl, [(a, b)]); key_hide(tx, [(a, b)])

# =============== S24: tins (callback), tray out of the oven, customer grins ===============
a, b = SH['S24']
f_hand, f_burnt = wf('hand', a), wf('burnt', a)
# filled tins move to the back edge of the table so baker1 (behind the table, facing camera) reaches them
tins = [o for o in stop.all_objects if o.name.split('.')[0] in ('S2_tin_cup', 'S2_tin_dough', 'S2_tin_dough_top')]
filled = [o for o in tins if o.location.x < -1.2 and 2.2 < o.location.y < 2.4]
for o in filled: o.location += Vector((0.48, 0.33, 0))
for n, d in (('S2_bowl.004', (0.28, -0.10, 0)), ('S2_bowl_fill', (0.28, -0.10, 0)), ('S2_whisk_handle', (0.26, -0.18, 0))):   # clear of baker1 and the tins
    o = bpy.data.objects.get(n); assert o and o.name in stop.all_objects, n; o.location += Vector(d)
tops = sorted([o for o in filled if o.name.startswith('S2_tin_dough_top')], key=lambda o: (o.location.y, o.location.x))
b1 = add_char('S24_baker1', kmap['S24']['baker_1'], 'S24', V(sroot, -0.70, 2.95, 0), ['content', 'determined', 'proud', 'blink', 'smile'])
b2 = add_char('S24_baker2', kmap['S24']['baker_2'], 'S24', V(sroot, -1.34, 3.40, 0), ['determined', 'proud', 'blink', 'smile', 'content'])
cust = add_char('S24_customer', kmap['S24']['customer_1'], 'S24', V(sroot, -0.16, 3.6, 0), ['neutral', 'content', 'grin', 'blink', 'happy'])
for ch in (b1, b2, cust):
    r = ch['root']; r.location.z = ground(r.location.x, r.location.y); show_char(ch, (a, b))
for ch, ks in ((b1, [[a, 0], [b, 0]]), (b2, [[a, -45], [b, -45]]), (cust, [[a, -20], [b, -20]])):
    TURN[ch['inst']] = turnkeys(ks); set_yaw(ch, ks)
face_seq(b1, [(a, 'determined'), (f_hand + 4, 'proud'), (f_hand + 16, 'blink'), (f_hand + 19, 'content')], b)
face_seq(b2, [(a, 'content'), (f_burnt - 8, 'determined'), (f_burnt + 14, 'proud')], b)
face_seq(cust, [(a, 'neutral'), (a + 18, 'blink'), (a + 21, 'content'), (f_burnt + 4, 'grin')], b)
for i, ch in enumerate((b1, b2, cust)): idle(ch, a, b, 2400 + i, 0.012)
# presses: alternate hands every 4 f from 'made' to 'hand', thumbs into the tins (dough squashes)
p0 = wf('made', a) - 1
PR = {'h3-1': [], 'h31': []}
for k in range(6):
    t = tops[k % len(tops)]; f = p0 + 4 * k; hd = 'h3-1' if k % 2 == 0 else 'h31'
    w = t.matrix_world.translation if False else V(sroot, *t.location)
    PR[hd] += [[f - 2, list(w + Vector((0, -0.02, 0.10)))], [f, list(w + Vector((0, -0.02, 0.035)))], [f + 1, list(w + Vector((0, -0.02, 0.035)))]]
    s0 = t.scale.copy()
    for ff, sz in ((f - 1, 1.0), (f + 1, 0.55), (f + 4, 0.7)):
        t.scale = (s0.x * (1.05 if sz < 1 else 1), s0.y * (1.05 if sz < 1 else 1), s0.z * sz); t.keyframe_insert('scale', frame=ff)
    CONTACTS.append({'shot': 'S24', 'char': 'S24_baker1', 'hand': hd, 'prop': t.name, 'grab': f, 'release': f + 1, 'kind': 'pat'})
for hd, pts in PR.items():
    CONTACTS.append({'shot': 'S24', 'char': 'S24_baker1', 'hand': hd, 'prop': 'tins', 'grab': pts[0][0], 'release': pts[-1][0], 'kind': 'press',
                     'hw': [{'f0': pts[0][0], 'f1': pts[-1][0], 'pts': pts}]})
# oven glow blew out the tray (stills): dim the fire key; black spots modelled so 'burnt on top' reads
for o in stop.all_objects:
    if o.type == 'LIGHT' and o.name.startswith('S2_oven_fire'): o.data.energy *= 0.12
    if o.name.startswith('S2_oven_shimmer'): o.hide_render = o.hide_viewport = True   # smears the wall into dark streaks
# tray of burnt-top tarts: slides out of the oven mouth on 'burnt', lifts to baker2
tray = next(o for o in stop.all_objects if o.name.split('.')[0] == 'S2_oven_tray'); tray.name = 'S24_tray'
bpy.context.view_layer.update(); gs = random.Random(24)
for tt in [o for o in tray.children_recursive if '_tart_top' in o.name]:
    p = tray.matrix_world.inverted() @ tt.matrix_world.translation
    for k in range(4):
        ang = k * 1.7 + gs.random(); rr = 0.006 + 0.004 * k
        cyl('S24_spot', (p.x + rr * math.cos(ang), p.y + rr * math.sin(ang), p.z + 0.0025), gs.uniform(0.005, 0.009), 0.0025, mat('j7_spot', (0.03, 0.015, 0.008), 0.8), PROPS, v=10, parent=tray)
t0 = tray.location.copy()
kloc(tray, a, t0); kloc(tray, f_burnt - 4, t0); kloc(tray, f_burnt + 8, Vector((-1.52, 3.02, 0.95))); kloc(tray, f_burnt + 16, Vector((-1.54, 2.97, 1.0))); kloc(tray, b, Vector((-1.54, 2.97, 1.0)))
for hd, dx in (('h31', 0.13), ('h3-1', -0.13)):
    CONTACTS.append({'shot': 'S24', 'char': 'S24_baker2', 'hand': hd, 'prop': 'S24_tray', 'grab': f_burnt - 2, 'release': b - 1, 'kind': 'hold',
                     'hw': [{'f0': f_burnt - 2, 'f1': b - 1, 'prop': 'S24_tray', 'off': [dx, 0.17, 0.02]}]})
for ch, hds in ((b1, ()), (b2, ()), (cust, ('h31', 'h3-1'))):
    for hd in hds: hand_drift(ch, hd, a, b, 2500 + len(hd))
hand_drift(b2, 'h31', a, f_burnt - 12, 2601); hand_drift(b2, 'h3-1', a, f_burnt - 12, 2602)
hand_drift(b1, 'h31', f_hand + 8, b, 2603); hand_drift(b1, 'h3-1', f_hand + 8, b, 2604)

# ---------------- out ----------------
sc['shots'] = json.dumps({k: list(v) for k, v in SH.items()})   # one camera per shot
subjects = {'crowd': 'S22_crowd_4', 'tram': 'S22_tram', 'baker': 'S23_baker', 'private_door': 'S23_private_door', 'tray': 'S24_tray'}
sc['j7_subjects'] = json.dumps(subjects); sc['j7_log'] = json.dumps(LOG)
J.finish(sc, OUT, CONTACTS, TURN)
json.dump({'subjects': subjects, 'log': LOG, 'words': {'secret': f_sec, 'hand': f_hand, 'burnt': f_burnt}}, open(os.path.splitext(OUT)[0] + '.meta.json', 'w'), indent=1)
print('J7_BUILD_OK', OUT)
