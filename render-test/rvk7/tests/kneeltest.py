import bpy, sys
from mathutils import Vector
O=bpy.data.objects; sc=bpy.context.scene
F=740; sc.frame_set(F)
r=O['S11_grandma']
vis=[c for c in r.children_recursive if c.type=='MESH' and c.name.startswith('S11_grandma_body') and not c.hide_render]
print('VIS',[c.name for c in vis])
b=vis[0]; im=bpy.data.images.load('/root/p/sit/grandma_kneel.png')
for s in b.material_slots:
    m=s.material.copy(); s.link='OBJECT'; s.material=m
    for n in m.node_tree.nodes:
        if n.type=='TEX_IMAGE': n.image=im
bb=[b.matrix_world@Vector(c) for c in b.bound_box]; h=max(v.z for v in bb)-min(v.z for v in bb)
drop=float(sys.argv[-1])*h
for o in [O[x] for x in ('S11_grandma','S11_grandma_SHW') if x in O]: o.location.z-=drop; o.location.y-=0.9
print('DROP',drop)
bpy.ops.wm.save_as_mainfile(filepath='/root/p/kneel.blend')
c=O['cam_S11']; c.animation_data_clear(); c.constraints.clear()
g=O['S11_grandma_hp'].matrix_world.translation.copy(); sc.frame_set(F)
gp=O['S11_grandma'].matrix_world.translation.copy()
c.location=gp+Vector((0.3,-2.4,0.75)); d=(gp+Vector((0,0,0.45)))-c.location; c.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); c.data.lens=35
c.data.dof.use_dof=False
bpy.ops.wm.save_as_mainfile(filepath='/root/p/kneel.blend')
