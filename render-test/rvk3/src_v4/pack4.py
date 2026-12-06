# rvk4 pack: mullions hidden (poster rule), Rick grade (gap audit Dec 6: Standard + Medium High Contrast puts white heads at ~1.0 and
# median luma ~0.5 like Rick; AgX Punchy left heads grey 0.82 and p98 0.71), pack every image
import bpy, sys
out = sys.argv[sys.argv.index('--') + 1]
for o in bpy.data.objects:
    if o.name.startswith(('M_shopwin_mx', 'M_shopwin_mz')): o.hide_render = True; o.hide_viewport = True
sc = bpy.context.scene; sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'Medium High Contrast'
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=out, compress=True)
print('PACK_OK')
