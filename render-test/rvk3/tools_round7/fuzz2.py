# ARM3 fuzz: random Rick-style hand targets on 6 characters x 400 frames, then armcheck (no render unless --render)
import sys, math, random; sys.path.insert(0,'/root/cc/src')
import bpy, os, lib as L
args=sys.argv[sys.argv.index('--')+1:]; OUT=args[0]; SEED=int(args[1]) if len(args)>1 else 1; REN='--render' in args
END=400; sc=L.init(END); L.ARM3=True; import os; L.ARM3_ARC=bool(int(os.environ.get('ARC','0'))); rng=random.Random(SEED)
cam,tg=L.cam('T',50); cam.data.dof.use_dof=False; cam.location=(0.4,-9.0,1.0); tg.location=(0.4,0,1.0)
kinds=os.environ.get('KINDS','teacher,choirman,organbuilder,gent,teen,postman').split(',')
P={'hang':(-0.03,-0.46),'hip':(0.0,-0.22),'belly':(0.12,-0.26),'chest':(0.14,-0.05),'wave':(-0.27,0.33),'point':(-0.40,0.02),
   'overhead':(-0.05,0.45),'reachfront':(0.10,0.05),'chin':(0.16,0.12),'out':(-0.36,-0.20)}
CH=[]
for i,k in enumerate(kinds):
    ch=L.char(f'C{i}',k,'T',(-2.2+i*0.95,0,0),(0,END),'neutral',arms=('arm','arm')); CH.append(ch)
    for sx in (1,-1):
        L.apose(ch,sx,0,*P['hang']); f=rng.randint(6,20)
        while f<END-5:
            n=rng.choice(list(P)); kq=ch['arm3_L0']/L.ARM3_L0; hx,hz=P[n]; hx=(hx+rng.uniform(-0.05,0.05))*kq; hz=(hz+rng.uniform(-0.05,0.05))*kq
            L.apose(ch,sx,f,hx,hz,hand='open' if n in('wave','point','out') else 'mitt'); f+=rng.randint(int(os.environ.get('G0','10')),int(os.environ.get('G1','30')))
    L.alive(ch,talk=[(20,200)] if i%2 else (),listen=bool(i%2==0),energy=1.0,seed=SEED*7+i)
    L.finish(ch)
F=L.armcheck(CH,OUT+'/fuzz_%d.json'%SEED)
if REN:
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.80,0.78,0.74,1)
    sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=int(os.environ.get('SPP','6')); sc.cycles.max_bounces=2; sc.cycles.diffuse_bounces=1; sc.cycles.glossy_bounces=0; sc.cycles.transmission_bounces=2; sc.cycles.transparent_max_bounces=16; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
    r.resolution_x=960; r.resolution_y=540; sc.view_settings.view_transform='Standard'; r.filepath=OUT+'/fz_'; r.image_settings.file_format='PNG'
    sc.frame_end=int(args[args.index('--render')+1]) if len(args)>args.index('--render')+1 else 120
    bpy.ops.render.render(animation=True)
