# PC GPU full-video render with the style layer (London, round 22 look). Resume-safe: existing frames are skipped.
#   blender.exe -b ldn3.blend --python pcrender_style.py -- OUTDIR [SHOT ...]      (run from render-test/style1 copy; blend path absolute)
# Frame by frame: frame_set(f) then shot_setup(shot), so per-frame placements (spark, camera-relative cards) follow the camera.
import bpy, sys, os, json, time
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; only=a[1:]
HERE=os.path.dirname(os.path.abspath(__file__)); os.environ['NXST']=HERE
sc=bpy.context.scene
prefs=bpy.context.preferences.addons['cycles'].preferences
for t in ('OPTIX','CUDA'):
    try:
        prefs.compute_device_type=t; prefs.get_devices(); [setattr(d,'use',(d.type==t) or os.environ.get('HYBRID')=='1') for d in prefs.devices]; break   # Dec 2: GPU only; enabling every device added the i7 CPU as a render device and capped the 3070 at 15-20 % (0.48 s/sample)
    except Exception: pass
sc.cycles.device='GPU'; sc.cycles.samples=int(os.environ.get('SPP','48')); sc.render.resolution_percentage=int(os.environ.get('PCT','100')); sc.cycles.use_denoising=True
sc.cycles.adaptive_threshold=float(os.environ.get('ATHR','0.02')); sc.cycles.use_animated_seed=True
# speed (Dec 2): at 26.5 s/f the GPU sat idle; the time went to the CPU compositor (~half) and a full Cycles scene re-sync every frame.
#   PERSIST=1 keeps Cycles scene data between frames; COMPDEV=GPU runs the compositor on the GPU (Blender 4.2 final-render GPU compositor).
sc.render.use_persistent_data=os.environ.get('PERSIST','0')=='1'
# Dec 2: the blend's denoiser is OpenImageDenoise, prefilter ACCURATE (albedo + normal); by default it ran on the i7 (6 threads busy while the 3070 idled).
#   DENOISEGPU=1 runs the SAME OIDN denoise on the 3070 (no change of denoiser, inputs or prefilter).
if os.environ.get('DENOISEGPU')=='1':
    try: sc.cycles.denoising_use_gpu=True
    except Exception as e: print('DENOISEGPU not set',e,flush=True)
if os.environ.get('COMPDEV'):
    try: sc.render.compositor_device=os.environ['COMPDEV']; sc.render.compositor_precision=os.environ.get('COMPPREC','FULL')
    except Exception as e: print('COMPDEV not set',e,flush=True)
print('DEVICES',[(d.name,d.type,d.use) for d in prefs.devices],flush=True); print('SPEED persist',sc.render.use_persistent_data,'denoiser',sc.cycles.denoiser,sc.cycles.denoising_prefilter,'denoise_gpu',getattr(sc.cycles,'denoising_use_gpu','?'),'compdev',getattr(sc.render,'compositor_device','?'),flush=True)
exec(open(os.path.join(HERE,'style_v1.py')).read())
vl=bpy.context.view_layer
SH=json.loads(sc['shots']); order=only or list(SH.keys())
print('SHOTS',{n:SH[n] for n in order},flush=True)
for n in order:
    for lc in vl.layer_collection.children:
        if lc.name.startswith(('CHR_','SHC_')): lc.exclude=(lc.name not in ('CHR_'+n,'SHC_'+n))
    for lc in vl.layer_collection.children:
        if lc.name=='CHR_'+n:
            for ch_ in lc.children: ch_.exclude=False
    sc.camera=bpy.data.objects['cam_'+n]; f0,f1=SH[n]; os.makedirs(os.path.join(out,n),exist_ok=True); t0=time.time(); k=0
    for f in range(f0,min(f1,f0+int(os.environ.get('FMAX','100000'))-1)+1):
        p=os.path.join(out,n,f'f_{f:04d}.png')
        if os.path.exists(p) and os.path.getsize(p)>1000: continue
        tf=time.time()
        sc.frame_set(f); shot_setup(n); sc.render.filepath=p; bpy.ops.render.render(write_still=True); k+=1
        if k%10==1 or os.environ.get('FTIME'): print('FRAME',n,f,round((time.time()-t0)/k,1),'s/f','this',round(time.time()-tf,1),flush=True)
    print('SHOT_DONE',n,f0,f1,round(time.time()-t0,1),flush=True)
print('ALL_DONE',flush=True)
