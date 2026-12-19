# quick shot stills: blender -b bcn.blend -P stills_bcn.py -- OUTDIR PCT [frames as shot:f,...]
import bpy, sys, json, os
a=sys.argv[sys.argv.index('--')+1:]; OUT=a[0]; PCT=int(a[1]); os.makedirs(OUT,exist_ok=True)
sc=bpy.context.scene; SH=json.loads(sc['shots']); sc.render.resolution_percentage=PCT; sc.cycles.samples=12; sc.cycles.seed=int(os.environ.get('SEED','0'))
INK=json.loads(sc.get('inkside','{}')); ISC=json.loads(sc.get('inkscale','{}'));   # rvk: per-shot shadow-side translate scale (close-ups)
 IPX=json.loads(sc.get('inkpx','{}')); IPX.update(json.loads(os.environ.get('INKPX','{}'))); NT=sc.node_tree
def setink(n):
    if not NT or not IPX: return
    if NT.animation_data: NT.animation_data_clear()   # r22: the scene keys the video's per-shot ink sides at 100 %; stills set scaled values
    for k,v in IPX.items():
        nd=NT.nodes.get(k)
        if nd is None: continue
        if k in ('ink_tr','key_tr'): nd.inputs['X'].default_value=INK.get(n,1)*v*PCT/100*(ISC.get(n,1.0) if k=='ink_tr' else 1.0)
        elif k in ('ink_tr10','key_tr10'): nd.inputs['X'].default_value=-INK.get(n,1)*v*PCT/100*(ISC.get(n,1.0) if k=='ink_tr10' else 1.0)   # r21 mirrored group
        else: nd.distance=(1 if v>0 else -1)*max(1,int(round(abs(v)*PCT/100)))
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
    setink(n); sc.frame_set(f); sc.render.filepath=f'{OUT}/{n}_{f:04d}.png'; bpy.ops.render.render(write_still=True); print('STILL',n,f,flush=True)
