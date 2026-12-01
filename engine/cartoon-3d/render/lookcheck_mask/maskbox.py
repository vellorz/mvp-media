# Mask-render character boxes: per still, render the object-index pass (alpha-thresholded, so card cut-outs count) with
# each character's parts tagged: 20+3k = limbs/other, +1 = body/btop (torso), +2 = head/face. Boxes come from the mask pixels.
import bpy,sys,json,os,numpy as np
exec(open('/root/ldn/style/style_v1.py').read())
SRC,DST,MD=os.environ['SL_IN'],os.environ['SL_OUT'],os.environ.get('MK_DIR','/root/ldn/style/t12/mask')
d=json.load(open(SRC)); sc=bpy.context.scene
sc.render.engine='CYCLES'; sc.cycles.samples=1; sc.cycles.use_denoising=False; sc.render.use_motion_blur=False
sc.render.resolution_percentage=int(os.environ.get('MK_PCT','25'))
sc.render.image_settings.file_format='OPEN_EXR'; sc.render.image_settings.color_depth='32'
vl=bpy.context.view_layer; vl.use_pass_object_index=True
def boxof(m):
    ys,xs=np.where(m)
    if len(xs)<12: return None
    H,W=m.shape
    # robust: drop 0.3 % outliers each side
    x0,x1=np.percentile(xs,[0.3,99.7]); y0,y1=np.percentile(ys,[0.3,99.7])
    return [round(x0/W,3),round(y0/H,3),round((x1+1)/W,3),round((y1+1)/H,3)]
for s in d['scenes']:
    sid=s['id']
    if not s.get('still') or not (s.get('char_boxes') or s.get('head_boxes')): continue
    f=s['still_frame']
    for lc in vl.layer_collection.children:
        if lc.name.startswith(('CHR_','SHC_')): lc.exclude=(lc.name not in ('CHR_'+sid,'SHC_'+sid))
    for lc in vl.layer_collection.children:
        if lc.name=='CHR_'+sid:
            for ch_ in lc.children: ch_.exclude=False
    cam=O['cam_'+sid]; sc.camera=cam; sc.frame_set(f); shot_setup(sid)
    dof0=cam.data.dof.use_dof; cam.data.dof.use_dof=False
    names=[c['name'] for c in s.get('char_boxes',[])]
    for h in s.get('head_boxes',[]):
        if h['name'] not in names: names.append(h['name'])
    for o in bpy.data.objects:
        if o.type=='MESH': o['_pi0']=o.pass_index; o.pass_index=0
    for k,nm in enumerate(names):
        for o in bpy.data.objects:
            if o.type!='MESH' or not o.name.startswith(f'{sid}_{nm}_') or o.name.endswith(('_SHW','_shadow')) or '_ghost' in o.name: continue
            part=2 if ('_d_' in o.name or o.name.endswith(('_head','_hair','_hat'))) else (1 if (o.name.endswith(('_body','_btop')) or '_btop_q' in o.name) else 0)
            o.pass_index=20+3*k+part
    nt=sc.node_tree
    for n in [n for n in nt.nodes if n.type=='COMPOSITE']: nt.nodes.remove(n)
    rl=nt.nodes.new('CompositorNodeRLayers'); cp=nt.nodes.new('CompositorNodeComposite'); nt.links.new(rl.outputs['IndexOB'],cp.inputs[0])
    fp=f'{MD}/{sid}.exr'; sc.render.filepath=fp; bpy.ops.render.render(write_still=True)
    nt.nodes.remove(rl); nt.nodes.remove(cp); cam.data.dof.use_dof=dof0
    for o in bpy.data.objects:
        if o.type=='MESH' and '_pi0' in o: o.pass_index=o['_pi0']
    im=bpy.data.images.load(fp); W,H=im.size; a=np.array(im.pixels[:],dtype=np.float32).reshape(H,W,4)[::-1,:,0]; bpy.data.images.remove(im)
    a=np.rint(a).astype(np.int16); np.save(f'{MD}/{sid}.npy',a); s['mask_npy']=f'{MD}/{sid}.npy'
    for k,nm in enumerate(names):
        allm=(a>=20+3*k)&(a<=22+3*k); cb=boxof(allm); tb=boxof(a==21+3*k); hb=boxof(a==22+3*k)
        for c in s.get('char_boxes',[]):
            if c['name']==nm:
                print('MB',sid,nm,'box',c.get('box'),'->',cb,'torso',c.get('torso'),'->',tb)
                if cb: c['box']=cb
                if tb: c['torso']=tb
                c['visible_px']=int(allm.sum()); c['mask_id']=20+3*k
        for h in s.get('head_boxes',[]):
            if h['name']==nm:
                print('MB',sid,nm,'head',h['box'],'->',hb)
                if hb: h['box']=hb
                h['mask_id']=20+3*k
json.dump(d,open(DST,'w'),indent=1); print('MB wrote',DST)
