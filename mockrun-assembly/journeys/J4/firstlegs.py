"""firstlegs.py IN.blend OUT.blend F0 CHAR.. : on the first frame F0 of a walk the leg pose of F0+1 is used, hips moved with the body.
The walk curves start one frame late, so on f931 the legs were an old standing pose hanging loose under the coat (only visible at full size)."""
import bpy, sys
from mathutils import Vector
A = sys.argv[sys.argv.index("--") + 1:]; O = bpy.data.objects; sc = bpy.context.scene; F = int(A[1])      # A[0] = OUT
def pts(o): return [(o.matrix_world @ p.co.xyz) for p in o.data.splines[0].points]
for c in A[2:]:
    L = [o for o in O if o.name in {f'{c}_wleg{s}{t}' for s in ('+1', '-1') for t in ('', 'F')}]
    body = next(o for o in O if o.name.startswith(f'{c}_btop') and not o.name.endswith('_SHW') and (lambda k: k is None or k.evaluate(F + 1) < .5)(o.animation_data and o.animation_data.action and o.animation_data.action.fcurves.find('hide_render')))
    sc.frame_set(F + 1); P = {o.name: pts(o) for o in L}; b1 = body.matrix_world.translation.copy(); sc.frame_set(F); d = body.matrix_world.translation - b1
    for o in L:
        q = P[o.name]; w = [0] * len(q) if o.name.endswith('F') else [1 - i / (len(q) - 1) for i in range(len(q))]; inv = o.matrix_world.inverted(); ac = o.data.animation_data.action
        for i, p in enumerate(q):
            v = inv @ (p + d * w[i])
            for a in range(3):
                k = ac.fcurves.find('splines[0].points[%d].co' % i, index=a).keyframe_points.insert(F, v[a]); k.interpolation = 'LINEAR'
    print('FIRSTLEGS', c, len(L), 'body moved %.3f' % d.length)
sc.frame_set(F); bpy.ops.wm.save_as_mainfile(filepath=A[0]); print('FIRSTLEGS_OK')
