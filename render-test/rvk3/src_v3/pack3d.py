# rvk3d pack: v3 build + poster rule (shop window mullions hidden) + S19 head-height camera (the taller Rick body put the bookseller's head
# above the frame; same change is in shots3.py for the next full build), then pack every image
import bpy, sys
out = sys.argv[sys.argv.index('--') + 1]
for o in bpy.data.objects:
    if o.name.startswith(('M_shopwin_mx', 'M_shopwin_mz')): o.hide_render = True; o.hide_viewport = True
def shift(obj, f0, f1, d):
    for fc in obj.animation_data.action.fcurves:
        if fc.data_path == 'location' and d[fc.array_index]:
            for kp in fc.keyframe_points:
                if f0 <= kp.co.x <= f1:
                    w = 1.0 if kp.co.x <= 1236 else max(0.0, (1250 - kp.co.x) / 14)   # fade out before the dive into the photo
                    kp.co.y += d[fc.array_index] * w; kp.handle_left.y += d[fc.array_index] * w; kp.handle_right.y += d[fc.array_index] * w
O = bpy.data.objects
shift(O['cam_S19'], 1165, 1250, (0, -0.2, 0.33)); shift(O['tgt_S19'], 1165, 1250, (0, 0, 0.3))
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=out, compress=True)
print('PACK_OK')
