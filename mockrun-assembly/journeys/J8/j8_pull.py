"""j8_pull.py (J8, after the chain): the builder's own keyed pull from the two men to the framed poster (K nochain 1916-1975).
From PULL0 the camera eases (per-frame keys, smoothstep, slerp) from wherever camfollow left it to the poster END pose
(S2_CAM_S25_END: whole poster + oak frame + mat inside the 9:16 frame, no foreground), reached at HOLD and held to the end.
camfollow's delta_location / delta_rotation_euler / shift_x / shift_y keys are zeroed over the span so nothing leaks in.
  python bpyrun.py -- X.blend j8_pull.py OUT.blend [PULL0 HOLD]"""
import bpy, sys, math
from mathutils import Matrix
a = sys.argv[sys.argv.index('--') + 1:]; OUT = a[0]
P0 = int(a[1]) if len(a) > 1 else 1928; HOLD = int(a[2]) if len(a) > 2 else 1945
sc = bpy.context.scene; cam = bpy.data.objects['cam_S25']
END = next(o for o in bpy.data.objects if o.type == 'CAMERA' and o.name.startswith('S2_CAM_S25_END'))
F1 = sc.frame_end + 1
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
# base location / rotation / lens have their last key early in the shot: pin their value at P0-1, else the new keys at P0 bend every frame in between (review Q52)
sc.frame_set(P0 - 1)
for idb, p in ((cam, 'location'), (cam, 'rotation_euler'), (cam.data, 'lens')):
    idb.keyframe_insert(p, frame=P0 - 1)
    for fc in idb.animation_data.action.fcurves:
        if fc.data_path == p:
            for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
# aim further left while the men talk (review Q54): lens shift eased in before the pull
SHL = -0.09
for f in range(1876, P0):
    sc.frame_set(f); bpy.context.view_layer.update()
    yaw = math.degrees(cam.matrix_world.to_euler('XYZ').z)   # K16: never aim right of -2.2 deg once the whip lands, so the shop man is whole
    aim = -2.2 + 1.5 * math.log1p(math.exp((yaw + 2.2) / 1.5)); ex = -math.tan(math.radians(aim - yaw)) * cam.data.lens / 36.0 * ease((f - 1875) / 5.0)
    cam.data['_s%d' % f] = cam.data.shift_x + ex
vals = {f: cam.data['_s%d' % f] for f in range(1876, P0)}
for f, v in vals.items(): cam.data.shift_x = v + SHL * ease((f - 1874) / 10.0); cam.data.keyframe_insert('shift_x', frame=f); del cam.data['_s%d' % f]
sc.frame_set(P0 - 1); bpy.context.view_layer.update()   # last frame of the follow: K's offsets drop to 0 at P0, which made the picture jump (review Q52)
M0 = cam.matrix_world.copy(); L0 = cam.data.lens; sx0, sy0 = cam.data.shift_x, cam.data.shift_y
ME = END.matrix_world.copy(); LE = END.data.lens
cam.rotation_mode = 'XYZ'
paths = [(cam, 'location', 3), (cam, 'rotation_euler', 3), (cam, 'delta_location', 3), (cam, 'delta_rotation_euler', 3), (cam.data, 'lens', 1), (cam.data, 'shift_x', 1), (cam.data, 'shift_y', 1)]
for idb, p, n in paths:
    ad = idb.animation_data
    if ad and ad.action:
        for fc in ad.action.fcurves:
            if fc.data_path == p:
                for kp in [kp for kp in fc.keyframe_points if kp.co[0] >= P0][::-1]: fc.keyframe_points.remove(kp)
for f in range(P0, F1 + 1):
    u = ease((f - P0) / float(HOLD - P0))
    loc = M0.translation.lerp(ME.translation, u); q = M0.to_quaternion().slerp(ME.to_quaternion(), u)
    cam.delta_location = (0, 0, 0); cam.delta_rotation_euler = (0, 0, 0)
    cam.location = loc; cam.rotation_euler = q.to_euler('XYZ')
    cam.data.lens = L0 + (LE - L0) * u; cam.data.shift_x = sx0 * (1 - u); cam.data.shift_y = sy0 * (1 - u)
    for idb, p, n in paths: idb.keyframe_insert(p, frame=f)
sc.frame_set(1960); bpy.context.view_layer.update()
print('PULL_OK end', tuple(round(x, 3) for x in cam.matrix_world.translation), 'lens', round(cam.data.lens, 1))
bpy.ops.wm.save_as_mainfile(filepath=OUT)
