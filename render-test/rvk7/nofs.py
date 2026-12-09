# Freestyle off (hatink line art took ~4.5 min/frame on one CPU core; the Dec 8 pilot rendered without it). Saves in place.
import bpy
for sc in bpy.data.scenes:
    sc.render.use_freestyle = False
    for v in sc.view_layers:
        if v.name == 'hatink': v.use = False
print('NOFS_OK', [(s.name, s.render.use_freestyle) for s in bpy.data.scenes]); bpy.ops.wm.save_mainfile()
