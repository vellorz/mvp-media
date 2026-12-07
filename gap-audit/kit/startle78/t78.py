# G78 startle test: OLD = lib combo startle_recoil; NEW = Rick #03 grammar (face 2 f early, 1 in-between pop on the word, frozen hold, sweat on the pop, hat flies off)
import sys,os,math; sys.path.insert(0,'/root/cc/src')
import bpy, lib as L, motion as MO
OUT=sys.argv[sys.argv.index('--')+1]; MODE=os.environ.get('MODE','new'); N=36; W=10   # W = word frame
sc=L.init(N); sc.frame_start=0; sc.frame_end=N-1
cam,tg=L.cam('S',85); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
ch=L.char('S0','teacher','S',(0,0,0),(0,N-1),'smile',arms=('arm','arm'))
F=lambda k:k if any(x.split('@')[0]==k for x in ch['F']) else 'shock'
import json as _j; MO.COMBOS.update(_j.load(open('/mnt/project-files/modern-vista-social/handoff/2026-11-29_sunday-run/wed-reykjavik/src/motion_combos.json'))['combos'])
if MODE=='old':
    L.combo(ch,W,'startle_recoil',1,face='smile',face2='smile')
else:
    MO.COMBOS['startle_rick']=dict(status='MEASURED',events=[
      dict(at=0,ch='face',v=F('startle')),
      dict(at=1,ch='face',v=F('shock')),
      dict(at=1,ch='hop',v=[0.05,2]), dict(at=1,ch='lean',v=[-6,2]),
      dict(at=1,ch='arm',v=['left','up',{'inb':True}]), dict(at=1,ch='arm',v=['right','up',{'inb':True}]),
      dict(at=2,ch='fx',v=['sweat','head',-0.2,0.33,0.16,30])])
    L.combo(ch,W-2,'startle_rick',1,face='smile')
L.finish(ch)
# hat card (hatkit tophat), world-space; rides the head until the pop, then flies up/right and spins (Rick #03 f4-f13)
HK='/root/mm/gap-audit/kit/hatkit/cards/'; import json; m=json.load(open(HK+'hats_meta.json'))['tophat']
D=0.55; hc=1.191; HS=0.82; hat=L.plane('hat',(0,0,0),HS*m['w_D']*D,HS*m['h_D']*D,L.card_mat('hatmat',HK+'tophat.png'))
hat.location=(m['cx_D']*D,-0.03,hc+HS*m['cy_D']*D-0.02)
z0=hat.location.z; x0=hat.location.x
def key(f,x,z,r):
    hat.location=(x,-0.03,z); hat.rotation_euler=(0,math.radians(r),0); hat.keyframe_insert('location',frame=f); hat.keyframe_insert('rotation_euler',frame=f)
if MODE=='old':
    key(0,x0,z0,0)   # old rig: hat just sits (lib has no hat flight)
    for f in range(N): key(f,x0,z0+ (0.05 if W<=f<W+3 else 0),0)
else:
    for f in range(W-1): key(f,x0,z0,0)
    key(W-1,x0,z0+0.025,-8)   # in-between: hat tips as the head rises
    vx,vz=0.13*D,0.20*D; x,z,r=x0+0.03,z0+0.05+0.25*D,-18
    for f in range(W,N):
        key(f,x,z,r); x+=vx; z+=vz; vz-=0.012*D; vx*=0.97; r-=11
for fc in hat.animation_data.action.fcurves:
    for k in fc.keyframe_points: k.interpolation='CONSTANT'
L.kloc(cam,0,(0.0,-3.6,0.80)); L.kloc(tg,0,(0,0,0.75))
gr=L.flat('ground',(0.30,0.22,0.30),0.9); L.box('ground',(0,2,-0.05),(12,12,0.1),gr)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.10,0.14,0.26,1)
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(55),0,math.radians(-30))); s_=bpy.context.object.data; s_.energy=3.0; s_.use_shadow=False
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=6; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=540; r.resolution_y=960; sc.view_settings.view_transform='Standard'; r.fps=30
r.filepath=OUT+'/f_'; r.image_settings.file_format='PNG'; bpy.ops.render.render(animation=True)
