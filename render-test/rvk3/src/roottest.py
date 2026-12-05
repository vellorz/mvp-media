# Arm-root test (owner Dec 5 13:45Z): five Rick poses, root auto (neck centre vs torso edge) on/off
import sys, math; sys.path.insert(0,'/root/cc/src')
import bpy, lib as L
a=sys.argv[sys.argv.index('--')+1:]; OUT=a[0]; AUTO=a[1]=='1'; KIND=a[2] if len(a)>2 else 'teacher'
sc=L.init(4); L.ARM2=True; L.ROOT_AUTO=AUTO
cam,tg=L.cam('T',50); cam.data.dof.use_dof=False; cam.location=(0,-9.0,1.0); tg.location=(0,0,1.0)
# (label, view, right (sh,el), left (sh,el))  Rick convention: sh + = outward, 90 horizontal; el inner angle
# hand targets (inward, up) from the torso-edge shoulder, metres
P=[('17_004 spear across','front',(0.05,-0.28),(0.08,-0.26)),
   ('25_042 hands together in front','front',(0.13,-0.24),(0.13,-0.26)),
   ('03_038 wave','front',(-0.16,0.26),(-0.04,-0.48)),
   ('25_034 3/4 sword up','3q',(0.12,-0.10),(-0.02,-0.48)),
   ('25_001 3/4 walk','3q',(0.10,-0.42),(-0.10,-0.42))]
X=[-2.4,-1.2,0,1.2,2.4]
for i,(lab,v,r,l) in enumerate(P):
    ch=L.char(f'C{i}',KIND,'T',(X[i],0,0),(0,4),'neutral',arms=('arm','arm')); ch['view']=v; ch['walk3q']=('walk' in lab)
    L.rhand(ch,1,0,*r,root=None if AUTO else 1.0); L.rhand(ch,-1,0,*l,root=None if AUTO else 1.0); L.finish(ch)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.80,0.78,0.74,1)
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=8; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=1500; r.resolution_y=600; sc.view_settings.view_transform='Standard'; sc.frame_set(1)
r.filepath=OUT; r.image_settings.file_format='PNG'
bpy.ops.render.render(write_still=True)
