"""yard.py (J1, Q's review 01:06Z Dec 22): a finished monastery yard behind the open gate. Before, the gap between the threshold and gt_court
(y 3.65-7) was empty, so the court read as a floating slab. Adds ground, a low yard wall with a tiled coping and shrubs in front of it.
  bpyrun.py -- IN.blend yard.py OUT.blend"""
import bpy, sys
from mathutils import Vector
OUT = sys.argv[-1]; O = bpy.data.objects; M = bpy.data.materials; col = O['gt_court'].users_collection[0]
for o in [o for o in O if o.name.startswith('yard_')]: O.remove(o, do_unlink=True)
def box(n, lo, hi, mat):
    x0, y0, z0 = lo; x1, y1, z1 = hi; me = bpy.data.meshes.new('yard_' + n)
    v = [(x, y, z) for z in (z0, z1) for y in (y0, y1) for x in (x0, x1)]
    me.from_pydata(v, [], [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)]); me.materials.append(M[mat])
    uv = me.uv_layers.new(name='UVMap')
    for p in me.polygons:
        k = max(range(3), key=lambda i: abs(p.normal[i])); a = [i for i in range(3) if i != k]
        for li in p.loop_indices: c = me.vertices[me.loops[li].vertex_index].co; uv.data[li].uv = (c[a[0]], c[a[1]])
    o = O.new('yard_' + n, me); col.objects.link(o); return o
box('ground', (-4.09, 3.66, -.30), (3.89, 7.0, -.01), 'gt_setts')          # meets the court's front edge, same level
box('wall', (-4.09, 9.6, -.05), (3.89, 9.9, 1.75), 'gt_lime')
box('coping', (-4.09, 9.5, 1.75), (3.89, 10.0, 1.87), 'gt_roof')
box('bed', (-4.09, 9.05, -.05), (3.89, 9.6, .12), 'gt_soil')
src = [O['gt_towntree'], O['gt_towntree.001']]
for i, (x, y, z, s) in enumerate([(-2.9, 9.2, .5, .22), (-1.9, 9.25, .42, .17), (-.95, 9.2, .52, .21), (.15, 9.25, .4, .16), (1.1, 9.2, .5, .22), (2.2, 9.25, .42, .18), (3.1, 9.2, .5, .2), (-1.9, 11.2, 2.3, .5), (1.9, 11.4, 2.5, .55)]):
    t = src[i % 2]; o = O.new('yard_shrub%d' % i, t.data); col.objects.link(o)
    o.rotation_euler = (0, 0, i * 1.3); o.scale = t.matrix_world.to_scale() * s; o.location = (0, 0, 0); bpy.context.view_layer.update()
    c = sum((o.matrix_world @ Vector(q) for q in o.bound_box), Vector()) / 8; o.location = Vector((x, y, z)) - c
L = bpy.data.lights.new('yard_sky', 'AREA'); L.shape = 'RECTANGLE'; L.size = 7; L.size_y = 5; L.energy = 420; L.color = (1, .95, .84)   # the tall gate wall shades the yard
lo = O.new('yard_sky', L); col.objects.link(lo); lo.location = (0, 6.6, 5.2); lo.rotation_euler = (.45, 0, 0)
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('YARD_OK')
