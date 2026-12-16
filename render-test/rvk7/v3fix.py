# v3fix (lead, Dec 16; QA full v1 minors): WIDE "S21:.85,..." scales cam_S## lens keys (wider framing: heads/bodies cut by the frame
# edge at 43-48 s / 54 s); NOSPECK "S07" hides rickfinish speck particles (rkSP_S##_*: snow specks over the sunny harbour at 15 s).
import bpy, os, sys
O = bpy.data.objects; OUT = sys.argv[sys.argv.index('--') + 1]
for spec in [s for s in os.environ.get('WIDE', '').split(',') if s]:
    S, k = spec.split(':'); k = float(k); cam = O['cam_' + S]; ad = cam.data.animation_data
    fc = ad.action.fcurves.find('lens') if ad and ad.action else None
    if fc:
        for kp in fc.keyframe_points: kp.co[1] *= k; kp.handle_left[1] *= k; kp.handle_right[1] *= k
        fc.update()
    cam.data.lens *= k; print('WIDE', S, k, 'keys', len(fc.keyframe_points) if fc else 0)
for S in [s for s in os.environ.get('NOSPECK', '').split(',') if s]:
    n = 0
    for o in O:
        if o.name.startswith('rkSP_' + S + '_'):
            if o.animation_data and o.animation_data.action:
                for fc in [f for f in o.animation_data.action.fcurves if f.data_path in ('hide_render', 'hide_viewport')]: o.animation_data.action.fcurves.remove(fc)
            o.hide_render = True; n += 1
    print('NOSPECK', S, n)
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('V3FIX_OK', OUT)
