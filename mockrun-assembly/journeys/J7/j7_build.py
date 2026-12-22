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
WARM = float(os.environ.get('WARM24', '.85'))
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
f_say = wf('secret', a); f_sec = f_say - 6   # version 2: the key has turned when the word comes, and on 'secret' he looks at us, finger to his lips
# VERSION 2 (owner 02:31Z Dec 22): he pushes the open door shut from inside the room with his whole body: two pushing steps, a hip bump,
# two steps to the lock, a look over his shoulder, the same key turn, then a finger to his lips. Root path follows the leaf.
T_OPEN = 55.0; HINGE = (-1.31, 0.46)
f_go, f_shut0, f_slam = a + 9, a + 27, a + 32            # push starts, leaf almost shut (6 deg left), hip bump shuts it
f_w0, f_w1 = a + 35, a + 51                                # steps to the lock
def leaf(th, r, n): t = math.radians(th); return HINGE[0] + r * math.sin(t) + n * math.cos(t), HINGE[1] + r * math.cos(t) - n * math.sin(t)
bk = add_char('S23_baker', kmap['S23']['baker_1'], 'S23', V(vroot, *leaf(T_OPEN, .50, .46), 0), ['surprise', 'determined', 'side_eye', 'smug', 'blink', 'content', 'neutral', 'worried', 'proud'], walker=True)
gz = ground(bk['root'].location.x, bk['root'].location.y)
show_char(bk, (a, b), legs_ranges=[(a, f_go), (f_shut0, f_w0), (f_w1, b)])
W_ = [(f_go, f_shut0), (f_w0, f_w1)]
for i_, w_ in enumerate(bk['W']): key_hide(w_, [(f, min(f + 4, e)) for s_, e in W_ for f in range(s_ + 4 * i_, e, 8)])
def th_at(f):
    if f <= f_go + 1: return T_OPEN
    if f <= f_shut0: u = (f - f_go - 1) / (f_shut0 - f_go - 1); return T_OPEN + (7 - T_OPEN) * u ** 1.15
    if f < f_slam - 2: return 7.0
    return 7.0 * max(0, (f_slam - f) / 2)
def rloc(f, xy, ip='LINEAR'): p = V(vroot, xy[0], xy[1], 0); p.z = gz; kloc(bk['root'], f, p, ip)
rloc(a, leaf(T_OPEN, .50, .46)); 
for f in range(f_go, f_shut0 + 1): rloc(f, leaf(th_at(f), .50 - .05 * (f - f_go) / (f_shut0 - f_go), .455))
e_ = leaf(7, .45, .45); rloc(f_w0, (e_[0], e_[1])); rloc(f_w1, (-1.13, 1.61)); rloc(b, (-1.13, 1.61))
k23 = [[a, 15], [a + 4, 15], [a + 7, 38], [a + 10, 60], [f_w1 - 1, 60], [f_w1 + 1, 30], [f_w1 + 3, 0], [f_w1 + 5, -15], [f_w1 + 7, -15], [f_w1 + 9, -38], [f_w1 + 11, -60],
       [f_sec + 8, -60], [f_sec + 11, -38], [f_sec + 14, -15], [b, -15]]; TURN['S23_baker'] = turnkeys(k23); set_yaw(bk, k23)
