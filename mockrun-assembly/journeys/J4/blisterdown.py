"""Burn marks (*_blister*) of the J4 tarts hovered above the custard. Sets each one down on the custard top. Nothing else changes.
usage: python3.11 blisterdown.py IN.blend [OUT.blend | --check]    gap = mark's underside above the custard, in tart heights; 0 or less = sits on it"""
import bpy, sys
from mathutils import Matrix, Vector
a=sys.argv[1:]
bpy.ops.wm.open_mainfile(filepath=a[0]); check='--check' in a
n=bad=0
for o in bpy.data.objects:
    if 'blister' not in o.name or not o.parent or o.type!='MESH': continue
    p=o.parent; L=o.matrix_parent_inverse@o.matrix_basis
    zs=[(L@v.co).z for v in o.data.vertices]; top=max(v.co.z for v in p.data.vertices); ht=top-min(v.co.z for v in p.data.vertices)
    lo,hi=min(zs),max(zs); gap=(lo-top)/ht; n+=1
    if n<=3: print(o.name,'custard top %.4f mark %.4f..%.4f gap %.2f'%(top,lo,hi,gap), 'scale',[round(x,3) for x in p.matrix_world.to_scale()])
    if gap>0.02: bad+=1
    if not check:
        o.matrix_parent_inverse=Matrix.Translation(Vector((0,0,top-lo-.55*(hi-lo))))@o.matrix_parent_inverse
print('BLISTER','FAIL' if bad else 'OK',n,'marks',bad,'hover' if check else 'hovered, now set down')
if not check: bpy.ops.wm.save_as_mainfile(filepath=a[1],compress=True)
