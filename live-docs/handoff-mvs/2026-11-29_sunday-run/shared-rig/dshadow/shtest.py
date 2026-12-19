# shtest.py - rule 410 / 429 gate clip: two characters walking, turning, overlapping, one wall, one ground.
#   blender -b --python shtest.py -- MODE OUTBLEND      MODE = out (sun) | in (window + lamp, blinds gobo)
import sys, os, math, json
sys.path.insert(0, '/root/cc/src')
import bpy
import lib as L
from lib import plane, flat, box, lin, char, finish, faces, kloc, combo
import dshadow as DS
argv = sys.argv[sys.argv.index('--') + 1:]
MODE = argv[0]; OUT = argv[1]
END = 119
sc = L.init(END)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; BG = w.node_tree.nodes['Background']
SH = 'T1'
L.cam(SH, 30, 11.0)
if MODE == 'out':
    BG.inputs[0].default_value = (*lin((150, 190, 235)), 1); BG.inputs[1].default_value = 0.9
    bpy.ops.object.light_add(type='SUN', rotation=(math.radians(50), 0, math.radians(-35)))
    SUN = bpy.context.object; SUN.name = 'sun'; SUN.data.angle = math.radians(1.5); SUN.data.energy = 4.6; SUN.data.color = (1.0, 0.93, 0.82)
    gnd = plane('ground', (0, 0, 0), 30, 30, flat('grass', lin((112, 150, 78)), 0.95), horiz=True)
    path_ = plane('path', (0, 0, 0.001), 3.2, 30, flat('path', lin((196, 176, 140)), 0.9), horiz=True)
    wall = box('wall', (-1.55, 2.2, 1.0), (0.25, 6.0, 2.0), flat('wall', lin((222, 200, 168)), 0.9))   # shadows fall left-back onto this wall
    TGT = DS.sun_target(SUN)
else:
    BG.inputs[0].default_value = (*lin((60, 56, 70)), 1); BG.inputs[1].default_value = 0.35
    flr = plane('floor', (0, 0, 0), 10, 10, flat('wood', lin((150, 104, 66)), 0.8), horiz=True)
    back = box('backwall', (0, 3.2, 1.6), (8, 0.2, 3.2), flat('paper', lin((206, 186, 150)), 0.9))
    # window wall on the right, with blinds slats in the opening (the gobo)
    side = box('sidewall_lo', (2.4, 0.6, 0.45), (0.15, 5.4, 0.9), flat('paper2', lin((196, 176, 140)), 0.9))
    side2 = box('sidewall_hi', (2.4, 0.6, 2.95), (0.15, 5.4, 0.5), flat('paper2', lin((196, 176, 140)), 0.9))
    for i, y in enumerate((-2.1, 3.3)):
        box(f'sidewall_jamb{i}', (2.4, y, 1.7), (0.15, 0.8, 1.6), flat('paper2', lin((196, 176, 140)), 0.9))
    for k in range(14):
        box(f'slat{k}', (2.4, 0.6, 0.95 + k * 0.12), (0.03, 4.6, 0.045), flat('slat', lin((238, 230, 210)), 0.6))
    ld = bpy.data.lights.new('window_key', 'SUN'); ld.energy = 3.4; ld.angle = math.radians(1.0); ld.color = (1.0, 0.9, 0.74)
    WIN = bpy.data.objects.new('window_key', ld); sc.collection.objects.link(WIN)
    WIN.rotation_euler = (math.radians(58), 0, math.radians(-70))   # low warm light through the blinds, from the right
    lp = bpy.data.lights.new('fill', 'AREA'); lp.energy = 60; lp.size = 4; lpo = bpy.data.objects.new('fill', lp); sc.collection.objects.link(lpo); lpo.location = (-2, -3, 3)
    TGT = DS.sun_target(WIN)
# two characters: A walks across behind B, B turns and waves; their shadows overlap mid clip
A = char('chA', 'heroH', SH, (1.8, 1.1, 0), (0, END), 'back', walker=True)
B = char('chB', 'pal', SH, (-0.2, 0.2, 0), (0, END), 'back')
L.walk(A, 0, 100, (1.8, 1.1, 0), (-0.9, 1.1, 0), step=4)
try:
    combo(B, 36, 'wave_hello', side=-1)
    combo(B, 84, 'look_back_shrug', side=1)
except Exception as e:
    print('COMBO_SKIP', e)

for ch in (A, B): finish(ch)
L.path(SH, [(0, (1.6, -4.4, 1.8), (-0.2, 1.0, 0.8)), (END, (0.6, -4.6, 2.0), (-0.4, 1.2, 0.75))])
if MODE == 'in':   # 429: the twin faces the window light (a sun lamp through the blinds)
    pass
DS.attach_all([A, B], TGT)
L.render_setup(pct=25, samples=16)
sc.camera = L.CAM[SH]
bad = L.rigcheck(range(0, END + 1, 4)) + DS.check_static()
print('SHTEST_FAULTS', bad)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
