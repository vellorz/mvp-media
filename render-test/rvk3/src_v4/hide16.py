# v4b: the walking customer filled the lower frame of the S16 calendar push (probe size 1.06): she leaves the shot at the cut to the calendar
import bpy, sys
out = sys.argv[sys.argv.index('--') + 1]; n = 0
for o in bpy.data.objects:
    if o.name.startswith('S16_custA') and o.type in ('MESH', 'CURVE'):
        fc = None
        if o.animation_data and o.animation_data.action:
            fc = next((c for c in o.animation_data.action.fcurves if c.data_path == 'hide_render'), None)
        if fc:   # keep earlier visibility keys, force hidden from 1038
            for i in range(len(fc.keyframe_points) - 1, -1, -1):
                if fc.keyframe_points[i].co[0] >= 1038: fc.keyframe_points.remove(fc.keyframe_points[i])
        o.hide_render = True; o.keyframe_insert('hide_render', frame=1038)
        if fc is None:
            o.hide_render = False; o.keyframe_insert('hide_render', frame=1037)
        for c in o.animation_data.action.fcurves:
            if c.data_path == 'hide_render':
                for k in c.keyframe_points: k.interpolation = 'CONSTANT'
        n += 1
bpy.context.scene.frame_set(1040); vis = [o.name for o in bpy.data.objects if o.name.startswith('S16_custA') and o.type == 'MESH' and not o.hide_render]
print('HIDE16', n, 'visible at 1040:', vis)
bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); print('SAVED')
