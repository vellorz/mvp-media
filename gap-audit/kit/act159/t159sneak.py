# G159 SNEAK test (G153 gap 6: creep at 30 fps) beside Rick #25 25.80-27.20 "One guy creeps over, picks (it up)".
# Measured (G159 S-table): startled freeze first (O-eyes f0, head/eyes turn away f3, sweat drop f3, body frozen 12 f), then the creep
# starts ON 'creeps' (f12): knees bend + hands clasp at the belly in 1 in-between (f11), body hunches (head sinks ~0.06 D, lean ~6 deg
# toward travel); sidling tiptoe steps on ones, 3 f per drawing (6 f per step), the head GLIDES (no step bob) and speeds up
# (~1.2 -> 2.8 cm/f); travel stops f30; reach-bend 5 f (f31-f35, ~40+ deg from the hips, head with it) lands on 'picks' (f36),
# eyes squeeze on contact. Camera: slow eased push-in + pan after him for the whole shot.
# Words (f0 = 25.80 s): One f0, guy f6, creeps f12, over f24, picks f36.  usage: blender -b -P t159sneak.py -- OUTDIR [stills]
import sys,os,math,json; sys.path.insert(0,'/root/cc/src'); sys.path.insert(0,'/root/mm/gap-audit/kit/react147')
import bpy, lib as L, lib_faces_patch as LF, react as RX
from mathutils import Vector
LF.apply(L)
A_=sys.argv[sys.argv.index('--')+1:]; OUT=A_[0]; STILL=[int(a) for a in A_[1:] if a.isdigit()]
N=42; TX2='/root/g159/tex/'; HANDS=json.load(open(TX2+'hands159.json'))
CREEPS,OVER,PICKS=12,24,36; X0=-0.22
sc=L.init(N); sc.frame_start=0; sc.frame_end=N-1
cam,tg=L.cam('S',35); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
ch=L.char('S0','teacher','S',(X0,0,0),(0,N-1),'shock',arms=('arm','arm'))
ln=L._lean_rig(ch); wh=ch['split']['whole']; root=ch['root']; hp=ch['hp']
sy=L.BSY[L.CI['teacher']['body']]; CH_=1.1*sy*L.HR
def legcard(key):
    tex=f'teacher_blegsX{key}'
    o=L.plane(f'S0_body_X{key}',(0,0,0),0.8,CH_,L.card_mat(tex,TX2+tex+'.png',emit=L.TORSO_EMIT,base=L.TORSO_BASE,tint=False),coll=L.chr_coll('S'))
    o.parent=wh; o.location=(0,0.0015,ch['split']['zc']); ch['split']['legs']['X'+key]=o
for k in ('C1','C2','C3','C4','C5'): legcard(k)
cyc=['C4','C1','C2','C3']
# v1b: the last shuffle keeps the lead foot off the bomb (v1: the lead foot planted behind the bomb f27-f32)
ch['legsched']=[(f,'X'+k) for f,k in zip(range(CREEPS,31,3),['C4','C1','C2','C3','C4','C3','C4'])]+[(PICKS-3,'XC5')]
# ---- face, sweat, arms ----
L.face(ch,0,'shock'); L.face(ch,3,'worried@L1'); L.face(ch,CREEPS,'worried@R1'); L.face(ch,PICKS-1,'squeeze')
for sx in (-1,1): L.gesture(ch,sx,CREEPS-1,'belly',inb=True)       # hands clasp at the belly: 1 in-between, lands ON 'creeps'
oldTX=L.TX; L.TX=TX2; L.gesture(ch,1,PICKS-2,'reachmid',inb=False); L.gesture(ch,1,PICKS-1,'reachdn',inb=False); L.TX=oldTX                             # right hand goes down to the bomb with the bend
RX.PROFILE['creep']=dict(dz=-0.06,roll=0,sx=1.03,sz=0.97,sh=0.03,lean=6,dip=0.0)
RX.react(L,ch,CREEPS-1,2,'creep',side=1)                            # hunch on the same frames as the hands
RX.PROFILE['reach_low']=dict(RX.PROFILE['reach'],lean=55)
RX.react(L,ch,PICKS-5,5,'reach_low',side=1)                          # reach-bend 5 f, lands ON 'picks'
def amat(name,path,emit=0.6):
    mt=bpy.data.materials.new(name); mt.use_nodes=True; mt.blend_method='HASHED'; nn=mt.node_tree.nodes; lk=mt.node_tree.links; nn.clear()
    it=nn.new('ShaderNodeTexImage'); it.image=bpy.data.images.load(path); em=nn.new('ShaderNodeEmission'); em.inputs['Strength'].default_value=1.0
    tr=nn.new('ShaderNodeBsdfTransparent'); mx=nn.new('ShaderNodeMixShader'); out=nn.new('ShaderNodeOutputMaterial')
    lk.new(it.outputs['Color'],em.inputs['Color']); lk.new(it.outputs['Alpha'],mx.inputs['Fac']); lk.new(tr.outputs[0],mx.inputs[1]); lk.new(em.outputs[0],mx.inputs[2]); lk.new(mx.outputs[0],out.inputs['Surface'])
    return mt
