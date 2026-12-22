import sys; sys.path.insert(0,'/home/user/vk')
from rig import *
sc=scene(0,60,(1000,1000),6); bpy.ops.mesh.primitive_plane_add(size=30); g=bpy.context.object; m=bpy.data.materials.new('g'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.4,.45,.25,1); g.data.materials.append(m)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.3,.5,.9,1)
light(0,(-.6,-.5,.6)); cam=Cam().shot(0,60,[(0,(0,-5,.9),(0,0,.75),50)])
for i,(h,b,y,fc,ht,wd,z) in enumerate((('crowd1','extra3',0,'determined','tophat',.62,.26),('crowd1','extra3',45,'shock','tophat_hole',.62,.26),('extra2','extra2',-45,'grin','matelot',.46,.29),('shopman','enemy',0,'angry','spike',.50,.255),('crowd3','enemy',75,'stern','spike',.50,.255),('gran','red',45,'smile','eclipse',.40,.135),('customer','plum',0,'smile','eclipse2',.40,.135),('crowd4','navy',-45,'smile','cap',.47,.25))):
    a=Actor('t%d'%i,h,b); a.set(x=[(0,-1.4+(i%4)*.9)],y=[(0,0. if i<4 else .0)],z=[(0,.0 if i<4 else 1.45)],yaw=[(0,y)],face=[(0,fc)]); a.hat(ht,wd,z); a.bake(0,60,cam.pos)
cam.sh=[(0,60,[(0,(0,-7.6,1.5),(0,0,1.45),50)],None)]
cam.bake(); sc.frame_set(3); sc.render.filepath='/home/user/vk/t1.png'; bpy.ops.render.render(write_still=True)
