"""Own-built Rick-parallel assets where no free asset fits (Rick #22 hand cart, #25 ridge tent, #22/#25 banners,
#23 minecart + rails). blender -b -P ownbuilt.py -- OUTROOT [ids...]
Each id -> OUTROOT/<id>/<id>.blend with one collection ALIB_<id> (base centre at origin, z up, metres).
Rick look: clean bevelled simple parts, saturated golden wood with grain LINES (not scratches), clean canvas."""
import bpy,bmesh,sys,os,math,mathutils
a=sys.argv[sys.argv.index('--')+1:]; ROOT=a[0]; IDS=a[1:]
# Rick colours (linear albedo), tuned in look-dev to hit Rick lit L/C (see blueprints)
COL=dict(wood=(.36,.185,.052),wood_dark=(.17,.078,.028),canvas=(.22,.205,.27),trim=(.004,.09,.27),red=(.60,.035,.016),
         iron=(.045,.05,.055),banner=(.0,.075,.42),gold=(.45,.28,.06),cream=(.55,.48,.36),rail=(.12,.11,.10))
def mat(name,col,rough=.6,grain=0.,metal=0.,cloth=False):
    m=bpy.data.materials.get('ob_'+name)
    if m: return m
    m=bpy.data.materials.new('ob_'+name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; Lk=nt.links
    p=N['Principled BSDF']; p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal
    if grain>0:   # grain LINES along the object's local Z/X like Rick's planks: wave texture bands, darken <= grain
        tc=N.new('ShaderNodeTexCoord'); w=N.new('ShaderNodeTexWave'); w.wave_type='BANDS'; w.bands_direction='Z' if not cloth else 'X'
        w.inputs['Scale'].default_value=6; w.inputs['Distortion'].default_value=6; w.inputs['Detail'].default_value=2
        Lk.new(tc.outputs['Object'],w.inputs['Vector'])
        r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.72; r.color_ramp.elements[1].position=1.
        r.color_ramp.elements[0].color=(1,1,1,1); c=1-grain; r.color_ramp.elements[1].color=(c,c,c,1)
        Lk.new(w.outputs['Fac'],r.inputs['Fac'])
        mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs['Factor'].default_value=1
        mx.inputs[6].default_value=(*col,1); Lk.new(r.outputs['Color'],mx.inputs[7]); Lk.new(mx.outputs[2],p.inputs['Base Color'])
    else: p.inputs['Base Color'].default_value=(*col,1)
    if cloth: p.inputs['Sheen Weight'].default_value=.3
    m['alib_col']=list(col); return m
def box(name,size,loc,m,bev=.012,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.active_object; o.name=name; o.scale=size
    bpy.ops.object.transform_apply(scale=True); b=o.modifiers.new('bev','BEVEL'); b.width=bev; b.segments=2; b.limit_method='ANGLE'
    o.data.materials.append(m); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(40)); return o
def cyl(name,r,depth,loc,m,rot=(0,0,0),verts=16,bev=.006):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=depth,location=loc,rotation=rot,vertices=verts); o=bpy.context.active_object; o.name=name
    b=o.modifiers.new('bev','BEVEL'); b.width=bev; b.segments=2; b.limit_method='ANGLE'; o.data.materials.append(m)
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(40)); return o
def wheel(name,R,w,loc,spokes,mwood,miron,axis='X'):
    rot=(0,math.radians(90),0) if axis=='X' else (math.radians(90),0,0); parts=[]
    bpy.ops.mesh.primitive_torus_add(major_radius=R-.03,minor_radius=.035,location=loc,rotation=rot,major_segments=40,minor_segments=10)
    t=bpy.context.active_object; t.scale=(1,1,1); t.data.materials.append(mwood); parts.append(t)
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=.014,location=loc,rotation=rot,major_segments=48,minor_segments=8)
    t2=bpy.context.active_object; t2.data.materials.append(miron); parts.append(t2)
    parts.append(cyl(name+'_hub',.07,w*1.4,loc,mwood,rot=rot))
    for i in range(spokes):
        a=2*math.pi*i/spokes; d=mathutils.Vector((0,math.cos(a),math.sin(a))) if axis=='X' else mathutils.Vector((math.cos(a),0,math.sin(a)))
        c=mathutils.Vector(loc)+d*(R/2); s=cyl(name+f'_sp{i}',.018,R-.06,c,mwood)
        s.rotation_mode='QUATERNION'; s.rotation_quaternion=d.to_track_quat('Z','Y'); parts.append(s)
    return parts
def finish(aid,objs):
    c=bpy.data.collections.new('ALIB_'+aid); bpy.context.scene.collection.children.link(c)
    for o in objs:
        for uc in list(o.users_collection): uc.objects.unlink(o)
        c.objects.link(o); o['alib_id']=aid
    return c
def handcart():
    W=mat('wood',COL['wood'],.65,.22); I=mat('iron',COL['iron'],.45,metal=.6); P=[]
    P.append(box('bed',(1.1,.75,.05),(0,0,.62),W))
    for y in (-.36,.36): P.append(box('side',(1.1,.04,.22),(0,y,.75),W))
    P.append(box('front',(.04,.75,.22),(.55,0,.75),W))
    for y in (-.3,.3): P.append(box('shaft',(1.6,.06,.06),(-1.0,y,.55),W,rot=(0,math.radians(-8),0)))
    P.append(box('crossbar',(.06,.66,.05),(-1.6,0,.47),W))
    for y in (-.3,.3): P.append(box('leg',(.05,.05,.5),(-.55,y,.32),W))
    P.append(cyl('axle',.03,1.0,(.1,0,.4),I,rot=(math.radians(90),0,0)))
    for y in (-.47,.47): P+=wheel('wheel',.4,.06,(.1,y,.4),10,W,I,axis='Y')
    return P
