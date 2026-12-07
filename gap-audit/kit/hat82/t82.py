# G82 fall + hat hang test on the teacher rig: body pitches forward about the feet (rigid card, accelerating, ~10 f), hat hangs
import sys,os,math; sys.path.insert(0,'/root/cc/src'); sys.path.insert(0,'/root/mm/gap-audit/kit/startle78')
import bpy, lib as L, hatfx as H, json
OUT=sys.argv[sys.argv.index('--')+1]; N=40; T=8
sc=L.init(N); sc.frame_start=0; sc.frame_end=N-1
cam,tg=L.cam('S',80); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
ch=L.char('S0','teacher','S',(0,0,0),(0,N-1),'neutral',arms=('arm','arm'))
for f,k in ((T,'shock'),(T+12,'dizzy')): ch['faces'].append((f,k))
L.finish(ch)
piv=bpy.data.objects.new('piv',None); bpy.context.scene.collection.objects.link(piv); piv.location=(0.1,0,0)
r=ch['root']; mw=r.matrix_world.copy(); r.parent=piv; r.matrix_parent_inverse=piv.matrix_world.inverted()
ang=[0,0,2,5,9,14,20,27,35,44,54,64,73,80,84,86,84,84]   # accelerating tip, overshoot 2 deg on the landing frame, settle
for i,a in enumerate(ang):
    piv.rotation_euler=(0,math.radians(a),0); piv.location=(0.1,0,0.05*max(0,a-60)/26); piv.keyframe_insert('rotation_euler',frame=T-1+i); piv.keyframe_insert('location',frame=T-1+i)
for fc in piv.animation_data.action.fcurves:
    for k in fc.keyframe_points: k.interpolation='CONSTANT'
HK='/root/mm/gap-audit/kit/hatkit/cards/'; m=json.load(open(HK+'hats_meta.json'))['cowboy']; D=0.55; HS=0.82
hat=L.plane('hat',(0,0,0),HS*m['w_D']*D,HS*m['h_D']*D,L.card_mat('hatmat',HK+'cowboy.png'))
x0=HS*m['cx_D']*D; z0=1.191+HS*m['cy_D']*D-0.02
for f in range(T+1): H._key(hat,f,x0,z0,0)
H.hang(hat,T+1,x0,z0,D,n=N-T-1,side=1)
L.kloc(cam,0,(0.0,-4.2,0.8)); L.kloc(tg,0,(0.0,0,0.75)); L.kloc(cam,T+4,(0.0,-4.2,0.8)); L.kloc(tg,T+4,(0.0,0,0.75)); L.kloc(cam,T+20,(0.55,-4.0,0.6)); L.kloc(tg,T+20,(0.55,0,0.4))
gr=L.flat('ground',(0.62,0.48,0.30),0.9); L.box('ground',(0,2,-0.05),(12,12,0.1),gr)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.25,0.45,0.8,1)
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(55),0,math.radians(-30))); s_=bpy.context.object.data; s_.energy=3.0; s_.use_shadow=False
sc.camera=cam; rr=sc.render; rr.engine='CYCLES'; sc.cycles.samples=6; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
rr.resolution_x=540; rr.resolution_y=960; sc.view_settings.view_transform='Standard'; rr.fps=30
rr.filepath=OUT+'/f_'; rr.image_settings.file_format='PNG'; bpy.ops.render.render(animation=True)
