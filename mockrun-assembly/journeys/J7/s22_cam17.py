"""s22_cam17.py: S22 opens on S17's queue angle (same corner, modern clothes), then turns down the street as the tram rolls in behind the queue.
  X.blend s22_cam17.py OUT.blend"""
import bpy, sys, math
from mathutils import Vector
OUT = sys.argv[sys.argv.index('--') + 1:][0]; O = bpy.data.objects; c = O['cam_S22']
c.animation_data_clear(); c.data.animation_data_clear(); c.rotation_mode = 'XYZ'; c.data.shift_x = c.data.shift_y = 0
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
P0, P1 = Vector((-0.515, -0.366, 1.089)), Vector((-1.15, -0.10, 1.10)); Y0, Y1 = -50.0, -74.0; L0, L1 = 22.65, 24.0
for f in range(1585, 1697):
    u = ease((f - 1612) / 48.0); c.location = P0.lerp(P1, u); c.rotation_euler = (math.radians(90), 0, math.radians(Y0 + (Y1 - Y0) * u)); c.data.lens = L0 + (L1 - L0) * u
    c.keyframe_insert('location', frame=f); c.keyframe_insert('rotation_euler', frame=f); c.data.keyframe_insert('lens', frame=f)
t = O['S22_tram']; y = t.location.y; t.animation_data_clear()
for f, x in ((1585, 40.0), (1600, 40.0), (1684, 9.6), (1696, 9.4)): t.location = (x, y, 0); t.keyframe_insert('location', frame=f)
for fc in t.animation_data.action.fcurves:
    for k in fc.keyframe_points: k.interpolation = 'BEZIER'; k.handle_left_type = k.handle_right_type = 'AUTO_CLAMPED'
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('S22CAM17_OK')
