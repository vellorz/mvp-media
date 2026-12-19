# fast motion preview (kineticcheck / eye pass of motion only): Workbench, textured, per-shot camera + CHR_/SHC_ like pcrender.
# blender -b sth.blend -P preview_wb.py -- OUTDIR PCT [STEP]
import bpy, sys, json, os
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; pct=int(a[1]); step=int(a[2]) if len(a)>2 else 1; os.makedirs(out,exist_ok=True)
sc=bpy.context.scene; SH=json.loads(sc['shots']); vl=bpy.context.view_layer
sc.render.engine='CYCLES'; sc.cycles.samples=int(os.environ.get('SPP','3')); sc.cycles.use_denoising=True; sc.cycles.max_bounces=2; sc.cycles.diffuse_bounces=1; sc.cycles.use_adaptive_sampling=False   # no GL in the cloud: low-sample Cycles stands in for Workbench
sc.render.resolution_percentage=pct; sc.render.image_settings.file_format='JPEG'; sc.render.film_transparent=False
names=list(SH); cut={}
for i,n in enumerate(names):   # hard cut at the midpoint of each overlap (dissolves come in post)
    s,e=SH[n]; s2=SH[names[i+1]][0] if i+1<len(names) else e+1; cut[n]=(s if i==0 else cut[names[i-1]][1]+1, (s2+e)//2 if i+1<len(names) else e)
for n in names:
    for lc in vl.layer_collection.children:
        if lc.name.startswith('CHR_'): lc.exclude=(lc.name!='CHR_'+n)
        if lc.name.startswith('SHC_'): lc.exclude=(lc.name!='SHC_'+n)
    sc.camera=bpy.data.objects['cam_'+n]; f0,f1=cut[n]
    for f in range(f0,f1+1,step):
        sc.frame_set(f); sc.render.filepath=f'{out}/f_{f:04d}.jpg'; bpy.ops.render.render(write_still=True)
    print('PREV',n,f0,f1,flush=True)
print('PREV_DONE')
