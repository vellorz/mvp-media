# lyn1 test: render a few single frames on the PC GPU with the pcrender.py setup and time them.
# blender.exe -b lyn.blend --python pctest.py -- OUTDIR S05b:300 S17:1210 ...  -> OUTDIR/test_<shot>_<frame>.png
import bpy, sys, os, time
a = sys.argv[sys.argv.index('--') + 1:]; out = a[0]; only = a[1:]
pr = bpy.context.preferences.addons['cycles'].preferences
for dev in ('OPTIX', 'CUDA'):
    try:
        pr.compute_device_type = dev; pr.get_devices()
        if any(d.type == dev for d in pr.devices): break
    except Exception: pass
for d in pr.devices: d.use = (d.type == pr.compute_device_type)
sc = bpy.context.scene; sc.cycles.device = 'GPU'; sc.render.resolution_percentage = 100; sc.cycles.seed = 0
SPP = {'S06b': 48}
print('DEVICE', pr.compute_device_type, [d.name for d in pr.devices if d.use], flush=True)
os.makedirs(out, exist_ok=True)
for x in only:
    n, f = x.split(':'); f = int(f)
    sc.cycles.samples = SPP.get(n, 24); sc.camera = bpy.data.objects['cam_' + n]; sc.frame_set(f); t = time.time()
    sc.render.filepath = os.path.join(out, f'test_{n}_{f:04d}.png'); bpy.ops.render.render(write_still=True)
    print('TEST_DONE', n, f, round(time.time() - t, 1), flush=True)
