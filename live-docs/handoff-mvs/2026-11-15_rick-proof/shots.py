import bpy, math, sys, json
from mathutils import Vector
sc=bpy.context.scene; M=bpy.data.materials
C_CHR=bpy.data.collections['CHR']; C_NOFS=bpy.data.collections['NOFS']; C_SET=bpy.data.collections['SET']
def link(o,c):
    for cc in o.users_collection: cc.objects.unlink(o)
    c.objects.link(o); return o
def smooth(o):
    for f in o.data.polygons: f.use_smooth=True
    return o
def setmat(o,m): o.data.materials.clear(); o.data.materials.append(M[m]); return o
def face_mat(name):
    m=bpy.data.materials.new('face_'+name); m.use_nodes=True; m.blend_method='HASHED'
    N=m.node_tree.nodes; L=m.node_tree.links; p=N['Principled BSDF']
    it=N.new('ShaderNodeTexImage'); it.image=bpy.data.images.load(f'/root/proof/tex/{name}.png'); it.interpolation='Cubic'
    L.new(it.outputs['Color'],p.inputs['Base Color']); L.new(it.outputs['Alpha'],p.inputs['Alpha']); p.inputs['Roughness'].default_value=0.6
    return m
# ---------- character ----------
def character(name,loc,rotz,body_m,hat,faces,headR=0.40,bodyH=1.05):
    root=bpy.data.objects.new(name,None); C_CHR.objects.link(root); root.location=loc; root.rotation_euler=(0,0,rotz)
    def add(o,parent):
        o.parent=parent; link(o,C_CHR); return o
    # body (lean pivot at feet)
    pivot=bpy.data.objects.new(name+'_pivot',None); C_CHR.objects.link(pivot); pivot.parent=root; pivot.location=(0,0,0.32)
    bpy.ops.mesh.primitive_cone_add(vertices=32,radius1=0.36,radius2=0.27,depth=bodyH,location=(0,0,0)); b=smooth(bpy.context.object); b.name=name+'_body'
    bv=b.modifiers.new('bv','BEVEL'); bv.width=0.08; bv.segments=4
    setmat(b,body_m); add(b,pivot); b.location=(0,0,bodyH/2)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.335,minor_radius=0.04); bt=smooth(bpy.context.object); setmat(bt,'belt' if body_m=='tunic' else 'scarf'); add(bt,pivot); bt.location=(0,0,bodyH*(0.42 if body_m=='tunic' else 0.93))
    bt.scale=(1,1,1) if body_m=='tunic' else (0.88,0.88,1.6)
    for i in range(3 if body_m=='tunic' else 0):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=10,ring_count=6,radius=0.03); bn=bpy.context.object; setmat(bn,'belt'); add(bn,pivot)
        zz=bodyH*(0.6+i*0.12); rr=0.36-(0.36-0.27)*(zz/bodyH); bn.location=(0,-rr-0.005,zz)
    # legs (ink sticks) + shoes
    for sx in(-1,1):
        bpy.ops.mesh.primitive_cylinder_add(vertices=8,radius=0.028,depth=0.34,location=(0,0,0)); lg=bpy.context.object; setmat(lg,'ink'); add(lg,root); lg.location=(sx*0.13,0,0.17)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=0.08); sh=smooth(bpy.context.object); sh.scale=(1,1.6,0.6); setmat(sh,'ink'); add(sh,root); sh.location=(sx*0.13,-0.05,0.03)
    # neck pivot + head (flattened sphere = disc with real depth)
    neck=bpy.data.objects.new(name+'_neck',None); C_CHR.objects.link(neck); neck.parent=pivot; neck.location=(0,0,bodyH-0.02)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=headR); h=smooth(bpy.context.object); h.name=name+'_head'; h.scale=(1,0.5,0.97)
    setmat(h,'skin'); add(h,neck); h.location=(0,0,headR*0.9)
    # face decals, one plane per expression, shrinkwrapped onto the head front
    fobs={}
    for fn in faces:
        bpy.ops.mesh.primitive_grid_add(x_subdivisions=24,y_subdivisions=24,size=headR*2*1.5); f=bpy.context.object; f.name=f'{name}_f_{fn}'
        for v in f.data.vertices:
            x,y=v.co.x,v.co.y; d2=headR*headR-x*x-y*y
            v.co=(x,-(math.sqrt(d2) if d2>0 else 0.0)-0.012/0.5,y/0.97)
        f.data.materials.append(face_mat(fn)); link(f,C_NOFS); f.parent=h; f.location=(0,0,0)
        fobs[fn]=f
    # hat
    if hat=='cap':
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,radius=headR*0.95); c=smooth(bpy.context.object); c.scale=(1.05,0.6,0.55); setmat(c,'cap_red'); add(c,neck); c.location=(0.03,0.02,headR*1.55); c.rotation_euler=(0,math.radians(-12),0)
        bpy.ops.mesh.primitive_torus_add(major_radius=headR*0.93,minor_radius=0.045,location=(0,0,0)); band=smooth(bpy.context.object); band.scale=(1,0.55,1); setmat(band,'cap_red'); add(band,neck); band.location=(0,0,headR*1.42)
    elif hat=='boater':
        bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=headR*1.35,depth=0.04); br=smooth(bpy.context.object); br.scale=(1,0.62,1); setmat(br,'straw'); add(br,neck); br.location=(0,0,headR*1.62)
        bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=headR*0.8,depth=0.26); cr=smooth(bpy.context.object); cr.scale=(1,0.62,1); setmat(cr,'straw'); add(cr,neck); cr.location=(0,0,headR*1.77)
        bv=cr.modifiers.new('bv','BEVEL'); bv.width=0.02; bv.segments=2
        bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=headR*0.81,depth=0.08); rb=smooth(bpy.context.object); rb.scale=(1,0.62,1); setmat(rb,'ribbon'); add(rb,neck); rb.location=(0,0,headR*1.70)
    # arms: shoulder pivots with ink tube + hand
    arms={}
    for sx in(-1,1):
        sp=bpy.data.objects.new(f'{name}_sh{sx}',None); C_CHR.objects.link(sp); sp.parent=pivot; sp.location=(sx*0.37,-0.05,bodyH*0.80)
        bpy.ops.mesh.primitive_cylinder_add(vertices=8,radius=0.026,depth=0.55); a=bpy.context.object; setmat(a,'ink'); add(a,sp); a.location=(0,0,-0.27)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=0.065); hd=smooth(bpy.context.object); setmat(hd,'skin'); add(hd,sp); hd.location=(0,0,-0.56)
        sp.rotation_euler=(0,sx*math.radians(18),0); arms[sx]=sp
    return dict(root=root,pivot=pivot,neck=neck,head=h,faces=fobs,arms=arms)
