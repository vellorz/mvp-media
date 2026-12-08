# G160 fall v7 (copy of t150fall v6; owner: "his has full body movements, and yours is just the guy falling over, moving nothing at all").
# Rick #07 16.8-17.4 re-traced at 30 fps (rf5 frames):
#  - anticipation: 2 f stiffen (hips up, torso back, chin up) before the buckle
#  - buckle 7 f: knees forward + hips drop, and the torso JACKKNIFES forward at the hips (~45 deg by the end) TOWARD the lens
#    (lean pivot tipped ~27 deg about X so the torso foreshortens and the head comes at the camera), head leading the fall
#  - pitch 6 f: legs straighten and trail behind from the planted feet, torso always ahead of the legs (jackknife), falling
#    toward camera-right and down (fall line ~22 deg toward the lens); head stays near upright (world tilt <= 40 deg) so the face reads
#  - arms: splay on the drop (front arm flicks forward, back arm back), then trail back behind the body, then slap along the sides
#  - landing: head squash 2 f, head rolls back up to face the lens, feet drag, dust behind the body
#  - hat: pops off on the buckle and HANGS high in the top-left of FRAME (screen-locked while the camera drops), then drifts down
#    and settles tilted behind the head's top-left (Rick #07 f30-45)
#  - shadow follows the body in x and y
import sys,os,math; sys.path.insert(0,'/root/cc/src'); sys.path.insert(0,'/root/mm/gap-audit/kit/hat3d'); sys.path.insert(0,'/root/mm/gap-audit/kit/react147')
import bpy, lib as L, lib_faces_patch as LF, motion as MO, hat3d as H3
LF.apply(L)   # blinks 573 / swaps 574 in every test clip
from mathutils import Vector, Euler, Matrix
OUT=sys.argv[sys.argv.index('--')+1]; N=50; T=11; D=0.40   # v7: buckle starts on Rick's f11 (hat lifts f12, face hits ~f25)
sc=L.init(N); sc.frame_start=0; sc.frame_end=N-1
sc.render.resolution_x=540; sc.render.resolution_y=960   # set early: the hat's screen-locked path reads the frame aspect
cam,tg=L.cam('S',75); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
ch=L.char('S0','teacher','S',(0,0,0),(0,N-1),'neutral',arms=('arm','arm'))
MO.COMBOS['fall_face']=dict(status='MEASURED',events=[dict(at=0,ch='face',v='shock'),dict(at=14,ch='face',v='dizzy')])
L.combo(ch,T-3,'fall_face',1,face='neutral')
ln=L._lean_rig(ch); wh=ch['split']['whole']; hp=ch['hp']
H0=ln.location.z   # hip height above the feet
A_LENS=math.radians(22)   # fall line: toward camera-right AND toward the lens
FDIR=Vector((math.cos(A_LENS),-math.sin(A_LENS),0))
# per frame i=f-T: (torso pitch th, leg angle phi from vertical, hip drop fraction, head WORLD tilt, lens tip X, hip x back-shift)
P={-2:(-3,0,-0.015,-3,0,0),-1:(-5,0,-0.02,-6,-2,0),   # anticipation: stiffen, chin up
   0:(0,0,0.02,0,0,0),1:(5,1,0.05,3,5,-0.005),2:(11,2,0.09,6,10,-0.01),3:(18,3,0.12,9,15,-0.015),4:(25,4,0.15,12,19,-0.02),
   5:(32,5,0.17,15,23,-0.02),6:(38,6,0.18,18,26,-0.02),7:(43,8,0.18,21,27,-0.02),   # buckle 7 f: jackknife forward + toward the lens
   8:(48,12,0.15,24,28,0),9:(53,20,0.11,27,28,0),10:(59,30,0.07,30,28,0),11:(67,44,0.04,34,27,0),12:(77,60,0.02,38,26,0),
   13:(86,76,0.0,40,25,0),   # pitch 6 f, accelerating, legs trail the torso
   14:(91,84,0,40,24,0),15:(90,86,0,30,22,0),16:(90,86,0,22,21,0),17:(89,86,0,16,20,0)}   # impact (=Rick ~14 f after the buckle starts), head rolls up
NB=7; IMP=14
def pose(i):
    if i<-2: return (0,0,0,0,0,0)
    return P[min(i,17)]
