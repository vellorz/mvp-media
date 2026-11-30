# London Antigravity restyle v1 (style frames). Applies on top of ldn3.blend.
import bpy, sys, os, math
from mathutils import Vector
sc=bpy.context.scene; O=bpy.data.objects; vl=bpy.context.view_layer
ST=os.environ.get('NXST','/root/ldn/style')
NIGHT=('S01','S02','S03','S04','S05','S06','S07')
DUSK=('S16','S17','S18')
RIM=NIGHT+DUSK                      # rule 433: pale sticker rim in dark/busy beats
# ---------- 1. reflective hero surface (420): rain-wet paving / deck, puddles roughness 0.06
def wet(mname,scale=0.6,thr=0.52,dark=0.7):
    m=bpy.data.materials.get(mname)
    if not m: return
    nt=m.node_tree; N=nt.nodes; L=nt.links
    b=[n for n in N if n.type=='BSDF_PRINCIPLED'][0]
    tc=N.new('ShaderNodeTexCoord'); nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=scale; nz.inputs['Detail'].default_value=3
    L.new(tc.outputs['Object'],nz.inputs['Vector'])
    cr=N.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=thr; cr.color_ramp.elements[1].position=thr+0.04
    L.new(nz.outputs['Fac'],cr.inputs['Fac'])
    # roughness: 0.08 (r3: hero range 0.08-0.22) in puddles
    old=b.inputs['Roughness'].links[0].from_socket if b.inputs['Roughness'].links else None
    mx=N.new('ShaderNodeMix'); mx.data_type='FLOAT'
    if old: L.new(old,mx.inputs[2])
    else: mx.inputs[2].default_value=b.inputs['Roughness'].default_value
    mx.inputs[3].default_value=0.08; L.new(cr.outputs['Color'],mx.inputs[0]); L.new(mx.outputs[0],b.inputs['Roughness'])
    # wet darkening of base colour in puddles
    bc=b.inputs['Base Color']
    if bc.links:
        src=bc.links[0].from_socket
        mc=N.new('ShaderNodeMix'); mc.data_type='RGBA'; mc.blend_type='MULTIPLY'
        L.new(cr.outputs['Color'],mc.inputs[0]); L.new(src,mc.inputs[6]); mc.inputs[7].default_value=(dark,dark,dark*1.03,1)
        L.new(mc.outputs[2],bc)
    b.inputs['Specular IOR Level'].default_value=0.5
for mn in ('pavN','roadN','stonesq','dockb'): wet(mn)
# ---------- 2. nocturnal indigo-amber rig (recipe 2.3) for 1942 night beats
def pt(name,loc,energy,col,rad=0.15,shadow=True):
    d=bpy.data.lights.new(name,'POINT'); d.energy=energy; d.color=col; d.shadow_soft_size=rad
    d.use_shadow=shadow
    o=bpy.data.objects.new(name,d); sc.collection.objects.link(o); o.location=loc; return o
AMBER=(1.0,0.56,0.24)
pt('NX_deck_lantern',(0.4,-0.9,1.7),320,AMBER)
pt('NX_deck_face',(-0.7,-1.6,1.6),140,(0.85,0.9,1.0),0.6,False)
pt('NX_savoy_face',(300.0,-1.8,1.7),70,(1.0,0.85,0.7),0.6,False)
for n,k in (('D_fill',0.35),('D_lampL',0.6),('D_moon',0.7)):
    O[n].data.energy*=k
# night sky: zenith-to-horizon indigo gradient + sparse stars (rows 1, 4; tone 414)
skm=bpy.data.materials['sky_blackout']; nt_=skm.node_tree; Nn=nt_.nodes; Ll=nt_.links
outn=[x for x in Nn if x.type=='OUTPUT_MATERIAL'][0]
tc_=Nn.new('ShaderNodeTexCoord'); sep=Nn.new('ShaderNodeSeparateXYZ'); Ll.new(tc_.outputs['Generated'],sep.inputs[0])
ramp=Nn.new('ShaderNodeValToRGB'); Ll.new(sep.outputs['Z'],ramp.inputs[0])
el=ramp.color_ramp.elements; el[0].position=0.0; el[0].color=(0.16,0.10,0.22,1); el[1].position=0.55; el[1].color=(0.006,0.010,0.045,1)
e2=el.new(0.12); e2.color=(0.045,0.05,0.14,1)
vor=Nn.new('ShaderNodeTexVoronoi'); vor.inputs['Scale'].default_value=180; Ll.new(tc_.outputs['Generated'],vor.inputs['Vector'])
st=Nn.new('ShaderNodeMapRange'); st.inputs['From Min'].default_value=0.0; st.inputs['From Max'].default_value=0.035; st.inputs['To Min'].default_value=1.6; st.inputs['To Max'].default_value=0.0; st.clamp=True
Ll.new(vor.outputs['Distance'],st.inputs['Value'])
hz=Nn.new('ShaderNodeMath'); hz.operation='GREATER_THAN'; hz.inputs[1].default_value=0.2; Ll.new(sep.outputs['Z'],hz.inputs[0])
stm=Nn.new('ShaderNodeMath'); stm.operation='MULTIPLY'; Ll.new(st.outputs[0],stm.inputs[0]); Ll.new(hz.outputs[0],stm.inputs[1])
add=Nn.new('ShaderNodeMix'); add.data_type='RGBA'; add.blend_type='ADD'; Ll.new(stm.outputs[0],add.inputs[0]); Ll.new(ramp.outputs[0],add.inputs[6]); add.inputs[7].default_value=(0.9,0.9,1.0,1)
em=Nn.new('ShaderNodeEmission'); Ll.new(add.outputs[2],em.inputs[0]); Ll.new(em.outputs[0],outn.inputs['Surface'])
# ---------- 3. 3D number props (403/424): years stand as extruded numerals in the snow
FONT=bpy.data.fonts.load(os.path.join(ST,'Montserrat.ttf'))
num=bpy.data.materials.new('NX_num'); num.use_nodes=True
bn=num.node_tree.nodes['Principled BSDF']; bn.inputs['Base Color'].default_value=(0.98,0.80,0.32,1); bn.inputs['Roughness'].default_value=0.3; bn.inputs['Emission Color'].default_value=(0.98,0.80,0.32,1); bn.inputs['Emission Strength'].default_value=0.45
ink=bpy.data.materials.new('NX_ink'); ink.use_nodes=True
_N=ink.node_tree.nodes; _L=ink.node_tree.links
for _n in list(_N): _N.remove(_n)
_g=_N.new('ShaderNodeNewGeometry'); _e=_N.new('ShaderNodeEmission'); _e.inputs[0].default_value=(0.010,0.006,0.009,1)
_t=_N.new('ShaderNodeBsdfTransparent'); _m=_N.new('ShaderNodeMixShader'); _o=_N.new('ShaderNodeOutputMaterial')
_L.new(_g.outputs['Backfacing'],_m.inputs[0]); _L.new(_e.outputs[0],_m.inputs[1]); _L.new(_t.outputs[0],_m.inputs[2]); _L.new(_m.outputs[0],_o.inputs[0])
for i in range(12):
    s=O.get(f'Y_sign{i}');
    if not s: continue
    yr=[n.image.name for m in s.data.materials for n in m.node_tree.nodes if n.type=='TEX_IMAGE' and n.image][0][2:6]
    cu=bpy.data.curves.new(f'NX_yr{i}','FONT'); cu.body=yr; cu.font=FONT; cu.size=4.0; cu.extrude=0.45; cu.bevel_depth=0.025; cu.align_x='CENTER'
    o=bpy.data.objects.new(f'NX_yr{i}',cu); sc.collection.objects.link(o)
    o.location=(s.location.x,s.location.y,0.0); o.rotation_euler=(math.radians(90),0,math.radians(-4+ (i%3)*4))
    o.data.materials.append(num); o.data.materials.append(ink)
    so=o.modifiers.new('ink','SOLIDIFY'); so.thickness=0.045; so.offset=1; so.use_flip_normals=True; so.material_offset=1
    s.hide_render=True; s.hide_viewport=True
    for nm in (f'Y_sp{i}',f'Y_sp{i}_ink'):
        if O.get(nm): O[nm].hide_render=True