def ridge_tent():
    C=mat('canvas',COL['canvas'],.85,.05,cloth=True); T=mat('trim',COL['trim'],.8,cloth=True); B=mat('bamboo',COL['gold'],.5,.12); P=[]
    L,W,H,E=5.0,4.0,3.2,1.6   # length, width, ridge height, eave height
    for s in (-1,1):   # two roof slopes (thin boxes), slight sag via subdivision + displace-free
        ang=math.atan2(H-E,W/2); ln=math.hypot(H-E,W/2)
        P.append(box('roof',(L,ln,.03),(0,s*W/4,(H+E)/2),C,bev=.01,rot=(-s*ang,0,0)))
        P.append(box('trim',(L,.10,.035),(0,s*(W/2-.04),E+.03),T,bev=.008,rot=(-s*ang,0,0)))
        P.append(box('wall',(L,.03,E),(0,s*W/2,E/2),C,bev=.01))
    for x in (-L/2,L/2):   # gable ends (triangles) as a flat prism
        bm=bmesh.new(); vs=[bm.verts.new(v) for v in ((x,-W/2,0),(x,W/2,0),(x,W/2,E),(x,0,H),(x,-W/2,E))]; bm.faces.new(vs)
        me=bpy.data.meshes.new('gable'); bm.to_mesh(me); o=bpy.data.objects.new('gable',me); bpy.context.scene.collection.objects.link(o)
        so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.03; me.materials.append(C); P.append(o)
    P.append(cyl('ridge',.05,L+.3,(0,0,H-.05),B,rot=(0,math.radians(90),0)))
    for i in range(6):   # bamboo ribs under the canvas, Rick #25
        x=-L/2+.4+i*(L-.8)/5
        for s in (-1,1):
            ang=math.atan2(H-E,W/2); ln=math.hypot(H-E,W/2)
            r=cyl('rib',.03,ln,(x,s*W/4,(H+E)/2-.06),B); r.rotation_euler=(math.radians(90)-s*ang if s<0 else -math.radians(90)-s*ang,0,0)
            r.rotation_euler=(math.pi/2+(-s*ang),0,0) ; P.append(r)
    for x in (-L/2+.05,L/2-.05): P.append(cyl('pole',.05,H,(x,0,H/2),B))
    D=mat('dark',(.02,.018,.03),.9)   # open door: dark doorway + two tied-back flaps (Rick #25 camp tents)
    P.append(box('doorway',(.02,1.1,1.9),(L/2+.02,0,.95),D,bev=.003))
    for s_ in (-1,1): P.append(box('flap',(.03,.35,1.8),(L/2+.06,s_*.62,.95),C,bev=.01,rot=(0,0,s_*math.radians(12))))
    R=mat('rope',(.35,.27,.15),.9)
    for x in (-L/2+.4,0,L/2-.4):   # guy ropes from the eave to pegs 1.3 m out
        for s_ in (-1,1):
            a_=mathutils.Vector((x,s_*W/2,E)); b_=mathutils.Vector((x,s_*(W/2+1.3),0)); r_=cyl('guy',.008,(b_-a_).length,(a_+b_)/2,R,verts=6)
            r_.rotation_mode='QUATERNION'; r_.rotation_quaternion=(b_-a_).to_track_quat('Z','Y'); P.append(r_)
            P.append(cyl('peg',.025,.25,(x,s_*(W/2+1.3),.08),B,verts=8))
    return P
def banner():
    Bn=mat('banner',COL['banner'],.85,cloth=True); G=mat('gold',COL['gold'],.4,metal=.3); I=mat('iron',COL['iron'],.45,metal=.6); P=[]
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,0,1.55)); o=bpy.context.active_object; o.scale=(.7,1,1.6); o.rotation_euler=(math.radians(90),0,0)
    bpy.ops.object.transform_apply(scale=True,rotation=True); bm=bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=12,use_grid_fill=True)
    for v in bm.verts:   # swallow-tail bottom (notch rises .3 m at the centre) + gentle cloth wave
        t=max(0.,(-.3-v.co.z)/.5)   # 0 above z=-.3, 1 at the bottom edge
        if abs(v.co.x)<.35: v.co.z+= .3*t*(1-abs(v.co.x)/.35)
        v.co.y+=.03*math.sin(v.co.x*9)+.02*math.sin(v.co.z*5)
    bm.to_mesh(o.data); o.modifiers.new('s','SOLIDIFY').thickness=.012; o.data.materials.append(Bn); bpy.ops.object.shade_smooth(); P.append(o)
    P.append(box('border',(.72,.02,.06),(0,0,2.33),G,bev=.005))
    for s_ in (-1,1): P.append(box('chev',(.36,.03,.06),(s_*.13,-.02,1.25),G,bev=.004,rot=(0,s_*math.radians(35),0)))
    bpy.ops.mesh.primitive_circle_add(radius=.17,location=(0,-.03,1.75),rotation=(math.radians(90),0,0),fill_type='NGON',vertices=32)
    e=bpy.context.active_object; e.data.materials.append(mat('cream',COL['cream'],.8,cloth=True)); e.modifiers.new('s','SOLIDIFY').thickness=.006; P.append(e)
    P.append(cyl('rod',.022,.95,(0,0,2.38),I,rot=(0,math.radians(90),0)))
    for x in (-.48,.48): P.append(cyl('knob',.04,.06,(x,0,2.38),G,rot=(0,math.radians(90),0)))
    return P
def minecart():
    R=mat('red',COL['red'],.5,.08); Wd=mat('wood_dark',COL['wood_dark'],.7,.2); I=mat('iron',COL['iron'],.45,metal=.6); P=[]
    P.append(box('bin',(1.2,.8,.55),(0,0,.62),R,bev=.02))
    for x in (-.45,-.15,.15,.45): P.append(box('slat',(.03,.82,.56),(x,0,.62),Wd,bev=.006))
    P.append(box('rim',(1.24,.84,.05),(0,0,.92),Wd))
    P.append(box('chassis',(1.1,.6,.08),(0,0,.3),I))
    for x in (-.38,.38):
        for y in (-.36,.36): P.append(cyl('wheel',.16,.06,(x,y,.16),I,rot=(math.radians(90),0,0),verts=24))
    return P
def rail_track():
    Wd=mat('tie',(.40,.21,.07),.75,.25); Rl=mat('rail',COL['rail'],.35,metal=.8); P=[]
    for i in range(8): P.append(box('tie',(.18,1.2,.1),(-1.75+i*.5,0,.05),Wd))
    for y in (-.36,.36):
        P.append(box('rail_web',(4.0,.03,.1),(0,y,.15),Rl,bev=.004)); P.append(box('rail_head',(4.0,.07,.03),(0,y,.215),Rl,bev=.006))
        P.append(box('rail_foot',(4.0,.11,.02),(0,y,.11),Rl,bev=.004))
    return P
def picket_fence():   # 2 m section, golden raw wood like Rick #22/#24 village fences (clean planks, pointed tops)
    W=mat('wood',COL['wood'],.65,.22); P=[]
    for x in (-1.0,1.0): P.append(box('post',(.09,.09,1.15),(x,0,.575),W))
    for z in (.3,.8): P.append(box('rail',(2.0,.04,.08),(0,.045,z),W))
    for i in range(11):
        x=-.9+i*.18; P.append(box('picket',(.09,.025,.85),(x,.08,.5),W,bev=.006))
        bm=bmesh.new(); vs=[bm.verts.new(v) for v in ((x-.045,.08,.925),(x+.045,.08,.925),(x,.08,1.0))]; bm.faces.new(vs)
        me=bpy.data.meshes.new('tip'); bm.to_mesh(me); o=bpy.data.objects.new('tip',me); bpy.context.scene.collection.objects.link(o)
        so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.025; so.offset=0; me.materials.append(W); P.append(o)
    return P
def rail_fence():   # rustic 3 m post-and-two-rail fence (farm/harbour edges)
    W=mat('wood',COL['wood'],.7,.25); P=[]
    for x in (-1.5,0,1.5): P.append(cyl('post',.07,1.1,(x,0,.55),W,verts=10))
    for z in (.45,.9): P.append(cyl('rail',.045,3.1,(0,0,z),W,rot=(0,math.radians(90),0),verts=10))
    return P
