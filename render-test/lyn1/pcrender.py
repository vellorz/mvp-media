# lyn1 (Lyon, round 16 style frames 18/28): render all shots on the PC GPU, resume-safe, with the style-frame setup of stills_lyn.py
# (blend's own light/bounce settings, per-shot camera, seed 0) at 100 % (1440x2560), 24 spp, S06b 48 spp (f/1.6 bokeh).
# Dissolve shots get 3 extra frames on the joined side (S04/S05 at 260, S19/S20 at 1366, S22/S23 at 1746) for the post crossfade.
# blender.exe -b --threads 8 lyn.blend --python pcrender.py -- OUTDIR [shot ...]
import bpy, sys, json, os, time
a = sys.argv[sys.argv.index('--') + 1:]; out = a[0]; only = a[1:]
pr = bpy.context.preferences.addons['cycles'].preferences
for dev in ('OPTIX', 'CUDA'):
    try:
        pr.compute_device_type = dev; pr.get_devices()
        if any(d.type == dev for d in pr.devices): break
    except Exception: pass
for d in pr.devices: d.use = (d.type == pr.compute_device_type)
sc = bpy.context.scene; sc.cycles.device = 'GPU'; sc.render.resolution_percentage = 100; sc.cycles.seed = 0
SPP = {'S06b': 48}; EXT_END = {'S04': 3, 'S19': 3, 'S22': 3}; EXT_START = {'S05': 3, 'S20': 3, 'S23': 3}
print('DEVICE', pr.compute_device_type, [d.name for d in pr.devices if d.use], flush=True)
SH = json.loads(sc['shots']); order = only or list(SH.keys())
sc.render.use_overwrite = False; sc.render.use_placeholder = True
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGB'; sc.render.image_settings.color_depth = '8'
for n in order:
    f0, f1 = SH[n]; f0 -= EXT_START.get(n, 0); f1 = f1 - 1 + EXT_END.get(n, 0)
    sc.cycles.samples = SPP.get(n, 24); sc.camera = bpy.data.objects['cam_' + n]; sc.frame_start = f0; sc.frame_end = f1
    os.makedirs(f'{out}/{n}', exist_ok=True); sc.render.filepath = f'{out}/{n}/f_'; t = time.time()
    bpy.ops.render.render(animation=True)
    print('SHOT_DONE', n, f0, f1, round(time.time() - t, 1), flush=True)
print('ALL_DONE', flush=True)
