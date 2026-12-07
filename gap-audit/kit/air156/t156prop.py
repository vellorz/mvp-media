# G156 PROP SHOW test (G153 gap 2, recipes R5 + R6). Two beats, each beside its Rick example:
#  A = R5 DEFAULT pre-pose (Rick #02 18.80-20.13 '15 minutes', stopwatch): arm already out holding the stopwatch, NO body move;
#      eased push-in from a wide to an ECU of the prop over 22 f (f6..f28) landing ON 'minutes' (f28); glint f30-f32 (+2..+4).
#  B = R6 in-shot lift (Rick #05 9.80-11.13 'mirror'): seated, hand mirror lifted from the lap up IN FRONT of the face to beside
#      the head in 8 drawings on ones (f4..f11), landing f11 = -1 f before 'mirror' (f12); arm ONLY (head/torso/legs frozen);
#      blink on the raise start; glint f13-f15 (+1..+3); camera static, slow pan starts +10 f.
# usage: blender -b -P t156prop.py -- OUTDIR A|B [still frames...]
import sys,os,math,json; sys.path.insert(0,'/root/cc/src'); sys.path.insert(0,'/root/mm/gap-audit/kit/react147')
import bpy, lib as L, lib_faces_patch as LF
LF.apply(L)
A_=sys.argv[sys.argv.index('--')+1:]; OUT=A_[0]; MODE=A_[1]; STILL=[int(a) for a in A_[2:] if a.isdigit()]
N=40; TX2='/root/g156/tex/'; HANDS=json.load(open(TX2+'hands156.json'))
sc=L.init(N); sc.frame_start=0; sc.frame_end=N-1
cam,tg=L.cam('S',35); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
Q=L.ARM_PX*L.ARM_Q; ZC=(L.ARM_H/2-L.ARM_OFF-40*L.ARM_PX)*L.ARM_Q
def hand_local(card,sx): hx,hz=HANDS[card]; return (sx*hx*Q, L.POSE_DY, ZC+hz*Q)
def mat(name,rgb,rough=0.3,metal=0.0):
    return L.flat(name,rgb,rough,0.0,metal)
def tex_mat(name,path,emit=0.25):
    return L.card_mat(name,path,emit=emit)
def prop_root(ch,sx,name):
    e=L.empty(name,(0,0,0),ch['A'][sx]['piv']); return e
def key_prop(e,f,loc):
    e.location=loc; e.keyframe_insert('location',frame=f)
def glint(parent,frames,size,loc):
    cards=[]
    for k in range(3):
        o=L.plane(f'glint{k}',(0,0,0),size*(1.0,0.8,0.55)[k],size*(1.0,0.8,0.55)[k],L.card_mat(f'glintm{k}',TX2+f'fx_glint{k}.png',emit=2.0)); o.parent=parent; o.location=loc; o.visible_shadow=False; cards.append(o)
    seq=[1,0,2]   # grow, full, fade
    for k,o in enumerate(cards): L.vis(o,[(frames[i],frames[i]) for i in range(len(frames)) if seq[i%3]==k])
