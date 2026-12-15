# keyframe stills for generator tests: blender -b X.blend -P keyframes.py -- OUTDIR "S06:306,333,350,366;S04:179,195,209" [W H SPP]
import bpy, sys
a = sys.argv[sys.argv.index('--') + 1:]; out, spec = a[0], a[1]
W, H, SPP = (int(a[2]), int(a[3]), int(a[4])) if len(a) > 4 else (544, 960, 16)
sc = bpy.context.scene; r = sc.render
r.resolution_x, r.resolution_y, r.resolution_percentage = W, H, 100
sc.cycles.samples = SPP; sc.cycles.use_denoising = True; sc.cycles.device = 'CPU'; r.use_motion_blur = False
r.image_settings.file_format = 'PNG'
for part in spec.split(';'):
    S, fs = part.split(':'); sc.camera = bpy.data.objects['cam_' + S]
    for f in map(int, fs.split(',')):
        sc.frame_set(f); r.filepath = f'{out}/{S}_{f:04d}.png'; bpy.ops.render.render(write_still=True); print('KF', S, f, flush=True)
print('KF_OK')
