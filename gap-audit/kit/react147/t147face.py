# G147 face life (owner Dec 7 17:55Z: "his facial expressions seem to always be moving ... his character even blinks").
# Rules 573 (irregular blinks, half-lids), 574 (swap styles: blink-cover / in-between / pop), 353 (angle drifts over a few frames).
import sys,os,math; sys.path.insert(0,'/root/cc/src')
import bpy, lib as L, lib_faces_patch as LF
OUT=sys.argv[sys.argv.index('--')+1]; MODE=os.environ.get('MODE','new'); N=90
if MODE=='new': LF.apply(L)
sc=L.init(N); sc.frame_start=0; sc.frame_end=N-1
cam,tg=L.cam('S',85); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
ch=L.char('S0','teacher','S',(0,0,0),(0,N-1),'content',arms=('arm','arm'))
ch['closeup']=True
if MODE=='old':
    for f,k in ((0,'content'),(30,'worried'),(55,'shock'),(75,'content')): L.face(ch,f,k)
    L.finish(ch,blink_every=999)
else:
    # held faces with small angle drifts (353) and expression changes in Rick's 3 swap styles (574)
    for f,k in ((0,'content@F'),(12,'content@R1'),(30,'worried@R1'),(42,'worried@F'),(55,'shock@F'),(64,'shock@L1'),(75,'content@L1'),(84,'content@F')): L.face(ch,f,k)
    LF.swap_all(ch,seed=7,inbetween={'shock':'beam_open','worried':'annoyed','content':'closed_annoyed'})
    L.finish(ch)
print('FACESEQ',sorted(ch['faces'])[:40])
L.kloc(cam,0,(0.0,-1.55,1.12)); L.kloc(tg,0,(0,0,1.10)); L.kloc(cam,N-1,(0.0,-1.40,1.13)); L.kloc(tg,N-1,(0,0,1.11))
gr=L.flat('ground',(0.62,0.45,0.32),0.9); L.box('ground',(0,2,-0.05),(12,12,0.1),gr)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.22,0.42,0.85,1); w.node_tree.nodes['Background'].inputs['Strength'].default_value=0.6
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(55),0,math.radians(-30))); s_=bpy.context.object.data; s_.energy=3.0; s_.use_shadow=False
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=6; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=540; r.resolution_y=960; sc.view_settings.view_transform='Standard'; r.fps=30
r.filepath=OUT+'/f_'; r.image_settings.file_format='PNG'; bpy.ops.render.render(animation=True)
