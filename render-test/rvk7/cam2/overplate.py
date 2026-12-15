# overplate.py: static start-camera still with OVERSCAN (lens / OVER, resolution x OVER): blender -b X.blend -P overplate.py -- SHOT FRAME OUT.png OVER W H SPP
import bpy, sys
a = sys.argv[sys.argv.index('--') + 1:]; S, f, out, OV, W, H, SPP = a[0], int(a[1]), a[2], float(a[3]), int(a[4]), int(a[5]), int(a[6])
sc = bpy.context.scene; cam = bpy.data.objects['cam_' + S]; sc.camera = cam; sc.frame_set(f)
cd = cam.data.copy(); cd.animation_data_clear(); c0 = bpy.data.objects.new('ovcam', cd); sc.collection.objects.link(c0)
c0.matrix_world = cam.matrix_world.copy(); cd.lens = cam.data.lens / OV; sc.camera = c0
r = sc.render; r.resolution_x, r.resolution_y, r.resolution_percentage = round(W * OV), round(H * OV), 100
sc.cycles.samples = SPP; sc.cycles.use_denoising = True; sc.cycles.device = 'CPU'; r.use_motion_blur = False
r.image_settings.file_format = 'PNG'; r.filepath = out
for fc in [fc for ad in [o.animation_data for o in bpy.data.objects if o.animation_data] if ad.action for fc in ad.action.fcurves]: pass
bpy.ops.render.render(write_still=True); print('OVERPLATE_OK', out)
