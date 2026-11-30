import bpy, sys, os
sys.path.insert(0,'/root/ldn/style'); 
a=sys.argv[sys.argv.index('--')+1:]; _ARGS=list(a); out=a[0]; os.makedirs(out,exist_ok=True)
sc=bpy.context.scene; sc.cycles.device='CPU'; sc.cycles.samples=int(os.environ.get('SPP','24')); sc.render.resolution_percentage=int(os.environ.get('PCT','35'))
sc.cycles.use_denoising=True
exec(open('/root/ldn/style/style_v1.py').read())
vl=bpy.context.view_layer
for t in _ARGS[1:]:
    n,f=t.split(':'); f=int(f)
    for lc in vl.layer_collection.children:
        if lc.name.startswith(('CHR_','SHC_')): lc.exclude=(lc.name not in ('CHR_'+n,'SHC_'+n))
    for lc in vl.layer_collection.children:
        if lc.name=='CHR_'+n:
            for ch_ in lc.children: ch_.exclude=False
    sc.camera=bpy.data.objects['cam_'+n]; sc.frame_set(f); shot_setup(n)
    sc.render.filepath=os.path.join(_ARGS[0],f'st_{n}_{f:04d}.png'); bpy.ops.render.render(write_still=True); print('TEST_DONE',n,f,flush=True)
