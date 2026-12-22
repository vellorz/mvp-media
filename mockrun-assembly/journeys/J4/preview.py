# preview.py (J4): quick moving preview through the PC script's own cast + camera choice. bpyrun.py -- X.blend preview.py OUTDIR SHOT:F0:F1[,SHOT:F0:F1] STEP K/N   (needs /tmp/pcr.py)
# 216x384, 2 samples + denoise, persistent data; worker K of N renders every Nth frame. Join: ffmpeg -framerate 30/STEP -pattern_type glob -i 'OUTDIR/*.jpg'
import bpy, sys, re, json, ast, os
src = open('/tmp/pcr.py').read(); ns = {'bpy': bpy, 're': re, 'json': json}
for n in ast.parse(src).body:
    if isinstance(n, ast.FunctionDef) and n.name in ('shot_key', 'cast_owner', 'shot_camera', 'setup'): exec(compile(ast.Module([n], []), 'x', 'exec'), ns)
a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; OUT, step, (k, n) = a[0], int(a[2]), map(int, a[3].split('/'))
sc = bpy.context.scene; r = sc.render; c = sc.cycles; links = [(x, list(x.objects)) for x in bpy.data.collections if x.name in ('LL_chr_cards', 'LL_chr_only', 'LL_twins')]
r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, int(os.environ.get('PCT', 20)); c.samples = int(os.environ.get('SPP', 2)); c.use_denoising = True; r.use_persistent_data = True
r.use_motion_blur = False; r.threads_mode = 'FIXED'; r.threads = int(os.environ.get('THR', 2)); r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 92
c.max_bounces = int(os.environ.get('BNC', 1)); c.diffuse_bounces = min(1, c.max_bounces); sc.world.cycles.sampling_method = 'MANUAL'; sc.world.cycles.sample_map_resolution = 256      # movement check, not a light check: 4x faster
os.makedirs(OUT, exist_ok=True); i = 0
for q in a[1].split(','):
    s, f0, f1 = q.split(':'); f0, f1 = int(f0), int(f1); ns['setup'](ns['cast_owner'](s, f0), links)
    for f in range(f0, f1, step):
        i += 1
        if i % n != k % n: continue
        if os.path.exists(f'{OUT}/f{f:04d}.jpg'): continue
        sc.frame_set(f); sc.camera, _ = ns['shot_camera'](s, f); r.filepath = f'{OUT}/f{f:04d}.jpg'; bpy.ops.render.render(write_still=True)
print('PREVIEW_OK')
