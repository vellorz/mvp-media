# build_J5.py (interiors swarm): J5 = S19 (f1357-1399, SHOP) + S20 (f1399-1509, VAULT appended +100 m in Y), one journey camera cam_S19
# (K plan: whip join into S20).   python build_J5.py SHOP.blend VAULT.blend RIG.blend KIT WORDS OUT.blend
# S19 'Big ones. Hot ones.': baker 1 rolls new oven 1 in to its floor mark, its door snaps open on 'big'; oven 2 stands on its mark and
#      baker 2 snaps its door open on 'hot'; the shop man stands between them, chest out (narract puff 'built'..'ovens').
# S20: shop man drops the recipe into the iron box, shuts the lid, turns a key in its padlock (K follow 'key'); the vault door swings
#      out, baker 1 and baker 2 walk in one by one (K follow 'baker1'); baker 3 shows in the doorway and the shop man stops him, hand up.
import sys, os, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, jlib
from jlib import key_hide, kloc, face_seq, show_char, add_char, wf, hold, M
from mathutils import Vector, Matrix
A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SHOP, VAULT, RIG, KIT, WORDS, OUT = [os.path.abspath(x) for x in A[:6]]
S19, S20 = (1357, 1399), (1399, 1509)
sc = jlib.setup(SHOP, RIG, KIT, WORDS, S19[0], S20[1]); O = bpy.data.objects
VOFF = Vector((0, 100, 0))
shop_objs = set(O)
vtop, vroot = jlib.append_set(VAULT, {'S2_SET_VAULT', 'FX_SRC'}, 'VAULT', VOFF)
vault_objs = set(vtop.all_objects)
cam = jlib.camera('cam_S19', 'S2_CAM_S19')
for k, (a, b) in (('S19', S19), ('S20', S20)):
    m = sc.timeline_markers.new(k, frame=a); m.camera = cam
# walkrig looks for cam_<shot>: S20's bakers need cam_S20 (same lens, follows cam_S19), and the base pose per shot must already face each set
from mathutils import Euler
for f, p, yaw in ((S19[0], (1.42, -0.35, 1.08), 0), (S20[0], (0.38, 98.6, 0.99), 10)):
    cam.location = p; cam.rotation_mode = 'XYZ'; cam.rotation_euler = Euler((math.pi / 2, 0, math.radians(yaw)))
    cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_euler', frame=f)
    cam.data.lens = 19 if f == S19[0] else 31; cam.data.keyframe_insert('lens', frame=f)
cam.data.animation_data.action.fcurves[0].keyframe_points[0].interpolation = 'CONSTANT'
for fc in cam.animation_data.action.fcurves:
    for k in fc.keyframe_points: k.interpolation = 'CONSTANT'
cam20 = O.new('cam_S20', cam.data); sc.collection.objects.link(cam20)
ct = cam20.constraints.new('COPY_TRANSFORMS'); ct.target = cam
# per-shot light visibility; VAULT built at +0.85 exposure vs SHOP +0.25: its lights x1.5 under the shared SHOP exposure
for o in shop_objs:
    if o.type == 'LIGHT' and not o.name.startswith('S2_bigoven'): key_hide(o, [S19])
for o in vault_objs:
    if o.type == 'LIGHT':
        key_hide(o, [S20]); o.data.energy *= 1.5
        if o.data.animation_data and o.data.animation_data.drivers:
            for d in o.data.animation_data.drivers:
                if d.data_path == 'energy': d.driver.expression = '1.5*(' + d.driver.expression + ')'
def V(x, y, z=0.0): return Vector((x, y, z)) + VOFF
PROPS = bpy.data.collections.new('PROPS_J5'); sc.collection.children.link(PROPS)
def box(name, loc, size, mat):
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.name = name; o.scale = size; o.location = loc
    bpy.ops.object.transform_apply(scale=True); o.data.materials.append(mat)
    for c in o.users_collection: c.objects.unlink(o)
    PROPS.objects.link(o); return o