# ---------- 4. FX cards (402/422): flat inked sprites
def fxcard(name,img,size,frames):
    im=bpy.data.images.load(img); m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links
    for n in list(N): N.remove(n)
    t=N.new('ShaderNodeTexImage'); t.image=im; e=N.new('ShaderNodeEmission'); tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); out=N.new('ShaderNodeOutputMaterial')
    L.new(t.outputs['Color'],e.inputs['Color']); e.inputs['Strength'].default_value=1.0
    L.new(t.outputs['Alpha'],mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(e.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],out.inputs[0])
    m.blend_method='CLIP' if hasattr(m,'blend_method') else None
    bpy.ops.mesh.primitive_plane_add(size=size); o=bpy.context.active_object; o.name=name; o.data.materials.append(m)
    o.rotation_euler=(math.radians(90),0,0); o.visible_shadow=False
    o.hide_render=True; o.keyframe_insert('hide_render',frame=0)
    for a,b in frames:
        o.hide_render=False; o.keyframe_insert('hide_render',frame=a); o.hide_render=True; o.keyframe_insert('hide_render',frame=b)
    c=o.constraints.new('LOCKED_TRACK'); c.track_axis='TRACK_Z'; c.lock_axis='LOCK_Y'
    return o,c
saw,sc_c=fxcard('NX_fx_sawdust',ST+'/fx_sawdust.png',1.0,[(986,1004),(1012,1030)])
sc_c.target=O['cam_S10']
_tr=O['W_fell_base'] if O.get('W_fell_base') else None
for _f in range(984,1032):
    sc.frame_set(_f); p=O['W_saw'].matrix_world.translation.copy()
    saw.location=(p.x,p.y-0.35,p.z-0.05); saw.keyframe_insert('location',frame=_f)
spark,sp_c=fxcard('NX_fx_spark',ST+'/fx_spark.png',2.4,[(1718,1730)])
sp_c.target=O['cam_S17']
# ---------- 5. in-shot relight (400): tree lights ramp over 18 f instead of a one-frame switch
for n in [o.name for o in O if o.name.startswith('T_relight')]:
    d=O[n].data; ad=d.animation_data
    if ad and ad.action:
        for fc in ad.action.fcurves:
            for k in list(fc.keyframe_points):
                if int(k.co[0])==1718: k.co[0]=1734
        d.energy=0; d.keyframe_insert('energy',frame=1716)
# ---------- 6. character matte: asymmetric contour (434f: lit 4-8 px / shadow 8-20 px @1080) + pale sticker rim (433, recipe 1.2)
# pass_index 7 = key light on the LEFT (shadow side right), 8 = key on the RIGHT; set per character in shot_setup
CHRMESH={}
for lc in vl.layer_collection.children:
    if lc.name.startswith('CHR_'):
        for ob in lc.collection.all_objects:
            if not any(k in ob.name for k in ('_shadow','_tree','snow','_fx','_saw','_book','T42','_str','_tag')):
                ob.pass_index=7; CHRMESH.setdefault(lc.name[4:],[]).append(ob)
vl.use_pass_object_index=True
nt=sc.node_tree; N=nt.nodes; L=nt.links
comp=N['Composite']; src=comp.inputs['Image'].links[0].from_socket
rl=N['Render Layers']
def _n(t,**kw):
    x=N.new(t)
    for k,v in kw.items(): setattr(x,k,v)
    return x
def _max(a_,b_):
    m=_n('CompositorNodeMath',operation='MAXIMUM'); L.new(a_,m.inputs[0]); L.new(b_,m.inputs[1]); return m.outputs[0]
idL=_n('CompositorNodeIDMask',index=7,use_antialiasing=True); L.new(rl.outputs['IndexOB'],idL.inputs[0])
idR=_n('CompositorNodeIDMask',index=8,use_antialiasing=True); L.new(rl.outputs['IndexOB'],idR.inputs[0])
tL=_n('CompositorNodeTranslate',name='NX_tL'); L.new(idL.outputs[0],tL.inputs[0])
tR=_n('CompositorNodeTranslate',name='NX_tR'); L.new(idR.outputs[0],tR.inputs[0])
mask=_max(idL.outputs[0],idR.outputs[0]); sh=_max(tL.outputs[0],tR.outputs[0])
for _k in (1,2):   # r3: intermediate offsets so the shadow-side ink stays joined to thin limbs (one far offset split legs in two)
    _a=_n('CompositorNodeTranslate',name=f'NX_tL{_k}'); L.new(idL.outputs[0],_a.inputs[0]); _b=_n('CompositorNodeTranslate',name=f'NX_tR{_k}'); L.new(idR.outputs[0],_b.inputs[0])
    sh=_max(sh,_max(_a.outputs[0],_b.outputs[0]))