def market_stall():   # 2.2 m wooden stall, striped red/cream awning, counter with crates (Rick market/harbour stalls)
    W=mat('wood',COL['wood'],.65,.22); R=mat('stripe_red',(.55,.04,.02),.85,cloth=True); Cr=mat('cream',COL['cream'],.85,cloth=True); P=[]
    for x in (-1.05,1.05):
        for y,h in ((-.55,2.3),(.55,2.0)): P.append(box('post',(.08,.08,h),(x,y,h/2),W))
    P.append(box('counter',(2.25,1.1,.06),(0,0,.95),W)); P.append(box('front',(2.25,.04,.9),(0,-.57,.48),W))
    for x in (-1.06,1.06): P.append(box('side',(.04,1.1,.9),(x,0,.48),W))
    ang=math.atan2(.3,1.3)
    for i in range(8):   # awning: 8 alternating stripes, sloped front-down
        x=-1.125+.28125*(i+.5); P.append(box('awn',(.28125,1.35,.02),(x,-.15,2.16),R if i%2==0 else Cr,bev=.004,rot=(-ang,0,0)))
    for i in range(8):   # scalloped valance
        x=-1.125+.28125*(i+.5); P.append(box('val',(.28125,.02,.16),(x,-.83,1.95),R if i%2==0 else Cr,bev=.004))
    for x in (-.6,.1,.7): P.append(box('crate',(.45,.35,.22),(x,-.1,1.09),W,bev=.01))
    return P
def signpost():   # village direction sign: post + 2 arrow boards (cream painted faces, golden wood post)
    W=mat('wood',COL['wood'],.65,.22); Cr=mat('signpaint',(.40,.31,.13),.7); P=[]
    P.append(box('post',(.1,.1,2.3),(0,0,1.15),W))
    for z,d in ((1.95,1),(1.6,-1)):
        P.append(box('board',(.9,.03,.2),(d*.5,.06,z),Cr,bev=.008))
        bm=bmesh.new(); x0=d*.95; vs=[bm.verts.new(v) for v in ((x0,.06,z-.1),(x0+d*.15,.06,z),(x0,.06,z+.1))]; bm.faces.new(vs)
        me=bpy.data.meshes.new('tip'); bm.to_mesh(me); o=bpy.data.objects.new('tip',me); bpy.context.scene.collection.objects.link(o)
        so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.03; so.offset=0; me.materials.append(Cr); P.append(o)
    P.append(cyl('cap',.07,.04,(0,0,2.32),W,verts=12))
    return P
def grain_sack():   # tied burlap sack (Rick harbour/market sacks), lumpy rounded body
    S_=mat('burlap',(.30,.22,.12),.95,cloth=True); Rp=mat('rope',(.35,.27,.15),.9); P=[]
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.3,location=(0,0,.32),segments=24,ring_count=16); o=bpy.context.active_object; o.name='sack'
    for v in o.data.vertices:
        z=v.co.z; v.co.x*=1.0+.08*math.sin(v.co.z*11); v.co.y*=.85
        if z<-.2: v.co.z=-.2-(-.2-z)*.3
        if z>.1: v.co.x*=1-(z-.1)*2.2; v.co.y*=1-(z-.1)*2.2; v.co.z=.1+(z-.1)*1.5
    o.data.materials.append(S_); bpy.ops.object.shade_smooth(); P.append(o)
    P.append(cyl('tie',.07,.04,(0,0,.73),Rp,verts=12))
    bpy.ops.mesh.primitive_cone_add(radius1=.06,radius2=.035,depth=.08,location=(0,0,.78)); t=bpy.context.active_object; t.data.materials.append(S_); P.append(t)
    return P
def hay_bale():   # rectangular hay bale, golden straw, two twine bands
    H=mat('straw',(.33,.22,.055),.95,.3); Tw=mat('rope',(.35,.27,.15),.9); P=[]
    P.append(box('bale',(.9,.45,.4),(0,0,.2),H,bev=.05))
    for x in (-.22,.22): P.append(box('twine',(.02,.46,.41),(x,0,.2),Tw,bev=.004))
    return P
def type_case():   # INFERRED print-shop hero: compositor's type cabinet, golden wood, slanted top case, 10 shallow drawers with brass pulls
    W=mat('wood',COL['wood'],.65,.22); Wd=mat('wood_dark',COL['wood_dark'],.7,.15); G=mat('gold',COL['gold'],.4,metal=.6); P=[]
    P.append(box('carcass',(1.1,.6,1.0),(0,0,.5),W))
    for i in range(10):
        z=.1+i*.088; P.append(box('drawer',(1.0,.02,.072),(0,-.305,z),Wd if i%2 else W,bev=.004))
        P.append(box('pull',(.12,.025,.02),(0,-.32,z),G,bev=.004))
    ang=math.radians(18); P.append(box('topcase',(1.1,.62,.05),(0,0,1.07),W,rot=(ang,0,0)))
    for x in (-.36,-.12,.12,.36):   # open type case compartments on the slanted top
        P.append(box('div',(.015,.56,.03),(x,0,1.105),Wd,bev=.003,rot=(ang,0,0)))
    return P
def paper_reams():   # INFERRED print-shop prop: stack of cream paper reams tied with string, one printed sheet on top
    Pp=mat('ream',(.50,.36,.15),.85); Tw=mat('rope',(.35,.27,.15),.9); Ink=mat('ink',(.02,.02,.025),.6); P=[]
    z=0
    for i,(dx,r) in enumerate(((0,0),(.02,4),(-.015,-3),(.01,7))):
        P.append(box('ream',(.45,.32,.11),(dx,0,z+.055),Pp,bev=.006,rot=(0,0,math.radians(r)))); z+=.11
    P.append(box('string',(.012,.33,.45),(0,0,.22),Tw,bev=.002))
    P.append(box('sheet',(.38,.27,.004),(0,0,z+.002),Pp,bev=.001))
    for k in range(5): P.append(box('line',(.30 if k else .32,.012 if k else .03,.002),(0,.09-k*.045,z+.005),Ink,bev=0))
    return P
def ink_tins():   # INFERRED print-shop prop: three printer's ink tins (red/blue/black lids) on a small board
    W=mat('wood',COL['wood'],.65,.22); T=mat('tin',(.5,.5,.48),.35,metal=.8); P=[]
    P.append(box('board',(.5,.22,.025),(0,0,.0125),W,bev=.005))
    for x,col,nm in ((-.15,(.6,.035,.016),'red'),(0,(.0,.075,.42),'blue'),(.15,(.02,.02,.025),'black')):
        L=mat('lid_'+nm,col,.45); P.append(cyl('tin',.06,.09,(x,0,.07),T,verts=24)); P.append(cyl('lid',.063,.02,(x,0,.125),L,verts=24))
        P.append(cyl('label',.0605,.04,(x,0,.065),L,verts=24))
    return P
