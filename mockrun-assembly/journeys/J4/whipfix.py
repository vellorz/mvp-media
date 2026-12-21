"""whipfix.py OUT.blend SHOT_F0: a whip-in on a camera that also films earlier shots keeps its first delta key's value for every frame before
it (constant extrapolation: S14 sat 20 deg off the boy). Key the deltas to rest from the part's start to the frame before the whip."""
import bpy, sys
out = sys.argv[-1]; sc = bpy.context.scene; n = 0
for c in [o for o in bpy.data.objects if o.type == 'CAMERA' and o.animation_data and o.animation_data.action]:
    for fc in c.animation_data.action.fcurves:
        if not fc.data_path.startswith('delta_') or not len(fc.keyframe_points): continue
        k = fc.keyframe_points[0]; f = int(round(k.co[0])); rest = 1.0 if 'scale' in fc.data_path or ('quaternion' in fc.data_path and fc.array_index == 0) else 0.0
        if f > sc.frame_start and abs(k.co[1] - rest) > 1e-4:
            for g in (sc.frame_start, f - 1): q = fc.keyframe_points.insert(g, rest); q.interpolation = 'CONSTANT'
            fc.update(); n += 1; print('WHIPFIX', c.name, fc.data_path, fc.array_index, 'rest until', f - 1)
bpy.ops.wm.save_as_mainfile(filepath=out); print('WHIPFIX_OK', n, flush=True)
