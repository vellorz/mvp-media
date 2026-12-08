# G160 CATCH v1 (K1 reflex catch) beside Rick #07 40.50-42.30 "(he) realized it was falling because you never decided".
# Rick (G159 sec. 3): the PHONE is what moves. It tips off the table edge and tumbles slowly (~17 deg/f, 9 f, the 'time slowed'
# gag); the hand pops in under it at -5 f (f10); a 5 f lift on ones brings it to the chest ON 'it' (f15); the head turns to look
# down at it (back of the head) +1 f (f16), held; back to the lens with O-eyes +6 f after 'never' (f51). Onlookers swap to
# O-mouths on the catch. Camera: continuous slow arc (fast at the start, easing out). Body still.
# Words (f0 = 40.50 s): realized f1, it f15, was f17, falling f22, because f33, you f41, never f45, decided f53.
# usage: blender -b -P t160catch.py -- OUTDIR [stills]
import sys,os,math,json; sys.path.insert(0,'/root/cc/src')
import bpy, lib as L, lib_faces_patch as LF
from mathutils import Vector, Euler
LF.apply(L)
A_=sys.argv[sys.argv.index('--')+1:]; OUT=A_[0]; STILL=[int(a) for a in A_[1:] if a.isdigit()]
N=54; IT=15; NEVER=45; TX2='/root/g160/tex/'; HANDS=json.load(open(TX2+'hands160.json'))
POP=IT-5; FALL0=1
def ease(t): t=min(1,max(0,t)); return t*t*(3-2*t)
sc=L.init(N); sc.frame_start=0; sc.frame_end=N-1
cam,tg=L.cam('S',35); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
SEAT=0.22; MAN=(0.0,0.0)
ch=L.char('S0','teacher','S',(MAN[0],MAN[1],-SEAT),(0,N-1),'back',arms=('arm','arm'))
ln=L._lean_rig(ch); wh=ch['split']['whole']; root=ch['root']; hp=ch['hp']
sy=L.BSY[L.CI['teacher']['body']]; CH_=1.1*sy*L.HR
tex='teacher_blegsXsit'
o=L.plane('S0_body_Xsit',(0,0,0),0.8,CH_,L.card_mat(tex,TX2+tex+'.png',emit=L.TORSO_EMIT,base=L.TORSO_BASE,tint=False),coll=L.chr_coll('S'))
o.parent=wh; o.location=(0,0.0015,ch['split']['zc']); ch['split']['legs']['Xsit']=o; ch['legsched']=[(0,'Xsit')]
# faces: back view (looking at the table) -> O-eyes at the lens +1 after 'realized' -> looks down at the phone (back of the head)
# +1 after 'it' -> O-eyes back to the lens +6 after 'never'
L.face(ch,0,'back'); L.face(ch,2,'worried'); L.face(ch,IT+1,'back'); L.face(ch,NEVER+6,'worried')
# right arm (screen right, the table side): pops in under the phone at POP, lifts on ones to the chest ON 'it'
oldTX=L.TX; L.TX=TX2
for i in range(6): L.gesture(ch,1,POP+i,f'catch{i}',inb=False)
L.TX=oldTX
for f in range(N): L.kloc(root,f,(MAN[0],MAN[1],-SEAT))
L._const(root)
L.finish(ch)
# onlookers behind the table (seated, the table hides their legs): O-mouths on the catch
ON=[]
for i,(kind,pos,fc) in enumerate((('priest',(0.45,1.15),IT-1),('choirman',(1.05,0.95),IT+1))):
    o_=L.char(f'S{i+1}',kind,'S',(pos[0],pos[1],-SEAT),(0,N-1),'neutral'); L.face(o_,0,'neutral'); L.face(o_,fc,'shock'); L.face(o_,fc+20,'stunned'); L.finish(o_); ON.append(o_)
# ---- camera: continuous arc around the man + table, fast at the start then easing (Rick: big swing f0-f6, slow after) ----
CC=(0.18,0.10,0.50); RAD=float(os.environ.get('RAD','0.95')); H=float(os.environ.get('CH','1.65'))
def az(f): u=f/(N-1); return math.radians(-42+32*(1-(1-u)**2.2))
for f in range(N):
    a=az(f); L.kloc(cam,f,(CC[0]+RAD*math.sin(a),CC[1]-RAD*math.cos(a),H)); L.kloc(tg,f,(CC[0]+0.02,CC[1]+0.05,float(os.environ.get('TZC','0.62'))))
