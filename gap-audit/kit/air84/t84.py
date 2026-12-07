# G84 knocked-flying test (Rick #16 31.6 s): hitter swings in 2 f and holds the follow-through; puff on the contact frame;
# victim tumbles ~45 deg/f, up and away, exits in ~5 f; hat launched
import sys,os,math,json; sys.path.insert(0,'/root/cc/src'); sys.path.insert(0,'/root/mm/gap-audit/kit/startle78')
import bpy, lib as L, motion as MO, hatfx as H
OUT=sys.argv[sys.argv.index('--')+1]; N=30; C=12
sc=L.init(N); sc.frame_start=0; sc.frame_end=N-1
cam,tg=L.cam('S',50); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
a=L.char('S0','teacher','S',(-0.45,0,0),(0,N-1),'smug',arms=('arm','arm'))
b=L.char('S1','priest','S',(0.35,0,0),(0,N-1),'neutral',arms=('arm','arm'))
L.gesture(a,1,C-6,'windup'); L.gesture(a,1,C-1,'swing')       # wind-up held, then the swing lands on the contact frame (1 in-between)
a['faces'].append((C-6,'angry_squint')); b['faces'].append((C,'shock'))
MO.COMBOS['kf']=dict(status='MEASURED',events=[dict(at=0,ch='face',v='shock'),dict(at=0,ch='fx',v=['puff','head',-0.25,0.0,0.45,3])])
L.combo(b,C,'kf',1,face='neutral')
wh=b['split']['whole']
for f in range(C+1): L.krot(wh,f,(0,0,0)); L.kloc(wh,f,(0,0,0))
for i in range(1,8):
    th=math.radians(45*i); h=0.6; px,pz=0.30*i,0.20*i-0.02*i*i
    L.krot(wh,C+i,(0,th,0)); L.kloc(wh,C+i,(px-h*math.sin(th),0,pz+h-h*math.cos(th)))   # tumble about the body centre
L._const(wh)
L.finish(a); L.finish(b)
HK='/root/mm/gap-audit/kit/hatkit/cards/'; m=json.load(open(HK+'hats_meta.json'))['bowler']; D=0.55; HS=0.82
hat=L.plane('hat',(0,0,0),HS*m['w_D']*D,HS*m['h_D']*D,L.card_mat('hatmat',HK+'bowler.png'))
x0=0.35+HS*m['cx_D']*D; z0=1.191+HS*m['cy_D']*D-0.02
for f in range(C): H._key(hat,f,x0,z0,0)
H.launch(hat,C+1,x0,z0,D,n=N-C-1,side=1)
L.kloc(cam,0,(0.35,-3.0,0.85)); L.kloc(tg,0,(0.35,0,0.8))
gr=L.flat('ground',(0.35,0.45,0.22),0.9); L.box('ground',(0,2,-0.05),(12,12,0.1),gr)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.5,0.65,0.5,1)
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(55),0,math.radians(-30))); s_=bpy.context.object.data; s_.energy=3.0; s_.use_shadow=False
sc.camera=cam; rr=sc.render; rr.engine='CYCLES'; sc.cycles.samples=6; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
rr.resolution_x=540; rr.resolution_y=960; sc.view_settings.view_transform='Standard'; rr.fps=30
rr.filepath=OUT+'/f_'; rr.image_settings.file_format='PNG'; bpy.ops.render.render(animation=True)
