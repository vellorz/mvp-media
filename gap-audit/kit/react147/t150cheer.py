# G150 cheer test: whole-body cheer profile beside Rick #11 34.6
import sys,os,math; sys.path.insert(0,'/root/cc/src'); sys.path.insert(0,'/root/mm/gap-audit/kit/hat3d'); sys.path.insert(0,'/root/mm/gap-audit/kit/react147')
import bpy, lib as L, lib_faces_patch as LF, motion as MO, hat3d as H3, react as RX
LF.apply(L)   # blinks 573 + swap styles 574 in every test clip
OUT=sys.argv[sys.argv.index('--')+1]; N=30; W=8; D=0.40
sc=L.init(N); sc.frame_start=0; sc.frame_end=N-1
cam,tg=L.cam('S',85); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
ch=L.char('S0','teacher','S',(0,0,0),(0,N-1),'content',arms=('arm','arm'))
F=lambda k:k if any(x.split('@')[0]==k for x in ch['F']) else 'shock'
# v2: Rick #11 34.6 = ONE arm fist-pump (bent elbow, fist at head height), eyes-squeezed teeth grin; arm HELD (no hang return)
L.face(ch,W-2,F('eager')); L.face(ch,W,F('cheesy_grin'))
L.gesture(ch,1,W-1,'raise',inb=True)
RX.react(L,ch,W-1,2,'cheer',D=0.55)         # #11 34.6: 2 f dip, rise with the V arms, held
hp=ch['hp']; z0=hp.location.z
for i,f in enumerate(range(W+4,N,4)):        # held with small head bobs (G150), on ones, constant
    hp.location.z=z0+(-0.03 if i%2==0 else 0.0)*0.55; hp.keyframe_insert('location',index=2,frame=f)
for fc in hp.animation_data.action.fcurves:
    for k in fc.keyframe_points: k.interpolation='CONSTANT'
L.finish(ch)
L.kloc(cam,0,(0.1,-2.6,1.25)); L.kloc(tg,0,(0.18,0,1.25)); L.kloc(cam,W+4,(0.1,-2.6,1.25)); L.kloc(tg,W+4,(0.18,0,1.25)); L.kloc(cam,N-1,(0.15,-2.4,1.28)); L.kloc(tg,N-1,(0.24,0,1.28)); L._const(cam); L._const(tg)
gr=L.flat('ground',(0.62,0.45,0.32),0.9); L.box('ground',(0,2,-0.05),(12,12,0.1),gr)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.22,0.42,0.85,1); w.node_tree.nodes['Background'].inputs['Strength'].default_value=0.6
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(55),0,math.radians(-30))); s_=bpy.context.object.data; s_.energy=3.0; s_.use_shadow=False
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=12; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=540; r.resolution_y=960; sc.view_settings.view_transform='Standard'; r.fps=30
r.filepath=OUT+'/f_'; r.image_settings.file_format='PNG'; bpy.ops.render.render(animation=True)
