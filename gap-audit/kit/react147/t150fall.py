# G147 fall v4 (owner Dec 7 17:25Z: "his has full body movements, yours is just the guy falling over ... the shadow keeps in place").
# Rick #07 16.8-17.4 traced at 30 fps: knees BUCKLE first (3 f, hips drop, knees forward), then the body pitches over the planted feet
# G150 fall v6: Rick #07 framing (medium low camera that follows the head down and ends close on it), big brown dust in 3 puffs.
# with the legs straightening and trailing behind (7 f, accelerating), head tipped back to keep the face to camera, arms trailing;
# lands flat (head squash 2 f, dust burst), feet stay on the ground. Shadow follows the body. Hat = 3D cowboy hat that hangs, then drops.
import sys,os,math; sys.path.insert(0,'/root/cc/src'); sys.path.insert(0,'/root/mm/gap-audit/kit/hat3d'); sys.path.insert(0,'/root/mm/gap-audit/kit/react147')
import bpy, lib as L, lib_faces_patch as LF, motion as MO, hat3d as H3
LF.apply(L)   # blinks 573 / swaps 574 in every test clip
from mathutils import Vector
OUT=sys.argv[sys.argv.index('--')+1]; N=50; T=8; D=0.40
sc=L.init(N); sc.frame_start=0; sc.frame_end=N-1
cam,tg=L.cam('S',75); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
ch=L.char('S0','teacher','S',(0,0,0),(0,N-1),'neutral',arms=('arm','arm'))
MO.COMBOS['fall_face']=dict(status='MEASURED',events=[dict(at=0,ch='face',v='shock'),dict(at=14,ch='face',v='dizzy')])
L.combo(ch,T-3,'fall_face',1,face='neutral')
ln=L._lean_rig(ch); wh=ch['split']['whole']; hp=ch['hp']
H0=ln.location.z   # hip height above the feet
# per frame after T: (torso pitch deg, leg angle from vertical deg, hip drop fraction for the buckle, head counter-tilt deg)
P=[(0,0,0,0),(2,2,0.03,-1),(4,4,0.06,-3),(7,5,0.09,-5),(10,6,0.12,-7),(13,7,0.15,-9),(16,8,0.17,-11),(19,9,0.18,-12),   # buckle 7 f (Rick #07 16.83-17.07): knees forward, hips drop
   (27,18,0.12,-15),(38,30,0.06,-18),(51,44,0.0,-20),(64,58,0,-20),(77,70,0,-16),(86,79,0,-12),   # pitch 6 f, accelerating
   (90,84,0,-8)]   # impact (Rick ~17.30, 14 f after the buckle starts)
NB=7
FX=0.0   # feet x (planted)
def hip_at(i):
    th,phi,drop,hd=P[min(i,len(P)-1)]
    Lg=H0*(1-drop)
    if i<=NB:   # buckle: hips straight down and a little forward (knees bend, feet planted)
        return Vector((0.01*i, 0, H0*(1-drop))), th, hd, True
    return Vector((FX+H0*math.sin(math.radians(phi)), 0, max(0.10, H0*math.cos(math.radians(phi))))), th, hd, False
for f in range(N):
    i=f-T
    if i<0: hip,th,hd,bk=Vector((0,0,H0)),0,0,False
    else: hip,th,hd,bk=hip_at(i)
    if i>=len(P): hip=hip+Vector((0.03*min(2,i-len(P)+1),0,0))   # small slide on landing
    L.kloc(ln,f,(hip.x,0,hip.z)); L.krot(ln,f,(0,math.radians(th),0)); L.krot(hp,f,(0,math.radians(hd),0))
    sq=(1.12,1,0.84) if i in (len(P)-1,len(P)) else (1,1,1); hp.scale=sq; hp.keyframe_insert('scale',frame=f)
