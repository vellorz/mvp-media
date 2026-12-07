# G159 TOOL test (G153 gap 4: tool use per tool) beside Rick #22 0.00-1.33 "He drilled 82 holes": hand brace drill.
# Measured (G159_TOOLS_SNEAK_CATCH.md T2): a ROTARY tool is a CONTINUOUS crank for the whole shot (not G88's 2 strokes):
# ~9 f per turn on ones, crank arm only, the other hand presses the knob; the head sways smoothly +-0.05 HW, period ~18 f,
# face fixed (pursed 'o'). Then an eased push (6 f, f30-f36) into an ECU of the bit landing ON 'holes' (f36); sawdust on ones.
# Words (f0 = 0.00 s): He f0, drilled f3, 82 f15, holes f36.   usage: blender -b -P t159tool.py -- OUTDIR [still frames]
import sys,os,math,json; sys.path.insert(0,'/root/cc/src')
import bpy, lib as L, lib_faces_patch as LF
LF.apply(L)
A_=sys.argv[sys.argv.index('--')+1:]; OUT=A_[0]; STILL=[int(a) for a in A_[1:] if a.isdigit()]
N=40; TX2='/root/g159/tex/'; HANDS=json.load(open(TX2+'hands159.json'))
HOLES=36; ZA=0.70; R=0.075; XH=0.33; XK=0.12; YA=-0.07; DEG=40     # = gen159.py
sc=L.init(N); sc.frame_start=0; sc.frame_end=N-1
cam,tg=L.cam('S',35); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
ch=L.char('S0','teacher','S',(0,0,0),(0,N-1),'whistle',arms=('arm','arm'))
ln=L._lean_rig(ch); hp=ch['hp']
oldTX=L.TX; L.TX=TX2
L.FRONT_POSES.add('knob')
L.gesture(ch,-1,0,'knob',inb=False)                  # left hand presses the knob (pre-posed at the cut)
for f in range(N): L.gesture(ch,1,f,f'crank{f%9}',inb=False)   # right hand turns the crank: 9 drawings, 40 deg per frame, on ones
L.TX=oldTX
L.face(ch,0,'whistle'); L.face(ch,HOLES,'determined')
# head sway (Rick #22 head x 200.7 -> 192.7 (f6) -> 205.1 (f16) -> 198 (f24)): +-0.05 HW, period ~18 f, smooth on ones;
# the torso rocks with it (react147 rule: head and torso move together), keys every frame, constant
h0=hp.location.copy(); l0=ln.rotation_euler.copy()
for f in range(N):
    s=math.sin(2*math.pi*(f-1)/18.0)
    hp.location=(h0.x-0.022*s,h0.y,h0.z+0.004*math.cos(2*math.pi*f/9.0)); hp.keyframe_insert('location',frame=f)
    ln.rotation_euler=(l0.x,l0.y+math.radians(1.6*s),l0.z); ln.keyframe_insert('rotation_euler',frame=f)
L._const(hp); L._const(ln)
L.finish(ch)
# ---- brace drill: axis along +x from the knob to the box; the crank grip turns DEG per frame in the y-z plane ----
def m(n,rgb,r=0.4,met=0.0): return L.flat(n,rgb,r,0.0,met)
iron=m('iron',(0.10,0.10,0.11),0.35,0.8); wood=m('knobwood',(0.45,0.22,0.08),0.5)
ax=L.empty('drill_axis',(0,YA,ZA))
def rod(n,x0,x1,rad,mat,y=0.0,z=0.0):
    o=L.cyl(n,(0,0,0),rad,abs(x1-x0),mat,v=16,rot=(0,math.radians(90),0)); o.parent=ax; o.location=((x0+x1)/2,y,z); return o
def rad_arm(n,x,rad,mat):
    o=L.cyl(n,(0,0,0),rad,R,mat,v=12); o.parent=ax; o.location=(x,0,R/2); return o
rod('d_shaft1',XK+0.02,0.28,0.010,iron); rad_arm('d_arm1',0.28,0.010,iron)
rod('d_grip',0.28,0.38,0.016,wood,z=R); rad_arm('d_arm2',0.38,0.010,iron)
rod('d_shaft2',0.38,0.50,0.010,iron); rod('d_chuck',0.46,0.50,0.018,iron); rod('d_bit',0.50,0.56,0.005,iron)
kn=L.sph('d_knob',(XK,YA,ZA),0.032,wood,sc_=(0.8,1,1))
for f in range(N):
    ax.rotation_euler=(math.radians(-DEG*f),0,0); ax.keyframe_insert('rotation_euler',frame=f)   # grip z = ZA + R cos(th): matches crank{f%9}