# corridor behind the vault door (the leaf swings out: the doorway must show a lit stone passage, not the world colour)
stone = O['S2_VAULT_leftwall'].data.materials[0]
box('vault_corr_floor', V(-2.3, 1.3, -0.05), (1.6, 2.6, 0.1), O['S2_VAULT_leftwall'].data.materials[0])
box('vault_corr_back', V(-3.0, 1.3, 1.3), (0.2, 2.6, 2.6), stone)
box('vault_corr_side', V(-2.2, -0.1, 1.3), (1.8, 0.2, 2.6), stone)
box('vault_corr_side2', V(-2.2, 2.7, 1.3), (1.8, 0.2, 2.6), stone)
box('vault_corr_ceil', V(-2.2, 1.3, 2.65), (1.8, 2.6, 0.1), stone)
bpy.ops.object.light_add(type='POINT', location=V(-2.3, 1.0, 2.0)); cl = bpy.context.object; cl.name = 'vault_corr_lamp'; cl.data.energy = 25
cl.data.color = (1.0, 0.72, 0.45); cl.data.shadow_soft_size = 0.3
for c in cl.users_collection: c.objects.unlink(cl)
PROPS.objects.link(cl); key_hide(cl, [S20])

# ---------------- S19: ovens ----------------
c19 = bpy.data.collections['S2_S19_new_ovens']; c19.hide_render = False; c19.hide_viewport = False
for o in list(c19.all_objects):
    if o.type == 'LIGHT' and o.name.endswith('_fire_CHR_S19'): o.name = o.name[:-4]   # S2 README: the S19 shot renames them *_fire_CHR
    if o.type in ('MESH', 'LIGHT'): key_hide(o, [S19])
ov1, ov2 = O['S2_bigoven1'], O['S2_bigoven2']
R0, R1 = S19[0], 1372   # baker 1 rolls oven 1 in from the left, side-on to the camera; oven 2 already stands on its mark
ov1.location = (0.70, 2.95, 0); ov2.location = (2.40, 2.95, 0)
e1 = ov1.location.copy(); x_start = 0.12
kloc(ov1, S19[0] - 1, Vector((x_start, e1.y, 0)))
for f in range(R0, R1 + 1):
    u = (f - R0) / float(R1 - R0); u = u * (2 - u)
    kloc(ov1, f, Vector((x_start + u * (e1.x - x_start), e1.y, 0)), 'LINEAR')
kloc(ov1, S20[1], e1)
f_big, f_hot = wf('big', 1365), wf('hot', 1375)
# owner Dec 21 22:46Z: the oven must not cross the shop man. He stands in the gap between the two ovens; oven 1 stops 0.3 m left of him. The
# work table moved out for this shot (it stood in the baker's way). Oven 1's door is hinged on its right, so its handle is next to baker 1.
for o in list(bpy.data.objects):
    if o.type == 'MESH' and o.name.startswith('S2_') and 'bigoven' not in o.name:
        w_ = [o.matrix_world @ Vector(v) for v in o.bound_box]; c_ = sum(w_, Vector()) / 8
        if o.name.startswith('S2_table_') or (-1.75 < c_.x < -0.05 and 1.85 < c_.y < 2.75 and 0.84 < c_.z < 1.4): key_hide(o, [])
dv = O['S2_bigoven1_door_pv']; dv.location.y += 0.62; dv.scale.y *= -1
for pv, f, sg in ((O['S2_bigoven1_door_pv'], f_big + 2, -1), (O['S2_bigoven2_door_pv'], f_hot + 2, 1)):   # the snap opens on the word (K crash f1372/f1384)
    pv.rotation_euler.z = 0.0; pv.keyframe_insert('rotation_euler', index=2, frame=f - 3)
    pv.rotation_euler.z = -1.75 * sg; pv.keyframe_insert('rotation_euler', index=2, frame=f + 4)
    pv.rotation_euler.z = -1.62 * sg; pv.keyframe_insert('rotation_euler', index=2, frame=f + 8)
s1 = bpy.data.objects.new('S19_oven1', None); PROPS.objects.link(s1); s1.parent = ov1; s1.matrix_parent_inverse = Matrix.Identity(4); s1.location = (0.6, 0, 0.95)