face_seq(bk, [(a, 'surprise'), (a + 6, 'determined'), (f_slam - 3, 'worried'), (f_slam, 'blink'), (f_slam + 3, 'content'), (f_w1 + 1, 'side_eye'), (f_w1 + 9, 'determined'), (f_w1 + 13, 'blink'), (f_w1 + 16, 'determined'), (f_sec + 4, 'smug')], b)
# whole body: lean = [frame, x, z, tilt deg]; + tilt = head to screen right
ln = bk['objs']['S23_baker_lean']; l0 = ln.location.copy(); ln.rotation_mode = 'XYZ'; r0_ = ln.rotation_euler.y
LEAN = [(a, 0, .012, -3), (a + 3, -.01, .02, -5), (a + 8, -.03, -.02, -7), (a + 12, .0, -.02, 0), (a + 17, .01, -.005, 2), (a + 22, .02, -.02, 3), (f_shut0, .03, -.02, 5), (f_slam - 3, -.06, -.04, -11), (f_slam, .085, -.015, 12), (f_slam + 3, .0, .01, -4),
        (f_w0 + 2, .02, 0, 5), (f_w1 - 1, .02, 0, 4), (f_w1 + 3, .0, .01, -5), (f_w1 + 8, .01, 0, 3), (f_sec - 12, -.0, -.02, -1.5), (f_sec - 9, .01, -.005, 0), (f_sec + 3, -.01, -.05, -4), (f_sec + 7, 0, -.02, -1), (f_sec + 12, .01, .02, 4), (f_sec + 15, 0, .0, -2), (b - 1, 0, .006, 2)]
for f, x_, z_, t_ in LEAN:
    ln.location = l0 + Vector((x_, 0, z_)); ln.keyframe_insert('location', frame=f); ln.rotation_euler.y = r0_ + math.radians(t_); ln.keyframe_insert('rotation_euler', frame=f)
# camera: follows him to the right during the walk, then the same close view of the lock as before (the owner likes the key turn)
def camkey(f, lx, ly, z, q, lens):
    p = V(vroot, lx, ly, z); c23.location = p; c23.rotation_euler = q
    c23.keyframe_insert('location', frame=f); c23.keyframe_insert('rotation_euler', frame=f); c23.data.lens = lens; c23.data.keyframe_insert('lens', frame=f)
def yq(deg, tilt=0): from mathutils import Euler; return Euler((math.radians(90 + tilt), 0, math.radians(deg)))
C0 = float(os.environ.get('CAMYAW', '17')); q1 = yq(16.6, -1.0)
camkey(a, 1.14, 1.32, 1.06, yq(C0), 24); camkey(a + 24, 1.10, 1.36, 1.06, yq(C0 - 1), 24.6); camkey(f_w0 + 4, 1.08, 1.62, 1.066, yq(13), 26); camkey(f_w1 + 2, 1.0478, 1.9875, 1.0664, yq(14.5, -1.0), 37)
camkey(f_sec - 12, 1.04, 1.98, 1.066, yq(13.6, -1.5), 45); camkey(f_sec + 5, 1.04, 1.98, 1.066, yq(13.6, -1.5), 47); camkey(f_sec + 15, 1.02, 1.95, 1.08, yq(9.0, 0.5), 41); camkey(b - 1, 1.0, 1.94, 1.08, yq(9.0, 0.5), 43)
# the lantern table stood between camera and baker (stills): slide it to the side wall; tame the door leak light; wall behind the open door
LEAK0 = next(o for o in vtop.all_objects if o.name.startswith('S2_vault_door_leak')).data.energy
for o in vtop.all_objects:
    if o.parent == vroot and o.name.startswith(('S2_vault_table', 'S2_ironbox', 'S2_recipe_paper', 'S2_vault_lantern', 'S2_vault_halo')): o.location.y += 0.52
    if o.type == 'LIGHT' and o.name.startswith('S2_vault_door_leak'):   # daylight behind the open door dies as it shuts
        for f, v in ((a, .35), (f_go + 2, .3), (f_go + 11, 0.0)): o.data.energy = LEAK0 * v; o.data.keyframe_insert('energy', frame=f)
    if o.type == 'LIGHT' and o.name.startswith('S2_vault_cold_fill'): o.data.energy *= float(os.environ.get('COLD23', '2.6'))
box('S23_passage_wall', (-1.95, 0.9, 1.1), (0.05, 2.4, 2.6), mat('j7_passage', (0.20, 0.13, 0.08), 0.9), PROPS, 0, vroot)
for o in vtop.all_objects:
    if 'frontwall' in o.name: o.visible_camera = True   # after the crash the camera saw past the open side into the sky
