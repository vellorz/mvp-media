"""pp.py: which visible meshes overlap which (real mesh, evaluated), at given frames.  X.blend pp.py f,f,f [name filter]"""
import bpy,sys
from mathutils import Vector
from mathutils.bvhtree import BVHTree
a=sys.argv[sys.argv.index('--')+1:]; sc=bpy.context.scene; F=[int(x) for x in a[0].split(',')]; flt=a[1].split('|') if len(a)>1 else ['']
seen={}
def kid(o): return o.name.startswith(('S24_baker','S23_baker','S22_crowd')) 
def build(o,dg):
    e=o.evaluated_get(dg)
    try: me=e.to_mesh()
    except RuntimeError: return None
    if not me or not me.polygons or len(me.polygons)>200000: return None
    M=o.matrix_world; V=[M@v.co for v in me.vertices]; P=[tuple(p.vertices) for p in me.polygons]; e.to_mesh_clear()
    if not V: return None
    lo=[min(v[i] for v in V) for i in range(3)];hi=[max(v[i] for v in V) for i in range(3)]
    return (lo,hi,BVHTree.FromPolygons(V,P),V)
for f in F:
    sc.frame_set(f); dg=bpy.context.evaluated_depsgraph_get(); vis=[o for o in sc.objects if o.type=='MESH' and not o.hide_render and not any(c.hide_render for c in o.users_collection) and not kid(o) and 'SHW' not in o.name]
    B={o.name:build(o,dg) for o in vis}; B={k:v for k,v in B.items() if v}; N=sorted(B)
    for i,x in enumerate(N):
        for y in N[i+1:]:
            if not any(t in x or t in y for t in flt): continue
            a1,b1=B[x][:2];a2,b2=B[y][:2]
            if any(b1[k]<a2[k]+.001 or b2[k]<a1[k]+.001 for k in range(3)): continue
            ov=B[x][2].overlap(B[y][2])
            if ov: seen.setdefault((x,y),[]).append((f,len(ov),round(min(min(b1[k],b2[k])-max(a1[k],a2[k]) for k in range(3)),3)))
for (x,y),v in sorted(seen.items()): print('PP',x,'|',y,'|',len(v),v[:3])
if len(a)>2:
    for n in sorted(B): print('BOX',n,[(round(l,3),round(h,3)) for l,h in zip(*B[n][:2])])