def hip_at(i):
    th,phi,drop,hw,lx,hb=pose(i); Lg=H0*(1-drop)
    if i<=NB:   # standing / buckle: hips straight down (knees forward, feet planted), a touch back for the jackknife
        return Vector((hb,0,Lg))
    h=FDIR*(Lg*math.sin(math.radians(phi))); h.z=max(0.10,Lg*math.cos(math.radians(phi))); return h
for f in range(N):
    i=f-T; th,phi,drop,hw,lx,hb=pose(i); hip=hip_at(i)
    if i>IMP: hip=hip+FDIR*(0.03*min(2,i-IMP))   # small slide on landing
    L.kloc(ln,f,tuple(hip)); L.krot(ln,f,(math.radians(lx),math.radians(th),0))
    # head pivot: exact world tilt hw about Y, facing the lens (cancel the lean's X tip)
    Rln=Euler((math.radians(lx),math.radians(th),0),'XYZ').to_matrix(); want=Euler((0,math.radians(hw),0),'XYZ').to_matrix()
    hp.rotation_mode='QUATERNION'; hp.rotation_quaternion=(Rln.inverted()@want).to_quaternion(); hp.keyframe_insert('rotation_quaternion',frame=f)
    sq=(1.12,1,0.84) if i in (IMP,IMP+1) else (1,1,1); hp.scale=sq; hp.keyframe_insert('scale',frame=f)
# arms (local angle about the shoulder, + = hand swings back toward the hips/legs side): splay on the drop, trail, slap along the body
def arm_ang(i,sx):
    if i<-2: return -8*sx
    if i<0: return -8*sx-4*sx*(i+3)/2   # arms lift a little out on the stiffen
    if i<=NB: u=i/NB; return -8*sx+(-22 if sx>0 else 30)*math.sin(u*math.pi/2)   # front arm flicks forward/out, back arm swings back
    if i<IMP: u=(i-NB)/(IMP-NB); a0=(-30 if sx>0 else 22); a1=(26 if sx>0 else 8); return a0+(a1-a0)*(1-(1-u)**2)   # trail back behind the body
    k=i-IMP; a1=(26 if sx>0 else 8); return a1+{0:5,1:-5,2:2}.get(k,0)   # v7b: slap + small flop, then the arms STAY trailing back along the body (v7a folded them into the torso: limbs vanished)
for sx in (-1,1):
    piv=ch['A'][sx]['piv']
    for f in range(N):
        i=f-T; a=arm_ang(i-1 if i>=1 else i,sx)   # one frame of drag behind the torso
        L.krot(piv,f,(0,math.radians(a),0))
for o in (ln,hp,ch['A'][-1]['piv'],ch['A'][1]['piv']): L._const(o)
L.finish(ch)
for c_ in ch['root'].constraints: c_.mute=True   # v7: no billboard yaw on the root: the camera follows the head, and the yaw swung the lying body away from the lens
for o in (ln,hp,ch['A'][-1]['piv'],ch['A'][1]['piv']): L._const(o)
# hide the leg cards + blob; draw the legs as ink curves we can bend
for o in list(ch['split']['legs'].values())+[ch['shadow']]:
    o.animation_data_clear(); o.hide_render=True
ink=bpy.data.materials.new('legink'); ink.use_nodes=True; nt=ink.node_tree; nt.nodes.clear(); e=nt.nodes.new('ShaderNodeEmission'); e.inputs['Color'].default_value=(0.045,0.035,0.07,1); oo=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0],oo.inputs[0])
cu=bpy.data.curves.new('legs','CURVE'); cu.dimensions='3D'; cu.bevel_depth=0.0165; cu.bevel_resolution=3; cu.use_fill_caps=True
for s in (-1,1):
    sp=cu.splines.new('POLY'); sp.points.add(2)