door = inset(vtop, 'S2_vault_door'); pv = inset(vtop, 'S2_vault_door_pv'); kh = inset(vtop, 'S2_vault_keyhole')
door.name = 'S23_private_door'   # K subject private_door (children: straps, rivets, lock plate, keyhole, ring)
pv.rotation_mode = 'XYZ'
for f in range(a, f_slam + 9):
    k_ = f - f_slam; sh = (.5 * math.exp(-k_ / 3) * math.cos(k_ * 1.9) if k_ > 0 else 0)   # the leaf rattles in its frame, never through it
    pv.rotation_euler = (0, 0, -math.radians(max(0, th_at(f) + sh))); pv.keyframe_insert('rotation_euler', frame=f)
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
cyl('S23_key_shaft', (0.012, 0, 0), 0.006, 0.096, brass, PROPS, (0, math.pi / 2, 0), 10, kp_)
box('S23_key_bit', (0.012, 0, -0.034), (0.026, 0.006, 0.018), brass, PROPS, 0, bpy.data.objects['S23_key_shaft'])   # the bit that fits the tall keyhole
bpy.ops.mesh.primitive_torus_add(major_radius=0.030, minor_radius=0.0075, location=(0, 0, 0)); bow = bpy.context.active_object
bow.name = 'S23_key_bow'; [c_.objects.unlink(bow) for c_ in list(bow.users_collection)]; PROPS.objects.link(bow); bow.data.materials.append(brass)
bow.parent = kp_; bow.matrix_parent_inverse = Matrix.Identity(4); bow.location = (0.088, 0, 0); bow.rotation_euler = (math.pi / 2, 0, 0)
kp_.rotation_mode = 'XYZ'
for f, ang in ((a, 0), (f_sec - 9, 0), (f_sec + 3, 90), (b, 90)):
    kp_.rotation_euler = (math.radians(ang), 0, 0); kp_.keyframe_insert('rotation_euler', frame=f)
CONTACTS += [{'shot': 'S23', 'char': 'S23_baker', 'hand': 'h3-1', 'prop': 'S23_private_door', 'grab': a + 8, 'release': f_slam + 1, 'kind': 'push',
              'hw': [{'f0': a + 8, 'f1': f_slam + 1, 'prop': 'S23_private_door', 'off': [0.085, 0.30, -0.20]}]},
             # near arm in front of him while he walks to the lock (owner: it slipped behind his body): forward on the first step, back on the second
             {'shot': 'S23', 'char': 'S23_baker', 'hand': 'h3-1', 'prop': 'S23_baker_lean', 'grab': f_slam + 4, 'release': f_w1 - 1, 'kind': 'hold', 'present': True,
              'hw': [{'f0': f_slam + 4, 'f1': f_w0 + 5, 'prop': 'S23_baker_lean', 'off': [0.13, -0.10, 0.0]}, {'f0': f_w0 + 10, 'f1': f_w1 - 1, 'prop': 'S23_baker_lean', 'off': [-0.12, -0.10, -0.03]}]},
             {'shot': 'S23', 'char': 'S23_baker', 'hand': 'h31', 'prop': 'S23_private_door', 'grab': a + 9, 'release': f_shut0, 'kind': 'push',
              'hw': [{'f0': a + 9, 'f1': f_shut0, 'prop': 'S23_private_door', 'off': [0.085, 0.36, -0.08]}]},
             {'shot': 'S23', 'char': 'S23_baker', 'hand': 'h31', 'prop': 'S23_key_bow', 'grab': f_sec - 11, 'release': f_sec + 6, 'kind': 'hold',
              'hw': [{'f0': f_sec - 11, 'f1': f_sec + 6, 'prop': 'S23_key_pv', 'off': [0.10, 0.0, 0.012]}]},
             {'shot': 'S23', 'char': 'S23_baker', 'hand': 'h31', 'prop': 'S23_baker_hp', 'grab': f_sec + 14, 'release': b - 1, 'kind': 'hold', 'present': True,
              'hw': [{'f0': f_sec + 14, 'f1': b - 1, 'prop': 'S23_baker_hp', 'off': [0.0, -0.09, 0.075]}]},
             {'shot': 'S23', 'char': 'S23_baker', 'hand': 'h3-1', 'prop': 'S23_baker_lean', 'grab': f_sec + 19, 'release': b - 1, 'kind': 'hold',
              'hw': [{'f0': f_sec + 19, 'f1': b - 1, 'prop': 'S23_baker_lean', 'off': [-0.17, -0.03, -0.03]}]}]
