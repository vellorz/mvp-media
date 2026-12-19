import bpy
sc=bpy.context.scene
sc.view_settings.exposure=-0.2
for nm in ('N_treekey','N_treekey_CHR'): bpy.data.objects[nm].data.energy=300
n=0
for o in sc.objects:
    if o.type=='LIGHT' and ('_bounce' in o.name or '_fill' in o.name): o.data.energy*=1.0; n+=1
nt=sc.node_tree; comp=next(x for x in nt.nodes if x.bl_idname=='CompositorNodeComposite')
src=comp.inputs[0].links[0].from_socket
hs=nt.nodes.new('CompositorNodeHueSat'); hs.inputs['Saturation'].default_value=0.80
nt.links.new(src,hs.inputs['Image']); nt.links.new(hs.outputs[0],comp.inputs[0])
for v in nt.nodes:
    if v.bl_idname=='CompositorNodeViewer': nt.links.new(hs.outputs[0],v.inputs[0])
print('LIGHTB fills/bounces halved',n)
bpy.ops.wm.save_as_mainfile(filepath='/tmp/int_C.blend')
