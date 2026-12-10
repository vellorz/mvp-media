import bpy, json, sys, numpy as np
from mathutils import Vector
sc = bpy.context.scene; O = bpy.data.objects; SH = json.loads(sc['shots'])
a = sys.argv[sys.argv.index('--') + 1:]
cache = {}
def footrow(o):
    im = next((n.image for s in o.material_slots if s.material and s.material.use_nodes for n in s.material.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image), None)
    if im is None: return None
    if im.name not in cache:
        w, h = im.size; px = np.array(im.pixels[:]).reshape(h, w, 4)[:, :, 3]
        rows = np.nonzero(px.max(1) > .5)[0]       # bottom-up
        cache[im.name] = (rows.min() / h) if len(rows) else None
    return cache[im.name]
for spec in a:
    ch, fr = spec.split(':'); fs = [int(x) for x in fr.split('/')]
    r = O[ch]; legs = [o for o in r.children_recursive if o.type == 'MESH' and 'blegs' in o.name]
    for f in fs:
        sc.frame_set(f)
        for o in legs:
            if o.hide_render: continue
            bb = [o.matrix_world @ Vector(c) for c in o.bound_box]; z0 = min(v.z for v in bb); z1 = max(v.z for v in bb)
            fr_ = footrow(o)
            print('FT', ch, f, o.name.split(ch)[-1], 'foot z %.3f' % (z0 + fr_ * (z1 - z0)) if fr_ is not None else '?', 'root z %.3f' % r.matrix_world.translation.z)
