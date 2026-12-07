# G61 round 2: Rick #25 pick-up rebuilt from traced keys (research probe, not a video render)
import sys, math, json; sys.path.insert(0,'/root/cc/src')
import bpy, lib as L
from mathutils import Vector
OUT=sys.argv[sys.argv.index('--')+1]
P=json.load(open('/root/g61/seq/outs2/plan.json')); N=len(P); HWm=0.43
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
    t=f"/root/g61/seq/outs2/legs/legs_{p['f']:03d}.png"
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

bm=bpy.data.materials.new('bomb'); bm.use_nodes=True; bs=bm.node_tree.nodes['Principled BSDF']; bs.inputs['Base Color'].default_value=(0.02,0.02,0.025,1); bs.inputs['Metallic'].default_value=0.8; bs.inputs['Roughness'].default_value=0.3; 
gr=L.flat('ground',(0.30,0.16,0.06),0.9); g=L.box('ground',(0,2,-0.05),(12,12,0.1),gr)
sw=L.plane('S0_sweat',(0,0,0),0.06,0.06,L.card_mat('sweat','/root/g61/seq/out/sweat.png',emit=L.HEAD_EMIT,base=L.HEAD_BASE,tint=False),coll=C); sw.parent=ch['hp']; sw.location=(0.75*L.HS*0.40,-0.02,0.2535*L.HS+0.75*L.HS*0.18)
BALL0=Vector((0.76*HWm,-0.02,0.08))
FK=set(ch['F'])
wdm=L.flat('wood2',(0.40,0.22,0.08),0.7); ir=L.flat('iron',(0.08,0.08,0.09),0.4)
hn=L.cyl('handle',(0,0,0),0.014,0.62,wdm); hd=L.cyl('pickhead',(0,0,0),0.02,0.36,ir,r2=0.006)
rk=L.flat('rock',(0.42,0.25,0.12),0.9); WALLX=0.56; L.box('wall',(WALLX+0.4,0.2,1.2),(0.8,1.6,2.6),rk)
debris=[]
for j in range(6):
    bpy.ops.mesh.primitive_ico_sphere_add(radius=0.018+0.006*(j%3),subdivisions=1); o=bpy.context.object; o.data.materials.append(rk); debris.append(o)
def fk(k): return k if k in FK else (k.split('@')[0] if k.split('@')[0] in FK else 'neutral')
LU,LF=0.21,0.22
for p in P:
    f=p['f']
    L.kloc(root,f,(p['root'][0],p['root'][1],0))
    L.kloc(wh,f,(p['hip'][0]*HWm,0,(p['hip'][1]-1.45)*HWm)); L.krot(ln,f,(0,math.radians(p['lean']),0))
    for i,o in enumerate(legs): hide(o,f,i!=f)
    hide(top,f,p['top']!='F'); hide(qR,f,p['top']!='qR')
    face=fk(p['face'])
    for k,o in ch['F'].items(): hide(o,f,k!=face)
    _u=min(1,max(0,(f-15)/57)); cy=-3.3+0.45*_u   # grammar PG4: slow push-in starting ~0.5 s before the verb
    L.kloc(cam,f,(0.15,cy,1.0)); L.kloc(tg,f,(0.15,0,0.62))
for o in (root,wh,ln,cam,tg): L._const(o) if o in (wh,ln) else None
# arms + ball need evaluated shoulder positions
for p in P:
    f=p['f']; sc.frame_set(f); bpy.context.view_layer.update(); M=root.matrix_world
    for sx,key in ((-1,'hL'),(1,'hR')):
        ob,sp,mt=arms[sx]; S=ch['A'][sx]['piv'].matrix_world.translation.copy()
        H=M@Vector((p[key][0]*HWm,-0.03,p[key][1]*HWm))
        d=H-S; dl=d.length; Lt=LU+LF
        if dl>=Lt*0.995: H=S+d.normalized()*Lt*0.995; d=H-S; dl=d.length
        a=(LU*LU-LF*LF+dl*dl)/(2*dl); h=math.sqrt(max(0,LU*LU-a*a))
        xax=M.to_3x3()@Vector((1,0,0)); zax=Vector((0,0,1)); u=d.normalized()
        n=(xax*sx); n=n-u*n.dot(u)
        if n.length<1e-4: n=zax
        n.normalize(); E=S+u*a+n*h
        M_=(S+H)/2; Cp=M_+(2*E-(S+H)/2-M_)*0.45   # Rick noodle arm: a soft bow, never a hairpin elbow
        for i,v in enumerate((S,Cp,H)):
            sp.points[i].co=(v.x,v.y,v.z,1.0); sp.points[i].keyframe_insert('co',frame=f)
        mt.location=H; mt.keyframe_insert('location',frame=f)
    Gw=M@Vector((p['G'][0]*HWm,p.get('gy',-0.05),p['G'][1]*HWm)); ar=math.radians(p['ang']); d_=M.to_3x3()@Vector((math.sin(ar),0,math.cos(ar)))
    hd.location=Gw+d_*(-0.08+0.36); hd.rotation_euler=(0,ar+math.radians(90),0); hd.keyframe_insert('location',frame=f); hd.keyframe_insert('rotation_euler',frame=f)
    hn.location=Gw+d_*0.10; hn.rotation_euler=(0,ar,0); hn.keyframe_insert('location',frame=f); hn.keyframe_insert('rotation_euler',frame=f)
    for j,db in enumerate(debris):
        if p['hit']: k_=p['f']-38; ph=j*0.9; db.location=(WALLX-0.03-k_*0.012*(1+j%3), -0.05+0.01*j, 0.78+0.05*math.sin(ph)+k_*0.02*(j%2)-0.004*k_*k_); db.hide_render=False
        else: db.location=(WALLX,0,0.8); db.hide_render=True
        db.keyframe_insert('location',frame=f); db.keyframe_insert('hide_render',frame=f)

for ob in [arms[s][0].data for s in arms]+[arms[s][2] for s in arms]+[hd,hn]+debris:
    ad=ob.animation_data
    if ad and ad.action:
        for fc in ad.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.10,0.14,0.26,1); w.node_tree.nodes['Background'].inputs['Strength'].default_value=1.0
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(55),0,math.radians(-30))); s_=bpy.context.object.data; s_.energy=3.0; s_.color=(1.0,0.8,0.6); s_.use_shadow=False
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=6; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=540; r.resolution_y=960; sc.view_settings.view_transform='Standard'; r.fps=30
r.filepath=OUT+'/f_'; r.image_settings.file_format='PNG'
FR=__import__('os').environ.get('FR')
if FR:
    for f in map(int,FR.split(',')): sc.frame_set(f); r.filepath=OUT+'/s_%03d.png'%f; bpy.ops.render.render(write_still=True)
else: bpy.ops.render.render(animation=True)