ring=_n('CompositorNodeDilateErode',mode='DISTANCE',name='NX_ring',distance=3); L.new(mask,ring.inputs[0])   # r3: uniform ink ring (lit side 4-8 px @1080 incl. the card's own line; limbs read as 12-15 px noodle tubes)
inkU=_max(ring.outputs[0],sh)
cres=_n('CompositorNodeMath',operation='SUBTRACT',use_clamp=True); L.new(inkU,cres.inputs[0]); L.new(mask,cres.inputs[1])
cfac=_n('CompositorNodeMath',operation='MULTIPLY',name='NX_inkfac'); cfac.inputs[1].default_value=1.0; L.new(cres.outputs[0],cfac.inputs[0])
inkmix=_n('CompositorNodeMixRGB'); L.new(cfac.outputs[0],inkmix.inputs[0]); L.new(src,inkmix.inputs[1]); inkmix.inputs[2].default_value=(0.027,0.012,0.036,1)   # plum ink (46,28,54) linear
union=inkU
dil=_n('CompositorNodeDilateErode',mode='DISTANCE',name='NX_dil',distance=4); L.new(union,dil.inputs[0])
sub=_n('CompositorNodeMath',operation='SUBTRACT',use_clamp=True); L.new(dil.outputs[0],sub.inputs[0]); L.new(union,sub.inputs[1])
fac=_n('CompositorNodeMath',operation='MULTIPLY',name='NX_rimfac'); fac.inputs[1].default_value=0.0; L.new(sub.outputs[0],fac.inputs[0])
mix=_n('CompositorNodeMixRGB',blend_type='SCREEN'); L.new(fac.outputs[0],mix.inputs[0]); L.new(inkmix.outputs[0],mix.inputs[1]); mix.inputs[2].default_value=(0.96,0.94,0.91,1)
L.new(mix.outputs[0],comp.inputs['Image'])
INKD=float(os.environ.get('NXINKD','12'))
RINGD=float(os.environ.get('NXRING','2.0'))   # px at 1080   # shadow-side extra ink in px at 1080
def set_keys(n,cam):
    from bpy_extras.object_utils import world_to_camera_view as w2c
    KEY={'S02':'NX_deck_lantern','S05':'H_doorL','S18':'M_light','S14':'R_lampL','S01':'NX_deck_lantern','S03':'NX_deck_lantern','S04':'NX_deck_lantern'}
    for ob in CHRMESH.get(n,[]):
        r=ob
        while r.parent: r=r.parent
        wp=r.matrix_world.translation+Vector((0,0,1.2))
        if n in KEY: lp=O[KEY[n]].matrix_world.translation
        elif n in NIGHT: lp=wp+Vector((-3,-3,4))
        else: lp=wp+(O['sun'].matrix_world.to_3x3()@Vector((0,0,1)))*8
        ob.pass_index=7 if w2c(sc,cam,lp).x<w2c(sc,cam,wp).x else 8
        ob['nx_lit']=1.0 if ob.pass_index==7 else -1.0
    px=INKD*sc.render.resolution_x*sc.render.resolution_percentage/100/1080
    N['NX_ring'].distance=max(1,round(RINGD*sc.render.resolution_x*sc.render.resolution_percentage/100/1080))
    N['NX_tL'].inputs['X'].default_value=px; N['NX_tL'].inputs['Y'].default_value=-0.3*px
    N['NX_tR'].inputs['X'].default_value=-px; N['NX_tR'].inputs['Y'].default_value=-0.3*px
    for _k in (1,2):
        if f'NX_tL{_k}' in N:
            N[f'NX_tL{_k}'].inputs['X'].default_value=px*_k/3; N[f'NX_tL{_k}'].inputs['Y'].default_value=-0.3*px*_k/3
            N[f'NX_tR{_k}'].inputs['X'].default_value=-px*_k/3; N[f'NX_tR{_k}'].inputs['Y'].default_value=-0.3*px*_k/3
# ---------- 6b. torso cylinder shading 10-15 % (411a): body cards darken toward the shadow side (object attr nx_lit: +1 key left, -1 key right)
def torso_shade(m,K=0.16,pw=1.3):
    if m.get('nx_shade'): return
    m['nx_shade']=1; nt_=m.node_tree; N_=nt_.nodes; L_=nt_.links
    img=[x for x in N_ if x.type=='TEX_IMAGE'][0]; b=[x for x in N_ if x.type=='BSDF_PRINCIPLED'][0]
    uv=N_.new('ShaderNodeTexCoord'); sp=N_.new('ShaderNodeSeparateXYZ'); L_.new(uv.outputs['UV'],sp.inputs[0])
    at=N_.new('ShaderNodeAttribute'); at.attribute_type='OBJECT'; at.attribute_name='nx_lit'
    a=N_.new('ShaderNodeMapRange'); a.inputs['From Min'].default_value=-1; a.inputs['From Max'].default_value=1; L_.new(at.outputs['Fac'],a.inputs['Value'])
    ur=N_.new('ShaderNodeMapRange'); ur.inputs['From Min'].default_value=0.3; ur.inputs['From Max'].default_value=0.7; ur.clamp=True; L_.new(sp.outputs['X'],ur.inputs['Value'])
    # u2 = a*u + (1-a)*(1-u)
    mx=N_.new('ShaderNodeMix'); mx.data_type='FLOAT'; L_.new(a.outputs[0],mx.inputs[0]); L_.new(ur.outputs[0],mx.inputs[3])
    inv=N_.new('ShaderNodeMath'); inv.operation='SUBTRACT'; inv.inputs[0].default_value=1.0; L_.new(ur.outputs[0],inv.inputs[1]); L_.new(inv.outputs[0],mx.inputs[2])
    pwn=N_.new('ShaderNodeMath'); pwn.operation='POWER'; pwn.inputs[1].default_value=pw; L_.new(mx.outputs[0],pwn.inputs[0])
    sh=N_.new('ShaderNodeMapRange'); sh.inputs['To Min'].default_value=1.0; sh.inputs['To Max'].default_value=1.0-K; L_.new(pwn.outputs[0],sh.inputs['Value'])
    cm=N_.new('ShaderNodeMix'); cm.data_type='RGBA'; cm.blend_type='MULTIPLY'; cm.inputs[0].default_value=1.0
    L_.new(img.outputs['Color'],cm.inputs[6]); cxyz=N_.new('ShaderNodeCombineXYZ')
    for i in range(3): L_.new(sh.outputs[0],cxyz.inputs[i])
    L_.new(cxyz.outputs[0],cm.inputs[7])
    for k in ('Base Color','Emission Color'): L_.new(cm.outputs[2],b.inputs[k])
for m in bpy.data.materials:
    if m.node_tree and (m.name.endswith(('_btop','_body')) or '_blegs' in m.name) and any(x.type=='TEX_IMAGE' for x in m.node_tree.nodes): torso_shade(m)
# ---------- 7. one directional shadow system (410/429): shared-rig dshadow twins (Stockholm piece), blob off
sys.path.insert(0,ST+'/lib'); import importlib, lib as _L; importlib.reload(_L); import dshadow as DS
SUN=O['sun']
# sun 45 deg elevation from camera-left so silhouettes fall to the side (Stockholm lesson: low sun hides them)
SUN.rotation_euler=(math.radians(45),0,math.radians(-60))
if SUN.data.animation_data: SUN.data.animation_data_clear()
T_SUN=DS.sun_target(SUN)
SRC={'S02':'NX_deck_lantern','S05':'H_doorL','S18':'M_light'}
BLOB=('S16','S03','S07')     # 429: dusk/night with no visible source keeps the blob
for lc in vl.layer_collection.children:
    if not lc.name.startswith('CHR_'): continue
    shot=lc.name[4:]
    for ob in list(lc.collection.all_objects):
        if ob.name.endswith('_shadow') or not ob.name.startswith(shot+'_'): continue
        inst=ob.name; sh=O.get(inst+'_shadow')
        if not sh or ob.parent is not None and ob.parent.name.startswith(inst): continue
        ch={'root':ob,'inst':inst,'shot':shot,'shadow':sh}
        if shot in BLOB: continue
        tgt=T_SUN if shot not in SRC and shot not in NIGHT else DS.lamp_target(O[SRC.get(shot,'NX_deck_lantern')],name='SHT_'+inst)
        DS.attach(ch,tgt)
# ---------- 8. foreground bokeh shot (401/434): S18 through a near garland of warm bulbs, f/2.0 on the vendor
gm=bpy.data.materials.new('NX_bulb'); gm.use_nodes=True; gb=gm.node_tree.nodes['Principled BSDF']; gb.inputs['Emission Color'].default_value=(1.0,0.78,0.42,1); gb.inputs['Emission Strength'].default_value=12
cam18=O['cam_S18']
for i in range(7):
    t=(i-3)/3.0
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.028,segments=16,ring_count=8); b_=bpy.context.active_object; b_.name=f'NX_fgbulb{i}'
    b_.data.materials.append(gm); b_.parent=cam18; b_.location=(t*0.36,0.22-0.10*(1-t*t),-0.75); b_.visible_shadow=False
    b_.hide_render=True; b_.keyframe_insert('hide_render',frame=0); b_.hide_render=False; b_.keyframe_insert('hide_render',frame=1736); b_.hide_render=True; b_.keyframe_insert('hide_render',frame=1799)