L._const(ax)
# ---- the box being drilled (82 holes on its face), and sawdust ----
bx=L.box('d_box',(0.70,YA+0.02,0.42),(0.30,0.30,0.84),m('boxwood',(0.84,0.62,0.27),0.7),bv=0.01)
hm=bpy.data.materials.new('holes'); hm.use_nodes=True; hn=hm.node_tree.nodes; it=hn.new('ShaderNodeTexImage'); it.image=bpy.data.images.load(TX2+'boxholes.png')
hm.node_tree.links.new(it.outputs['Color'],hn['Principled BSDF'].inputs['Base Color']); hn['Principled BSDF'].inputs['Roughness'].default_value=0.8
fc=L.plane('d_boxface',(0.5490,YA+0.02,0.42),0.30,0.84,hm); fc.rotation_euler.z=math.radians(-90)
import random; random.seed(159); dust=m('dust',(0.80,0.60,0.30),0.9)
specks=[L.sph(f'd_dust{i}',(0,0,0),0.006,dust) for i in range(14)]
for i,o in enumerate(specks):
    born=random.randint(0,8); vx=-0.004+random.random()*0.012; vy=-0.010-random.random()*0.010; vz=0.004+random.random()*0.010
    for f in range(N):
        t=(f-born)%10                            # each speck re-launches every 10 f from the bit (a steady trickle, on ones)
        o.location=(0.555+vx*t,YA-0.01+vy*t,ZA+vz*t-0.0018*t*t); o.keyframe_insert('location',frame=f)
    L._const(o)
# ---- set: castle stone wall + grass (Rick #22) ----
st=bpy.data.materials.new('stone'); st.use_nodes=True; Nn=st.node_tree.nodes; Ll=st.node_tree.links; pb=Nn['Principled BSDF']; pb.inputs['Roughness'].default_value=0.9
tc=Nn.new('ShaderNodeTexCoord'); mp=Nn.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(3,3,3); bt=Nn.new('ShaderNodeTexBrick')
bt.inputs['Color1'].default_value=(0.42,0.42,0.40,1); bt.inputs['Color2'].default_value=(0.52,0.51,0.48,1); bt.inputs['Mortar'].default_value=(0.22,0.22,0.22,1); bt.inputs['Mortar Size'].default_value=0.02
Ll.new(tc.outputs['Object'],mp.inputs[0]); Ll.new(mp.outputs[0],bt.inputs['Vector']); Ll.new(bt.outputs['Color'],pb.inputs['Base Color'])
L.box('wall',(0,2.6,2.5),(10,0.3,5),st,bv=0.0)
L.box('ground',(0,1,-0.05),(12,12,0.1),m('grass',(0.25,0.55,0.12),0.9),bv=0.0)
L.box('path',(0,1.9,0.002),(10,0.9,0.004),m('dirt',(0.45,0.33,0.20),0.9),bv=0.0)
for o in bpy.data.objects:
    if o.type=='MESH' and not o.name.startswith(('S0','d_box','d_knob','d_grip')): o['noink']=1
L.ink()
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.45,0.62,0.95,1); w.node_tree.nodes['Background'].inputs['Strength'].default_value=0.8
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(50),0,math.radians(-35))); s_=bpy.context.object.data; s_.energy=3.0; s_.use_shadow=False
# ---- camera: static medium 3/4 from the left (Rick), then an eased push f30-f36 into an ECU of the bit landing ON 'holes' ----
def ease(t): t=min(1,max(0,t)); return t*t*(3-2*t)
C0=((-0.28,-1.20,0.92),(0.24,0,0.80)); C1=((0.22,-0.42,0.80),(0.56,YA,0.70))
for f in range(N):
    u=ease((f-29)/(HOLES-29)) if f>29 else 0.0
    L.kloc(cam,f,tuple(C0[0][i]+(C1[0][i]-C0[0][i])*u for i in range(3))); L.kloc(tg,f,tuple(C0[1][i]+(C1[1][i]-C0[1][i])*u for i in range(3)))
L._const(cam); L._const(tg)
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=12; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=540; r.resolution_y=960; sc.view_settings.view_transform='Standard'; r.fps=30; r.image_settings.file_format='PNG'
if STILL:
    for f in STILL: sc.frame_set(f); r.filepath=f'{OUT}/s_{f:04d}.png'; bpy.ops.render.render(write_still=True)
else:
    sc.frame_start=int(os.environ.get('FS','0')); r.filepath=OUT+'/f_'; bpy.ops.render.render(animation=True)
