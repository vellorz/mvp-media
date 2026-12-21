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
for f, p, yaw in ((S19[0], (2.09, -0.17, 1.08), 14), (S20[0], (0.38, 98.6, 0.99), 10)):
    cam.location = p; cam.rotation_mode = 'XYZ'; cam.rotation_euler = Euler((math.pi / 2, 0, math.radians(yaw)))
    cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_euler', frame=f)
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
ov1.location = (1.00, 2.95, 0); ov2.location = (2.35, 2.95, 0)   # ends shifted 15 / 10 cm right of S2's marks: room for baker 1 beside the table
e1 = ov1.location.copy(); y_start = 2.25
kloc(ov1, S19[0] - 1, e1 + Vector((0, y_start - e1.y, 0))); kloc(ov1, S19[0], e1 + Vector((0, y_start - e1.y, 0)), 'LINEAR')
for f in range(S19[0], 1381):   # eased roll, every frame keyed (baker walks with it)
    u = (f - S19[0]) / float(1380 - S19[0]); u = u * u * (3 - 2 * u)
    kloc(ov1, f, Vector((e1.x, y_start + u * (e1.y - y_start), 0)), 'LINEAR')
kloc(ov1, S20[1], e1)
f_big, f_hot = wf('big', 1365), wf('hot', 1375)
for pv, f in ((O['S2_bigoven1_door_pv'], f_big + 2), (O['S2_bigoven2_door_pv'], f_hot + 2)):   # the snap opens on the word (K crash f1372/f1384)
    pv.rotation_euler.z = 0.0; pv.keyframe_insert('rotation_euler', index=2, frame=f - 3)
    pv.rotation_euler.z = -1.75; pv.keyframe_insert('rotation_euler', index=2, frame=f + 1)
    pv.rotation_euler.z = -1.62; pv.keyframe_insert('rotation_euler', index=2, frame=f + 4)
s1 = bpy.data.objects.new('S19_oven1', None); PROPS.objects.link(s1); s1.parent = ov1; s1.matrix_parent_inverse = Matrix.Identity(4); s1.location = (0.6, 0, 0.95)

FSH = ['neutral', 'smug', 'proud', 'determined', 'side_eye', 'stern', 'hmm_curly', 'skeptical', 'surprise', 'happy', 'blink', 'back', 'eager']
FBK = ['neutral', 'determined', 'eager', 'happy', 'surprise', 'sad', 'smile', 'blink', 'back']
sm = add_char('S19_shopman', 'shopman', cam, (1.70, 2.05, 0.0), FSH)
b1 = add_char('S19_baker1', 'baker1', cam, (0.25, y_start, 0.0), FBK, walker=True)
b2 = add_char('S19_baker2', 'baker2', cam, (3.10, 2.95, 0.0), FBK)
for ch in (sm, b1, b2):
    r = ch['root']; r.location.z = jlib.ground(r.location.x, r.location.y)
walk0, walk1 = S19[0] + 1, 1380   # f1357 stands on the plain leg card (limbcheck: no walk card on the very first frame)
show_char(sm, S19); show_char(b2, S19); show_char(b1, S19, legs_ranges=[(S19[0], walk0), (walk1, S19[1])])
for i, w in enumerate(b1['W']):
    key_hide(w, [(f, min(f + 5, walk1)) for f in range(walk0 + 5 * i, walk1, 10)])
rb = b1['root']; r0 = rb.location.copy()
for f in range(S19[0], walk1 + 1):
    kloc(rb, f, Vector((r0.x, ov1.animation_data.action.fcurves.find('location', index=1).evaluate(f), r0.z)), 'LINEAR')
