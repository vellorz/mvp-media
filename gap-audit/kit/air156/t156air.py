# G156 AIRBORNE test (G153 gap 3, recipe R7) beside Rick #09 7.20-8.53 "a guy got fired": thrown out of the doors.
# f0 = 7.20 s. Words: 'guy' f4, 'got' f11, 'fired' f18. Launch +2 f after 'guy' (f6); rigid flail card (arms up, legs dangle)
# for the whole flight: 6 f up (f6-f11), 4 f hang (f12-f15), 4 f down (f16-f19), lands seated-splay f20 (= 'fired' +2).
# Landing: 1 f squash, hands to the head 3 f (Rick 7.87-7.93), then arms drop + sad face, held. Box flies SEPARATELY from f10,
# spins ~12 deg/f, hangs ~1 s, falls with gravity (G124/G125) and lands beside him f33. Shadow stays on the floor and shrinks.
# Camera: static f0-5, eased tilt up with the rise, holds the hang, eased tilt down + push to the landing (Rick's camera follows).
import sys,os,math; sys.path.insert(0,'/root/cc/src'); sys.path.insert(0,'/root/mm/gap-audit/kit/react147'); sys.path.insert(0,'/root/mm/gap-audit/kit/drop125')
import bpy, lib as L, lib_faces_patch as LF, propdrop as PD
LF.apply(L)
OUT=sys.argv[sys.argv.index('--')+1]; N=40; TX2='/root/g156/tex/'
STILL=[int(a) for a in sys.argv[sys.argv.index('--')+2:] if a.isdigit()]
GUY,GOT,FIRED=4,11,18; LAUNCH=GUY+2; APEX=LAUNCH+6; LAND=FIRED+2
sc=L.init(N); sc.frame_start=0; sc.frame_end=N-1
cam,tg=L.cam('S',34); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
P0=(0.0,2.9); P1=(-0.25,0.55)          # start at the doors, lands toward the lens (Rick lands in the foreground)
ch=L.char('S0','teacher','S',(P0[0],P0[1],0),(0,N-1),'neutral',arms=('arm','arm'))
gd=L.char('S1','choirman','S',(0.85,2.95,0),(0,N-1),'stern',arms=('arm','arm'))
ln=L._lean_rig(ch); wh=ch['split']['whole']; root=ch['root']; sh=ch['shadow']
sy=L.BSY[L.CI['teacher']['body']]; CH_=1.1*sy*L.HR; MPP=CH_/1050.0
DROP=(1026-566)*MPP                         # splay: torso bottom (row 560) sits on the floor
def legcard(key,tex):
    o=L.plane(f'S0_body_{key}',(0,0,0),0.8,CH_,L.card_mat(tex,TX2+tex+'.png',emit=L.TORSO_EMIT,base=L.TORSO_BASE,tint=False),coll=L.chr_coll('S'))
    o.parent=wh; o.location=(0,0.0015,ch['split']['zc']); ch['split']['legs'][key]=o; return o
legcard('Xdangle','teacher_blegsXdangle'); legcard('Xsplay','teacher_blegsXsplay')
ch['legsched']=[(LAUNCH,'Xdangle'),(LAND,'Xsplay')]
# ---- arms / face ----
for sx in (-1,1): L.gesture(ch,sx,0,'belly',inb=False)        # holding the box at the belly
for sx in (-1,1): L.gesture(ch,sx,LAUNCH,'up',inb=False)      # rigid flail card: ONE drawing for the whole flight
for sx in (-1,1): L.gesture(ch,sx,LAND,'hands_head',inb=False)
for sx in (-1,1): L.gesture(ch,sx,LAND+3,'hang',inb=True)
L.face(ch,0,'neutral'); L.face(ch,LAUNCH,'shock'); L.face(ch,LAND,'ouch'); L.face(ch,LAND+3,'sad')
# ---- flight: whole z (lift), root x/y (travel toward the lens), tilt; all on ones, constant ----
RISE=[0.32,0.58,0.78,0.91,0.98,1.0]; HANG=[1.0,1.01,1.0,0.98]; FALL=[0.88,0.66,0.38,0.08]
H=2.05
prof=RISE+HANG+FALL                                   # f6..f19
def zof(f):
    if f<LAUNCH: return 0.0
    if f<LAND: return H*prof[f-LAUNCH]
    return -DROP
def xyof(f):
    u=min(1.0,max(0.0,(f-LAUNCH+1)/(LAND-LAUNCH+1)))
    return (P0[0]+(P1[0]-P0[0])*u, P0[1]+(P1[1]-P0[1])*u)
for f in range(N):
    z=zof(f); x,y=xyof(f)
    L.kloc(root,f,(x,y,0)); L.kloc(wh,f,(0,0,z))
    L.krot(wh,f,(0,math.radians(-7 if LAUNCH<=f<LAND else 0),0))
    sq=(1.07,1,0.90) if f==LAND else (1,1,1); L.kscale(wh,f,sq)
    h=max(0.0,z); s=1/(1+0.9*h); L.kscale(sh,f,(s,s,s))
