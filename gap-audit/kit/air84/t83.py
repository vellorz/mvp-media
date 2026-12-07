# G83 run-at-the-lens exit test (Rick #23 54.4 s): wide-eye face on the word, then a 6 f charge whose screen size doubles every ~2 f, last frame filled, cut
import sys,os,math,json; sys.path.insert(0,'/root/cc/src')
import bpy, lib as L, motion as MO
OUT=sys.argv[sys.argv.index('--')+1]; N=20; W=8
MO.COMBOS.update(json.load(open('/mnt/project-files/modern-vista-social/handoff/2026-11-29_sunday-run/wed-reykjavik/src/motion_combos.json'))['combos'])
sc=L.init(N); sc.frame_start=0; sc.frame_end=N-1
cam,tg=L.cam('S',50); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
ch=L.char('S0','teacher','S',(0,0,0),(0,N-1),'smug',arms=('arm','arm'))
ch['faces'].append((W-2,'wink')); ch['faces'].append((W,'shock'))
L.combo(ch,W+4,'walk_toward',1,face='shock')
L.finish(ch)
r=ch['root']
# camera at y=-3.2; character at y=+1.8 -> distance 5 m; screen size ~ 1/d: 5, 2.6, 1.4, 0.8, 0.45 m on f W+1..W+9 (doubling every 2 f)
D=[3.0,3.0,3.0,3.0,2.4,1.6,0.95,0.5,-1.5]   # Rick #23: 4 f wide-eyed hold after the word, 4 f charge, 1 f fills, then the body has passed
for i,d in enumerate(D): L.kloc(r,W+i,(-0.3*max(0,i-3)/5,-3.2+d,0))
for fc in r.animation_data.action.fcurves:
    for k in fc.keyframe_points: k.interpolation='CONSTANT'
L.kloc(cam,0,(0,-3.2,0.9)); L.kloc(tg,0,(0,2,0.75))
gr=L.flat('ground',(0.45,0.33,0.22),0.9); L.box('ground',(0,2,-0.05),(12,20,0.1),gr)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.12,0.08,0.06,1)
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(55),0,math.radians(-30))); s_=bpy.context.object.data; s_.energy=3.0; s_.use_shadow=False
sc.camera=cam; rr=sc.render; rr.engine='CYCLES'; sc.cycles.samples=6; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
rr.resolution_x=540; rr.resolution_y=960; sc.view_settings.view_transform='Standard'; rr.fps=30
rr.filepath=OUT+'/f_'; rr.image_settings.file_format='PNG'; bpy.ops.render.render(animation=True)
