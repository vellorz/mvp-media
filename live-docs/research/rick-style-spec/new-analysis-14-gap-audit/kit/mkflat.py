import bpy, math
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def mat(n,c):
    m=bpy.data.materials.new(n); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*c,1); return m
bpy.ops.mesh.primitive_plane_add(size=20); g=bpy.context.object; g.data.materials.append(mat('cobbles_slz',(0.3,0.3,0.32)))
bpy.ops.mesh.primitive_cube_add(size=2,location=(-3,6,1)); b=bpy.context.object; b.data.materials.append(mat('wood_rvk',(0.5,0.3,0.15)))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Strength'].default_value=0.45
bpy.ops.object.light_add(type='SUN',rotation=(0.8,0,0.5)); bpy.context.object.data.energy=3
bpy.ops.object.camera_add(location=(0,-6,1.5),rotation=(math.radians(82),0,0)); sc.camera=bpy.context.object
sc.render.engine='CYCLES'; sc.render.resolution_x=540; sc.render.resolution_y=960
bpy.ops.wm.save_as_mainfile(filepath='/root/gap/kit/flat.blend')
