# G155 sit/stand + comic chair fall test (Rick #02 48.20-50.30 and #24 34.50-35.70). Run:
#   blender -b -P t155.py -- OUTDIR MODE(sit|fall) LEGDIR      (LEGDIR from gen155.py; FR=0,10 env renders stills only)
# Characters on ones (constant keys); camera keyed every frame (smooth move, runs during the posture change - G153 finding 4).
import sys,os,math,json; sys.path.insert(0,'/root/cc/src'); sys.path.insert(0,'/root/mm/gap-audit/kit')
import bpy, lib as L, lib_faces_patch as LF
LF.apply(L)   # blinks 573 in every test clip
A=sys.argv[sys.argv.index('--')+1:]; OUT,MODE,LD=A[0],A[1],A[2]
P=json.load(open(f'{LD}/{MODE}/plan.json')); N=len(P); HW=0.43
sc=L.init(N); sc.frame_start=0; sc.frame_end=N-1
cam,tg=L.cam('S',50); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
ch=L.char('S0','teacher','S',(0,0,0),(0,N-1),'neutral',arms=('arm','arm'))
ln=L._lean_rig(ch); wh=ch['split']['whole']; hp=ch['hp']; sy=L.BSY[L.CI['teacher']['body']]
FK=set(ch['F'])
def fk(k): return k if k in FK else (k.split('@')[0] if k.split('@')[0] in FK else 'neutral')
def Z(k): return 0.649+(k-1.45)*HW   # world z of a leg-drawing point at k head widths (hip 1.45 = standing)
# ---- per-frame leg cards (one card per distinct drawing, shown on its frames) ----
C=L.chr_coll('S'); cards={}
for f,p in enumerate(P):
    i=p['card']
    if i not in cards:
        t=f'{LD}/{MODE}/legs_{i:03d}.png'
        o=L.plane(f'S0_body_g155_{i:03d}',(0,0,0),0.8,1.1*sy*L.HR,L.card_mat(f'g155legs_{MODE}{i}',t,emit=L.TORSO_EMIT,base=L.TORSO_BASE,tint=False),coll=C)
        o.parent=wh; o.location=(0,0.0015,ch['split']['zc']); cards[i]=(o,[])
    cards[i][1].append([f,f])
for i,(o,R) in cards.items(): L.vis(o,R)
gm=L.flat('frame',(0.55,0.56,0.60),0.35,metal=0.6)
if MODE=='sit':
    for f,p in enumerate(P): L.kloc(wh,f,(0,0,(p['hip']-1.45)*HW))
    # Rick #02: alarmed -> O-eyes on 'pacing' (f11); flat lids on 'the time'; held through the sit ('eyes go wide only on the next event')
    L.face(ch,0,fk('worried')); L.face(ch,11,fk('shock')); L.face(ch,33,fk('annoyed'))
    # chair (front view): seat top just under the thigh line, everything behind the body cards (y > 0)
    st=0.275; wd=L.flat('wood',(0.42,0.25,0.14),0.8)
    L.box('seat',(0,0.21,st-0.02),(0.52,0.38,0.04),wd,bv=0.008)
    for x in (-0.23,0.23):
        L.box(f'legF{x}',(x,0.045,(st-0.04)/2),(0.035,0.035,st-0.04),wd,bv=0.004)
        L.box(f'legB{x}',(x,0.375,0.46),(0.035,0.035,0.92),wd,bv=0.004)
    L.box('back',(0,0.375,0.80),(0.50,0.03,0.18),wd,bv=0.008); L.box('rail',(0,0.375,0.58),(0.46,0.025,0.05),wd,bv=0.004)
    # set: floor + back wall (plain stand-in for a painted room)
    L.box('ground',(0,2,-0.05),(12,12,0.1),L.flat('ground',(0.48,0.42,0.40),0.9))
    L.box('wall',(0,1.6,1.5),(8,0.1,3.0),L.flat('wall',(0.78,0.45,0.55),0.9))
    # camera: slow push-in over the whole beat (Rick #02 pushes in through both the rise and the sit)
    for f in range(N):
        u=f/(N-1); L.kloc(cam,f,(0.05,-2.25+0.35*u,0.78-0.03*u)); L.kloc(tg,f,(0.05,0,0.60-0.02*u))
    bg=(0.55,0.45,0.6)
