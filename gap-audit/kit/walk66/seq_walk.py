# G61 round 2: Rick #25 pick-up rebuilt from traced keys (research probe, not a video render)
import sys, math, json; sys.path.insert(0,'/root/cc/src')
import bpy, lib as L
from mathutils import Vector
OUT=sys.argv[sys.argv.index('--')+1]
import os; PD=os.environ['PD']; P=json.load(open(PD+'/plan.json')); N=len(P); HWm=0.43
sc=L.init(N); sc.frame_start=0; sc.frame_end=N-1
cam,tg=L.cam('S',85); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
ch=L.char('S0','teacher','S',(0,0,0),(0,N),'neutral',arms=('arm','arm'))
ln=L._lean_rig(ch); wh=ch['split']['whole']; root=ch['root']; sy=L.BSY[L.CI['teacher']['body']]
for b in ch['bodies'].values(): b.hide_render=True
for sx in (-1,1):
    for o in ch['A'][sx]['cards'].values(): o.hide_render=True
top=ch['split']['top']; qR=L._top_card(ch,'qR'); qR.animation_data_clear() if qR.animation_data else None
C=L.chr_coll('S'); legs=[]
for p in P:
    t=f"{PD}/legs/legs_{p['f']:03d}.png"
    o=L.plane(f"S0_body_seq{p['f']:03d}",(0,0,0),0.8,1.1*sy*L.HR,L.card_mat(f"seqlegs{p['f']}",t,emit=L.TORSO_EMIT,base=L.TORSO_BASE,tint=False),coll=C)
    o.parent=wh; o.location=(0,0.0015,ch['split']['zc']); legs.append(o)
def hide(o,f,h): o.hide_render=h; o.keyframe_insert('hide_render',frame=f)
ink=L._ink_mat()
arms={}
for sx in (-1,1):
    cu=bpy.data.curves.new(f'arm{sx}','CURVE'); cu.dimensions='3D'; cu.bevel_depth=0.058*HWm/2; cu.bevel_resolution=3; cu.use_fill_caps=True
    sp=cu.splines.new('NURBS'); sp.points.add(2); sp.order_u=3; sp.use_endpoint_u=True; sp.resolution_u=16
    ob=bpy.data.objects.new(f'arm{sx}',cu); C.objects.link(ob); ob.data.materials.append(ink)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.026,segments=16,ring_count=8); mt=bpy.context.object; mt.scale=(1,0.5,1); mt.data.materials.append(ink)
    arms[sx]=(ob,sp,mt)
gr=L.flat('ground',(0.30,0.16,0.06),0.9); g=L.box('ground',(0,2,-0.05),(12,12,0.1),gr)
wd=L.flat('wood',(0.45,0.25,0.08),0.7)
for i in range(-2,12): L.box(f'post{i}',(i*0.9,1.2,0.9),(0.1,0.1,1.8),wd)
L.box('wall',(4,1.35,1.2),(14,0.1,2.4),L.flat('wall',(0.42,0.10,0.08),0.8))
FK=set(ch['F'])
def fk(k): return k if k in FK else (k.split('@')[0] if k.split('@')[0] in FK else 'neutral')
LU,LF=0.21,0.22
HP=ch['hp']; HP0=HP.location.copy(); HPR=HP.rotation_euler.copy()
import bmesh
def hem_key(o):   # G68: subdivide the torso card and add a 'hem' shape key: the lower half swings back, most at the hem
    me=o.data; bm=bmesh.new(); bm.from_mesh(me)
    bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if abs(e.verts[0].co.z-e.verts[1].co.z)>1e-6],cuts=12,use_grid_fill=True)
    bm.to_mesh(me); bm.free()
    zs=[v.co.z for v in me.vertices]; zt,zb=max(zs),min(zs)
    o.shape_key_add(name='Basis'); k=o.shape_key_add(name='hem')
    for i,v in enumerate(me.vertices):
        w=max(0.0,((zt+zb)/2-v.co.z)/((zt-zb)/2)); k.data[i].co.x=v.co.x-HWm*(w**1.6)
    return k
