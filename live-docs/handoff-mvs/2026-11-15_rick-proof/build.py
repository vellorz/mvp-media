# Venice style-proof: custom-built Blender scene (all geometry + materials in code)
import bpy, bmesh, math, random, os
from mathutils import Vector, Euler
R=random.Random(7)
TEX='/root/proof/tex'
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.fps=30; sc.frame_start=0; sc.frame_end=299
def col(name):
    c=bpy.data.collections.new(name); sc.collection.children.link(c); return c
C_SET=col('SET'); C_CHR=col('CHR'); C_NOFS=col('NOFS')
def link(o,c):
    for cc in o.users_collection: cc.objects.unlink(o)
    c.objects.link(o); return o
# ---------- materials ----------
M={}
def mat(name,color,rough=0.7,metal=0.0,noise=0.08,scale=6.0,bump=0.0,emit=0.0,stripes=None,brick=None,spec=0.3):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links
    p=N['Principled BSDF']; p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal
    p.inputs['Specular IOR Level'].default_value=spec
    tc=N.new('ShaderNodeTexCoord'); 
    base=N.new('ShaderNodeRGB'); base.outputs[0].default_value=(*color,1)
    out=base.outputs[0]
    if stripes:
        w=N.new('ShaderNodeTexWave'); w.wave_type='BANDS'; w.bands_direction=stripes[2]; w.inputs['Scale'].default_value=stripes[1]
        L.new(tc.outputs['Object'],w.inputs['Vector'])
        cr=N.new('ShaderNodeValToRGB'); cr.color_ramp.interpolation='CONSTANT'
        cr.color_ramp.elements[0].color=(*color,1); cr.color_ramp.elements[1].position=0.5; cr.color_ramp.elements[1].color=(*stripes[0],1)
        L.new(w.outputs['Fac'],cr.inputs['Fac']); out=cr.outputs['Color']
    if brick:
        b=N.new('ShaderNodeTexBrick'); b.inputs['Scale'].default_value=brick[1]; b.inputs['Mortar Size'].default_value=0.012
        b.inputs['Color1'].default_value=(*color,1); b.inputs['Color2'].default_value=(*[c*0.9 for c in color],1); b.inputs['Mortar'].default_value=(*brick[0],1)
        L.new(tc.outputs['Object'],b.inputs['Vector']); out=b.outputs['Color']
    if noise>0:
        n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=6
        L.new(tc.outputs['Object'],n.inputs['Vector'])
        mr=N.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=1-noise; mr.inputs['To Max'].default_value=1+noise
        L.new(n.outputs['Fac'],mr.inputs['Value'])
        mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs['Factor'].default_value=1
        L.new(out,mx.inputs[6]); L.new(mr.outputs['Result'],mx.inputs[7]) if False else None
        cv=N.new('ShaderNodeCombineColor'); L.new(mr.outputs['Result'],cv.inputs[0]);L.new(mr.outputs['Result'],cv.inputs[1]);L.new(mr.outputs['Result'],cv.inputs[2])
        L.new(cv.outputs[0],mx.inputs[7]); out=mx.outputs[2]
        if bump>0:
            bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; L.new(n.outputs['Fac'],bp.inputs['Height']); L.new(bp.outputs['Normal'],p.inputs['Normal'])
    L.new(out,p.inputs['Base Color'])
    if emit>0:
        p.inputs['Emission Color'].default_value=(*color,1); p.inputs['Emission Strength'].default_value=emit
    M[name]=m; return m