legs=bpy.data.objects.new('legs',cu); sc.collection.objects.link(legs); cu.materials.append(ink); legs.visible_shadow=False
HX=0.075; LH=H0/2   # thigh = shin = half the hip height
def legpts(f):
    sc.frame_set(f); M=ln.matrix_world; i=f-T
    out=[]
    for s in (-1,1):
        hipw=M@Vector((s*HX,0.004,0)); foot=Vector((s*HX,0.004,0.02))
        if i>NB: foot=Vector((s*0.03,0.004,0.02))   # feet together-ish once the legs trail
        dv=hipw-foot; dd=dv.length
        if dd>2*LH*0.995: foot=hipw-dv.normalized()*2*LH*0.995; foot.z=max(foot.z,0.02); dv=hipw-foot; dd=dv.length   # feet drag when the hips slide
        mid=(hipw+foot)/2; bend=math.sqrt(max(0,LH*LH-(dd/2)**2))
        hz=Vector((dv.x,dv.y,0)); fw=FDIR if hz.length<1e-4 else hz.normalized()   # forward = horizontal leg direction (toward the fall)
        u=dv.normalized(); perp=(fw-u*fw.dot(u)); perp=perp.normalized() if perp.length>1e-4 else Vector((1,0,0))   # knees forward
        if i<=NB and i>=0: perp=(perp+Vector((0,0,0))+Vector((s*0.12,0,0))).normalized()   # knees a little apart in the buckle
        knee=mid+perp*bend
        if knee.z<0.03: knee.z=0.03
        out.append((hipw,knee,foot))
    return out
for f in range(N):
    for sp,(a,b,c) in zip(cu.splines,legpts(f)):
        for p,v in zip(sp.points,(a,b,c)): p.co=(v.x,v.y,v.z,1); p.keyframe_insert('co',frame=f)
if cu.animation_data:
    for fc in cu.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
# shadow: a soft ellipse under the WHOLE body, following its ground projection (x AND y) every frame
sh=L.plane('bodyshadow',(0,0,0),1.0,1.0,L.card_mat('shb','shadow',emit=0.0),horiz=True); sh.visible_shadow=False
for f in range(N):
    sc.frame_set(f); pts=[ln.matrix_world.translation, hp.matrix_world@Vector((0,0,0.19)), ln.matrix_world@Vector((0,0,0.55))]+[q for t3 in legpts(f) for q in t3]
    xs=[p.x for p in pts]; ys=[p.y for p in pts]; x0,x1=min(xs)-0.08,max(xs)+0.08
    sh.location=((x0+x1)/2,sum(ys)/len(ys)-0.04,0.004); sh.scale=(max(0.55,(x1-x0)),max(0.30,max(ys)-min(ys)+0.12),1)   # v7: tight under the body
    sh.keyframe_insert('location',frame=f); sh.keyframe_insert('scale',frame=f)
L._const(sh)
I=T+IMP
sc.frame_set(I); HL=hp.matrix_world.translation.copy()   # head at impact
# camera (Rick #07): medium low; small pan after the head in the buckle, then from the pitch a snap-start long glide down to the face
def ck(f,c,t): L.kloc(cam,f,c); L.kloc(tg,f,t)
def cam_pass():
    HW_=[]
    for f in range(N): sc.frame_set(f); HW_.append(hp.matrix_world.translation.copy())   
    for f in range(N):
        i=f-T; kx=0.0 if i<1 else min(1.0,0.8*i/NB) if i<=NB else min(1.0,0.8+0.2*(i-NB)/6)   # x follows the head: 80 % by the end of the buckle
        u=0.0 if i<NB+2 else min(1.0,(i-NB-2)/16.0); u=1-(1-u)**3   # y/z: glide down as the face nears the ground (Rick f20+)
        h=HW_[max(0,f-1)]; tx=(1-kx)*0.15+kx*(h.x+0.11)   # one frame of lag; head sits ~60 % across
        c=Vector((tx+0.05,(1-u)*-2.55+u*(h.y-2.25),(1-u)*0.80+u*0.33)); t=Vector((tx,(1-u)*0.0+u*h.y,(1-u)*0.88+u*0.21))
        ck(f,tuple(c),tuple(t))
cam_pass()
L._const(cam); L._const(tg)
# dust burst at impact, BEHIND the lying body (v6e)
for j,(dx,dz,sz0) in enumerate(((0.0,0.10,1.0),(-0.45,0.06,0.8),(-0.95,0.03,0.6))):   # head, torso, feet puffs
    du=L.plane(f'dust{j}',(0,0,0),0.5,0.5,L.card_mat(f'dustmat{j}',os.path.dirname(os.path.abspath(__file__))+'/fx_haze_brown.png',emit=0.85))
    for k in range(N-I+1):
        f=I+k+j; s_=sz0*(0.5+0.9*(1-0.8**(k+1))); du.location=(HL.x+dx*FDIR.x,0.9,max(0.0,dz+0.002*k)+0.05*s_)
        du.scale=(s_*2.8,1,s_*1.2)
        for p_ in ('location','scale','hide_render'): du.keyframe_insert(p_,frame=f)
    du.hide_render=True; du.keyframe_insert('hide_render',frame=I+j-1); du.keyframe_insert('hide_render',frame=0); L._const(du)
