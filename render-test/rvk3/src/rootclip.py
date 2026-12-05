# Arm-root motion clip: idle -> hands together in front (root slides to the neck) -> wave (root back to the edge) -> turn 3/4 and walk-swing (root at neck)
import sys, math; sys.path.insert(0,'/root/cc/src')
import bpy, lib as L
OUT=sys.argv[sys.argv.index('--')+1]
END=96; sc=L.init(END); L.ARM2=True
cam,tg=L.cam('T',50); cam.data.dof.use_dof=False; cam.location=(0,-4.2,1.0); tg.location=(0,0,1.0)
ch=L.char('A','teacher','T',(0,0,0),(0,END),'neutral',arms=('arm','arm'))
IDLE=((-0.04,-0.48),(-0.04,-0.48))
K=[(0,'front',IDLE),(10,'front',IDLE),(20,'front',((0.13,-0.24),(0.13,-0.26))),(34,'front',((0.13,-0.24),(0.13,-0.26))),
   (44,'front',((-0.16,0.26),(-0.04,-0.48))),(50,'front',((-0.10,0.30),(-0.04,-0.48))),(56,'front',((-0.16,0.26),(-0.04,-0.48))),(64,'front',((-0.16,0.26),(-0.04,-0.48))),
   (72,'3q',((0.12,-0.42),(-0.10,-0.42))),(80,'3q',((-0.08,-0.42),(0.14,-0.42))),(88,'3q',((0.12,-0.42),(-0.10,-0.42))),(96,'3q',((-0.08,-0.42),(0.14,-0.42)))]
for f,v,(r,l) in K:
    ch['view']=v; ch['walk3q']=(v=='3q'); L.rhand(ch,1,f,*r); L.rhand(ch,-1,f,*l)
L.faces(ch,[(0,'neutral'),(40,'smile')])
L.finish(ch)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.80,0.78,0.74,1)
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=8; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=540; r.resolution_y=720; sc.view_settings.view_transform='Standard'
r.filepath=OUT+'/f_'; r.image_settings.file_format='PNG'
bpy.ops.render.render(animation=True)
