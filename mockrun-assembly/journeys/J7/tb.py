import bpy, sys
bpy.context.scene.cycles.transparent_max_bounces = 48
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[sys.argv.index('--') + 1:][0]); print('TB_OK')
