"""j2_behinddoor.py: the shop man is not drawn while the door is still shut (up to f549); his arm came through the leaf at f547-548.
Runs last, after shadowfix.   bpyrun.py -- X.blend j2_behinddoor.py"""
import bpy
sc = bpy.context.scene; LAST = 549; n = 0
for o in bpy.data.objects:
    if not o.name.startswith('S06_shopman') or o.type not in ('MESH', 'CURVE'): continue
    c = next((c for c in o.animation_data.action.fcurves if c.data_path == 'hide_render'), None) if o.animation_data and o.animation_data.action else None
    after = c.evaluate(LAST + 1) > .5 if c else o.hide_render
    if c:
        for k in [k for k in c.keyframe_points if k.co.x <= LAST + 1][::-1]: c.keyframe_points.remove(k, fast=True)
        c.update()
    for f, v in ((1, True), (LAST + 1, after)): o.hide_render = v; o.keyframe_insert('hide_render', frame=f)
    c = next(c for c in o.animation_data.action.fcurves if c.data_path == 'hide_render')
    for k in c.keyframe_points: k.interpolation = 'CONSTANT'
    n += 1
print('BEHINDDOOR_OK', n, 'parts'); bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