HEMK=[hem_key(o) for o in (qR,top)]
def feat_key(o):   # G68 face: features slide down inside a fixed outline (radial mesh warp; rim stays put)
    me=o.data; bm=bmesh.new(); bm.from_mesh(me)
    bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=16,use_grid_fill=True); bm.to_mesh(me); bm.free()
    xs=[v.co.x for v in me.vertices]; R=(max(xs)-min(xs))/2*0.92; zc=(-o.location.z+0.2535*L.HS)   # disc centre in card-local z
    o.shape_key_add(name='Basis'); k=o.shape_key_add(name='featdown'); k.slider_min=-1.5
    for i,v in enumerate(me.vertices):
        r=((v.co.x)**2+(v.co.z-zc)**2)**0.5/R; w=max(0.0,1-r*r)**1.5
        k.data[i].co.z=v.co.z-0.03*HWm*w
    return k
FEATK=[feat_key(o) for o in ch['F'].values()]
for p in P:
    f=p['f']
    L.kloc(root,f,(p['root'][0],p['root'][1],0))
    L.kloc(wh,f,(p['hip'][0]*HWm,0,(p['hip'][1]-1.45)*HWm)); L.krot(ln,f,(0,math.radians(p['lean']),0))
    for i,o in enumerate(legs): hide(o,f,i!=f)
    hide(top,f,p['top']!='F'); hide(qR,f,p['top']!='qR')
    if 'head' in p and 'feat' in p['head']:
        for k in FEATK: k.value=p['head']['feat']; k.keyframe_insert('value',frame=f)
    if 'body' in p:
        for k in HEMK: k.value=p['body']['hem']; k.keyframe_insert('value',frame=f)
    if 'head' in p:   # G67 head physics on the head pivot (pivot sits at the neck, so squash keeps the chin on the body)
        hd=p['head']; HP.location=(HP0.x,HP0.y,HP0.z+hd['dz']*HWm); HP.keyframe_insert('location',frame=f)
        HP.scale=(hd['sx'],1.0,hd['sy']); HP.keyframe_insert('scale',frame=f)
        HP.rotation_euler=(HPR.x,HPR.y+math.radians(hd['tilt']-float(__import__('os').environ.get('HEADUP','1.2'))*p['lean']),HPR.z)   # G70: the head keeps only ~1/3 of the body lean (Rick #07 head ~8 deg forward on a ~15 deg body); HP.keyframe_insert('rotation_euler',frame=f)
    face=fk(p['face'])
    for k,o in ch['F'].items(): hide(o,f,k!=face)
    rx=p['root'][0]; L.kloc(cam,f,(rx+0.10,-4.0,0.80)); L.kloc(tg,f,(rx+0.10,0,0.62))   # Rick tracks the walker side-on
HATON=__import__('os').environ.get('HAT')
if HATON:   # G67 hat follow-through probe: the hat rides the head pivot but trails the head's own bob/tilt by ~2 f (Rick #07)
    _e=__import__('os').environ; HN=_e.get('HATNAME','cowboy'); HM=json.load(open('/root/g61/hat/cards/hats_meta.json'))[HN]   # G70 hat card library (kit hats.py + export.py)
    HPNG=f'/root/g61/hat/cards/{HN}.png'; HWH=HM['w_D']*HWm; HAR=HM['w_D']/HM['h_D']
    ZH=0.2535*L.HS+HM['cy_D']*HWm; XH=HM['cx_D']*HWm   # card centre = disc centre + HATDZ*D (0.5 puts the brim 0.15 D under the crown of the head, Rick #07)
    hat=L.plane('S0_hat',(0,0,0),HWH,HWH/HAR,L.card_mat('hatm',HPNG,emit=L.HEAD_EMIT,base=L.HEAD_BASE,tint=False),coll=C); hat.parent=HP
    def hz(i): p=P[max(0,min(N-1,i))]; return p['hip'][1]+p.get('head',{}).get('dz',0)
    def ht(i): p=P[max(0,min(N-1,i))]; return p.get('head',{}).get('tilt',0)
    import sys as _s; _s.path.insert(0,'/root/g61/seq'); import secondary as SEC
    HZ=[hz(i) for i in range(N)]; HT=[ht(i) for i in range(N)]
    DZ,DA=SEC.follow_drag(HZ,parent_ang=HT,gz=1.0,ga=1.0,omega=1.2,zeta=0.8)   # G69: hat chases the head (Rick #07: hat lowest on the face at the head's top)
    HPW=[]
    for p in P: sc.frame_set(p['f']); bpy.context.view_layer.update(); HPW.append(math.degrees(HP.matrix_world.to_euler().y))
    HPM=sum(HPW)/len(HPW); HBASE=float(_e.get('HATTILT','8'))   # G70: Rick's hat dips ~6-8 deg toward the walk; it does NOT inherit the body lean
    for p in P:
        f=p['f']
        hat.location=(XH,-0.025,ZH+DZ[f]*HWm); hat.keyframe_insert('location',frame=f)
        hat.rotation_euler=(hat.rotation_euler.x,math.radians(HBASE+(HPW[f]-HPM)+DA[f]-HPW[f]),hat.rotation_euler.z); hat.keyframe_insert('rotation_euler',frame=f)
        continue
        hat.rotation_euler=(hat.rotation_euler.x,math.radians(DA[f]+float(_e.get('HATROT','0'))),hat.rotation_euler.z); hat.keyframe_insert('rotation_euler',frame=f)