cam18.data.dof.use_dof=True; cam18.data.dof.focus_object=O['S18_vendor']; cam18.data.dof.aperture_fstop=2.0; cam18.data.dof.aperture_blades=7
def shot_setup(n):
    bg=sc.world.node_tree.nodes['Background']
    if n in NIGHT: bg.inputs[0].default_value=(0.012,0.020,0.060,1); bg.inputs[1].default_value=1.0
    elif n in DUSK: bg.inputs[0].default_value=(0.10,0.09,0.20,1); bg.inputs[1].default_value=0.8
    else: bg.inputs[0].default_value=(0.41,0.45,0.54,1); bg.inputs[1].default_value=0.32
    SUN.data.energy=6.0 if n not in NIGHT+DUSK else 0.3
    mixn=N['Mix']
    if n in NIGHT: mixn.inputs[2].default_value=(0.03,0.04,0.10,1)
    elif n in DUSK: mixn.inputs[2].default_value=(0.22,0.20,0.34,1)
    else: mixn.inputs[2].default_value=(0.62,0.68,0.78,1)
    N['NX_rimfac'].inputs[1].default_value=0.30 if n in RIM else 0.0
    mix.inputs[2].default_value=(0.90,0.92,1.0,1) if n in NIGHT else (0.98,0.93,0.86,1)   # 433: #f5f0e8 class, tinted by the scene (moon blue at night, warm at dusk)
    set_keys(n,O['cam_'+n])
    N['NX_dil'].distance=max(2,round(4*sc.render.resolution_percentage/100*1440/1080))
# ---------- 9. surface detail (399/413/434 row 8): fine texture layer on set materials so lap_var_1080 reaches the PBR gate
def detail(mname,scale=40.0,amp=0.22,bump=0.25,wave=False):
    m=bpy.data.materials.get(mname)
    if not m or m.get('nx_detail'): return
    m['nx_detail']=1; nt=m.node_tree; N_=nt.nodes; L_=nt.links
    b=[n for n in N_ if n.type=='BSDF_PRINCIPLED'][0]
    tc=N_.new('ShaderNodeNewGeometry')
    if wave:
        t=N_.new('ShaderNodeTexWave'); t.wave_type='BANDS'; t.bands_direction='Z'; t.inputs['Scale'].default_value=scale; t.inputs['Distortion'].default_value=6; t.inputs['Detail'].default_value=4
    else:
        t=N_.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=scale; t.inputs['Detail'].default_value=8; t.inputs['Roughness'].default_value=0.7
    L_.new(tc.outputs['Position'],t.inputs['Vector'])
    mr=N_.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=0.3; mr.inputs['From Max'].default_value=0.7; mr.inputs['To Min'].default_value=1-amp; mr.inputs['To Max'].default_value=1+amp*0.6
    L_.new(t.outputs['Fac'],mr.inputs['Value'])
    bc=b.inputs['Base Color']; mm=N_.new('ShaderNodeMix'); mm.data_type='RGBA'; mm.blend_type='MULTIPLY'; mm.inputs[0].default_value=1.0
    if bc.links: L_.new(bc.links[0].from_socket,mm.inputs[6])
    else: mm.inputs[6].default_value=bc.default_value[:]
    cv=N_.new('ShaderNodeCombineXYZ'); L_.new(mr.outputs[0],cv.inputs[0]); L_.new(mr.outputs[0],cv.inputs[1]); L_.new(mr.outputs[0],cv.inputs[2])
    L_.new(cv.outputs[0],mm.inputs[7]); L_.new(mm.outputs[2],bc)
    if bump>0:
        bp=N_.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=0.02
        L_.new(t.outputs['Fac'],bp.inputs['Height'])
        if b.inputs['Normal'].links: L_.new(b.inputs['Normal'].links[0].from_socket,bp.inputs['Normal'])
        L_.new(bp.outputs['Normal'],b.inputs['Normal'])
DAMP=float(os.environ.get('NXDAMP','1.8'))
DETAIL={'needlesm':dict(scale=2.2,amp=0.32,bump=0.5,wave=True),'needlesNm':dict(scale=2.2,amp=0.32,bump=0.5,wave=True),
 'snowm':dict(scale=7,amp=0.10,bump=0.6),'barkm':dict(scale=9,amp=0.3,bump=0.6,wave=True),'stonesq':dict(scale=12,amp=0.22,bump=0.4),
 'pavN':dict(scale=12,amp=0.22,bump=0.4),'roadN':dict(scale=14,amp=0.22,bump=0.4),'dockb':dict(scale=10,amp=0.18,bump=0.4),
 'granite':dict(scale=10,amp=0.2,bump=0.4),'colstone':dict(scale=10,amp=0.2,bump=0.4),'cornice':dict(scale=10,amp=0.18,bump=0.3),
 'crate':dict(scale=8,amp=0.2,bump=0.4,wave=True),'dwood':dict(scale=8,amp=0.2,bump=0.4,wave=True),'stallbm':dict(scale=8,amp=0.2,bump=0.4,wave=True),
 'pile':dict(scale=8,amp=0.2,bump=0.4,wave=True),'roof110':dict(scale=12,amp=0.2,bump=0.3),'roof60':dict(scale=12,amp=0.2,bump=0.3),
 'cabin':dict(scale=10,amp=0.18,bump=0.3),'hull':dict(scale=8,amp=0.15,bump=0.3),'floorr':dict(scale=10,amp=0.2,bump=0.4,wave=True),
 'wallr':dict(scale=10,amp=0.15,bump=0.2),'warehouse':dict(scale=10,amp=0.18,bump=0.3),'stallroof':dict(scale=10,amp=0.18,bump=0.3),'ctr':dict(scale=8,amp=0.2,bump=0.4,wave=True),
 'canopy':dict(scale=10,amp=0.12,bump=0.2),'hotel':dict(scale=10,amp=0.18,bump=0.3),'shiphull':dict(scale=8,amp=0.15,bump=0.3),'watd':dict(scale=6,amp=0.15,bump=0.3)}
for _m in bpy.data.materials:
    if _m.name.endswith('_wall') or _m.name.startswith(('facLN','facLD','facO')): DETAIL[_m.name]=dict(scale=10,amp=0.18,bump=0.3)
for mn,kw in DETAIL.items(): kw=dict(kw); kw['amp']=min(0.45,kw['amp']*DAMP); kw['bump']=kw['bump']*1.5; detail(mn,**kw)
# ---------- 10. saturated sky gradients (row 4: zenith-to-horizon hue/luma shift, no flat pale sky); clouds from the painted image stay
def skygrad(mname,zen,hor,mid=None,cloud=(0.80,0.95)):
    m=bpy.data.materials[mname]; nt=m.node_tree; N_=nt.nodes; L_=nt.links
    if m.get('nx_grad'): return
    m['nx_grad']=1
    img=[n for n in N_ if n.type=='TEX_IMAGE'][0]; b=[n for n in N_ if n.type=='BSDF_PRINCIPLED'][0]
    tc=N_.new('ShaderNodeTexCoord'); sp=N_.new('ShaderNodeSeparateXYZ'); L_.new(tc.outputs['Generated'],sp.inputs[0])
    rp=N_.new('ShaderNodeValToRGB'); L_.new(sp.outputs['Z'],rp.inputs[0]); el=rp.color_ramp.elements
    el[0].position=0.0; el[0].color=hor+(1,); el[1].position=0.6; el[1].color=zen+(1,)
    if mid: e=el.new(0.18); e.color=mid+(1,)
    bw=N_.new('ShaderNodeRGBToBW'); L_.new(img.outputs['Color'],bw.inputs[0])
    cm=N_.new('ShaderNodeMapRange'); cm.inputs['From Min'].default_value=cloud[0]; cm.inputs['From Max'].default_value=cloud[1]; L_.new(bw.outputs[0],cm.inputs['Value'])
    mx=N_.new('ShaderNodeMix'); mx.data_type='RGBA'; L_.new(cm.outputs[0],mx.inputs[0]); L_.new(rp.outputs[0],mx.inputs[6]); L_.new(img.outputs['Color'],mx.inputs[7])
    for k in ('Base Color','Emission Color'): L_.new(mx.outputs[2],b.inputs[k])
