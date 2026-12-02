# GPU alpha check (rule 203): render single test frames on the GPU before the full run.
# blender.exe -b cc.blend --python pctest.py -- OUTDIR S03:330 S16:1660 ...   -> OUTDIR/test_<shot>_<frame>.png
import bpy, sys, json, os, time
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; os.makedirs(out,exist_ok=True)
pr=bpy.context.preferences.addons['cycles'].preferences
for dev in ('OPTIX','CUDA'):
    try:
        pr.compute_device_type=dev; pr.get_devices()
        if any(d.type==dev for d in pr.devices): break
    except Exception: pass
for d in pr.devices: d.use=(d.type==pr.compute_device_type)
sc=bpy.context.scene; sc.cycles.device='GPU'
# sth2c: no OPTIX denoiser override; the blend's OIDN (the look the style rounds were judged on) stays
# Cape Cod cc1: the blend carries cloud-CPU speed settings (4 spp); on the GPU restore the BF quality settings
sc.cycles.samples=16; sc.cycles.max_bounces=4; sc.cycles.diffuse_bounces=2; sc.cycles.transparent_max_bounces=16   # sth2: 16 spp (stills grain at 12 spp failed row 27 in S08)
# sth2b (PC test: out of GPU memory, 11.7 GB on 8 GB): the light-linking collections (LL_*) hold every character card of every shot; Cycles syncs
# every material in the depsgraph, so ALL 2274 textures loaded in each shot. Per shot, keep only that shot's cards/twins in the LL collections.
_LLF={}
for _cn in ('LL_chr_cards','LL_chr_only','LL_twins'):
    _c=bpy.data.collections.get(_cn)
    if _c: _LLF[_cn]=list(_c.objects)
def ll_for(n):
    keep=set()
    for _cn in ('CHR_'+n,'SHC_'+n):
        _c=bpy.data.collections.get(_cn)
        if _c: keep.update(_c.all_objects)
    for _cn,_objs in _LLF.items():
        _c=bpy.data.collections[_cn]
        for o in list(_c.objects): _c.objects.unlink(o)
        for o in _objs:
            if o in keep: _c.objects.link(o)
        if _cn!='LL_chr_only':
            for k in _c.collection_objects: k.light_linking.link_state='EXCLUDE'
    print('LL_SHOT',n,len(bpy.data.collections['LL_chr_cards'].objects),flush=True)
# sth2c speed (Dec 2, London N-015 / shared-rig/PC_SPEED_SETTINGS.md): keep the blend's own denoiser (OIDN, same prefilter as the style
# stills) but run it on the 3070, run the compositor on the GPU (FULL precision), keep Cycles data between frames. FAST=0 = the old path.
FAST=os.environ.get('FAST','1')=='1'
def speed(on):
    try: sc.cycles.denoising_use_gpu=on
    except Exception as e: print('DENOISEGPU not set',e,flush=True)
    try:
        sc.render.compositor_device='GPU' if on else 'CPU'; sc.render.compositor_precision='FULL'
    except Exception as e: print('COMPDEV not set',e,flush=True)
    sc.render.use_persistent_data=on
    print('SPEED',on,'denoiser',sc.cycles.denoiser,getattr(sc.cycles,'denoising_prefilter','?'),flush=True)
print('DEVICE',pr.compute_device_type,[d.name for d in pr.devices if d.use],flush=True)
vl=bpy.context.view_layer; sc.render.resolution_percentage=100
for t in a[1:]:
    n,f=t.split(':'); f=int(f)
    for lc in vl.layer_collection.children:
        if lc.name.startswith('CHR_'): lc.exclude=(lc.name!='CHR_'+n)
        if lc.name.startswith('SHC_'): lc.exclude=(lc.name!='SHC_'+n)   # sth2b: other shots' shadow twins out too
    for lc in vl.layer_collection.children:   # cc r2: re-enable shared dressing (R_1741, R_today); excluding a parent leaves its children flagged excluded, so shared sets vanished in every shot after the first
        if lc.name=='CHR_'+n:
            for ch_ in lc.children: ch_.exclude=False
    ll_for(n)
    sc.camera=bpy.data.objects['cam_'+n]; sc.frame_set(f)
    res={}
    for tag,on in (('base',False),('fast',True)):
        speed(on); p=os.path.join(out,f'test_{n}_{f:04d}'+('' if on else '_base')+'.png'); sc.render.filepath=p; t0=time.time()
        bpy.ops.render.render(write_still=True); res[tag]=(p,round(time.time()-t0,1))
    import numpy as np
    A=bpy.data.images.load(res['base'][0]); B=bpy.data.images.load(res['fast'][0])
    a_=np.array(A.pixels[:]); b_=np.array(B.pixels[:]); d=float(np.abs(a_-b_).mean()*255); mx=float(np.abs(a_-b_).max()*255)
    print('AB',n,f,'base_s',res['base'][1],'fast_s',res['fast'][1],'mean_diff_255',round(d,3),'max_diff_255',round(mx,1),'PASS' if d<=0.5 else 'FAIL',flush=True)
    print('TEST_DONE',n,f,flush=True)
