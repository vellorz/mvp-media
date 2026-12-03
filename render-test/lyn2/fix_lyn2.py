# lyn2 camera fixes (finished-render flashcheck + camscan, Dec 3): S01 crane dive went through the parapet F_wall (f39-41),
# S05 started inside the study's left wall R_left (f257-277), S18 crane pull-back went through house W_S1 body + roof (f1145-1155)
import bpy, math, sys
sc = bpy.context.scene
def rekey(n, f0, f1, keys):
    o = bpy.data.objects['cam_' + n]; fc = [c for c in o.animation_data.action.fcurves if c.data_path == 'location']
    for c in fc:
        for kp in [k for k in c.keyframe_points if f0 <= k.co[0] <= f1][::-1]: c.keyframe_points.remove(kp)
    for f, l in keys: o.location = l; o.keyframe_insert('location', frame=f)
    return o
FX0, FY0, WY = 1000, 0, 400
# S01: cross the parapet line (y -7.45..-6.95, top z 1.0) at z >= 1.2; f24 and f58 keys unchanged
rekey('S01', 25, 57, [(34, (FX0 + 0.0, FY0 - 8.2, 1.6)), (40, (FX0 - 0.3, FY0 - 6.75, 1.15))])
# S05: med(pct 0.25) instead of 0.22 -> camera 0.35 m closer, start inside the room (R_left x <= 2996.6)
c = bpy.data.objects['cam_S05']; RXc = (2996.45 + 0.985 * 0.55 * 26 / (20.25 * 0.22) * 1.06)   # recover the target x from the old start
d = 0.55 * 26 / (20.25 * 0.25); a = math.radians(-80); dx, dy = math.sin(a), -math.cos(a)
sc.frame_set(260); p0 = c.matrix_world.translation.copy(); sc.frame_set(300); p1 = c.matrix_world.translation.copy()
d_old = 0.55 * 26 / (20.25 * 0.22); k = d / d_old
tg = bpy.data.objects.get('tgt_S05') or next(o for o in bpy.data.objects if o.name.lower().startswith(('tgt_s05', 's05_tgt')))
sc.frame_set(260); t0 = tg.matrix_world.translation.copy(); sc.frame_set(300); t1 = tg.matrix_world.translation.copy()
n0 = (t0.x + (p0.x - t0.x) * k, t0.y + (p0.y - t0.y) * k, p0.z); n1 = (t1.x + (p1.x - t1.x) * k, t1.y + (p1.y - t1.y) * k, p1.z)
rekey('S05', 257, 303, [(260, n0), (300, n1)]); print('S05 cam', tuple(round(v, 2) for v in n0), tuple(round(v, 2) for v in n1))
# S18: crane UP in front of W_S1 first (stay at y >= 397.9 until z > 16), then pull back over the roof
o = rekey('S18', 1126, 1164, [(1140, (8.5, WY - 1.0, 10.0)), (1150, (9.5, WY - 2.0, 16.6))])
for cc in o.animation_data.action.fcurves:
    for kp in cc.keyframe_points:
        if int(round(kp.co[0])) == 1165: kp.interpolation = 'CONSTANT'
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[-1]); print('FIX_OK')
