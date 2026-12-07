import sys,os,math; sys.path.insert(0,'/root/cc/src'); sys.path.insert(0,'/root/g140')
import bpy, lib as L, pair as P
OUT=sys.argv[sys.argv.index('--')+1]; N=20
sc=L.init(N); sc.frame_start=0; sc.frame_end=N-1
cam,tg=L.cam('S',40); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
g1=L.char('G1','teacher','S',(-0.28,0,0),(0,N-1),'angry',arms=('arm','arm'))
iv=L.char('IV','teacher','S',(0.12,0,0),(0,N-1),'neutral',arms=('arm','arm'))
F=[k for k in g1['F'] if 'strain' in k or 'teeth' in k or 'grit' in k]; print('STRAINFACES',F[:6])
P.strain(g1,6,-20,face=(F[0] if F else None)); L.gesture(g1,1,6,'reach',inb=True)
L.finish(g1,blink_every=999); L.finish(iv,blink_every=999)
P.pair(g1,iv,6,18,travel=(0.6,0))
L.kloc(cam,0,(0.15,-3.6,0.95)); L.kloc(tg,0,(0.15,0,0.85))
gr=L.flat('ground',(0.55,0.55,0.6),0.9); L.box('ground',(0,2,-0.05),(12,12,0.1),gr)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.75,0.8,0.9,1)
sc.camera=cam; rr=sc.render; rr.engine='CYCLES'; sc.cycles.samples=6; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
rr.resolution_x=360; rr.resolution_y=480; sc.view_settings.view_transform='Standard'
import mathutils
for f in (4,18):
    sc.frame_set(f); print('DBG',f,[tuple(round(v,2) for v in o.matrix_world.translation) for o in (g1['root'],iv['root'])],[o.name for o in bpy.data.objects if o.name.endswith('_pair')])
for f in (8,):
    sc.frame_set(f); rr.filepath=OUT+f'/p_{f:02d}.png'; bpy.ops.render.render(write_still=True)