def bg_room_A():
    # Rick #02: prison corridor: teal tile wall, pink cell door, grey floor with a yellow line
    w=bpy.data.materials.new('tile'); w.use_nodes=True; Nn=w.node_tree.nodes; Ll=w.node_tree.links; pb=Nn['Principled BSDF']; pb.inputs['Roughness'].default_value=0.35
    tc=Nn.new('ShaderNodeTexCoord'); mp=Nn.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(math.radians(90),0,0); bt=Nn.new('ShaderNodeTexBrick'); bt.offset=0.5
    bt.inputs['Color1'].default_value=(0.20,0.62,0.70,1); bt.inputs['Color2'].default_value=(0.26,0.70,0.78,1); bt.inputs['Mortar'].default_value=(0.06,0.20,0.26,1)
    bt.inputs['Scale'].default_value=1.0; bt.inputs['Mortar Size'].default_value=0.012; bt.inputs['Brick Width'].default_value=0.36; bt.inputs['Row Height'].default_value=0.18
    Ll.new(tc.outputs['Object'],mp.inputs[0]); Ll.new(mp.outputs[0],bt.inputs['Vector']); Ll.new(bt.outputs['Color'],pb.inputs['Base Color'])
    L.box('wall',(0,1.2,1.6),(12,0.1,3.2),w,bv=0.0)
    L.box('wallhi',(0,1.19,2.6),(12,0.1,1.2),mat('paint',(0.30,0.48,0.55),0.6),bv=0.0)
    L.box('trim',(0,1.12,1.32),(12,0.06,0.06),mat('trim',(0.08,0.25,0.32),0.4),bv=0.01)
    L.box('door',(-0.85,1.13,1.0),(0.95,0.06,2.0),mat('pink',(0.92,0.32,0.62),0.35),bv=0.01)
    L.box('doorwin',(-0.85,1.09,1.55),(0.4,0.02,0.22),mat('win',(0.95,0.95,1.0),0.2),bv=0.005)
    for i in range(6): L.box(f'bar{i}',(-1.0+0.06*i,1.075,1.55),(0.015,0.02,0.24),mat('bar',(0.2,0.2,0.22),0.3,1.0),bv=0.0)
    L.box('frame',(-0.85,1.15,1.0),(1.08,0.04,2.1),mat('frame',(0.12,0.32,0.40),0.4),bv=0.01)
    L.box('ceil',(0,0,3.25),(12,6,0.1),mat('ceilm',(0.80,0.82,0.84),0.8),bv=0.0)
    L.box('floor',(0,0,-0.05),(12,12,0.1),mat('floorg',(0.78,0.80,0.82),0.5),bv=0.0)
    L.box('yline',(0,-0.5,0.001),(12,0.08,0.002),mat('yel',(0.95,0.85,0.1),0.5),bv=0.0)
    for x in (-1.5,1.5): L.box(f'lamp{x}',(x,0.2,3.1),(0.9,0.25,0.05),L.flat('lampm',(1,1,1),0.5,3.0),bv=0.0)
    w_=bpy.data.worlds.new('w'); sc.world=w_; w_.use_nodes=True; w_.node_tree.nodes['Background'].inputs['Color'].default_value=(0.6,0.75,0.8,1); w_.node_tree.nodes['Background'].inputs['Strength'].default_value=0.7
    bpy.ops.object.light_add(type='SUN',rotation=(math.radians(50),0,math.radians(-25))); s_=bpy.context.object.data; s_.energy=2.6; s_.use_shadow=True; s_.angle=math.radians(8)
def bg_town_B():
    # Rick #05: seated on a bench by a wooden rail, sunny western street behind
    wood=mat('wood',(0.42,0.24,0.12),0.7); dk=mat('wooddk',(0.25,0.13,0.06),0.7)
    L.box('rail',(0,0.9,0.95),(12,0.08,0.10),wood,bv=0.01); L.box('rail2',(0,0.9,0.55),(12,0.08,0.08),wood,bv=0.01)
    for x in (-2.4,-1.2,0,1.2,2.4): L.box(f'post{x}',(x,0.9,0.55),(0.10,0.10,1.1),dk,bv=0.01)
    L.box('deck',(0,0,-0.05),(12,4,0.1),mat('deckm',(0.48,0.30,0.16),0.6),bv=0.0)
    for i in range(-20,21): L.box(f'plank{i}',(0,-2+0.2*i,0.001),(12,0.012,0.002),dk,bv=0.0)
    L.box('street',(0,8,-0.3),(40,14,0.1),mat('dirt',(0.80,0.66,0.42),0.9),bv=0.0)
    cols=[(0.55,0.25,0.20),(0.30,0.40,0.62),(0.70,0.62,0.45),(0.45,0.55,0.40),(0.62,0.35,0.30),(0.35,0.35,0.55)]
    for i,x in enumerate(range(-12,13,3)):
        h=3.0+(i%3)*0.8; L.box(f'bld{i}',(x,11,h/2-0.3),(2.8,2,h),mat(f'bld{i}',cols[i%6],0.8),bv=0.02)
        L.box(f'bldtrim{i}',(x,9.95,h-0.4),(2.9,0.1,0.25),mat('white',(0.9,0.9,0.85),0.6),bv=0.01)
        for wx in (-0.7,0.7): L.box(f'bw{i}{wx}',(x+wx,9.95,h*0.55),(0.5,0.05,0.7),mat('glass',(0.15,0.2,0.3),0.2),bv=0.0)
    w_=bpy.data.worlds.new('w'); sc.world=w_; w_.use_nodes=True; w_.node_tree.nodes['Background'].inputs['Color'].default_value=(0.35,0.62,0.98,1); w_.node_tree.nodes['Background'].inputs['Strength'].default_value=0.9
    bpy.ops.object.light_add(type='SUN',rotation=(math.radians(45),0,math.radians(30))); s_=bpy.context.object.data; s_.energy=3.4; s_.color=(1,0.95,0.85); s_.use_shadow=True; s_.angle=math.radians(6)
