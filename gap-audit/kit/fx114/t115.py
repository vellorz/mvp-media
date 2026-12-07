# G115 probe beside Rick #14 33.6-36.5 s (87 f): asleep + rising Zs, staged wake, startle hop. One continuous shot, slow pull-back.
# Rick keys (30 fps from 33.6): 'dropped.' f19; ONE eye opens f45 (+~9 f after 'another.' onset f40... G114: +9 f after event);
# both eyes f50 ; 'eight' f76: hop up 2 f (f74-76), hang 3 f, down 2 f; face startle 1 f before body.
import sys,math; sys.path.insert(0,'/root/cc/src'); sys.path.insert(0,'/root/mm/gap-audit/kit/fx114')
import bpy, lib as L, motion as MO, zfx
OUT=sys.argv[sys.argv.index('--')+1]; N=87
sc=L.init(N); sc.frame_start=0; sc.frame_end=N-1
cam,tg=L.cam('S',35); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
ch=L.char('S0','teacher','S',(0,0,0),(0,N-1),'asleep',arms=('arm','arm'))
MO.COMBOS['zz']=dict(status='MEASURED',events=[dict(at=0,ch='face',v='asleep')])
L.combo(ch,0,'zz',1,face='asleep')
L.face(ch,45,'wink'); L.face(ch,50,'stunned'); L.face(ch,73,'startle'); L.face(ch,80,'shock')
L.finish(ch,blink_every=999)
r=ch['root']; z0=r.location.z
for f,dz in ((0,0),(73,0),(75,0.16),(78,0.16),(80,0),(N-1,0)):
    r.location.z=z0+dz; r.keyframe_insert('location',index=2,frame=f)
for fc in r.animation_data.action.fcurves:
    if fc.data_path=='location':
        for k in fc.keyframe_points: k.interpolation='LINEAR'
import os; HEADTOP=float(os.environ.get('HEADTOP','1.45'))
zfx.emit_z((0.06,-0.05,HEADTOP-0.05), 0, 22, rise=0.03, size=0.2, drift=0.002, c0=(0.20,0.20,0.36), c1=(0.06,0.05,0.10), font='/root/mm/gap-audit/kit/fonts/Poppins-ExtraBold.ttf')
# camera: medium on the head, slow continuous pull-back + slight crane up (Rick #14 shot)
L.kloc(cam,0,(0,-0.85,1.25)); L.kloc(tg,0,(0,0,1.22)); L.kloc(cam,N-1,(0,-3.0,1.45)); L.kloc(tg,N-1,(0,0,1.0))
gr=L.flat('ground',(0.28,0.3,0.55),0.9); L.box('ground',(0,2,-0.05),(14,14,0.1),gr)
L.box('wall',(0,1.2,1.2),(2.2,0.2,2.6),L.flat('wallb',(0.35,0.38,0.7),0.9))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.12,0.16,0.45,1)
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(55),0,math.radians(-30))); s_=bpy.context.object.data; s_.energy=2.2; s_.use_shadow=False
sc.camera=cam; rr=sc.render; rr.engine='CYCLES'; sc.cycles.samples=6; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
rr.resolution_x=540; rr.resolution_y=960; sc.view_settings.view_transform='Standard'; rr.fps=30
rr.filepath=OUT+'/f_'; rr.image_settings.file_format='PNG'
if '--still' in sys.argv:
    for f in (0,14,46,76): sc.frame_set(f); rr.filepath=OUT+f'/still{f}.png'; bpy.ops.render.render(write_still=True)
else: bpy.ops.render.render(animation=True)
