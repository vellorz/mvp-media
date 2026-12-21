import bpy,sys
n=0
for o in bpy.data.objects:
    if o.name.startswith('fx_step_'): o.hide_render=o.hide_viewport=True; n+=1
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[-1]); print('NOFX',n)