mat('stone',(0.86,0.82,0.74),0.75,noise=0.10,scale=3,brick=((0.70,0.66,0.60),2.2))
mat('stone_plain',(0.88,0.85,0.78),0.7,noise=0.07,scale=4,bump=0.1)
mat('stone_dark',(0.55,0.52,0.48),0.8,noise=0.1)
mat('lead',(0.55,0.60,0.66),0.45,metal=0.3,noise=0.06,scale=8)
mat('window',(0.08,0.10,0.16),0.2,noise=0.0)
mat('wood',(0.40,0.25,0.13),0.8,noise=0.18,scale=9,bump=0.25,stripes=((0.30,0.18,0.09),18,'Z'))
mat('wood_light',(0.62,0.44,0.26),0.75,noise=0.15,scale=7,stripes=((0.52,0.36,0.20),14,'X'))
mat('pile_top',(0.66,0.50,0.30),0.8,noise=0.12,scale=12)
mat('mud',(0.26,0.15,0.08),0.9,noise=0.25,scale=5,bump=0.3)
mat('clay',(0.82,0.52,0.20),0.9,noise=0.18,scale=3,stripes=((0.62,0.42,0.20),5,'Z'))
mat('waterband',(0.05,0.50,0.70),0.3,noise=0.25,scale=1.5,emit=0.15)
mat('pebble',(0.55,0.52,0.48),0.6,noise=0.1)
mat('pole_red',(0.75,0.08,0.06),0.5,noise=0.03,stripes=((0.95,0.93,0.88),3.2,'Z'))
mat('gondola',(0.03,0.03,0.04),0.25,noise=0.02,spec=0.6)
mat('gold',(0.95,0.70,0.25),0.25,metal=1.0,noise=0.03)
mat('roof',(0.72,0.36,0.22),0.8,noise=0.15,scale=10,stripes=((0.62,0.28,0.18),30,'Y'))
mat('plaster_ochre',(0.90,0.55,0.25),0.85,noise=0.12,scale=4)
mat('plaster_rose',(0.86,0.42,0.34),0.85,noise=0.12,scale=4)
mat('plaster_cream',(0.90,0.80,0.62),0.85,noise=0.12,scale=4)
def facade(name,wall):
    m=bpy.data.materials.new(name); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; p=N['Principled BSDF']; p.inputs['Roughness'].default_value=0.8
    tc=N.new('ShaderNodeTexCoord'); b=N.new('ShaderNodeTexBrick'); b.inputs['Scale'].default_value=0.55; b.inputs['Mortar Size'].default_value=0.55; b.inputs['Brick Width'].default_value=1.0; b.inputs['Row Height'].default_value=1.6; b.offset=0.0
    b.inputs['Color1'].default_value=(0.10,0.11,0.16,1); b.inputs['Color2'].default_value=(0.14,0.13,0.16,1); b.inputs['Mortar'].default_value=(*wall,1)
    mp=N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(1.5708,0,0); L.new(tc.outputs['Object'],mp.inputs['Vector']); L.new(mp.outputs['Vector'],b.inputs['Vector'])
    L.new(b.outputs['Color'],p.inputs['Base Color']); M[name]=m
facade('fac_cream',(0.92,0.78,0.56)); facade('fac_rose',(0.88,0.50,0.40)); facade('fac_ochre',(0.90,0.62,0.32))
mat('skin',(0.96,0.94,0.91),0.55,noise=0.0,spec=0.2)
mat('belt',(0.20,0.12,0.07),0.6,noise=0.05); mat('scarf',(0.80,0.12,0.12),0.7,noise=0.05)
mat('ink',(0.03,0.025,0.02),0.6,noise=0)
mat('tunic',(0.66,0.33,0.15),0.85,noise=0.10,scale=5)
mat('cap_red',(0.72,0.12,0.10),0.8,noise=0.06)
mat('shirt',(0.92,0.92,0.90),0.8,noise=0.03,stripes=((0.10,0.13,0.32),9,'Z'))
mat('straw',(0.88,0.74,0.42),0.8,noise=0.15,scale=30,bump=0.2)
mat('ribbon',(0.70,0.08,0.10),0.6,noise=0)
mat('pants',(0.12,0.12,0.16),0.8,noise=0.05)
mat('cloud',(1.0,0.97,0.93),0.9,noise=0.05,emit=0.25,spec=0.0)
mat('rope',(0.70,0.58,0.36),0.9,noise=0.2,scale=40)
mat('leaf',(0.25,0.45,0.18),0.7,noise=0.2,scale=6)
mat('wall_room',(0.55,0.62,0.52),0.85,noise=0.05,stripes=((0.50,0.57,0.47),12,'X'))
mat('wainscot',(0.30,0.20,0.14),0.6,noise=0.1,stripes=((0.26,0.17,0.12),6,'X'))
mat('floor',(0.48,0.32,0.20),0.5,noise=0.15,scale=4,stripes=((0.42,0.27,0.17),8,'X'))
mat('frame',(0.12,0.09,0.07),0.4,noise=0.02)
mat('lampshade',(1.0,0.85,0.6),0.8,noise=0,emit=3.0)
mat('brass',(0.85,0.65,0.3),0.3,metal=1)
mat('book1',(0.55,0.15,0.12),0.7); mat('book2',(0.15,0.28,0.45),0.7); mat('book3',(0.80,0.68,0.40),0.7)
mat('pot',(0.70,0.38,0.24),0.8,noise=0.08)
mat('fish',(0.85,0.55,0.25),0.5)
mat('boot',(0.22,0.14,0.08),0.7)
# water material (animated waves)
def water_mat():
    m=bpy.data.materials.new('water'); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links
    p=N['Principled BSDF']; p.inputs['Roughness'].default_value=0.06; p.inputs['Base Color'].default_value=(0.04,0.30,0.40,1)
    p.inputs['Specular IOR Level'].default_value=0.6
    tc=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.noise_dimensions='4D'; n.inputs['Scale'].default_value=1.6; n.inputs['Detail'].default_value=4
    L.new(tc.outputs['Object'],n.inputs['Vector']); 
    fc=n.inputs['W']; fc.default_value=0
    d=fc.driver_add('default_value') if False else None
    bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=0.35; L.new(n.outputs['Fac'],bp.inputs['Height']); L.new(bp.outputs['Normal'],p.inputs['Normal'])
    # lighter band toward horizon via layer weight
    lw=N.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value=0.35
    mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(0.03,0.26,0.36,1); mx.inputs[7].default_value=(0.30,0.55,0.62,1)
    L.new(lw.outputs['Facing'],mx.inputs['Factor']); L.new(mx.outputs[2],p.inputs['Base Color'])
    n.inputs['W'].keyframe_insert('default_value',frame=0); n.inputs['W'].default_value=2.0; n.inputs['W'].keyframe_insert('default_value',frame=300)
    M['water']=m