def show_face(ch,schedule):
    # schedule: list of (frame, facename)
    for fn,ob in ch['faces'].items():
        ob.hide_render=True; ob.keyframe_insert('hide_render',frame=0)
    for fr,fn in schedule:
        for k,ob in ch['faces'].items():
            ob.hide_render=(k!=fn); ob.keyframe_insert('hide_render',frame=fr)
    for ob in ch['faces'].values():
        if ob.animation_data:
            for fc in ob.animation_data.action.fcurves:
                for k in fc.keyframe_points: k.interpolation='CONSTANT'
def key_rot(ob,fr,rot):
    ob.rotation_euler=[math.radians(r) for r in rot]; ob.keyframe_insert('rotation_euler',frame=fr)
def key_loc(ob,fr,loc):
    ob.location=loc; ob.keyframe_insert('location',frame=fr)
# ---------------- worker (set C) ----------------
OX=120
W=character('worker',(OX-1.15,2.05,1.01),math.radians(35),'tunic','cap',['w_neutral','w_effort','w_impact','w_proud','w_blink'])
mallet_p=W['arms'][1]
# mallet held in right hand (sx=+1 arm), handle + head
bpy.ops.mesh.primitive_cylinder_add(vertices=10,radius=0.035,depth=0.9); mh=bpy.context.object; setmat(mh,'wood_light'); link(mh,C_SET); mh.parent=mallet_p; mh.location=(0,0,-0.95); mh.rotation_euler=(0,0,0)
bpy.ops.mesh.primitive_cylinder_add(vertices=20,radius=0.17,depth=0.42); mhead=smooth(bpy.context.object); setmat(mhead,'wood'); link(mhead,C_SET); mhead.parent=mallet_p; mhead.location=(0,0,-1.42); mhead.rotation_euler=(0,math.pi/2,0)
bv=mhead.modifiers.new('bv','BEVEL'); bv.width=0.03; bv.segments=2
# left arm also on the handle
# swing: right shoulder rotation about X (raise up behind = negative), impact frames 97 and 132 (VO 'hammered' 'mud')
sh=W['arms'][1]; shl=W['arms'][-1]
def swing(t_imp):
    a=t_imp-14; up=t_imp-4
    key_rot(sh,a,(10,18,0)); key_rot(sh,up,(-150,10,0)); key_rot(sh,t_imp,(-40,12,0)); key_rot(sh,t_imp+1,(-46,12,0)); key_rot(sh,t_imp+8,(-30,14,0))
    key_rot(shl,a,(10,-18,0)); key_rot(shl,up,(-140,-5,0)); key_rot(shl,t_imp,(-40,-8,0)); key_rot(shl,t_imp+8,(-30,-12,0))
    # body anticipation lean back then forward
    key_rot(W['pivot'],a,(0,0,0)); key_rot(W['pivot'],up,(8,0,0)); key_rot(W['pivot'],t_imp,(-10,0,0)); key_rot(W['pivot'],t_imp+6,(-4,0,0))
