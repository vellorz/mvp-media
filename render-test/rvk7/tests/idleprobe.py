import bpy, json, sys
from bpy_extras.object_utils import world_to_camera_view as w2c
sc = bpy.context.scene; O = bpy.data.objects; SH = json.loads(sc['shots'])
W = 1080
out = {}
for s in sys.argv[sys.argv.index('--') + 1].split(','):
    f1, f2 = SH[s]; cam = O['cam_' + s]
    roots = [o for o in O if o.name.startswith(s + '_') and o.parent is None and o.type == 'EMPTY' and not o.name.endswith('_SHW') and O.get(o.name + '_hp')]
    parts = {r.name: [O[r.name + n] for n in ('_hp', '_h3-1', '_h31', '_lean') if O.get(r.name + n)] for r in roots}
    prev = {}
    res = {r.name: [] for r in roots}
    for f in range(f1, f2 + 1):
        sc.frame_set(f)
        cur = {r.name: [p.matrix_world.translation.copy() for p in parts[r.name]] for r in roots}
        if prev:
            for rn in res:
                sp = max(((w2c(sc, cam, a).to_2d() - w2c(sc, cam, b).to_2d()) * W).length for a, b in zip(cur[rn], prev[rn]))
                res[rn].append(round(sp, 2))
        prev = cur
    out[s] = res
print('IDLE', json.dumps(out))
