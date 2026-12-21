"""elbowsmooth.py (J1): takes elbow pops out of one arm. In each window the two elbow controls' offset from the shoulder-hand line is
Gaussian-smoothed over time (never across a camera cut), so an elbow that changes side swings over instead of snapping.
  bpyrun.py -- IN.blend elbowsmooth.py OUT.blend CHAR:SIDE:F0-F1 ..."""
import bpy, sys, math
from mathutils import Vector
a = [x for x in sys.argv[1:] if x != '--']; OUT = a[0]; sc = bpy.context.scene; O = bpy.data.objects; SIG = 3.0
for spec in a[1:]:
    ch, sd, r = spec.split(':'); f0, f1 = map(int, r.split('-')); ap, b1, b2, h = (O['%s_%s%s' % (ch, k, sd)] for k in ('ap', 'b3', 'b3b', 'h3'))
    off = {}; chord = {}
    for f in range(f0, f1 + 1):
        sc.frame_set(f); A = ap.matrix_world.translation.copy(); H = h.matrix_world.translation.copy(); chord[f] = (A, H)
        off[f] = [b.matrix_world.translation - A.lerp(H, k) for b, k in ((b1, 1 / 3), (b2, 2 / 3))]
    for f in range(f0, f1 + 1):
        sc.frame_set(f); edge = min(1.0, min(f - f0, f1 - f) / 3)      # window ends keep their pose
        for i, (b, k) in enumerate(((b1, 1 / 3), (b2, 2 / 3))):
            ws = [(g, math.exp(-(g - f) ** 2 / (2 * SIG ** 2))) for g in range(max(f0, f - 8), min(f1, f + 8) + 1)]
            s = sum((off[g][i] * w for g, w in ws), Vector()) / sum(w for _, w in ws)
            d = (off[f][i].lerp(s, edge)) - off[f][i]
            pm = (b.parent.matrix_world @ b.matrix_parent_inverse).to_3x3() if b.parent else None
            b.delta_location = b.delta_location + ((pm.inverted() @ d) if pm else d); b.keyframe_insert('delta_location', frame=f)
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('ELBOWSMOOTH_OK', a[1:])
