# G160 SNEAK v2 beside Rick #25 25.80-27.20 "One guy creeps over, picks (it up)". Plan (path, camera, feet, drawings): plan160.py.
# v1 -> v2: the creep comes TOWARD the lens on a diagonal (figure grows ~1.4x), bent knees (card lowered 7 cm, legs drawn bent),
# hands clasped at the belly, freeze f0-f11 with the sweat drop from f3, creep ON 'creeps' (f12), head glides (no bob), steps
# quicken 7 -> 6 -> 5 f, travel stops f30, then a forward-and-right reach-bend (torso pitched 34 deg toward the lens + 28 deg roll,
# squat 16 cm) lands the hand on the bomb ON 'picks' (f36). Rick's spear is left standing where he froze.
# Words (f0 = 25.80 s): One f0, guy f6, creeps f12, over f24, picks f36.   usage: blender -b -P t160sneak.py -- OUTDIR [stills]
import sys,os,math,json; sys.path.insert(0,'/root/cc/src'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy, lib as L, lib_faces_patch as LF, plan160 as P
from mathutils import Vector
LF.apply(L)
A_=sys.argv[sys.argv.index('--')+1:]; OUT=A_[0]; STILL=[int(a) for a in A_[1:] if a.isdigit()]
N=P.N; TX2=os.environ.get('TX2','/root/g164/sneaktex/'); HANDS=json.load(open(TX2+'hands160.json')); CREEPS,PICKS=P.CREEPS,P.PICKS
sc=L.init(N); sc.frame_start=0; sc.frame_end=N-1
cam,tg=L.cam('S',35); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
R0=P.ROOT[0]
ch=L.char('S0','teacher','S',(R0[0],R0[1],0),(0,N-1),'shock',arms=('arm','arm'))
ln=L._lean_rig(ch); wh=ch['split']['whole']; root=ch['root']; hp=ch['hp']
sy=L.BSY[L.CI['teacher']['body']]; CH_=1.1*sy*L.HR
def legcard(key):
    tex=f'teacher_blegs{key}'
    o=L.plane(f'S0_body_{key}',(0,0,0),0.8,CH_,L.card_mat(tex,TX2+tex+'.png',emit=L.TORSO_EMIT,base=L.TORSO_BASE,tint=False),coll=L.chr_coll('S'))
    o.parent=wh; o.location=(0,0.0015,ch['split']['zc']); ch['split']['legs'][key]=o
KEYS={f:P.key(f) for f in range(N)}
for k in sorted(set(KEYS.values())): legcard(k)
ch['legsched']=[(f,KEYS[f]) for f in range(N) if f==0 or KEYS[f]!=KEYS[f-1]]
# ---- face, sweat, arms ----
L.face(ch,0,'shock'); L.face(ch,3,'worried@L1'); L.face(ch,CREEPS,'sleepy@R1'); L.face(ch,PICKS-1,'squeeze')
for sx in (-1,1): L.gesture(ch,sx,CREEPS-1,'belly',inb=True)          # hands clasp at the belly: 1 in-between, lands ON 'creeps'
oldTX=L.TX; L.TX=TX2; L.gesture(ch,1,PICKS-3,'reachmid',inb=False); L.gesture(ch,1,PICKS-1,'reachdn',inb=False); L.TX=oldTX
def amat(name,path):
    mt=bpy.data.materials.new(name); mt.use_nodes=True; mt.blend_method='HASHED'; nn=mt.node_tree.nodes; lk=mt.node_tree.links; nn.clear()
    it=nn.new('ShaderNodeTexImage'); it.image=bpy.data.images.load(path); em=nn.new('ShaderNodeEmission'); em.inputs['Strength'].default_value=1.0
    tr=nn.new('ShaderNodeBsdfTransparent'); mx=nn.new('ShaderNodeMixShader'); out=nn.new('ShaderNodeOutputMaterial')
    lk.new(it.outputs['Color'],em.inputs['Color']); lk.new(it.outputs['Alpha'],mx.inputs['Fac']); lk.new(tr.outputs[0],mx.inputs[1]); lk.new(em.outputs[0],mx.inputs[2]); lk.new(mx.outputs[0],out.inputs['Surface'])
    return mt
sw=L.plane('S0_fx_sweat',(0,0,0),0.62,0.62,amat('sweat',TX2+'fx_sweatblue.png'),coll=L.chr_coll('S'))
sw.parent=hp; sw.location=(0,-0.016,0.205); sw.visible_shadow=False; L.vis(sw,[(3,N-1)])
# ---- body: root glide (card plane), card drop (bent knees), lean + pitch about the hip, head counter-pitch ----
hp0=hp.location.copy()
for f in range(N):
    r=P.ROOT[f]; L.kloc(root,f,(r[0],r[1],0))
    L.kloc(wh,f,(0,0,-P.drop(f)))
    L.krot(ln,f,(math.radians(P.pitch(f)),math.radians(P.lean(f)),0))
    L.krot(hp,f,(-math.radians(0.6*P.pitch(f)),-math.radians(0.4*P.lean(f)),0))
    L.kloc(hp,f,(hp0.x,hp0.y,hp0.z-(0.02 if f>=CREEPS else (0.01 if f==CREEPS-1 else 0))))   # head sinks into the shoulders with the hunch
for o in (root,wh,ln,hp): L._const(o)
L.finish(ch)
# ---- camera (plan: eased push-in + pan after him) ----
for f in range(N):
    C,T=P.camT(f); L.kloc(cam,f,C); L.kloc(tg,f,T)
L._const(cam); L._const(tg)
# ---- bomb where the hand lands at 'picks' ----
sc.frame_set(PICKS); piv=ch['A'][1]['piv']; Q=L.ARM_PX*L.ARM_Q; ZC=(L.ARM_H/2-L.ARM_OFF-40*L.ARM_PX)*L.ARM_Q
hx,hz=HANDS['reachdn']; hw=piv.matrix_world@Vector((hx*Q,L.POSE_DY,ZC+hz*Q)); print('HAND',tuple(hw))
BR=0.09; bx,by=hw.x,hw.y+0.03
bomb=L.sph('bomb',(bx,by,BR),BR,L.flat('bombm',(0.05,0.05,0.06),0.3,0.0,0.3),seg=24)
L.cyl('bombcap',(bx+0.02,by,2*BR),0.025,0.03,L.flat('cap',(0.3,0.3,0.3),0.4,0.0,0.6))
L.cyl('fuse',(bx+0.03,by,2*BR+0.04),0.005,0.06,L.flat('fusem',(0.75,0.65,0.45),0.8),rot=(0,math.radians(20),0))
bsh=L.plane('bomb_shadow',(bx+0.02,by,0.004),0.24,0.12,L.card_mat('shadowblob','shadow',emit=0.0),horiz=True); bsh.visible_shadow=False
# ---- set: night camp (Rick #25): dirt ground, bench + barrel behind, stool, spear left standing, moon ----
def m(n,rgb,r=0.8,e=0.0): return L.flat(n,rgb,r,e)
L.box('ground',(0,2,-0.05),(14,14,0.1),m('dirt',(0.26,0.15,0.075),0.9),bv=0.0)
L.box('bench',(0.25,1.55,0.25),(1.6,0.35,0.06),m('benchw',(0.45,0.28,0.12),0.7),bv=0.01)
for bx_ in (-0.4,0.9): L.box(f'benchleg{bx_}',(bx_,1.55,0.11),(0.08,0.3,0.22),m('benchw',(0.45,0.28,0.12),0.7),bv=0.01)
L.cyl('barrel',(1.0,1.75,0.32),0.24,0.64,m('barrelw',(0.62,0.42,0.18),0.7))
L.box('stool',(-1.15,1.2,0.2),(0.3,0.3,0.4),m('benchw',(0.45,0.28,0.12),0.7),bv=0.01)
SPX=(R0[0]+0.20,R0[1]-0.22)
L.cyl('spear',(SPX[0],SPX[1],1.0),0.012,2.0,m('spearw',(0.30,0.20,0.10),0.7))
L.cyl('speartip',(SPX[0],SPX[1],2.06),0.02,0.12,m('steel',(0.6,0.6,0.62),0.4),r2=0.001)
moon=L.cyl('moon',(0.3,9.0,2.6),0.55,0.02,m('moonm',(1,1,0.95),1.0,3.0),v=48,rot=(math.radians(90),0,0))
L.box('far',(0,8.5,0.4),(20,0.2,0.8),m('farm',(0.10,0.12,0.22),0.9),bv=0.0)
for o in bpy.data.objects:
    if o.type=='MESH' and not o.name.startswith(('S0','bomb','barrel','bench','stool','spear')): o['noink']=1
L.ink()
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.05,0.08,0.24,1); w.node_tree.nodes['Background'].inputs['Strength'].default_value=0.8
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(55),0,math.radians(20))); s_=bpy.context.object.data; s_.energy=1.6; s_.color=(0.65,0.72,1.0); s_.use_shadow=False
bpy.ops.object.light_add(type='AREA',location=(-1.0,-1.5,1.6)); a_=bpy.context.object; a_.data.energy=170; a_.data.size=2.5; a_.data.color=(1.0,0.72,0.42); a_.rotation_euler=(math.radians(60),0,math.radians(-35))
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=12; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=540; r.resolution_y=960; sc.view_settings.view_transform='Standard'; r.fps=30; r.image_settings.file_format='PNG'
if STILL:
    for f in STILL: sc.frame_set(f); r.filepath=f'{OUT}/s_{f:04d}.png'; bpy.ops.render.render(write_still=True)
else:
    sc.frame_start=int(os.environ.get('FS','0')); sc.frame_end=int(os.environ.get('FE',str(N-1))); r.filepath=OUT+'/f_'; bpy.ops.render.render(animation=True)
