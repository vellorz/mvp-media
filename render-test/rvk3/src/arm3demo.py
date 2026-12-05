# ARM3 demo: point (stretch), hand to chin (bow), shrug (both open), back to rest; head and body follow each beat
import sys, math; sys.path.insert(0,'/root/cc/src')
import bpy, lib as L
OUT=sys.argv[sys.argv.index('--')+1]
END=150; sc=L.init(END); L.ARM3=True
cam,tg=L.cam('T',50); cam.data.dof.use_dof=False; cam.location=(0,-4.2,1.0); tg.location=(0,0,1.0)
ch=L.char('A','organbuilder','T',(0,0,0),(0,END),'neutral',arms=('arm','arm'))
R=(-0.03,-0.46)
for sx in (1,-1): L.apose(ch,sx,0,*R)
L.apose(ch,1,22,-0.62,0.08,dur=9)               # point far out: the line stretches nearly straight
L.apose(ch,1,58,0.20,0.10,dur=12)               # hand comes to the chin: the arm bows, root slides in
L.apose(ch,-1,60,0.02,-0.40,dur=10)
L.apose(ch,1,92,-0.34,-0.05,dur=9,hand='open')  # shrug: both hands out, open
L.apose(ch,-1,92,-0.34,-0.05,dur=9,hand='open')
L.apose(ch,1,128,*R,dur=11); L.apose(ch,-1,130,*R,dur=11)
hp=ch['hp']; top=ch['top']
for f,t,bb in [(0,0,0),(14,-6,0.02),(26,-8,0.0),(48,2,0.0),(60,7,-0.02),(80,5,-0.01),(88,-3,0.04),(96,4,0.02),(120,0,0),(END,0,0)]:
    L.kloc(hp,f,(0,0,top+bb)); L.krot(hp,f,(0,math.radians(t),0))
L.faces(ch,[(0,'neutral'),(16,'determined'),(50,'skeptical'),(86,'smile'),(126,'neutral')])
L.finish(ch)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.80,0.78,0.74,1)
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=8; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=540; r.resolution_y=720; sc.view_settings.view_transform='Standard'
r.filepath=OUT+'/f_'; r.image_settings.file_format='PNG'
bpy.ops.render.render(animation=True)
