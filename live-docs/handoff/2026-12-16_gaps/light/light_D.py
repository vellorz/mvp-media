import bpy
exec(open('/tmp/light_C.py').read().replace("bpy.ops.wm.save_as_mainfile(filepath='/tmp/int_C.blend')",""))
m=bpy.data.materials['ceil600']; b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
if not b.inputs['Base Color'].is_linked: b.inputs['Base Color'].default_value=(0.20,0.13,0.08,1)
else:
    N,L=m.node_tree.nodes,m.node_tree.links; src=b.inputs['Base Color'].links[0].from_socket
    mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs['Factor'].default_value=1.0; mx.inputs[7].default_value=(0.32,0.26,0.22,1)
    L.new(src,mx.inputs[6]); L.new(mx.outputs[2],b.inputs['Base Color']); print('CEIL multiplied')
b.inputs['Roughness'].default_value=0.9
bpy.ops.wm.save_as_mainfile(filepath='/tmp/int_D.blend')