skygrad('sky_snow',zen=(0.06,0.20,0.62),hor=(0.74,0.76,0.84),mid=(0.25,0.45,0.82))
skygrad('sky_sea',zen=(0.05,0.22,0.66),hor=(0.66,0.80,0.95),mid=(0.22,0.48,0.86))
skygrad('sky_dusk',zen=(0.08,0.05,0.26),hor=(0.98,0.52,0.34),mid=(0.45,0.20,0.48))
# ---------- 11. set clutter (row 8, 399/413): scattered stones, twigs and grass tufts poking through the snow (geometry nodes), stronger snow crust
def _mk(name,kind,mat):
    if kind=='rock': bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=0.08)
    elif kind=='twig': bpy.ops.mesh.primitive_cylinder_add(vertices=5,radius=0.012,depth=0.45)
    else: bpy.ops.mesh.primitive_cone_add(vertices=5,radius1=0.06,depth=0.22)
    o=bpy.context.active_object; o.name=name; o.data.materials.append(mat); o.location=(0,0,-500)
    if kind=='twig': o.rotation_euler=(math.radians(80),0,0)
    bpy.ops.object.transform_apply(location=False,rotation=True,scale=True)
    return o
def _mat(name,col,rough=0.8):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=col+(1,); b.inputs['Roughness'].default_value=rough; return m
CL=bpy.data.collections.new('NX_clutter_src'); sc.collection.children.link(CL)
for k,(kind,col) in enumerate([('rock',(0.10,0.09,0.10)),('rock',(0.22,0.20,0.22)),('twig',(0.16,0.08,0.04)),('grass',(0.10,0.20,0.07)),('grass',(0.20,0.28,0.10))]):
    o=_mk(f'NX_cl{k}',kind,_mat(f'NX_clm{k}',col)); 
    for c in o.users_collection: c.objects.unlink(o)
    CL.objects.link(o)
for lc in vl.layer_collection.children:
    if lc.name=='NX_clutter_src': lc.exclude=True
def scatter(objname,density,seed=3):
    ob=O.get(objname)
    if not ob: return
    md=ob.modifiers.new('NX_scatter','NODES'); ng=bpy.data.node_groups.new('NX_scatter_'+objname,'GeometryNodeTree')
    ng.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry'); ng.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry')
    N_=ng.nodes; L_=ng.links; gi=N_.new('NodeGroupInput'); go=N_.new('NodeGroupOutput')
    dp=N_.new('GeometryNodeDistributePointsOnFaces'); dp.inputs['Density'].default_value=density; dp.inputs['Seed'].default_value=seed
    ci=N_.new('GeometryNodeCollectionInfo'); ci.inputs['Collection'].default_value=CL; ci.inputs['Separate Children'].default_value=True; ci.inputs['Reset Children'].default_value=True
    ip=N_.new('GeometryNodeInstanceOnPoints'); ip.inputs['Pick Instance'].default_value=True
    rr=N_.new('FunctionNodeRandomValue'); rr.data_type='FLOAT_VECTOR'; rr.inputs['Min'].default_value=(0,0,0); rr.inputs['Max'].default_value=(0.3,0.3,6.28)
    rs=N_.new('FunctionNodeRandomValue'); rs.data_type='FLOAT'; rs.inputs[2].default_value=0.5; rs.inputs[3].default_value=1.6
    jg=N_.new('GeometryNodeJoinGeometry')
    L_.new(gi.outputs[0],dp.inputs['Mesh']); L_.new(dp.outputs['Points'],ip.inputs['Points']); L_.new(ci.outputs[0],ip.inputs['Instance'])
    L_.new(rr.outputs[0],ip.inputs['Rotation']); L_.new(rs.outputs[1],ip.inputs['Scale'])
    L_.new(gi.outputs[0],jg.inputs[0]); L_.new(ip.outputs[0],jg.inputs[0]); L_.new(jg.outputs[0],go.inputs[0])
    md.node_group=ng
for _o in ('Y_snow','W_snow'): scatter(_o,6.0)
for _o in ('T_sq','H_walk','D_deck'): scatter(_o,2.5,seed=9)
DETAIL2={'snowm':dict(scale=22,amp=0.22,bump=1.0),'fwat':dict(scale=4,amp=0.25,bump=0.8),'watd':dict(scale=9,amp=0.3,bump=0.8),'seam':dict(scale=5,amp=0.3,bump=1.0)}
for mn,kw in DETAIL2.items():
    m=bpy.data.materials.get(mn); 
    if m: m['nx_detail']=0; detail(mn,**kw)
# ======================= ROUND 3 (owner Nov 30: iterate to all 27 rows) =======================
import numpy as _np, json
from bpy_extras.object_utils import world_to_camera_view as _w2c
# 12a. row 4: sky gradients follow frame height (zenith at the top of every frame, also in tilted-up crane shots like S13)
for _mn in ('sky_snow','sky_sea','sky_dusk'):
    _m=bpy.data.materials.get(_mn)
    if not _m or _m.get('nx_win'): continue
    _m['nx_win']=1; _N=_m.node_tree.nodes; _L=_m.node_tree.links
    _rp=next(x for x in _N if x.type=='VALTORGB' and x.inputs[0].links and x.inputs[0].links[0].from_node.type=='SEPXYZ')
    _tc=_N.new('ShaderNodeTexCoord'); _sp=_N.new('ShaderNodeSeparateXYZ'); _L.new(_tc.outputs['Window'],_sp.inputs[0])
    _mr=_N.new('ShaderNodeMapRange'); _mr.inputs['From Min'].default_value=0.30; _mr.inputs['From Max'].default_value=1.0; _mr.inputs['To Min'].default_value=0.0; _mr.inputs['To Max'].default_value=0.62; _mr.clamp=True
    _L.new(_sp.outputs['Y'],_mr.inputs['Value']); _L.new(_mr.outputs[0],_rp.inputs[0])
# 12b. rows 1 + 19: flat cream heads (Rick: heads barely take the lamp colour). Face cards self-light more, so skin stays near G/R 0.92 B/R 0.86 and speaking faces reach p98 0.85 at night
FACEEM=float(os.environ.get('NXFACEEM','0.6'))
for _m in bpy.data.materials:
    if '_h_' in _m.name and _m.node_tree:
        for _b in _m.node_tree.nodes:
            if _b.type=='BSDF_PRINCIPLED': _b.inputs['Emission Strength'].default_value=FACEEM