FSH = ['neutral', 'smug', 'proud', 'determined', 'side_eye', 'stern', 'hmm_curly', 'skeptical', 'surprise', 'happy', 'blink', 'back', 'eager']
FBK = ['neutral', 'determined', 'eager', 'happy', 'surprise', 'sad', 'smile', 'blink', 'back']
sm = add_char('S19_shopman', 'shopman', cam, (1.51, 1.50, 0.0), FSH)
b1 = add_char('S19_baker1', 'baker1', cam, (x_start - 0.74, 2.25, 0.0), FBK, walker=True)
b2 = add_char('S19_baker2', 'baker2', cam, (2.94, 2.18, 0.0), FBK)
for ch in (sm, b1, b2):
    r = ch['root']; r.location.z = jlib.ground(r.location.x, r.location.y)
walk0, walk1, walk2 = S19[0] + 1, R1, R1   # pushes the oven in, then steps out in front of it
show_char(sm, S19); show_char(b2, S19); show_char(b1, S19, legs_ranges=[(S19[0], walk0), (walk2, S19[1])])
for i, w in enumerate(b1['W']):
    key_hide(w, [(f, min(f + 5, walk2)) for f in range(walk0 + 5 * i, walk2, 10)])
rb = b1['root']; r0 = rb.location.copy(); ox = ov1.animation_data.action.fcurves.find('location', index=0)
for f in range(S19[0], walk1 + 1): kloc(rb, f, Vector((ox.evaluate(f) - 0.74, r0.y, r0.z)), 'LINEAR')
kloc(rb, S19[1], Vector((e1.x - 0.74, r0.y, r0.z)))
face_seq(sm, [(S19[0], 'smug'), (f_big - 2, 'proud'), (f_hot - 2, 'smug'), (wf('ovens', 1380) + 2, 'proud')], S19[1])
face_seq(b1, [(S19[0], 'determined'), (f_big + 3, 'eager'), (1385, 'happy')], S19[1])
face_seq(b2, [(S19[0], 'neutral'), (f_hot - 3, 'determined'), (f_hot + 3, 'happy')], S19[1])
# baker 1 pushes the oven side with the near mitten (h31 is the +x hand when the camera looks +Y)
h1 = b1['objs']['S19_baker1_h31']; q1 = h1.location.copy()
h1l = b1['objs']['S19_baker1_h3-1']; q1l = h1l.location.copy()
P1 = jlib.hand_world_to_local(h1, Vector((r0.x + 0.23, r0.y, 1.02)), walk0); P1l = jlib.hand_world_to_local(h1l, Vector((r0.x + 0.23, r0.y, 0.80)), walk0)   # both mittens on the oven's side
kloc(h1, S19[0], P1); kloc(h1l, S19[0], P1l); kloc(h1l, walk1, P1l); kloc(h1l, walk1 + 6, q1l); kloc(h1l, S19[1], q1l)
fb = f_big + 2; kloc(h1, fb - 7, P1)
H1a = jlib.hand_world_to_local(h1, Vector((e1.x - 0.31, 2.22, 0.95)), fb - 3); H1b = jlib.hand_world_to_local(h1, Vector((e1.x - 0.30, 2.05, 0.99)), fb + 1)
kloc(h1, fb - 4, H1a); kloc(h1, fb + 1, H1b); kloc(h1, fb + 9, q1 + Vector((0.03, 0, 0.05))); kloc(h1, S19[1], q1)
# baker 2 snaps oven 2's door open on 'hot' (handle on the door's free edge, the baker's -x hand)
h2 = b2['objs']['S19_baker2_h3-1']; q2 = h2.location.copy()
sc.frame_set(f_hot - 3); bpy.context.view_layer.update(); hw = O['S2_bigoven2_handle'].matrix_world.translation.copy()
P2 = jlib.hand_world_to_local(h2, Vector((2.63, 2.16, 0.93)), f_hot - 3); P2b = jlib.hand_world_to_local(h2, Vector((2.58, 2.12, 0.99)), f_hot)
kloc(h2, S19[0], q2); kloc(h2, f_hot - 8, P2); kloc(h2, f_hot - 1, P2); kloc(h2, f_hot + 4, P2b); kloc(h2, f_hot + 10, P2b + Vector((0.02, 0, -0.03))); kloc(h2, S19[1], P2b + Vector((0.03, 0, -0.10)))
def arm(ch, side, keys):   # hand poses in the body's own axes (x, z from the hip; shoulder at x .097, z .29; reach 0.30-0.37 m)
    o = ch['objs'][ch['inst'] + '_h3' + side]; L = ch['objs'][ch['inst'] + '_lean']
    for f, x, z in keys: kloc(o, f, jlib.hand_world_to_local(o, L.matrix_world @ Vector((x, -0.02, z)), f))