face_seq(sm, [(S19[0], 'smug'), (f_big - 2, 'proud'), (f_hot - 2, 'smug'), (wf('ovens', 1380) + 2, 'proud')], S19[1])
face_seq(b1, [(S19[0], 'determined'), (f_big + 3, 'eager'), (1385, 'happy')], S19[1])
face_seq(b2, [(S19[0], 'neutral'), (f_hot - 3, 'determined'), (f_hot + 3, 'happy')], S19[1])
# baker 1 pushes the oven side with the near mitten (h31 is the +x hand when the camera looks +Y)
h1 = b1['objs']['S19_baker1_h31']; q1 = h1.location.copy()
P1 = jlib.hand_world_to_local(h1, Vector((r0.x + 0.22, r0.y, 0.80)), walk0)
kloc(h1, S19[0], P1); kloc(h1, walk1, P1); kloc(h1, walk1 + 6, q1); kloc(h1, S19[1], q1)
# baker 2 snaps oven 2's door open on 'hot' (handle on the door's free edge, the baker's -x hand)
h2 = b2['objs']['S19_baker2_h3-1']; q2 = h2.location.copy()
sc.frame_set(f_hot - 3); bpy.context.view_layer.update(); hw = O['S2_bigoven2_handle'].matrix_world.translation.copy()
P2 = jlib.hand_world_to_local(h2, Vector((max(hw.x, 2.62), b2['root'].location.y, 0.92)), f_hot - 3)
kloc(h2, S19[0], q2); kloc(h2, f_hot - 8, P2); kloc(h2, f_hot - 3, P2); kloc(h2, f_hot + 3, P2 + Vector((0.10, 0, 0.04))); kloc(h2, S19[1], q2 + Vector((0.02, 0, 0.03)))
jlib.idle(b2, f_hot + 6, S19[1], 1902); jlib.idle(sm, S19[0], S19[1], 1901)
CONTACTS = [{'shot': 'S19', 'char': 'S19_baker1', 'hand': 'h31', 'prop': 'S2_bigoven1_body', 'grab': walk0, 'release': walk1, 'kind': 'push'},
            {'shot': 'S19', 'char': 'S19_baker2', 'hand': 'h3-1', 'prop': 'S2_bigoven2_door', 'grab': f_hot - 3, 'release': f_hot + 1, 'kind': 'push'}]

O['S2_SHOP_sunbeam'].name = 'S2_SHOP_sunbeam_S19'   # light volume, not a solid: contactcheck skips *_S19
# ---------------- S20: vault ----------------
FSH2 = ['neutral', 'side_eye', 'smug', 'determined', 'stern', 'skeptical', 'hmm_curly', 'blink', 'back', 'happy']
sv = add_char('S20_shopman', 'shopman', cam, tuple(V(-0.20, 1.05)), FSH2)
v1 = add_char('S20_baker1', 'baker1', cam, tuple(V(-1.75, 0.95)), FBK, walker=True)
v2 = add_char('S20_baker2', 'baker2', cam, tuple(V(-1.75, 0.95)), FBK, walker=True)
v3 = add_char('S20_baker3', 'baker3', cam, tuple(V(-1.62, 0.92)), FBK)
for ch in (sv, v1, v2, v3):
    r = ch['root']; r.location.z = jlib.ground(r.location.x, r.location.y)
f_hid, f_rec, f_lock, f_room, f_only, f_bak, f_all = wf('hid', 1400), wf('recipe', 1405), wf('locked', 1430), wf('room', 1440), wf('only', 1455), wf('bakers', 1475), wf('allowed', 1490)
show_char(sv, S20)
# shop man: recipe in hand -> into the iron box (lid opens/closes) -> key into the padlock, turn; then the hand stops baker 3
hs = sv['objs']['S20_shopman_h31']; qs = hs.location.copy(); hsl = sv['objs']['S20_shopman_h3-1']; ql = hsl.location.copy()
ry = sv['root'].location.y
BOXP = jlib.hand_world_to_local(hs, V(0.20, 1.05, 1.06), S20[0])
LOCKP = jlib.hand_world_to_local(hs, V(0.20, 1.05, 0.90), S20[0])
kloc(hs, S20[0], qs + Vector((0.03, 0, 0.12))); kloc(hs, f_rec - 2, BOXP + Vector((0, 0, 0.05))); kloc(hs, f_rec + 4, BOXP)
kloc(hs, f_rec + 8, BOXP + Vector((0, 0, 0.06))); kloc(hs, f_lock - 6, LOCKP + Vector((0, 0, 0.05))); kloc(hs, f_lock, LOCKP)
kloc(hs, f_lock + 8, LOCKP); kloc(hs, f_room + 6, LOCKP + Vector((0, 0, 0.02))); kloc(hs, f_room + 14, qs); kloc(hs, S20[1], qs)
lid = O['S2_ironbox_lid_pv']
lid.rotation_euler.x = 0; lid.keyframe_insert('rotation_euler', index=0, frame=f_hid)
lid.rotation_euler.x = 1.2; lid.keyframe_insert('rotation_euler', index=0, frame=f_hid + 6)
lid.keyframe_insert('rotation_euler', index=0, frame=f_rec + 8)
lid.rotation_euler.x = 0; lid.keyframe_insert('rotation_euler', index=0, frame=f_rec + 13)
# recipe paper rides in the mitten, gone into the box at f_rec+5
bpy.ops.mesh.primitive_plane_add(size=0.14); paper = bpy.context.object; paper.name = 'recipe_S20'; paper.scale = (0.7, 1.0, 1.0)
paper.data.materials.append(O['S2_recipe_paper'].data.materials[0] if O['S2_recipe_paper'].data.materials else jlib.mat('recipe_paper', (.93, .88, .74)))
paper.rotation_euler = (math.radians(90), 0, math.radians(8))
for c in paper.users_collection: c.objects.unlink(paper)
PROPS.objects.link(paper); hold(paper, hs, (S20[0], f_rec + 5), off=(0.0, 0.006, 0.05))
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
kh = key.copy(); kh.name = 'key_S20'; PROPS.objects.link(kh); bh = bow.copy(); bh.name = 'keybow_S20'; PROPS.objects.link(bh); bh.parent = kh
hold(kh, hs, (f_room - 30, f_lock + 1), off=(0.0, 0.006, 0.03)); key_hide(bh, [(f_room - 30, f_lock + 1)])
key.location = pad + Vector((0, -0.045, 0.0)); key_hide(key, [(f_lock + 1, S20[1])]); key_hide(bow, [(f_lock + 1, S20[1])])
key.keyframe_insert('rotation_euler', index=1, frame=f_lock + 3); key.rotation_euler.y = math.radians(90); key.keyframe_insert('rotation_euler', index=1, frame=f_lock + 7)
# vault door swings out before the bakers come in
dp = O['S2_vault_door_pv']
dp.rotation_euler.z = 0; dp.keyframe_insert('rotation_euler', index=2, frame=f_only - 10)
dp.rotation_euler.z = 1.45; dp.keyframe_insert('rotation_euler', index=2, frame=f_only - 2)
# bakers walk in one by one
def walk_in(ch, f0, f1, p0, p1):
    show_char(ch, (f0, S20[1]), legs_ranges=[(f1, S20[1])])
    for i, w in enumerate(ch['W']):
        key_hide(w, [(f, min(f + 5, f1)) for f in range(f0 + 5 * i, f1, 10)])
    r = ch['root']; kloc(r, f0, p0, 'LINEAR'); kloc(r, f1, p1); kloc(r, S20[1], p1)
