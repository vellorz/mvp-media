# every frame: is the shot camera inside or behind geometry? forward ray hitting a BACK face within 3 m = looking out through a wall from inside it
import bpy, json
from mathutils import Vector
sc=bpy.context.scene; SH=json.loads(sc['shots']); bad=[]
for o in ('F_wall','R_left'):
    ob=bpy.data.objects.get(o)
    if ob:
        bb=[ob.matrix_world@Vector(c) for c in ob.bound_box]; print('BBOX',o,[round(min(v[i] for v in bb),2) for i in range(3)],[round(max(v[i] for v in bb),2) for i in range(3)])
for sh,(a,b) in [(k,v) for k,v in SH.items() if k in ('S01','S05','S18')]:
    cam=bpy.data.objects['cam_'+sh]
    for f in range(max(0,a-3),b+3):
        sc.frame_set(f); dg=bpy.context.evaluated_depsgraph_get(); m=cam.matrix_world; p=m.translation.copy()
        for d in ((0,0,-1),(0.35,0.6,-1),(-0.35,0.6,-1),(0.35,-0.6,-1),(-0.35,-0.6,-1)):
            fwd=(m.to_3x3()@Vector(d)).normalized(); hit,loc,nrm,_,ob,_=sc.ray_cast(dg,p,fwd)
            if hit and nrm.dot(fwd)>0.05 and (loc-p).length<3 and not ob.name.startswith(('FX_','SKY','sky')):
                bad.append((sh,f,ob.name,round((loc-p).length,2),d)); break
import collections
g=collections.defaultdict(list)
for sh,f,o,dd,d in bad: g[(sh,o)].append(f)
for k,v in g.items(): print('CAMSCAN',k,min(v),max(v),len(v))
print('CAMSCAN_DONE',len(bad))
