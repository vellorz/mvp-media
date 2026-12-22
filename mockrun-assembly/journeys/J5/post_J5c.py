# S19: the shop man's resting arm hangs from the shoulder beside the body, in front of it, never behind it
import bpy, math
O = bpy.data.objects; sc = bpy.context.scene; S = 'S19_shopman_'
def sm(a, b, f): u = max(0.0, min(1.0, (f - a) / float(b - a))); return u * u * (3 - 2 * u)
def fcs(n): return [next(c for c in O[S + n].animation_data.action.fcurves if c.data_path == 'location' and c.array_index == i) for i in range(3)]
def put(c, f, v):
    k = next(k for k in c.keyframe_points if abs(k.co.x - f) < .01); d = v - k.co.y; k.co.y = v; k.handle_left.y += d; k.handle_right.y += d
# side, frame of the good hanging pose, blend in over (a, b), blend out over (c, d)
for side, ref, (a, b), (c, d) in (('1', 1362, (1362, 1363), (1373, 1379)), ('-1', 1392, (1380, 1386), (1391, 1393))):
    AP = fcs('ap' + side)
    for n in ('b3', 'b3b', 'h3'):
        F = fcs(n + side)
        def pol(f):   # angle and distance from the shoulder, so the hand swings on an arc and the arm keeps its length
            x, z = F[0].evaluate(f) - AP[0].evaluate(f), F[2].evaluate(f) - AP[2].evaluate(f); return [math.atan2(z, x * int(side)), math.hypot(x, z), F[1].evaluate(f)]
        R, A, D = pol(ref), pol(a), pol(d); R[2] = min(R[2], -0.012); N = {}
        for f in range(a, d + 1):
            p, q, u = (A, R, sm(a, b, f)) if f <= c else (R, D, sm(c, d, f))
            t, r, y = (p[i] + (q[i] - p[i]) * u for i in range(3))
            N[f] = (AP[0].evaluate(f) + int(side) * r * math.cos(t), y, AP[2].evaluate(f) + r * math.sin(t))
        for f, v in N.items():
            for i, x in enumerate(F): put(x, f, v[i])
        for x in F: x.update()
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
print('J5C ok')
