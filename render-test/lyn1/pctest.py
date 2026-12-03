# lyn1 test: render a few single frames on the PC GPU with the pcrender.py setup, timed, and A/B the speed settings.
# blender.exe -b --threads 8 lyn.blend --python pctest.py -- OUTDIR S05b:328 S15:930 ...
#   -> OUTDIR/test_<shot>_<frame>.png (fast GPU settings) and OUTDIR/old_<shot>_<frame>.png (blend's CPU denoise/compositor),
#      prints TEST_DONE shot frame seconds for each, then AB_DIFF shot frame mean/255 max/255. Switch to fast only if every mean < 0.5.
import bpy, sys, os, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import speed_lyn
a = sys.argv[sys.argv.index('--') + 1:]; out = a[0]; only = a[1:]
pr = speed_lyn.gpu_only()
import json
SH = json.loads(bpy.context.scene['shots']); _shots = sorted({x.split(':')[0] for x in only})
if len(_shots) != 1:   # one child Blender per shot (GPU memory, see pcrender.py)
    import subprocess
    for n in _shots:
        subprocess.run([bpy.app.binary_path, '-b', '--threads', '8', bpy.data.filepath, '--python', os.path.abspath(__file__), '--', out] + [x for x in only if x.split(':')[0] == n])
    sys.exit(0)
bpy.context.scene.camera = bpy.data.objects['cam_' + _shots[0]]; speed_lyn.shot_only(SH[_shots[0]][0] - 3, SH[_shots[0]][1] + 2)
sc = bpy.context.scene; sc.render.resolution_percentage = 100; sc.cycles.seed = 0
SPP = {'S06b': 48}
print('DEVICE', pr.compute_device_type, [d.name for d in pr.devices if d.use], flush=True)
os.makedirs(out, exist_ok=True)
def px(p):
    im = bpy.data.images.load(p); v = np.array(im.pixels[:], dtype=np.float32); bpy.data.images.remove(im); return v
for tag, fast in (('old', False), ('test', True)):
    speed_lyn.speed(fast)
    for x in only:
        n, f = x.split(':'); f = int(f)
        sc.cycles.samples = SPP.get(n, 24); sc.camera = bpy.data.objects['cam_' + n]; sc.frame_set(f); t = time.time()
        sc.render.filepath = os.path.join(out, f'{tag}_{n}_{f:04d}.png'); bpy.ops.render.render(write_still=True)
        print('TEST_DONE', tag, n, f, round(time.time() - t, 1), flush=True)
for x in only:
    n, f = x.split(':'); f = int(f)
    d = np.abs(px(os.path.join(out, f'old_{n}_{f:04d}.png')) - px(os.path.join(out, f'test_{n}_{f:04d}.png'))) * 255
    print('AB_DIFF', n, f, round(float(d.mean()), 3), round(float(d.max()), 1), flush=True)
