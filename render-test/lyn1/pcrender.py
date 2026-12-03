# lyn1 (Lyon, round 16 style frames 18/28): render all shots on the PC GPU, resume-safe, with the style-frame setup of stills_lyn.py
# (blend's own light/bounce settings, per-shot camera, seed 0) at 100 % (1440x2560), 24 spp, S06b 48 spp (f/1.6 bokeh).
# Dissolve shots get 3 extra frames on the joined side (S04/S05 at 260, S19/S20 at 1366, S22/S23 at 1746) for the post crossfade.
# blender.exe -b --threads 8 lyn.blend --python pcrender.py -- OUTDIR [shot ...]
import bpy, sys, json, os, time
a = sys.argv[sys.argv.index('--') + 1:]; out = a[0]; only = a[1:]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import speed_lyn
pr = speed_lyn.gpu_only(); speed_lyn.speed()
# Dec 3 PC test: the whole film's cards/textures (9.8 GB) overflow the 3070's 8 GB. Each shot now renders in its OWN Blender process,
# which first drops every object hidden for that shot and purges unused images (speed_lyn.shot_only; cloud test S05b: peak 4.17 -> 1.71 GB,
# pixels identical). Run with no shot names and this script starts one child Blender per shot in order (resume-safe).
SH = json.loads(bpy.context.scene['shots'])
if len(only) != 1:
    import subprocess
    for n in (only or list(SH.keys())):
        r = subprocess.run([bpy.app.binary_path, '-b', '--threads', '8', bpy.data.filepath, '--python', os.path.abspath(__file__), '--', out, n])
        if r.returncode != 0: print('SHOT_FAILED', n, r.returncode, flush=True); sys.exit(1)
    print('ALL_DONE', flush=True); sys.exit(0)
_f0, _f1 = SH[only[0]]; bpy.context.scene.camera = bpy.data.objects['cam_' + only[0]]
speed_lyn.shot_only(_f0 - 3, _f1 + 2)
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
print('CHILD_DONE', only[0], flush=True)
