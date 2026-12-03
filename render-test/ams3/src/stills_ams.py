# quick shot stills: blender -b bcn.blend -P stills_bcn.py -- OUTDIR PCT [frames as shot:f,...]
import bpy, sys, json, os
a=sys.argv[sys.argv.index('--')+1:]; OUT=a[0]; PCT=int(a[1]); os.makedirs(OUT,exist_ok=True)
sc=bpy.context.scene; SH=json.loads(sc['shots']); sc.render.resolution_percentage=PCT; sc.cycles.samples=int(os.environ.get('SPP','24')); sc.cycles.use_denoising=True   # r5: match the PC render (24 spp + denoise, row 27 grain)
for _n in sc.node_tree.nodes:
    if _n.type=='DILATEERODE': _v={'SHDIL':8,'EVDIL':1,'LITERO':-6,'SEAMERO':-2,'OPENE':-2,'OPEND':2,'FXDIL':4,'ZDIL':18,'DITHDIL':16,'DTOE':-2,'DTOD':2,'DTCD':2,'DTCE':-2}.get(_n.name,3); _n.distance=(1 if _v>0 else -1)*max(1,round(abs(_v)*PCT/100))
    if _n.name=='SHTR': _n.inputs['X'].default_value=round(7*PCT/100)
    if _n.name=='LITTR': _n.inputs['X'].default_value=max(1,round(2*PCT/100))
sc.cycles.seed=int(os.environ.get('SEED','0'))
jobs=[]
if len(a)>2: jobs=[(x.split(':')[0],int(x.split(':')[1])) for x in a[2].split(',')]
else:
    for n,(s,e) in SH.items(): jobs+= [(n,int(s+(e-s)*0.3)),(n,int(s+(e-s)*0.8))]
for n,f in jobs:
    sc.camera=bpy.data.objects['cam_'+n]
    for c in bpy.data.collections:
        if c.name.startswith(("CHR_","SHC_")):
            lc=[l for l in bpy.context.view_layer.layer_collection.children if l.name==c.name]
            if lc: lc[0].exclude=(c.name not in ("CHR_"+n,"SHC_"+n))
    sc.frame_set(f); sc.render.filepath=f'{OUT}/{n}_{f:04d}.png'; bpy.ops.render.render(write_still=True); print('STILL',n,f,flush=True)
