import sys, math; sys.path.insert(0,'/root/cc/src')
import bpy, lib as L
OUT=sys.argv[sys.argv.index('--')+1]
sc=L.init(4); cam,tg=L.cam('P',50); cam.data.dof.use_dof=False; cam.location=(0,-6.0,1.0); tg.location=(0,0,1.0)
try: L.FRONT_POSES|={'eye_wipe','mouth_cover','forehead','temple'}
except Exception as e: print('FP',e)
SET=[('temple','worried',(1,)),('eye_wipe','sad_tears',(1,)),('mouth_cover','shock',(1,-1)),('forehead','sigh',(1,))]
for i,(p,fc,sides) in enumerate(SET):
    ch=L.char(f'T{i}','teacher','P',(-1.65+i*1.1,0,0),(0,3),fc,arms=('arm','arm'))
    for sx in sides: L.gesture(ch,sx,1,p,inb=False)
    L.finish(ch,blink_every=999)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.8,0.78,0.74,1)
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(50),0,math.radians(25))); bpy.context.object.data.energy=2.5; bpy.context.object.data.use_shadow=False
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=8; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=1600; r.resolution_y=700; sc.view_settings.view_transform='Standard'
sc.frame_set(2); r.filepath=OUT; bpy.ops.render.render(write_still=True)
