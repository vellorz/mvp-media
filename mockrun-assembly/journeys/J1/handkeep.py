"""handkeep.py (J1): characters turn with the camera, so a camera change moves their hands off the prop they hold. Puts one arm's hand back
on its world path from a reference blend; the two elbow controls take 1/3 and 2/3 of the same shift.
  bpyrun.py -- REF.blend handkeep.py dump PATH.json CHAR SIDE F0 F1
  bpyrun.py -- X.blend handkeep.py apply PATH.json OUT.blend"""
import bpy, sys, json
from mathutils import Vector
a = [x for x in sys.argv[1:] if x != '--']; sc = bpy.context.scene; O = bpy.data.objects
if a[0] == 'dump':
    n = '%s_h3%s' % (a[2], a[3]); P = {}
    for f in range(int(a[4]), int(a[5]) + 1): sc.frame_set(f); P[f] = list(O[n].matrix_world.translation)
    json.dump(dict(ch=a[2], sd=a[3], P=P), open(a[1], 'w')); print('HANDKEEP_DUMP', len(P))
else:
    d = json.load(open(a[1])); obs = [(O['%s_%s%s' % (d['ch'], k, d['sd'])], w) for k, w in (('b3', 1 / 3), ('b3b', 2 / 3), ('h3', 1.0))]; mx = 0
    for f, p in d['P'].items():
        sc.frame_set(int(f)); v = Vector(p) - obs[2][0].matrix_world.translation; mx = max(mx, v.length); todo = []
        for o, w in obs:
            pm = (o.parent.matrix_world @ o.matrix_parent_inverse).to_3x3() if o.parent else None
            todo.append((o, o.delta_location + ((pm.inverted() @ (v * w)) if pm else v * w)))
        for o, q in todo: o.delta_location = q; o.keyframe_insert('delta_location', frame=int(f))
    bpy.ops.wm.save_as_mainfile(filepath=a[2]); print('HANDKEEP_OK largest shift %.3f m' % mx)
