"""tartspots.py: IN tartspots.py OUT - three round spots on a tart read as a skull (S15). Nine flat, uneven caramel patches instead."""
import bpy, sys, math, random
out = sys.argv[sys.argv.index('--') + 1]; at = ((0.008, 0.004), (-0.010, -0.006), (0.002, -0.014)); rnd = random.Random(7)
# x, y, length, width, turn: a scorched arc along the back edge, small freckles in front; no pair + one below
P = [(.004, .019, .0085, .0042, 8), (-.013, .015, .0062, .0036, 38), (.020, .008, .0060, .0030, -62), (-.001, .009, .0040, .0020, 20), (-.021, .001, .0046, .0026, 80),
     (.010, -.003, .0034, .0024, -30), (-.009, -.003, .0072, .0024, -12), (.021, -.009, .0030, .0020, 50), (-.014, -.016, .0036, .0022, -40)]
me = []
for k in range(3):
    v, f = [], []
    for x, y, a, b, t in P[k::3]:
        t = math.radians(t); n = 14; w = [1 + rnd.uniform(-.16, .16) for _ in range(n)]; s = len(v)
        for z in (-.001, .001):
            for i in range(n):
                u = 2 * math.pi * i / n; p, q = a * w[i] * math.cos(u), b * w[i] * math.sin(u)
                v.append((x + p * math.cos(t) - q * math.sin(t) - at[k][0], y + p * math.sin(t) + q * math.cos(t) - at[k][1], z))
        f += [tuple(s + i for i in reversed(range(n))), tuple(s + n + i for i in range(n))] + [(s + i, s + (i + 1) % n, s + n + (i + 1) % n, s + n + i) for i in range(n)]
    m = bpy.data.meshes.new('J4_burnt%d' % k); m.from_pydata(v, [], f); m.update(); me.append(m)
n = 0
for o in bpy.data.objects:
    if '_blister' in o.name and o.type == 'MESH':
        k = int(o.name.split('_blister')[1][0]); mt = o.data.materials[0]
        if not me[k].materials: me[k].materials.append(mt)
        o.data = me[k]; n += 1
bpy.ops.wm.save_as_mainfile(filepath=out); print('TARTSPOTS_OK', n)
