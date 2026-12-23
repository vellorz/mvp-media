"""s24_faces.py IN OUT: the boy waits happily (f1799-1828): sad and startled drawings become a smiling one. Last step."""
import bpy, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.open_mainfile(filepath=sys.argv[1])
from facepaint import *
n = 'baker2_h_%s@QL.png'; dot, bl = get(n % 'dot_sweat'), get(n % 'blink')
for name, w, h, eyes in (('sigh', 36, 9, 1), ('dot_sweat', 52, 14, 1), ('blink', 36, 9, 0)):
    q = bl.copy(); clear(q, (165, 366, 214, 394))
    if eyes: copy(q, dot, (88, 278, 262, 340))
    smile(q, 189, 372, w, h); put(n % name, q)
for o in bpy.data.objects:                 # second hand: still behind his body f1832-1834, 3 cm inside the oven ledge there, so it shows from f1835
    if o.name.replace('_SHW', '') in ('S24_baker2_n3-1', 'S24_baker2_h3-1_hand', 'S24_baker2_n3cap-1') and o.animation_data and o.animation_data.action:
        for c in o.animation_data.action.fcurves:
            if c.data_path in ('hide_render', 'hide_viewport'):
                for k in c.keyframe_points:
                    if 1832 <= round(k.co.x) <= 1834: k.co.y = 1
                c.keyframe_points.insert(1835, 0).interpolation = 'CONSTANT'; c.update()
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[2]); print('S24FACES_OK'); os._exit(0)
