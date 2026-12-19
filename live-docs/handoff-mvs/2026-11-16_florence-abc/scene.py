# Florence dome: one scene, three looks.  VAR=A|B|C blender -b --python scene.py
# A = Rick method: painted textures, flat 2D cut-out characters (camera-facing cards)
# B = in between: painted textures, 3D bodies with flat drawn face cards (2.5D)
# C = our 3D look: procedural textures, 3D heads with face decals (defects fixed)
import bpy, bmesh, math, random, os, json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
VAR=os.environ.get('VAR','A'); PAINT=VAR in 'AB'
TX='/root/flo/tex/'; R=random.Random(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; sc.render.fps=30; sc.frame_start=0; sc.frame_end=314
def col(n):
    c=bpy.data.collections.new(n); sc.collection.children.link(c); return c
C_SET=col('SET'); C_CHR=col('CHR'); C_NOI=col('NOINK')
def put(o,c):
    for cc in list(o.users_collection): cc.objects.unlink(o)
    c.objects.link(o); return o
def act(o): bpy.context.view_layer.objects.active=o; o.select_set(True)
def apply(o):
    bpy.ops.object.select_all(action='DESELECT'); act(o); bpy.ops.object.transform_apply(location=False,rotation=True,scale=True); o.select_set(False)
# ---------------- materials ----------------
MC={}
def nodes(m):
    m.use_nodes=True; return m.node_tree.nodes, m.node_tree.links
def surf(name,img,tile,proc,rough=0.85,emit=0.0):
    """img = painted texture (A,B); proc = (rgb, noise amount, noise scale) for C. tile = metres per texture repeat (w,h)."""
    if name in MC: return MC[name]
    m=bpy.data.materials.new(name); N,L=nodes(m); p=N['Principled BSDF']; p.inputs['Roughness'].default_value=rough
    p.inputs['Specular IOR Level'].default_value=0.25
    tc=N.new('ShaderNodeTexCoord')
    if PAINT and img:
        mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/tile[0],1/tile[0],1/tile[1])
        it=N.new('ShaderNodeTexImage'); it.image=bpy.data.images.load(TX+img+'.png',check_existing=True); it.projection='BOX'; it.projection_blend=0.15
        L.new(tc.outputs['Object'],mp.inputs['Vector']); L.new(mp.outputs['Vector'],it.inputs['Vector']); L.new(it.outputs['Color'],p.inputs['Base Color'])
        if emit: L.new(it.outputs['Color'],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=emit
    else:
        rgb,amt,s=proc
        n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=s; n.inputs['Detail'].default_value=5
        L.new(tc.outputs['Object'],n.inputs['Vector'])
        cr=N.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color=(*[c*(1-amt) for c in rgb],1); cr.color_ramp.elements[1].color=(*[min(1,c*(1+amt)) for c in rgb],1)
        L.new(n.outputs['Fac'],cr.inputs['Fac']); L.new(cr.outputs['Color'],p.inputs['Base Color'])
    MC[name]=m; return m
def flat(name,rgb,rough=0.7,emit=0.0,metal=0.0):
    if name in MC: return MC[name]
    m=bpy.data.materials.new(name); N,L=nodes(m); p=N['Principled BSDF']
    p.inputs['Base Color'].default_value=(*rgb,1); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal
    if emit: p.inputs['Emission Color'].default_value=(*rgb,1); p.inputs['Emission Strength'].default_value=emit
    MC[name]=m; return m
def card_mat(name,img,emit=0.35):
    if name in MC: return MC[name]
    m=bpy.data.materials.new(name); N,L=nodes(m); p=N['Principled BSDF']; p.inputs['Roughness'].default_value=1.0
    p.inputs['Specular IOR Level'].default_value=0.0
    it=N.new('ShaderNodeTexImage'); it.image=bpy.data.images.load(img,check_existing=True); it.interpolation='Cubic'
    L.new(it.outputs['Color'],p.inputs['Base Color']); L.new(it.outputs['Alpha'],p.inputs['Alpha'])
    L.new(it.outputs['Color'],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=emit
    MC[name]=m; return m
def lin(c): return tuple((v/255)**2.2 for v in c)
# ---------------- geometry helpers ----------------
def box(n,c,s,m,coll=None,bv=0.03):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c); o=bpy.context.object; o.name=n; o.scale=s; apply(o)
    o.data.materials.append(m)
    if bv: b=o.modifiers.new('bv','BEVEL'); b.width=bv; b.segments=2; b.limit_method='ANGLE'
    return put(o,coll or C_SET)
def cyl(n,c,r,d,m,v=24,coll=None,r2=None,rot=(0,0,0)):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=d,location=c,rotation=rot)
    else: bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r2,depth=d,location=c,rotation=rot)
    o=bpy.context.object; o.name=n; o.data.materials.append(m)
    for f in o.data.polygons: f.use_smooth=v>12
    return put(o,coll or C_SET)
def sph(n,c,r,m,sc_=(1,1,1),coll=None,seg=20):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,radius=r,location=c); o=bpy.context.object; o.name=n; o.scale=sc_
    o.data.materials.append(m)
    for f in o.data.polygons: f.use_smooth=True
    return put(o,coll or C_SET)
def plane(n,c,w,h,m,coll=None,vert=True,rot_z=0):
    bpy.ops.mesh.primitive_plane_add(size=1,location=c); o=bpy.context.object; o.name=n
    if vert: o.rotation_euler=(math.pi/2,0,rot_z)
    o.scale=(w,h,1) if not vert else (w,h,1); apply(o); o.data.materials.append(m); return put(o,coll or C_SET)
