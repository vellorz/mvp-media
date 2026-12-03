# lyn3 fixes on lyn2.blend (fresh verifier on the finished lyn2 video, Dec 3): C1/C2 S16 puddle-portal shot looked up from 6 cm above the
# street (black frame + flipped facades); now a street-level tilt up to the clearing night sky. C3 S18 pull-back ended 3-5 m from roofs: higher
# and further back. C5 S05b falling SEPTEMBER page vanished mid-air at f322: it now slides to the floor and stays. C6 S15 torn programme
# halves popped in on the ground at f912: they now drop from the MC's hands (rule 382: source + landing).
import bpy, math, sys
sc = bpy.context.scene; WY = 400; FX0, FY0 = 1000, 0
def rekey(o, f0, f1, keys, path='location'):
    for c in [c for c in o.animation_data.action.fcurves if c.data_path == path]:
        for kp in [k for k in c.keyframe_points if f0 <= k.co[0] <= f1][::-1]: c.keyframe_points.remove(kp)
    for f, v in keys: setattr(o, path, v); o.keyframe_insert(path, frame=f)
cam, tg = bpy.data.objects['cam_S16'], bpy.data.objects['tgt_S16']
rekey(cam, 1001, 1070, [(1001, (13.0, WY - 0.2, 1.3)), (1068, (13.4, WY - 0.2, 1.1))])
rekey(tg, 1001, 1070, [(1001, (22.0, WY + 0.2, 2.6)), (1068, (21.0, WY + 0.2, 9.5))])
for o in (cam, tg):
    for c in o.animation_data.action.fcurves:
        for kp in c.keyframe_points:
            if int(round(kp.co[0])) == 1000: kp.interpolation = 'CONSTANT'
c18 = bpy.data.objects['cam_S18']; rekey(c18, 1165, 1165, [(1165, (12.0, WY - 17.0, 24.0))])
for c in c18.animation_data.action.fcurves:
    for kp in c.keyframe_points:
        if int(round(kp.co[0])) == 1165: kp.interpolation = 'CONSTANT'
hp = bpy.data.objects['R_calhinge']; x0, y0, z0 = hp.location.x, hp.location.y, None
sc.frame_set(300); z0 = hp.location.z
hp.location = (x0, y0, 0.72); hp.rotation_euler = (0, math.radians(20), 0); hp.keyframe_insert('location', frame=330); hp.keyframe_insert('rotation_euler', frame=330)
pc = bpy.data.objects['R_calcard_SEPT']
for c in [c for c in (pc.animation_data.action.fcurves if pc.animation_data else []) if c.data_path in ('hide_render', 'hide_viewport')]:
    for kp in c.keyframe_points:
        if 318 <= kp.co[0] <= 326: kp.co[0] = 346; kp.handle_left[0] = 346; kp.handle_right[0] = 346
    c.update()
for k, sgn in ((0, 1), (1, -1)):
    p = bpy.data.objects[f'F_prog{k}']; L1 = tuple(p.location); R1 = tuple(p.rotation_euler)
    rekey(p, 900, 957, [(912, (FX0 + 0.12 * sgn, FY0 - 4.15, 1.05)), (917, (FX0 + 0.28 * sgn, FY0 - 4.3, 0.55)), (922, L1), (957, L1)])
    rekey(p, 900, 957, [(912, (0.0, R1[1], R1[2] - math.radians(30 * sgn))), (917, (math.radians(70), R1[1], R1[2] - math.radians(10 * sgn))), (922, R1), (957, R1)], 'rotation_euler')
sc.frame_set(322); print('PAGE f322 hinge z', round(hp.matrix_world.translation.z, 2), 'hidden', pc.hide_render)
sc.frame_set(340); print('PAGE f340 hinge z', round(hp.matrix_world.translation.z, 2), 'hidden', pc.hide_render)
sc.frame_set(912); print('PROG f912', tuple(round(v, 2) for v in bpy.data.objects['F_prog0'].matrix_world.translation), bpy.data.objects['F_prog0'].hide_render)
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[-1]); print('FIX3_OK')
