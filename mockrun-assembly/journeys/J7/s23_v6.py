"""s23_v6.py IN OUT (after s23_bolt): key ring stays clear of his cheek while he pushes; belt chain is not seen before the coat faces us."""
import bpy, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
IN, OUT = sys.argv[1:3]; bpy.ops.wm.open_mainfile(filepath=IN); sc = bpy.context.scene
import armset as A
from mathutils import Vector
O = A.O = bpy.data.objects; A.sc = sc; C = 'S23_baker'; e = A.e
H = {}
for f in range(1706, 1727): sc.frame_set(f); H[f] = {s: O[C + '_h3' + s].matrix_world.translation.copy() for s in ('1', '-1')}
L = O[C + '_lean']
def back(f): return e((f - 1706) / 5) * (1 - e((f - 1720) / 6))
for f in range(1706, 1727): L.delta_rotation_euler = (0, -.22 * back(f), 0); L.keyframe_insert('delta_rotation_euler', frame=f)
for s in ('1', '-1'):       # the hands stay on the door
    D = {}
    for f in H: sc.frame_set(f); D[f] = H[f][s] - O[C + '_h3' + s].matrix_world.translation
    A.shift(C, s, lambda f: D[f], 1706, 1726)
B = next(o for o in O if o.name.startswith('S23_key_bow')); big = B.scale.copy()     # the ring is its old size until his head covers it (f1739), then the bigger one the fist needs
for f, k in ((1697, 1 / 1.4), (1738, 1 / 1.4), (1739, 1), (1798, 1)): B.scale = big * k; B.keyframe_insert('scale', frame=f)
for c in B.animation_data.action.fcurves:
    if c.data_path == 'scale':
        for k in c.keyframe_points: k.interpolation = 'CONSTANT'
for o in [o for o in O if o.name.startswith('S23_chain')]:
    for f, h in ((1697, True), (1744, False)):
        o.hide_render = h; o.keyframe_insert('hide_render', frame=f); o.hide_viewport = h; o.keyframe_insert('hide_viewport', frame=f)
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('S23V6_OK'); os._exit(0)
