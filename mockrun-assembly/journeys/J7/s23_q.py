"""s23_q.py (review Q101, Q102): near arm drawn in front of the coat; light leaking round the open door dies as the door shuts.
  bpyrun.py -- X.blend s23_q.py OUT.blend [PUSH]"""
import bpy, sys
a = sys.argv[sys.argv.index('--') + 1:]; PUSH = float(a[1]) if len(a) > 1 else .08
sc = bpy.context.scene; C = 'S23_baker'
def info(o): return (o.name, o.parent and o.parent.name, o.parent_type, tuple(round(v, 3) for v in o.delta_location))
sc.frame_set(1761); bpy.context.view_layer.update(); cam = sc.camera.matrix_world.translation
for n in ('_n31', '_h31_hand', '_h31_hand_open', '_n3cap1'):
    o = bpy.data.objects[C + n]; print('INFO', info(o), [c.type for c in o.constraints], [m.type for m in o.modifiers])
    if o.type == 'CURVE': print('  sk', bool(o.data.shape_keys), 'bevel', o.data.bevel_depth, 'anim', bool(o.data.animation_data), [h.name for h in o.modifiers][:3])
for n in ('_noodle1',): o = bpy.data.objects[C + n]; print('INFO', info(o), o.data.bevel_depth)
l = bpy.data.objects['S2_vault_door_leak'].data; e = l.energy; print('LEAK', e, bool(l.animation_data))
if l.animation_data: l.animation_data_clear()
for f, v in ((1697, e), (1711, e), (1718, 0.0)): l.energy = v; l.keyframe_insert('energy', frame=f)
# push along the baker's own depth axis (root faces the camera). The arm curve is driven by hooks, so its object offset does nothing: move the points after the hooks
o = bpy.data.objects[C + '_n31']; ng = bpy.data.node_groups.new('arm_forward', 'GeometryNodeTree')
ng.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry'); ng.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
i = ng.nodes.new('NodeGroupInput'); u = ng.nodes.new('NodeGroupOutput'); sp = ng.nodes.new('GeometryNodeSetPosition'); sp.inputs['Offset'].default_value = (0, -PUSH, 0)
ng.links.new(i.outputs[0], sp.inputs['Geometry']); ng.links.new(sp.outputs['Geometry'], u.inputs[0])
m = o.modifiers.new('arm_forward', 'NODES'); m.node_group = ng
root = o.matrix_world.to_3x3()
for n in ('_h31_hand', '_h31_hand_open'):
    h = bpy.data.objects[C + n]; v = h.parent.matrix_world.to_3x3().inverted() @ (root @ __import__('mathutils').Vector((0, -PUSH, 0))); h.delta_location = v
bpy.ops.wm.save_as_mainfile(filepath=a[0]); print('S23Q_OK')