def post_box():   # INFERRED street/postman hero: red pillar post box, black base, gold slot plate (pilot S11 postman)
    R=mat('red',COL['red'],.45); K=mat('base_black',(.03,.03,.035),.5); G=mat('gold',COL['gold'],.4,metal=.6); P=[]
    P.append(cyl('base',.27,.12,(0,0,.06),K,verts=32)); P.append(cyl('body',.24,1.1,(0,0,.67),R,verts=32))
    P.append(cyl('band',.255,.06,(0,0,1.1),R,verts=32))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.255,location=(0,0,1.22),segments=32,ring_count=12); c=bpy.context.active_object
    c.scale=(1,1,.55); c.data.materials.append(R); bpy.ops.object.shade_smooth(); P.append(c)
    P.append(box('slot',(.22,.02,.05),(0,-.24,1.0),K,bev=.004)); P.append(box('plate',(.16,.02,.12),(0,-.24,.75),G,bev=.006))
    return P
def newspaper_stand():   # INFERRED street hero: slatted wooden news rack with folded paper bundles and a cream header board
    W=mat('wood',COL['wood'],.65,.22); Pp=mat('paper',(.72,.66,.52),.85); Ink=mat('ink',(.02,.02,.025),.6); Cr=mat('signpaint',(.40,.31,.13),.7); P=[]
    for x in (-.45,.45):
        for y in (-.2,.2): P.append(box('leg',(.05,.05,1.2),(x,y,.6),W))
    for i,z in enumerate((.35,.65,.95)):
        ang=math.radians(25); P.append(box('shelf',(.95,.3,.03),(0,-.02*i,z),W,rot=(ang,0,0)))
        for x in (-.28,0,.28): P.append(box('paper',(.25,.22,.035),(x,-.03-.02*i,z+.035),Pp,bev=.004,rot=(ang,0,0)))
        for x in (-.28,0,.28): P.append(box('head',(.2,.03,.002),(x,-.12-.02*i,z+.08),Ink,bev=0,rot=(ang,0,0)))
    P.append(box('header',(1.0,.03,.22),(0,.21,1.33),Cr,bev=.008))
    return P
def bicycle_rack_bike():   # INFERRED street prop: simple upright city bicycle (Rick-like chunky tubes), crimson frame, black tyres
    F=mat('frame_crimson',(.55,.13,.10),.45); K=mat('base_black',(.03,.03,.035),.5); I=mat('iron',COL['iron'],.45,metal=.6); P=[]
    for x in (-.52,.52):
        bpy.ops.mesh.primitive_torus_add(major_radius=.33,minor_radius=.03,location=(x,0,.36),rotation=(math.radians(90),0,0),major_segments=40,minor_segments=10)
        t=bpy.context.active_object; t.data.materials.append(K); P.append(t)
        for i in range(8):
            a=math.pi*i/8; s=cyl('spoke',.004,.62,(x,0,.36),I,rot=(0,a,0),verts=6,bev=0); P.append(s)
    def tube(a,b,r=.022,m=F):
        a=mathutils.Vector(a); b=mathutils.Vector(b); c=(a+b)/2; d=b-a
        o=cyl('tube',r,d.length,c,m,verts=12,bev=0); o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); return o
    S=(-.08,0,.82); H=(.38,0,.86); BB=(0,0,.36)
    for a,b in ((S,BB),(S,H),(BB,(.36,0,.74)),(BB,(-.52,0,.36)),(S,(-.52,0,.36)),(H,(.52,0,.36)),(H,(.42,0,1.0))): P.append(tube(a,b))
    P.append(tube((.42,-.25,1.0),(.42,.25,1.0),.018,K)); P.append(box('saddle',(.22,.1,.05),(-.1,0,.88),K,bev=.02))
    return P
def _books(seed,n,lean=True,stack=False):   # Rick-style varied spines: saturated cloth colours, 3 heights, pale title bands (INFERRED from Rick #21-#25 shelves)
    import random; r=random.Random(seed); P=[]
    pal=[(.42,.03,.03),(.02,.12,.32),(.04,.18,.06),(.45,.28,.04),(.30,.10,.02),(.12,.04,.20),(.50,.22,.02),(.05,.20,.22),(.55,.40,.20)]
    band=mat('titleband',(.50,.38,.15),.6); x=0
    for i in range(n):
        c=r.choice(pal); m=mat(f'spine{pal.index(c)}',c,.7)
        w=r.uniform(.025,.055); h=r.choice((.20,.23,.26,.29))*r.uniform(.95,1.05); d=r.uniform(.15,.19)
        if stack:
            z=x; P.append(box('book',(d*1.3,h,w),(r.uniform(-.02,.02),0,z+w/2),m,bev=.004,rot=(0,0,math.radians(r.uniform(-12,12))))); x+=w; continue
        t=math.radians(r.uniform(-4,4)) if lean and i<n-1 else 0
        P.append(box('book',(w,d,h),(x+w/2,0,h/2),m,bev=.004,rot=(0,t,0)))
        for zz in (h*.8,h*.25): P.append(box('band',(w*1.02,.004,.018),(x+w/2,-d/2-.001,zz),band,bev=0,rot=(0,t,0)))
        x+=w+.002
    if not stack:
        for o in P: o.location.x-=x/2
    return P
def book_row(): return _books(7,24)
def book_row_b(): return _books(19,18)
def book_stack(): return _books(3,7,stack=True)
def _hw(u,B): return B/2*max(.06,(1-abs(2*u-1)**2.2)**.65) if u>.5 else B/2*max(.55,(1-abs(2*u-1)**3)**.5)
def _hull(name,L,B,D,sheer=.15,stern_h=0.,mats=None,bands=None,ns=56,nr=16,open_top=False):
    """Lofted hull: length L along X (bow +X), beam B, depth D, keel at z=0. Faces get a material by height band
    (Rick T135: dark/charcoal bottom, terracotta band, gold or white trim stripe, wood rail)."""
    bm=bmesh.new(); rings=[]
    for i in range(ns+1):
        u=i/ns; x=(u-.5)*L
        w=_hw(u,B)   # fine bow, full stern
        top=D+sheer*D*(2*u-1)**2+(stern_h if u<.18 else stern_h*max(0,(.28-u)/.10) if u<.28 else 0)
        ring=[]
        for j in range(nr+1):
            t=j/nr; a=math.pi*t   # 0 -> port gunwale, pi/2 keel, pi -> starboard
            yy=-math.cos(a)*w; zz=top*(1-math.sin(a)**1.6) if t not in (0,1) else top
            if 0<t<1: zz=max(0,zz)
            ring.append(bm.verts.new((x,yy,zz if 0<t<1 else top)))
        rings.append(ring)
    for i in range(ns):
        for j in range(nr): bm.faces.new((rings[i][j],rings[i+1][j],rings[i+1][j+1],rings[i][j+1]))
    bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    for i in range(ns if not open_top else 0):   # deck (open_top: open boat, solidified shell)
        bm.faces.new((rings[i][0],rings[i][-1],rings[i+1][-1],rings[i+1][0]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    me=bpy.data.meshes.new(name); bm.to_mesh(me); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
    for m in mats: me.materials.append(m)
    for f in me.polygons:
        zc=f.center.z/max(D,1e-3); k=0
        for bi,b in enumerate(bands):
            if zc>=b: k=bi+1
        f.material_index=min(k,len(mats)-1)
        if abs(f.normal.z)>.9 and f.center.z>D*.6: f.material_index=len(mats)-1   # deck = wood
    if open_top: so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.05
    bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(35))
    return o
def _sail(name,w,h,loc,m,belly=.12,rot_z=0.):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=8,y_subdivisions=8,size=1,location=(0,0,0)); o=bpy.context.active_object; o.name=name
    for v in o.data.vertices:
        u,t=v.co.x+.5,v.co.y+.5; v.co=(math.sin(math.pi*u)*math.sin(math.pi*min(t*1.1,1))*belly*w, (u-.5)*w*(1-.12*(1-t)), (t-.5)*h)
    o.location=loc; o.rotation_euler=(0,0,rot_z); o.data.materials.append(m)
    so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.03; bpy.ops.object.shade_smooth(); return o
