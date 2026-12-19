# Sets research v2: soften scanned set textures (downsample big images DIV x), soften bump; never touch character/card/held collections.
import bpy,os
DIV=int(os.environ.get('DIV','4')); B=float(os.environ.get('BUMPK','0.5'))
chr_objs=set()
for c in bpy.data.collections:
    if c.name.startswith(('CHR_','SHC_','HELD','LL_chr')): chr_objs.update(c.all_objects)
chr_mats=set(s.material for o in chr_objs for s in getattr(o,'material_slots',[]) if s.material)
imgs=set(); nb=0
for m in bpy.data.materials:
    if m in chr_mats or not m.use_nodes: continue
    for nd in m.node_tree.nodes:
        if nd.type=='TEX_IMAGE' and nd.image and min(nd.image.size)>=1024: imgs.add(nd.image)
        if nd.type in ('BUMP','NORMAL_MAP'): nd.inputs['Strength'].default_value*=B; nb+=1
for im in imgs:
    w,h=im.size; im.scale(max(64,w//DIV),max(64,h//DIV))
print('TEXSOFT images',len(imgs),'bumps',nb,'chr mats skipped',len(chr_mats),flush=True)