L._const(cam); L._const(tg)
# ---- set: saloon (Rick #07): round table, chair, cards, bowl, red walls, window, hanging lamp ----
def m(n,rgb,r=0.8,e=0.0): return L.flat(n,rgb,r,e)
TR=0.62; TZ=0.72
L.box('floor',(0,0,-0.05),(12,12,0.1),m('floorw',(0.13,0.065,0.045),0.8),bv=0.0)
L.box('seat',(MAN[0],MAN[1]+0.16,0.42),(0.46,0.40,0.05),m('chairw',(0.35,0.17,0.07),0.7),bv=0.01)
L.box('chairback',(MAN[0],MAN[1]+0.36,0.62),(0.46,0.05,0.42),m('chairw',(0.35,0.17,0.07),0.7),bv=0.01)
for dx in (-0.2,0.2):
    for dy in (0.0,0.34): L.box(f'chleg{dx}{dy}',(MAN[0]+dx,MAN[1]+dy,0.2),(0.04,0.04,0.4),m('chairw',(0.35,0.17,0.07),0.7),bv=0.0)
L.box('wallB',(0,3.2,1.5),(8,0.1,3.0),m('wallr',(0.30,0.05,0.04),0.8),bv=0.0)
L.box('wallL',(-2.6,0,1.5),(0.1,8,3.0),m('wallr',(0.30,0.05,0.04),0.8),bv=0.0)
L.box('window',(0.9,3.14,1.6),(0.8,0.02,1.0),m('winm',(0.15,0.22,0.6),0.5,1.2),bv=0.0)
# phone: body + glowing screen. phF (location) turns the screen toward the lens once it falls (track influence 0 -> 1 over f0-f2);
# ph (child) spins in the screen plane ~17 deg/f and wobbles = the slow tumble
phF=L.empty('phoneF',(0,0,0)); ph=L.empty('phone',(0,0,0),phF)
pb=L.box('phonebody',(0,0,0),(0.10,0.19,0.014),m('phm',(0.05,0.05,0.07),0.4),bv=0.003); pb.parent=ph
ps=L.plane('phonescreen',(0,0,0.0075),0.09,0.175,L.card_mat('phscr',TX2+'phone_screen.png',emit=2.0,tint=False),horiz=True); ps.parent=ph
ps.visible_shadow=False
ph.scale=(1.5,1.5,1.5)   # cartoon prop scale: Rick's phone reads ~0.2 W
tc=phF.constraints.new('TRACK_TO'); tc.target=cam; tc.track_axis='TRACK_Z'; tc.up_axis='UP_Y'
piv=ch['A'][1]['piv']; Q=L.ARM_PX*L.ARM_Q; ZC=(L.ARM_H/2-L.ARM_OFF-40*L.ARM_PX)*L.ARM_Q
def hand(f,i):
    sc.frame_set(f); hx,hz=HANDS[f'catch{i}']; return piv.matrix_world@Vector((hx*Q,L.POSE_DY+float(os.environ.get('PDY','-0.03')),ZC+hz*Q))
HW={POP+i:hand(POP+i,i) for i in range(6)}
for f in sorted(HW): print('HAND',f,tuple(round(v,3) for v in HW[f]))
# the table edge sits just above-behind the catch point (the phone slides off it and falls straight into the hand)
P0=Vector((HW[POP].x+0.03,HW[POP].y+0.14,TZ+0.008))
dv=Vector((0.55,1.0,0)).normalized(); TC=(P0.x+dv.x*(TR-0.06),P0.y+dv.y*(TR-0.06))
L.cyl('table',(TC[0],TC[1],TZ-0.03),TR,0.06,m('tablew',(0.50,0.24,0.09),0.6),v=48)
L.cyl('tableleg',(TC[0],TC[1],(TZ-0.06)/2),0.08,TZ-0.06,m('tablew',(0.50,0.24,0.09),0.6))
L.cyl('lampshade',(TC[0],TC[1],1.75),0.42,0.16,m('shade',(0.9,0.75,0.45),0.5,0.4),r2=0.12)
cardm=m('cardm',(0.95,0.92,0.85),0.6,0.2)
for i,(cx,cy,rz) in enumerate(((TC[0]-0.1,TC[1]-0.15,10),(TC[0]+0.1,TC[1]-0.05,-25),(TC[0]+0.25,TC[1]+0.1,40),(TC[0]-0.2,TC[1]+0.15,70))):
    c_=L.box(f'pcard{i}',(cx,cy,TZ+0.003),(0.06,0.09,0.004),cardm,bv=0.0); c_.rotation_euler=(0,0,math.radians(rz))