for o in (root,wh,sh): L._const(o)
L.finish(ch); L.finish(gd)
# ---- box: held, then flies separately, comedy hang ~1 s, gravity fall, lands beside him ----
cb=L.flat('cardboard',(0.62,0.38,0.16),0.8)
box=L.box('box',(0,0,0),(0.34,0.24,0.24),cb,bv=0.012)
lid=L.flat('cardboard_dk',(0.40,0.22,0.08),0.8); L.box('boxlabel',(0,-0.121,0.03),(0.16,0.004,0.07),L.flat('label',(0.92,0.88,0.78),0.8)).parent=box
SEP=10; BZ=0.60
for f in range(N): pass
keys=[]
for f in range(SEP):
    x,y=xyof(f); keys.append((f,(x,y-0.12,zof(f)+BZ),(0,0)))
x,y,z=keys[-1][1]; vz=0.20; rx=ry=0.0   # v1b: 0.30 sent the box out of the frame top once the camera tilted down; Rick keeps it in frame
f=SEP
while f<30:                                   # up past him, slowing, then a floaty hang that drifts right, spinning
    z+=vz; vz=max(0.0,vz*0.72-0.01) if f<16 else -0.008; x+=0.035; y+=-0.02
    ry+=13; rx+=4; keys.append((f,(x,y,z),(rx,ry))); f+=1
for f_,loc,(a,b) in keys:
    box.location=loc; box.rotation_euler=(math.radians(a),math.radians(b),0); box.keyframe_insert('location',frame=f_); box.keyframe_insert('rotation_euler',frame=f_)
xl,yl=xyof(LAND); fl=PD.prop_drop(box,30,keys[-1][1],(xl+0.50,yl-0.05,0.12),f_land=34,spin=13,spin_axis=1)
box.rotation_euler=(math.radians(0),math.radians(-8),0); box.keyframe_insert('rotation_euler',frame=34)
box.location=(xl+0.50,yl-0.05,0.12); box.keyframe_insert('location',frame=34)
L._const(box)
bsh=L.plane('box_shadow',(0,0,0),0.5,0.3,L.card_mat('shadowblob','shadow',emit=0.0),horiz=True); bsh.visible_shadow=False
for f in range(N):
    sc.frame_set(f); bx,by,bz=box.matrix_world.translation
    on=f>=SEP; bsh.location=(bx,by,0.006); s=1/(1+1.2*max(0,bz-0.12)); bsh.scale=(s,s,1) if on else (0,0,0)
    bsh.keyframe_insert('location',frame=f); bsh.keyframe_insert('scale',frame=f)
L._const(bsh)
# ---- set: sunset glass office front (Rick #09), tile plaza ----
def mat_glass():
    m=bpy.data.materials.new('glass_sunset'); m.use_nodes=True; Nn=m.node_tree.nodes; Ll=m.node_tree.links; Nn.clear()
    tc=Nn.new('ShaderNodeTexCoord'); sp=Nn.new('ShaderNodeSeparateXYZ'); mr=Nn.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=0.0; mr.inputs['From Max'].default_value=6.0
    cr=Nn.new('ShaderNodeValToRGB'); E=cr.color_ramp.elements
    E[0].position=0.0; E[0].color=(0.55,0.28,0.30,1); E[1].position=1.0; E[1].color=(0.18,0.20,0.55,1)
    e=E.new(0.30); e.color=(1.0,0.50,0.12,1); e=E.new(0.45); e.color=(1.0,0.62,0.25,1); e=E.new(0.62); e.color=(0.45,0.38,0.70,1)
    no=Nn.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=0.6; mx=Nn.new('ShaderNodeMixRGB'); mx.blend_type='OVERLAY'; mx.inputs['Fac'].default_value=0.25
    em=Nn.new('ShaderNodeEmission'); em.inputs['Strength'].default_value=1.0; out=Nn.new('ShaderNodeOutputMaterial')
    Ll.new(tc.outputs['Object'],sp.inputs[0]); Ll.new(sp.outputs['Z'],mr.inputs['Value']); Ll.new(mr.outputs[0],cr.inputs['Fac'])
    Ll.new(cr.outputs['Color'],mx.inputs[1]); Ll.new(no.outputs['Color'],mx.inputs[2]); Ll.new(mx.outputs[0],em.inputs['Color']); Ll.new(em.outputs[0],out.inputs['Surface'])
    return m
