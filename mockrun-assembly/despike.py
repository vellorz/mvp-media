"""despike.py (track B): last-pass guard against 1-2 frame hand spikes (handprop POP) left by late fix passes.
For every hand target (<char>_h3+-1) it samples the WORLD position per frame over the scene range; a frame whose step is
> SPK m and that comes back within 2 f is replaced by an eased in-between of its neighbours (world space -> parent space key).
  blender -b X.blend -P despike.py -- OUT.blend     env SPK (0.06 m)"""
import bpy, sys, os, re
from mathutils import Vector
OUT = sys.argv[sys.argv.index('--') + 1:][0]; SPK = float(os.environ.get('SPK', .06)); sc = bpy.context.scene; n = 0
hs = [o for o in bpy.data.objects if re.search(r'_h3-?1$', o.name) and o.parent]
F = range(sc.frame_start, sc.frame_end + 1)
W = {h.name: {} for h in hs}
for f in F:
    sc.frame_set(f)
    for h in hs: W[h.name][f] = h.matrix_world.translation.copy()
for h in hs:
    w = W[h.name]
    for f in list(F)[1:-2]:
        a, b = w[f - 1], w[f]
        if (b - a).length > SPK:
            for g in (f + 1, f + 2):
                if g in w and (w[g] - a).length < .4 * (b - a).length:
                    for k in range(f, g):
                        t = (k - f + 1) / (g - f + 1); tgt = a.lerp(w[g], t)
                        sc.frame_set(k); bpy.context.view_layer.update()
                        h.location = (h.parent.matrix_world @ h.matrix_parent_inverse).inverted() @ tgt
                        h.keyframe_insert('location', frame=k); w[k] = tgt; n += 1
                    break
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('DESPIKE_OK keys', n)
