import sys, math; sys.path.insert(0,'/root/cc/src')
import bpy, lib as L
OUT=sys.argv[sys.argv.index('--')+1]
END=60; sc=L.init(END); L.ARM3=True; import os; L.ARM3_ARC=bool(int(os.environ.get('ARC','0')))
cam,tg=L.cam('T',50); cam.data.dof.use_dof=False; cam.location=(0.2,-5.6,1.0); tg.location=(0.2,0,1.0)
A=L.char('A','teacher','T',(-0.55,0,0),(0,END),'neutral',arms=('arm','arm'))
B=L.char('B','choirman','T',(0.95,0,0),(0,END),'neutral',arms=('arm','arm'))
R=(-0.03,-0.46)
for ch in (A,B):
    for sx in (1,-1): L.apose(ch,sx,0,*R)
L.apose(B,1,14,-0.05,-0.21,dur=12)   # hand to hip (the alive_r6 listener pose)
L.apose(A,1,14,0.12,-0.25,dur=12)    # hand on belly
L.apose(A,-1,30,0.10,-0.18,dur=12)   # other hand on belly too
L.apose(B,-1,30,-0.06,-0.20,dur=12)  # both akimbo
L.finish(A); L.finish(B); L.armcheck([A,B],OUT+'/chk.json')
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.80,0.78,0.74,1)
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=8; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=600; r.resolution_y=720; sc.view_settings.view_transform='Standard'; r.image_settings.file_format='PNG'
for f in (0,20,45):
    sc.frame_set(f); r.filepath=f'{OUT}/e_{f:03d}.png'; bpy.ops.render.render(write_still=True)
