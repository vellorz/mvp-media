# preview render: blender -b X.blend -P prev.py -- OUTDIR SHOT a b [step]
import bpy, sys, json
a_ = sys.argv[sys.argv.index('--') + 1:]; out, S, a, b = a_[0], a_[1], int(a_[2]), int(a_[3]); step = int(a_[4]) if len(a_) > 4 else 1
sc = bpy.context.scene; sc.camera = bpy.data.objects['cam_' + S]
sc.timeline_markers.clear()
r = sc.render; r.resolution_x, r.resolution_y, r.resolution_percentage = 270, 480, 100
sc.render.engine = 'CYCLES'; sc.cycles.samples = 4; sc.cycles.use_denoising = False; sc.cycles.device = 'CPU'
sc.cycles.max_bounces = 2; sc.use_nodes = False; r.use_compositing = False; r.use_motion_blur = False
r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 85
for f in range(a, b + 1, step):
    sc.frame_set(f); r.filepath = f'{out}/{S}_{f:04d}.jpg'; bpy.ops.render.render(write_still=True)
print('PREV_OK')