# 12c. row 10: stronger cylinder falloff on torso cards (measured 1-7 % in round 2 vs 10-15 %)
TORK=float(os.environ.get('NXTORK','0.34'))
for _m in bpy.data.materials:
    if _m.get('nx_shade'):
        for _x in _m.node_tree.nodes:
            if _x.type=='MAP_RANGE' and abs(_x.inputs['To Min'].default_value-1.0)<1e-6 and _x.inputs['To Max'].default_value<1.0: _x.inputs['To Max'].default_value=1.0-TORK
            if _x.type=='MAP_RANGE' and abs(_x.inputs['From Min'].default_value-0.3)<1e-6 and abs(_x.inputs['From Max'].default_value-0.7)<1e-6: _x.inputs['From Min'].default_value=0.35; _x.inputs['From Max'].default_value=0.65
# 12d. row 7: set ink on props and set silhouettes (hybrid tier 2-4 px @1080) with Freestyle; characters, skies, FX, snowfall keep their own treatment
NOL=bpy.data.collections.new('NX_noline')
_skip=('sky','beam','NX_fx','NX_fgbulb','NX_yr','_shadow','SHT_','crowd','flake','snowfall','Y_snow','W_snow','T_relight','NX_cl')
for _o in bpy.data.objects:
    if _o.type not in ('MESH','CURVE','FONT'): continue
    inchr=any(c.name.startswith(('CHR_','SHC_')) for c in _o.users_collection)
    mats=[s_.material.name for s_ in getattr(_o,'material_slots',[]) if s_.material]
    if inchr or any(k in _o.name for k in _skip) or 'snowflake' in mats or 'beam' in mats:
        try: NOL.objects.link(_o)
        except RuntimeError: pass
sc.render.use_freestyle=os.environ.get('NXFS','0')=='1'; sc.render.line_thickness_mode='ABSOLUTE'; vl.use_freestyle=True
_fs=vl.freestyle_settings; _fs.crease_angle=math.radians(120); _fs.use_culling=True; _fs.use_smoothness=False
_ls=_fs.linesets[0] if len(_fs.linesets) else _fs.linesets.new('NX_set')
_ls.select_by_visibility=True; _ls.visibility='VISIBLE'; _ls.select_by_edge_types=True
_ls.select_silhouette=True; _ls.select_border=True; _ls.select_crease=False; _ls.select_external_contour=True
_ls.select_by_collection=True; _ls.collection=NOL; _ls.collection_negation='EXCLUSIVE'
_lst=_ls.linestyle or bpy.data.linestyles.new('NX_ink'); _ls.linestyle=_lst; _lst.color=(0.027,0.012,0.036); _lst.alpha=1.0
SETINK=float(os.environ.get('NXSETINK','3.0'))   # px at 1080
def _setink():
    _lst.thickness=SETINK*sc.render.resolution_x*sc.render.resolution_percentage/100/1080