def _stay(name,a,b,r,m):
    a=mathutils.Vector(a); b=mathutils.Vector(b); d=b-a
    o=cyl(name,r,d.length,(a+b)/2,m,verts=8,bev=0); o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); return o
def rick_galleon():   # INFERRED from Rick quay/ship census T135: chunky banded hull, cream matte sails, 3-5 THICK stays per mast
    Ch=mat('hull_charcoal',(.035,.032,.03),.7); Tc=mat('hull_terracotta',(.42,.10,.04),.65); Gd=mat('trim_gold',(.50,.33,.07),.5)
    Wd=mat('wood',COL['wood'],.65,.22); Wk=mat('wood_dark',COL['wood_dark'],.7,.15); Sl=mat('sail_cream',(.62,.52,.33),.9,cloth=True)
    Rp=mat('rope',(.30,.22,.12),.9); P=[]
    L,B,D=25.,7.,4.2
    P.append(_hull('hull',L,B,D,sheer=.12,stern_h=2.2,mats=[Ch,Tc,Gd,Wd],bands=[.42,.70,.84]))
    for x in (-7.5,-4.5,-1.5,1.5,4.5):   # gun ports / window row on the terracotta band
        zz=D*.6; u=x/L+.5; t=math.asin(min(1,(1-zz/D)**(1/1.6))); yy=_hw(u,B)*math.cos(t)   # hull surface at that height
        for sd in (-1,1): P.append(box('port',(.55,.10,.42),(x,sd*(yy+.02),zz),Wk,bev=.03))
    for sd in (-1,1): P.append(box('sternwin',(.06,1.6,.6),(-L/2+.35,0,D+1.4),Gd,bev=.03))
    P.append(_stay('bowsprit',(L/2-1,0,D*.95),(L/2+5,0,D+2.3),.22,Wd))
    masts=[(5.5,19,11.5),(-.5,22,13.),(-7.,15,9.)]   # x, height above deck, yard width
    for i,(x,h,yw) in enumerate(masts):
        z0=D; P.append(cyl('mast',.32,h,(x,0,z0+h/2),Wd,verts=12))
        for k,(zf,wf,hf) in enumerate(((.30,1.,.30),(.62,.8,.26),(.88,.55,.14))):
            if i==2 and k==2: continue
            zy=z0+h*zf+h*hf; ww=yw*wf
            P.append(_stay('yard',(x,-ww/2,zy),(x,ww/2,zy),.16,Wd))
            P.append(_sail('sail',ww*.95,h*hf*.95,(x+.25,0,zy-h*hf/2),Sl,rot_z=0))
        # 3-5 thick stays per mast (T135): fore stay, two shrouds per side
        top=(x,0,z0+h*.97)
        P.append(_stay('stay',top,(x+5.5 if i<2 else x+6.5,0,D+.4) if i else (L/2+4.5,0,D+2.1),.06,Rp))
        for sd in (-1,1): P.append(_stay('shroud',(x,0,z0+h*.62),(x-1.,sd*B/2*.92,D+.3),.06,Rp)); P.append(_stay('shroud',(x,0,z0+h*.62),(x+1.,sd*B/2*.92,D+.3),.06,Rp))
    P.append(box('flagpole',(.08,.08,2.),(-L/2+.8,0,D+3.2),Wd)); P.append(box('flag',(1.4,.03,.8),(-L/2+.1,0,D+3.8),Tc,bev=.01))
    for o in P: o.location.z+=0
    return P
def rick_rowboat():   # INFERRED small harbour boat, same Rick bands, two oars, one thwart
    Ch=mat('hull_charcoal',(.035,.032,.03),.7); Tc=mat('hull_terracotta',(.42,.10,.04),.65); Wh=mat('trim_white',(.70,.66,.58),.5)
    Wd=mat('wood',COL['wood'],.65,.22); P=[]
    P.append(_hull('hull',4.2,1.5,.7,sheer=.18,mats=[Ch,Tc,Wh,Wd],bands=[.35,.70,.86],open_top=True))
    P.append(box('floor',(2.6,.75,.04),(0,0,.34),Wd,bev=.01))
    for x in (-.8,.6): P.append(box('thwart',(.28,1.3,.05),(x,0,.55),Wd,bev=.01))
    for sd in (-1,1): P.append(_stay('oar',(0,sd*.6,.75),(-.6,sd*2.1,.2),.035,Wd)); P.append(box('blade',(.5,.16,.025),(-.75,sd*2.3,.15),Wd,bev=.01,rot=(0,0,math.radians(sd*-70))))
    return P
def _grip(name,loc):   # empty at the hand contact point (rig snaps the mitten here); parented via collection only
    e=bpy.data.objects.new('grip_'+name,None); e.empty_display_type='SPHERE'; e.empty_display_size=.03; e.location=loc
    bpy.context.scene.collection.objects.link(e); return e
def letter_bundle():   # HELD (postman S11): 6 chunky cream envelopes, red string cross, one red stamp each visible; bold, few parts
    En=mat('envelope',(.52,.38,.17),.8); Rs=mat('string_red',COL['red'],.7); St=mat('stamp_blue',(.0,.075,.42),.6); P=[]
    for i in range(6): P.append(box('env',(.22,.11,.012),(0,0,.006+i*.013),En,bev=.003,rot=(0,0,math.radians((i%3-1)*3))))
    P.append(box('str_a',(.012,.115,.085),(0,0,.04),Rs,bev=.002)); P.append(box('str_b',(.225,.012,.085),(0,0,.04),Rs,bev=.002))
    P.append(box('stamp',(.035,.03,.003),(.08,.03,.0815),St,bev=0)); P.append(_grip('hand',(-.06,0,.04)))
    return P
