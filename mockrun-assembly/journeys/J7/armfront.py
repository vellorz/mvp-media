"""armfront.py: slide a near arm along the camera's lines of sight until it is in front of its own body. The picture of the arm stays the same,
only what covers what changes.   bpyrun.py -- IN.blend armfront.py OUT.blend OBJECT:F0-F1:K ...   (K = share of the way to the camera, .05)"""
import bpy, sys
a = sys.argv[sys.argv.index('--') + 1:]; O = bpy.data.objects; sc = bpy.context.scene; cam = sc.camera
ng = bpy.data.node_groups.new('ARMFRONT', 'GeometryNodeTree')
ng.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry'); ng.interface.new_socket('K', in_out='INPUT', socket_type='NodeSocketFloat'); ng.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
N = ng.nodes.new; L = ng.links.new
gi, go, sp, ps, oi, sub, sc_ = N('NodeGroupInput'), N('NodeGroupOutput'), N('GeometryNodeSetPosition'), N('GeometryNodeInputPosition'), N('GeometryNodeObjectInfo'), N('ShaderNodeVectorMath'), N('ShaderNodeVectorMath')
oi.transform_space = 'RELATIVE'; oi.inputs['Object'].default_value = cam; sub.operation = 'SUBTRACT'; sc_.operation = 'SCALE'
L(oi.outputs['Location'], sub.inputs[0]); L(ps.outputs[0], sub.inputs[1]); L(sub.outputs[0], sc_.inputs[0]); L(gi.outputs['K'], sc_.inputs['Scale'])
L(gi.outputs['Geometry'], sp.inputs['Geometry']); L(sc_.outputs[0], sp.inputs['Offset']); L(sp.outputs[0], go.inputs[0])
kid = next(i.identifier for i in ng.interface.items_tree if i.name == 'K')
for spec in a[1:]:
    n, r, k = spec.split(':'); f0, f1 = map(int, r.split('-')); o = O[n]; m = o.modifiers.get('ARMFRONT') or o.modifiers.new('ARMFRONT', 'NODES'); m.node_group = ng
    for f, v in ((f0 - 1, 0.), (f0, float(k)), (f1, float(k)), (f1 + 1, 0.)): m[kid] = v; m.keyframe_insert('["%s"]' % kid, frame=f)
    for fc in o.animation_data.action.fcurves:
        if 'ARMFRONT' in fc.data_path:
            for p in fc.keyframe_points: p.interpolation = 'CONSTANT'
    print('ARMFRONT_OK', n, r, k, [x.type for x in o.modifiers])
bpy.ops.wm.save_as_mainfile(filepath=a[0])
