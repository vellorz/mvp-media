import sys,os,math; sys.path.insert(0,'/root/cc/src'); sys.path.insert(0,'/root/g133/kit')
import bpy, lib as L, lie133 as LI
OUT=sys.argv[sys.argv.index('--')+1]; MODE=os.environ.get('MODE','back'); N=2
sc=L.init(N); sc.frame_start=0; sc.frame_end=0
cam,tg=L.cam('S',50); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
ch=L.char('S0','teacher','S',(0,0,0),(0,N-1),'neutral',arms=('arm','arm')); L.finish(ch, blink_every=999)
LI.lie(ch,MODE)
if MODE=='back': L.kloc(cam,0,(0.0,0.55,3.2)); L.kloc(tg,0,(0.0,0.62,0))
else: L.kloc(cam,0,(1.3,-1.6,0.25)); L.kloc(tg,0,(0.4,0,0.12))
gr=L.flat('ground',(0.35,0.6,0.25),0.9); L.box('ground',(0,0,-0.05),(12,12,0.1),gr)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.25,0.45,0.8,1)
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(30),0,math.radians(-30))); bpy.context.object.data.energy=3.0
sc.camera=cam; rr=sc.render; rr.engine='CYCLES'; sc.cycles.samples=8; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
rr.resolution_x=540; rr.resolution_y=960; sc.view_settings.view_transform='Standard'
rr.filepath=OUT+'/'+MODE+'.png'; rr.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True)
