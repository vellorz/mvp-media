# insertfix (motion thread, Dec 9): close-up inserts must read (Rick G104: hand + prop sharp, background soft). Pilot S10 pushed the
# camera to 0.43 m from its target at f/1.8, 55 mm, so ~1.5 s of the shot was an unreadable gold blur. For every cam_<shot>:
# f-stop below FMIN -> FMIN, and any camera location key closer than MIND to its DOF target is pushed back along the same line.
#   blender -b X.blend -P insertfix.py -- OUT.blend          env FMIN (5.6) MIND (m, 0.75); INSERTFIX=0 = off
import bpy, sys, os
from mathutils import Vector
OUT = sys.argv[sys.argv.index('--') + 1]; sc = bpy.context.scene
FMIN = float(os.environ.get('FMIN', 5.6)); MIND = float(os.environ.get('MIND', 0.75))
if os.environ.get('INSERTFIX', '1') != '0':
    for c in [o for o in bpy.data.objects if o.name.startswith('cam_') and o.type == 'CAMERA']:
        d = c.data; tg = d.dof.focus_object
        if d.dof.use_dof and d.dof.aperture_fstop < FMIN:
            print('INSERTFIX', c.name, 'f/%.1f -> f/%.1f' % (d.dof.aperture_fstop, FMIN)); d.dof.aperture_fstop = FMIN
        ad = c.animation_data
        if not (tg and ad and ad.action) or c.parent: continue
        fx = {f.array_index: f for f in ad.action.fcurves if f.data_path == 'location'}
        if len(fx) < 3: continue
        for i, k in enumerate(fx[0].keyframe_points):
            fr = k.co[0]; sc.frame_set(int(round(fr)))
            p = Vector([fx[j].keyframe_points[i].co[1] for j in range(3)]); t = tg.matrix_world.translation
            dist = (p - t).length
            if dist < MIND:
                q = t + (p - t).normalized() * MIND; dv = q - p
                for j in range(3):
                    kk = fx[j].keyframe_points[i]; kk.co[1] += dv[j]; kk.handle_left[1] += dv[j]; kk.handle_right[1] += dv[j]
                print('INSERTFIX', c.name, 'key', int(fr), 'dist %.2f -> %.2f' % (dist, MIND))
sc.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('INSERTFIX_OK', OUT)
