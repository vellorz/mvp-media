# ARM3 test vs Rick clip 07 (wave): rest -> hand swings out and up beside the head (open hand), waggle hold, then back down
import sys, math; sys.path.insert(0,'/root/cc/src')
import bpy, lib as L
a=sys.argv[sys.argv.index('--')+1:]; OUT=a[0]; KIND=a[1] if len(a)>1 else 'teacher'
END=77; sc=L.init(END); L.ARM3=True; L.ARM3_ARC=True
cam,tg=L.cam('T',50); cam.data.dof.use_dof=False; cam.location=(0,-4.2,1.0); tg.location=(0,0,1.0)
ch=L.char('A',KIND,'T',(0,0,0),(0,END),'neutral',arms=('arm','arm'))
L.apose(ch,1,0,-0.03,-0.46); L.apose(ch,-1,0,-0.03,-0.46)
L.apose(ch,1,16,-0.27,0.33,dur=11,hand='open')     # Rick 07: move f5-f16, out sideways first then up
L.apose(ch,1,60,-0.25,0.30,dur=4,hand='open')
L.apose(ch,1,74,-0.03,-0.46,dur=10)
L.apose(ch,-1,18,0.02,-0.44,dur=8)                 # other arm settles a little (secondary)
hp=ch['hp']; top=ch['top']
for f,t,bb in [(0,0,0),(6,-3,0.0),(12,5,0.03),(18,3,0.02),(30,-2,0.0),(44,4,0.025),(58,-1,0.01),(END,0,0)]:
    L.kloc(hp,f,(0,0,top+bb)); L.krot(hp,f,(0,math.radians(t),0))
L.faces(ch,[(0,'neutral'),(12,'smile')])
L.finish(ch); L.armcheck([ch],OUT+'/chk.json')
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.80,0.78,0.74,1)
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=3; sc.cycles.max_bounces=2; sc.cycles.diffuse_bounces=1; sc.cycles.glossy_bounces=0; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=540; r.resolution_y=720; sc.view_settings.view_transform='Standard'
r.filepath=OUT+'/f_'; r.image_settings.file_format='PNG'
bpy.ops.render.render(animation=True)
