# PC GPU copy of pcrender_cloud.py (v4, Dec 16): same RANGES/PCT/SPP envs, Cycles on OPTIX/CUDA. FAST=1 also moves denoise+compositor to GPU.
# CLOUD copy of tegld4 render-test/rvk3/pcrender.py (rvk7r cloud takeover, owner Dec 16 03:43Z: cloud renders when the PC is off).
# Changes: CPU device (no GPU in cloud containers), FAST forced off (persistent data on CPU is fine but GPU denoise/compositor are not),
# RANGES env "S15:940-980,S16" renders only those frames of those shots (split one shot across containers). Resume-safe like the original.
# Render all shots on the PC GPU, resume-safe.  blender.exe -b cc.blend --python pcrender.py -- OUTDIR [shot ...]
# Each shot renders with only its own CHR_<shot> collection enabled (other shots' cast are excluded) and its own camera.
import bpy, sys, json, os, time, time
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; only=a[1:]
pr=bpy.context.preferences.addons['cycles'].preferences
for dev in ('OPTIX','CUDA'):
    try:
        pr.compute_device_type=dev; pr.get_devices()
        if any(d.type==dev for d in pr.devices): break
    except Exception: pass
for d in pr.devices: d.use=(d.type==pr.compute_device_type)
sc=bpy.context.scene; sc.cycles.device='GPU' if any(d.use for d in pr.devices) else 'CPU'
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
FAST=os.environ.get('FAST','0')=='1'   # PC v4: GPU Cycles, compositor/denoise on CPU by default (GPU comp clipped skin, AU.22) so PC parts match cloud parts
def speed(on):
    try: sc.cycles.denoising_use_gpu=on
    except Exception as e: print('DENOISEGPU not set',e,flush=True)
    try:
        sc.render.compositor_device='GPU' if on else 'CPU'; sc.render.compositor_precision='FULL'
    except Exception as e: print('COMPDEV not set',e,flush=True)
    sc.render.use_persistent_data=on
    print('SPEED',on,'denoiser',sc.cycles.denoiser,getattr(sc.cycles,'denoising_prefilter','?'),flush=True)

# sth7 preview: at PCT<100 scale the compositor's pixel widths (ink, rims, r31/r32 mask closing) like stills_sth.py
PCT_=int(os.environ.get('PCT','100'))
def setink(n):
    NT=sc.node_tree
    if PCT_>=100 or not NT: return
    INK=json.loads(sc.get('inkside','{}')); IPX=json.loads(sc.get('inkpx','{}'))
    if NT.animation_data: NT.animation_data_clear()
    for k,v in IPX.items():
        nd=NT.nodes.get(k)
        if nd is None: continue
        if k in ('ink_tr','key_tr'): nd.inputs['X'].default_value=INK.get(n,1)*v*PCT_/100
        elif k in ('ink_tr10','key_tr10'): nd.inputs['X'].default_value=-INK.get(n,1)*v*PCT_/100
        else: nd.distance=(1 if v>0 else -1)*max(1,int(round(abs(v)*PCT_/100)))
    for nd in NT.nodes:
        if nd.name.startswith('r31_') and nd.bl_idname=='CompositorNodeDilateErode' and not nd.get('pct_done'):
            d=nd.distance; nd.distance=(1 if d>0 else -1 if d<0 else 0)*max(1 if d else 0,int(round(abs(d)*PCT_/100))); nd['pct_done']=1
print('DEVICE',pr.compute_device_type,[d.name for d in pr.devices if d.use],flush=True)
SH=json.loads(sc['shots']); vl=bpy.context.view_layer
order=only or list(SH.keys())
_RG={}
for _t in [x for x in os.environ.get('RANGES','').split(',') if x]:
    _n,_,_r=_t.partition(':'); _RG[_n]=tuple(int(v) for v in _r.split('-')) if _r else None
if _RG: order=[n for n in order if n in _RG] if only else list(_RG)
sc.render.use_overwrite=False; sc.render.use_placeholder=True
import glob as _g
for _p in _g.glob(os.path.join(out,'*','f_*.png')):
    if os.path.getsize(_p)==0: os.remove(_p)   # sth2: a 0-byte placeholder from a killed run would be skipped forever (our own frames only); sc.render.resolution_percentage=100
for n in order:
    for lc in vl.layer_collection.children:
        if lc.name.startswith('CHR_'): lc.exclude=(lc.name!='CHR_'+n)
        if lc.name.startswith('SHC_'): lc.exclude=(lc.name!='SHC_'+n)   # sth2b: other shots' shadow twins out too
    for lc in vl.layer_collection.children:   # cc r2: re-enable shared dressing (R_1741, R_today); excluding a parent leaves its children flagged excluded, so shared sets vanished in every shot after the first
        if lc.name=='CHR_'+n:
            for ch_ in lc.children: ch_.exclude=False
    sc.cycles.samples=32 if n=='S08' else 16   # sth2: S08 f/2 foreground occluder needs more samples under DOF
    if os.environ.get('SPP'): sc.cycles.samples=int(os.environ['SPP'])   # sth7 preview animatic
    sc.render.resolution_percentage=int(os.environ.get('PCT','100'))
    setink(n); ll_for(n); speed(False); speed(FAST)   # toggling persistence frees the previous shot's cached scene
    f0,f1=SH[n]
    if _RG.get(n): f0,f1=max(f0,_RG[n][0]),min(f1,_RG[n][1])
    sc.camera=bpy.data.objects['cam_'+n]; sc.frame_start=f0; sc.frame_end=f1
    os.makedirs(f'{out}/{n}',exist_ok=True)
    sc.render.filepath=f'{out}/{n}/f_'; t=time.time()
    bpy.ops.render.render(animation=True)
    print('SHOT_DONE',n,f0,f1,round(time.time()-t,1),flush=True)
print('ALL_DONE',flush=True)
