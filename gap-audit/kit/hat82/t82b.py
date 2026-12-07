# G82b fall rebuilt from Rick #07 16.9 s keys: torso bends at the hip first, legs planted, head kept readable, legs leave late,
# accelerating, lands flat on frame 13 with a 1 f squash; hat hangs (hatfx.hang). Two-segment rig = lib split (whole at the feet, lean at the hip).
import sys,os,math; sys.path.insert(0,'/root/cc/src'); sys.path.insert(0,'/root/mm/gap-audit/kit/startle78')
import bpy, lib as L, motion as MO, hatfx as H, json
OUT=sys.argv[sys.argv.index('--')+1]; N=40; T=9
sc=L.init(N); sc.frame_start=0; sc.frame_end=N-1
cam,tg=L.cam('S',80); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
ch=L.char('S0','teacher','S',(0,0,0),(0,N-1),'neutral',arms=('arm','arm'))
MO.COMBOS['fall_face']=dict(status='MEASURED',events=[dict(at=0,ch='face',v='shock'),dict(at=T+13-(T-3),ch='face',v='dizzy')])
L.combo(ch,T-3,'fall_face',1,face='neutral')
wh=ch['split']['whole']; ln=ch['lean']; hp=ch['hp']; top=ch['top']
K=[(0,0,0),(3,6,-3),(6,12,-6),(10,18,-10),(15,22,-12),(21,24,-14),(28,25,-15),(36,24,-15),(45,22,-14),(55,18,-12),(65,14,-10),(74,10,-6),(82,6,-2),(88,2,0),(90,0,0)]
for f in range(0,T): L.krot(wh,f,(0,0,0)); L.kloc(wh,f,(0,0,0)); L.krot(ln,f,(0,0,0)); L.krot(hp,f,(0,0,0))
for i,(a,b,c) in enumerate(K):
    f=T+i; tot=a+b
    L.krot(wh,f,(0,math.radians(a),0)); L.kloc(wh,f,(0.0,0,0.21*max(0.0,(a-55)/35)))
    L.krot(ln,f,(0,math.radians(b),0)); L.krot(hp,f,(0,math.radians(c),0))
    if i==13: L.kscale(wh,f-1,(1,1,1)); L.kscale(wh,f,(1.06,1,0.9)); L.kscale(wh,f+1,(1,1,1))
for o in (wh,ln,hp): L._const(o)
# arms hang plumb (gravity) while the body tips (Rick #07 f14-f20), 70 % of the tilt, then lie along the body on impact
for sx in (-1,1):
    L._piv_hold(ch,sx,T-1,-8)
    for i,(a,b,c) in enumerate(K[:13]): L._piv_hold(ch,sx,T+i,-8-0.7*(a+b)*sx)
    L._piv_hold(ch,sx,T+13,-8)
L.finish(ch)
# dust burst on impact (world card, grows over 6 f then fades by hiding), Rick #07 f15-f22
du=L.plane('dust',(0,0,0),0.5,0.5,L.card_mat('dustmat','/root/cc/tex/fx_dust.png',emit=0.6))
for i,(sc_,vis) in enumerate([(0.01,0),(0.6,1),(0.9,1),(1.1,1),(1.25,1),(1.35,1),(1.4,1),(1.4,0)]):
    f=T+12+i; du.location=(0.75,0.03,0.10+0.03*i); du.scale=(sc_*2.4,1,sc_*1.2); du.hide_render=not vis
    du.keyframe_insert('location',frame=f); du.keyframe_insert('scale',frame=f); du.keyframe_insert('hide_render',frame=f)
du.hide_render=True; du.keyframe_insert('hide_render',frame=0)
L._const(du)
HK='/root/mm/gap-audit/kit/hatkit/cards/'; m=json.load(open(HK+'hats_meta.json'))['cowboy']; D=0.55; HS=0.82
hat=L.plane('hat',(0,0,0),HS*m['w_D']*D,HS*m['h_D']*D,L.card_mat('hatmat',HK+'cowboy.png'))
x0=HS*m['cx_D']*D; z0=1.191+HS*m['cy_D']*D-0.02
for f in range(T+1): H._key(hat,f,x0,z0,0)
H.hang(hat,T+1,x0,z0,D,n=N-T-1,side=1)
L.kloc(cam,0,(0.0,-4.0,0.8)); L.kloc(tg,0,(0.0,0,0.75)); L.kloc(cam,T+3,(0.0,-4.0,0.8)); L.kloc(tg,T+3,(0.0,0,0.75)); L.kloc(cam,T+18,(0.42,-3.7,0.62)); L.kloc(tg,T+18,(0.47,0,0.45))
gr=L.flat('ground',(0.62,0.48,0.30),0.9); L.box('ground',(0,2,-0.05),(12,12,0.1),gr)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.25,0.45,0.8,1)
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(55),0,math.radians(-30))); s_=bpy.context.object.data; s_.energy=3.0; s_.use_shadow=False
sc.camera=cam; rr=sc.render; rr.engine='CYCLES'; sc.cycles.samples=6; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
rr.resolution_x=540; rr.resolution_y=960; sc.view_settings.view_transform='Standard'; rr.fps=30
sc.frame_set(T+15); print('DUST',du.hide_render,tuple(round(v,2) for v in du.matrix_world.translation),tuple(du.scale))
rr.filepath=OUT+'/f_'; rr.image_settings.file_format='PNG'; bpy.ops.render.render(animation=True)