water_mat()
for m in bpy.data.materials:
    if m.node_tree and m.node_tree.animation_data and m.node_tree.animation_data.action:
        for fcv in m.node_tree.animation_data.action.fcurves:
            for k in fcv.keyframe_points: k.interpolation='LINEAR'
# ---------- geometry helpers ----------
def setmat(o,m):
    o.data.materials.clear(); o.data.materials.append(M[m] if isinstance(m,str) else m); return o
def bevel(o,w=0.03,seg=2):
    b=o.modifiers.new('bv','BEVEL'); b.width=w; b.segments=seg; b.limit_method='ANGLE'; return o
def box(name,loc,size,m,c=C_SET,bv=0.02,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(location=loc,rotation=rot); o=bpy.context.object; o.name=name; o.scale=(size[0]/2,size[1]/2,size[2]/2)
    bpy.ops.object.transform_apply(scale=True)
    if bv: bevel(o,bv)
    setmat(o,m); return link(o,c)
def cyl(name,loc,r,h,m,c=C_SET,v=24,r2=None,rot=(0,0,0),bv=0.0):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=h,location=loc,rotation=rot)
    else: bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r2,depth=h,location=loc,rotation=rot)
    o=bpy.context.object; o.name=name
    if bv: bevel(o,bv)
    for f in o.data.polygons: f.use_smooth=True
    o.data.shade_auto_smooth if False else None
    setmat(o,m); return link(o,c)
def sph(name,loc,r,m,c=C_SET,scale=(1,1,1),seg=32):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,radius=r,location=loc); o=bpy.context.object; o.name=name; o.scale=scale
    for f in o.data.polygons: f.use_smooth=True
    setmat(o,m); return link(o,c)
def smooth(o):
    for f in o.data.polygons: f.use_smooth=True
    return o
# ---------- WORLD ----------
w=bpy.data.worlds.new('sky'); sc.world=w; w.use_nodes=True; N=w.node_tree.nodes; L=w.node_tree.links
bg=N['Background']; tc=N.new('ShaderNodeTexCoord'); sep=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'],sep.inputs[0])
cr=N.new('ShaderNodeValToRGB'); e=cr.color_ramp.elements
e[0].position=0.0; e[0].color=(1.0,0.80,0.62,1); e[1].position=0.45; e[1].color=(0.10,0.30,0.78,1); m_=cr.color_ramp.elements.new(0.13); m_.color=(0.50,0.68,0.95,1)
L.new(sep.outputs['Z'],cr.inputs['Fac']); L.new(cr.outputs['Color'],bg.inputs['Color']); bg.inputs['Strength'].default_value=0.55
# sun
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(52),0,math.radians(-35))); sun=bpy.context.object
sun.data.energy=5.5; sun.data.color=(1.0,0.84,0.66); sun.data.angle=math.radians(4)
# ================= SET A/B: modern Salute on the Grand Canal (origin 0,0) =================
CY=22.0
def octa_prism(name,loc,r,h,m,v=8,rot=math.pi/8,bv=0.04):
    o=cyl(name,loc,r,h,m,v=v,rot=(0,0,rot),bv=bv); 
    for f in o.data.polygons: f.use_smooth=False
    return o