# shop man shows off the ovens: left arm flings out on 'big', right arm on 'hot', both on the hips at the end
arm(sm, '-1', ((S19[0], -0.19, -0.01), (1366, -0.22, 0.02), (1370, -0.42, 0.36), (1378, -0.41, 0.32), (1386, -0.20, 0.00), (1398, -0.19, -0.01)))
arm(sm, '1', ((S19[0], 0.19, -0.01), (1376, 0.21, 0.02), (1380, 0.42, 0.36), (1389, 0.41, 0.32), (1396, 0.21, 0.00)))
jlib.idle(b2, f_hot + 6, S19[1], 1902); jlib.idle(sm, S19[0], S19[1], 1901)
TURN19 = {'keys': [[S19[0], 45], [R1, 45], [R1 + 5, 0], [S19[1], 0]], 'kind': 'A'}
CONTACTS = [{'shot': 'S19', 'char': 'S19_baker1', 'hand': 'h3-1', 'prop': 'S2_bigoven1_body', 'grab': walk0, 'release': walk1, 'kind': 'push'},
            {'shot': 'S19', 'char': 'S19_baker1', 'hand': 'h31', 'prop': 'S2_bigoven1_door', 'grab': fb - 4, 'release': fb + 1, 'kind': 'push'},
            {'shot': 'S19', 'char': 'S19_baker2', 'hand': 'h3-1', 'prop': 'S2_bigoven2_door', 'grab': f_hot - 3, 'release': f_hot + 1, 'kind': 'push'}]

# vault: warm pool from the lantern (the shot read colourless), books in stronger colours
wl = bpy.data.lights.new('vault_warm_pool', 'POINT'); wl.energy = 42; wl.color = (1.0, 0.50, 0.17); wl.shadow_soft_size = 0.12
wo = O.new('vault_warm_pool', wl); PROPS.objects.link(wo); wo.location = V(0.52, 1.50, 1.30); key_hide(wo, [S20])
ld = bpy.data.lights.new('S19_front_fill', 'AREA'); ld.energy = 45; ld.size = 2.2; ld.color = (1.0, 0.86, 0.70)   # closed ovens left the first second nearly black
lo = O.new('S19_front_fill', ld); PROPS.objects.link(lo); lo.location = (1.4, 0.3, 2.4); lo.rotation_euler = (math.radians(48), 0, 0); key_hide(lo, [S19])
O['S2_SHOP_sunbeam'].name = 'S2_SHOP_sunbeam_S19'   # light volume, not a solid: contactcheck skips *_S19
# ---------------- S20: vault ----------------
FSH2 = ['neutral', 'side_eye', 'smug', 'determined', 'stern', 'skeptical', 'hmm_curly', 'blink', 'back', 'happy']
sv = add_char('S20_shopman', 'shopman', cam, tuple(V(-0.10, 1.40)), FSH2)
v1 = add_char('S20_baker1', 'baker1', cam, tuple(V(-1.75, 0.95)), FBK, walker=True)
v2 = add_char('S20_baker2', 'baker2', cam, tuple(V(-1.75, 0.95)), FBK, walker=True)
v3 = add_char('S20_baker3', 'baker3', cam, tuple(V(-2.20, 1.02)), FBK, walker=True)
for ch in (sv, v1, v2, v3):
    r = ch['root']; r.location.z = jlib.ground(r.location.x, r.location.y)