for o in (root,wh,ln,cam,tg): L._const(o) if o in (wh,ln) else None
# arms + ball need evaluated shoulder positions
for p in P:
    f=p['f']; sc.frame_set(f); bpy.context.view_layer.update(); M=root.matrix_world
    for sx,key in ((-1,'hL'),(1,'hR')):
        ob,sp,mt=arms[sx]; S=ch['A'][sx]['piv'].matrix_world.translation.copy()
        FAR=(p.get('far')=='R' and sx==1) or (p.get('far')=='L' and sx==-1)
        if FAR: S=S+M.to_3x3()@Vector((0,0.06,0))   # G70: far arm lives BEHIND the torso card (Rick #07: only the forearm+hand show when it swings past the body)
        H=M@Vector((p[key][0]*HWm,-0.03,p[key][1]*HWm))
        ak='aL' if key=='hL' else 'aR'
        if ak in p: H=S+M.to_3x3()@Vector((p[ak][0]*HWm,(0.0 if FAR else -0.02),p[ak][1]*HWm))   # hand relative to its own shoulder (side walk swing)
        d=H-S; dl=d.length; Lt=LU+LF
        if dl>=Lt*0.995: H=S+d.normalized()*Lt*0.995; d=H-S; dl=d.length
        a=(LU*LU-LF*LF+dl*dl)/(2*dl); h=math.sqrt(max(0,LU*LU-a*a))
        xax=M.to_3x3()@Vector((1,0,0)); zax=Vector((0,0,1)); u=d.normalized()
        n=(xax*sx) if not p.get('elb') else (xax*p['elb']); n=n-u*n.dot(u)
        if n.length<1e-4: n=zax
        n.normalize(); E=S+u*a+n*h
        M_=(S+H)/2; Cp=M_+(2*E-(S+H)/2-M_)*0.45   # Rick noodle arm: a soft bow, never a hairpin elbow
        for i,v in enumerate((S,Cp,H)):
            sp.points[i].co=(v.x,v.y,v.z,1.0); sp.points[i].keyframe_insert('co',frame=f)
        mt.location=H; mt.keyframe_insert('location',frame=f)
for ob in [arms[s][0].data for s in arms]+[arms[s][2] for s in arms]:
    ad=ob.animation_data
    if ad and ad.action:
        for fc in ad.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.10,0.14,0.26,1); w.node_tree.nodes['Background'].inputs['Strength'].default_value=1.0
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(55),0,math.radians(-30))); s_=bpy.context.object.data; s_.energy=3.0; s_.color=(1.0,0.8,0.6); s_.use_shadow=False
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=6; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=540; r.resolution_y=960; sc.view_settings.view_transform='Standard'; r.fps=30
r.filepath=OUT+'/f_'; r.image_settings.file_format='PNG'
if __import__('os').environ.get('PROBE'): exec(open('/tmp/probe_rot.py').read()); raise SystemExit
FR=__import__('os').environ.get('FR')
if FR:
    for f in map(int,FR.split(',')): sc.frame_set(f); r.filepath=OUT+'/s_%03d.png'%f; bpy.ops.render.render(write_still=True)
else: bpy.ops.render.render(animation=True)
