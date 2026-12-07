# G150 startle v3 (lift profile, LF faces, lower hat launch); was G147 startle with a 3D top hat (owner Dec 7 17:23Z) + whole-body lift; Rick #03 53.9 "get out." trajectory traced at 30 fps
import sys,os,math; sys.path.insert(0,'/root/cc/src'); sys.path.insert(0,'/root/mm/gap-audit/kit/hat3d'); sys.path.insert(0,'/root/mm/gap-audit/kit/react147')
import bpy, lib as L, lib_faces_patch as LF, motion as MO, hat3d as H3, react as RX
LF.apply(L)   # blinks 573 + swap styles 574 in every test clip
OUT=sys.argv[sys.argv.index('--')+1]; N=30; W=8; D=0.40
sc=L.init(N); sc.frame_start=0; sc.frame_end=N-1
cam,tg=L.cam('S',85); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
ch=L.char('S0','teacher','S',(0,0,0),(0,N-1),'smile',arms=('arm','arm'))
F=lambda k:k if any(x.split('@')[0]==k for x in ch['F']) else 'shock'
MO.COMBOS['startle_rick']=dict(status='MEASURED',events=[
  dict(at=0,ch='face',v=F('startle')), dict(at=1,ch='face',v=F('shock')),
  dict(at=1,ch='arm',v=['left','up',{'inb':True}]), dict(at=1,ch='arm',v=['right','up',{'inb':True}]),
  dict(at=2,ch='fx',v=['sweat','head',-0.2,0.33,0.16,30])])
L.combo(ch,W-2,'startle_rick',1,face='smile')
RX.react(L,ch,W-1,2,'lift',D=0.55)          # head lifts and tips back with the arms, same frames, held
L.finish(ch)
hat=H3.tophat('hat',D); seat=(0.0,0.0,1.39-0.20*D)
# rides the head pivot until the in-between, then flies in world space (Rick #03: tips -1 f, launched ON the word, drifts up then right,
# ~0.1 D/f sideways, tumbling ~12 deg/f in 3D so the inside shows, still in frame 15+ f)
hp=ch['hp']
def key(f,x,z,ry,rx):
    hat.location=(x,0.0,z); hat.rotation_euler=(math.radians(rx),math.radians(ry),0); hat.keyframe_insert('location',frame=f); hat.keyframe_insert('rotation_euler',frame=f)
for f in range(W-1): key(f,seat[0],seat[2],0,0)
key(W-1,seat[0]+0.01*D,seat[2]+0.07*D,-10,4)            # in-between: tips as the head rises
x,z,ry,rx=seat[0]+0.05*D,seat[2]+0.12*D,6,6; vx,vz=0.05*D,0.06*D   # v3: launch 0.04 D lower than v2; v4: Rick #03 hat drifts ~10 px/f at a 65 px head (~0.05 D/f), v3 was 2.5x too fast
for f in range(W,N):
    key(f,x,z,ry,rx); x+=vx; z+=vz; vz=max(-0.02*D,vz*0.75-0.003*D); vx*=0.985; ry+=12; rx+=5
for fc in hat.animation_data.action.fcurves:
    for k in fc.keyframe_points: k.interpolation='CONSTANT'
L.kloc(cam,0,(0.1,-2.6,1.25)); L.kloc(tg,0,(0.18,0,1.25)); L.kloc(cam,W+4,(0.1,-2.6,1.25)); L.kloc(tg,W+4,(0.18,0,1.25)); L.kloc(cam,N-1,(0.15,-2.4,1.28)); L.kloc(tg,N-1,(0.24,0,1.28)); L._const(cam); L._const(tg)
gr=L.flat('ground',(0.62,0.45,0.32),0.9); L.box('ground',(0,2,-0.05),(12,12,0.1),gr)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.22,0.42,0.85,1); w.node_tree.nodes['Background'].inputs['Strength'].default_value=0.6
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(55),0,math.radians(-30))); s_=bpy.context.object.data; s_.energy=3.0; s_.use_shadow=False
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=12; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=540; r.resolution_y=960; sc.view_settings.view_transform='Standard'; r.fps=30
r.filepath=OUT+'/f_'; r.image_settings.file_format='PNG'; bpy.ops.render.render(animation=True)