key_rot(sh,80,(10,18,0)); key_rot(shl,80,(10,-18,0))
swing(97); swing(132)
key_rot(sh,150,(15,25,0)); key_rot(W['pivot'],150,(0,0,0))
# head bobble: spring overshoot after each impact
neck=W['neck']
for t in (97,132):
    for i,(dx,dz) in enumerate([(0,0),(-9,4),(6,-3),(-3,1.5),(1,0)]):
        key_rot(neck,t+i*3,(dx,0,dz))
key_rot(neck,145,(0,0,0)); key_rot(neck,150,(4,0,-8))
# hero pile sinks on each hit
hero=bpy.data.objects['heropile']
sc.frame_set(97); hp=mhead.matrix_world.translation.copy(); top=hp.z-0.17
HX,HY=hp.x,hp.y; z0=top-0.80
print('PILE',HX,HY,top)
for t,z in [(80,z0),(96,z0),(98,z0-0.16),(131,z0-0.16),(133,z0-0.32)]: key_loc(hero,t,(HX,HY,z))
show_face(W,[(80,'w_neutral'),(84,'w_effort'),(97,'w_impact'),(101,'w_effort'),(106,'w_blink'),(108,'w_effort'),(132,'w_impact'),(137,'w_neutral'),(141,'w_blink'),(143,'w_proud')])
# ---------------- gondolier (set B) on the gondola ----------------
G=character('gondolier',(1.0,4.0,0.62),math.radians(-12),'shirt','boater',['g_neutral','g_smug','g_laugh','g_blink','g_wink'])
show_face(G,[(150,'g_neutral'),(166,'g_blink'),(168,'g_neutral'),(178,'g_smug'),(190,'g_blink'),(192,'g_smug'),(211,'g_laugh'),(219,'g_wink'),(226,'g_smug')])
# oar
bpy.ops.mesh.primitive_cylinder_add(vertices=10,radius=0.04,depth=3.4); oar=bpy.context.object; setmat(oar,'wood_light'); link(oar,C_SET); oar.parent=G['arms'][1]; oar.location=(0,0.05,-0.4); oar.rotation_euler=(math.radians(25),0,0)
key_rot(G['arms'][1],150,(-30,20,0)); key_rot(G['arms'][1],185,(-20,25,0))
key_rot(G['arms'][-1],150,(-10,-20,0)); key_rot(G['arms'][-1],192,(-10,-20,0)); key_rot(G['arms'][-1],197,(-150,-30,0)); key_rot(G['arms'][-1],210,(-145,-28,0)); key_rot(G['arms'][-1],222,(-20,-20,0))
gn=G['neck']
for t,(dx,dz) in [(150,(0,0)),(178,(-4,6)),(195,(3,-6)),(211,(-14,-8)),(214,(-6,10)),(217,(-14,-8)),(220,(0,8)),(224,(3,-2)),(228,(0,0))]: key_rot(gn,t,(dx,0,dz))
gp=G['pivot']
for t,dx in [(150,0),(211,-8),(214,4),(218,-6),(226,0)]: key_rot(gp,t,(dx,0,0))
# gondola bob
gd=bpy.data.objects['gondola']; gd.rotation_euler=(0,0,math.radians(95)); 
for t in range(140,236,10): key_loc(gd,t,(1.4+(t-140)*0.004,4.5,0.05+0.05*math.sin(t*0.4)))
for t_ in range(140,236,10): key_loc(G['root'],t_,(1.0+(t_-140)*0.004,4.0,0.62+0.05*math.sin(t_*0.4)))
# ---------------- cameras ----------------
def cam(name,lens=32,fstop=4.0):
    cd=bpy.data.cameras.new(name); cd.lens=lens; cd.sensor_width=36; cd.dof.use_dof=True; cd.dof.aperture_fstop=fstop
    co=bpy.data.objects.new(name,cd); sc.collection.objects.link(co)
    tgt=bpy.data.objects.new(name+'_tgt',None); sc.collection.objects.link(tgt)
    c=co.constraints.new('TRACK_TO'); c.target=tgt; c.track_axis='TRACK_NEGATIVE_Z'; c.up_axis='UP_Y'
    cd.dof.focus_object=tgt
    return co,tgt