def octa_ring(n,r0,r1,z0,z1,th,m,coll=None,cut_front=False):
    """octagonal shell band: outer radius r0->r1 (circumradius), thickness th, from z0 to z1"""
    bm=bmesh.new(); k=8; ang=[math.radians(22.5+45*i) for i in range(k)]
    idx=[i for i in range(k)]
    if cut_front: idx=[i for i in range(k) if math.sin(ang[i])>-0.2]  # keep back half for the section view
    def ring(r,z): return [bm.verts.new((r*math.cos(a),r*math.sin(a),z)) for a in ang]
    ob,ot,ib,it=ring(r0,z0),ring(r1,z1),ring(r0-th,z0),ring(r1-th,z1)
    for i in range(k):
        j=(i+1)%k
        if cut_front and (i not in idx or j not in idx): continue
        bm.faces.new((ob[i],ob[j],ot[j],ot[i])); bm.faces.new((ib[j],ib[i],it[i],it[j]))
        bm.faces.new((ot[i],ot[j],it[j],it[i])); bm.faces.new((ib[i],ib[j],ob[j],ob[i]))
    if cut_front:
        for i in idx:
            j=(i+1)%k
            if j not in idx: bm.faces.new((ob[i],ib[i],it[i],ot[i]))
            if (i-1)%k not in idx: bm.faces.new((ib[i],ob[i],ot[i],it[i]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.normal_update(); me=bpy.data.meshes.new(n); bm.to_mesh(me); bm.free()
    o=bpy.data.objects.new(n,me); (coll or C_SET).objects.link(o); o.data.materials.append(m); return o
def vis(o,on_ranges):
    """hide_render keyed so the object shows only inside the given frame ranges"""
    o.hide_render=True; o.keyframe_insert('hide_render',frame=0)
    for a,b in on_ranges:
        o.hide_render=False; o.keyframe_insert('hide_render',frame=a)
        o.hide_render=True; o.keyframe_insert('hide_render',frame=b+1)
    for fc in o.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
def kloc(o,f,loc): o.location=loc; o.keyframe_insert('location',frame=f)
def krot(o,f,rot): o.rotation_euler=rot; o.keyframe_insert('rotation_euler',frame=f)
def empty(n,loc=(0,0,0),parent=None):
    e=bpy.data.objects.new(n,None); C_CHR.objects.link(e); e.location=loc
    if parent: e.parent=parent
    return e
# ---------------- materials used by the sets ----------------
M=dict(
 marble=surf('marble','marble',(14,7),((0.80,0.76,0.66),0.06,3)),
 drum=surf('drum','drum',(48,6),((0.82,0.78,0.68),0.06,3)),
 tiles=surf('tiles','tiles',(6,6),((0.45,0.16,0.08),0.15,8)),
 brick=surf('brick','herring',(3,3),((0.50,0.20,0.10),0.12,14)),
 paving=surf('paving','paving',(14,14),((0.52,0.47,0.40),0.10,1.5)),
 floor=surf('floor','floor',(3.5,3.5),((0.70,0.66,0.60),0.08,2),rough=0.4),
 plaster=surf('plaster','plaster',(8,8),((0.72,0.62,0.46),0.08,2)),
 stone=surf('stone','stone',(6,6),((0.45,0.42,0.36),0.10,4)),
 section=surf('section','section',(4,4),((0.42,0.36,0.30),0.12,5)),
 wood=surf('wood','wood',(2,2),((0.30,0.18,0.10),0.12,6)),
 wallpaper=surf('wallpaper','wallpaper',(4,4),((0.50,0.56,0.48),0.05,3)),
 rib=flat('rib',(0.85,0.82,0.74),0.6), ink=flat('inkc',(0.03,0.025,0.02),0.9), puddle=flat('puddle',(0.08,0.10,0.14),0.08),
)
HM=[surf(f'house{i}',f'house{i}',(6,9),(lin(c),0.08,2)) for i,c in enumerate([(222,190,140),(214,160,118),(232,214,178),(205,150,110),(226,200,150)])]
# =============== SET 1: Duomo exterior (origin) ===============
gr=box('piazza',(0,-10,-0.25),(140,140,0.5),M['paving'],bv=0)
def hollow(n,x0,x1,y0,y1,z0,z1,t,m):
    box(n+'_s',( (x0+x1)/2,y0+t/2,(z0+z1)/2),(x1-x0,t,z1-z0),m); box(n+'_n',((x0+x1)/2,y1-t/2,(z0+z1)/2),(x1-x0,t,z1-z0),m)
    box(n+'_w',(x0+t/2,(y0+y1)/2,(z0+z1)/2),(t,y1-y0-2*t,z1-z0),m); box(n+'_e',(x1-t/2,(y0+y1)/2,(z0+z1)/2),(t,y1-y0-2*t,z1-z0),m)
def gable(n,cx,cy,w,L,z,h,axis,m):
    bm=bmesh.new(); hw=w/2; hl=L/2
    if axis=='y': P=[(-hw,-hl,0),(hw,-hl,0),(0,-hl,h),(-hw,hl,0),(hw,hl,0),(0,hl,h)]
    else: P=[(-hl,-hw,0),(-hl,hw,0),(-hl,0,h),(hl,-hw,0),(hl,hw,0),(hl,0,h)]
    v=[bm.verts.new((cx+a,cy+b,z+c)) for a,b,c in P]
    for f in [(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)]: bm.faces.new([v[i] for i in f])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.normal_update(); me=bpy.data.meshes.new(n); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(n,me); C_SET.objects.link(o); o.data.materials.append(m); return o
hollow('cross',-7,7,-7,7,0,16,1.0,M['marble'])
box('nave',(0,-21,7),(12,28,14),M['marble']); gable('naveroof',0,-21,12.6,28,14,4,'y',M['tiles'])
for sx in(-1,1):
    box(f'trans{sx}',(sx*12.5,0,6.5),(11,10,13),M['marble']); gable(f'transroof{sx}',sx*12.5,0,10.6,11,13,3.5,'x',M['tiles'])
box('apse',(0,12.5,6.5),(10,11,13),M['marble']); gable('apseroof',0,12.5,10.6,11,13,3.5,'y',M['tiles'])
hollow('crosscap',-7.2,7.2,-7.2,7.2,16.0,16.5,1.4,M['rib'])      # cornice ring the drum sits on (open in the middle)
RD,RI=7.4,6.5
octa_ring('drum',RD,RD,16.5,22.5,0.9,M['drum']); octa_ring('drumcap',RD+0.25,RD+0.25,22.5,22.9,1.3,M['rib'])
box('crossfloor',(0,0,0.05),(12,12,0.1),M['floor'],bv=0)
cyl('puddle',(0.8,-0.5,0.11),2.2,0.02,M['puddle'],v=32).scale=(1,0.7,1)
box('campanile',(-12,-41,21),(5,5,42),M['marble']); box('camptop',(-12,-41,42.4),(5.8,5.8,0.8),M['rib'])
box('facade',(0,-35.3,8.5),(13.2,0.6,17),M['marble']); gable('facgable',0,-35.3,13.2,0.6,17,3.5,'y',M['marble'])
box('door',(0,-35.65,2.4),(2.4,0.12,4.8),flat('doorc',(0.25,0.15,0.1),0.7)); plane('rose',(0,-35.61,11.5),4.4,4.4,card_mat('rose',TX+'rose.png',emit=0.25))
for sx in(-1,1): box(f'facdoor{sx}',(sx*4.2,-35.65,1.8),(1.4,0.12,3.6),flat('doorc',(0.25,0.15,0.1),0.7))
for i,(x,y,w,dep,h) in enumerate([(-32,-38,10,10,16),(-32,-24,10,12,13),(-32,-8,10,12,18),(-32,8,10,12,15),(32,-40,10,10,14),(32,-14,10,14,17),(32,6,10,12,15),(-20,-62,12,10,15),(26,-60,12,10,14),(-10,30,14,10,16),(14,32,12,10,15)]):
    box(f'hs{i}',(x,y,h/2),(w,dep,h),HM[i%5]); ax_='y' if i%2 else 'x'; gable(f'hsr{i}',x,y,(w if ax_=='y' else dep)+0.6,(dep if ax_=='y' else w)+0.6,h,2.4,ax_,M['tiles'])
# far painted city card + sky card (2D, as in the references)
if True:
    cm=card_mat('citycard',TX+'city.png',emit=0.5); c=plane('citycard',(0,170,24),420,144,cm,coll=C_NOI)
    clm=card_mat('cloudcard',TX+'cloud.png',emit=0.9)
    for i,(x,y,z,w_) in enumerate([(-60,150,70,60),(30,155,95,80),(90,160,60,55),(-20,140,120,70),(60,130,140,60),(-90,165,110,70),(10,120,45,40)]): cc_=plane(f'cloud{i}',(x,y,z),w_,w_/2,clm,coll=C_NOI); cc_['fly']=1
# piazza props (all resting on the ground)
for i,(x,y) in enumerate([(9,-26),(-9,-27),(10,-40)]):
    cyl(f'well{i}',(x,y,0.5),0.9,1.0,M['stone'],v=20); cyl(f'wellrim{i}',(x,y,1.02),0.95,0.08,M['rib'],v=20)
for i in range(6):
    x,y=R.uniform(-12,12),R.uniform(-46,-30)
    cyl(f'bollard{i}',(x,y,0.45),0.18,0.9,M['stone'],v=12)
box('cart',(8.0,-27.0,0.75),(1.6,2.6,0.5),M['wood']);
for sx in(-1,1): cyl(f'wheel{sx}',(8.0+sx*0.85,-27.0,0.55),0.55,0.12,M['wood'],v=16,rot=(0,math.pi/2,0))
for i in range(7): sph(f'melon{i}',(7.5+R.uniform(0,1.0),-28.0+R.uniform(0,2.0),1.15),0.2,flat(f'mel{i}',(0.35,0.5,0.2),0.6))
# =============== SET 2: cut-away diorama at X0 ===============
X0=200
box('s2floor',(X0,0,-0.1),(12,8,0.2),M['floor'],bv=0); box('s2base',(X0,-14,-0.35),(60,30,0.5),M['paving'],bv=0)
box('s2back',(X0,4.25,3.5),(12,0.5,7),M['plaster'])
for sx in(-1,1):
    box(f's2wall{sx}',(X0+sx*6.25,0,3.5),(0.5,8.5,7),M['section'])
    for k in range(3): box(f's2pil{sx}{k}',(X0+sx*(1.8+k*1.5),3.85,3.5),(0.6,0.3,7),M['stone'])
box('s2ceil',(X0,4.25-1.5,7.2),(13,3.5,0.5),M['section'])   # vault behind the drum
for sx in(-1,1): box(f's2beam{sx}',(X0+sx*4.6,0,7.2),(3,8.5,0.5),M['section'])
o=octa_ring('s2drum',4.6,4.6,7.45,10.0,0.6,M['drum'],cut_front=True); o.location=(X0,0,0)
o=octa_ring('s2drumcap',4.8,4.8,10.0,10.3,0.9,M['rib'],cut_front=True); o.location=(X0,0,0)
cyl('s2puddle',(X0,0.6,0.02),1.3,0.02,M['puddle'],v=32).scale=(1,0.6,1)
box('s2bench',(X0+3.4,2.9,0.25),(2.2,0.6,0.5),M['wood'])
for i in range(3): cyl(f's2cand{i}',(X0-4.5+i*0.5,3.6,0.6),0.06,1.2,flat('candle',(0.9,0.86,0.7)),v=10); sph(f's2fl{i}',(X0-4.5+i*0.5,3.6,1.28),0.06,flat('flame',(1,0.6,0.2),emit=8),sc_=(1,1,1.6))
box('s2table',(X0-4.5,3.6,0.0),(1.6,0.8,0.02),M['wood'],bv=0)
bnm=card_mat('banner',TX+'banner.png',emit=0.2); frm=card_mat('fresco',TX+'fresco.png',emit=0.15)
for sx in(-1,1): plane(f's2ban{sx}',(X0+sx*2.55,3.98,4.4),0.9,2.7,bnm)
plane('s2fresco',(X0,3.97,4.6),2.8,2.1,frm); box('s2fframe',(X0,4.0,4.6),(3.0,0.05,2.3),flat('frame',(0.12,0.09,0.07),0.5),bv=0.01)
for i,x in enumerate((-5.2,5.2)): box(f's2door{i}',(X0+x*0.62,3.98,1.3),(1.2,0.1,2.6),flat('doorc',(0.25,0.15,0.1),0.7))
skym=card_mat('skycard',TX+'sky.png',emit=1.0); s=plane('s2sky',(X0,12,14),24,30,skym,coll=C_NOI)
# rain through the hole (fly=1)
rm=flat('rain',(0.7,0.8,0.95),0.2,emit=0.6)
for i in range(26):
    d=box(f'rain{i}',(X0+R.uniform(-3.5,3.5),R.uniform(-1.5,2),5),(0.02,0.02,0.32),rm,coll=C_NOI,bv=0); d['fly']=1
    off=R.uniform(0,1);
    for f in range(84,152,4):
        t=((f-84)/30+off)%1; d.location.z=10.5-10.6*t; d.keyframe_insert('location',index=2,frame=f)
# =============== SET 4: room with the real poster at RX ===============
RX=-200
box('rfloor',(RX,0,-0.1),(10,10,0.2),M['wood'],bv=0); box('rwall',(RX,5.9,3),(10,0.3,6.2),M['wallpaper'],bv=0)
box('sideboard',(RX,5.2,0.75),(3.6,1.0,1.5),M['wood'])
PW,PH,PZ=1.8,2.7,3.55
pm=bpy.data.materials.new('poster'); N,L=nodes(pm); p=N['Principled BSDF']; it=N.new('ShaderNodeTexImage'); it.image=bpy.data.images.load('/root/flo/poster_2k.png')
L.new(it.outputs['Color'],p.inputs['Base Color']); L.new(it.outputs['Color'],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=0.55; p.inputs['Roughness'].default_value=0.6
pp=plane('poster',(RX,5.70,PZ),PW,PH,pm,coll=C_NOI)
box('pframe',(RX,5.74,PZ),(PW+0.16,0.04,PH+0.16),flat('frame',(0.12,0.09,0.07),0.5),bv=0.01)
box('lampbase',(RX+1.4,5.2,1.6),(0.3,0.3,0.2),flat('brass',(0.7,0.5,0.2),0.3,metal=1))
cyl('lampstem',(RX+1.4,5.2,2.0),0.03,0.6,flat('brass',(0.7,0.5,0.2)),v=8); cyl('lampshade',(RX+1.4,5.2,2.45),0.32,0.42,flat('shade',(1,0.85,0.6),0.8,emit=2.5),r2=0.18)
for i,(c,h) in enumerate([((0.55,0.15,0.12),0.42),((0.15,0.28,0.45),0.38),((0.8,0.68,0.4),0.45)]): box(f'book{i}',(RX+0.62+i*0.13,5.25,1.5+h/2),(0.11,0.6,h),flat(f'bk{i}',c),bv=0.01)
cyl('pot',(RX-1.45,5.15,1.67),0.2,0.35,flat('pot',(0.7,0.42,0.3)),r2=0.15)
for i in range(7): sph(f'leaf{i}',(RX-1.45+R.uniform(-0.18,0.18),5.15+R.uniform(-0.1,0.1),1.95+R.uniform(0,0.35)),0.15,flat('leaf',(0.25,0.45,0.22)),sc_=(1,0.5,1.5))
# =============== the dome that grows (set 1, shot 3) ===============
NR=12; H=10.0
def rad(t): return max(1.6,(RD-0.1)*math.cos(t*math.pi/2*0.93)**0.62)
RINGS=[]
for i in range(NR):
    t0,t1=i/NR,(i+1)/NR
    o=octa_ring(f'ring{i}',rad(t0),rad(t1),22.9+H*t0,22.9+H*t1,0.7,M['brick']); RINGS.append(o)
    for k in range(8):   # white marble rib on each corner, attached to the band
        a=math.radians(22.5+45*k); r0,r1=rad(t0)+0.05,rad(t1)+0.05
        p0=Vector((r0*math.cos(a),r0*math.sin(a),22.9+H*t0)); p1=Vector((r1*math.cos(a),r1*math.sin(a),22.9+H*t1))
        mid=(p0+p1)/2; L_=(p1-p0).length
        rb=box(f'rib{i}_{k}',mid,(0.5,0.5,L_+0.05),M['rib'],bv=0.05)
        rb.rotation_mode='QUATERNION'; rb.rotation_quaternion=Vector((0,0,1)).rotation_difference(p1-p0); rb.parent=o
        rb.location=mid; rb.matrix_parent_inverse.identity()
APPEAR=[0,0,0]+[150+int((i-3)*7.5) for i in range(3,NR)]   # rings 0-2 already built at shot start
for i,o in enumerate(RINGS):
    st=APPEAR[i] if APPEAR[i]>0 else 136
    vis(o,[(st,262)])
    for ch in o.children: vis(ch,[(st,262)])
def top_z(f):
    n=max(i for i in range(NR) if (APPEAR[i] if APPEAR[i]>0 else 136)<=f) if f>=136 else 2
    return 22.9+H*(n+1)/NR, rad((n+1)/NR)
# work platform: planks on brackets fixed to the newest ring (moves up as each ring is laid)
plat=box('platform',(0,0,0),(2.2,1.6,0.14),M['wood'])
brk=box('bracket',(0,0,-0.35),(0.18,1.4,0.55),M['wood']); brk.parent=plat
basket=cyl('basket',(-0.7,0,0.32),0.32,0.5,M['wood'],v=14,r2=0.38); basket.parent=plat
for i in range(5): b=box(f'bb{i}',(-0.8+0.12*i,0.0,0.62),(0.26,0.13,0.08),M['brick'],bv=0.01); b.parent=basket; b.location=(-0.2+0.1*i,0,0.3)
vis(plat,[(136,262)]); [vis(c,[(136,262)]) for c in plat.children_recursive]
PLAT={}
for f in range(136,263):
    z,r=top_z(f); y=-(r*math.cos(math.radians(22.5)))-0.2
    PLAT[f]=(0,y,z+0.07)
last=None
for f in range(136,263):
    if PLAT[f]!=last: kloc(plat,f,PLAT[f]); last=PLAT[f]
for fc in plat.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
# pigeons (fly=1), real bird shapes big enough to read
pg=flat('pigeon',(0.62,0.62,0.66),0.7); pk=flat('beak',(0.9,0.6,0.2))
def pigeon(n,start,end_,f0,f1):
    b=sph(n,start,0.28,pg,sc_=(0.6,1,0.6)); b['fly']=1
    h=sph(n+'h',(0,0.26,0.16),0.14,pg); h.parent=b; h['fly']=1
    bk=cyl(n+'b',(0,0.42,0.16),0.05,0.12,pk,v=8,r2=0.0,rot=(-math.pi/2,0,0)); bk.parent=b; bk['fly']=1
    for sx in(-1,1):
        w=box(n+f'w{sx}',(sx*0.3,0,0.05),(0.5,0.28,0.04),pg,bv=0.02); w.parent=b; w['fly']=1
        for f in range(f0,f1,3): krot(w,f,(0,sx*(0.7 if (f//3)%2 else -0.4),0))
    kloc(b,f0,start); kloc(b,f1,end_); b.rotation_euler=(0,0,math.atan2(end_[0]-start[0],end_[1]-start[1])*-1)
    return b
for i in range(6):
    a=R.uniform(0,6.28); s=(R.uniform(-2,2),R.uniform(-2,2),R.uniform(1.5,6))
    e=(14*math.cos(a),14*math.sin(a)-6,30+R.uniform(0,6)); p_=pigeon(f'pig{i}',s,e,60+i*2,96)
    vis(p_,[(0,96)]); [vis(c,[(0,96)]) for c in p_.children]
# ---------------- characters ----------------
CAMS={}
def cam(n,lens,fs):
    cd=bpy.data.cameras.new(n); cd.lens=lens; cd.dof.use_dof=True; cd.dof.aperture_fstop=fs
    co=bpy.data.objects.new(n,cd); sc.collection.objects.link(co); tg=bpy.data.objects.new(n+'_t',None); sc.collection.objects.link(tg)
    c=co.constraints.new('TRACK_TO'); c.target=tg; c.track_axis='TRACK_NEGATIVE_Z'; c.up_axis='UP_Y'; cd.dof.focus_object=tg; CAMS[n]=co; return co,tg
CA,TA=cam('camA',28,5.6); CB,TB=cam('camB',32,5.6); CC,TC=cam('camC',35,4.0); CD,TD=cam('camD',35,4.0)
INFO=json.load(open('/root/flo/chars.json'))
def face_keys(objs,sched,end):
    for i,(f,k) in enumerate(sched):
        nx=sched[i+1][0] if i+1<len(sched) else end
        objs[k]._ranges.append((f,nx-1))
class Holder: pass
def character(name,loc,camobj,scale=1.0,arms=('arm','arm'),faces=None,yaw=0):
    """returns dict with root, head pivot, arm pivots, face objects"""
    c=INFO[name]; root=empty(name,loc); root.scale=(scale,)*3
    bb=root.constraints.new('LOCKED_TRACK'); bb.target=camobj; bb.track_axis='TRACK_NEGATIVE_Y'; bb.lock_axis='LOCK_Z'
    hp=empty(name+'_hp',(0,0,c['neck'] if VAR=='A' else (0.9 if c['body']=='round' else 0.84)),root); F={}
    if VAR=='A':
        b=plane(name+'_body',(0,0,0.51),0.8,1.1,card_mat(name+'_body',f'{TX}{name}_body.png'),coll=C_CHR); b.parent=root; b.location=(0,0,0.51)
    else:
        bm_=flat(name+'_robe',lin(c['robe']),0.75)
        if c['body']=='round': o=sph(name+'_body',(0,0,0),0.36,bm_,sc_=(1,0.8,1.1),coll=C_CHR); o.parent=root; o.location=(0,0,0.5)
        else:
            rt,rb=(0.15,0.31) if c['body']=='tall' else (0.17,0.32)
            o=cyl(name+'_body',(0,0,0),rb,0.78,bm_,v=24,r2=rt,coll=C_CHR); o.parent=root; o.location=(0,0,0.45)
        for sx in(-1,1):
            l=cyl(name+f'_leg{sx}',(0,0,0),0.03,0.28,M['ink'],v=8,coll=C_CHR); l.parent=root; l.location=(sx*0.1,0,0.1)
            s=sph(name+f'_shoe{sx}',(0,0,0),0.08,M['ink'],sc_=(1,1.6,0.6),coll=C_CHR); s.parent=root; s.location=(sx*0.1,-0.04,0.03)
        if VAR=='C':
            hd=sph(name+'_head',(0,0,0),0.31,flat('skin',(0.93,0.9,0.84),0.55),sc_=(1,0.82,0.97),coll=C_CHR); hd.parent=hp; hd.location=(0,0,0.27)
            nk=cyl(name+'_neck',(0,0,0),0.06,0.1,flat('skin',(0.93,0.9,0.84)),v=10,coll=C_CHR); nk.parent=hp; nk.location=(0,0,0.0)
            hat3d(name,hp)
    sfx='h' if VAR in 'AB' else 'd'
    for fk in c['faces']:
        hm=card_mat(f'{name}_{sfx}_{fk}',f'{TX}{name}_{sfx}_{fk}.png',emit=0.35 if VAR!='C' else 0.0)
        size=0.8 if VAR!='C' else 0.66
        f=plane(f'{name}_{sfx}_{fk}',(0,0,0),size,size,hm,coll=C_CHR); f.parent=hp
        f.location=(0,-0.012 if VAR=='A' else (-0.19 if c['body']=='round' else -0.15 if c['body']=='tall' else -0.17),0.25 if VAR!='C' else 0.255)
        if VAR=='C': f.location=(0,-0.262,0.255)
        F[fk]=f
    arms_={}
    for sx,akey in zip((-1,1),arms):
        sh_=(c['shoulder'],c['shz']) if VAR=='A' else ((0.33,0.7) if c['body']=='round' else (0.19,0.8))
        ap=empty(name+f'_ap{sx}',(sx*sh_[0],-0.01*(VAR=='A'),sh_[1]),root)
        if VAR=='A':
            a=plane(name+f'_arm{sx}',(0,0,0),0.4*0.62,0.9*0.62,card_mat(f'{name}_{akey}',f'{TX}{name}_{akey}.png'),coll=C_CHR); a.parent=ap; a.location=(0,-0.005,-0.24)
        else:
            a=cyl(name+f'_arm{sx}',(0,0,0),0.05,0.42,flat(name+'_robe',lin(c['robe'])),v=10,coll=C_CHR); a.parent=ap; a.location=(0,0,-0.2)
            h_=sph(name+f'_hand{sx}',(0,0,0),0.065,flat('skin',(0.93,0.9,0.84)),coll=C_CHR); h_.parent=ap; h_.location=(0,0,-0.43)
            if akey.endswith('brick'): pr=box(name+'_brick',(0,0,0),(0.19,0.09,0.09),M['brick'],coll=C_CHR,bv=0.01); pr.parent=ap; pr.location=(0,-0.02,-0.5)
            if akey.endswith('trowel'): pr=box(name+'_trowel',(0,0,0),(0.12,0.02,0.14),flat('steel',(0.6,0.6,0.62),0.3,metal=1),coll=C_CHR,bv=0.005); pr.parent=ap; pr.location=(0,-0.03,-0.55)
            if akey.endswith('bucket'): pr=cyl(name+'_bucket',(0,0,0),0.15,0.22,M['wood'],v=14,r2=0.12,coll=C_CHR); pr.parent=ap; pr.location=(0,-0.02,-0.58)
        arms_[sx]=ap
    return dict(root=root,hp=hp,F=F,arms=arms_)
def hat3d(name,hp):
    if name=='priest':
        h=cyl('priest_brim',(0,0,0),0.46,0.04,flat('hat',(0.05,0.05,0.07),0.5),v=32,coll=C_CHR); h.parent=hp; h.location=(0,0,0.46)
        h=sph('priest_crown',(0,0,0),0.24,flat('hat',(0.05,0.05,0.07)),sc_=(1,1,0.75),coll=C_CHR); h.parent=hp; h.location=(0,0,0.5)
    if name=='elder':
        h=sph('elder_hat',(0,0,0),0.33,flat('red',(0.42,0.05,0.04),0.7),sc_=(1.02,0.86,0.62),coll=C_CHR); h.parent=hp; h.location=(0,0.02,0.44)
        b=cyl('elder_beard',(0,0,0),0.17,0.3,flat('beard',(0.9,0.9,0.88),0.8),v=16,r2=0.02,rot=(math.pi,0,0),coll=C_CHR); b.parent=hp; b.location=(0,-0.2,0.08)
    if name=='banker':
        h=sph('banker_cap',(0,0,0),0.2,flat('green',(0.09,0.17,0.10),0.7),sc_=(1,1,0.45),coll=C_CHR); h.parent=hp; h.location=(0,0,0.53)
        for sx in(-1,1): t=sph(f'banker_hair{sx}',(0,0,0),0.08,flat('grey',(0.6,0.6,0.6)),coll=C_CHR); t.parent=hp; t.location=(sx*0.29,0,0.3)
    if name=='smith':
        for sx in(-1,1): t=sph(f'smith_hair{sx}',(0,0,0),0.1,flat('brownhair',(0.07,0.04,0.03)),sc_=(0.6,1,1.2),coll=C_CHR); t.parent=hp; t.location=(sx*0.29,0.02,0.25)
def schedule(ch,sched,end):
    for i,(f,k) in enumerate(sched):
        nx=sched[i+1][0] if i+1<len(sched) else end+1
        ch.setdefault('_r',{}).setdefault(k,[]).append((f,nx-1))
def finish(ch,start,end):
    for k,o in ch['F'].items(): vis(o,ch.get('_r',{}).get(k,[]))
    for o in ch['root'].children_recursive:
        if o.type=='MESH' and o.name not in [f.name for f in ch['F'].values()]: vis(o,[(start,end)])
def bob(ch,frames):  # head bobble: 2-4 frame lag + one overshoot after each accent
    hp=ch['hp']
    for f in frames:
        krot(hp,f,(0,0,0)); krot(hp,f+3,(math.radians(-7),0,math.radians(3))); krot(hp,f+6,(math.radians(3),0,math.radians(-1))); krot(hp,f+9,(0,0,0))
def arm_key(ch,sx,f,deg):  # rotate arm in the card plane (about local Y) so it never swings behind the body
    krot(ch['arms'][sx],f,(0,math.radians(deg)*sx,0))
# ---- cast ----
PR=character('priest',(4.0,-52.0,0.0),CA,1.15)
schedule(PR,[(0,'neutral'),(8,'up'),(20,'blink'),(22,'up'),(30,'shock'),(78,'blink'),(80,'shock')],98)
arm_key(PR,1,0,-10); arm_key(PR,1,10,-10); arm_key(PR,1,16,-140); arm_key(PR,1,60,-150); arm_key(PR,-1,0,-8); arm_key(PR,-1,26,-8); arm_key(PR,-1,32,-40)
bob(PR,[10,30]); finish(PR,0,98)
EL=character('elder',(X0-1.15,0.2,0.0),CB,1.0)
BA=character('banker',(X0+1.05,-0.1,0.0),CB,1.0,arms=('arm','arm_bucket'))
schedule(EL,[(84,'up'),(104,'blink'),(106,'up'),(112,'confused'),(122,'squint'),(130,'confused'),(146,'blink'),(148,'confused')],152)
schedule(BA,[(84,'up'),(100,'confused'),(110,'blink'),(112,'confused'),(126,'up'),(136,'confused')],152)
arm_key(EL,1,84,8); arm_key(EL,1,108,8); arm_key(EL,1,114,150); arm_key(EL,1,126,150); arm_key(EL,1,132,10)  # scratches head
arm_key(EL,-1,84,-8); arm_key(BA,-1,84,-10); arm_key(BA,-1,112,-60); arm_key(BA,-1,124,-60); arm_key(BA,-1,130,-12)  # shrug
arm_key(BA,1,84,-25); arm_key(BA,1,152,-25)  # holds bucket out under the drip
bob(EL,[113,123]); bob(BA,[101,113]); finish(EL,84,152); finish(BA,84,152)
SM=character('smith',(0,0,0),CC,0.95,arms=('arm_trowel','arm_brick'))
SM['root'].parent=plat; SM['root'].location=(0.35,0,0.07)
schedule(SM,[(136,'neutral'),(146,'proud'),(160,'blink'),(162,'effort'),(172,'neutral'),(176,'effort'),(186,'blink'),(188,'effort'),(198,'proud'),(206,'effort'),(214,'wink'),(222,'proud'),(240,'blink'),(242,'proud'),(254,'laugh')],262)
for k in range(6):   # brick placing: arm sweeps across the FRONT of the body, down to the rim
    f=164+k*8; arm_key(SM,1,f,-50); arm_key(SM,1,f+4,-32); arm_key(SM,1,f+7,-50)
arm_key(SM,-1,136,-20); arm_key(SM,-1,214,-20); arm_key(SM,-1,220,-150); arm_key(SM,-1,236,-150); arm_key(SM,-1,244,-20)   # waves on "no support"
arm_key(SM,1,136,-35); arm_key(SM,1,212,-45)
bob(SM,[146,164,180,196,214,236]); finish(SM,136,262)
# ---------------- cameras (word-locked: move starts 0-4 f before the word) ----------------
def path(o,keys):
    for f,l in keys: kloc(o,f,l)
# shot 1 (0-98): medium on the priest -> crane up over the drum to look INTO the hole on "hole" (f63)
path(CA,[(0,(5.6,-58.2,1.35)),(24,(5.5,-57.8,1.5)),(44,(8.0,-40.0,18.0)),(60,(2.5,-7.5,33.0)),(98,(2.2,-7.0,35.5))])
path(TA,[(0,(3.8,-51.0,3.4)),(24,(3.4,-48.0,6.5)),(44,(1.0,-6.0,17.0)),(60,(0.2,-0.4,3.0)),(98,(0.0,0.0,1.5))])
# shot 2 (84-152): diorama section, push from wide to the two elders under the drip
path(CB,[(84,(X0,-20,6.0)),(110,(X0,-10.5,3.0)),(152,(X0+0.1,-5.2,1.35))])
path(TB,[(84,(X0,0,5.6)),(110,(X0,0,2.4)),(152,(X0,0,1.3))])
# shot 3 (136-262): goldsmith on the rising dome
def smith_world(f):
    p=PLAT[f]; return Vector((p[0]+0.35,p[1],p[2]+0.07+1.1))
path(CC,[(136,smith_world(136)+Vector((1.1,-3.2,0.3))),(166,smith_world(166)+Vector((1.6,-3.6,0.2))),(206,Vector((10,-21,25))),(222,Vector((21,-44,5))),(262,Vector((20.5,-46,4.6)))])
path(TC,[(136,smith_world(136)+Vector((0,0,-0.1))),(166,smith_world(166)+Vector((0,0,-0.1))),(206,Vector((0,0,26))),(222,Vector((0,-2,24))),(262,Vector((0,0,26.5)))])
# shot 4 (248-314): the poster on the wall, slow push in, poster whole
path(CD,[(248,(RX,0.6,3.55)),(314,(RX+0.08,1.25,3.5))]); path(TD,[(248,(RX,5.7,3.55)),(314,(RX,5.7,3.52))])
# match: the CG dome (top of ring stack) sits where the poster's dome is when the dissolve starts
sc.frame_set(248); sc.camera=CD
pd=Vector((RX+PW*(0.64-0.5),5.69,PZ+PH*(0.5-0.48)))   # poster dome (0.64,0.48) in poster uv; poster faces -y so x flips
uvp=world_to_camera_view(sc,CD,pd)
dome=Vector((0,0,22.9+H*0.62))
for it_ in range(40):
    sc.frame_set(262); uvd=world_to_camera_view(sc,CC,dome)
    dx,dy=uvd.x-uvp.x,uvd.y-uvp.y
    if abs(dx)<0.004 and abs(dy)<0.004: break
    k=TC.animation_data.action.fcurves
    for fc in k:
        for kp in fc.keyframe_points:
            if int(kp.co[0])==262:
                if fc.array_index==0: kp.co[1]+=dx*14
                if fc.array_index==2: kp.co[1]+=dy*14
    for fc in k: fc.update()
print('MATCH',tuple(round(v,3) for v in uvp[:2]),tuple(round(v,3) for v in world_to_camera_view(sc,CC,dome)[:2]))
# ---------------- lights + world ----------------
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']
tc=w.node_tree.nodes.new('ShaderNodeTexCoord'); gm=w.node_tree.nodes.new('ShaderNodeSeparateXYZ'); cr=w.node_tree.nodes.new('ShaderNodeValToRGB')
w.node_tree.links.new(tc.outputs['Generated'],gm.inputs[0]); w.node_tree.links.new(gm.outputs['Z'],cr.inputs['Fac'])
cr.color_ramp.elements[0].position=0.5; cr.color_ramp.elements[0].color=(*lin((214,226,232)),1); cr.color_ramp.elements[1].position=0.8; cr.color_ramp.elements[1].color=(*lin((92,140,196)),1)
w.node_tree.links.new(cr.outputs['Color'],bg.inputs['Color']); bg.inputs['Strength'].default_value=0.6 if VAR!='C' else 0.5
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(52),0,math.radians(-35))); sun=bpy.context.object; sun.data.energy=4.2 if VAR!='C' else 5.0; sun.data.color=(1.0,0.9,0.78); sun.data.angle=math.radians(4)
bpy.ops.object.light_add(type='AREA',location=(X0,-6,6),rotation=(math.radians(70),0,0)); a=bpy.context.object; a.data.energy=900; a.data.size=8; a.data.color=(0.9,0.92,1.0)
bpy.ops.object.light_add(type='AREA',location=(RX,-2,5),rotation=(math.radians(60),0,0)); a=bpy.context.object; a.data.energy=320; a.data.size=5; a.data.color=(1.0,0.9,0.8)
bpy.ops.object.light_add(type='POINT',location=(RX+1.4,5.0,2.5)); a=bpy.context.object; a.data.energy=40; a.data.color=(1,0.75,0.45)
# ---------------- ink lines: camera-only inverted hulls (sets thin, 3D characters thick) ----------------
hm=bpy.data.materials.new('hull'); N,L=nodes(hm)
for n in list(N): N.remove(n)
geo=N.new('ShaderNodeNewGeometry'); tr=N.new('ShaderNodeBsdfTransparent'); em=N.new('ShaderNodeEmission'); em.inputs['Color'].default_value=(0.03,0.022,0.018,1)
mx=N.new('ShaderNodeMixShader'); out=N.new('ShaderNodeOutputMaterial')
L.new(geo.outputs['Backfacing'],mx.inputs['Fac']); L.new(em.outputs[0],mx.inputs[1]); L.new(tr.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],out.inputs['Surface'])
ng=bpy.data.node_groups.new('hullGN','GeometryNodeTree')
ng.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry'); ng.interface.new_socket('T',in_out='INPUT',socket_type='NodeSocketFloat')
ng.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry')
gi=ng.nodes.new('NodeGroupInput'); go=ng.nodes.new('NodeGroupOutput'); nrm=ng.nodes.new('GeometryNodeInputNormal')
sca=ng.nodes.new('ShaderNodeVectorMath'); sca.operation='SCALE'; sp=ng.nodes.new('GeometryNodeSetPosition'); ff=ng.nodes.new('GeometryNodeFlipFaces')
sm=ng.nodes.new('GeometryNodeSetMaterial'); sm.inputs['Material'].default_value=hm
ng.links.new(nrm.outputs['Normal'],sca.inputs[0]); ng.links.new(gi.outputs['T'],sca.inputs['Scale'])
ng.links.new(gi.outputs['Geometry'],sp.inputs['Geometry']); ng.links.new(sca.outputs['Vector'],sp.inputs['Offset'])
ng.links.new(sp.outputs['Geometry'],ff.inputs['Mesh']); ng.links.new(ff.outputs['Mesh'],sm.inputs['Geometry']); ng.links.new(sm.outputs['Geometry'],go.inputs['Geometry'])
C_H=col('HULL'); nh=0
for o in list(bpy.data.objects):
    if o.type!='MESH' or C_NOI in o.users_collection or o.name.startswith(('piazza','crossfloor','puddle','s2puddle','s2floor','rfloor','rain')): continue
    chr_=C_CHR in o.users_collection
    if chr_ and (VAR=='A' or len(o.data.vertices)==4): continue   # drawn cards carry their own ink
    t_=0.018 if chr_ else min(0.045,0.008+0.005*math.sqrt(max(o.dimensions)))
    h=o.copy(); h.name=o.name+'_ink'; C_H.objects.link(h); h.parent=o; h.matrix_parent_inverse.identity(); h.location=(0,0,0); h.rotation_euler=(0,0,0); h.rotation_mode='XYZ'; h.scale=(1,1,1)
    if h.animation_data: h.animation_data_clear()
    if o.animation_data and o.animation_data.action:
        for fc in [fc for fc in o.animation_data.action.fcurves if fc.data_path=='hide_render']:
            for kp in fc.keyframe_points: h.hide_render=bool(kp.co[1]); h.keyframe_insert('hide_render',frame=int(kp.co[0]))
        if h.animation_data:
            for fc in h.animation_data.action.fcurves:
                for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
    h.hide_render=False if not (o.animation_data and o.animation_data.action and any(fc.data_path=='hide_render' for fc in o.animation_data.action.fcurves)) else h.hide_render
    gm_=h.modifiers.new('hull','NODES'); gm_.node_group=ng; gm_[ng.interface.items_tree['T'].identifier]=t_/(max(o.matrix_world.to_scale()) or 1)
    h.visible_shadow=False; h.visible_diffuse=False; h.visible_glossy=False; h.visible_transmission=False; h.visible_volume_scatter=False; nh+=1
for o in bpy.data.objects:
    if o.name.endswith('_ink') and o.parent and o.parent.get('fly'): o['fly']=1
# ---------------- render ----------------
r=sc.render; r.engine='CYCLES'; r.resolution_x=1440; r.resolution_y=2560; r.resolution_percentage=100
cy=sc.cycles; cy.device='CPU'; cy.samples=8; cy.use_adaptive_sampling=True; cy.adaptive_threshold=0.03; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'
cy.max_bounces=4; cy.diffuse_bounces=2; cy.glossy_bounces=1; cy.transmission_bounces=1; cy.transparent_max_bounces=12; cy.caustics_reflective=False; cy.caustics_refractive=False
r.use_persistent_data=True; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Punchy'
sc.use_nodes=True; nt=sc.node_tree; N=nt.nodes; L=nt.links
for n in list(N): N.remove(n)
rl=N.new('CompositorNodeRLayers'); comp=N.new('CompositorNodeComposite'); gl=N.new('CompositorNodeGlare'); gl.glare_type='FOG_GLOW'; gl.threshold=0.85; gl.size=8; gl.mix=-0.7; gl.quality='LOW'
L.new(rl.outputs['Image'],gl.inputs['Image']); L.new(gl.outputs['Image'],comp.inputs['Image'])
r.image_settings.file_format='PNG'; r.image_settings.compression=30
for m in bpy.data.materials: m.use_fake_user=True
bpy.ops.wm.save_as_mainfile(filepath=f'/root/flo/blend/flo_{VAR}.blend')
print('SCENE_OK',VAR,'hulls',nh)