key_hide(pl, [(a, b)]); key_hide(tx, [(a, b)])

# =============== S24: tins (callback), tray out of the oven, customer grins ===============
a, b = SH['S24']
f_hand, f_burnt = wf('hand', a), wf('burnt', a)
# VERSION 2 (scene plan S24): three bakers, three jobs, each with the whole body: A presses the dough into the tins, C whisks the custard and
# holds the bowl, B wipes his brow at the oven, then takes the tray with both hands, leans back, steps back with it and shows it to us.
def S(x, y, z=0.0): return V(sroot, x, y, z)
def by(n): return [o for o in stop.all_objects if o.name.split('.')[0] == n]
def one(n): o = bpy.data.objects.get(n); assert o and o.name in stop.all_objects, n; return o
tins = [o for o in stop.all_objects if o.name.split('.')[0] in ('S2_tin_cup', 'S2_tin_dough', 'S2_tin_dough_top')]
filled = [o for o in tins if o.location.x < -1.2 and 2.2 < o.location.y < 2.4]
for o in filled: o.location += Vector((0.62, 0.33, 0))
tops = sorted([o for o in filled if o.name.startswith('S2_tin_dough_top')], key=lambda o: (o.location.y, o.location.x))
bowl, bfill, bfill0 = one('S2_bowl.004'), one('S2_bowl_fill'), None
BC = Vector((-0.20, 2.55, 0)); dv = BC - Vector((bowl.location.x, bowl.location.y, 0))
for o in (bowl, bfill): o.location += dv
for o in by('S2_egg') + by('S2_bowl'):
    if o is not bowl and -0.7 < o.location.x < -0.2 and 2.4 < o.location.y < 2.75: o.location += Vector((-0.12, -0.42, 0))
wh = [o for o in stop.all_objects if o.name.startswith('S2_whisk')]
A_, B_, C_ = S(-0.78, 2.95), S(-1.42, 3.06), S(-0.20, 2.97)
b1 = add_char('S24_baker1', kmap['S24']['baker_1'], 'S24', A_, ['content', 'determined', 'proud', 'blink', 'smile', 'tongue', 'side_eye', 'smug'])
b2 = add_char('S24_baker2', kmap['S24']['baker_2'], 'S24', B_, ['determined', 'proud', 'blink', 'smile', 'content', 'grin_closed_teeth', 'sigh', 'dot_sweat', 'grin', 'smug'])
cust = add_char('S24_baker3', 'baker3', 'S24', C_, ['happy', 'content', 'grin', 'blink', 'smile', 'surprise', 'open_smile'])
for ch in (b1, b2, cust):
    r = ch['root']; r.location.z = ground(r.location.x, r.location.y) + {'S24_baker1': .10, 'S24_baker2': .08, 'S24_baker3': .12}[ch['inst']]; show_char(ch, (a, b), legs_ranges=[])   # the table hides the legs; two loose feet under it looked like a fault