# platform steps
for i,(r,h,z) in enumerate([(10.2,0.4,1.0),(9.6,0.4,1.4),(9.0,0.4,1.8)]): octa_prism(f'step{i}',(0,CY,z),r,h,'stone_plain')
box('podium',(0,CY,0.5),(21,21,1.4),'stone',bv=0.05)
# main octagon body
body=octa_prism('octa',(0,CY,6.0),7.4,8.4,'stone',bv=0.06)
# cornice rings
octa_prism('cornice1',(0,CY,10.35),7.9,0.5,'stone_plain'); octa_prism('cornice0',(0,CY,2.2),7.8,0.4,'stone_plain')
# pilasters + windows on each face
for k in range(8):
    a=k*math.pi/4; nx,ny=math.sin(a),-math.cos(a)
    cx,cy=nx*6.84,CY+ny*6.84
    ca=a+math.pi/8; px,py=math.sin(ca)*7.35,CY-math.cos(ca)*7.35
    o=box(f'pil{k}',(px,py,6.0),(0.7,0.5,8.2),'stone_plain',rot=(0,0,ca))
    if k==0: continue
    box(f'win{k}',(cx*1.0,cy,6.6),(1.6,0.3,3.2),'window',rot=(0,0,a),bv=0.0)
    cyl(f'winarc{k}',(cx,cy,8.2),0.8,0.3,'window',rot=(math.pi/2,0,a),v=24)
    box(f'sill{k}',(cx*1.02,CY+(cy-CY)*1.02,4.9),(2.2,0.4,0.25),'stone_plain',rot=(0,0,a))
# facade (front, k=0, faces -Y): triumphal arch
fy=CY-7.3
for i,x in enumerate([-3.4,-2.3,2.3,3.4]):
    cyl(f'col{i}',(x,fy-0.6,5.2),0.38,6.4,'stone_plain',v=20)
    box(f'colbase{i}',(x,fy-0.6,1.95),(0.95,0.95,0.5),'stone_plain')
    box(f'colcap{i}',(x,fy-0.6,8.55),(0.95,0.95,0.4),'stone_plain')
box('entab',(0,fy-0.6,9.1),(8.4,1.4,0.8),'stone_plain')
bpy.ops.mesh.primitive_cone_add(vertices=3,radius1=1,depth=1,location=(0,fy-0.6,10.4),rotation=(math.pi/2,0,0)); ped=bpy.context.object
ped.scale=(4.6,1.5,0.7); ped.rotation_euler=(math.pi/2,math.pi/6*0,0); ped.location=(0,fy-0.6,10.0)
bpy.ops.mesh.primitive_cylinder_add(vertices=3,radius=1,depth=1.4,location=(0,fy-0.6,10.25),rotation=(math.pi/2,0,math.pi/2)); bpy.data.objects.remove(ped); ped=bpy.context.object
ped.scale=(0.9,4.8,1.0); ped.rotation_euler=(math.pi/2,0,0); ped.rotation_euler=(0,math.pi/2,0)
bpy.ops.object.transform_apply(scale=True,rotation=False); setmat(ped,'stone_plain'); link(ped,C_SET); ped.rotation_euler=(math.radians(90),math.radians(-90),0)
box('door',(0,fy-0.25,4.0),(2.4,0.4,4.6),'wood',bv=0.01)
box('archrecess',(0,fy-0.15,5.0),(3.4,0.3,6.8),'stone_dark',bv=0.0)
# statues helper (small saint figures)
def statue(name,loc,s=1.0,m='stone_plain'):
    cyl(name+'b',(loc[0],loc[1],loc[2]+0.5*s),0.22*s,1.0*s,m,r2=0.16*s,v=12)
    sph(name+'h',(loc[0],loc[1],loc[2]+1.15*s),0.17*s,m,seg=12)
for i,x in enumerate([-3.4,-2.3,2.3,3.4]): statue(f'fst{i}',(x,fy-0.6,9.5),1.1)
statue('fsttop',(0,fy-0.6,11.0),1.3)
# volutes (scrolls) around drum
for k in range(8):
    a=k*math.pi/4+math.pi/8; r=6.4
    bpy.ops.mesh.primitive_torus_add(major_radius=0.9,minor_radius=0.34,location=(math.sin(a)*r,CY-math.cos(a)*r,11.6),rotation=(math.pi/2,0,a+math.pi/2))
    t=smooth(bpy.context.object); t.name=f'vol{k}'; setmat(t,'stone_plain'); link(t,C_SET)
    statue(f'vst{k}',(math.sin(a)*(r+0.2),CY-math.cos(a)*(r+0.2),12.6),0.9)
# drum + dome
cyl('drumbase',(0,CY,11.0),5.6,0.8,'stone_plain',v=32)
drum=cyl('drum',(0,CY,13.0),5.0,3.4,'stone',v=32)
for k in range(16):
    a=k*math.pi/8; box(f'dwin{k}',(math.sin(a)*4.98,CY-math.cos(a)*4.98,13.0),(0.8,0.2,1.7),'window',rot=(0,0,a),bv=0)
    box(f'dpil{k}',(math.sin(a+math.pi/16)*5.05,CY-math.cos(a+math.pi/16)*5.05,13.0),(0.4,0.3,3.4),'stone_plain',rot=(0,0,a+math.pi/16))
