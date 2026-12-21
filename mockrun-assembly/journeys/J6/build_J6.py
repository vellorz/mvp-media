# build_J6.py (interiors swarm): J6 = S21 (f1509-1585) in the SHOP, camera cam_S21 (turn beat 'You see').
#   python build_J6.py SHOP.blend RIG.blend KIT WORDS OUT.blend
# The monk stands behind the counter (on a hidden step, so the counter sits at his waist as in Rick's shop shots), picks one
# black-spot tart off the counter and lifts it up toward the window light, smiling (narract puff 'see,'..'sweets,').
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, jlib
from jlib import key_hide, kloc, face_seq, show_char, add_char, wf, hold
from mathutils import Vector, Matrix
A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SHOP, RIG, KIT, WORDS, OUT = [os.path.abspath(x) for x in A[:5]]
S21 = (1509, 1585)
sc = jlib.setup(SHOP, RIG, KIT, WORDS, S21[0], S21[1]); O = bpy.data.objects
cam = jlib.camera('cam_S21', 'S2_CAM_S21', 24.0)
cam.rotation_mode = 'XYZ'; cam.location = (1.0, 2.78, 1.45); cam.rotation_euler = (math.pi / 2, 0, math.radians(17.3))   # K rickframe's solved pose
m = sc.timeline_markers.new('S21', frame=S21[0]); m.camera = cam
PROPS = bpy.data.collections.new('PROPS_S21'); sc.collection.children.link(PROPS)
FX, FY = 0.10, 5.25
bpy.ops.mesh.primitive_cube_add(size=1); step = bpy.context.object; step.name = 'woodstep21'
step.scale = (0.62, 0.40, 0.38); step.location = (FX, FY, 0.19); bpy.ops.object.transform_apply(scale=True)
step.data.materials.append(O['S2_table_top'].data.materials[0])
for c in step.users_collection: c.objects.unlink(step)
PROPS.objects.link(step); key_hide(step, [S21])
FACES = ['neutral', 'happy', 'proud', 'grin', 'smug', 'eager', 'innocent', 'blink', 'back', 'talkA', 'talkB', 'talkC', 'talkD']
mk = add_char('S21_monk', 'monk', cam, (FX, FY, jlib.ground(FX, FY)), FACES)
print('MONK on step z %.3f' % mk['root'].location.z)
show_char(mk, S21)
f_see, f_sw = wf('see', 1510), wf('sweets', 1560)
face_seq(mk, [(S21[0], 'happy'), (f_see - 2, 'eager'), (1526, 'innocent'), (1540, 'smug'), (1553, 'grin'), (f_sw + 6, 'happy')], S21[1])
lean = mk['objs']['S21_monk_lean']; h = mk['objs']['S21_monk_h31']; q0 = h.location.copy()
sc.frame_set(S21[0]); bpy.context.view_layer.update(); LW = lean.matrix_world.copy()
def W(p): return LW @ Vector(p)
CZ = 0.962 - LW.translation.z
# one tart on the counter's back edge, in mitten reach (limbroot band 0.30-0.375 m from the shoulder)
def dup(name, new):
    src = O[name]; o = src.copy(); o.data = src.data.copy(); o.name = new; PROPS.objects.link(o); o.parent = None
    o.matrix_world = src.matrix_world.copy(); return o
cup = dup('S2_counter_tray_tart_cup', 'tartcup_S21_table'); top = dup('S2_counter_tray_tart_top', 'tarttop_S21_table')
pw = W((0.24, 0, CZ)); pw = Vector((pw.x, 4.86, 0.962 + 0.015)); cup.matrix_world.translation = pw; top.matrix_world.translation = pw + Vector((0, 0, 0.016))
hcup = dup('S2_counter_tray_tart_cup', 'tart_S21'); htop = dup('S2_counter_tray_tart_top', 'tarttop_S21')
htop.parent = hcup; htop.matrix_parent_inverse = Matrix.Identity(4); htop.location = (0, 0, 0.016)
for o_ in (cup, top, hcup): o_.scale = [2.6 * v for v in o_.scale]   # hero tart: readable in the hand
top.matrix_world.translation = pw + Vector((0, 0, 0.032)); cup.matrix_world.translation.z += 0.015; top.matrix_world.translation.z += 0.015
for o_ in O:
    if o_.name.startswith("S2_counter_tray_steam"): o_.hide_render = True   # steam veil sat on the hero tart
f_grab = f_see - 4
f_grab = S21[0]   # the big tart is in the hand from the first frame (no size jump at the pick-up)
key_hide(cup, []); key_hide(top, [])
hold(hcup, h, (S21[0], S21[1]), off=(0.0, -0.01, 0.045)); key_hide(htop, [S21])
hcup.rotation_euler.x = math.radians(42)   # custard and spots turned to the lens
def to_h(p, f): return jlib.hand_world_to_local(h, p, f)
GR = to_h(pw + Vector((0, FY - 4.86, 0.0)), f_grab)
UP = to_h(W((0.40, 0, 0.33)), f_grab)   # up and out toward the window (right wall), shoulder height
ST = to_h(W((0.35, 0, 0.13)), S21[0])   # clear of the robe: from the counter spot the arm ran behind the body and left a stub at the collar
kloc(h, S21[0], ST); kloc(h, 1511, ST + Vector((0, 0, -0.01)))
kloc(h, f_see + 12, UP); kloc(h, f_see + 30, UP + Vector((0.01, 0, 0.015))); kloc(h, f_sw, UP + Vector((-0.01, 0, 0.0))); kloc(h, S21[1], UP)
# free hand: rests on the counter, comes to the chest on 'never just', back down (not one frozen pose)
hl = mk['objs']['S21_monk_h3-1']
def to_l(p, f): return jlib.hand_world_to_local(hl, p, f)
RL = to_l(W((-0.20, -0.02, CZ + 0.035)), 1512); CH = to_l(W((-0.235, -0.03, 0.06)), 1512)
kloc(hl, S21[0], RL); kloc(hl, 1536, RL); kloc(hl, 1546, CH); kloc(hl, 1562, CH + Vector((-0.01, 0, 0.01))); kloc(hl, 1572, RL); kloc(hl, S21[1], RL)
w0 = lean.location.copy()
for f_, d in ((S21[0], (0, 0, 0)), (f_grab, (0.01, 0, -0.012)), (f_see + 12, (0.015, 0, 0.012)), (f_see + 30, (0.01, 0, 0.006)), (S21[1], (0.012, 0, 0.008))):
    kloc(lean, f_, w0 + 0.7 * Vector(d))
CONTACTS = [{'shot': 'S21', 'char': 'S21_monk', 'hand': 'h31', 'prop': 'tart_S21', 'grab': f_grab, 'release': S21[1], 'kind': 'hold'}]
TURN = {'S21_monk': {'keys': [[S21[0], 0], [S21[1], 0]], 'kind': 'A'}}
jlib.finish(sc, OUT, TURN, CONTACTS, {'S21': list(S21)}, cam)
