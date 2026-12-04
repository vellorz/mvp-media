# Project rig cards to frame-fraction boxes for the lookcheck shot list (README: dump from the blend, never guess).
# blender -b sth.blend -P boxdump_sth.py -- OUT.json S01:8,S02:140,...
import bpy, sys, json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
a=sys.argv[sys.argv.index('--')+1:]; OUT=a[0]; jobs=[] if a[1].startswith('ALL') else [(x.split(':')[0],int(x.split(':')[1])) for x in a[1].split(',')]
sc=bpy.context.scene; dg=bpy.context.evaluated_depsgraph_get()
if a[1].startswith('ALL'):   # r18: ALL3 = every 3rd frame of every shot (video skinfix boxes -> /root/cc/boxes_video.json)
    st_=int(a[1][3:] or 3); jobs=[(n_,f_) for n_,(s_,e_) in json.loads(sc['shots']).items() for f_ in range(s_,e_+1,st_)]
def bbox(objs, cam, shrink=1.0, shy=None):
    shy=shrink if shy is None else shy
    xs=[];ys=[]
    for o in objs:
        for v in o.bound_box:
            p=w2c(sc,cam,o.matrix_world@Vector(v))
            if p.z>0: xs.append(p.x); ys.append(1-p.y)
    if not xs: return None
    x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys); cx,cy=(x0+x1)/2,(y0+y1)/2; hw,hh=(x1-x0)/2*shrink,(y1-y0)/2*shy
    return [round(max(0,cx-hw),4),round(max(0,cy-hh),4),round(min(1,cx+hw),4),round(min(1,cy+hh),4)]
import numpy as np
_AB={}
def alpha_rect(o):
    """(u0,v0,u1,v1) of the opaque part of the card's texture (v from the bottom), cached per image"""
    m=o.active_material; it=next((n for n in m.node_tree.nodes if n.type=='TEX_IMAGE' and n.image),None) if m and m.node_tree else None
    if not it: return (0,0,1,1)
    im=it.image
    if im.name not in _AB:
        w,h=im.size; a=np.array(im.pixels[:],dtype=np.float32).reshape(h,w,4)[...,3]>0.5
        ys,xs=np.nonzero(a); _AB[im.name]=(xs.min()/w,ys.min()/h,(xs.max()+1)/w,(ys.max()+1)/h) if len(xs) else (0,0,1,1)
    return _AB[im.name]
_SK={}
def skin_rect(o):
    m=o.active_material; it=next((n for n in m.node_tree.nodes if n.type=='TEX_IMAGE' and n.image),None) if m and m.node_tree else None
    if not it: return None
    im=it.image
    if im.name not in _SK:
        w,h=im.size; p=np.array(im.pixels[:],dtype=np.float32).reshape(h,w,4)
        sk=(p[...,3]>0.5)&(p[...,0]>0.80)&(p[...,1]>0.70)&(p[...,2]>0.55)&(p[...,0]>=p[...,1]-0.02)&(p[...,1]>=p[...,2]-0.02)   # r11: peach/darker skin too (aunt), not only cream
        ys,xs=np.nonzero(sk); _SK[im.name]=(np.percentile(xs,2)/w,np.percentile(ys,2)/h,np.percentile(xs,98)/w,np.percentile(ys,98)/h) if len(xs)>500 else None
        r_=_SK[im.name]
        if r_ and (r_[3]-r_[1]<0.2 or r_[2]-r_[0]<0.2): _SK[im.name]=None   # r11: a sliver is not the face disc -> card bbox fallback
    return _SK[im.name]
def card_rect(o,cam,fx=(0.25,0.75),fy=(0.2,0.8),rect=None):
    """project a sub-rectangle of the card's opaque area: fx across, fy up (fractions of the opaque rect, from the bottom)"""
    u0,v0,u1,v1=rect or alpha_rect(o); bb=[Vector(v) for v in o.bound_box]
    mn=Vector((min(v.x for v in bb),min(v.y for v in bb),min(v.z for v in bb))); mx=Vector((max(v.x for v in bb),max(v.y for v in bb),max(v.z for v in bb)))
    span=mx-mn; ax=sorted(range(3),key=lambda i:-span[i])[:2]; ax.sort()   # the two in-plane axes (x first, then y or z)
    xs=[];ys=[]
    for fu in fx:
        for fv in fy:
            p=mn.copy(); p[ax[0]]=mn[ax[0]]+span[ax[0]]*(u0+(u1-u0)*fu); p[ax[1]]=mn[ax[1]]+span[ax[1]]*(v0+(v1-v0)*fv)
            q=w2c(sc,cam,o.matrix_world@p); xs.append(q.x); ys.append(1-q.y)
    return [round(max(0,min(xs)),4),round(max(0,min(ys)),4),round(min(1,max(xs)),4),round(min(1,max(ys)),4)]
