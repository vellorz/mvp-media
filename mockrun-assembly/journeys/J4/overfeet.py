"""overfeet.py IN.blend OUT.blend F0 F1 WHO[,WHO] : when a walk stops, the body comes to rest over its own feet (owner 0:32: legs off to the right, body on the left).
The boy and father stopped with both feet ahead of them and stayed leaning on the air to the cut (S16 f1206-1210). The shoes stay where they are; hips, body and arms roll forward over them."""
import bpy, sys, re
from mathutils import Vector
A = sys.argv[sys.argv.index('--') + 1:]; O = bpy.data.objects; sc = bpy.context.scene; F0, F1 = int(A[1]), int(A[2]); END = sc.frame_end; sm = lambda t: t * t * (3 - 2 * t)
def vis(o, f): c = o.animation_data and o.animation_data.action and o.animation_data.action.fcurves.find('hide_render'); return not (c.evaluate(f) > .5 if c else o.hide_render)
for n in A[3].split(','):
    r = O[n]; W = [o for o in O if o.type == 'CURVE' and re.match(re.escape(n) + r'_wleg[+-]1F?(\.\d+)?$', o.name) and vis(o, END)]; print('OVERFEET', n, [o.name for o in W], 'other users of the leg data', [o.name for o in O if o.type == 'CURVE' and o.data in [w.data for w in W] and o not in W])
    fc = lambda o, i: [o.data.animation_data.action.fcurves.find('splines[0].points[%d].co' % i, index=a) for a in range(3)]
    old = {}; X = {}
    for f in range(F0, END + 2):
        sc.frame_set(f); X[f] = (r.matrix_world.copy(), r.location.copy())
        for o in W:
            for i in range(len(o.data.splines[0].points)): old[o.name, i, f] = o.matrix_world @ Vector([c.evaluate(f) for c in fc(o, i)])
    L = [o for o in W if 'F' not in o.name.split('_wleg')[1]]; foot = lambda o, f: min((old[o.name, i, f] for i in range(len(o.data.splines[0].points))), key=lambda p: p.z); top = lambda o, f: max((old[o.name, i, f] for i in range(len(o.data.splines[0].points))), key=lambda p: p.z)
    D = sum(((foot(o, END) - top(o, END)) for o in L), Vector()) / len(L); D.z = 0; rl = r.animation_data.action.fcurves; print('  feet ahead of the hips by', [round(x, 3) for x in D])
    for f in range(F0, END + 2):
        d = D * sm(min(1, (f - F0) / (F1 - F0)))
        for a in range(3): k = rl.find('location', index=a).keyframe_points.insert(f, X[f][1][a] + d[a]); k.interpolation = 'LINEAR'
    for f in range(F0, END + 2):
        sc.frame_set(f); d = D * sm(min(1, (f - F0) / (F1 - F0)))
        for o in W:
            m = re.sub('F(?=(\\.\\d+)?$)', '', o.name); q = O[m]; z0, z1 = foot(q, f).z, top(q, f).z; inv = o.matrix_world.inverted()
            for i in range(len(o.data.splines[0].points)):
                p = old[o.name, i, f]; h = 0 if o is not q else max(0, min(1, (p.z - z0) / (z1 - z0))); v = inv @ (p + d * h)
                for a, c in enumerate(fc(o, i)): k = c.keyframe_points.insert(f, v[a]); k.interpolation = 'LINEAR'
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=A[0]); print('OVERFEET_OK')