f_grab = f_burnt - 7; f_out = f_burnt + 3; f_show = f_burnt + 10       # hands on the tray, tray out, turned to us
for ch, ks in ((b1, [[a, 15], [b, 15]]),
               (b2, [[a, -30], [f_grab - 13, -30], [f_grab - 11, -45], [f_grab - 8, -75], [f_out + 1, -75], [f_out + 3, -45], [f_out + 6, -15], [b, -15]]),
               (cust, [[a, -15], [f_burnt - 2, -15], [f_burnt + 1, -45], [b, -45]])):
    TURN[ch['inst']] = turnkeys(ks); set_yaw(ch, ks)
face_seq(b1, [(a, 'determined'), (a + 12, 'tongue'), (f_hand + 10, 'smug'), (f_out - 6, 'blink'), (f_out - 3, 'side_eye'), (f_show + 8, 'smile')], b)
face_seq(b2, [(a, 'sigh'), (a + 16, 'blink'), (a + 19, 'dot_sweat'), (f_grab - 8, 'determined'), (f_grab + 3, 'grin_closed_teeth'), (f_show - 1, 'grin'), (f_show + 14, 'blink'), (f_show + 17, 'smug')], b)
face_seq(cust, [(a, 'open_smile'), (a + 14, 'blink'), (a + 17, 'content'), (f_burnt, 'surprise'), (f_burnt + 9, 'happy')], b)
def body(ch, keys, sway=None):
    """keys = [frame, x, z, tilt]; + tilt = head to screen right"""
    ln = ch['objs'][ch['inst'] + '_lean']; l0 = ln.location.copy(); ln.rotation_mode = 'XYZ'; r0_ = ln.rotation_euler.y
    for f, x_, z_, t_ in keys:
        ln.location = l0 + Vector((x_, 0, z_)); ln.keyframe_insert('location', frame=int(f)); ln.rotation_euler.y = r0_ + math.radians(t_); ln.keyframe_insert('rotation_euler', frame=int(f))
# A: presses with both hands in turn, the body drops into every press
p0 = wf('made', a) - 1; PR = {'h3-1': [], 'h31': []}; BA = [(a, 0, .015, 0)]; tl_ = min(tops, key=lambda q: (q.location.x, q.location.y))   # one clear job (Q): left hand keeps the tins still, right hand presses
for k in range(9):
    f = a + 4 + 7 * k
    if f > b - 4: break
    if f_out - 4 < f < f_show + 8: continue            # he stops and looks when the tray comes out
    sd = 1; hd = 'h31'; t = sorted([q for q in tops if q.location.x > -0.80], key=lambda q: (q.location.y, q.location.x)); t = t[k % len(t)]
    w = S(*t.location)
    PR[hd] += [[f - 3, list(w + Vector((-0.04, 0.0, 0.10)))], [f, list(w + Vector((-0.04, 0.0, 0.035)))], [f + 2, list(w + Vector((-0.04, 0.0, 0.035)))]]
    BA += [(f - 3, sd * .012, .02, -sd * 2.0), (f + 1, sd * .03, -.045, sd * 5.0)]
    if k < 8:
        s0 = t.scale.copy()
        for ff, sz in ((f - 1, 1.0), (f + 1, .55), (f + 4, .7)):
            t.scale = (s0.x * (1.05 if sz < 1 else 1), s0.y * (1.05 if sz < 1 else 1), s0.z * sz); t.keyframe_insert('scale', frame=ff)
        t.scale = s0
body(b1, BA + [(b, 0, 0, 0)])
PR['h3-1'] = [[a, list(S(tl_.location.x - .05, tl_.location.y, tl_.location.z + .02))], [b - 1, list(S(tl_.location.x - .05, tl_.location.y, tl_.location.z + .02))]]
for hd, pts in PR.items():
    CONTACTS.append({'shot': 'S24', 'char': 'S24_baker1', 'hand': hd, 'prop': 'tins', 'grab': pts[0][0], 'release': pts[-1][0], 'kind': 'press', 'far': True,
                     'hw': [{'f0': pts[0][0], 'f1': pts[-1][0], 'pts': pts}]})