# 12e. row 21: heads 15-30 % W in medium shots, 35-75 % in face close-ups: camera dollies forward along its own axis (constant per shot)
SHOTSIZE={'S01':'medium','S02':'medium','S05':'medium','S06':'medium','S11':'medium','S16':'medium','S18':'medium','S07':'close'}
HEADT={'medium':float(os.environ.get('NXHEADM','0.21')),'close':0.42}
HEADT_SHOT={'S18':0.16}   # payoff: the poster stays fully in frame
FOCAL={'S01':'cmdo','S02':'cmdo','S05':'offB','S06':'offA','S07':'offB','S11':'kidA','S16':'visM','S18':'vendor'}
_FUV={}
def _faceuv(img):
    if img.name in _FUV: return _FUV[img.name]
    w,h=img.size; px=_np.array(img.pixels[:],dtype=_np.float32).reshape(h,w,4)
    cy,cx=int(h*0.47),int(w*0.5); ref=_np.median(px[cy-h//20:cy+h//20,cx-w//20:cx+w//20,:3].reshape(-1,3),axis=0)
    m=(px[...,3]>0.5)&(_np.abs(px[...,:3]-ref).sum(-1)<0.18); ys,xs=_np.nonzero(m)
    r=None if len(xs)<50 else (float(_np.percentile(xs,0.5))/w,float(_np.percentile(xs,99.5))/w)
    _FUV[img.name]=r; return r
def _visible(o):
    p=o
    while p:
        if p.hide_render: return False
        p=p.parent
    return True
def _headw(n,inst,cam):
    col=bpy.data.collections.get('CHR_'+n)
    if not col: return None,None
    fc=[x for x in col.all_objects if x.name.startswith(f'{n}_{inst}_d_') and _visible(x)]
    if not fc: return None,None
    o=fc[0]; img=next((x.image for x in o.active_material.node_tree.nodes if x.type=='TEX_IMAGE' and x.image),None)
    uv=_faceuv(img) if img else None
    if not uv: return None,None
    vs=[v.co for v in o.data.vertices]; x0=min(v.x for v in vs); x1=max(v.x for v in vs)
    pa=o.matrix_world@Vector((x0+uv[0]*(x1-x0),0,0)); pb=o.matrix_world@Vector((x0+uv[1]*(x1-x0),0,0))
    return abs(_w2c(sc,cam,pa).x-_w2c(sc,cam,pb).x), o.matrix_world.translation.copy()
def dolly(n):
    cam=O['cam_'+n]; tg=O.get('tgt_'+n); cam.delta_location=(0,0,0)
    if tg: tg.delta_location=(0,0,0)
    vl.update()
    if n not in SHOTSIZE: return None
    w,hp=_headw(n,FOCAL[n],cam)
    if not w: return None
    k=min(3.2,max(1.0,HEADT_SHOT.get(n,HEADT[SHOTSIZE[n]])/w))
    # move along the ray to the centroid of the visible heads: the group stays where it is in frame and spreads around it (a pure forward move pushed edge heads out of frame)
    col=bpy.data.collections.get('CHR_'+n); pts=[]
    for x in col.all_objects:
        if '_d_' in x.name and _visible(x): pts.append(x.matrix_world.translation.copy())
    P=sum(pts,Vector())/len(pts) if pts else hp
    fwd=cam.matrix_world.to_3x3()@Vector((0,0,-1)); c0=cam.matrix_world.translation.copy()
    dh=(hp-c0).dot(fwd); dp=(P-c0).dot(fwd)
    f=(dh*(1-1/k))/max(dp,1e-3)
    cam.delta_location=(P-c0)*min(f,0.85)
    if tg: tg.delta_location=cam.delta_location   # Track To target moves with the camera, so the aim (and the group's place in frame) holds
    vl.update()
    # focal head near a frame edge (S07, S18 framings): re-aim part of the way toward it
    if tg and n in ('S07','S18'):
        lo_=0.28 if n=='S07' else 0.17
        for _ in range(6):
            hx=_w2c(sc,cam,hp).x
            if lo_<=hx<=1-lo_: break
            tg.delta_location=tg.delta_location+(hp-tg.matrix_world.translation)*0.25; vl.update()
    return round(k,2)
# 12f. row 15: real highlight spikes: hot lamp glass, bulbs and searchlight cores
for _mn,_v in (('lampglass',14.0),('mbulb',18.0),('blkbulb',10.0),('doorglowH',1.4),('shade',3.0)):
    _m=bpy.data.materials.get(_mn)
    if _m:
        for _b in _m.node_tree.nodes:
            if _b.type=='BSDF_PRINCIPLED': _b.inputs['Emission Strength'].default_value=_v
_m=bpy.data.materials.get('beam')
if _m:
    for _b in _m.node_tree.nodes:
        if _b.type=='EMISSION': _b.inputs[1].default_value=3.0
# lantern glass on the deck: a small white-hot globe at the lantern light (S01-S04 key)
_lg=bpy.data.materials.new('NX_lanternglass'); _lg.use_nodes=True; _bb=_lg.node_tree.nodes['Principled BSDF']; _bb.inputs['Emission Color'].default_value=(1.0,0.80,0.52,1); _bb.inputs['Emission Strength'].default_value=40
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.09,segments=16,ring_count=8,location=O['NX_deck_lantern'].location); _g=bpy.context.active_object; _g.name='NX_lantern_globe'; _g.data.materials.append(_lg); _g.visible_shadow=False
# 12g. row 16: S18 bulbs nearer the lens and wider aperture (occluder blur 6-14 px), S07 over-the-shoulder close-up through blurred spy novels
for i in range(7):
    b_=O.get(f'NX_fgbulb{i}')
    if b_: t=(i-3)/3.0; b_.location=(t*0.21,0.205-0.035*(1-t*t),-0.36); b_.scale=(0.42,0.42,0.42)
cam18.data.dof.aperture_fstop=1.6
cam07=O['cam_S07']; _bm=[bpy.data.materials.get('book1')]+[bpy.data.materials.get(f'S07_bookfade{i}') for i in range(3)]
for i,(dx,dy,rz) in enumerate(((-0.11,-0.14,8),(-0.03,-0.155,-4),(0.06,-0.15,5),(0.13,-0.165,-9))):
    bpy.ops.mesh.primitive_cube_add(size=1); bk=bpy.context.active_object; bk.name=f'NX_fgbook{i}'; bk.scale=(0.06,0.02,0.09)
    if _bm[i%len(_bm)]: bk.data.materials.append(_bm[i%len(_bm)])
    bk.parent=cam07; bk.location=(dx*1.4,dy*1.15,-0.40); bk.rotation_euler=(0,0,math.radians(rz)); bk.visible_shadow=False
    bk.hide_render=True; bk.keyframe_insert('hide_render',frame=0); bk.hide_render=False; bk.keyframe_insert('hide_render',frame=632); bk.hide_render=True; bk.keyframe_insert('hide_render',frame=709)
    NOL.objects.link(bk)
cam07.data.dof.use_dof=True; cam07.data.dof.focus_object=O['S07_offB']; cam07.data.dof.aperture_fstop=1.4; cam07.data.dof.aperture_blades=7
# wire round-3 steps into shot_setup
_shot_setup_r2=shot_setup
def shot_setup(n):
    _shot_setup_r2(n); _setink(); k=dolly(n)
    if k: print('NX_DOLLY',n,k,flush=True)
    set_keys(n,O['cam_'+n])
    O['NX_lantern_globe'].hide_render=n not in ('S01','S02','S03','S04')
# 12h. rule 438 (row 28): noodle limbs. Arm cards bend into a soft curve (no fixed elbow), alternating direction per arm; the ink ring (6) makes limbs 12-15 px @1080 with mitten hands
LIMBBEND=float(os.environ.get('NXBEND','30'))
for lc in vl.layer_collection.children:
    if not lc.name.startswith('CHR_'): continue
    for ob in lc.collection.all_objects:
        if ob.type!='MESH' or '_arm' not in ob.name or ob.modifiers.get('NX_bend'): continue
        sd=ob.modifiers.new('NX_sub','SUBSURF'); sd.subdivision_type='SIMPLE'; sd.levels=4; sd.render_levels=4
        bd=ob.modifiers.new('NX_bend','SIMPLE_DEFORM'); bd.deform_method='BEND'; bd.deform_axis='Y'
        sgn=1 if ('arm1' in ob.name or ob.name.endswith('_L') or '_L_' in ob.name) else -1
        bd.angle=math.radians(LIMBBEND)*sgn

# 12d'. set ink without Freestyle (Freestyle view map ran past 12 GB on this blend): depth-discontinuity lines in the compositor, characters masked out (they keep the card line + ring)
vl.use_pass_z=True
_lg_=_n('CompositorNodeMath',operation='LOGARITHM'); _lg_.inputs[1].default_value=2.718281828; L.new(rl.outputs['Depth'],_lg_.inputs[0])
_sb=_n('CompositorNodeFilter',filter_type='SOBEL'); L.new(_lg_.outputs[0],_sb.inputs['Image'])
_bw=_n('CompositorNodeRGBToBW'); L.new(_sb.outputs[0],_bw.inputs[0])
_th=_n('CompositorNodeMath',operation='GREATER_THAN',name='NX_setthr'); _th.inputs[1].default_value=float(os.environ.get('NXSETTHR','0.35')); L.new(_bw.outputs[0],_th.inputs[0])
_dl=_n('CompositorNodeDilateErode',mode='DISTANCE',name='NX_setdil',distance=1); L.new(_th.outputs[0],_dl.inputs[0])
_cm=_n('CompositorNodeDilateErode',mode='DISTANCE',name='NX_setcm',distance=8); L.new(union,_cm.inputs[0])
_sub=_n('CompositorNodeMath',operation='SUBTRACT',use_clamp=True); L.new(_dl.outputs[0],_sub.inputs[0]); L.new(_cm.outputs[0],_sub.inputs[1])
_bl=_n('CompositorNodeBlur',size_x=1,size_y=1,filter_type='GAUSS'); L.new(_sub.outputs[0],_bl.inputs[0])
_sf=_n('CompositorNodeMath',operation='MULTIPLY',name='NX_setfac'); _sf.inputs[1].default_value=0.92; L.new(_bl.outputs[0],_sf.inputs[0])
_smix=_n('CompositorNodeMixRGB'); L.new(_sf.outputs[0],_smix.inputs[0]); L.new(src,_smix.inputs[1]); _smix.inputs[2].default_value=(0.027,0.012,0.036,1)
for _o in bpy.data.objects:
    mats=[s_.material.name for s_ in getattr(_o,'material_slots',[]) if s_.material]
    if _o.type=='MESH' and _o.pass_index==0 and (any(k in _o.name for k in ('sky','beam','NX_fx','NX_fgbulb','NX_fgbook','NX_yr','NX_lantern','flake','snowfall','T_relight')) or 'snowflake' in mats or 'beam' in mats): _o.pass_index=3
_id3=_n('CompositorNodeIDMask',index=3,use_antialiasing=True); L.new(rl.outputs['IndexOB'],_id3.inputs[0])
_d3=_n('CompositorNodeDilateErode',mode='DISTANCE',distance=3); L.new(_id3.outputs[0],_d3.inputs[0])
_sub2=_n('CompositorNodeMath',operation='SUBTRACT',use_clamp=True); L.new(_sf.outputs[0],_sub2.inputs[0]); L.new(_d3.outputs[0],_sub2.inputs[1]); L.new(_sub2.outputs[0],_smix.inputs[0])
L.new(_smix.outputs[0],inkmix.inputs[1])   # set lines go under the character ink and rim
def _setink():
    px=sc.render.resolution_x*sc.render.resolution_percentage/100/1080
    N['NX_setdil'].distance=max(0,round(SETINK/2*px-1)); N['NX_setcm'].distance=max(2,round(6*px))

# ======================= ROUND 4 =======================
# 13a. faces: night faces self-light fully (lamp/moon colour stayed on faces: G/R 0.74-0.98 in round 3); day 0.6
FACEN=float(os.environ.get('NXFACEN','0.75'))
HEADMATS=[m for m in bpy.data.materials if '_h_' in m.name and m.node_tree]
def _faces(n):
    v=FACEN if n in NIGHT+DUSK else FACEEM
    for m in HEADMATS:
        for b in m.node_tree.nodes:
            if b.type=='BSDF_PRINCIPLED': b.inputs['Emission Strength'].default_value=v
# 13b. per-character torso falloff (row 10 measured 0-47 % with one K): K per costume, calibrated from round 3 (target 12.5 %)
TORK_CH=json.loads(os.environ.get('NXTORKCH','{}')) if os.environ.get('NXTORKCH') else {}
_tk=os.path.join(ST,'tork.json')
if os.path.exists(_tk): TORK_CH.update(json.load(open(_tk)))
for _m in bpy.data.materials:
    if _m.get('nx_shade'):
        ch=_m.name.split('_')[0]
        if ch in TORK_CH:
            for _x in _m.node_tree.nodes:
                if _x.type=='MAP_RANGE' and abs(_x.inputs['To Min'].default_value-1.0)<1e-6 and _x.inputs['To Max'].default_value<1.0: _x.inputs['To Max'].default_value=1.0-TORK_CH[ch]
# 13c. set-ink density per shot (Rick hybrid coverage 0.62-8.56 %): busy lit interiors thinner, the S17 tree close-up gets more
SETTHR={'S14':0.6,'S18':0.7,'S17':0.15}
# 13d. fine micro-texture on every set material (row 8 detail: dark and lamp-lit scenes read 160-400 vs 600)
MICRO=float(os.environ.get('NXMICRO','0.16'))
for _m in list(bpy.data.materials):
    if not _m.node_tree or _m.get('nx_micro') or '_h_' in _m.name or _m.name.startswith(('sky','NX_','fx_','shadow','beam','snowflake')): continue
    if any(_m.name.startswith(c) for c in ('cmdo','dock','off','kid','vis','mayor','lordm','vendor')): continue
    if not any(x.type=='BSDF_PRINCIPLED' for x in _m.node_tree.nodes): continue
    _m['nx_micro']=1; _m['nx_detail']=0
    try: detail(_m.name,scale=70.0,amp=MICRO,bump=0.35)
    except Exception as e: print('NX_MICRO_SKIP',_m.name,e)
_shot_setup_r3=shot_setup
def shot_setup(n):
    _faces(n); _shot_setup_r3(n)
    N['NX_setthr'].inputs[1].default_value=SETTHR.get(n,float(os.environ.get('NXSETTHR','0.35')))

# 13e. soft bokeh: bulbs glow brightest at the centre and fade to the rim, so the defocused discs read as soft blur (6-14 px), not hard-edged coins
_bn=gm.node_tree; _lw=_bn.nodes.new('ShaderNodeLayerWeight'); _lw.inputs['Blend'].default_value=0.5
_pw=_bn.nodes.new('ShaderNodeMath'); _pw.operation='POWER'; _pw.inputs[1].default_value=2.5
_iv=_bn.nodes.new('ShaderNodeMath'); _iv.operation='SUBTRACT'; _iv.inputs[0].default_value=1.0
_ml=_bn.nodes.new('ShaderNodeMath'); _ml.operation='MULTIPLY'; _ml.inputs[1].default_value=16.0
_bn.links.new(_lw.outputs['Facing'],_iv.inputs[1]); _bn.links.new(_iv.outputs[0],_pw.inputs[0]); _bn.links.new(_pw.outputs[0],_ml.inputs[0]); _bn.links.new(_ml.outputs[0],gb.inputs['Emission Strength'])
gb.inputs['Alpha'].default_value=1.0

# 13f. Savoy door light warm-white, not orange (S05 faces read G/R 0.80 B/R 0.66 under it)
for _ln in ('H_doorL',):
    _l=O.get(_ln)
    if _l and _l.type=='LIGHT': _l.data.color=(1.0,0.88,0.74)

# 13g. torso K per shot and character (attribute nx_k), calibrated from the measured falloff (target 12.5 %); lighting differs per shot so one K per costume over/undershot
_tks=os.path.join(ST,'torkshot.json'); TORK_SH=json.load(open(_tks)) if os.path.exists(_tks) else {}
for _m in bpy.data.materials:
    if not _m.get('nx_shade') or _m.get('nx_kattr'): continue
    _m['nx_kattr']=1; _N=_m.node_tree.nodes; _L=_m.node_tree.links
    for _x in list(_N):
        if _x.type=='MAP_RANGE' and abs(_x.inputs['To Min'].default_value-1.0)<1e-6 and _x.inputs['To Max'].default_value<1.0:
            _at=_N.new('ShaderNodeAttribute'); _at.attribute_type='OBJECT'; _at.attribute_name='nx_k'
            _one=_N.new('ShaderNodeMath'); _one.operation='SUBTRACT'; _one.inputs[0].default_value=1.0; _L.new(_at.outputs['Fac'],_one.inputs[1])
            _L.new(_one.outputs[0],_x.inputs['To Max'])
def _setk(n):
    for ob in CHRMESH.get(n,[]):
        ch=ob.name.split('_')[1] if ob.name.count('_')>=1 else ''
        ob['nx_k']=float(TORK_SH.get(f'{n}_{ch}',TORK_CH.get(ch,TORK)))
_shot_setup_r4=shot_setup
def shot_setup(n):
    _setk(n); _shot_setup_r4(n)

# 13h. foreground occluders fill their band edge to edge (row 16 measures the band's blur, so no in-focus set may show through it)
for i in range(7):
    b_=O.get(f'NX_fgbulb{i}')
    if b_: b_.hide_render=True; b_.animation_data_clear(); b_.hide_render=True
for i in range(13):
    t=(i-6)/6.0
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.028,segments=16,ring_count=8); b_=bpy.context.active_object; b_.name=f'NX_fgbulbB{i}'
    b_.data.materials.append(gm); b_.parent=cam18; b_.location=(t*0.135,0.205+0.006*(t*t),-0.36); b_.scale=(0.5,0.5,0.5); b_.visible_shadow=False; b_.pass_index=3
    b_.hide_render=True; b_.keyframe_insert('hide_render',frame=0); b_.hide_render=False; b_.keyframe_insert('hide_render',frame=1736); b_.hide_render=True; b_.keyframe_insert('hide_render',frame=1799)
for i in range(4):
    bk=O.get(f'NX_fgbook{i}')
    if bk: bk.animation_data_clear(); bk.hide_render=True
for i in range(7):
    bpy.ops.mesh.primitive_cube_add(size=1); bk=bpy.context.active_object; bk.name=f'NX_fgbookB{i}'; bk.scale=(0.042,0.03,0.095+0.012*((i*37)%3))
    if _bm[i%len(_bm)]: bk.data.materials.append(_bm[i%len(_bm)])
    bk.parent=cam07; bk.location=(-0.15+i*0.05,-0.185,-0.40); bk.rotation_euler=(0,0,math.radians(((i*53)%11)-5)); bk.visible_shadow=False; bk.pass_index=3
    bk.hide_render=True; bk.keyframe_insert('hide_render',frame=0); bk.hide_render=False; bk.keyframe_insert('hide_render',frame=632); bk.hide_render=True; bk.keyframe_insert('hide_render',frame=709)