z0 = v1['root'].location.z
walk_in(v1, f_only - 4, f_only + 22, V(-1.75, 0.95, z0), V(-0.70, 1.42, z0))
walk_in(v2, f_bak - 8, f_bak + 14, V(-1.75, 0.95, z0), V(-1.02, 0.95, z0))
show_char(v3, (f_all - 8, S20[1]))
face_seq(sv, [(S20[0], 'side_eye'), (f_rec, 'smug'), (f_lock, 'determined'), (f_room + 4, 'smug'), (f_bak, 'neutral'), (f_all - 6, 'stern')], S20[1])
face_seq(v1, [(S20[0], 'eager'), (f_only + 22, 'happy')], S20[1]); face_seq(v2, [(S20[0], 'eager'), (f_bak + 14, 'happy')], S20[1])
face_seq(v3, [(S20[0], 'eager'), (f_all - 1, 'surprise'), (f_all + 6, 'sad')], S20[1])
STOP = jlib.hand_world_to_local(hsl, V(-0.62, 1.05, 0.98), f_all)
kloc(hsl, S20[0], ql); kloc(hsl, f_all - 5, ql); kloc(hsl, f_all - 1, STOP); kloc(hsl, S20[1], STOP)
jlib.idle(v1, f_only + 24, S20[1], 2001); jlib.idle(v2, f_bak + 16, S20[1], 2002)
CONTACTS += [{'shot': 'S20', 'char': 'S20_shopman', 'hand': 'h31', 'prop': 'recipe_S20', 'grab': S20[0], 'release': f_rec + 5, 'kind': 'hold'},
             {'shot': 'S20', 'char': 'S20_shopman', 'hand': 'h31', 'prop': 'key_S20', 'grab': f_room - 30, 'release': f_lock + 1, 'kind': 'hold'}]
TURN = {'S19_shopman': {'keys': [[S19[0], 0], [S19[1], 0]], 'kind': 'B'},
        'S20_baker1': {'keys': [[S20[0], 90], [f_only + 20, 90], [f_only + 26, 0], [S20[1], 0]], 'kind': 'A'},
        'S20_baker2': {'keys': [[S20[0], 90], [f_bak + 12, 90], [f_bak + 18, 0], [S20[1], 0]], 'kind': 'A'}}
for ch in (v1, v2):
    r = ch['root']; r['yaw'] = 0.0
    for f, y in TURN[ch['inst']]['keys']: r['yaw'] = float(y); r.keyframe_insert('["yaw"]', frame=f)
jlib.finish(sc, OUT, TURN, CONTACTS, {'S19': list(S19), 'S20': list(S20)}, cam)