def path(ob,keys,interp='BEZIER'):
    for fr,loc in keys: key_loc(ob,fr,loc)
# Shot A: church -> plunge into cross-section (f0-94)
CA,TA=cam('camA',30,5.6)
path(CA,[(0,(-7.0,-5.0,1.6)),(36,(-1.0,0.5,3.4)),(46,(-0.6,2.0,0.8)),(56,(-0.4,0.5,-2.2)),(72,(-0.3,-7.0,-1.8)),(94,(0.0,-11.0,-1.2))])
path(TA,[(0,(0,22,12.5)),(36,(0,22,13.0)),(46,(0,14,1.0)),(56,(0,12.55,-3.0)),(72,(0,12.55,-2.2)),(94,(0.0,12.55,-1.6))])
# Shot C: work site (f86-158)
CC,TC=cam('camC',35,1.8)
path(CC,[(86,(HX+0.5,HY-1.2,z0+1.2)),(98,(HX+0.6,HY-1.4,z0+1.25)),(118,(OX+1.6,-1.2,2.0)),(150,(OX+1.4,-1.9,2.2)),(158,(OX+1.3,-2.0,2.25))])
path(TC,[(86,(HX,HY,z0+0.75)),(98,(HX,HY,z0+0.7)),(118,(OX-0.6,2.05,1.8)),(150,(OX-1.0,2.05,2.25)),(158,(OX-1.0,2.05,2.3))])
# Shot B: gondolier -> church reveal (f150-232)
CB,TB=cam('camB',32,4.0)
path(CB,[(150,(1.6,1.0,2.2)),(180,(2.2,-4.5,3.0)),(212,(2.5,-6.0,3.6)),(232,(2.8,-12.0,7.5))])
path(TB,[(150,(1.1,4.0,2.25)),(180,(0.8,12.0,6.5)),(212,(0.8,12.0,7.0)),(232,(0.8,22.0,15.0))])
# Shot D: poster on the wall (f222-300) - poster always whole
RX=-120
CD,TD_=cam('camD',35,4.0)
path(CD,[(222,(RX,0.6,3.55)),(300,(RX+0.08,1.3,3.5))])
path(TD_,[(222,(RX,5.74,3.55)),(300,(RX,5.74,3.0))])
from bpy_extras.object_utils import world_to_camera_view
def solve_match():
    sc.frame_set(222); 
    pdome=Vector((RX-0.9+0.297*1.8,5.74,3.55+1.35-0.469*2.7))
    uv=world_to_camera_view(sc,CD,pdome)
    dome=Vector((0,22.0,18.0))
    for it in range(40):
        sc.frame_set(232); q=world_to_camera_view(sc,CB,dome)
        ex,ey=q.x-uv.x,q.y-uv.y
        if abs(ex)<0.002 and abs(ey)<0.002: break
        TB.location.x+=ex*20; TB.location.z+=ey*20; TB.keyframe_insert('location',frame=232)
    print('MATCH',tuple(uv),tuple(q),tuple(TB.location))
