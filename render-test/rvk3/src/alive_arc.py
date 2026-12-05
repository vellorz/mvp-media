# ALIVE test: speaker waves and talks (Rick 07 situation), listener beside him; both invent their own secondary motion
import sys, math; sys.path.insert(0,'/root/cc/src')
import bpy, lib as L
OUT=sys.argv[sys.argv.index('--')+1]; SEED=int(sys.argv[sys.argv.index('--')+2]) if len(sys.argv)>sys.argv.index('--')+2 else 0
END=150; sc=L.init(END); L.ARM3=True; L.ARM3_ARC=True
cam,tg=L.cam('T',50); cam.data.dof.use_dof=False; cam.location=(0.2,-5.2,1.0); tg.location=(0.2,0,1.0)
A=L.char('A','teacher','T',(-0.45,0,0),(0,END),'neutral',arms=('arm','arm'))
B=L.char('B','choirman','T',(0.85,0,0),(0,END),'neutral',arms=('arm','arm'))
R=(-0.03,-0.46)
for ch in (A,B):
    for sx in (1,-1): L.apose(ch,sx,0,*R)
L.apose(A,-1,16,-0.27,0.33,dur=11,hand='open'); L.apose(A,-1,70,-0.25,0.30,dur=5,hand='open'); L.apose(A,-1,98,-0.36,0.02,dur=9,hand='open'); L.apose(A,-1,132,*R,dur=11)
L.apose(A,1,94,-0.13,-0.34,dur=8,hand='open'); L.apose(A,1,118,*R,dur=12)    # other hand opens outward with the point, then drops
L.apose(B,1,40,0.02,-0.22,dur=12); L.apose(B,-1,70,0.12,-0.26,dur=12); L.apose(B,-1,125,-0.03,-0.46,dur=12)   # listener: hand to hip, later the other hand to the belly and back
L.alive(A,talk=[(10,64),(78,140)],energy=1.0,seed=11+SEED)
L.alive(B,listen=True,energy=0.9,seed=29+SEED)
L.faces(A,[(0,'neutral'),(12,'smile'),(80,'happy')]); L.faces(B,[(0,'neutral'),(50,'skeptical'),(110,'smug')])
L.finish(A); L.finish(B); L.armcheck([A,B],OUT+'/chk.json')
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.80,0.78,0.74,1)
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=3; sc.cycles.max_bounces=2; sc.cycles.diffuse_bounces=1; sc.cycles.glossy_bounces=0; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=600; r.resolution_y=720; sc.view_settings.view_transform='Standard'
r.filepath=OUT+'/f_'; r.image_settings.file_format='PNG'
bpy.ops.render.render(animation=True)
