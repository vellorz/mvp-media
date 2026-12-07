import sys,os,math; sys.path.insert(0,'/root/cc/src'); sys.path.insert(0,'/root/g139')
import bpy, lib as L, roll as R
OUT=sys.argv[sys.argv.index('--')+1]; DEG=float(os.environ.get('DEG','12')); FACE=os.environ.get('FACE','sad')
sc=L.init(3); sc.frame_start=0; sc.frame_end=2
cam,tg=L.cam('S',60); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
ch=L.char('S0','teacher','S',(0,0,0),(0,2),'neutral',arms=('arm','arm'))
ch['faces'].append((1,FACE if FACE in ch['F'] else 'neutral')); L.finish(ch,blink_every=999)
R.roll(ch,1,DEG)
L.kloc(cam,0,(0,-2.2,1.05)); L.kloc(tg,0,(0,0,1.0))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.7,0.8,0.9,1)
sc.camera=cam; rr=sc.render; rr.engine='CYCLES'; sc.cycles.samples=8; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
rr.resolution_x=360; rr.resolution_y=480; sc.view_settings.view_transform='Standard'; sc.frame_set(1)
rr.filepath=OUT+f'/roll_{FACE}_{int(DEG)}.png'; bpy.ops.render.render(write_still=True)
print('FACES',[k for k in ch['F'] if any(s in k for s in ('sad','cry','asleep','sleep','tear'))][:12])
