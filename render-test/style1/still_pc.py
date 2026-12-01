# PC GPU style stills: blender.exe -b ldn3.blend --python still_pc.py -- OUTDIR SHOT:FRAME ...   (run from this folder)
import bpy, sys, os
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; os.makedirs(out,exist_ok=True); _ARGS=list(a)
HERE=os.path.dirname(os.path.abspath(__file__)); os.environ['NXST']=HERE
sc=bpy.context.scene
prefs=bpy.context.preferences.addons['cycles'].preferences
for t in ('OPTIX','CUDA'):
    try:
        prefs.compute_device_type=t; prefs.get_devices(); [setattr(d,'use',True) for d in prefs.devices]; break
    except Exception: pass
sc.cycles.device='GPU'; sc.cycles.samples=int(os.environ.get('SPP','64')); sc.render.resolution_percentage=int(os.environ.get('PCT','100')); sc.cycles.use_denoising=True; sc.cycles.seed=int(os.environ.get('SEED','0'))
sc.cycles.adaptive_threshold=float(os.environ.get('ATHR','0.03'))   # round 11: the blend's 0.03 stopped sampling early, so more SPP never lowered seed-pair grain (row 27)
exec(open(os.path.join(HERE,'style_v1.py')).read())
vl=bpy.context.view_layer
for t in _ARGS[1:]:
    n,f=t.split(':'); f=int(f)
    for lc in vl.layer_collection.children:
        if lc.name.startswith(('CHR_','SHC_')): lc.exclude=(lc.name not in ('CHR_'+n,'SHC_'+n))
    for lc in vl.layer_collection.children:
        if lc.name=='CHR_'+n:
            for ch_ in lc.children: ch_.exclude=False
    sc.camera=bpy.data.objects['cam_'+n]; sc.frame_set(f); shot_setup(n)
    sc.render.filepath=os.path.join(out,f'st_{n}_{f:04d}.png'); bpy.ops.render.render(write_still=True); print('TEST_DONE',n,f,flush=True)
