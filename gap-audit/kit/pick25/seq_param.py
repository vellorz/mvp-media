# G61 round 2: Rick #25 pick-up rebuilt from traced keys (research probe, not a video render)
import sys, math, json; sys.path.insert(0,'/root/cc/src')
import bpy, lib as L
from mathutils import Vector
OUT=sys.argv[sys.argv.index('--')+1]
import os
PD=os.environ['PD']; J=json.load(open(PD+'/plan.json')); SP=J['spec']; P=J['plan']; N=len(P); HWm=0.43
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
if SP['shape']=='sphere':
    bpy.ops.mesh.primitive_uv_sphere_add(radius=SP['h']/2*HWm,segments=32,ring_count=16); ball=bpy.context.object; bpy.ops.object.shade_smooth()
elif SP['shape']=='cyl':
    bpy.ops.mesh.primitive_cylinder_add(radius=SP['w']/2*HWm,depth=SP['h']*HWm,vertices=24); ball=bpy.context.object
else:
    bpy.ops.mesh.primitive_cube_add(size=1.0); ball=bpy.context.object; ball.scale=(SP['w']*HWm,SP['w']*HWm*0.8,SP['h']*HWm)
bm=bpy.data.materials.new('bomb'); bm.use_nodes=True; bs=bm.node_tree.nodes['Principled BSDF']; bs.inputs['Base Color'].default_value=((0.02,0.02,0.025,1) if SP['shape']=='sphere' else ((0.6,0.12,0.08,1) if SP['shape']=='cyl' else (0.45,0.28,0.10,1))); bs.inputs['Metallic'].default_value=(0.8 if SP['shape']=='sphere' else 0.0); bs.inputs['Roughness'].default_value=0.3; ball.data.materials.append(bm)
gr=L.flat('ground',(0.30,0.16,0.06),0.9); g=L.box('ground',(0,2,-0.05),(12,12,0.1),gr)
wd=L.flat('wood',(0.45,0.25,0.08),0.7); L.box('bench',(0.25,1.4,0.42),(1.6,0.35,0.07),wd); L.box('bl1',(-0.35,1.4,0.2),(0.12,0.3,0.4),wd); L.box('bl2',(0.85,1.4,0.2),(0.12,0.3,0.4),wd)
L.cyl('barrel',(0.75,1.75,0.45),0.26,0.9,wd); L.cyl('barrel2',(-0.2,1.85,0.62),0.22,0.5,wd,rot=(1.5708,0,1.4)); L.cyl('pole',(-0.55,0.9,1.5),0.012,3.0,wd)
L.box('stool',(-0.95,1.2,0.25),(0.3,0.3,0.05),wd)
SWS=0.75*L.HS*0.24; sw=L.plane('S0_sweat',(0,0,0),SWS,SWS,L.card_mat('sweat','/root/g61/seq/out/sweat.png',emit=L.HEAD_EMIT,base=L.HEAD_BASE,tint=False),coll=C); sw.parent=ch['hp']; sw.location=(0.75*L.HS*0.33,-0.02,0.2535*L.HS+0.75*L.HS*0.06)   # Rick: big drop overlapping the head's right edge at eye level, ~1/4 head width
BALL0=Vector((SP['cx']*HWm,-0.02,SP['h']/2*HWm))
FK=set(ch['F'])
def fk(k): return k if k in FK else (k.split('@')[0] if k.split('@')[0] in FK else 'neutral')
LU,LF=0.21,0.22
for p in P:
    f=p['f']
    L.kloc(root,f,(p['root'][0],p['root'][1],0))
    L.kloc(wh,f,(p['hip'][0]*HWm,0,(p['hip'][1]-1.45)*HWm)); L.krot(ln,f,(0,math.radians(p['lean']),0))
    for i,o in enumerate(legs): hide(o,f,i!=f)
    hide(top,f,p['top']!='F'); hide(qR,f,p['top']!='qR'); hide(sw,f,f>=52)   # Rick shows it while nervous/straining (f0-51), gone once he is calm
    face=fk(p['face'])
    for k,o in ch['F'].items(): hide(o,f,k!=face)
    _u=min(1,max(0,(f-43)/10)); _u=_u*_u*(3-2*_u); cy=-2.96+0.45*_u   # Rick pushes IN as he rises (head 0.35 -> 0.45 W)
    L.kloc(cam,f,(0.08,cy*1.08,1.05)); L.kloc(tg,f,(0.08,0,0.50+0.12*_u))
for o in (root,wh,ln,cam,tg): L._const(o) if o in (wh,ln) else None
# arms + ball need evaluated shoulder positions
sc.frame_set(30); bpy.context.view_layer.update(); BALL_W=tuple(root.matrix_world@BALL0)   # the prop is anchored in WORLD space where he picks it up; it never rides the walking root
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
    if p['ball']=='ground': B=Vector(BALL_W)
    else: B=M@Vector((p['pc'][0]*HWm,p['yo'],p['pc'][1]*HWm))
    ball.location=B; ball.keyframe_insert('location',frame=f)
for ob in [arms[s][0].data for s in arms]+[arms[s][2] for s in arms]+[ball]:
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