f_hid, f_rec, f_lock, f_room, f_only, f_bak, f_all = wf('hid', 1400), wf('recipe', 1405), wf('locked', 1430), wf('room', 1440), wf('only', 1455), wf('bakers', 1475), wf('allowed', 1490)
show_char(sv, S20)
# shop man: recipe in hand -> into the iron box (lid opens/closes) -> key into the padlock, turn; then the hand stops baker 3
hs = sv['objs']['S20_shopman_h31']; qs = hs.location.copy(); hsl = sv['objs']['S20_shopman_h3-1']; ql = hsl.location.copy()
ry = sv['root'].location.y
# coarse hand path for the motion chain; post_J5b.py authors both hands exactly on the lid, the paper and the key
KEYIN, f_key = 1432, 1437
LIP = jlib.hand_world_to_local(hs, V(0.19, 1.39, 1.02), S20[0]); LOCKP = jlib.hand_world_to_local(hs, V(0.24, 1.39, 0.96), S20[0]); SLOT = jlib.hand_world_to_local(hsl, V(0.10, 1.39, 1.06), S20[0])
for f, p in ((S20[0], qs), (1405, LIP), (1427, LIP), (KEYIN, qs), (f_key, LOCKP), (1445, LOCKP), (1451, qs), (S20[1], qs)): kloc(hs, f, p)
lid = O['S2_ironbox_lid_pv']
for f, a_ in ((1405, 0), (1411, -1.2), (1422, -1.2), (1427, 0)): lid.rotation_euler.x = a_; lid.keyframe_insert('rotation_euler', index=0, frame=f)
# recipe paper rides in the mitten, gone into the box at f_rec+5
bpy.ops.mesh.primitive_plane_add(size=0.14); paper = bpy.context.object; paper.name = 'recipe_S20'; paper.scale = (0.7, 1.0, 1.0)
paper.data.materials.append(O['S2_recipe_paper'].data.materials[0] if O['S2_recipe_paper'].data.materials else jlib.mat('recipe_paper', (.93, .88, .74)))
paper.rotation_euler = (math.radians(90), 0, math.radians(8))
for c in paper.users_collection: c.objects.unlink(paper)
PROPS.objects.link(paper); key_hide(paper, [(S20[0], 1426)])
key_hide(O['S2_recipe_paper'], [])   # the table copy goes: the recipe is the one he carries
# key: in the mitten from the lock reach, then stays in the padlock and turns
bpy.ops.mesh.primitive_cylinder_add(radius=0.006, depth=0.07, vertices=8); key = bpy.context.object; key.name = 'S20_key'
key.data.materials.append(bpy.data.materials.get('S2_brass') or jlib.mat('brass', (.8, .6, .25), .3, 1.0))
bpy.ops.mesh.primitive_torus_add(major_radius=0.014, minor_radius=0.004); bow = bpy.context.object; bow.name = 'S20_key_bow'
bow.data.materials.append(key.data.materials[0])
for o in (key, bow):
    for c in o.users_collection: c.objects.unlink(o)
    PROPS.objects.link(o)
bow.parent = key; bow.matrix_parent_inverse = Matrix.Identity(4); bow.location = (0, 0, 0.045); bow.rotation_euler = (math.radians(90), 0, 0)
pad = O['S2_ironbox_padlock'].matrix_world.translation.copy()
key.rotation_euler = (math.radians(90), 0, 0)
kh = key.copy(); kh.scale = (2.0, 2.0, 2.0); kh.name = 'key_S20'; PROPS.objects.link(kh); bh = bow.copy(); bh.name = 'keybow_S20'; PROPS.objects.link(bh); bh.parent = kh
hold(kh, hs, (KEYIN, f_key + 1), off=(0.0, 0.006, 0.03)); key_hide(bh, [(KEYIN, f_key + 1)])
key.scale = (2.4, 2.4, 2.4); key.rotation_euler = (math.radians(62), 0, math.radians(28)); key.location = pad + Vector((0.045, -0.085, 0.040)); key_hide(key, [(f_key + 1, S20[1])]); key_hide(bow, [(f_key + 1, S20[1])])
key.keyframe_insert('rotation_euler', index=1, frame=f_key + 2); key.rotation_euler.y = math.radians(90); key.keyframe_insert('rotation_euler', index=1, frame=f_key + 6)
# vault door swings out before the bakers come in
dp = O['S2_vault_door_pv']
dp.rotation_euler.z = 0; dp.keyframe_insert('rotation_euler', index=2, frame=f_lock - 6)
dp.rotation_euler.z = 1.45; dp.keyframe_insert('rotation_euler', index=2, frame=f_lock + 1)
# bakers walk in one by one
def walk_in(ch, f0, f1, p0, p1):
    show_char(ch, (f0, S20[1]), legs_ranges=[(f1, S20[1])])
    for i, w in enumerate(ch['W']):
        key_hide(w, [(f, min(f + 5, f1)) for f in range(f0 + 5 * i, f1, 10)])
    r = ch['root']; kloc(r, f0, p0, 'LINEAR'); kloc(r, f1, p1); kloc(r, S20[1], p1)
