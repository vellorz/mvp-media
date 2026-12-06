# rvk3c pack: v3 Rick-cast build + patch r3's poster rule (shop window mullions crossed the poster -> hidden), pack every image
import bpy, sys
out = sys.argv[sys.argv.index('--') + 1]
for o in bpy.data.objects:
    if o.name.startswith(('M_shopwin_mx', 'M_shopwin_mz')): o.hide_render = True; o.hide_viewport = True
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=out, compress=True)
print('PACK_OK')
