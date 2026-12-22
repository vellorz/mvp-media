"""s13_step.py (track M, owner Dec 22 19:13Z, 0:34 "either his whole body moves, legs included, or he stays planted"; Q's REACH_AND_REST rule 1).
The man in green takes ONE real step to the tray (f1033-1042, one foot after the other), then stands planted and upright (lean about 4 degrees at most) and only his arm
works. His hand and the tart stay where they were at the tray and go along with his head at the bite. The painted leg card is cut in two halves so each foot can step.
  python bpyrun.py -- J4.blend s13_step.py OUT.blend     then hipfix.py --fix (legs under the hips), always last"""
import bpy, sys, os, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import beancard
from mathutils import Vector
OUT = sys.argv[sys.argv.index('--') + 1]; C = 'S13_shopman'; F0, F1 = 1026, 1077; STEP, KEEP = -.135, .30
O = bpy.data.objects; sc = bpy.context.scene
def ln(f, a, b): u = max(0., min(1., (f - a) / (b - a))); return u * u * (3 - 2 * u)
body = lambda f: ln(f, 1034, 1041); lead = lambda f: ln(f, 1033, 1038); trail = lambda f: ln(f, 1037, 1042); lift = lambda f, a, b: .045 * math.sin(math.pi * max(0., min(1., (f - a) / (b - a))))
tray = lambda f: ln(f, 1034, 1043) * (1 - ln(f, 1050, 1057)) + ln(f, 1066, 1073)      # 1 = hand stays at the tray, 0 = hand goes with the head
LEAN, HD, LEG = O[C + '_lean'], O[C + '_hp'], O[C + '_body_blegs']; A = [O[C + '_' + k + '1'] for k in ('ap', 'b3', 'b3b', 'h3')]
sc.frame_set(1040); X = LEG.matrix_world.to_3x3().col[0]; X.z = 0; X.normalize(); old = {}
SPOT = O['J4_tray_S13_tart2']; spot = {}
for f in range(F0, F1 + 1): sc.frame_set(f); spot[f] = SPOT.matrix_world.translation.copy(); old[f] = [o.matrix_world.translation.copy() for o in A] + [HD.matrix_world.translation.copy()]
roots = [O[C]] + [O[C + k] for k in ('_SHW', '_SHWL') if O.get(C + k) and not any(c.type.startswith('COPY') for c in O[C + k].constraints)]
print('ROOTS', [(o.name, o.parent and o.parent.name, [c.type for c in o.constraints], o.location[:]) for o in roots])
for o in roots:
    for f in range(1032, 1043): o.delta_location = X * STEP * body(f); o.keyframe_insert('delta_location', frame=f)
def scale_curve(o, path, idx):
    for c in o.animation_data.action.fcurves:
        if c.data_path == path and c.array_index == idx:
            V = {f: c.evaluate(f) for f in range(1030, F1 + 1)}
            for f, v in V.items(): k = 1 + (KEEP - 1) * ln(f, 1033, 1038); c.keyframe_points.insert(f, v * k, options={'FAST'}).interpolation = 'LINEAR'
            c.update()
for o in [LEAN] + [x for x in (O.get(C + '_lean_SHW'),) if x and x.animation_data and x.animation_data.action]: scale_curve(o, 'rotation_euler', 1); scale_curve(o, 'location', 0)
for f in range(1032, 1044): LEAN.delta_location = (0, 0, -.014 * math.sin(math.pi * ln(f, 1033, 1042))); LEAN.keyframe_insert('delta_location', frame=f)
GRAB = old[1046][3] - spot[1046]; back = lambda f: ln(f, 1068, 1075)      # on "burnt" the tart goes back to the very spot it came from
rec = []
for f in range(F0, F1 + 1):
    sc.frame_set(f); hd = HD.matrix_world.translation - old[f][4]; sd = A[0].matrix_world.translation - old[f][0]; h = hd * (1 - tray(f)); h = h.lerp(spot[f] + GRAB + X * .06 + Vector((0, 0, .012)) - old[f][3], back(f)) + Vector((0, 0, .03)) * math.sin(math.pi * back(f))
    for o, w, P in zip(A[1:], (.36, .70, 1.), old[f][1:4]): I = o.parent.matrix_world.inverted(); rec.append((o, f, I @ (P + sd.lerp(h, w)) - I @ o.matrix_world.translation + o.delta_location))
