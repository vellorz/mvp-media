# real-rig test of the 623 patch: teacher shrug, 3 f rise (inb_frames=2), held, return on the next phrase (f24)
import sys,os,math; sys.path.insert(0,'/root/cc/src'); sys.path.insert(0,'/root/mm/gap-audit/kit/gest75')
import bpy, lib as L, gesture623 as G
OUT=sys.argv[sys.argv.index('--')+1]; MODE=os.environ.get('MODE','new'); N=30
sc=L.init(N); sc.frame_start=0; sc.frame_end=N-1
cam,tg=L.cam('S',85); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
ch=L.char('S0','teacher','S',(0,0,0),(0,N-1),'neutral',arms=('arm','arm'))
if MODE=='new':
    G.apply(L)
    for sx in (-1,1): L.gesture(ch,sx,2,os.environ.get('POSE','shrug'),inb_frames=2)
    for sx in (-1,1): L.gesture(ch,sx,24,'hang')
else:
    for sx in (-1,1): L.gesture(ch,sx,2,'shrug')
    for sx in (-1,1): L.gesture(ch,sx,18,'hang')
for f,k in ((1,'shock'),(8,'worried'),(13,'deadpan'),(18,'shock')) if MODE=='new' else ((1,'shock'),):
    ch['faces'].append((f,k))
if os.environ.get("REACT")=="1":
    sys.path.insert(0,"/root/mm/gap-audit/kit/react147"); import react as RX; RX.react(L,ch,2,4,"shrug",hold_to=23)
L.finish(ch)
L.kloc(cam,0,(0.0,-2.1,0.95)); L.kloc(tg,0,(0,0,0.92)); L.kloc(cam,2,(0.0,-2.1,0.95)); L.kloc(tg,2,(0,0,0.92)); L.kloc(cam,12,(0.0,-1.8,0.97)); L.kloc(tg,12,(0,0,0.95)); L._const(cam); L._const(tg)
gr=L.flat('ground',(0.30,0.22,0.30),0.9); L.box('ground',(0,2,-0.05),(12,12,0.1),gr)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.10,0.14,0.26,1)
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(55),0,math.radians(-30))); s_=bpy.context.object.data; s_.energy=3.0; s_.use_shadow=False
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=6; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=540; r.resolution_y=960; sc.view_settings.view_transform='Standard'; r.fps=30
r.filepath=OUT+'/f_'; r.image_settings.file_format='PNG'; bpy.ops.render.render(animation=True)
