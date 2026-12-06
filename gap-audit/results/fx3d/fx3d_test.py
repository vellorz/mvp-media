import bpy, sys, math; sys.path.insert(0,'/root/mm/gap-audit/kit'); import fx3d
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=24
bpy.ops.mesh.primitive_plane_add(size=20); g=bpy.context.object; m=bpy.data.materials.new('g'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0.55,0.42,0.28,1); g.data.materials.append(m)
fx3d.dust_puff('dust',(-0.8,0,0.1),2,30,0.45); fx3d.smoke('smoke',(0.9,0.5,0.2),2,70,0.5); fx3d.sparks('spark',(0,-0.3,0.6),2,15)
bpy.ops.object.camera_add(location=(0,-4,1.0),rotation=(math.radians(84),0,0)); sc.camera=bpy.context.object
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(45),0,math.radians(30))); bpy.context.object.data.energy=1.6
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.45,0.65,0.95,1)
sc.render.resolution_x=540; sc.render.resolution_y=540; sc.view_settings.view_transform='Standard'
for f in (4,8,14,24,40):
    sc.frame_set(f); sc.render.filepath=f'/root/gap/fx/f{f:02d}.png'; bpy.ops.render.render(write_still=True)