L.cyl('bowl',(TC[0]+0.2,TC[1]-0.25,TZ+0.03),0.09,0.05,m('bowlm',(0.75,0.35,0.15),0.5))
up=float(os.environ.get('UP','0.155')); UX=float(os.environ.get('UX','0.02'))
# in the hand the phone stands upright facing the camera azimuth (parallel to the cards), so the ball hand stays visible at its
# lower edge; the camera-facing TRACK_TO fades out over 3 f after the pop
for f in range(N):
    if f<=FALL0:
        loc=P0+Vector((-0.02*f,-0.02*f,0)); spin=0; wob=0; inf=0.0
    elif f<POP:
        u=(f-FALL0)/(POP-FALL0); g=u*u                     # slow-motion gravity: eases in, keeps falling
        tgt=HW[POP]+Vector((UX,0,up))
        loc=Vector((P0.x+(tgt.x-P0.x)*u,P0.y+(tgt.y-P0.y)*u,P0.z+(tgt.z-P0.z)*g))
        spin=17*(f-FALL0); wob=25*math.sin(0.9*(f-FALL0)); inf=min(1.0,(f)/3)
    else:
        i=min(5,f-POP); loc=HW[POP+i]+Vector((UX,0,up)); k=ease(i/5)
        spin=17*(POP-FALL0)*(1-k)+0*k; wob=0; inf=1.0-ease((f-POP)/3)
    L.krot(phF,f,(math.radians(90),0,az(f)) if f>=POP else (0,0,0))
    L.kloc(phF,f,tuple(loc)); tc.influence=inf; tc.keyframe_insert('influence',frame=f)
    L.krot(ph,f,(math.radians(wob if f>FALL0 else -8*f),0,math.radians(spin)))
L._const(phF); L._const(ph)
# ball hand drawn over the phone's lower edge (the arm card sits behind the phone): an ink disc at the drawn hand point,
# facing the camera, from the pop on
hm=bpy.data.materials.new('handdot'); hm.use_nodes=True; hn=hm.node_tree.nodes; hn.clear()
he=hn.new('ShaderNodeEmission'); he.inputs['Color'].default_value=(0.032,0.011,0.023,1); ho=hn.new('ShaderNodeOutputMaterial'); hm.node_tree.links.new(he.outputs[0],ho.inputs['Surface'])
bpy.ops.mesh.primitive_circle_add(vertices=32,radius=1.0*50*L.ARM_PX*L.ARM_Q,fill_type='NGON',location=(0,0,0)); hd=bpy.context.object; hd.name='S0_handdot'
hd.data.materials.append(hm); hd.visible_shadow=False
htc=hd.constraints.new('TRACK_TO'); htc.target=cam; htc.track_axis='TRACK_Z'; htc.up_axis='UP_Y'
for f in range(N):
    L.kloc(hd,f,tuple(HW[min(POP+5,max(POP,f))]+Vector((0,-0.035,0))))
L._const(hd); L.vis(hd,[(POP,N-1)])
for fc in phF.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
for o in bpy.data.objects:
    if o.type=='MESH' and not o.name.startswith(('S0','S1','S2','table','seat','chair','ch','phone','bowl')): o['noink']=1
L.ink()
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.06,0.03,0.08,1); w.node_tree.nodes['Background'].inputs['Strength'].default_value=0.6
bpy.ops.object.light_add(type='AREA',location=(TC[0],TC[1],1.6)); a_=bpy.context.object; a_.data.energy=95; a_.data.size=0.8; a_.data.color=(1.0,0.75,0.45)
bpy.ops.object.light_add(type='AREA',location=(-1.2,-1.6,1.9)); b_=bpy.context.object; b_.data.energy=90; b_.data.size=2.5; b_.data.color=(0.75,0.6,1.0); b_.rotation_euler=(math.radians(50),0,math.radians(-35))
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=12; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=540; r.resolution_y=960; sc.view_settings.view_transform='Standard'; r.fps=30; r.image_settings.file_format='PNG'; r.resolution_percentage=int(os.environ.get('PCT','100'))
if STILL:
    for f in STILL: sc.frame_set(f); r.filepath=f'{OUT}/c_{f:04d}.png'; bpy.ops.render.render(write_still=True)
else:
    sc.frame_start=int(os.environ.get('FS','0')); sc.frame_end=int(os.environ.get('FE',str(N-1))); r.filepath=OUT+'/f_'; bpy.ops.render.render(animation=True)