if MODE=='A':
    ch=L.char('S0','teacher','S',(0.10,0,0),(0,N-1),'smug',arms=('arm','arm'))
    L.gesture(ch,1,0,'lift',inb=False)                 # PRE-POSED: arm out at the side with the stopwatch, never moves
    L.face(ch,0,'smug'); L.face(ch,29,'smug_grin')      # punch face 1 f after the noun
    L.finish(ch)
    pr=prop_root(ch,1,'sw_root'); hl=hand_local('lift',1)
    key_prop(pr,0,(hl[0]+0.02,-0.03,hl[2]+0.05)); L._const(pr)
    rim=L.cyl('sw_rim',(0,0,0),0.085,0.03,mat('silver',(0.85,0.86,0.9),0.18,1.0),v=48,rot=(math.radians(90),0,0)); rim.parent=pr
    face=L.plane('sw_face',(0,0,0),0.15,0.15,tex_mat('swface',TX2+'stopwatch_face.png',emit=0.35)); face.parent=pr; face.location=(0,-0.0165,0)
    crown=L.cyl('sw_crown',(0,0,0.10),0.02,0.03,mat('silver',(0.85,0.86,0.9),0.18,1.0),v=16); crown.parent=pr
    ring=L.cyl('sw_ring',(0,0,0.13),0.03,0.008,mat('silver',(0.85,0.86,0.9),0.18,1.0),v=24,rot=(math.radians(90),0,0)); ring.parent=pr
    glint(pr,[30,31,32],0.13,(0.05,-0.025,0.05))
    bg_room_A()
    # push-in: wide (body + door) -> ECU on the stopwatch, eased, f6..f28; lands ON 'minutes' (f28); hold
    C0=((-0.25,-3.6,1.05),(-0.25,0,1.0)); C1=C0
    for it in range(3):   # the character billboards to the camera, so re-solve the end framing with the camera at its end spot
        cam.location=C1[0]; tg.location=C1[1]; bpy.context.view_layer.update(); pw=pr.matrix_world.translation.copy()
        C1=((pw.x-0.07,pw.y-0.60,pw.z+0.02),(pw.x-0.07,pw.y,pw.z+0.02))
    print('PUSH_END',C1,pw)
    def ease(t): t=min(1,max(0,t)); return t*t*(3-2*t)
    for f in range(N):
        u=ease((f-6)/22.0); L.kloc(cam,f,tuple(C0[0][i]+(C1[0][i]-C0[0][i])*u for i in range(3))); L.kloc(tg,f,tuple(C0[1][i]+(C1[1][i]-C0[1][i])*u for i in range(3)))
    L._const(cam); L._const(tg)
