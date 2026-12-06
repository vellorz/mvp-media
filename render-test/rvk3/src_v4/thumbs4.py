import bpy, sys, json, os
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; only=a[1:]
sc=bpy.context.scene; SH=json.loads(sc['shots']); vl=bpy.context.view_layer
sc.render.engine='CYCLES'; sc.cycles.samples=4; sc.cycles.use_denoising=False; sc.cycles.device='CPU'
sc.render.resolution_percentage=15; sc.render.use_compositing=False; sc.render.image_settings.file_format='JPEG'
for n,(f0,f1) in SH.items():
    if only and n not in only: continue
    for lc in vl.layer_collection.children:
        if lc.name.startswith('CHR_'): lc.exclude=(lc.name!='CHR_'+n)
        if lc.name.startswith('SHC_'): lc.exclude=(lc.name!='SHC_'+n)
    for lc in vl.layer_collection.children:
        if lc.name=='CHR_'+n:
            for c in lc.children: c.exclude=False
    sc.camera=bpy.data.objects['cam_'+n]
    for f in (f0+4,(f0+f1)//2,f1-8):
        sc.frame_set(f); sc.render.filepath=f'{out}/{n}_{f:04d}.jpg'; bpy.ops.render.render(write_still=True); print('THUMB',n,f,flush=True)
