"""legthru.py FILE.blend : an object passes through somebody's leg between hip and foot (sill, step, crate)"""
import bpy,sys,collections
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath=sys.argv[-1]); s=bpy.context.scene; L=[o for o in s.objects if o.type=='CURVE' and ('_leg+1' in o.name or '_leg-1' in o.name)]; H=collections.defaultdict(list); N=max(4,min(14,(s.frame_end-s.frame_start)//6))
for i in range(N):
    f=s.frame_start+(s.frame_end-s.frame_start)*i//(N-1); s.frame_set(f); d=bpy.context.evaluated_depsgraph_get()
    for o in L:
        if o.hide_render: continue
        e=o.evaluated_get(d); m=e.to_mesh(); M=e.matrix_world; V=[M@v.co for v in m.vertices]; e.to_mesh_clear(); who=o.name.split('_leg')[0]
        if not V: continue
        lo=min(v.z for v in V)+.05; hi=max(v.z for v in V); n=10; C=[]
        for k in range(n):
            B=[v for v in V if lo+(hi-lo)*k/n<=v.z<lo+(hi-lo)*(k+1)/n]
            if B: C.append(sum(B,Vector())/len(B))
        for p,q in zip(C,C[1:]):
            for a,b in ((p,q),(q,p)):
                u=(b-a); l_=u.length; u.normalize(); c=a.copy()
                for _ in range(8):
                    h,l,nn,_,x,_=s.ray_cast(d,c,u,distance=max(.001,l_-(c-a).length))
                    if not h: break
                    if x.name.startswith(who+'_') or x.hide_render or any(k in x.name.lower() for k in ('grass','meadow','blade','flower','hay','straw')) or 'cam' in x.name.lower(): c=l+u*.002; continue
                    H[o.name].append((f,round(l.z,2),x.name[:20])); break
print('LEGTHRU',sys.argv[-1][-14:],'OK' if not H else {k:v[:2]+[len(v)] for k,v in H.items()})
