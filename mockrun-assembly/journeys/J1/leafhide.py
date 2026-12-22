"""leafhide.py (J1): drifting leaves (fx_leaves) only show f261-371. Before that one floated over the right soldier's face (f190-201, Q)."""
import bpy
o = bpy.data.objects['fx_leaves']
for f in [int(k.co[0]) for k in o.animation_data.action.fcurves.find('hide_render').keyframe_points]: o.keyframe_delete('hide_render', frame=f)
for f, h in ((0, True), (261, False), (372, True)): o.hide_render = h; o.keyframe_insert('hide_render', frame=f)
for k in o.animation_data.action.fcurves.find('hide_render').keyframe_points: k.interpolation = 'CONSTANT'
s = bpy.context.scene; r = []
for f in (0, 195, 260, 261, 371, 372): s.frame_set(f); r.append(o.hide_render)
assert r == [True, True, True, False, False, True], r
bpy.ops.wm.save_mainfile(compress=True); print('LEAFHIDE_OK', r)