def folded_newspaper():   # HELD (reader S12): open broadsheet in a shallow V, bold black headline bars + 2 grey photo blocks
    Pp=mat('newsprint',(.66,.62,.52),.85); Ink=mat('ink',(.02,.02,.025),.6); Gy=mat('photo_grey',(.18,.18,.17),.7); P=[]
    for sd in (-1,1):
        a=math.radians(sd*12); cx=sd*.19
        P.append(box('page',(.38,.006,.55),(cx,0,.3),Pp,bev=.002,rot=(0,0,a)))
        P.append(box('head',(.30,.008,.06),(cx,-.006,.51),Ink,bev=0,rot=(0,0,a)))
        P.append(box('photo',(.16,.008,.14),(cx-sd*.05,-.006,.36),Gy,bev=0,rot=(0,0,a)))
        for k in range(4): P.append(box('col',(.30,.007,.012),(cx,-.005,.22-k*.04),Ink,bev=0,rot=(0,0,a)))
    P.append(_grip('L',(-.36,0,.30))); P.append(_grip('R',(.36,0,.30)))
    return P
def held_book_open():   # HELD: open book, thick crimson covers, cream page block with 2 bold text blocks per page
    Cv=mat('cover_crimson',(.42,.03,.03),.7); Pp=mat('ream',(.50,.36,.15),.85); Ink=mat('ink',(.02,.02,.025),.6); P=[]
    for sd in (-1,1):
        a=math.radians(sd*-10)
        P.append(box('cover',(.17,.24,.012),(sd*.085,0,.006),Cv,bev=.004,rot=(0,a,0)))
        P.append(box('pages',(.155,.225,.022),(sd*.08,0,.022),Pp,bev=.004,rot=(0,a,0)))
        for k in range(7): P.append(box('txt',(.11,.006,.002),(sd*.08,.085-k*.028,.034),Ink,bev=0,rot=(0,a,0)))
    P.append(_grip('L',(-.16,0,.01))); P.append(_grip('R',(.16,0,.01)))
    return P
def hand_lantern():   # HELD: chunky black iron frame, 4 thick posts, warm glowing glass block, top ring handle
    Ir=mat('iron_black',(.03,.03,.035),.5,metal=.3); P=[]
    gl=bpy.data.materials.new('ob_glow'); gl.use_nodes=True; pb=gl.node_tree.nodes['Principled BSDF']
    pb.inputs['Base Color'].default_value=(1,.62,.22,1); pb.inputs['Emission Color'].default_value=(1,.55,.18,1); pb.inputs['Emission Strength'].default_value=6
    P.append(box('base',(.16,.16,.03),(0,0,.015),Ir,bev=.008)); P.append(box('glass',(.12,.12,.16),(0,0,.11),gl,bev=.01))
    for x in (-.065,.065):
        for y in (-.065,.065): P.append(box('post',(.022,.022,.18),(x,y,.11),Ir,bev=.004))
    bpy.ops.mesh.primitive_cone_add(radius1=.11,radius2=.03,depth=.07,location=(0,0,.235),vertices=4,rotation=(0,0,math.radians(45))); c=bpy.context.active_object; c.data.materials.append(Ir); P.append(c)
    bpy.ops.mesh.primitive_torus_add(major_radius=.045,minor_radius=.01,location=(0,0,.30),rotation=(math.radians(90),0,0)); t=bpy.context.active_object; t.data.materials.append(Ir); P.append(t)
    P.append(_grip('hand',(0,0,.33)))
    return P
def candelabra_bold():   # TABLE/HELD (S12): thick brass 3-arm candelabra, chunky cream candles, flame blobs (bold, no thin scrolls)
    Br=mat('gold',COL['gold'],.4,metal=.6); Cd=mat('candle',(.70,.64,.50),.7); P=[]
    fl=bpy.data.materials.new('ob_flame'); fl.use_nodes=True; pb=fl.node_tree.nodes['Principled BSDF']
    pb.inputs['Base Color'].default_value=(1,.7,.25,1); pb.inputs['Emission Color'].default_value=(1,.6,.2,1); pb.inputs['Emission Strength'].default_value=8
    P.append(cyl('foot',.09,.03,(0,0,.015),Br,verts=24)); P.append(cyl('stem',.025,.26,(0,0,.16),Br,verts=12))
    P.append(box('arm',(.30,.04,.035),(0,0,.27),Br,bev=.012))
    for x in (-.15,0,.15):
        P.append(cyl('cup',.035,.03,(x,0,.30),Br,verts=16)); P.append(cyl('candle',.022,.14,(x,0,.385),Cd,verts=16))
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.016,location=(x,0,.475),segments=12,ring_count=8); f=bpy.context.active_object; f.scale=(1,1,1.7); f.data.materials.append(fl); P.append(f)
    P.append(_grip('hand',(0,0,.12)))
    return P
def _text(body,size,loc,m,rot=(math.radians(90),0,0),extrude=.0015):
    bpy.ops.object.text_add(location=loc,rotation=rot); t=bpy.context.active_object; t.data.body=body; t.data.size=size
    t.data.align_x='CENTER'; t.data.extrude=extrude; t.data.materials.append(m); bpy.ops.object.convert(target='MESH'); return bpy.context.active_object
def catalogue_booklet():   # HELD (S08/S12 book-flood catalogue): A5 softcover, cream cover, bold red title band + title text, red/blue book icons
    Cr=mat('cover_cream',(.52,.38,.17),.8); Rd=mat('red',COL['red'],.6); Bl=mat('stamp_blue',(.0,.075,.42),.6); Ink=mat('ink',(.02,.02,.025),.6); P=[]
    P.append(box('block',(.15,.21,.012),(0,0,.006),Cr,bev=.002))
    P.append(box('band',(.152,.05,.002),(0,.06,.0125),Rd,bev=0))
    P.append(_text('BÓKATÍÐINDI',.018,(0,.054,.0135),Cr,rot=(0,0,0)))
    for x,m in ((-.035,Rd),(0,Bl),(.035,Rd)): P.append(box('icon',(.025,.002,.06),(x,-.03,.0135),m,bev=0,rot=(math.radians(90),0,0)) if False else box('icon',(.025,.06,.002),(x,-.03,.0135),m,bev=0))
    P.append(box('year',(.06,.012,.002),(0,-.085,.0135),Ink,bev=0))
    P.append(_grip('hand',(-.07,0,.006)))
    return P
def catalogue_open():   # HELD reading pose: the booklet open in a shallow V, cream pages with bold list rows + small red book icons
    Pp=mat('cover_cream',(.52,.38,.17),.8); Rd=mat('red',COL['red'],.6); Ink=mat('ink',(.02,.02,.025),.6); P=[]
    for sd in (-1,1):
        side=[]; cx=sd*.075
        side.append(box('page',(.15,.21,.006),(cx,0,.003),Pp,bev=.002))
        for k in range(5):
            side.append(box('icon',(.018,.024,.002),(cx-.05,.07-k*.037,.0075),Rd,bev=0))
            side.append(box('row',(.08,.006,.002),(cx+.015,.075-k*.037,.0075),Ink,bev=0))
            side.append(box('row2',(.06,.005,.002),(cx+.005,.064-k*.037,.0075),Ink,bev=0))
        piv=bpy.data.objects.new('spine',None); bpy.context.scene.collection.objects.link(piv)
        for o in side: o.parent=piv
        piv.rotation_euler=(0,math.radians(sd*-8),0); bpy.context.view_layer.update()
        for o in side: mw=o.matrix_world.copy(); o.parent=None; o.matrix_world=mw
        bpy.data.objects.remove(piv); P+=side
    P.append(_grip('L',(-.15,0,.003))); P.append(_grip('R',(.15,0,.003)))
    return P
