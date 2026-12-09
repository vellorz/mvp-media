# rvk7 patch 4 (lettering rule, sets thread AV.2): the PRENTSMIDJA sign is cut by the S09/S10 frame edge -> hidden 534-696 only
import bpy, sys
OUT = sys.argv[sys.argv.index('--') + 1]
s = bpy.data.objects['G_sign']
for f, v in ((533, False), (534, True), (697, False)): s.hide_render = v; s.keyframe_insert('hide_render', frame=f)
for fc in s.animation_data.action.fcurves:
    for k in fc.keyframe_points: k.interpolation = 'CONSTANT'
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('RVK7PATCH4_OK')
