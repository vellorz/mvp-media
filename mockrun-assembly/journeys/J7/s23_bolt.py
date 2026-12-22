"""s23_bolt.py IN OUT: the lock answers the key. An iron bolt on the lock plate slides into a keeper on the wall while the key turns (f1766-1773), overshoots a hair and stops."""
import bpy, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
IN, OUT = sys.argv[1:3]; bpy.ops.wm.open_mainfile(filepath=IN); sc = bpy.context.scene
from armset import twin
from mathutils import Matrix, Vector
O = bpy.data.objects; PLATE = O['S2_vault_lockplate']; DOOR = O['S23_private_door']; sc.frame_set(1770); Z = 1.052
steel = PLATE.data.materials[0].copy(); steel.name = 'S23_bolt_steel'; bs = steel.node_tree.nodes.get('Principled BSDF')
for l in list(bs.inputs['Base Color'].links): steel.node_tree.links.remove(l)
bs.inputs['Base Color'].default_value = (.42, .40, .38, 1); bs.inputs['Roughness'].default_value = .35
def box(name, lo, hi, mat, like, parent):
    me = bpy.data.meshes.new(name); c = [(lo[i] + hi[i]) / 2 for i in range(3)]; h = [(hi[i] - lo[i]) / 2 for i in range(3)]
    me.from_pydata([(x * h[0], y * h[1], z * h[2]) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); me.materials.append(mat)
    o = bpy.data.objects.new(name, me); twin(o, like); M = Matrix.Translation(c)
    if parent: o.parent = parent; o.matrix_parent_inverse = parent.matrix_world.inverted()
    o.matrix_basis = M; b = o.modifiers.new('b', 'BEVEL'); b.width = .002; b.segments = 2; return o
B = box('S23_bolt', (101.155, 1.274, Z - .010), (101.300, 1.284, Z + .010), steel, PLATE, DOOR)
iron = PLATE.data.materials[0]
for i, x in enumerate((101.165, 101.262)): box('S23_bolt_guide%d' % i, (x, 1.270, Z - .016), (x + .014, 1.2865, Z + .016), iron, PLATE, DOOR)
box('S23_bolt_keeper', (101.362, 1.268, Z - .020), (101.386, 1.2995, Z + .020), iron, PLATE, None)
x0 = B.location.x
for f, d in ((1697, 0), (1766, 0), (1768, .012), (1771, .070), (1772, .076), (1773, .072), (1798, .072)): B.location.x = x0 + d; B.keyframe_insert('location', index=0, frame=f)
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('BOLT_OK'); os._exit(0)