gl=mat_glass(); FY=3.35
wall=L.box('wall',(0,FY+0.02,3.0),(16,0.04,12.0),gl,bv=0.0); wall.location=(0,FY+0.02,0); 
import bmesh
me=wall.data
for v in me.vertices: v.co.z+=6.0
mul=L.flat('mullion',(0.30,0.16,0.10),0.6)
for i in range(-8,9): L.box(f'mv{i}',(i*1.25,FY-0.04,3.0),(0.09,0.08,12.0),mul,bv=0.01)
for zz in (0.02,2.35,4.3,6.25,8.2): L.box(f'mh{zz}',(0,FY-0.05,zz),(16,0.09,0.10),mul,bv=0.01)
wood=L.flat('lobby_wood',(0.36,0.20,0.10),0.7); L.box('lobby',(0,FY+0.6,1.15),(3.4,0.05,2.3),wood,bv=0.0)
for xx in (-1.6,-0.6,1.1,2.0): L.box(f'wpan{xx}',(xx,FY+0.55,1.2),(0.5,0.02,1.4),L.flat('pan',(0.55,0.35,0.22),0.6),bv=0.0)
# open glass doors (frames only + faint pane)
pane=bpy.data.materials.new('pane'); pane.use_nodes=True; pb=pane.node_tree.nodes['Principled BSDF']; pb.inputs['Base Color'].default_value=(0.8,0.85,1,1); pb.inputs['Alpha'].default_value=0.18; pb.inputs['Roughness'].default_value=0.1
for sgn in (-1,1):
    d=L.empty(f'door{sgn}',(sgn*0.95,FY-0.1,0))
    L.box(f'dp{sgn}',(0,0,1.15),(0.9,0.02,2.2),pane,bv=0.0).parent=d
    for xx in (-0.45,0.45): L.box(f'df{sgn}{xx}',(xx,0,1.15),(0.05,0.05,2.3),mul,bv=0.005).parent=d
    for zz in (0.03,2.28): L.box(f'dh{sgn}{zz}',(0,0,zz),(0.95,0.05,0.05),mul,bv=0.005).parent=d
    d.rotation_euler=(0,0,math.radians(-sgn*55)); d.location=(sgn*1.4,FY-0.1,0)
fl=bpy.data.materials.new('plaza'); fl.use_nodes=True; Nn=fl.node_tree.nodes; Ll=fl.node_tree.links; pb=Nn['Principled BSDF']; pb.inputs['Roughness'].default_value=0.7; pb.inputs['Specular IOR Level'].default_value=0.25
tc=Nn.new('ShaderNodeTexCoord'); mp=Nn.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(0.62,0.62,0.62); bt=Nn.new('ShaderNodeTexBrick'); bt.offset=0.0
bt.inputs['Color1'].default_value=(0.62,0.52,0.62,1); bt.inputs['Color2'].default_value=(0.66,0.55,0.60,1); bt.inputs['Mortar'].default_value=(0.18,0.11,0.13,1)
bt.inputs['Mortar Size'].default_value=0.012; bt.inputs['Brick Width'].default_value=1.0; bt.inputs['Row Height'].default_value=1.0; bt.inputs['Scale'].default_value=1.0
gr=Nn.new('ShaderNodeTexGradient'); 
Ll.new(tc.outputs['Object'],mp.inputs[0]); Ll.new(mp.outputs[0],bt.inputs['Vector']); Ll.new(bt.outputs['Color'],pb.inputs['Base Color'])
L.box('ground',(0,2,-0.05),(16,16,0.1),fl,bv=0.0)
for o in bpy.data.objects:
    if o.type=='MESH' and not o.name.startswith(('S0','S1','box')): o['noink']=1
L.ink()
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.45,0.38,0.62,1); w.node_tree.nodes['Background'].inputs['Strength'].default_value=0.7
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(70),0,math.radians(160))); s_=bpy.context.object.data; s_.energy=3.2; s_.color=(1.0,0.78,0.55); s_.use_shadow=False
bpy.ops.object.light_add(type='AREA',location=(0,FY-0.3,1.0)); a_=bpy.context.object; a_.data.energy=90; a_.data.size=4; a_.data.color=(1,0.62,0.3); a_.rotation_euler=(math.radians(-90),0,0)
# ---- camera: eased follow (all keys on ones, constant) ----
def ease(t): t=min(1,max(0,t)); return t*t*(3-2*t)
C0=((0.0,-1.7,1.05),(0.0,2.9,1.25)); C1=((0.0,-1.7,1.35),(-0.05,2.5,2.35)); C2=((-0.15,-1.45,0.85),(-0.22,0.55,0.62))
def lerp3(a,b,t): return tuple(a[i]+(b[i]-a[i])*t for i in range(3))
for f in range(N):
    if f<LAUNCH: c,t_=C0
    elif f<APEX+1: u=ease((f-LAUNCH+1)/(APEX-LAUNCH+1)); c=lerp3(C0[0],C1[0],u); t_=lerp3(C0[1],C1[1],u)
    elif f<LAUNCH+8: c,t_=C1
    else: u=ease((f-(LAUNCH+8)+1)/6); c=lerp3(C1[0],C2[0],u); t_=lerp3(C1[1],C2[1],u)   # v1b: tilt-down done ON the landing frame (v1 lagged: head cut by the frame bottom at f20)
    L.kloc(cam,f,c); L.kloc(tg,f,t_)
L._const(cam); L._const(tg)
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=16; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=540; r.resolution_y=960; sc.view_settings.view_transform='Standard'; r.fps=30
r.image_settings.file_format='PNG'
if STILL:
    for f in STILL: sc.frame_set(f); r.filepath=f'{OUT}/s_{f:04d}.png'; bpy.ops.render.render(write_still=True)
else:
    sc.frame_start=int(os.environ.get('FS','0')); r.filepath=OUT+'/f_'; bpy.ops.render.render(animation=True)
