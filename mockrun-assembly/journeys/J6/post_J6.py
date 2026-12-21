# post_J6.py: S21 camera, keyed after the chain: half figure -> close-up on the tart beside the face, on the monk-to-camera line.
import bpy
from mathutils import Vector
O = bpy.data.objects; sc = bpy.context.scene; cam = O['cam_S21']; sc.frame_set(1540); bpy.context.view_layer.update()
base = cam.matrix_world.translation.copy(); mk = O['S21_monk_lean'].matrix_world.translation.copy(); d = mk - base; d.z = 0; dist = d.length; d.normalize()
r = Vector((-d.y, d.x, 0)) * -1.0   # screen right
hand = O['S21_monk_h31'].matrix_world.translation.copy(); face = mk + Vector((0, 0, 0.55)); tart = hand + Vector((0, 0, 0.06))
def P(fwd, z, tgt, w): return (Vector((base.x, base.y, z)) + d * fwd, tgt, 20.25 * (dist - fwd) / w)
KEYS = [(1509, P(0.2, 1.50, mk + Vector((0, 0, 0.30)) + r * 0.10, 1.25)), (1526, P(0.6, 1.50, face.lerp(tart, 0.42), 1.12)), (1557, P(1.0, 1.50, face.lerp(tart, 0.46), 1.02)), (1568, P(1.25, 1.50, tart + r * 0.03, 0.42)), (1584, P(1.35, 1.50, tart + r * 0.045, 0.36))]
for idb in (cam, cam.data):
    if idb.animation_data and idb.animation_data.action:
        for fc in list(idb.animation_data.action.fcurves):
            if fc.data_path in ('location', 'rotation_euler', 'lens', 'shift_x', 'shift_y'): idb.animation_data.action.fcurves.remove(fc)
cam.rotation_mode = 'XYZ'; cam.data.shift_x = cam.data.shift_y = 0
for f in range(1509, 1586):
    g = min(f, 1584); i = min(max(i for i, (kf, _) in enumerate(KEYS) if kf <= g), len(KEYS) - 2); (f0, a), (f1, b) = KEYS[i], KEYS[i + 1]
    u = (g - f0) / float(f1 - f0); u = u * u * (3 - 2 * u) if i == 0 else u * u * (3 - 2 * u) if i == 2 else u
    p, t, l = a[0].lerp(b[0], u), a[1].lerp(b[1], u), a[2] + (b[2] - a[2]) * u
    cam.location = p; cam.rotation_euler = (t - p).to_track_quat('-Z', 'Y').to_euler('XYZ'); cam.data.lens = l
    cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_euler', frame=f); cam.data.keyframe_insert('lens', frame=f)
import sys; sys.path.insert(0, '/home/user/j'); import setfix; setfix.pans(); setfix.spots()   # setfix.py lies beside this file
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath); print('POST_J6 OK')
