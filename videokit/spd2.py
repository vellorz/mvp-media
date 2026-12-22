import sys; sys.path.insert(0,'/home/user/vk')
from rig import *; from sets import *
sc=scene(0,40,(720,1280),6); S=Vector((.75,-.45,.38)).normalized()
def yard():
    sky((.03,.05,.22),(1.0,.45,.22),1.0,fill=(.42,.45,.75),fill_strength=.75); sun(S,3.2,(1,.62,.36),.03)
    ground((60,40),mats.cobbles('y_cob',(.34,.30,.27),(.23,.21,.20),(.07,.06,.06),.26))
    arcade(-14,14,6.5,mats.plaster('y_wall',(.50,.36,.24)),mats.stone('y_trim',(.56,.50,.42)),6.2,8,door=3)
    b=empty('BAL',(0,1.2,.0)); basket(b); balloon(b)
    for x in (-3.4,3.6): lamp_post((x,3.6,0))
    crate((.62,.46,.44),(-1.25,1.0,0),.15,label='OPTIQUE'); crate((.5,.4,.34),(-1.2,1.02,.445),-.1); crate((.8,.5,.4),(1.75,2.2,0),-.3)
    cloud((-60,160,46),60,3,(1,.62,.45),(.42,.30,.45),.35); cloud((50,190,60),80,5,(1,.62,.45),(.42,.30,.45),.35)
    return b
b=yard(); light(0,S,(1.05,.93,.82),(.50,.47,.58),(.80,.76,.84))
cam=Cam().shot(0,40,[(0,(0.1,-4.2,.75),(0,1.2,1.25),30),(39,(.6,-3.4,.9),(0,1.2,1.2),30)])
a=Actor('sci','baker3','extra3'); a.set(x=[(0,-.25)],y=[(0,1.2)],z=[(0,.05)],yaw=[(0,45)],face=[(0,'determined')]); a.arm[-1]=[(0,('w',(0.05,.80,.57)))]; a.nolegs=[(0,40)]; a.bake(0,40,cam.pos)
s=Actor('sail','extra2','extra2'); s.set(x=[(0,.30)],y=[(0,1.25)],z=[(0,.05)],yaw=[(0,-45)],face=[(0,'nervous')]); s.nolegs=[(0,40)]; s.bake(0,40,cam.pos)

cam.bake(); import time
def r(n):
    t=time.time(); bpy.ops.render.render(write_still=False); print('T',n,round(time.time()-t,1),flush=True)

c=sc.cycles; c.use_denoising=False; c.samples=1; sc.render.resolution_percentage=10
sc.frame_set(0); r('tiny warm'); sc.frame_set(1); r('tiny')
sc.world.cycles.sampling_method='NONE'; sc.frame_set(2); r('world none a'); sc.frame_set(3); r('world none')
for o in sc.objects:
    if 'cloud' in o.name: o.hide_render=True
sc.frame_set(4); r('noclouds a'); sc.frame_set(5); r('noclouds')
for o in sc.objects:
    if o.type=='CURVE' and not o.animation_data and o.name.split('.')[0] in('net','stay','hoop','surround','tube'): o.hide_render=True
sc.frame_set(6); r('nocurves a'); sc.frame_set(7); r('nocurves')
print('Timg',len(bpy.data.images),[tuple(i.size) for i in bpy.data.images][:6], sum(len(o.data.polygons) for o in sc.objects if o.type=='MESH'))
sc.render.use_persistent_data=False; sc.frame_set(8); r('nopersist')