def keypos(n, at):
    room={'S01':'P','S02':'P','S04':'P','S06':'P','S13':'P','S03':'O','S08':'T','S09':'T','S10':'T','S11':'H','S12':'H','S14':'H','S16':'C','S15':'M'}.get(n)
    if n in ('S05','S07'): s=bpy.data.objects['sunQ']; return at - (s.matrix_world.to_quaternion()@Vector((0,0,-1)))*50
    if n=='S17': s=bpy.data.objects['sunX']; return at - (s.matrix_world.to_quaternion()@Vector((0,0,-1)))*50
    k=bpy.data.objects.get(f'{room}_key'); return k.matrix_world.translation if k else at+Vector((3,0,3))
res={}
for n,f in jobs:
    sc.frame_set(f); cam=bpy.data.objects['cam_'+n]; out=[]
    insts=sorted({o.name.split('_')[0]+'_'+o.name.split('_')[1] for o in bpy.data.objects if o.name.startswith(n+'_') and o.name.endswith('_head')})
    for ins in insts:
        objs=[o for o in bpy.data.objects if o.type=='MESH' and o.name.startswith(ins+'_') and not o.name.endswith('_SHW') and not o.hide_render and not o.get('chr_shw') and not o.name.endswith('_shadow')]
        head=[o for o in objs if o.name.startswith(ins+'_d_')][:1] or [o for o in objs if o.name==ins+'_head']; top=[o for o in objs if o.name==ins+'_btop']
        if not head: continue
        sr=skin_rect(head[0]); hb=card_rect(head[0],cam,(0,1),(0,1),sr) if sr else bbox(head,cam,800/1024);   # r10: the cream face disc only (hats and hair excluded)
        cb=bbox(objs,cam); bod=[o for o in objs if '_body' in o.name]
        tb=card_rect(top[0],cam,fy=(0.45,0.9)) if top else (card_rect(bod[0],cam,fy=(0.45,0.9),rect=(0.28,0.55,0.71,0.93)) if bod else None)   # r20d: upper chest (the lower half held belts and buttons, so the modal colour was ink)   # r20c: the body card shares the btop layout (torso u .28-.71, v .55-.93); its own opaque rect grew with stretched/posed arms   # r9: characters without split torso cards use the body card's upper band   # r5: full face plane (lookcheck takes its own centre), central 50%x60% torso (no hair/hat/arms in the patch)
        if not hb or not cb or hb[2]<=0 or hb[0]>=1 or hb[3]<=0 or hb[1]>=1: continue
        c=head[0].matrix_world.translation.copy(); kp=w2c(sc,cam,keypos(n,c)); hp=w2c(sc,cam,c)
        ks='left' if kp.x<hp.x else 'right'
        if kp.z<0: ks='right' if kp.x<hp.x else 'left'
        back=any('_d_back' in o.name for o in head)
        if tb and (tb[2]-tb[0]<0.01 or tb[3]-tb[1]<0.01): tb=None   # r21: torso off frame (S04 nephew at the edge) is not measurable
        out.append(dict(back=back,name=ins.split('_')[1],head=hb,box=cb,torso=tb,key_side=ks,kind=ins.split('_')[1]))
    fg=[o for o in bpy.data.objects if o.name.startswith(n+'_fg_') and o.name.endswith('_hat')]   # r9: the blurred coat+hat only (base/stand reach into the sharp floor)
    if fg and any(w2c(sc,cam,o_.matrix_world@v.co).z>0 for o_ in fg for v in o_.data.vertices):   # sth8: fg coat behind the camera on some frames; r11 (row 16): the clamped on-screen occluder, inner 50 % only (its bbox edges reached the sharp room behind it)
        # r18 (row 16): project the hat's real vertices (its bound_box corners straddle the camera plane and the box landed on the sharp table)
        _p=[w2c(sc,cam,o_.matrix_world@v.co) for o_ in fg for v in o_.data.vertices]; _p=[(min(1,max(0,q.x)),min(1,max(0,1-q.y))) for q in _p if q.z>0]
        b_=[min(q[0] for q in _p),min(q[1] for q in _p),max(q[0] for q in _p),max(q[1] for q in _p)]
        cx_,cy_=(b_[0]+b_[2])/2,(b_[1]+b_[3])/2; hw_,hh_=(b_[2]-b_[0])*0.35,(b_[3]-b_[1])*0.35   # r19: 70 % of the true hat box
        res[f'{n}_{f:04d}_fg']=[round(cx_-hw_,4),round(cy_-hh_,4),round(cx_+hw_,4),round(cy_+hh_,4)]
    res[f'{n}_{f:04d}']=out; print('BOX',n,f,[(o['name'],o['head']) for o in out],flush=True)
json.dump(res,open(OUT,'w'),indent=1)