for o in (ln,hp): L._const(o)
# arms trail with gravity (plumb) while tipping, then lie along the body
for sx in (-1,1):
    for f in range(T,N):
        i=f-T; th=P[min(i,len(P)-1)][0]; L._piv_hold(ch,sx,f,-8-0.8*th*sx if i<len(P) else -8-80*sx)
L.finish(ch)
# hide the leg cards + blob; draw the legs as ink curves we can bend
for o in list(ch['split']['legs'].values())+[ch['shadow']]:
    o.animation_data_clear(); o.hide_render=True
ink=bpy.data.materials.new('legink'); ink.use_nodes=True; nt=ink.node_tree; nt.nodes.clear(); e=nt.nodes.new('ShaderNodeEmission'); e.inputs['Color'].default_value=(0.045,0.035,0.07,1); oo=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0],oo.inputs[0])
cu=bpy.data.curves.new('legs','CURVE'); cu.dimensions='3D'; cu.bevel_depth=0.0165; cu.bevel_resolution=3; cu.use_fill_caps=True
for s in (-1,1):
    sp=cu.splines.new('POLY'); sp.points.add(2)
legs=bpy.data.objects.new('legs',cu); sc.collection.objects.link(legs); cu.materials.append(ink); legs.visible_shadow=False
HX=0.075
def legpts(f):
    sc.frame_set(f); M=ln.matrix_world; i=f-T
    out=[]
    for k,s in enumerate((-1,1)):
        hipw=M@Vector((s*HX,0.004,0)); 
        if i<0: foot=Vector((s*HX,0.004,0.02)); knee=(hipw+foot)/2
        elif i<=NB:   # buckle: feet planted, knees pushed forward (+x) and apart
            foot=Vector((s*HX,0.004,0.02)); mid=(hipw+foot)/2; Lh=H0/2; d=(hipw-foot).length/2
            bend=math.sqrt(max(0,Lh*Lh-d*d)); knee=mid+Vector((bend*0.9,0,0))+Vector((s*0.01*i,0,0))
        else:   # straight legs trailing from the hip back to the feet on the ground (slight knee bend for life)
            dirv=(hipw-Vector((FX+s*0.03,0.004,0.02))); dirv.normalize(); foot=hipw-dirv*H0*0.98; foot.z=max(foot.z,0.02)
            knee=(hipw+foot)/2+Vector((0,0,0.02))
        out.append((hipw,knee,foot))
    return out
for f in range(N):
    for sp,(a,b,c) in zip(cu.splines,legpts(f)):
        for p,v in zip(sp.points,(a,b,c)): p.co=(v.x,v.y,v.z,1); p.keyframe_insert('co',frame=f)
if cu.animation_data:
    for fc in cu.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
# shadow: a soft ellipse under the WHOLE body, following its ground projection every frame
sh=L.plane('bodyshadow',(0,0,0),1.0,1.0,L.card_mat('shb','shadow',emit=0.0),horiz=True); sh.visible_shadow=False
for f in range(N):
    sc.frame_set(f); pts=[ln.matrix_world.translation, hp.matrix_world@Vector((0,0,0.19)), ln.matrix_world@Vector((0,0,0.55))]+[q for t3 in legpts(f) for q in t3]
    xs=[p.x for p in pts]; x0,x1=min(xs)-0.08,max(xs)+0.08; minz=min(p.z for p in pts)
    sh.location=((x0+x1)/2,0.02,0.004); sh.scale=(max(0.55,(x1-x0)),0.5,1); sh.keyframe_insert('location',frame=f); sh.keyframe_insert('scale',frame=f)
