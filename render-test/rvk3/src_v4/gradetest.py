import bpy, sys, json
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; shots=a[1:]
sc=bpy.context.scene; SH=json.loads(sc['shots']); vl=bpy.context.view_layer
sc.cycles.samples=12; sc.cycles.device='CPU'; sc.render.resolution_percentage=20; sc.render.image_settings.file_format='JPEG'
for n in shots:
    for lc in vl.layer_collection.children:
        if lc.name.startswith('CHR_'): lc.exclude=(lc.name!='CHR_'+n)
        if lc.name.startswith('SHC_'): lc.exclude=(lc.name!='SHC_'+n)
    for lc in vl.layer_collection.children:
        if lc.name=='CHR_'+n:
            for c in lc.children: c.exclude=False
    sc.camera=bpy.data.objects['cam_'+n]; f0,f1=SH[n]; sc.frame_set((f0+f1)//2)
    for tag,(vt,lk) in {'agx':('AgX','AgX - Punchy'),'std':('Standard','Medium High Contrast')}.items():
        sc.view_settings.view_transform=vt; sc.view_settings.look=lk
        sc.render.filepath=f'{out}/{n}_{tag}.jpg'; bpy.ops.render.render(write_still=True); print('GT',n,tag,flush=True)