z0 = v1['root'].location.z
walk_in(v1, f_only - 4, f_only + 22, V(-1.75, 0.95, z0), V(-0.74, 1.50, z0))
walk_in(v2, f_bak - 12, f_bak + 11, V(-2.20, 0.95, z0), V(-1.08, 0.98, z0))
walk_in(v3, f_all - 8, f_all + 7, V(-2.20, 1.02, z0), V(-1.52, 1.02, z0))
face_seq(sv, [(S20[0], 'side_eye'), (f_rec, 'smug'), (f_lock, 'determined'), (f_room + 4, 'smug'), (f_bak, 'neutral'), (f_all - 6, 'stern')], S20[1])
face_seq(v1, [(f_only - 4, 'eager'), (f_only + 22, 'happy')], S20[1]); face_seq(v2, [(f_bak - 12, 'eager'), (f_bak + 11, 'happy')], S20[1])
face_seq(v3, [(f_all - 8, 'eager'), (f_all - 1, 'surprise'), (f_all + 6, 'sad')], S20[1])
for f, p in ((S20[0], ql + Vector((0.12, 0, 0.12))), (1404, ql + Vector((0.12, 0, 0.12))), (1411, SLOT), (1420, SLOT), (1427, ql)): kloc(hsl, f, p)
arm(sv, '-1', ((1440, -0.20, 0.02), (1450, -0.17, -0.01), (1460, -0.28, 0.08), (1474, -0.20, 0.00)))   # free arm keeps living
STOP = jlib.hand_world_to_local(hsl, V(-0.38, 1.37, 1.16), f_all)
kloc(hsl, f_all - 5, ql); kloc(hsl, f_all - 1, STOP); kloc(hsl, S20[1], STOP)
jlib.idle(v1, f_only + 24, S20[1], 2001); jlib.idle(v2, f_bak + 13, S20[1], 2002)
CONTACTS += [{'shot': 'S20', 'char': 'S20_shopman', 'hand': 'h3-1', 'prop': 'recipe_S20', 'grab': S20[0], 'release': 1421, 'kind': 'hold'},
             {'shot': 'S20', 'char': 'S20_shopman', 'hand': 'h31', 'prop': 'S2_ironbox_lid', 'grab': 1405, 'release': 1427, 'kind': 'push'},
             {'shot': 'S20', 'char': 'S20_shopman', 'hand': 'h31', 'prop': 'key_S20', 'grab': KEYIN, 'release': f_key + 1, 'kind': 'hold'}]
TURN = {'S19_shopman': {'keys': [[S19[0], 0], [S19[1], 0]], 'kind': 'B'},
        'S20_baker1': {'keys': [[S20[0], 45], [f_only + 20, 45], [f_only + 26, 0], [S20[1], 0]], 'kind': 'A'},
        'S20_baker2': {'keys': [[S20[0], 45], [f_bak + 9, 45], [f_bak + 15, 0], [S20[1], 0]], 'kind': 'A'}}
TURN['S19_baker1'] = TURN19; TURN['S20_baker3'] = {'keys': [[S20[0], 45], [f_all + 5, 45], [f_all + 9, 0], [S20[1], 0]], 'kind': 'A'}
for ch in (b1, v1, v2, v3):
    r = ch['root']; r['yaw'] = 0.0
    for f, y in TURN[ch['inst']]['keys']: r['yaw'] = float(y); r.keyframe_insert('["yaw"]', frame=f)
jlib.finish(sc, OUT, TURN, CONTACTS, {'S19': list(S19), 'S20': list(S20)}, cam)
