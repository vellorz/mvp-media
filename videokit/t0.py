import sys,os; sys.path.insert(0,'/home/user/vk')
from rig import *
sc=scene(0,60,(720,900),8)
bpy.ops.mesh.primitive_plane_add(size=30); g=bpy.context.object; m=bpy.data.materials.new('g'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.5,.38,.22,1); g.data.materials.append(m)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.3,.5,.9,1); w.node_tree.nodes['Background'].inputs[1].default_value=.5
l=bpy.data.lights.new('s','SUN'); l.energy=4; l.angle=.02; o=bpy.data.objects.new('s',l); sc.collection.objects.link(o); o.rotation_euler=Vector((-.6,-.5,.6)).to_track_quat('Z','Y').to_euler()
light(0,(-.6,-.5,.6))
cam=Cam().shot(0,60,[(0,(0,-5,.9),(0,0,.75),50)])
A=[]
for i,(h,b,y,fc) in enumerate((('baker3','extra3',0,'neutral'),('baker3','extra3',45,'shock'),('extra2','extra2',-45,'grin'),('soldier','soldier',75,'angry'),('dad','dad',180,'neutral'))):
    a=Actor('t%d'%i,h,b); a.set(x=[(0,-1.0+i*.5)],y=[(0,0.)],yaw=[(0,y)],face=[(0,fc)])
    if i==1: a.arm[-1]=[(0,('at',.15,.38))]
    if i==3: a.set(x=[(0,.5),(40,1.2,'lin')]); a.walk(0,40,8)
    if i==0: a.arm[1]=[(0,('hip',))]
    a.bake(0,60,cam.pos); A.append(a)
cam.bake()
for f in (0,14):
    sc.frame_set(f); sc.render.filepath='/home/user/vk/t0_%d.png'%f; bpy.ops.render.render(write_still=True)
