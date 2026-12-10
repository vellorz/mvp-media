# per frame: lowest visible point of each character's leg geometry vs the floor under it (ray down, local casts on N_*/floor meshes)
import bpy, json, sys
from mathutils import Vector
sc = bpy.context.scene; O = bpy.data.objects; SH = json.loads(sc['shots'])
want = sys.argv[sys.argv.index('--') + 1].split(',')
dg = bpy.context.evaluated_depsgraph_get()
res = {}
for s in want:
    f1, f2 = SH[s]
    roots = [o for o in O if o.name.startswith(s + '_') and o.parent is None and o.type == 'EMPTY' and not o.name.endswith('_SHW')]
    for r in roots:
        legs = [o for o in r.children_recursive if o.type == 'MESH' and ('blegs' in o.name or 'bodysit' in o.name)]
        out = []
        prev = None
        for f in range(f1, f2 + 1, 3):
            sc.frame_set(f)
            vis = [o for o in legs if not o.hide_render]
            if not vis: continue
            o = vis[0]
            bb = [o.matrix_world @ Vector(c) for c in o.bound_box]
            zb = min(v.z for v in bb); c = sum(bb, Vector()) / 8
            hit, loc, n, i, ob, m = sc.ray_cast(dg, Vector((c.x, c.y, zb + .5)), Vector((0, 0, -1)))
            # skip own character meshes
            k = 0
            while hit and ob.name.startswith(r.name) and k < 10:
                hit, loc, n, i, ob, m = sc.ray_cast(dg, loc + Vector((0, 0, -1e-3)), Vector((0, 0, -1))); k += 1
            fz = loc.z if hit else None
            out.append((f, o.name.split(r.name)[-1], round(zb, 3), None if fz is None else round(fz, 3), ob.name if hit else None, round(c.x, 3), round(c.y, 3)))
        res[r.name] = out
print('FOOT', json.dumps(res))