cyl('drumcorn',(0,CY,14.85),5.35,0.35,'stone_plain',v=32)
dome=sph('dome',(0,CY,15.0),5.1,'lead',scale=(1,1,1.18),seg=48)
bm=bmesh.new(); bm.from_mesh(dome.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z< -0.01],context='VERTS'); bm.to_mesh(dome.data); bm.free()
# dome ribs
for k in range(16):
    a=k*math.pi/8
    for j in range(14):
        t0=j/14*math.pi/2; t1=(j+1)/14*math.pi/2; tm=(t0+t1)/2
        rr=5.16*math.cos(tm); zz=15.0+5.16*1.18*math.sin(tm)
        L_=5.16*(t1-t0)*1.1
        box(f'rib{k}_{j}',(math.sin(a)*rr,CY-math.cos(a)*rr,zz),(0.22,0.2,L_),'stone_plain',rot=(0,0,0),bv=0)
        ob=bpy.context.object if False else bpy.data.objects[f'rib{k}_{j}']
        ob.rotation_euler=Euler((0,0,a)); ob.rotation_mode='ZXY'; ob.rotation_euler=(-(math.pi/2-tm)*0.9,0,a) 
# lantern
cyl('lant',(0,CY,21.6),1.3,2.0,'stone_plain',v=16); sph('lantdome',(0,CY,22.6),1.3,'lead',scale=(1,1,1.1),seg=24)
cyl('lantspire',(0,CY,24.2),0.25,1.8,'stone_plain',r2=0.08,v=12); statue('lantst',(0,CY,24.8),1.1)
# secondary dome + campaniles behind
cyl('drum2',(0,CY+10,11.5),3.2,3.5,'stone',v=24); s2=sph('dome2',(0,CY+10,13.2),3.2,'lead',scale=(1,1,1.15),seg=32)
for sx in(-1,1):
    box(f'camp{sx}',(sx*4.2,CY+11,10),(1.8,1.8,12),'stone',bv=0.04); cyl(f'campd{sx}',(sx*4.2,CY+11,16.6),0.9,1.2,'stone_plain',v=12)
    sph(f'camps{sx}',(sx*4.2,CY+11,17.3),0.9,'lead',seg=16); cyl(f'campsp{sx}',(sx*4.2,CY+11,18.5),0.15,1.4,'stone_plain',r2=0.03,v=8)
