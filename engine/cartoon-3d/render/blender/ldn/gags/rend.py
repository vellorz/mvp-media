import bpy,sys
sc=bpy.context.scene
fs=[int(x) for x in sys.argv[sys.argv.index('--')+1].split(',')]
for f in fs:
    sc.frame_set(f); sc.render.filepath=f'/root/gagtest/fr/f{f:04d}.png'; bpy.ops.render.render(write_still=True)