for o, f, d in rec: o.delta_location = d; o.keyframe_insert('delta_location', frame=f)
a = beancard.raw(beancard.image_of(LEG))[:, :, 3] > .05; h, w = a.shape; free = np.nonzero(~a.any(0))[0]; mid = [c for c in free if w * .3 < c < w * .7]; print('FREE columns between the legs', len(mid))
col = mid[len(mid) // 2] if mid else None
if col is None:
    R = {r: beancard._runs(a[r]) for r in range(h) if a[r].any()}; two = [v for v in R.values() if len(v) == 2]; lo = max(v[0][1] for v in two); hi = min(v[1][0] for v in two); print('gap', lo, hi, 'rows two', len(two), 'of', len(R)); col = (lo + hi) // 2
u = (col + .5) / w; sL = 1 if LEG.matrix_world.to_3x3().col[0].dot(X) > 0 else -1; sx = LEG.matrix_world.to_3x3().col[0].length; sz = LEG.matrix_world.to_3x3().col[2].length
for o in [LEG] + [x for x in (O.get(LEG.name + '_SHW'),) if x]:
    if o.data.users > 1: o.data = o.data.copy()
    m = o.data; V = [v.co.copy() for v in m.vertices]; x0, x1 = min(v.x for v in V), max(v.x for v in V); z0, z1 = min(v.z for v in V), max(v.z for v in V); y = V[0].y; xm = x0 + (x1 - x0) * u
    uv = {tuple(round(c, 4) for c in m.vertices[l.vertex_index].co): tuple(m.uv_layers[0].data[i].uv) for i, l in enumerate(m.loops)}
    U = lambda x, z: tuple(p + (q - p) * t for p, q, t in zip(min(uv.items(), key=lambda k: (k[0][0] - x0) ** 2 + (k[0][2] - z) ** 2)[1], min(uv.items(), key=lambda k: (k[0][0] - x1) ** 2 + (k[0][2] - z) ** 2)[1], [(x - x0) / (x1 - x0)] * 2))
    P = [(x0, z0), (xm, z0), (xm, z1), (x0, z1), (xm, z0), (x1, z0), (x1, z1), (xm, z1)]; n0 = m.polygons[0].normal.copy(); faces = [(0, 1, 2, 3), (4, 5, 6, 7)]
    mats = list(m.materials); name = m.uv_layers[0].name; m.clear_geometry(); m.from_pydata([(x, y, z) for x, z in P], [], faces); m.update()
    if m.polygons[0].normal.dot(n0) < 0: m.flip_normals()
    L = m.uv_layers.new(name=name)
    for i, l in enumerate(m.loops): L.data[i].uv = U(*P[l.vertex_index])
    o.shape_key_add(name='Basis')
    for nm, vs, d in (('stepL', (0, 1), (1, 0)), ('stepR', (4, 5), (1, 0)), ('liftL', (0, 1), (0, 1)), ('liftR', (4, 5), (0, 1))):
        k = o.shape_key_add(name=nm); k.slider_min, k.slider_max = -1, 1
        for i in vs: k.data[i].co = (P[i][0] + d[0], y, P[i][1] + d[1])
    B = m.shape_keys.key_blocks
    for f in range(1032, 1044):
        for nm, v in (('stepL', (lead(f) - body(f)) * STEP / sx * sL), ('stepR', (trail(f) - body(f)) * STEP / sx * sL), ('liftL', lift(f, 1033, 1038) / sz), ('liftR', lift(f, 1037, 1042) / sz)): B[nm].value = v; B[nm].keyframe_insert('value', frame=f)
for c in O['S12_monk_lean'].animation_data.action.fcurves:      # S12 (owner 0:32): the monk's bean slid 8 cm to each side over legs that stood still
    if c.data_path == 'location' and c.array_index == 0:
        for k in c.keyframe_points: k.co.y *= .4; k.handle_left.y *= .4; k.handle_right.y *= .4
        c.update()
sc.frame_set(1002); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('S13_STEP_OK')
