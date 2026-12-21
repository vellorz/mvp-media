"""coplanar: finds faces of DIFFERENT mesh objects that lie in the same plane and overlap.
In Cycles such overlaps shade black or flicker (shadow rays hit the twin face): the Lisbon 'black band' on the
shop sign was shop_sign + shop_lintel sharing the plane y=2.45 over 2.1 x 0.25 m.
Run: blender -b X.blend -P coplanar.py -- [--min-area 0.002] [--collection SET_STREET] [--fix [--grow]] [--nosave]
(vendored from claude/project-thread-40i0lc@5124c83 rick-pop/coplanar.py; track S adds --nosave and RESULT for setcheck)
--fix pushes the smaller object 4 mm along the shared face normal (out of the plane, toward the camera side).
Exit 1 on any hit.
"""
import bpy,sys
from shapely.geometry import Polygon
from mathutils import Vector
from collections import defaultdict
argv=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
MINA=float(argv[argv.index('--min-area')+1]) if '--min-area' in argv else 0.02
ALL=True   # Dec 20: same-material pairs ALSO render black (band through pilaster = owner's black marks), so every pair counts
import re
IGN=re.compile(argv[argv.index('--ignore')+1] if '--ignore' in argv else r'^win_hole')   # win_hole: glass flush with the wall is shadow-trapped on purpose = reads as a dark interior   # default: only pairs with DIFFERENT materials (same-material trim joints are invisible)
COL=argv[argv.index('--collection')+1] if '--collection' in argv else None
FIX='--fix' in argv
s=bpy.context.scene; dg=bpy.context.evaluated_depsgraph_get()
objs=[o for o in (bpy.data.collections[COL].all_objects if COL else s.objects) if o.type=='MESH' and not o.hide_render and not o.name.endswith('_SHW')]
buckets=defaultdict(list)
for o in objs:
    if IGN.search(o.name): continue
    if '_monk' in o.name or o.name.startswith(('S0','S1','S2')): continue   # character cards are flat by design
    ev=o.evaluated_get(dg); me=ev.to_mesh(); mw=o.matrix_world; nm=mw.to_3x3().inverted().transposed()
    for p in me.polygons:
        n=(nm@p.normal).normalized()
        if n.z<-0.9: continue   # undersides are never seen
        if p.area*mw.determinant()**(2/3)<MINA: continue
        c=mw@p.center; d=n.dot(c)
        key=(round(n.x,2),round(n.y,2),round(n.z,2),round(d,4))
        pts=[mw@me.vertices[v].co for v in p.vertices]
        mat=o.material_slots[p.material_index].material.name if o.material_slots and o.material_slots[p.material_index].material else ''
        buckets[key].append((o.name,pts,n,mat))
    ev.to_mesh_clear()
def poly2(pts,n):
    ax=max(range(3),key=lambda k:abs(n[k])); ks=[k for k in range(3) if k!=ax]
    g=Polygon([(p[ks[0]],p[ks[1]]) for p in pts]); return g if g.is_valid else g.buffer(0)
hits={}
GROWN=set()
for key,fs in buckets.items():
    if len({f[0] for f in fs})<2: continue
    for i in range(len(fs)):
        for j in range(i+1,len(fs)):
            a,b=fs[i],fs[j]
            if a[0]==b[0] or (not ALL and a[3]==b[3]): continue
            ov=poly2(a[1],a[2]).intersection(poly2(b[1],b[2])).area
            if ov>=MINA:
                k=tuple(sorted((a[0],b[0])))
                if ov>hits.get(k,(0,))[0]: hits[k]=(ov,a[2])
for (x,y),(ov,n) in sorted(hits.items(),key=lambda t:-t[1][0]):
    print('COPLANAR %-24s %-24s overlap %.3f m2 normal %s'%(x,y,ov,tuple(round(v,2) for v in n)))
    if FIX:
        ox,oy=bpy.data.objects[x],bpy.data.objects[y]
        small=min((ox,oy),key=lambda o:o.dimensions.x*o.dimensions.y*o.dimensions.z)
        if '--grow' in argv:
            # grow the smaller part 4 mm past the plane on BOTH sides along its local axis closest to n
            # (pushing moves the opposite side into a new clash when two parts are flush on both ends)
            R=small.matrix_world.to_3x3().normalized()
            ax=max(range(3),key=lambda k:abs(R.col[k].dot(n)))
            if (small.name,ax) not in GROWN:
                GROWN.add((small.name,ax)); dim=small.dimensions[ax]
                if dim>1e-4: small.scale[ax]*= (dim+0.008)/dim
        else:
            small.location+=n*0.004
print('COPLANAR','PASS' if not hits else 'FAIL','pairs',len(hits))
if FIX and hits and '--nosave' not in argv:
    out=argv[argv.index('--out')+1] if '--out' in argv else bpy.data.filepath.replace('.blend','_coplanarfix.blend')
    bpy.ops.wm.save_as_mainfile(filepath=out,compress=True); print('saved',out)
if not FIX and hits and '--nosave' not in argv: sys.exit(1)
RESULT = len(hits)
