"""doorbounds.py: door gate. For every visible door leaf (and all parts that hang on it), at every STEP frames:
  THROUGH  the leaf cuts into something that is not part of it (wall, frame, prop, character card; hands may touch, floor may touch)
  LOOSE    a part of a moving leaf that does not turn with it
  BEYOND   a character stands inside the leaf's thickness (torso, head or legs)
Overlap already there when the leaf is shut on its first/last frame against its own frame is reported as FRAME (warn only).
  bpyrun.py -- X.blend doorbounds.py [STEP]      last line: DOORBOUNDS PASS|FAIL|NA"""
import bpy, sys, re
from mathutils.bvhtree import BVHTree
from collections import defaultdict
a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; ST = int(a[0]) if a else 2
sc = bpy.context.scene
def par(o):
    while o: yield o; o = o.parent
def anim(o): return any(p.animation_data and (p.animation_data.action or p.animation_data.drivers) for p in par(o))
isdoor = lambda o: re.search(r'door', o.name, re.I) and not re.search(r'frame|step|mould|panel|lintel|MARK|outdoor|canopy|jamb', o.name, re.I)
leaves = [o for o in bpy.data.objects if o.type == 'MESH' and isdoor(o) and not o.hide_render and not (o.parent and o.parent.type == 'MESH' and isdoor(o.parent))]
chars = re.compile(r'(_head|_btop|_body_blegs|_blegs|_body)(_y-?\d+)?$')
def tree(o, dg):
    e = o.evaluated_get(dg); me = e.to_mesh()
    if not me or not me.polygons: e.to_mesh_clear(); return None
    M = o.matrix_world; vs = [M @ v.co for v in me.vertices]; ps = [tuple(p.vertices) for p in me.polygons]; e.to_mesh_clear()
    lo = [min(v[i] for v in vs) for i in range(3)]; hi = [max(v[i] for v in vs) for i in range(3)]
    return BVHTree.FromPolygons(vs, ps, epsilon=0.0), lo, hi
def hit(A, B): return all(A[1][i] <= B[2][i] + .001 and B[1][i] <= A[2][i] + .001 for i in range(3)) and len(A[0].overlap(B[0]))
print('DOORS', len(leaves), 'moving', [o.name for o in leaves if anim(o)])
if not leaves: print('DOORBOUNDS NA no door in this blend'); sys.exit(0)
fam = {l.name: {l.name} | {c.name for c in l.children_recursive} for l in leaves}
bad = defaultdict(list); rel = {}
statics = {}
for f in range(sc.frame_start, sc.frame_end + 1, ST):
    sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get()
    vis = [o for o in sc.objects if o.type == 'MESH' and not o.hide_render and not o.name.endswith('_SHW')]
    cards = [o for o in vis if chars.search(o.name)]
    ct = {o.name: tree(o, dg) for o in cards}
    for l in leaves:
        mv = anim(l)
        if not mv and l.name in statics: T = statics[l.name]
        else: T = statics[l.name] = tree(l, dg)
        if not T: continue
        for n, C in ct.items():
            if C and hit(T, C): bad['BEYOND', l.name, n].append(f)
        if mv:
            for o in vis:
                if o.name in fam[l.name] or o in cards or re.search(r'floor|ground|hand|cap|shadow|fx_|dust|_d_', o.name, re.I): continue
                # near leaf only
                bb = [o.matrix_world @ __import__('mathutils').Vector(c) for c in o.bound_box]
                if any(min(b[i] for b in bb) > T[2][i] + .01 or max(b[i] for b in bb) < T[1][i] - .01 for i in range(3)): continue
                S = statics.get('S:' + o.name) if not anim(o) else None
                if S is None: S = tree(o, dg); statics['S:' + o.name] = S
                if S and hit(T, S): bad['THROUGH', l.name, o.name].append(f)
            for c in l.children_recursive:
                m = l.matrix_world.inverted() @ c.matrix_world.translation
                if c.name in rel and (m - rel[c.name]).length > .003: bad['LOOSE', l.name, c.name].append(f)
                rel.setdefault(c.name, m.copy())
nf = 0
for (k, l, o), fs in sorted(bad.items()): nf += len(fs); print('DOOR', k, l, 'x', o, len(fs), 'frames sampled, f%d-%d' % (fs[0], fs[-1]))
print('DOORBOUNDS', 'FAIL' if bad else 'PASS', 'leaves', len(leaves), 'pairs', len(bad), 'step', ST)
