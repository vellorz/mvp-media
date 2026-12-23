"""j2_sleevespoon.py : the held spoon stays whole in front of the sleeve, S08-S09. After sleeves_j2.py.   bpyrun.py -- X.blend j2_sleevespoon.py"""
import bpy, json, math
from mathutils import Vector, Matrix
O = bpy.data.objects; sc = bpy.context.scene; s = O['S06_monk_spoon']; L = O['S06_monk_lean']
# f627-748: the spoon lay under the cloth of his own sleeve. Spoon and hand come towards the lens along the line of sight, so the picture keeps its place and the whole spoon is in front
sc.frame_set(467); hd = O['S06_monk_h3-1_hand']; dg = bpy.context.evaluated_depsgraph_get(); sl = O['S06_monk_sleeve-1']; W = {}
for f in range(627, 749):
    sc.frame_set(f); c = sc.camera; I = c.matrix_world.inverted(); near = lambda o, w: w([-(I @ (o.matrix_world @ v.co)).z for v in o.evaluated_get(dg).data.vertices])
    k = (near(sl, min) - .012) / near(s, max); e = c.matrix_world.translation; T = Matrix.Translation(e) @ Matrix.Scale(min(1, k), 4) @ Matrix.Translation(-e); W[f] = {o: (o.parent.matrix_world @ o.matrix_parent_inverse).inverted() @ T @ o.matrix_world for o in (s, hd)}
for o in (s, hd):
    for f in (626,):
        sc.frame_set(f); [o.keyframe_insert(p, frame=f) for p in ('location', 'rotation_euler', 'scale')]
    for f in W:
        l, q, z = W[f][o].decompose(); o.location, o.scale = l, z; o.rotation_euler = q.to_euler(o.rotation_mode, o.rotation_euler); [o.keyframe_insert(p, frame=f) for p in ('location', 'rotation_euler', 'scale')]
print('SLEEVESPOON_OK', s.parent.name, s.rotation_mode); bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
