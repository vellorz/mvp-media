# GPU alpha check (rule 203): render single test frames on the GPU before the full run.
# blender.exe -b cc.blend --python pctest.py -- OUTDIR S03:330 S16:1660 ...   -> OUTDIR/test_<shot>_<frame>.png
import bpy, sys, json, os
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; os.makedirs(out,exist_ok=True)
pr=bpy.context.preferences.addons['cycles'].preferences
for dev in ('OPTIX','CUDA'):
    try:
        pr.compute_device_type=dev; pr.get_devices()
        if any(d.type==dev for d in pr.devices): break
    except Exception: pass
for d in pr.devices: d.use=(d.type==pr.compute_device_type)
sc=bpy.context.scene; sc.cycles.device='GPU'
if pr.compute_device_type=='OPTIX': sc.cycles.denoiser='OPTIX'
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
    sc.render.filepath=os.path.join(out,f'test_{n}_{f:04d}.png'); bpy.ops.render.render(write_still=True)
    print('TEST_DONE',n,f,flush=True)
