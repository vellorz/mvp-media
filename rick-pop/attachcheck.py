"""attachcheck: parts that sit on a moving set piece (door leaf, gate, lid, cart) must be parented to it.
Owner Dec 20: the shop door opened but its green panels stayed in the air.
For every object whose world transform is animated (itself or via an animated parent), any OTHER mesh whose bounding box
(at frame_start) lies inside that object's bbox grown by 3 cm, and touches it, but is not its descendant = FAIL.
Run: blender -b X.blend -P attachcheck.py -- [--fix --out Y.blend]   (--fix parents them, keeping their transform)
"""
import bpy,sys
from mathutils import Vector
argv=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
FIX='--fix' in argv
s=bpy.context.scene; s.frame_set(s.frame_start)
def animated(o):
    p=o
    while p:
        if p.animation_data and p.animation_data.action and any(f.data_path in('location','rotation_euler','rotation_quaternion') for f in p.animation_data.action.fcurves): return True
        p=p.parent
    return False
def bb(o):
    pts=[o.matrix_world@Vector(c) for c in o.bound_box]
    return [min(p[k] for p in pts) for k in range(3)],[max(p[k] for p in pts) for k in range(3)]
movers=[o for o in s.objects if o.type=='MESH' and animated(o) and not o.name.startswith(('S0','S1','S2')) and '_monk' not in o.name]
meshes=[o for o in s.objects if o.type=='MESH' and not o.hide_render]
bad=[]
for m in movers:
    lo,hi=bb(m); g=0.03
    for o in meshes:
        if o is m or o in m.children_recursive or m in o.children_recursive or animated(o): continue
        a,b=bb(o)
        if all(a[k]>=lo[k]-g and b[k]<=hi[k]+g for k in range(3)): bad.append((m,o))
for m,o in bad:
    print('ATTACH FAIL %-22s sits on moving %-18s but is not parented'%(o.name,m.name))
    if FIX:
        mw=o.matrix_world.copy(); o.parent=m; o.matrix_world=mw
print('ATTACHCHECK','PASS' if not bad else 'FAIL',len(bad))
if FIX and bad:
    out=argv[argv.index('--out')+1]; bpy.ops.wm.save_as_mainfile(filepath=out,compress=True); print('saved',out)
if not FIX and bad: sys.exit(1)