# C: whisk in small circles, the other hand on the rim, hips go round with it
bz = 1.0; wv = bpy.data.objects.new('S24_whisk', None); PROPS.objects.link(wv); wv.parent = sroot; wv.matrix_parent_inverse = Matrix.Identity(4)
hc = next(o for o in wh if o.name.startswith('S2_whisk_handle'))
bpy.context.view_layer.update(); wm_ = {o: sroot.matrix_world.inverted() @ o.matrix_world for o in wh}
tip = Vector((-0.34, 2.09, 1.09)); base = Vector((-0.39, 2.07, 0.93))         # the drawn whisk lies there: head up at the wires, handle low
for o in wh: o.hide_render = o.hide_viewport = True
stl, wd = mat('j7_whisk', (0.62, 0.62, 0.60), 0.35, 0, 0.8), mat('j7_whisk_wood', (0.45, 0.26, 0.12), 0.6)
cyl('S24_whisk_handle', (0, 0, 0.18), 0.013, 0.12, wd, PROPS, parent=wv)
for k in range(5):
    cu_ = bpy.data.curves.new('S24_whisk_wire', 'CURVE'); cu_.dimensions = '3D'; cu_.bevel_depth = 0.0028; sp_ = cu_.splines.new('POLY'); sp_.points.add(12)
    for q in range(13):
        u = math.pi * q / 12; rr = .034 * math.sin(u) ** .8 if 0 < q < 12 else 0; z_ = .12 * (1 - q / 6) if q <= 6 else .12 * (q - 6) / 6
        an = k * math.pi / 5 + (0 if q <= 6 else math.pi); sp_.points[q].co = (rr * math.cos(an), rr * math.sin(an), z_, 1)
    wo = bpy.data.objects.new('S24_whisk_wire', cu_); PROPS.objects.link(wo); wo.data.materials.append(stl); wo.parent = wv; wo.matrix_parent_inverse = Matrix.Identity(4); key_hide(wo, [(a, b)])
BC_ = []
f_stop = f_burnt + 2
for f in range(a, b + 1):
    ph = (min(f, f_stop) - a) * 2 * math.pi / 11; q = 0 if f <= f_stop else min(1, (f - f_stop) / 8)
    wv.location = (BC.x + .055 * math.cos(ph), BC.y + .045 * math.sin(ph), .955 + .012 * math.sin(2 * ph) + .06 * q); wv.rotation_euler = (-.10 + .12 * math.sin(ph), .14 * math.cos(ph) + .62, 0)   # leans to the side: whisk and fist stay off his face
    wv.keyframe_insert('location', frame=f); wv.keyframe_insert('rotation_euler', frame=f)
    if (f - a) % 3 == 0: BC_.append((f, .022 * math.cos(ph - .5) + .02 * q, -.012 + .012 * math.sin(ph - .5) + .02 * q, 3.5 * math.cos(ph - .5) - 6 * q))
body(cust, BC_)
CONTACTS += [{'shot': 'S24', 'char': 'S24_baker3', 'hand': 'h31', 'prop': 'S24_whisk_handle', 'grab': a, 'release': b - 1, 'kind': 'hold', 'hw': [{'f0': a, 'f1': b - 1, 'prop': 'S24_whisk', 'off': [0, 0.012, .20]}]},
             {'shot': 'S24', 'char': 'S24_baker3', 'hand': 'h3-1', 'prop': bowl.name, 'grab': a, 'release': b - 1, 'kind': 'hold', 'far': True, 'hw': [{'f0': a, 'f1': b - 1, 'pts': [[a, list(S(BC.x - .15, BC.y + .05, 1.02))]]}]}]
# oven glow blew out the tray (stills): dim the fire key; black spots modelled so 'burnt on top' reads
for o in list(stop.all_objects):
    if o.type == 'LIGHT':
        if o.name.startswith('S2_oven_fire'): o.data.energy *= 0.12
        else: o.data.color = tuple(c * (1 - WARM) + WARM for c in o.data.color)
    if o.name.startswith('S2_oven_shimmer'): o.hide_render = o.hide_viewport = True   # smears the wall into dark streaks
