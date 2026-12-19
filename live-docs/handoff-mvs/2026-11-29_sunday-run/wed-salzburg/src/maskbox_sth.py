# r22: exact visible-silhouette boxes per character from an object-index mask render (Lyon mask-box idea).
# blender -b sth.blend -P maskbox_sth.py -- OUTDIR S01:8,S02:160,...   -> OUTDIR/<shot>_<frame>.png (value = 20+i) + OUTDIR/maskmap.json
import bpy, sys, json, os
import numpy as np
a=sys.argv[sys.argv.index('--')+1:]; OUT=a[0]; jobs=[(x.split(':')[0],int(x.split(':')[1])) for x in a[1].split(',')]
os.makedirs(OUT,exist_ok=True)
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=1; sc.cycles.use_denoising=False
sc.cycles.max_bounces=0; sc.render.resolution_percentage=50; sc.render.film_transparent=False
sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'; sc.view_settings.exposure=0; sc.view_settings.gamma=1
sc.display_settings.display_device='sRGB'; sc.sequencer_colorspace_settings.name='sRGB'
sc.render.image_settings.file_format='OPEN_EXR'; sc.render.image_settings.color_mode='RGB'; sc.render.image_settings.color_depth='32'
sc.render.use_compositing=True; sc.render.use_sequencer=False
vl=bpy.context.view_layer; vl.use_pass_object_index=True
sc.use_nodes=True; nt=sc.node_tree; nt.nodes.clear()
rl=nt.nodes.new('CompositorNodeRLayers'); dv=nt.nodes.new('CompositorNodeMath'); dv.operation='DIVIDE'; dv.inputs[1].default_value=1.0
cp=nt.nodes.new('CompositorNodeComposite'); nt.links.new(rl.outputs['IndexOB'],dv.inputs[0]); nt.links.new(dv.outputs[0],cp.inputs['Image'])
for o in bpy.data.objects:
    if hasattr(o,'pass_index'): o.pass_index=0
MAP={}; BX={}
for n,f in jobs:
    sc.frame_set(f); sc.camera=bpy.data.objects['cam_'+n]
    for o in bpy.data.objects: o.pass_index=0
    insts=sorted({o.name.split('_')[0]+'_'+o.name.split('_')[1] for o in bpy.data.objects if o.name.startswith(n+'_') and o.name.endswith('_head')})
    mp={}
    for i,ins in enumerate(insts):
        for o in bpy.data.objects:
            if o.type=='MESH' and o.name.startswith(ins+'_') and not o.name.endswith('_SHW') and not o.get('chr_shw') and not o.name.endswith('_shadow'):
                t_=o.name[len(ins)+1:]; b_=20+3*i   # r23: lookcheck_mask ids (London dkaisr): 20+3k limbs, 21+3k torso, 22+3k head/hair/hat
                o.pass_index=b_ if ('blegs' in t_ or t_.startswith('arm') or t_.startswith('ap')) else (b_+1 if (t_.startswith('body') or t_.startswith('btop')) else b_+2)
        mp[ins.split('_')[1]]=20+3*i
    for o in bpy.data.objects:   # r25 (row 16 fg_mask_id, a76lkz 9466151): the defocused foreground occluder gets id 5
        if o.type=='MESH' and o.name.startswith(n+'_fg_'): o.pass_index=5
    MAP[f'{n}_{f:04d}']=mp
    sc.render.filepath=f'{OUT}/{n}_{f:04d}.exr'; bpy.ops.render.render(write_still=True); im=bpy.data.images.load(sc.render.filepath); w_,h_=im.size; px=np.array(im.pixels[:],dtype=np.float32).reshape(h_,w_,4)[::-1,:,0]; bpy.data.images.remove(im)
    ix=np.round(px).astype(int); bx={}
    for nm,v in mp.items():
        ys,xs=np.nonzero((ix>=v)&(ix<=v+2))
        lys,lxs=np.nonzero(ix==v)   # limbs; legs counted below the leg card top further down
        if len(xs)<50: continue
        bx[nm]=dict(box=[round(xs.min()/w_,4),round(ys.min()/h_,4),round((xs.max()+1)/w_,4),round((ys.max()+1)/h_,4)],area=round(len(xs)/(w_*h_),5),legs_px=int(len(lxs)),legs_rows=[round(lys.min()/h_,4),round((lys.max()+1)/h_,4)] if len(lys) else None)
    # r23b: legs-only pass (leg cards get 100+k, everything else 0, all still occluding) = the visible leg area per character
    _sv={o.name:o.pass_index for o in bpy.data.objects if o.pass_index}
    for o in bpy.data.objects: o.pass_index=0
    for i,ins in enumerate(insts):
        for o in bpy.data.objects:
            if o.type=='MESH' and o.name.startswith(ins+'_') and 'blegs' in o.name and not o.name.endswith('_SHW') and not o.get('chr_shw'): o.pass_index=100+i
    _lp=f'{OUT}/{n}_{f:04d}_legs.exr'; sc.render.filepath=_lp; bpy.ops.render.render(write_still=True); im=bpy.data.images.load(_lp); lx=np.round(np.array(im.pixels[:],dtype=np.float32).reshape(h_,w_,4)[::-1,:,0]).astype(int); bpy.data.images.remove(im)
    for nm_,c_ in bx.items(): c_['legs_px']=int((lx==100+[ins.split('_')[1] for ins in insts].index(nm_)).sum())
    for k_,v_ in _sv.items(): bpy.data.objects[k_].pass_index=v_
    from bpy_extras.object_utils import world_to_camera_view as w2c
    from mathutils import Vector
    for i,ins in enumerate(insts):
        nm=ins.split('_')[1]
        if nm not in bx: continue
        lg=[o for o in bpy.data.objects if o.type=='MESH' and o.name.startswith(ins+'_') and 'blegs' in o.name and not o.hide_render and not o.get('chr_shw')]
        ys_=[1-w2c(sc,sc.camera,o.matrix_world@Vector(c)).y for o in lg for c in o.bound_box]
        if ys_:
            bx[nm]['legs_card']=[round(max(0,min(ys_)),4),round(min(1,max(ys_)),4)]; v=mp[nm]; yt=int(min(ys_)*h_)
            lys,lxs=np.nonzero(ix[yt:]==v); bx[nm]['legs_rows']=[round((lys.min()+yt)/h_,4),round((lys.max()+1+yt)/h_,4)] if len(lys) else None
    np.save(f'{OUT}/{n}_{f:04d}_ids.npy',ix.astype(np.int16)); bx['_ids']=f'{OUT}/{n}_{f:04d}_ids.npy'
    BX[f'{n}_{f:04d}']=bx; print('MASK',n,f,{k:v['box'] for k,v in bx.items() if k!='_ids'},flush=True)
json.dump(BX,open(f'{OUT}/maskbox.json','w'),indent=1); json.dump(MAP,open(f'{OUT}/maskmap.json','w'),indent=1)
