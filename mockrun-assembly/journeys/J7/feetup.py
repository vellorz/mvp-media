"""feetup.py BLEND OUT NAME,NAME.. [MINZ]: lifts a standing person so the lowest point of the leg card never goes under MINZ (street is 0), frame by frame, bobs included."""
import bpy, sys, os
from mathutils import Vector
a = sys.argv[1:]; bpy.ops.wm.open_mainfile(filepath=a[0]); sc = bpy.context.scene; Z = float(a[3]) if len(a) > 3 else -.006; N = a[2].split(','); K = {n: {} for n in N}
for f in range(sc.frame_start, sc.frame_end + 1):
    sc.frame_set(f)
    for n in N:
        o = bpy.data.objects[n + '_body_blegs']; K[n][f] = max(0, Z - min((o.matrix_world @ Vector(c)).z for c in o.bound_box))
for n, t in K.items():
    w = bpy.data.objects[n + '_whole']; s = w.parent.matrix_world.to_scale().z if w.parent else 1; b = w.delta_location.z
    for f, v in t.items(): w.delta_location.z = b + v / s; w.keyframe_insert('delta_location', index=2, frame=f)
    print('FEETUP', n, '%.3f' % max(t.values()))
bpy.ops.wm.save_as_mainfile(filepath=a[1]); os._exit(0)
