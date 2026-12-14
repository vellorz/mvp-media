"""Own-built Rick-parallel assets where no free asset fits (Rick #22 hand cart, #25 ridge tent, #22/#25 banners,
#23 minecart + rails). blender -b -P ownbuilt.py -- OUTROOT [ids...]
Each id -> OUTROOT/<id>/<id>.blend with one collection ALIB_<id> (base centre at origin, z up, metres).
Rick look: clean bevelled simple parts, saturated golden wood with grain LINES (not scratches), clean canvas."""
import bpy,bmesh,sys,os,math,mathutils
a=sys.argv[sys.argv.index('--')+1:]; ROOT=a[0]; IDS=a[1:]
# Rick colours (linear albedo), tuned in look-dev to hit Rick lit L/C (see blueprints)
COL=dict(wood=(.36,.185,.052),wood_dark=(.17,.078,.028),canvas=(.36,.34,.44),trim=(.004,.09,.27),red=(.52,.028,.018),
         iron=(.045,.05,.055),banner=(.0,.045,.30),gold=(.45,.28,.06),cream=(.55,.48,.36),rail=(.12,.11,.10))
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
    Wd=mat('tie',COL['wood_dark'],.75,.25); Rl=mat('rail',COL['rail'],.35,metal=.8); P=[]
    for i in range(8): P.append(box('tie',(.18,1.2,.1),(-1.75+i*.5,0,.05),Wd))
    for y in (-.36,.36):
        P.append(box('rail_web',(4.0,.03,.1),(0,y,.15),Rl,bev=.004)); P.append(box('rail_head',(4.0,.07,.03),(0,y,.215),Rl,bev=.006))
        P.append(box('rail_foot',(4.0,.11,.02),(0,y,.11),Rl,bev=.004))
    return P
B={'handcart':handcart,'ridge_tent':ridge_tent,'banner_hanging':banner,'minecart':minecart,'rail_track_4m':rail_track}
for aid in (IDS or list(B)):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    objs=B[aid](); finish(aid,objs)
    os.makedirs(f'{ROOT}/{aid}',exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath=f'{ROOT}/{aid}/{aid}.blend'); print('built',aid)