L._const(sh)
# dust burst on impact at the head/torso contact
I=T+len(P)-1
sc.frame_set(I); HL=hp.matrix_world.translation.copy()   # head at impact
for j,(dx,dz,sz0) in enumerate(((0.0,0.10,1.0),(-0.45,0.06,0.8),(-0.95,0.03,0.6))):   # head, torso, feet puffs
    du=L.plane(f'dust{j}',(0,0,0),0.5,0.5,L.card_mat(f'dustmat{j}',''+os.path.dirname(os.path.abspath(__file__))+'/fx_haze_brown.png',emit=0.85))
    for k in range(N-I+1):
        f=I+k+j; s_=sz0*(0.5+0.9*(1-0.8**(k+1)))*1.0; du.location=(HL.x+dx,0.9,max(0.0,dz+0.002*k)+0.05*s_)   # v6b: half size, low, behind the body except the torso puff
        du.scale=(s_*2.8,1,s_*1.2)   # v6e: cloud sits BEHIND the lying body (the body falls away from the lens); v6d: lighter, lower, all behind the body; v6c: soft translucent haze (Rick #07 dust is a see-through brown cloud, not outlined puffs); du.hide_render=False
        for p_ in ('location','scale','hide_render'): du.keyframe_insert(p_,frame=f)
    du.hide_render=True; du.keyframe_insert('hide_render',frame=I+j-1); du.keyframe_insert('hide_render',frame=0); L._const(du)
# 3D cowboy hat: rides the head to the hit, then HANGS in the air (Rick #07: ~1 s), small drift and slow spin, then drops toward the head
hat=H3.cowboy('hat',D)
def hk(f,loc,rot):
    hat.location=loc; hat.rotation_euler=rot; hat.keyframe_insert('location',frame=f); hat.keyframe_insert('rotation_euler',frame=f)
for f in range(T+1):
    sc.frame_set(f); p=hp.matrix_world@Vector((0,0,0.386-0.20*D)); hk(f,p.copy(),(0,math.radians(-0.6*P[0][0]),0))
sc.frame_set(T); p0=(hp.matrix_world@Vector((0,0,0.386-0.20*D))).copy()
for k in range(1,N-T):
    f=T+k; hang=k<22
    hang=k<26
    if hang: loc=p0+Vector((0.006*k,0,0.010*min(k,5)-0.0008*max(0,k-5))); rot=(math.radians(4*math.sin(k/3)),math.radians(-3-0.8*k),0)
    else:
        u=min(1,(k-26)/6); sc.frame_set(f); tgt=hp.matrix_world@Vector((-0.05,0,0.30)); loc=p0.lerp(tgt,u*u)+Vector((0.006*k,0,0)); rot=(0,math.radians(-20-60*u*u),0)
    hk(f,loc,rot)
L._const(hat)
# v6 camera (Rick #07): medium, low (horizon ~55 % H), body ~60 % of frame height; from the pitch it glides down after the head
# (snap-start + long glide, G148) and ends close and low on the face in the dirt
def ck(f,c,t): L.kloc(cam,f,c); L.kloc(tg,f,t)
C0=(0.15,-2.55,0.80); T0=(0.15,0,0.88); C1=(HL.x-0.05,-1.15,0.32); T1=(HL.x-0.12,0,0.22)
for f in range(N):
    u=0.0 if f<T+NB else min(1.0,(f-T-NB)/14.0); u=1-(1-u)**3
    ck(f,tuple(a_+(b_-a_)*u for a_,b_ in zip(C0,C1)),tuple(a_+(b_-a_)*u for a_,b_ in zip(T0,T1)))
L._const(cam); L._const(tg)
gr=L.flat('ground',(0.78,0.62,0.40),0.9); L.box('ground',(0,2,-0.05),(14,14,0.1),gr)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.25,0.45,0.85,1); w.node_tree.nodes['Background'].inputs['Strength'].default_value=0.7
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(55),0,math.radians(-30))); s_=bpy.context.object.data; s_.energy=3.0; s_.use_shadow=False
sc.camera=cam; rr=sc.render; rr.engine='CYCLES'; sc.cycles.samples=10; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
rr.resolution_x=540; rr.resolution_y=960; sc.view_settings.view_transform='Standard'; rr.fps=30
rr.filepath=OUT+'/f_'; rr.image_settings.file_format='PNG'; bpy.ops.render.render(animation=True)
