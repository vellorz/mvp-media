# Project rig cards to frame-fraction boxes for the lookcheck shot list (README: dump from the blend, never guess).
# blender -b sth.blend -P boxdump_sth.py -- OUT.json S01:8,S02:140,...
import bpy, sys, json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
a=sys.argv[sys.argv.index('--')+1:]; OUT=a[0]; jobs=[(x.split(':')[0],int(x.split(':')[1])) for x in a[1].split(',')]
sc=bpy.context.scene; dg=bpy.context.evaluated_depsgraph_get()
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
        objs=[o for o in bpy.data.objects if o.type=='MESH' and o.name.startswith(ins+'_') and not o.name.endswith('_SHW') and not o.hide_render and not o.get('chr_shw')]
        head=[o for o in objs if o.name.startswith(ins+'_d_')][:1] or [o for o in objs if o.name==ins+'_head']; top=[o for o in objs if o.name==ins+'_btop']
        if not head: continue
        hb=bbox(head,cam,800/1024); cb=bbox(objs,cam); tb=bbox(top,cam,0.5,0.6)   # r5: full face plane (lookcheck takes its own centre), central 50%x60% torso (no hair/hat/arms in the patch)
        if not hb or not cb or hb[2]<=0 or hb[0]>=1 or hb[3]<=0 or hb[1]>=1: continue
        c=head[0].matrix_world.translation.copy(); kp=w2c(sc,cam,keypos(n,c)); hp=w2c(sc,cam,c)
        ks='left' if kp.x<hp.x else 'right'
        if kp.z<0: ks='right' if kp.x<hp.x else 'left'
        out.append(dict(name=ins.split('_')[1],head=hb,box=cb,torso=tb,key_side=ks,kind=ins.split('_')[1]))
    fg=[o for o in bpy.data.objects if o.name.startswith(n+'_fg_')]
    if fg: res[f'{n}_{f:04d}_fg']=bbox(fg,cam)
    res[f'{n}_{f:04d}']=out; print('BOX',n,f,[(o['name'],o['head']) for o in out],flush=True)
json.dump(res,open(OUT,'w'),indent=1)