def printed_sheet():   # HELD/PRESS (S10): single fresh printed sheet, slight curl, bold black title + 2 columns + one red ornament
    Pp=mat('newsprint',(.66,.62,.52),.85); Ink=mat('ink',(.02,.02,.025),.6); Rd=mat('red',COL['red'],.6); P=[]
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=10,y_subdivisions=2,size=1); o=bpy.context.active_object; o.name='sheet'
    for v in o.data.vertices: x,y=v.co.x,v.co.y; v.co=(x*.30,y*.42,.02*(2*x)**2)
    o.data.materials.append(Pp); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.002; P.append(o)
    P.append(box('title',(.22,.035,.002),(0,.15,.0045),Ink,bev=0)); P.append(box('orn',(.05,.02,.002),(0,.11,.004),Rd,bev=0))
    for cx in (-.07,.07):
        for k in range(8): P.append(box('col',(.11,.007,.002),(cx,.07-k*.03,.004+.02*(cx/.15)**2),Ink,bev=0))
    P.append(_grip('L',(-.14,0,.01))); P.append(_grip('R',(.14,0,.01)))
    return P
def pmat(name,col,rough=.65,plank=.32,board=3.2,line=.55,weather=.18,axes='XZ',seam_only=False):
    """Planked / seamed surface (sets readers Dec 15: smooth own-built hull read as 'flat untextured box' vs a scan).
    Brick texture on two object axes = plank rows (height `plank`) with butt joints every `board` m; dark seam lines
    (multiply `line`), low-frequency noise weathering (+-weather), fine grain streaks. Rick look: clean, readable lines, no grime."""
    m=bpy.data.materials.get('ob_'+name)
    if m: return m
    m=bpy.data.materials.new('ob_'+name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; Lk=nt.links; p=N['Principled BSDF']
    p.inputs['Roughness'].default_value=rough
    tc=N.new('ShaderNodeTexCoord'); sx=N.new('ShaderNodeSeparateXYZ'); cb=N.new('ShaderNodeCombineXYZ'); Lk.new(tc.outputs['Object'],sx.inputs[0])
    Lk.new(sx.outputs[axes[0]],cb.inputs['X']); Lk.new(sx.outputs[axes[1]],cb.inputs['Y'])
    br=N.new('ShaderNodeTexBrick'); br.offset=.5; br.squash=1
    br.inputs['Color1'].default_value=(1,1,1,1); br.inputs['Color2'].default_value=(.93,.93,.93,1); br.inputs['Mortar'].default_value=(line,line,line,1)
    br.inputs['Scale'].default_value=1; br.inputs['Mortar Size'].default_value=.018; br.inputs['Mortar Smooth'].default_value=.3
    br.inputs['Brick Width'].default_value=board if not seam_only else plank; br.inputs['Row Height'].default_value=plank if not seam_only else 50.
    Lk.new(cb.outputs[0],br.inputs['Vector'])
    nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=.35; nz.inputs['Detail'].default_value=3; Lk.new(tc.outputs['Object'],nz.inputs['Vector'])
    mr=N.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=1-weather; mr.inputs['To Max'].default_value=1+weather*.6; Lk.new(nz.outputs['Fac'],mr.inputs['Value'])
    gr=N.new('ShaderNodeTexWave'); gr.wave_type='BANDS'; gr.bands_direction='X'; gr.inputs['Scale'].default_value=2.5; gr.inputs['Distortion'].default_value=8
    gr.inputs['Detail'].default_value=2; Lk.new(cb.outputs[0],gr.inputs['Vector'])
    gm=N.new('ShaderNodeMapRange'); gm.inputs['To Min'].default_value=.90; gm.inputs['To Max'].default_value=1.; Lk.new(gr.outputs['Fac'],gm.inputs['Value'])
    m1=N.new('ShaderNodeMix'); m1.data_type='RGBA'; m1.blend_type='MULTIPLY'; m1.inputs['Factor'].default_value=1
    m1.inputs[6].default_value=(*col,1); Lk.new(br.outputs['Color'],m1.inputs[7])
    m2=N.new('ShaderNodeVectorMath'); m2.operation='SCALE'; Lk.new(m1.outputs[2],m2.inputs[0]); Lk.new(mr.outputs[0],m2.inputs['Scale'])
    m3=N.new('ShaderNodeVectorMath'); m3.operation='SCALE'; Lk.new(m2.outputs[0],m3.inputs[0]); Lk.new(gm.outputs[0],m3.inputs['Scale'])
    Lk.new(m3.outputs[0],p.inputs['Base Color'])
    bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.25; Lk.new(br.outputs['Fac'],bp.inputs['Height']); Lk.new(bp.outputs['Normal'],p.inputs['Normal'])
    m['alib_col']=list(col); return m
def _railrun(L,B,D,sheer,stern_h,h,t,m,cap,ns=30,xmin=-.5,xmax=.5):
    P=[]
    for i in range(ns):
        u0=.5+xmin+(xmax-xmin)*i/ns; u1=.5+xmin+(xmax-xmin)*(i+1)/ns; u=(u0+u1)/2
        top=D+sheer*D*(2*u-1)**2+(stern_h if u<.18 else stern_h*max(0,(.28-u)/.10) if u<.28 else 0)
        w=_hw(u,B); x=(u-.5)*L; ln=(u1-u0)*L*1.04
        dw=(_hw(u1,B)-_hw(u0,B)); ang=math.atan2(dw,(u1-u0)*L)
        for sd in (-1,1):
            P.append(box('bulwark',(ln,t,h),(x,sd*(w-t/2),top+h/2),m,bev=.01,rot=(0,0,sd*ang)))
            P.append(box('railcap',(ln,t*1.6,.09),(x,sd*(w-t/2),top+h+.045),cap,bev=.015,rot=(0,0,sd*ang)))
    return P
def rick_galleon_v2():   # v2 after sets readers (scan won 8/8 vs v1 'flat untextured box'): planked banded hull, bulwarks + gold rail,
    # carved stern transom with windows + lantern, quarter galleries, gold-framed gun ports, beakhead, mast tops + crow's nest,
    # bellied seamed sails with reef band; rigging stays sparse + thick (Rick T135)
    Ch=pmat('hull_charcoal_pl',(.04,.036,.032),.7,board=5.,weather=.22); Tc=pmat('hull_terracotta_pl',(.62,.155,.06),.65,board=5.,line=.62)
    Gd=mat('trim_gold',(.50,.33,.07),.45,metal=.35); Wd=pmat('wood_pl',(.50,.26,.072),.65,plank=.24,board=5.,line=.70)
    Wk=mat('wood_dark',COL['wood_dark'],.7,.15); Dk=mat('window_dark',(.02,.025,.035),.3)
    Sl=pmat('sail_cream_seam',(.62,.52,.33),.9,plank=.75,line=.78,weather=.10,axes='YZ',seam_only=True)
    Rf=mat('sail_reef',(.50,.40,.24),.9,cloth=True); Rp=mat('rope',(.30,.22,.12),.9); Lm=mat('lantern_glow',(1.,.7,.3),.4); P=[]
    Lm.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.6,.2,1); Lm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=4
    L,B,D=25.,7.,4.2; SH=.12; ST=2.2
    P.append(_hull('hull',L,B,D,sheer=SH,stern_h=ST,mats=[Ch,Tc,Gd,Wd],bands=[.42,.70,.84]))
    P+=_railrun(L,B,D,SH,ST,.85,.14,Tc,Gd,xmin=-.47,xmax=.40)
    for x in (-7.5,-4.5,-1.5,1.5,4.5):
        zz=D*.6; u=x/L+.5; t=math.asin(min(1,(1-zz/D)**(1/1.6))); yy=_hw(u,B)*math.cos(t)
        for sd in (-1,1):
            P.append(box('portframe',(.75,.08,.6),(x,sd*(yy+.01),zz),Gd,bev=.03)); P.append(box('port',(.52,.12,.38),(x,sd*(yy+.03),zz),Dk,bev=.02))
    # stern transom (carved look = layered gold frames), windows, lantern, quarter galleries
    xs=-L/2+.25; zt=D+ST
    P.append(box('transom',(.35,B*.62,ST+1.6),(xs,0,D+(ST+1.6)/2-.3),Tc,bev=.06))
    P.append(box('transom_trim',(.40,B*.66,.18),(xs,0,zt+1.25),Gd,bev=.05)); P.append(box('transom_trim2',(.40,B*.66,.14),(xs,0,D+.15),Gd,bev=.04))
    for y in (-1.2,0,1.2):
        P.append(box('swin_frame',(.42,.85,.85),(xs-.03,y,zt+.35),Gd,bev=.05)); P.append(box('swin',(.46,.6,.6),(xs-.04,y,zt+.35),Dk,bev=.03))
    P.append(cyl('lantern_post',.06,.9,(xs+.3,0,zt+1.8),Wk,verts=8)); P.append(box('lantern',(.35,.35,.5),(xs+.3,0,zt+2.4),Lm,bev=.05))
    P.append(cyl('lantern_cap',.24,.12,(xs+.3,0,zt+2.72),Gd,verts=4))
    for sd in (-1,1):
        w=_hw(.08,B); P.append(box('gallery',(1.6,.7,1.3),(-L/2+1.4,sd*(w+.15),zt+.2),Tc,bev=.08))
        P.append(box('gallery_trim',(1.7,.75,.14),(-L/2+1.4,sd*(w+.15),zt+.9),Gd,bev=.04))
        P.append(box('gallery_win',(1.1,.05,.5),(-L/2+1.4,sd*(w+.51),zt+.25),Dk,bev=.02))
    # beakhead + bowsprit
    bpy.ops.mesh.primitive_cone_add(radius1=.55,radius2=.12,depth=2.2,location=(L/2+.6,0,D*.9),rotation=(0,math.radians(78),0),vertices=12)
    c=bpy.context.active_object; c.data.materials.append(Gd); P.append(c)
    P.append(_stay('bowsprit',(L/2-1,0,D*.95),(L/2+5,0,D+2.3),.24,Wd))
    masts=[(5.5,19,11.5),(-.5,22,13.),(-7.,15,9.)]
    for i,(x,h,yw) in enumerate(masts):
        z0=D; P.append(cyl('mast',.34,h,(x,0,z0+h/2),Wd,verts=16))
        for k,(zf,wf,hf) in enumerate(((.30,1.,.30),(.62,.8,.26),(.88,.55,.14))):
            if i==2 and k==2: continue
            zy=z0+h*zf+h*hf; ww=yw*wf
            P.append(_stay('yard',(x,-ww/2,zy),(x,ww/2,zy),.17,Wd))
            sl=_sail('sail',ww*.95,h*hf*.95,(x+.35,0,zy-h*hf/2),Sl,belly=.20); P.append(sl)
            P.append(box('reef',(.05,ww*.93,.22),(x+.30,0,zy-.35),Rf,bev=.01))
            if k<2:   # top platform at the mast head of this section
                P.append(cyl('top',1.05 if k==0 else .75,.16,(x,0,zy+.35),Wk,verts=20))
        if i==1:   # crow's nest on the main mast
            zc=z0+h*.88+.2; P.append(cyl('nest',.75,.85,(x,0,zc),Wk,verts=20)); P.append(cyl('nest_rim',.80,.12,(x,0,zc+.45),Gd,verts=20))
        top=(x,0,z0+h*.97)
        P.append(_stay('stay',top,(x+5.5 if i<2 else x+6.5,0,D+.4) if i else (L/2+4.5,0,D+2.1),.07,Rp))
        for sd in (-1,1):
            w=_hw(x/L+.5,B)
            P.append(_stay('shroud',(x,0,z0+h*.62),(x-1.,sd*w*.95,D+.9),.07,Rp)); P.append(_stay('shroud',(x,0,z0+h*.62),(x+1.,sd*w*.95,D+.9),.07,Rp))
    P.append(box('flagpole',(.1,.1,2.2),(-L/2+.6,0,zt+2.9),Wd)); P.append(box('flag',(1.5,.04,.85),(-L/2-.2,0,zt+3.6),Tc,bev=.01))
    return P