# 3D cowboy hat: rides the head, pops on the buckle, then is held high in the top-left of FRAME while the camera drops,
# then drifts down and settles tilted behind the head's top-left (Rick #07)
hat=H3.cowboy('hat',D)
def screen_pt(f,u,v,ploc_y):
    sc.frame_set(f); o=cam.location.copy(); R=(tg.location-o).to_track_quat('-Z','Y').to_matrix(); th_=cam.data.sensor_width/2/cam.data.lens   # horizontal sensor fit; portrait frame
    x=(u-0.5)*2*th_; y=(0.5-v)*2*th_*sc.render.resolution_y/sc.render.resolution_x; d=(R@Vector((x,y,-1))).normalized()   # (cam.matrix_world rotation is stale mid-script: track-to computed by hand)
    return o+d*((ploc_y-o.y)/d.y)
def hk(f,loc,rot):
    hat.location=loc; hat.rotation_euler=rot; hat.keyframe_insert('location',frame=f); hat.keyframe_insert('rotation_euler',frame=f)
def on_head(f): sc.frame_set(f); return (hp.matrix_world@Vector((0,0,0.386-0.20*D))).copy()
HY=0.70   # hat hangs a little behind the body plane
HOLD0,HOLD1,REST=T+8,T+21,T+32   # Rick: hat hangs to ~f32, settles ~f43
for f in range(N):
    i=f-T
    if i<=0: sc.frame_set(f); hk(f,on_head(f),(0,math.radians(pose(i)[3]),0)); continue
    k=i
    held=screen_pt(f,0.30-0.10*min(1,k/30),0.15-0.02*min(1,k/12),HY)   # screen-locked: top-left, drifting left (Rick f17-33)
    wob=(math.radians(10+6*math.sin(k/2.5)),math.radians(16+5*math.sin(k/3.3)),math.radians(-8+4*math.cos(k/3)))
    if f<=HOLD0:   # pop: off the head, up and back, easing into the held spot
        u=(f-T)/(HOLD0-T); u=1-(1-u)**2; base=on_head(T)+Vector((-0.02*k,0,0.08*min(k,3)))
        loc=base.lerp(held,u); rot=tuple(a*u for a in wob)
    elif f<=HOLD1: loc=held; rot=wob
    else:
        u=min(1.0,(f-HOLD1)/(REST-HOLD1)); u=u*u*(3-2*u); sc.frame_set(f)
        rest=hp.matrix_world@Vector((-0.30,0.08,0.24)); loc=held.lerp(rest,u)   # top-left of the head, brim behind it
        rot=tuple(a+(b-a)*u for a,b in zip(wob,(math.radians(4),math.radians(24),math.radians(-6))))
        if f>REST: loc=rest+Vector((0,0,0.012 if f==REST+1 else 0))
    hk(f,loc,rot)
L._const(hat)
gr=L.flat('ground',(0.78,0.62,0.40),0.9); L.box('ground',(0,20,-0.05),(80,60,0.1),gr)   # v7: bigger ground, no horizon notch
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.25,0.45,0.85,1); w.node_tree.nodes['Background'].inputs['Strength'].default_value=0.7
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(55),0,math.radians(-30))); s_=bpy.context.object.data; s_.energy=3.0; s_.use_shadow=False
sc.camera=cam; rr=sc.render; rr.engine='CYCLES'; sc.cycles.samples=int(os.environ.get('SAMPLES','11')); sc.cycles.device='CPU'; sc.cycles.use_denoising=False
rr.resolution_x=540; rr.resolution_y=960; sc.view_settings.view_transform='Standard'; rr.fps=30
rr.image_settings.file_format='PNG'
FR=os.environ.get('FRAMES')
if FR:   # quick check: only these frames
    for f in [int(x) for x in FR.split(',')]:
        sc.frame_set(f); rr.filepath=OUT+f'/f_{f:04d}.png'; bpy.ops.render.render(write_still=True)
else:
    rr.filepath=OUT+'/f_'; bpy.ops.render.render(animation=True)