# tray of burnt-top tarts
tray = by('S2_oven_tray')[0]; tray.name = 'S24_tray'
bpy.context.view_layer.update(); gs = random.Random(24)
for tt in [o for o in tray.children_recursive if '_tart_top' in o.name]:
    p = tray.matrix_world.inverted() @ tt.matrix_world.translation
    for k in range(4):
        ang = k * 1.7 + gs.random(); rr = 0.006 + 0.004 * k
        cyl('S24_spot', (p.x + rr * math.cos(ang), p.y + rr * math.sin(ang), p.z + 0.0025), gs.uniform(0.005, 0.009), 0.0025, mat('j7_spot', (0.03, 0.015, 0.008), 0.8), PROPS, v=10, parent=tray)
t0 = Vector((-1.99, 3.0, tray.location.z)); tray.rotation_mode = 'XYZ'; e0 = tray.rotation_euler.copy()
for f, p, tl in ((a, t0, 0), (f_grab + 2, t0, 0), (f_grab + 4, t0 + Vector((-.02, 0, 0)), 0), (f_out, Vector((-1.62, 3.0, .97)), 0), (f_out + 3, Vector((-1.54, 2.82, .955)), 5), (f_show, Vector((-1.45, 2.66, .925)), 20), (b, Vector((-1.45, 2.65, .935)), 22)):
    kloc(tray, f, p); tray.rotation_euler = (e0.x + math.radians(tl), e0.y, e0.z); tray.keyframe_insert('rotation_euler', frame=f)
# folded cloths round the tray's hot edge, one under each fist
for nm, of1, of2 in (('L', (.21, .10), (-.20, .13)), ('R', (.21, -.10), (.20, .13))):
    cl_ = box('S24_cloth_' + nm, (0, 0, 0), (.055, .075, .022), mat('j7_cloth', (0.86, 0.84, 0.78), 0.9), PROPS, 0.009, tray); key_hide(cl_, [(f_grab - 1, b)])
    st_ = box('S24_clothband_' + nm, (0, 0, 0), (.0565, .012, .0235), mat('j7_cloth_red', (0.62, 0.08, 0.06), 0.9), PROPS, 0.006, cl_); key_hide(st_, [(f_grab - 1, b)])
    for f, q_ in ((f_grab, of1), (f_out + 2, of1)) + (((f_out + 4, (.02, .06, -.112)),) if nm == 'L' else ()) + ((f_show - 1, of2),): cl_.location = (q_[0], q_[1], q_[2] if len(q_) > 2 else .012); cl_.keyframe_insert('location', frame=f)
# B: brow wipe, turn, grab, lean back and step, show
for f, x_, y_ in ((a, -1.42, 3.06), (f_grab - 12, -1.42, 3.06), (f_grab - 5, -1.40, 3.03), (f_grab + 4, -1.41, 3.03), (f_out, -1.36, 3.02), (f_show, -1.44, 2.98), (b, -1.44, 2.98)):
    p = S(x_, y_); p.z = b2['root'].location.z; kloc(b2['root'], f, p)
body(b2, [(a, .0, -.01, 4), (a + 8, .015, .015, 7), (a + 13, -.01, .0, 3), (a + 18, .015, .012, 7), (a + 24, 0, -.01, 0), (f_grab - 9, .02, .01, 5), (f_grab, -.02, -.02, -5), (f_grab + 4, -.025, -.03, -7), (f_out - 2, .02, -.02, 8),
          (f_out + 3, .02, .01, 5), (f_show, 0, .03, -3), (f_show + 5, 0, 0, 2), (f_show + 14, .01, .012, -2), (b, 0, 0, 1)])