B={'handcart':handcart,'ridge_tent':ridge_tent,'banner_hanging':banner,'minecart':minecart,'rail_track_4m':rail_track,'picket_fence_2m':picket_fence,'rail_fence_3m':rail_fence,'market_stall':market_stall,'signpost':signpost,'grain_sack':grain_sack,'hay_bale':hay_bale,'type_case':type_case,'paper_reams':paper_reams,'ink_tins':ink_tins,'post_box':post_box,'newspaper_stand':newspaper_stand,'city_bicycle':bicycle_rack_bike,'book_row':book_row,'book_row_b':book_row_b,'book_stack':book_stack,'rick_galleon':rick_galleon,'rick_rowboat':rick_rowboat,'rick_galleon_v2':rick_galleon_v2,'letter_bundle':letter_bundle,'folded_newspaper':folded_newspaper,'held_book_open':held_book_open,'hand_lantern':hand_lantern,'candelabra_bold':candelabra_bold,'catalogue_booklet':catalogue_booklet,'catalogue_open':catalogue_open,'printed_sheet':printed_sheet}
for aid in (IDS or list(B)):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    objs=B[aid](); finish(aid,objs)
    os.makedirs(f'{ROOT}/{aid}',exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath=f'{ROOT}/{aid}/{aid}.blend'); print('built',aid)