sw=L.plane('S0_fx_sweat',(0,0,0),0.62,0.62,amat('sweat',TX2+'fx_sweatblue.png'),coll=L.chr_coll('S'))
sw.parent=hp; sw.location=(0,-0.016,0.205); sw.visible_shadow=False; L.vis(sw,[(3,N-1)])
# ---- travel: glide, accelerating (Rick head dx ~5 -> 8 -> 11 px/f), stops f30 ----
x=X0; xs={}
for f in range(N):
    xs[f]=x
    if CREEPS<=f<30: x+= 0.012 if f<18 else (0.020 if f<25 else 0.028)
for f in range(N): L.kloc(root,f,(xs[f],0,0))
L._const(root)
# squat on the bend: the whole card drops 0.12 m from f33 (C5 legs are drawn 112 px shorter so the feet stay on the floor)
for f in range(N): L.kloc(wh,f,(0,0,-0.12 if f>=PICKS-3 else 0.0))
L._const(wh)
L.finish(ch)
# ---- camera: eased push-in + pan after him over the whole shot (Rick) ----
def ease(t): t=min(1,max(0,t)); return t*t*(3-2*t)
C0=((-0.25,-1.75,0.95),(-0.22,0,0.78)); C1=((0.22,-1.25,0.78),(0.26,0,0.60))
for f in range(N):
    u=ease(f/(N-1))
    L.kloc(cam,f,tuple(C0[0][i]+(C1[0][i]-C0[0][i])*u for i in range(3))); L.kloc(tg,f,tuple(C0[1][i]+(C1[1][i]-C0[1][i])*u for i in range(3)))
L._const(cam); L._const(tg)
# ---- bomb where the hand lands at 'picks' ----
sc.frame_set(PICKS); piv=ch['A'][1]['piv']; Q=L.ARM_PX*L.ARM_Q; ZC=(L.ARM_H/2-L.ARM_OFF-40*L.ARM_PX)*L.ARM_Q
hx,hz=HANDS['reachdn']; hw=piv.matrix_world@Vector((hx*Q,L.POSE_DY,ZC+hz*Q)); print('HAND',tuple(hw))
BR=0.09; bomb=L.sph('bomb',(hw.x+0.0,-0.06,BR),BR,L.flat('bombm',(0.05,0.05,0.06),0.3,0.0,0.3),seg=24)
L.cyl('bombcap',(hw.x+0.02,-0.06,2*BR),0.025,0.03,L.flat('cap',(0.3,0.3,0.3),0.4,0.0,0.6))
L.cyl('fuse',(hw.x+0.03,-0.06,2*BR+0.04),0.005,0.06,L.flat('fusem',(0.75,0.65,0.45),0.8),rot=(0,math.radians(20),0))
bsh=L.plane('bomb_shadow',(hw.x+0.02,-0.06,0.004),0.22,0.10,L.card_mat('shadowblob','shadow',emit=0.0),horiz=True); bsh.visible_shadow=False
# ---- set: night camp (Rick #25): dirt ground, bench, barrel, moon ----
def m(n,rgb,r=0.8,e=0.0): return L.flat(n,rgb,r,e)
L.box('ground',(0,2,-0.05),(14,14,0.1),m('dirt',(0.62,0.40,0.20),0.9),bv=0.0)
L.box('bench',(-0.2,1.4,0.25),(1.5,0.35,0.06),m('benchw',(0.45,0.28,0.12),0.7),bv=0.01)
for bx_ in (-0.85,0.45): L.box(f'benchleg{bx_}',(bx_,1.4,0.11),(0.08,0.3,0.22),m('benchw',(0.45,0.28,0.12),0.7),bv=0.01)
L.cyl('barrel',(0.75,1.6,0.32),0.24,0.64,m('barrelw',(0.62,0.42,0.18),0.7))
L.box('stool',(-1.1,1.0,0.2),(0.3,0.3,0.4),m('benchw',(0.45,0.28,0.12),0.7),bv=0.01)
moon=L.cyl('moon',(0.9,9.0,2.3),0.55,0.02,m('moonm',(1,1,0.95),1.0,3.0),v=48,rot=(math.radians(90),0,0))
L.box('far',(0,8.5,0.4),(20,0.2,0.8),m('farm',(0.10,0.12,0.22),0.9),bv=0.0)
for o in bpy.data.objects:
    if o.type=='MESH' and not o.name.startswith(('S0','bomb','barrel','bench','stool')): o['noink']=1
L.ink()
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.10,0.15,0.40,1); w.node_tree.nodes['Background'].inputs['Strength'].default_value=0.8
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(55),0,math.radians(20))); s_=bpy.context.object.data; s_.energy=1.6; s_.color=(0.65,0.72,1.0); s_.use_shadow=False
bpy.ops.object.light_add(type='AREA',location=(-1.0,-1.5,1.6)); a_=bpy.context.object; a_.data.energy=220; a_.data.size=2.5; a_.data.color=(1.0,0.72,0.42); a_.rotation_euler=(math.radians(60),0,math.radians(-35))
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=12; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=540; r.resolution_y=960; sc.view_settings.view_transform='Standard'; r.fps=30; r.image_settings.file_format='PNG'
if STILL:
    for f in STILL: sc.frame_set(f); r.filepath=f'{OUT}/s_{f:04d}.png'; bpy.ops.render.render(write_still=True)
else:
    sc.frame_start=int(os.environ.get('FS','0')); r.filepath=OUT+'/f_'; bpy.ops.render.render(animation=True)
