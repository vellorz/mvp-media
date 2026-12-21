"""s22_cam.py: S22 dolly along the queue seen more side-on, so nobody hides the person behind (screencheck HEADLAP).  X.blend s22_cam.py OUT.blend"""
import bpy, sys
from mathutils import Vector
OUT = sys.argv[sys.argv.index('--') + 1:][0]; c = bpy.data.objects['cam_S22']
c.animation_data_clear(); c.data.animation_data_clear(); c.rotation_mode = 'XYZ'; c.data.lens = 24; c.data.shift_x = c.data.shift_y = 0
A, B = 1585, 1696; P0, P1 = Vector((8.3, -2.35, 0.95)), Vector((4.3, -2.0, 0.95)); T0, T1 = Vector((5.9, 1.3, 1.10)), Vector((2.35, 1.3, 1.08))
for f in range(A, B + 1):
    u = (f - A) / (B - A); u = u * u * (3 - 2 * u); c.location = P0.lerp(P1, u); d = T0.lerp(T1, u) - c.location
    c.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); c.keyframe_insert('location', frame=f); c.keyframe_insert('rotation_euler', frame=f)
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('S22CAM_OK')
