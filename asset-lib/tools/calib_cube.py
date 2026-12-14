import bpy,sys
a=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,.5))
o=bpy.context.active_object;m=bpy.data.materials.new('white');m.use_nodes=True
p=m.node_tree.nodes['Principled BSDF'];v=float(a[1]);p.inputs['Base Color'].default_value=(v,v,v,1);p.inputs['Roughness'].default_value=.6
o.data.materials.append(m)
bpy.ops.export_scene.gltf(filepath=a[0],export_format='GLB')
