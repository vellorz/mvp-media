# keyframe stills for generator tests: blender -b X.blend -P keyframes.py -- OUTDIR "S06:306,333,350,366;S04:179,195,209" [W H SPP]
# v2 (AY.24): KFFIX=1 (default) runs kfframe.fix per still (lead head into Rick's .35/.65 slot when cut at an edge); log KFFIX lines.
import bpy, sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
a = sys.argv[sys.argv.index('--') + 1:]; out, spec = a[0], a[1]
W, H, SPP = (int(a[2]), int(a[3]), int(a[4])) if len(a) > 4 else (544, 960, 16)
FIX = os.environ.get('KFFIX', '1') == '1'; DRY = os.environ.get('KFDRY', '0') == '1'
sc = bpy.context.scene; r = sc.render; O = bpy.data.objects
r.resolution_x, r.resolution_y, r.resolution_percentage = W, H, 100
sc.cycles.samples = SPP; sc.cycles.use_denoising = True; sc.cycles.device = 'CPU'; r.use_motion_blur = False
r.image_settings.file_format = 'PNG'
if FIX: from kfframe import fix, restore, commit
def heads(S):
    return [(o.name, O[o.name + '_hp']) for o in O if re.match(S + r'_[^_]+$', o.name) and (o.name + '_hp') in O and not o.hide_render]
for part in spec.split(';'):
    S, fs = part.split(':'); cam = O['cam_' + S]; sc.camera = cam
    for f in map(int, fs.split(',')):
        sc.frame_set(f); d = fix(sc, cam, heads(S), f) if FIX else None
        if d: commit(cam, d); sc.frame_set(f); print('KFFIX', S, f, {k: v for k, v in d.items() if k in ('lead', 'x0', 'x1', 'yaw_deg')}, flush=True)
        if not DRY: r.filepath = f'{out}/{S}_{f:04d}.png'; bpy.ops.render.render(write_still=True)
        if FIX: restore(cam, d)
        print('KF', S, f, flush=True)
print('KF_OK')
