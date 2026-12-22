"""fxclean.py (J4): bpyrun.py -- IN.blend fxclean.py OUT.blend : last look at the dust.
1. A step puff (fx_step_*) belongs on the ground: one that starts above GMAX (a raised walk foot was read as a landing) is switched off. Seen in S16 f1206: a grey blotch on the boy's face.
2. Floating dust (fx_dust) closer to the camera than NEAR metres is dropped: up there it is a white blob over a face, not dust."""
import bpy, sys, os
OUT = sys.argv[sys.argv.index('--') + 1]; NEAR = float(os.environ.get('NEAR', 2.6)); GMAX = float(os.environ.get('GMAX', .35)); sc = bpy.context.scene; off = []; n = 0
import re
P = {o.name: int(o.name.rsplit('_', 1)[1]) for o in bpy.data.objects if o.name.startswith('fx_step_') and re.search(r'_\d+$', o.name) and not o.name.endswith('_src')}
for f in sorted(set(P.values())):
    sc.frame_set(f + 2); z = {}
    for i in bpy.context.evaluated_depsgraph_get().object_instances:
        if i.is_instance and i.parent and P.get(i.parent.original.name) == f: z.setdefault(i.parent.original.name, []).append(i.matrix_world.translation.z)
    for k, v in z.items():
        n += 1
        if min(v) > GMAX:
            o = bpy.data.objects[k]; off.append((k, round(min(v), 2)))
            if o.animation_data and o.animation_data.action:
                for c in [c for c in o.animation_data.action.fcurves if c.data_path == 'hide_render']: o.animation_data.action.fcurves.remove(c)
            o.hide_render = o.hide_viewport = True
d = bpy.data.objects.get('fx_dust'); near = 0
if d and not d.modifiers[0].node_group.nodes.get('NEARCAM'):
    g = d.modifiers[0].node_group; N, L = g.nodes, g.links; ins = next(x for x in N if x.bl_idname == 'GeometryNodeInstanceOnPoints'); src = next(l for l in L if l.to_node == ins and l.to_socket.name == 'Points').from_socket
    cam = N.new('GeometryNodeInputActiveCamera'); inf = N.new('GeometryNodeObjectInfo'); inf.transform_space = 'RELATIVE'; pos = N.new('GeometryNodeInputPosition')
    ds = N.new('ShaderNodeVectorMath'); ds.operation = 'DISTANCE'; cmp = N.new('FunctionNodeCompare'); cmp.data_type = 'FLOAT'; cmp.operation = 'LESS_THAN'; cmp.inputs[1].default_value = NEAR
    dl = N.new('GeometryNodeDeleteGeometry'); dl.name = 'NEARCAM'; dl.domain = 'POINT'
    L.new(cam.outputs[0], inf.inputs['Object']); L.new(pos.outputs[0], ds.inputs[0]); L.new(inf.outputs['Location'], ds.inputs[1]); L.new(ds.outputs['Value'], cmp.inputs[0])
    L.new(src, dl.inputs['Geometry']); L.new(cmp.outputs[0], dl.inputs['Selection']); L.new(dl.outputs[0], ins.inputs['Points']); near = 1
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('FXCLEAN_OK', n, 'step puffs, off', off, 'near dust', near)