for hd, off, off2 in (('h3-1', [0.21, 0.10, 0.02], [-0.20, 0.13, 0.02]), ('h31', [0.21, -0.10, 0.02], [0.20, 0.13, 0.02])):
    CONTACTS.append({'shot': 'S24', 'char': 'S24_baker2', 'hand': hd, 'prop': 'S24_tray', 'grab': f_grab, 'release': b - 1, 'kind': 'hold', 'far': True, 'present': True,
                     'hw': [{'f0': f_grab, 'f1': f_out + 2, 'prop': 'S24_tray', 'off': off}] + ([{'f0': f_out + 4, 'f1': f_out + 4, 'prop': 'S24_tray', 'off': [.02, .06, -.10]}] if hd == 'h3-1' else []) + [{'f0': f_show - 1, 'f1': b - 1, 'prop': 'S24_tray', 'off': off2}]})
CONTACTS.append({'shot': 'S24', 'char': 'S24_baker2', 'hand': 'h31', 'prop': 'S24_baker2_hp', 'grab': a + 2, 'release': a + 21, 'kind': 'hold', 'present': True,
                 'hw': [{'f0': a + 2, 'f1': a + 21, 'prop': 'S24_baker2_hp', 'off': [.13, -.09, .30]}]})
# the monk's spoon behind glass on the wall
sys.path.insert(0, os.environ['RICKPROPS']); import rick_props as RP_
before = set(bpy.data.objects); RP_.spoon_case(Matrix.Identity(4)); bpy.context.view_layer.update()
case = bpy.data.objects.new('S24_spooncase', None); PROPS.objects.link(case); case.parent = sroot; case.matrix_parent_inverse = Matrix.Identity(4)
for o in set(bpy.data.objects) - before - {case}:
    if o.parent is None: o.parent = case; o.matrix_parent_inverse = Matrix.Identity(4)
    if o.type in ('MESH', 'CURVE', 'FONT'): key_hide(o, [(a, b)])
CX = [float(x) for x in os.environ.get('CASE', '-1.12,5.98,2.12,1.5').split(',')]; case.location = CX[:3]; case.scale = (CX[3],) * 3
# camera: over the table on all three, then in to the tray when the word 'burnt' comes
def c24key(f, tx, ty, tz, lens):
    d_ = S(tx, ty, tz) - c24.matrix_world.translation; e_ = d_.to_track_quat('-Z', 'Y').to_euler(); c24.rotation_mode = 'XYZ'; c24.rotation_euler = e_; c24.keyframe_insert('rotation_euler', frame=f); c24.data.lens = lens; c24.data.keyframe_insert('lens', frame=f)
c24.data.animation_data_clear(); bpy.context.view_layer.update()
c24key(a, -.70, 2.8, 1.18, 28.5); c24key(f_grab - 10, -.72, 2.8, 1.18, 28.5); c24key(f_grab - 2, -1.12, 2.82, 1.20, 35); c24key(f_out + 4, -1.42, 2.85, 1.18, 40); c24key(b - 1, -1.42, 2.85, 1.18, 43)

# ---------------- out ----------------
sc['shots'] = json.dumps({k: list(v) for k, v in SH.items()})   # one camera per shot
subjects = {'crowd': 'S22_crowd_4', 'tram': 'S22_tram', 'baker': 'S23_baker', 'private_door': 'S23_private_door', 'tray': 'S24_tray'}
sc['j7_subjects'] = json.dumps(subjects); sc['j7_log'] = json.dumps(LOG)
J.finish(sc, OUT, CONTACTS, TURN)
globals().setdefault('f_sec', 0), globals().setdefault('f_hand', 0), globals().setdefault('f_burnt', 0)
json.dump({'subjects': subjects, 'log': LOG, 'words': {'secret': f_sec, 'hand': f_hand, 'burnt': f_burnt}}, open(os.path.splitext(OUT)[0] + '.meta.json', 'w'), indent=1)
print('J7_BUILD_OK', OUT)