else:
    ch['topsched']=[(0,'qR')]; L._top_card(ch,'qR')   # 3/4 torso toward the legs (Rick #24 lawn chair)
    L.face(ch,0,fk('deadpan@R1')); L.face(ch,9,fk('deadpan'))   # head to the lens 3 f before 'fall'; deadpan THROUGH the fall (R4)
    z0=(0.80-1.45)*HW; L.kloc(wh,0,(0,0,z0))
    # lawn chair in profile, parented to 'whole' so body + chair tip as ONE rigid unit
    st=0.255; fab=L.flat('fabric',(0.10,0.55,0.42),0.8); parts=[]
    parts.append(L.box('seat',(0.06,0.17,st-0.015),(0.40,0.30,0.03),fab,bv=0.005))
    parts.append(L.box('backp',(-0.19,0.17,st+0.27),(0.035,0.30,0.52),fab,bv=0.005))
    for y in (0.03,0.31):
        parts.append(L.box(f'legF{y}',(0.24,y,(st-0.03)/2),(0.025,0.025,st-0.03),gm,bv=0))
        parts.append(L.box(f'legB{y}',(-0.17,y,(st-0.03)/2),(0.025,0.025,st-0.03),gm,bv=0))
        parts.append(L.box(f'post{y}',(-0.205,y,st+0.27),(0.025,0.025,0.56),gm,bv=0))
        parts.append(L.box(f'arm{y}',(0.02,y,st+0.17),(0.40,0.025,0.025),gm,bv=0))
    for o in parts:
        mw=o.matrix_world.copy(); o.parent=wh; o.location=o.location-wh.location   # whole sits at the seated drop: keep world place
    # Rick #24 recline: torso and lawn-chair back lean ~10 deg back (top toward screen left)
    LEAN=math.radians(-10); L.krot(ln,0,(0,LEAN,0))
    for o in [o for o in parts if o.name.startswith(('backp','post'))]:
        bx,bz=o.location.x,o.location.z; base=(-0.19,st-z0)   # rotate about the seat-back joint (whole-local)
        dx,dz=bx-base[0],bz-base[1]; o.location=(base[0]+dx*math.cos(LEAN)+dz*math.sin(LEAN),o.location.y,base[1]-dx*math.sin(LEAN)+dz*math.cos(LEAN)); o.rotation_euler=(0,LEAN,0)
    # R4 comic seated fall, angles read off Rick #24 frame by frame (5,10,15,25,35,45,55,65,80,90 deg from f12): tip starts on 'fall' +0..1 f,
    # nearly linear with a mild ease-in, ground ON 'over' (f21), no bounce. Body + chair = one rigid unit about the back feet.
    # Rick keeps the HEAD UPRIGHT through the whole fall (head counter-rotates; face deadpan); camera tilts down after the falling body.
    PX=-0.27; F0,F1=12,21
    for f in range(N):
        t=min(1.0,max(0.0,(f-F0)/(F1-F0))); a=-math.radians(90)*(0.5*t+0.5*t*t)
        vx,vz=-PX,z0   # whole origin relative to the pivot (PX,0)
        x=vx*math.cos(a)+vz*math.sin(a); z=-vx*math.sin(a)+vz*math.cos(a)
        L.kloc(wh,f,(PX+x,0,z)); L.krot(wh,f,(0,a,0))
        sh=ch['shadow']; sh.location=(PX+0.32*math.cos(a)+0.45*math.sin(a),0,sh.location.z); sh.keyframe_insert('location',frame=f)   # blob follows the body centre
        HU=float(os.environ.get('HEADUP','1.0')); hp.rotation_euler=(0,-(a+LEAN)*HU,0); hp.keyframe_insert('rotation_euler',frame=f)
    L.box('ground',(0,2,-0.05),(12,12,0.1),L.flat('ground',(0.36,0.62,0.22),0.9))
    # wind debris (Rick #24: specks blown across on ones through the whole shot)
    import random; rnd=random.Random(155); dm=L.flat('debris',(0.12,0.10,0.08),0.9)
    for k in range(7):
        o=L.box(f'deb{k}',(0,0,0),(0.025,0.004,0.014),dm,bv=0); x0=rnd.uniform(-1.6,0.9); z0_=rnd.uniform(0.6,1.9); vx=rnd.uniform(0.05,0.09); vz=rnd.uniform(-0.01,0.02)
        for f in range(N):
            x=((x0+vx*f+1.7)%2.8)-1.7; o.location=(x,0.8,z0_+vz*f+0.02*math.sin(f*0.9+k)); o.rotation_euler=(0,f*0.7+k,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
        L._const(o)
    for f in range(N):   # slight push-in (Rick #24: near static)
        u=f/(N-1); d=min(1.0,max(0.0,(f-13)/11.0)); d=d*d*(3-2*d)   # Rick #24: near-static push, then the frame tilts down after the fall
        L.kloc(cam,f,(-0.32,-2.50+0.15*u,1.05-0.10*d)); L.kloc(tg,f,(-0.36,0,0.80-0.16*d))
    bg=(0.45,0.65,0.92)
L.finish(ch)
for o in ch['split']['legs'].values(): L._revis(o,[])   # stock standing legs off: the g155 cards carry the legs
for o in (wh,hp,ln,ch['shadow']): L._const(o)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=bg+(1,); w.node_tree.nodes['Background'].inputs['Strength'].default_value=0.8
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(55),0,math.radians(-30))); s_=bpy.context.object.data; s_.energy=3.0; s_.use_shadow=False
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=12; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=540; r.resolution_y=960; sc.view_settings.view_transform='Standard'; r.fps=30
r.image_settings.file_format='PNG'
FR=os.environ.get('FR')
if FR:
    for f in map(int,FR.split(',')): sc.frame_set(f); r.filepath=OUT+'/s_%03d.png'%f; bpy.ops.render.render(write_still=True)
else:
    if os.environ.get('FS'): sc.frame_start=int(os.environ['FS'])   # resume a stopped render
    r.filepath=OUT+'/f_'; bpy.ops.render.render(animation=True)
