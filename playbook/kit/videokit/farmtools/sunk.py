"""sunk.py FILE.blend : feet standing inside a step, floor or box, or floating above it"""
import bpy,sys,collections
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath=sys.argv[-1]); s=bpy.context.scene; L=[o for o in s.objects if o.type=='CURVE' and ('_leg+1' in o.name or '_leg-1' in o.name)]; H=collections.defaultdict(list)
N=max(3,min(12,(s.frame_end-s.frame_start)//8))
for i in range(N):
    f=s.frame_start+(s.frame_end-s.frame_start)*i//(N-1); s.frame_set(f); d=bpy.context.evaluated_depsgraph_get()
    for o in L:
        if o.hide_render: continue
        e=o.evaluated_get(d); m=e.to_mesh(); M=e.matrix_world; V=[M@v.co for v in m.vertices]; e.to_mesh_clear()
        if not V: continue
        v=min(V,key=lambda q:q.z); who=o.name.split('_leg')[0]; p=Vector((v.x,v.y,v.z+.24))
        for _ in range(12):
            h,l,n,_,q,_=s.ray_cast(d,p,Vector((0,0,-1)),distance=.30)
            if not h: break
            if q.name.startswith(who+'_') or q.hide_render or n.z<.5: p=l-Vector((0,0,.002)); continue
            if l.z>v.z+.035: H[o.name].append((f,round(l.z-v.z,3),q.name[:18]))
            break
print('SUNK',sys.argv[-1].split('/')[-1],'OK' if not H else {k:v[:2]+[len(v)] for k,v in H.items()})
