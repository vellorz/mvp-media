"""j2_sleevespoon.py : S09, after the flick (f744) the monk pulls the spoon up his sleeve (f745-748). After sleeves.py.   bpyrun.py -- X.blend j2_sleevespoon.py"""
import bpy, json, math
from mathutils import Vector, Matrix
O = bpy.data.objects; sc = bpy.context.scene; s = O['S06_monk_spoon']; L = O['S06_monk_lean']; h, b = O['S06_monk_h3-1'], O['S06_monk_b3b-1']; zs = [v.co.z for v in s.data.vertices]; new = {}
bowl = 1      # the bowl is the +z end
for f, u in ((745, .3), (746, .62), (747, .88), (748, 1)):
    sc.frame_set(f); I = s.parent.matrix_world.inverted(); H, E = I @ h.matrix_world.translation, I @ b.matrix_world.translation; d = (H - E); d.y = 0; d.normalize()
    ang = math.atan2(d.x, d.z) + (0 if bowl > 0 else math.pi); tip = H + d * .085; loc = tip - d * (max(zs) if bowl > 0 else -min(zs)) * s.scale.z; r0 = s.rotation_euler.y; ang = r0 + (ang - r0 + math.pi) % (2 * math.pi) - math.pi
    p = s.location.lerp(Vector((loc.x, -.047, loc.z)), u); new[f] = (p, r0 + (ang - r0) * u)
me = s.data      # the handle gets shorter while the cloth hides it: a whole spoon is longer than his forearm
if not me.shape_keys: s.shape_key_add(name='Basis', from_mix=False)
kb = me.shape_keys.key_blocks.get('up') or s.shape_key_add(name='up', from_mix=False); top = max(zs); cut = top - .55 * (top - min(zs))
for v, q in zip(me.vertices, kb.data): q.co = v.co; q.co.z = max(v.co.z, cut)
for f, x in ((744, 0), (745, .1), (746, .45), (747, .85), (748, 1)): kb.value = x; kb.keyframe_insert('value', frame=f)
for f, (p, r) in new.items():
    s.location = p; e = s.rotation_euler.copy(); e.y = r; s.rotation_euler = e; s.keyframe_insert('location', frame=f); s.keyframe_insert('rotation_euler', frame=f)
# f627-736: the spoon lay under the cloth of his own sleeve. Spoon and hand come towards the lens along the line of sight, so the picture keeps its place and the whole spoon is in front
sc.frame_set(467); hd = O['S06_monk_h3-1_hand']; dg = bpy.context.evaluated_depsgraph_get(); sl = O['S06_monk_sleeve-1']; W = {}
for f in range(627, 737):
    sc.frame_set(f); c = sc.camera; I = c.matrix_world.inverted(); near = lambda o, w: w([-(I @ (o.matrix_world @ v.co)).z for v in o.evaluated_get(dg).data.vertices])
    k = (near(sl, min) - .012) / near(s, max); e = c.matrix_world.translation; T = Matrix.Translation(e) @ Matrix.Scale(min(1, k), 4) @ Matrix.Translation(-e); W[f] = {o: (o.parent.matrix_world @ o.matrix_parent_inverse).inverted() @ T @ o.matrix_world for o in (s, hd)}
for o in (s, hd):
    for f in (626, 737):
        sc.frame_set(f); [o.keyframe_insert(p, frame=f) for p in ('location', 'rotation_euler', 'scale')]
    for f in W:
        l, q, z = W[f][o].decompose(); o.location, o.scale = l, z; o.rotation_euler = q.to_euler(o.rotation_mode, o.rotation_euler); [o.keyframe_insert(p, frame=f) for p in ('location', 'rotation_euler', 'scale')]
print('SLEEVESPOON_OK', bowl, s.parent.name, s.rotation_mode); bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