for o in (CA,TA,CB,TB,CC,TC,CD,TD_):
    if o.animation_data:
        for fc in o.animation_data.action.fcurves:
            for k in fc.keyframe_points: k.interpolation='BEZIER'; k.handle_left_type='AUTO_CLAMPED'; k.handle_right_type='AUTO_CLAMPED'
def desc(o):
    out=[o]
    for c in o.children: out+=desc(c)
    return out
for o in desc(bpy.data.objects['gondola'])+desc(G['root']):
    if '_f_' in o.name: continue
    for fr,hd in [(0,True),(149,True),(150,False),(240,False)]:
        o.hide_render=hd; o.keyframe_insert('hide_render',frame=fr)
    for fc in o.animation_data.action.fcurves:
        if fc.data_path=='hide_render':
            for k in fc.keyframe_points: k.interpolation='CONSTANT'
wa=bpy.data.objects['Plane']
for fr,hd in [(0,False),(47,False),(48,True),(150,True),(151,False)]:
    wa.hide_render=hd; wa.keyframe_insert('hide_render',frame=fr)
for fc in wa.animation_data.action.fcurves:
    for k in fc.keyframe_points: k.interpolation='CONSTANT'
solve_match()
# ---------------- render settings ----------------
r=sc.render; r.engine='CYCLES'; r.resolution_x=1440; r.resolution_y=2560; r.resolution_percentage=100
cy=sc.cycles; cy.device='CPU'; cy.samples=16; cy.use_adaptive_sampling=True; cy.adaptive_threshold=0.03; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'
cy.max_bounces=4; cy.diffuse_bounces=2; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.transparent_max_bounces=8; cy.caustics_reflective=False; cy.caustics_refractive=False
cy.blur_glossy=1.0; r.use_persistent_data=True
cy.use_fast_gi=False
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Punchy'
r.film_transparent=False
# Freestyle ink lines
r.use_freestyle=True; r.line_thickness_mode='ABSOLUTE'
vl=sc.view_layers[0]; vl.use_freestyle=True; fs=vl.freestyle_settings; fs.crease_angle=math.radians(140)
ls=fs.linesets[0] if len(fs.linesets) else fs.linesets.new('ink')
ls.select_by_collection=True; ls.collection=bpy.data.collections['NOFS']; ls.collection_negation='EXCLUSIVE'
ls.select_silhouette=True; ls.select_border=True; ls.select_crease=True; ls.select_external_contour=True
ls.linestyle=ls.linestyle or bpy.data.linestyles.new('ink'); lst=ls.linestyle; lst.color=(0.06,0.04,0.03); lst.thickness=3.0
ls2=fs.linesets.new('chr'); ls2.select_by_collection=True; ls2.collection=C_CHR; ls2.select_silhouette=True; ls2.select_border=True; ls2.select_crease=False; ls2.select_external_contour=True
ls2.linestyle=bpy.data.linestyles.new('chrline'); ls2.linestyle.color=(0.04,0.03,0.02); ls2.linestyle.thickness=7.0
# compositor: bloom + warm/cool balance + lifted blacks + vignette
sc.use_nodes=True; nt=sc.node_tree; N=nt.nodes; L=nt.links
for n in list(N): N.remove(n)
rl=N.new('CompositorNodeRLayers'); comp=N.new('CompositorNodeComposite')
gl=N.new('CompositorNodeGlare'); gl.glare_type='FOG_GLOW'; gl.threshold=0.8; gl.size=8; gl.mix=-0.75; gl.quality='MEDIUM'
cb=N.new('CompositorNodeColorBalance'); cb.correction_method='LIFT_GAMMA_GAIN'; cb.lift=(1.04,1.03,1.08); cb.gamma=(1.0,1.0,0.98); cb.gain=(1.03,1.0,0.95)
el=N.new('CompositorNodeEllipseMask'); el.width=0.95; el.height=0.85
bl=N.new('CompositorNodeBlur'); bl.filter_type='FAST_GAUSS'; bl.use_relative=True; bl.factor_x=0.25; bl.factor_y=0.25; bl.size_x=300; bl.size_y=300
mr=N.new('CompositorNodeMapRange'); mr.inputs['To Min'].default_value=0.72; mr.inputs['To Max'].default_value=1.0
mul=N.new('CompositorNodeMixRGB'); mul.blend_type='MULTIPLY'; mul.inputs[0].default_value=1
L.new(rl.outputs['Image'],gl.inputs['Image']); L.new(gl.outputs['Image'],cb.inputs['Image'])
L.new(el.outputs['Mask'],bl.inputs['Image']); L.new(bl.outputs['Image'],mr.inputs['Value'])
L.new(cb.outputs['Image'],comp.inputs['Image'])
r.image_settings.file_format='PNG'; r.image_settings.color_depth='8'; r.image_settings.compression=30
bpy.ops.wm.save_as_mainfile(filepath='/root/proof/blend/proof.blend')
print('SHOTS_OK')
# ---- ink lines: camera-only inverted-hull duplicates built with geometry nodes ----
r.use_freestyle=False
hm=bpy.data.materials.new('hull'); hm.use_nodes=True; N=hm.node_tree.nodes; L=hm.node_tree.links
for n in list(N): N.remove(n)
geo=N.new('ShaderNodeNewGeometry'); tr=N.new('ShaderNodeBsdfTransparent'); em=N.new('ShaderNodeEmission'); em.inputs['Color'].default_value=(0.035,0.025,0.02,1)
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
C_HULL=bpy.data.collections.new('HULL'); sc.collection.children.link(C_HULL)
skip=('poster','water','sec_','far','cl')
n_=0
for o in list(bpy.data.objects):
    if o.type!='MESH' or o.name.startswith(skip) or 'NOFS' in [c.name for c in o.users_collection]: continue
    if o.name.startswith(('rib','dwin','win','pal','peb')) and o.dimensions.length<3: continue
    sz=max(o.dimensions); chr_='CHR' in [c.name for c in o.users_collection]
    t_=(0.02 if chr_ else min(0.05,0.010+0.006*math.sqrt(sz)))
    h=o.copy(); h.name=o.name+'_ink'; C_HULL.objects.link(h); h.parent=o; h.matrix_parent_inverse.identity(); h.location=(0,0,0); h.rotation_euler=(0,0,0); h.scale=(1,1,1)
    if h.animation_data: h.animation_data_clear()
    if o.animation_data and o.animation_data.action:
        hfc=[fc for fc in o.animation_data.action.fcurves if fc.data_path=='hide_render']
        for fc in hfc:
            for k in fc.keyframe_points:
                h.hide_render=bool(k.co[1]); h.keyframe_insert('hide_render',frame=int(k.co[0]))
        if h.animation_data:
            for fc in h.animation_data.action.fcurves:
                for k in fc.keyframe_points: k.interpolation='CONSTANT'
    h.hide_render=False
    gm=h.modifiers.new('hull','NODES'); gm.node_group=ng
    s_=max(o.matrix_world.to_scale()) or 1
    gm[ng.interface.items_tree['T'].identifier]=t_/s_
    h.visible_shadow=False; h.visible_diffuse=False; h.visible_glossy=False; h.visible_transmission=False; h.visible_volume_scatter=False
    n_+=1
gl.quality='LOW'
bpy.ops.wm.save_as_mainfile(filepath='/root/proof/blend/proof.blend')
print('HULL_OK',n_)
