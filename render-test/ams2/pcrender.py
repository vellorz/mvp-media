# ams2 (round 18 restyle): render all shots on the PC GPU, resume-safe, with EXACTLY the style-frame setup of stills_ams.py
# (named compositor dilate sizes scaled to the render size, 24 spp + denoise, S06 64 spp, per-shot CHR_/SHC_ collections, seed 0).
# blender.exe -b ams.blend --python pcrender.py -- OUTDIR [shot ...]
import bpy, sys, json, os, time
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; only=a[1:]
pr=bpy.context.preferences.addons['cycles'].preferences
for dev in ('OPTIX','CUDA'):
    try:
        pr.compute_device_type=dev; pr.get_devices()
        if any(d.type==dev for d in pr.devices): break
    except Exception: pass
for d in pr.devices: d.use=(d.type==pr.compute_device_type)
sc=bpy.context.scene; sc.cycles.device='GPU'
PCT=100; sc.render.resolution_percentage=PCT; sc.cycles.use_denoising=True; sc.cycles.denoiser='OPENIMAGEDENOISE'; sc.cycles.seed=0
sc.cycles.denoising_use_gpu=os.environ.get('DENOISEGPU','1')=='1'   # London r22: OIDN ran on the CPU while the 3070 idled; GPU OIDN differs only in float rounding
sc.render.compositor_device=os.environ.get('COMPDEV','CPU'); sc.render.compositor_precision='FULL'   # GPU only after an A/B on pctest frames (mean <= 0.3, p99.9 <= 12 of 255)
sc.render.use_persistent_data=os.environ.get('PERSIST','1')=='1'   # London r22 speed set (26.5 -> 7.1 s/f, mean diff 0.05/255)
print('SPEED persist',sc.render.use_persistent_data,'denoise_gpu',sc.cycles.denoising_use_gpu,'compositor',sc.render.compositor_device,flush=True)
for _n in sc.node_tree.nodes:   # identical to stills_ams.py
    if _n.type=='DILATEERODE': _v={'SHDIL':8,'EVDIL':1,'LITERO':-6,'SEAMERO':-2,'OPENE':-2,'OPEND':2,'FXDIL':4,'ZDIL':18,'DITHDIL':16,'DTOE':-2,'DTOD':2,'DTCD':2,'DTCE':-2}.get(_n.name,3); _n.distance=(1 if _v>0 else -1)*max(1,round(abs(_v)*PCT/100))
    if _n.name=='SHTR': _n.inputs['X'].default_value=round(7*PCT/100)
    if _n.name=='LITTR': _n.inputs['X'].default_value=max(1,round(2*PCT/100))
SPP={'S06':64}

# Stockholm sth2 lesson: light-linking collections that hold every shot's cards pull ALL materials into the depsgraph
# (Cycles loaded every texture, 11.7 GB on the 8 GB 3070). Rebuild each LL_ collection per shot with only that shot's cards.
def _shotobjs(c):
    s=set(c.all_objects)
    return s
_CH=[c for c in bpy.data.collections if c.name.startswith(('CHR_','SHC_'))]
_ANY=set().union(*[_shotobjs(c) for c in _CH]) if _CH else set()
_LL={c.name:list(c.objects) for c in bpy.data.collections if c.name.startswith('LL_')}
_LS={(c.name,o.name):co.light_linking.link_state for c in bpy.data.collections if c.name.startswith('LL_') for o,co in zip(c.objects,c.collection_objects)}   # re-linking resets INCLUDE/EXCLUDE: restore it
def ll_shot(n):
    keep=set()
    for c in _CH:
        if c.name in ('CHR_'+n,'SHC_'+n): keep|=_shotobjs(c)
    for cn,objs in _LL.items():
        c=bpy.data.collections[cn]; cur=set(c.objects)
        for o in objs:
            want=(o not in _ANY) or (o in keep)
            if want and o not in cur:
                c.objects.link(o)
                for o2,co in zip(c.objects,c.collection_objects):
                    if o2==o: co.light_linking.link_state=_LS[(cn,o.name)]
            if not want and o in cur: c.objects.unlink(o)
    print('LLSHOT',n,{cn:len(bpy.data.collections[cn].objects) for cn in _LL},flush=True)
print('DEVICE',pr.compute_device_type,[d.name for d in pr.devices if d.use],flush=True)
SH=json.loads(sc['shots']); vl=bpy.context.view_layer
order=only or list(SH.keys())
sc.render.use_overwrite=False; sc.render.use_placeholder=True
for n in order:
    for lc in vl.layer_collection.children:
        if lc.name.startswith(('CHR_','SHC_')): lc.exclude=(lc.name not in ('CHR_'+n,'SHC_'+n))
    ll_shot(n)
    sc.cycles.samples=SPP.get(n,24)
    f0,f1=SH[n]; sc.camera=bpy.data.objects['cam_'+n]; sc.frame_start=f0; sc.frame_end=f1
    os.makedirs(f'{out}/{n}',exist_ok=True)
    sc.render.filepath=f'{out}/{n}/f_'; t=time.time()
    bpy.ops.render.render(animation=True)
    print('SHOT_DONE',n,f0,f1,round(time.time()-t,1),flush=True)
print('ALL_DONE',flush=True)
