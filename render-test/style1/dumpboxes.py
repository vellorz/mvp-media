import bpy, sys, os, json, math
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]
os.environ['NXST']='/root/ldn/style'
exec(open('/root/ldn/style/style_v1.py').read())
dg=bpy.context.evaluated_depsgraph_get()
def vis(o):
    p=o
    while p:
        if p.hide_render: return False
        p=p.parent
    return True
def box(objs,cam):
    xs=[];ys=[]
    for o in objs:
        if o.type!='MESH' or not vis(o): continue
        oe=o.evaluated_get(dg)
        for c in oe.bound_box:
            v=world_to_camera_view(sc,cam,oe.matrix_world@Vector(c)); 
            if v.z>0: xs.append(v.x); ys.append(1-v.y)
    if not xs: return None
    return [round(max(0,min(xs)),3),round(max(0,min(ys)),3),round(min(1,max(xs)),3),round(min(1,max(ys)),3)]

import numpy as np
_FC={}
def facebox_uv(img):
    if img.name in _FC: return _FC[img.name]
    w,h=img.size; px=np.array(img.pixels[:],dtype=np.float32).reshape(h,w,4)  # row 0 = bottom
    cy,cx=int(h*0.47),int(w*0.5); ref=np.median(px[cy-h//20:cy+h//20,cx-w//20:cx+w//20,:3].reshape(-1,3),axis=0)
    m=(px[...,3]>0.5)&(np.abs(px[...,:3]-ref).sum(-1)<0.18)
    ys,xs=np.nonzero(m)
    if len(xs)<50: _FC[img.name]=None; return None
    # keep the connected blob around the centre via robust percentiles
    r=(float(np.percentile(xs,0.5))/w,float(np.percentile(ys,0.5))/h,float(np.percentile(xs,99.5))/w,float(np.percentile(ys,99.5))/h)
    _FC[img.name]=r; return r
def facebox(o,cam):
    m=o.active_material
    img=next((nd.image for nd in m.node_tree.nodes if nd.type=='TEX_IMAGE' and nd.image),None) if m else None
    if img is None: return None
    uv=facebox_uv(img)
    if uv is None: return None
    vs=[v.co for v in o.data.vertices]; x0=min(v.x for v in vs); x1=max(v.x for v in vs); z0=min(v.z for v in vs); z1=max(v.z for v in vs)
    oe=o.evaluated_get(dg); xs=[];ys=[]
    for u in (uv[0],uv[2]):
        for vv in (uv[1],uv[3]):
            p=oe.matrix_world@Vector((x0+u*(x1-x0),0,z0+vv*(z1-z0)))
            c=world_to_camera_view(sc,cam,p)
            if c.z>0: xs.append(c.x); ys.append(1-c.y)
    if not xs: return None
    return [round(max(0,min(xs)),3),round(max(0,min(ys)),3),round(min(1,max(xs)),3),round(min(1,max(ys)),3)]

def alphabox_uv(img):
    k='A'+img.name
    if k in _FC: return _FC[k]
    w,h=img.size; px=np.array(img.pixels[:],dtype=np.float32).reshape(h,w,4)
    ys,xs=np.nonzero(px[...,3]>0.5)
    r=None if len(xs)<50 else (float(xs.min())/w,float(ys.min())/h,float(xs.max())/w,float(ys.max())/h)
    _FC[k]=r; return r
def torsobox(o,cam):
    m=o.active_material
    img=next((nd.image for nd in m.node_tree.nodes if nd.type=='TEX_IMAGE' and nd.image),None) if m else None
    if img is None: return None
    uv=alphabox_uv(img)
    if uv is None: return None
    # torso = the bean body's middle: x central 50 %, y 25-65 % from the top of the opaque body (v measured from the bottom)
    u0=uv[0]+0.25*(uv[2]-uv[0]); u1=uv[2]-0.25*(uv[2]-uv[0]); vt=uv[3]; vh=uv[3]-uv[1]
    v1=vt-0.25*vh; v0=vt-0.65*vh
    vs=[v.co for v in o.data.vertices]; x0=min(v.x for v in vs); x1=max(v.x for v in vs); z0=min(v.z for v in vs); z1=max(v.z for v in vs)
    oe=o.evaluated_get(dg); xs=[];ys=[]
    for u in (u0,u1):
        for vv in (v0,v1):
            c=world_to_camera_view(sc,cam,oe.matrix_world@Vector((x0+u*(x1-x0),0,z0+vv*(z1-z0))))
            if c.z>0: xs.append(c.x); ys.append(1-c.y)
    if not xs: return None
    return [round(max(0,min(xs)),3),round(max(0,min(ys)),3),round(min(1,max(xs)),3),round(min(1,max(ys)),3)]
R={}
for t in a[1:]:
    n,f=t.split(':'); f=int(f); sc.frame_set(f); shot_setup(n); cam=O['cam_'+n]; sc.camera=cam
    col=bpy.data.collections.get('CHR_'+n); chars=[]
    if col:
        for ob in col.all_objects:
            if ob.name+'_shadow' in O and ob.name.startswith(n+'_'):
                inst=ob.name; desc=[x for x in col.all_objects if x.name.startswith(inst+'_') and not x.name.endswith('_shadow')]
                fc=[x for x in desc if x.name.startswith(inst+'_d_') and vis(x)]
                hb=facebox(fc[0],cam) if fc else box([x for x in desc if x.name==inst+'_head'],cam)
                cb=box([x for x in desc if not x.name.startswith(inst+'_fx')],cam)
                tb=box([x for x in desc if x.name in (inst+'_btop',)],cam)
                bt=[x for x in desc if x.name in (inst+'_btop',) and vis(x)]
                tb2=torsobox(bt[0],cam) if bt else None
                if hb:
                    hw=hb[2]-hb[0]; hh=hb[3]-hb[1]; tb=[round(hb[0]+0.22*hw,3),round(hb[3]+0.25*hh,3),round(hb[2]-0.22*hw,3),round(hb[3]+0.95*hh,3)]
                if tb2: tb=tb2
                if hb and cb and hb[2]>hb[0] and 0<hb[0]<1 or (hb and hb[2]>0.02 and hb[0]<0.98):
                    root=O[inst]; wp=root.matrix_world.translation+Vector((0,0,1.2))
                    KEY={'S02':'NX_deck_lantern','S05':'H_doorL','S18':'M_light','S14':'R_lampL'}
                    if n in KEY: lp=O[KEY[n]].matrix_world.translation
                    elif n in NIGHT: lp=O['NX_deck_lantern'].matrix_world.translation if n in ('S01','S03','S04') else wp+Vector((-3,-3,4))
                    else: lp=wp+(SUN.matrix_world.to_3x3()@Vector((0,0,1)))*8
                    lx=world_to_camera_view(sc,cam,lp).x; cx=world_to_camera_view(sc,cam,wp).x
                    chars.append(dict(name=inst.split('_',1)[1],head=hb,box=cb,torso=tb,key_side='left' if lx<cx else 'right'))
    R[f'{n}:{f}']=chars; print('BOX',n,f,json.dumps(chars),flush=True)
json.dump(R,open(out,'w'),indent=1)