box('backbody',(0,CY+10,5),(12,10,10),'stone',bv=0.05)
# quay (fondamenta) + canal
box('quay',(0,13.2,0.3),(60,2.6,1.0),'stone_plain',bv=0.04)
for x in range(-28,29,2): box(f'qedge{x}',(x,11.95,0.82),(1.96,0.3,0.14),'stone_dark',bv=0.01)
bpy.ops.mesh.primitive_plane_add(size=1,location=(0,-30,0)); wtr=bpy.context.object; wtr.scale=(160,84,1); wtr.location=(0,-30,0.0); setmat(wtr,'water'); link(wtr,C_NOFS)
bpy.ops.object.transform_apply(scale=True)
# neighbouring palazzi along the quay (left/right of church)
def palazzo(name,x,y,wd,dp,h,m,roofm='roof'):
    box(name,(x,y,h/2),(wd,dp,h),m,bv=0.05)
    box(name+'r',(x,y,h+0.25),(wd+0.4,dp+0.4,0.5),roofm,bv=0.05)
    nfl=int(h//3); ncol=max(2,int(wd//1.8))
    for fl in range(nfl):
        for c_ in range(ncol):
            xx=x-wd/2+(c_+0.5)*wd/ncol; zz=1.8+fl*3
            box(f'{name}w{fl}_{c_}',(xx,y-dp/2-0.05,zz),(0.7,0.2,1.5),'window',bv=0)
            box(f'{name}s{fl}_{c_}',(xx,y-dp/2-0.12,zz-0.85),(0.95,0.25,0.15),'stone_plain',bv=0)
    cyl(name+'chim',(x+wd*0.3,y,h+1.2),0.3,1.6,'plaster_rose',r2=0.45,v=8)
for i,(x,wd,h,m) in enumerate([(-17,7,11,'plaster_ochre'),(-24.5,7,9,'plaster_rose'),(-31,6,12,'plaster_cream'),(17,7,10,'plaster_rose'),(24,6.5,12,'plaster_ochre'),(30.5,6,9,'plaster_cream')]):
    palazzo(f'pal{i}',x,17.5,wd,8,h,m)
# mooring poles (striped, from the poster) + gondola + boat
for i,(x,y) in enumerate([(-7.5,6.5),(-6.6,6.9),(7.0,5.8),(8.2,6.2),(-12,3),(12.5,2.5)]):
    cyl(f'pole{i}',(x,y,1.6),0.16,4.2,'pole_red',v=12); sph(f'polecap{i}',(x,y,3.75),0.2,'gold',seg=12)
def gondola(name,loc,rotz):
    bpy.ops.mesh.primitive_cube_add(location=(0,0,0)); g=bpy.context.object; g.name=name
    g.scale=(0.75,5.5,0.35); bpy.ops.object.transform_apply(scale=True)
    me=g.data
    for v in me.vertices:
        t=v.co.y/5.5; v.co.z+= (t*t)*1.0 + (0.15 if v.co.z>0 else 0); v.co.x*= (1-0.85*t*t)
    sd=g.modifiers.new('sd','SUBSURF'); sd.levels=2; sd.render_levels=2
    smooth(g); setmat(g,'gondola'); link(g,C_SET)
    g.location=loc; g.rotation_euler=(0,0,rotz)
    box(name+'ferro',(0,-5.6,1.25),(0.08,0.6,0.9),'stone_plain',bv=0.02); f=bpy.data.objects[name+'ferro']; f.parent=g
    box(name+'seat',(0,0.4,0.45),(1.0,1.3,0.3),'cap_red',bv=0.05); bpy.data.objects[name+'seat'].parent=g
    return g
G=gondola('gondola',(1.4,4.5,0.05),math.radians(80))
# clouds (cumulus behind dome, like the poster)
def cloud(name,loc,s):
    mb=bpy.data.metaballs.new(name); ob=bpy.data.objects.new(name,mb); C_NOFS.objects.link(ob)
    mb.resolution=0.35; mb.render_resolution=0.25
    for i in range(14):
        el=mb.elements.new(); el.co=(R.uniform(-3,3)*s,R.uniform(-0.6,0.6)*s,R.uniform(0,1.6)*s*(1-abs(i-7)/10)); el.radius=R.uniform(1.0,1.9)*s
    ob.location=loc; mb.materials.append(M['cloud']); return ob
cloud('cl1',(-14,80,26),3.2); cloud('cl2',(16,90,30),3.8); cloud('cl3',(-2,110,40),4.5); cloud('cl4',(30,100,22),3.0)
# distant skyline (painted-flat style: simple far cards, blurred by DOF)
for i in range(18):
    x=-60+i*7+R.uniform(-1,1); h=R.uniform(5,11); box(f'far{i}',(x,70,h/2),(6,3,h),R.choice(['fac_cream','fac_rose','fac_ochre']),bv=0)
box('farcamp',(-22,72,14),(2,2,28),'plaster_rose',bv=0); cyl('farcampsp',(-22,72,30),1.4,4,'lead',r2=0.1,v=4)
# gulls
def gull(name,loc,s=0.6):
    sph(name,loc,0.25*s,'skin',scale=(1,2,0.7),seg=12)
    for sx in(-1,1):
        box(name+f'w{sx}',(loc[0]+sx*0.45*s,loc[1],loc[2]+0.1*s),(0.8*s,0.3*s,0.04),'skin',rot=(0,sx*0.35,0),bv=0)
for i in range(6): gull(f'gull{i}',(R.uniform(-15,15),R.uniform(25,50),R.uniform(14,26)),1.2)
# ================= CROSS-SECTION under the church (face at y=12.6) =================
SY=12.55
box('sec_water',(0,SY+15,-1.25),(60,30,2.5),'waterband',bv=0)
box('sec_mud',(0,SY+15,-4.3),(60,30,3.6),'mud',bv=0)
box('sec_clay',(0,SY+15,-10.1),(60,30,8.0),'clay',bv=0)
box('sec_plank',(0,SY+15,-0.12),(24,30,0.35),'wood_light',bv=0.01)
for row,(yy,sp,off) in enumerate([(SY,0.75,0.0),(SY+0.6,0.75,0.37)]):
    for i in range(40):
        x=-14.6+off+i*sp
        if abs(x)>12.2: continue
        rr=0.21+R.uniform(-0.03,0.03); m_=R.choice(['wood','wood','wood_light'])
        cyl(f'spile{row}_{i}',(x,yy,-5.6),rr,10.8,m_,v=16)
        cyl(f'spilet{row}_{i}',(x,yy,-11.4),rr,0.8,m_,r2=0.02,v=16)
for i in range(40):
    sph(f'peb{i}',(R.uniform(-25,25),SY-0.05,R.uniform(-6,-2.8)),R.uniform(0.08,0.22),'pebble',scale=(1.3,0.5,0.9),seg=10)
# fish + old boot gags
sph('fish',(-5,SY-0.3,-1.3),0.35,'fish',scale=(1.8,0.6,1),seg=16); cyl('fishtail',(-5.75,SY-0.3,-1.3),0.3,0.1,'fish',v=3,rot=(math.pi/2,0,math.pi/2))
box('boot',(6.5,SY-0.1,-4.6),(0.7,0.4,0.35),'boot',bv=0.08); box('boot2',(6.25,SY-0.1,-4.2),(0.32,0.4,0.6),'boot',bv=0.08)
# ================= SET C: 1630s pile-field work site (offset x=+120) =================
OX=120
bpy.ops.mesh.primitive_plane_add(size=1,location=(OX,0,0)); w2=bpy.context.object; w2.scale=(160,200,1); setmat(w2,'water'); link(w2,C_NOFS)
piles=[]
for ix in range(-14,15):
    for iy in range(0,22):
        if R.random()<0.08: continue
        x=OX+ix*0.62+R.uniform(-0.05,0.05); y=4+iy*0.62
        h=R.uniform(0.25,1.4) if iy>2 else R.uniform(0.3,0.8)
        o=cyl(f'cp{ix}_{iy}',(x,y,h/2-0.2),0.2,h+0.4,'wood',v=12)
        cyl(f'cpt{ix}_{iy}',(x,y,h-0.0),0.2,0.03,'pile_top',v=12)
        piles.append(o)
# hero pile + plank walkway the worker stands on
HP=(OX+0.0,2.0)
hero=cyl('heropile',(HP[0],HP[1],0.6),0.24,1.6,'wood',v=20); herotop=cyl('heropiletop',(HP[0],HP[1],1.405),0.24,0.03,'pile_top',v=20); herotop.parent=hero; herotop.location=(0,0,0.805)
for i in range(5): box(f'walk{i}',(OX-1.6+i*0.0,1.0+i*0.0,0.95),(0.6,4.5,0.12),'wood_light',bv=0.01) if i==0 else None
box('walk',(OX-1.5,2.4,0.95),(1.2,6,0.14),'wood_light',bv=0.02)
for j in range(4): cyl(f'walkleg{j}',(OX-1.5+(-0.5 if j%2 else 0.5),0.0+j*1.6,0.4),0.1,1.1,'wood',v=8)
# timber stack, barrels, crates, rope coils
for i in range(9): cyl(f'log{i}',(OX+4+(i%4)*0.55+(0.27 if i>=4 else 0),3.0,1.15+(i//4)*0.48),0.25,4.0,'wood',v=14,rot=(math.pi/2,0,0))
box('raft',(OX+4.8,3.0,0.7),(3.2,4.6,0.3),'wood_light',bv=0.02)
for i in range(3): cyl(f'barrel{i}',(OX-3.2+i*0.0,4.5+i*0.75,1.35),0.32,0.8,'wood',v=16,bv=0.03)
box('crate',(OX-3.0,7.0,1.3),(0.8,0.8,0.7),'wood_light',bv=0.03)
bpy.ops.mesh.primitive_torus_add(major_radius=0.35,minor_radius=0.09,location=(OX-1.3,4.6,1.08)); smooth(bpy.context.object); setmat(bpy.context.object,'rope'); link(bpy.context.object,C_SET)
# pile-driver tripod (battipalo) in mid-ground with weight
TD=(OX+3.5,11.0)
for k in range(3):
    a=k*2*math.pi/3; bx,by=TD[0]+math.cos(a)*1.6,TD[1]+math.sin(a)*1.6
    cyl(f'tri{k}',((bx+TD[0])/2,(by+TD[1])/2,2.6),0.1,5.6,'wood',v=8)
    o=bpy.data.objects[f'tri{k}']; d=Vector((TD[0]-bx,TD[1]-by,5.0)); o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y')
weight=box('weight',(TD[0],TD[1],3.0),(0.7,0.7,0.8),'stone_dark',bv=0.05)
cyl('ropev',(TD[0],TD[1],4.3),0.03,2.6,'rope',v=6)
box('platform2',(TD[0],TD[1],0.9),(4,4,0.2),'wood_light',bv=0.02)
# work boat with logs
bpy.ops.mesh.primitive_cube_add(location=(OX-6,9,0.3)); bt=bpy.context.object; bt.scale=(1.2,3.4,0.45); bpy.ops.object.transform_apply(scale=True)
for v in bt.data.vertices:
    t=v.co.y/3.4; v.co.x*=(1-0.6*t*t); v.co.z+=0.35*t*t
sd=bt.modifiers.new('sd','SUBSURF'); sd.levels=2; smooth(bt); setmat(bt,'wood'); link(bt,C_SET)
for i in range(4): cyl(f'blog{i}',(OX-6+(i-1.5)*0.4,9,0.95),0.18,4,'wood_light',v=12,rot=(math.pi/2,0,0))
# distant 1630s skyline (no Salute yet)
for i in range(16):
    x=OX-50+i*7; h=R.uniform(4,9); box(f'far2_{i}',(x,60,h/2),(6,3,h),R.choice(['fac_cream','fac_rose','fac_ochre']),bv=0)
box('farcamp2',(OX+14,62,13),(2,2,26),'plaster_rose',bv=0); cyl('farcampsp2',(OX+14,62,28),1.4,4,'lead',r2=0.1,v=4)
cloud('cl5',(OX-12,90,22),3.5); cloud('cl6',(OX+18,95,28),4.0)
for i in range(4): gull(f'gullc{i}',(OX+R.uniform(-8,8),R.uniform(20,35),R.uniform(8,14)),1.0)
# ================= SET D: room with the poster (offset x=-120) =================
RX=-120
box('wallback',(RX,6,4),(14,0.3,8),'wall_room',bv=0)
box('wainscot',(RX,5.8,0.7),(14,0.2,1.4),'wainscot',bv=0.01)
box('floor',(RX,2,-0.05),(14,10,0.1),'floor',bv=0)
box('wallleft',(RX-6,2,4),(0.3,10,8),'wall_room',bv=0); box('wallright',(RX+6,2,4),(0.3,10,8),'wall_room',bv=0)
box('ceiling',(RX,2,7.5),(14,10,0.2),'wall_room',bv=0)
# poster frame (poster 2:3); poster image as texture
PW,PH=1.8,2.7; PZ=3.55
box('pframe',(RX,5.78,PZ),(PW+0.14,0.06,PH+0.14),'frame',bv=0.01)
bpy.ops.mesh.primitive_plane_add(size=1,location=(RX,5.74,PZ),rotation=(math.pi/2,0,0)); pp=bpy.context.object; pp.name='poster'; pp.scale=(PW,PH,1)
pm=bpy.data.materials.new('poster'); pm.use_nodes=True; N=pm.node_tree.nodes; Ln=pm.node_tree.links
it=N.new('ShaderNodeTexImage'); it.image=bpy.data.images.load('/root/proof/poster_2k.png'); it.interpolation='Cubic'
p=N['Principled BSDF']; p.inputs['Roughness'].default_value=0.85; p.inputs['Specular IOR Level'].default_value=0.1
Ln.new(it.outputs['Color'],p.inputs['Base Color']); Ln.new(it.outputs['Color'],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=0.12
pp.data.materials.append(pm); link(pp,C_NOFS)
# glass sheen plane
# sideboard
box('sideboard',(RX,5.2,0.75),(3.6,1.0,1.5),'wainscot',bv=0.04)
for i in range(3): box(f'drawer{i}',(RX-1.15+i*1.15,4.68,0.95),(1.0,0.06,0.5),'wood_light',bv=0.02); sph(f'knob{i}',(RX-1.15+i*1.15,4.62,0.95),0.05,'brass',seg=10)
box('sbtop',(RX,5.2,1.53),(3.8,1.1,0.06),'wood',bv=0.01)
# lamp
cyl('lampbase',(RX+1.3,5.2,1.75),0.18,0.4,'brass',v=20); cyl('lampstem',(RX+1.3,5.2,2.1),0.03,0.6,'brass',v=8); cyl('lampshade',(RX+1.3,5.2,2.55),0.35,0.45,'lampshade',r2=0.2,v=24)
bpy.ops.object.light_add(type='POINT',location=(RX+1.3,5.0,2.5)); lp=bpy.context.object; lp.data.energy=60; lp.data.color=(1.0,0.72,0.42); lp.data.shadow_soft_size=0.3
# books + plant + small shop card
for i,(m,h) in enumerate([('book1',0.42),('book2',0.38),('book3',0.45),('book1',0.36)]): box(f'book{i}',(RX-1.4+i*0.13,5.25,1.56+h/2),(0.11,0.6,h),m,bv=0.01)
cyl('pot',(RX-0.6,5.15,1.75),0.2,0.35,'pot',r2=0.15,v=20)
for i in range(9): sph(f'leaf{i}',(RX-0.6+R.uniform(-0.25,0.25),5.15+R.uniform(-0.15,0.15),2.05+R.uniform(0,0.5)),0.16,'leaf',scale=(1,0.5,1.6),seg=10)
# window light from left
bpy.ops.object.light_add(type='AREA',location=(RX-5.5,3,4.5),rotation=(0,math.radians(-70),0)); al=bpy.context.object; al.data.energy=500; al.data.size=3; al.data.color=(0.75,0.85,1.0)
bpy.ops.object.light_add(type='AREA',location=(RX,-2,5),rotation=(math.radians(60),0,0)); fl=bpy.context.object; fl.data.energy=220; fl.data.size=5; fl.data.color=(1.0,0.9,0.8)
for m in bpy.data.materials: m.use_fake_user=True
bpy.ops.wm.save_as_mainfile(filepath='/root/proof/blend/sets.blend')
print('BUILD_OK', len(bpy.data.objects))