else:
    ch=L.char('S0','teacher','S',(0,0,0),(0,N-1),'smug',arms=('arm','arm'))
    ln=L._lean_rig(ch); wh=ch['split']['whole']
    sy=L.BSY[L.CI['teacher']['body']]; CH_=1.1*sy*L.HR; LS=(1056-50-425)/(1056-425); DROP=300*LS*CH_/L.H1
    tex='teacher_blegsPsitR'; lc=L.plane('S0_body_sit',(0,0,0),0.8,CH_,L.card_mat(tex,tex,emit=L.TORSO_EMIT,base=L.TORSO_BASE,tint=False),coll=L.chr_coll('S'))
    lc.parent=wh; lc.location=(0,0.0015,ch['split']['zc'])
    for f in (0,N-1): L.kloc(wh,f,(0,0,-DROP))
    L._const(wh)
    SX=-1   # Rick's mirror comes up on screen left of the head
    L.gesture(ch,SX,0,'belly',inb=False)               # hand in the lap
    L.FRONT_POSES.update({f'mlift{i}' for i in range(2,6)})   # the arc passes IN FRONT of the face (Rick #05)
    oldTX=L.TX; L.TX=TX2
    for i in range(8): L.gesture(ch,SX,4+i,f'mlift{i}',inb=False)
    L.TX=oldTX
    L.face(ch,0,'smug'); L.face(ch,3,'blink'); L.face(ch,4,'smug'); L.face(ch,13,'smug_grin')
    L.finish(ch)
    for o in ch['split']['legs'].values(): o.hide_render=True
    for o in ch['split']['legs'].values():
        if o.animation_data: o.animation_data_clear()
        o.hide_render=True
    pr=prop_root(ch,SX,'mr_root')
    cards=['belly']*4+[f'mlift{i}' for i in range(8)]
    for f in range(N):
        c=cards[f] if f<len(cards) else 'mlift7'; hl=hand_local(c,SX)
        front=c in L.FRONT_POSES or c in ('mlift6','mlift7')
        key_prop(pr,f,(hl[0]+SX*0.0,-0.024 if front else -0.024,hl[2]+0.075))
    L._const(pr)
    rim=L.cyl('mr_rim',(0,0,0),0.07,0.018,mat('gold',(0.85,0.62,0.25),0.25,1.0),v=48,rot=(math.radians(90),0,0)); rim.parent=pr
    face=L.plane('mr_face',(0,0,0),0.125,0.125,tex_mat('mrface',TX2+'mirror_face.png',emit=0.5)); face.parent=pr; face.location=(0,-0.0105,0)
    hdl=L.box('mr_handle',(0,0,-0.10),(0.025,0.018,0.07),mat('gold',(0.85,0.62,0.25),0.25,1.0),bv=0.006); hdl.parent=pr
    glint(pr,[13,14,15],0.16,(-0.02,-0.03,0.02))
    bg_town_B()
    seat=(1026-560)*CH_/1050-DROP
    L.box('bench',(0,0.21,seat/2-0.01),(1.6,0.40,seat-0.02),mat('benchm',(0.30,0.17,0.08),0.7),bv=0.02)
    # static medium shot (Rick: seated, knees to hat), slow pan right starts +10 f after the noun (f22)
    for f in range(N):
        dx=0.0 if f<22 else 0.012*(f-22)
        L.kloc(cam,f,(0.0+dx,-1.15,0.66)); L.kloc(tg,f,(0.0+dx,0,0.64))
    L._const(cam); L._const(tg)
for o in bpy.data.objects:
    if o.type=='MESH' and not o.name.startswith(('sw_','mr_')): o['noink']=1
L.ink()
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=16; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=540; r.resolution_y=960; sc.view_settings.view_transform='Standard'; r.fps=30; r.image_settings.file_format='PNG'
if STILL:
    for f in STILL: sc.frame_set(f); r.filepath=f'{OUT}/s_{f:04d}.png'; bpy.ops.render.render(write_still=True)
else:
    sc.frame_start=int(os.environ.get('FS','0')); r.filepath=OUT+'/f_'; bpy.ops.render.render(animation=True)
