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
R={}
for t in a[1:]:
    n,f=t.split(':'); f=int(f); sc.frame_set(f); shot_setup(n); cam=O['cam_'+n]; sc.camera=cam
    col=bpy.data.collections.get('CHR_'+n); chars=[]
    if col:
        for ob in col.all_objects:
            if ob.name+'_shadow' in O and ob.name.startswith(n+'_'):
                inst=ob.name; desc=[x for x in col.all_objects if x.name.startswith(inst+'_') and not x.name.endswith('_shadow')]
                hb=box([x for x in desc if x.name.startswith((inst+'_head',inst+'_d_',inst+'_hp'))],cam)
                cb=box([x for x in desc if not x.name.startswith(inst+'_fx')],cam)
                tb=box([x for x in desc if x.name in (inst+'_btop',inst+'_body')],cam)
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
