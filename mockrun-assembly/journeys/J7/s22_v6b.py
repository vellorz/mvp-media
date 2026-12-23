"""s22_v6b.py IN OUT (after s22_v5): the man in stripes stands upright f1588-1638 and only looks at the woman behind; yellow cap smiles f1630-1696."""
import bpy, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); O = bpy.data.objects
from facepaint import *
e = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
def k(f): return 1 - .86 * e((f - 1585) / 6) * (1 - e((f - 1632) / 8))
for n in ('_lean', '_hp'):
    for c in O['S22_crowd_3' + n].animation_data.action.fcurves:
        if 'rotation_euler' in c.data_path and c.array_index == 1:
            for p in c.keyframe_points: r = k(p.co.x); p.co.y *= r; p.handle_left.y = p.handle_right.y = p.co.y
            c.update()
import armset as A; A.O = O; A.sc = bpy.context.scene      # his raised hand stays below the woman's chin
A.shift('S22_crowd_3', '-1', lambda f: (0, 0, -.17 * e((f - 1609) / 7) * (1 - e((f - 1621) / 8))), 1609, 1629)
for n in ('rainman_h_surprise@QL.png', 'rainman_h_surprise+blink@QL.png'): q = get(n); clear(q, (166, 326, 214, 358)); smile(q, 189, 336, 38, 10); put(n, q)
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[2]); print('S22V6_OK'); os._exit(0)
