# usage: python still.py BLEND OUTPNG SHOT FRAME PCT SPP [PASS.py ...]
import bpy, sys, json, os, runpy, time
a=sys.argv[1:]; blend,out,n,fr,pct,spp=a[0],a[1],a[2],int(a[3]),int(a[4]),int(a[5]); passes=a[6:]
bpy.ops.wm.open_mainfile(filepath=blend)
sc=bpy.context.scene; vl=bpy.context.view_layer
for p in passes: runpy.run_path(p, run_name='__main__')
_LLF={cn:list(bpy.data.collections[cn].objects) for cn in ('LL_chr_cards','LL_chr_only','LL_twins') if bpy.data.collections.get(cn)}
keep=set()
for cn in ('CHR_'+n,'SHC_'+n):
    c=bpy.data.collections.get(cn)
    if c: keep.update(c.all_objects)
for cn,objs in _LLF.items():
    c=bpy.data.collections[cn]
    for o in list(c.objects): c.objects.unlink(o)
    for o in objs:
        if o in keep: c.objects.link(o)
    if cn!='LL_chr_only':
        for k in c.collection_objects: k.light_linking.link_state='EXCLUDE'
for lc in vl.layer_collection.children:
    if lc.name.startswith('CHR_'): lc.exclude=(lc.name!='CHR_'+n)
    if lc.name.startswith('SHC_'): lc.exclude=(lc.name!='SHC_'+n)
for lc in vl.layer_collection.children:
    if lc.name=='CHR_'+n:
        for ch in lc.children: ch.exclude=False
sc.cycles.device='CPU'; sc.cycles.samples=spp; sc.render.resolution_percentage=pct
sc.camera=bpy.data.objects['cam_'+n]; sc.frame_set(fr)
# compositor pixel widths assume 100 %; scale like stills7 setink
NT=sc.node_tree
if pct<100 and NT:
    INK=json.loads(sc.get('inkside','{}')); IPX=json.loads(sc.get('inkpx','{}'))
    if NT.animation_data: NT.animation_data_clear()
    for k,v in IPX.items():
        nd=NT.nodes.get(k)
        if nd is None: continue
        if k in ('ink_tr','key_tr'): nd.inputs['X'].default_value=INK.get(n,1)*v*pct/100
        elif k in ('ink_tr10','key_tr10'): nd.inputs['X'].default_value=-INK.get(n,1)*v*pct/100
        else: nd.distance=(1 if v>0 else -1)*max(1,int(round(abs(v)*pct/100)))
sc.render.filepath=out; t=time.time()
bpy.ops.render.render(write_still=True)
if os.environ.get('SHADOWDIFF'):
    # second render with the shadow twins hidden: on - off = the characters' cast shadows only (lightonchar_check)
    # twins' hide_render is keyframed by the turn chain (re-evaluated at render), so hide the twin collections and
    # strip the twins' own visibility from shadow rays instead
    for c in bpy.data.collections:
        if c.name.startswith('SHC_'): c.hide_render = True
    for o in bpy.data.objects:
        if o.name.endswith('_SHW'): o.visible_shadow = False; o.hide_render = True
    sc.render.filepath = os.environ['SHADOWDIFF']; bpy.ops.render.render(write_still=True)
if os.environ.get('PROBE'):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lightonchar_check as LC
    LC.probe(n, [fr], os.environ['PROBE'])
print('STILL_DONE',out,round(time.time()-t,1),flush=True)
