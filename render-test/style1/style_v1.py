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
_tks=os.environ.get('NXTORKSH',os.path.join(ST,'torkshot20.json')); TORK_SH=json.load(open(_tks)) if os.path.exists(_tks) else {}   # r20: K 0 everywhere, row 10 via the 26aa cylinder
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

# ======================= ROUND 6 =======================
# 14a. seed-stable ink (row 27: 90 % of the seed-pair difference sat on ink edges, i.e. line shimmer, not grain).
#      Character ring / shadow-side ink: re-anti-alias the binary dilate output; set ink: soft threshold on a pre-blurred depth.
def _soften(sock,name,size=1):
    b_=_n('CompositorNodeBlur',size_x=size,size_y=size,filter_type='GAUSS',name=name)
    outs=[l_.to_socket for l_ in list(L) if l_.from_socket==sock]
    L.new(sock,b_.inputs[0])
    for t_ in outs:
        for l_ in list(L):
            if l_.from_socket==sock and l_.to_socket==t_: L.remove(l_)
        L.new(b_.outputs[0],t_)
    return b_
_soften(N['NX_ring'].outputs[0],'NX_ringAA')
for _nm in ('NX_tL','NX_tR','NX_tL1','NX_tR1','NX_tL2','NX_tR2'):
    if _nm in N: _soften(N[_nm].outputs[0],_nm+'AA')
# depth pre-blur before Sobel
for l_ in list(L):
    if l_.to_socket==_sb.inputs['Image']: L.remove(l_)
_dbl=_n('CompositorNodeBlur',size_x=1,size_y=1,filter_type='GAUSS',name='NX_depthAA'); L.new(_lg_.outputs[0],_dbl.inputs[0]); L.new(_dbl.outputs[0],_sb.inputs['Image'])
# soft threshold: (bw - thr)/0.12 clamped, instead of a hard step
for l_ in list(L):
    if l_.from_socket==_th.outputs[0]: L.remove(l_)
_tsub=_n('CompositorNodeMath',operation='SUBTRACT',name='NX_setthr2'); L.new(_bw.outputs[0],_tsub.inputs[0])
_tdiv=_n('CompositorNodeMath',operation='DIVIDE',use_clamp=True); _tdiv.inputs[1].default_value=0.12; L.new(_tsub.outputs[0],_tdiv.inputs[0])
L.new(_tdiv.outputs[0],_dl.inputs[0])
_dl.mode='FEATHER' if False else _dl.mode
def _setthr6(n):
    N['NX_setthr2'].inputs[1].default_value=SETTHR.get(n,float(os.environ.get('NXSETTHR','0.35')))
SETTHR['S14']=0.9   # row 7: S14 thin set ink 9.2 % vs Rick hybrid p95 8.56 %

# 14b. foreground occluders (S07 books, S18 bulbs): pass_index 4 and a compositor lens blur on their region, so the bokeh is a
#      soft blob (Cycles gave crisp-edged discs on the emissive bulbs and grainy DOF on the books: row 16 read sigma 1-2.5 px)
for _o in bpy.data.objects:
    if _o.name.startswith(('NX_fgbulbB','NX_fgbookB')): _o.pass_index=4
_id4=_n('CompositorNodeIDMask',index=4,use_antialiasing=True,name='NX_id4'); L.new(rl.outputs['IndexOB'],_id4.inputs[0])
_d4=_n('CompositorNodeDilateErode',mode='DISTANCE',distance=12,name='NX_fgdil'); L.new(_id4.outputs[0],_d4.inputs[0])
_m4=_n('CompositorNodeBlur',size_x=14,size_y=14,filter_type='GAUSS',name='NX_fgmask'); L.new(_d4.outputs[0],_m4.inputs[0])
_fin=comp.inputs['Image'].links[0].from_socket
_fb=_n('CompositorNodeBlur',size_x=22,size_y=22,filter_type='GAUSS',name='NX_fgblur'); L.new(_fin,_fb.inputs[0])
_fm=_n('CompositorNodeMixRGB',name='NX_fgmix'); L.new(_m4.outputs[0],_fm.inputs[0]); L.new(_fin,_fm.inputs[1]); L.new(_fb.outputs[0],_fm.inputs[2])
L.new(_fm.outputs[0],comp.inputs['Image'])
# keep fg occluders out of set ink too
_x4=_n('CompositorNodeMath',operation='MAXIMUM'); L.new(_id3.outputs[0],_x4.inputs[0]); L.new(_id4.outputs[0],_x4.inputs[1])
for l_ in list(L):
    if l_.to_socket==_d3.inputs[0]: L.remove(l_)
L.new(_x4.outputs[0],_d3.inputs[0])
def _fgscale():
    px=sc.render.resolution_x*sc.render.resolution_percentage/100/1080
    N['NX_fgdil'].distance=max(2,round(26*px)); N['NX_fgmask'].size_x=N['NX_fgmask'].size_y=max(2,round(18*px))
    N['NX_fgblur'].size_x=N['NX_fgblur'].size_y=max(3,round(float(os.environ.get('NXFGB','26'))*px))   # r21: 36 read sigma 17.5 on S18 with the grain-safe blur measurer (band 6-14)
    for _nm in ('NX_ringAA','NX_tLAA','NX_tRAA','NX_tL1AA','NX_tR1AA','NX_tL2AA','NX_tR2AA','NX_depthAA'):
        if _nm in N: N[_nm].size_x=N[_nm].size_y=max(1,round(1*px))

# 14c. S05: pull back so the right officer's face clears the right 16 % platform chrome (row 25)
HEADT_SHOT['S05']=round(HEADT['medium']*0.86,3)

_shot_setup_r5=shot_setup
def shot_setup(n):
    _shot_setup_r5(n); _setthr6(n); _fgscale()

# 14d. row 11 directional key rim (411b): 1-2 px light edge INSIDE the silhouette on the key side only, key-coloured.
#      pass 7 = key from screen-left, pass 8 = key from screen-right (set_keys). rimL = idL minus idL shifted right by 2 px.
_kL=_n('CompositorNodeTranslate',name='NX_kL'); L.new(idL.outputs[0],_kL.inputs[0])
_kR=_n('CompositorNodeTranslate',name='NX_kR'); L.new(idR.outputs[0],_kR.inputs[0])
_rL=_n('CompositorNodeMath',operation='SUBTRACT',use_clamp=True); L.new(idL.outputs[0],_rL.inputs[0]); L.new(_kL.outputs[0],_rL.inputs[1])
_rR=_n('CompositorNodeMath',operation='SUBTRACT',use_clamp=True); L.new(idR.outputs[0],_rR.inputs[0]); L.new(_kR.outputs[0],_rR.inputs[1])
_rk=_max(_rL.outputs[0],_rR.outputs[0])
_rkf=_n('CompositorNodeMath',operation='MULTIPLY',name='NX_keyrimfac'); _rkf.inputs[1].default_value=1.0; L.new(_rk,_rkf.inputs[0])
_fin2=comp.inputs['Image'].links[0].from_socket
_rkm=_n('CompositorNodeMixRGB',blend_type='SCREEN',name='NX_keyrim'); L.new(_rkf.outputs[0],_rkm.inputs[0]); L.new(_fin2,_rkm.inputs[1])
L.new(_rkm.outputs[0],comp.inputs['Image'])
KEYCOL={**{n:(0.40,0.60,1.0,1) for n in NIGHT},'S05':(1.0,0.80,0.55,1),'S14':(1.0,0.85,0.62,1),'S17':(1.0,0.85,0.62,1),'S18':(1.0,0.85,0.62,1)}
def _keyrim(n):
    px=max(1,round(3*sc.render.resolution_x*sc.render.resolution_percentage/100/1080))
    N['NX_kL'].inputs['X'].default_value=px; N['NX_kR'].inputs['X'].default_value=-px
    N['NX_keyrim'].inputs[2].default_value=KEYCOL.get(n,(1.0,0.93,0.78,1))   # day: warm sun
    N['NX_rimfac'].inputs[1].default_value=(0.55 if n=='S05' else 0.30) if n in RIM else 0.0   # row 12: S05 sticker rim must read against the door glow

# 14e. row 9 costume texture (411c): the declared garment patterns across the whole garment, readable in dark beats.
#      object attr nx_pat: 1 pinstripe (officers), 2 corduroy wales (dock worker A). Light lines ADDED so they show on near-black navy.
PAT={'offA':1,'offB':1,'dockA':2}
def costume_pat(m):
    if m.get('nx_pat_done'): return
    m['nx_pat_done']=1; nt_=m.node_tree; N_=nt_.nodes; L_=nt_.links
    b=[x for x in N_ if x.type=='BSDF_PRINCIPLED'][0]
    src_=b.inputs['Base Color'].links[0].from_socket if b.inputs['Base Color'].links else None
    if src_ is None: return
    uv=N_.new('ShaderNodeTexCoord'); sp=N_.new('ShaderNodeSeparateXYZ'); L_.new(uv.outputs['UV'],sp.inputs[0])
    at=N_.new('ShaderNodeAttribute'); at.attribute_type='OBJECT'; at.attribute_name='nx_pat'
    # pinstripe: thin lines every 1/70 of the card width; wales: broad soft ribs every 1/120
    def stripes(freq,sharp,amp):
        w=N_.new('ShaderNodeMath'); w.operation='MULTIPLY'; w.inputs[1].default_value=freq; L_.new(sp.outputs['X'],w.inputs[0])
        s=N_.new('ShaderNodeMath'); s.operation='PINGPONG'; s.inputs[1].default_value=0.5; L_.new(w.outputs[0],s.inputs[0])
        p=N_.new('ShaderNodeMath'); p.operation='POWER'; p.inputs[1].default_value=sharp; L_.new(s.outputs[0],p.inputs[0])
        k=N_.new('ShaderNodeMath'); k.operation='MULTIPLY'; k.inputs[1].default_value=amp; L_.new(p.outputs[0],k.inputs[0]); return k.outputs[0]
    s1=stripes(70,9.0,4.0*0.11); s2=stripes(120,2.0,4.0*0.07)
    c1=N_.new('ShaderNodeMath'); c1.operation='COMPARE'; c1.inputs[1].default_value=1.0; c1.inputs[2].default_value=0.1; L_.new(at.outputs['Fac'],c1.inputs[0])
    c2=N_.new('ShaderNodeMath'); c2.operation='COMPARE'; c2.inputs[1].default_value=2.0; c2.inputs[2].default_value=0.1; L_.new(at.outputs['Fac'],c2.inputs[0])
    m1=N_.new('ShaderNodeMath'); m1.operation='MULTIPLY'; L_.new(s1,m1.inputs[0]); L_.new(c1.outputs[0],m1.inputs[1])
    m2=N_.new('ShaderNodeMath'); m2.operation='MULTIPLY'; L_.new(s2,m2.inputs[0]); L_.new(c2.outputs[0],m2.inputs[1])
    ad=N_.new('ShaderNodeMath'); ad.operation='ADD'; L_.new(m1.outputs[0],ad.inputs[0]); L_.new(m2.outputs[0],ad.inputs[1])
    # only where the texture is garment (alpha) and dark-ish: scale by (1 - luminance) so light shirts/skin stay clean
    img=[x for x in N_ if x.type=='TEX_IMAGE'][0]
    bw=N_.new('ShaderNodeRGBToBW'); L_.new(img.outputs['Color'],bw.inputs[0])
    iv=N_.new('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1.0; L_.new(bw.outputs[0],iv.inputs[1])
    g=N_.new('ShaderNodeMath'); g.operation='MULTIPLY'; L_.new(ad.outputs[0],g.inputs[0]); L_.new(iv.outputs[0],g.inputs[1])
    mx=N_.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='ADD'; L_.new(g.outputs[0],mx.inputs[0]); L_.new(src_,mx.inputs[6]); mx.inputs[7].default_value=(0.55,0.58,0.70,1)
    for k_ in ('Base Color','Emission Color'):
        if b.inputs[k_].links and b.inputs[k_].links[0].from_socket==src_: L_.new(mx.outputs[2],b.inputs[k_])
for ob in bpy.data.objects:
    if ob.type!='MESH' or ob.name.count('_')<2: continue
    ch=ob.name.split('_')[1]
    if ('_btop' in ob.name or '_blegs' in ob.name or ob.name.endswith('_body')): ob['nx_pat']=float(PAT.get(ch,0))
for m in bpy.data.materials:
    if m.node_tree and (m.name.endswith(('_btop','_body')) or '_blegs' in m.name) and any(x.type=='TEX_IMAGE' for x in m.node_tree.nodes): costume_pat(m)

import numpy as np
# 14f. row 28 limbs: thinner leg tubes (texture legs were 23-33 px incl. ink at 1080; target 12-15) and softer, deeper arm curves
_done=set()
for m in bpy.data.materials:
    if not (m.node_tree and '_blegs' in m.name): continue
    for t_ in [x for x in m.node_tree.nodes if x.type=='TEX_IMAGE']:
        im=t_.image
        if not im or im.name in _done: continue
        _done.add(im.name); w_,h_=im.size
        if w_<64: continue
        px_=np.array(im.pixels[:],dtype=np.float32).reshape(h_,w_,4)
        a_=px_[...,3]; legs=np.zeros_like(a_,dtype=bool)
        # legs: rows below the torso, i.e. the lower 62 % of the card (image rows are bottom-up in Blender)
        y1=int(h_*0.62)
        _lf={'offB':1.3,'visW':1.5,'kidA':1.6,'kidB':1.3,'vendor':1.4}.get(m.name.split('_')[0],1.0)   # r14: per-cast factor from the round-13 leg measurements
        er=max(1,round(w_*float(os.environ.get('NXLEGER','0.013'))*_lf))   # r12: corrected measurer (8-40 px runs) read legs 19-26 px vs 12-15: deeper erosion
        sub=a_[:y1].copy()
        # r8: close knee gaps first (S01 walk card showed a floating lower leg): vertical dilate then erode, 1.5 % of height
        cg=max(2,round(h_*0.015)); dl=sub.copy()
        for d_ in range(1,cg+1): dl=np.maximum(dl,np.maximum(np.roll(sub,d_,0),np.roll(sub,-d_,0)))
        cl=dl.copy()
        for d_ in range(1,cg+1): cl=np.minimum(cl,np.minimum(np.roll(dl,d_,0),np.roll(dl,-d_,0)))
        fill=(cl>sub)
        if fill.any():
            for ci in range(3):
                ch=px_[:y1,:,ci]; dn=np.maximum.reduce([np.roll(ch,d_,0) for d_ in range(-cg,cg+1)]) if False else ch
            # colour for filled pixels: nearest opaque pixel above/below (legs are one flat colour)
            src=px_[:y1].copy()
            for d_ in range(1,cg+1):
                for sgn in (1,-1):
                    sh=np.roll(src,sgn*d_,0); m_=fill&(sh[...,3]>0.5)&(px_[:y1,:,3]<0.5)
                    px_[:y1][m_]=sh[m_]
            sub=np.maximum(sub,cl); px_[:y1,:,3]=np.maximum(px_[:y1,:,3],cl)
        e_=sub.copy()
        if 'wk' in im.name:
            # r17: walk-frame legs are diagonal; horizontal-only erosion cut them to alternating row stubs (the r16 'white
            #      ladder' legs). Square erosion at 0.7x radius thins a diagonal leg by about the same perpendicular amount.
            r7=max(1,round(er*0.5)); t_e=sub.copy()   # r18: 0.7 left kidB jump legs dotted in the S08 wide shot
            for d_ in range(1,r7+1): t_e=np.minimum(t_e,np.minimum(np.roll(sub,d_,1),np.roll(sub,-d_,1)))
            e_=t_e.copy()
            for d_ in range(1,r7+1): e_=np.minimum(e_,np.minimum(np.roll(t_e,d_,0),np.roll(t_e,-d_,0)))
            # r19: per-cast leg width on walk frames too (S01 cmdo walk read 9.5 vs 12-15): change the square radius by half
            #      the width error, measured as the median horizontal run after erosion
            _LRw={'cmdo':1.14,'visW':13.5/11.3,'offA':13.5/15.8*13.5/15.9,'offB':13.5/15.1*13.5/16.2}.get(m.name.split('_')[0],1.0)   # r20: x 13.5/measured r19
            if abs(_LRw-1)>0.03:
                rr_=[]
                for yy in range(0,e_.shape[0],3):
                    r_=e_[yy]>0.5
                    if r_.any():
                        dd=np.diff(np.concatenate(([0],r_.view(np.int8),[0]))); rr_+=list(np.where(dd==-1)[0]-np.where(dd==1)[0])
                if rr_:
                    md_=float(np.median(rr_)); r7n=max(0,int(round(r7-(md_*_LRw-md_)/2)))
                    t_e=sub.copy()
                    for d_ in range(1,r7n+1): t_e=np.minimum(t_e,np.minimum(np.roll(sub,d_,1),np.roll(sub,-d_,1)))
                    e_=t_e.copy()
                    for d_ in range(1,r7n+1): e_=np.minimum(e_,np.minimum(np.roll(t_e,d_,0),np.roll(t_e,-d_,0)))
                    print('NX r19 walk leg width',im.name,'median',md_,'radius',r7,'->',r7n)
        else:
            # r18: per-run erosion with a floor (thin legs like kidB's went to alternating row beads in the S08 wide shot):
            #      each horizontal run loses min(er, (w - 10 px)/2) per side, so no leg goes thinner than 10 px of texture.
            e_=np.zeros_like(sub); sb_=sub>0.5
            for yy in range(sb_.shape[0]):
                r_=sb_[yy]
                if not r_.any(): continue
                dd=np.diff(np.concatenate(([0],r_.view(np.int8),[0])))
                for a0,b0 in zip(np.where(dd==1)[0],np.where(dd==-1)[0]):
                    k_=min(er,max(0,(b0-a0-10)//2)); e_[yy,a0+k_:b0-k_]=sub[yy,a0+k_:b0-k_]
            # r19: per-cast leg width set from the r18 measure (leg tube px at Rick's 200 px head, target 13.5): each run is cut
            #      (or left wider) to median_now * 13.5 / measured, so every leg reads 12-15 regardless of the art's line weight.
            _LR={'visW':13.5/11.3,'offA':13.5/15.8*13.5/15.9,'offB':13.5/15.1*13.5/16.2}.get(m.name.split('_')[0],1.0)   # r20: x 13.5/measured r19 (S06 offA 15.9, S05 offB 16.2)
            if abs(_LR-1)>0.03:
                rr_=[]
                for yy in range(e_.shape[0]):
                    r_=e_[yy]>0.5
                    if not r_.any(): continue
                    dd=np.diff(np.concatenate(([0],r_.view(np.int8),[0]))); rr_+=list(np.where(dd==-1)[0]-np.where(dd==1)[0])
                if rr_:
                    Rt=float(np.median(rr_))*_LR; e_=np.zeros_like(sub)
                    for yy in range(sb_.shape[0]):
                        r_=sb_[yy]
                        if not r_.any(): continue
                        dd=np.diff(np.concatenate(([0],r_.view(np.int8),[0])))
                        for a0,b0 in zip(np.where(dd==1)[0],np.where(dd==-1)[0]):
                            k_=max(0,int(round((b0-a0-Rt)/2))) if b0-a0>Rt else 0; k_=min(k_,max(0,(b0-a0-6)//2)); e_[yy,a0+k_:b0-k_]=sub[yy,a0+k_:b0-k_]
                    print('NX r19 leg width',im.name,'median',round(float(np.median(rr_)),1),'->',round(Rt,1))
        # r10: never erase a run outright (thin diagonal knee/shin runs vanished and left floating lower legs): any row run
        #      that erosion would delete keeps its original alpha
        sb=sub>0.5
        for yy in []:   # r18: the run floor above replaces the keep-run rule (it made bead chains)
            r_=sb[yy]
            if not r_.any(): continue
            dd=np.diff(np.concatenate(([0],r_.view(np.int8),[0])))
            for a0,b0 in zip(np.where(dd==1)[0],np.where(dd==-1)[0]):
                if e_[yy,a0:b0].max()<0.5: e_[yy,a0:b0]=sub[yy,a0:b0]
        px_[:y1,:,3]=e_
        im.pixels[:]=px_.ravel(); im.update()
for ob in bpy.data.objects:
    md=ob.modifiers.get('NX_bend') if ob.type=='MESH' else None
    if md: md.angle=math.copysign(math.radians(float(os.environ.get('NXBEND6','48'))),md.angle)

# 14g. FX cards (row 17): bigger, chunkier sawdust; new snow burst (tree lands) and mug steam cards; 3 px plum border
for i_,(nm,im_) in enumerate([('NX_fx_sawdust',ST+'/fx_sawdust6.png')]):
    o_=O[nm]; mt=o_.data.materials[0]; tx=[x for x in mt.node_tree.nodes if x.type=='TEX_IMAGE'][0]; tx.image=bpy.data.images.load(im_); o_.scale=(2.2,2.2,2.2)
snow,sn_c=fxcard('NX_fx_snow',ST+'/fx_snowburst.png',2.6,[(1049,1062)]); sn_c.target=O['cam_S10']
_tp=O['W_fell_c3'].matrix_world.translation if O.get('W_fell_c3') else O['W_fell_base'].matrix_world.translation
_dS=(O['W_fell_c2'].matrix_world.translation-O['cam_S10'].matrix_world.translation).length if O.get('W_fell_c2') else 8.0
_on_screen_pending=('snow',_dS)
steam,st_c=fxcard('NX_fx_steam',ST+'/fx_steam.png',0.55,[(1760,1778)]); st_c.target=O['cam_S18']
for _f in range(1758,1780):
    sc.frame_set(_f); p_=O['S18_vendor_arm-1_arm_mug'].matrix_world.translation.copy()
    steam.location=(p_.x,p_.y,p_.z+0.35+0.01*(_f-1760)); steam.keyframe_insert('location',frame=_f)
for o_ in (snow,steam): o_.pass_index=3

# 14h. row 18 noodle-arm gag (430): the S16 pointing arm stretches to 2.2x on a curve 1600-1662 (smear frames 1606-1609 in the build)
for nm in ('S16_visW_arm1_arm_pose_point_out','S16_visW_arm1_arm_pose_point_out_m'):
    a_=O.get(nm)
    if not a_: continue
    s0=a_.scale.copy()
    for f_,k_ in ((1598,1.0),(1606,1.6),(1610,2.2),(1650,2.2),(1662,1.0)):
        a_.scale=(s0.x*k_,s0.y,s0.z*(1+(k_-1)*0.15)); a_.keyframe_insert('scale',frame=f_)
    bd=a_.modifiers.get('NX_bend')
    if bd is None:
        sd=a_.modifiers.new('NX_sub','SUBSURF'); sd.subdivision_type='SIMPLE'; sd.levels=4; sd.render_levels=4
        bd=a_.modifiers.new('NX_bend','SIMPLE_DEFORM'); bd.deform_method='BEND'; bd.deform_axis='Y'
    bd.angle=math.radians(120)

# 14i. row 20: the "21 m" sign reads as world text: 1.7x, lifted clear of the characters
from bpy_extras.object_utils import world_to_camera_view as _w2c
if O.get('T_sign'):
    sc.frame_set(1630); _c16=O['cam_S16']; _s=O['T_sign']; _v=_w2c(sc,_c16,_s.matrix_world.translation)
    _right=(_c16.matrix_world.to_3x3()@Vector((1,0,0))).normalized()
    _dist=(_s.matrix_world.translation-_c16.matrix_world.translation).length
    _fw=2*_dist*math.tan(_c16.data.angle_x/2) if _c16.data.sensor_fit!='VERTICAL' else 2*_dist*math.tan(_c16.data.angle_y/2)*sc.render.resolution_x/sc.render.resolution_y
    _shift=max(0.0,0.40-_v.x)*_fw
    for nm in ('T_sign','T_signpost','T_signpost_ink'):
        s_=O.get(nm)
        if s_ and s_.parent is None: s_.location+=_right*_shift
    _s.scale=(_s.scale.x*1.3,_s.scale.y*1.3,_s.scale.z*1.3); _s.location.z+=0.45
    for nm in ('T_signpost','T_signpost_ink'):
        s_=O.get(nm)
        if s_: s_.scale.z*=1.35; s_.location.z+=0.21
    print('NX sign shift',round(_shift,2),'from x',round(_v.x,2))

# 14j. row 22: TIL KONGEN tag pays off on the S18 stall; SPY NOVEL paperback on the Savoy step in S05
def _on_screen(ob,cam,f,sx,sy,depth):
    sc.frame_set(f); fr=[cam.matrix_world@v for v in cam.data.view_frame(scene=sc)]
    # view_frame: 0 top-right, 1 bottom-right, 2 bottom-left, 3 top-left (at distance 1 for perspective)
    o=cam.matrix_world.translation; tr,br,bl,tl=fr
    p=bl+(br-bl)*sx+(tl-bl)*sy; d=(p-o).normalized(); ob.location=o+d*depth
def _dup(nm,new):
    s_=O[nm]; c_=s_.copy(); c_.data=s_.data; c_.name=new; c_.parent=None; c_.animation_data_clear()
    for col in s_.users_collection: col.objects.link(c_)
    c_.matrix_world=s_.matrix_world.copy(); c_.hide_render=False; c_.hide_viewport=False; c_.pass_index=0
    m0=s_.data.materials[0] if s_.data.materials else None
    ti=[x for x in m0.node_tree.nodes if x.type=='TEX_IMAGE'] if m0 and m0.node_tree else []
    if ti:   # plain opaque card material (the source fades in/out with its own shot)
        m=bpy.data.materials.new(new+'_m'); m.use_nodes=True; nt_=m.node_tree; b_=nt_.nodes['Principled BSDF']
        t_=nt_.nodes.new('ShaderNodeTexImage'); t_.image=ti[0].image; nt_.links.new(t_.outputs['Color'],b_.inputs['Base Color']); nt_.links.new(t_.outputs['Alpha'],b_.inputs['Alpha'])
        nt_.links.new(t_.outputs['Color'],b_.inputs['Emission Color']); b_.inputs['Emission Strength'].default_value=0.35; b_.inputs['Roughness'].default_value=0.7
        c_.data=c_.data.copy(); c_.data.materials.clear(); c_.data.materials.append(m)
    return c_
if O.get('S03_tag'):
    tg=_dup('S03_tag','NX_tag18'); tg.constraints.clear(); c_=tg.constraints.new('LOCKED_TRACK'); c_.track_axis='TRACK_NEGATIVE_Y'; c_.lock_axis='LOCK_Z'; c_.target=O['cam_S18']
    tg.rotation_euler=(0,math.radians(-6),0); tg.scale=(1.5,1.5,1.5)
    _dv=(O['S18_vendor'].matrix_world.translation-O['cam_S18'].matrix_world.translation).length
    _on_screen(tg,O['cam_S18'],1790,0.22,0.36,_dv-1.3)
    for col in list(tg.users_collection): col.objects.unlink(tg)
    sc.collection.objects.link(tg)
if O.get('S07_book0'):
    bk_=_dup('S07_book0','NX_spynovel05'); bk_.constraints.clear(); c_=bk_.constraints.new('LOCKED_TRACK'); c_.track_axis='TRACK_NEGATIVE_Y'; c_.lock_axis='LOCK_Z'; c_.target=O['cam_S05']
    bk_.rotation_euler=(0,math.radians(8),0); bk_.scale=(0.58,0.58,0.58)
    _dv=(O['S05_offA'].matrix_world.translation-O['cam_S05'].matrix_world.translation).length if O.get('S05_offA') else 3.0
    _on_screen(bk_,O['cam_S05'],470,0.50,0.22,_dv-0.6)
    for col in list(bk_.users_collection): col.objects.unlink(bk_)
    sc.collection.objects.link(bk_)

_on_screen(snow,O['cam_S10'],1055,0.5,0.45,_dS)
def _props6(n):
    bpy.context.view_layer.update()
    if n=='S18' and O.get('NX_tag18'):
        c=O['cam_S18']; d=(O['S18_vendor'].matrix_world.translation-c.matrix_world.translation).length
        _on_screen(O['NX_tag18'],c,sc.frame_current,0.22,0.26,d-1.6)   # r16b: vendor stands 0.38 m further back (25c); the tag stays in front of the counter
    if n=='S05' and O.get('NX_spynovel05'):
        c=O['cam_S05']; d=(O['S05_offA'].matrix_world.translation-c.matrix_world.translation).length
        _on_screen(O['NX_spynovel05'],c,sc.frame_current,0.50,0.13,d-0.15)
    bpy.context.view_layer.update()

# 14k. row 13 (410): outdoor day shots get the sun from camera-left and BEYOND the subject at 40 deg, so every character's
#      directional silhouette falls toward camera-right on visible ground (S10/S11 shadows fell behind the characters;
#      S16 kept the dusk blob, verifier: must be one hard directional silhouette). The twins' sun target moves with it.
for _sh in ('S16',):
    for lc in vl.layer_collection.children:
        if lc.name!='CHR_'+_sh: continue
        for ob in list(lc.collection.all_objects):
            if ob.name.endswith('_shadow') or not ob.name.startswith(_sh+'_'): continue
            inst=ob.name; sh_=O.get(inst+'_shadow')
            if not sh_ or ob.parent is not None and ob.parent.name.startswith(inst): continue
            DS.attach({'root':ob,'inst':inst,'shot':_sh,'shadow':sh_},T_SUN)
DAYSUN=('S08','S09','S10','S11','S13','S15','S16')
SUN_EL=math.radians(float(os.environ.get('NXSUNEL','42')))
_SUN0=(SUN.rotation_euler.copy(),T_SUN.location.copy(),SUN.data.angle)
def _sun6(n):
    if n not in DAYSUN:
        SUN.rotation_euler=_SUN0[0].copy(); T_SUN.location=_SUN0[1].copy(); SUN.data.angle=_SUN0[2]; return
    c=O['cam_'+n]; m3=c.matrix_world.to_3x3()
    f=m3@Vector((0,0,-1)); f.z=0; f.normalize(); r=m3@Vector((1,0,0)); r.z=0; r.normalize()
    to_sun=(-r*0.92-f*0.38).normalized(); to_sun=Vector((to_sun.x*math.cos(SUN_EL),to_sun.y*math.cos(SUN_EL),math.sin(SUN_EL)))
    el=math.radians(62) if n in ('S10',) else SUN_EL
    to_sun=Vector((to_sun.x,to_sun.y,0)).normalized(); to_sun=Vector((to_sun.x*math.cos(el),to_sun.y*math.cos(el),math.sin(el)))
    SUN.rotation_euler=to_sun.to_track_quat('Z','Y').to_euler(); SUN.data.angle=math.radians(0.6)   # crisp silhouette edges (410)
    T_SUN.location=to_sun*4000.0
_shot_setup_r6a=shot_setup
def shot_setup(n):
    _shot_setup_r6a(n); _keyrim(n); _props6(n); _sun6(n)

# ======================= ROUND 8 (verifier on round 6) =======================
# 15a. row 20: year numerals spaced so "1947" never overlaps
for _o in bpy.data.objects:
    if _o.name.startswith('NX_yr') and _o.type=='FONT': _o.data.space_character=1.18
# 15b. row 17: thin 2-3 px borders on the FX cards (were 8-10 px at 1080); spark card sits on the tree lights in S17
for nm,im_ in (('NX_fx_sawdust','fx_sawdust6_b.png'),('NX_fx_snow','fx_snowburst_b.png'),('NX_fx_steam','fx_steam_b.png')):
    o_=O.get(nm)
    if o_: [x for x in o_.data.materials[0].node_tree.nodes if x.type=='TEX_IMAGE'][0].image=bpy.data.images.load(ST+'/'+im_)
spark.pass_index=3
# 15c. row 28: drawn pose cards keep their drawn shape (the 12h bend broke crossed arms into floating pieces); only plain arm
#      cards and the gag arm bend. Plain arm cards also thin to 10-15 px tubes (texture alpha eroded like the legs).
for ob in bpy.data.objects:
    md=ob.modifiers.get('NX_bend') if ob.type=='MESH' else None
    if md and '_pose_' in ob.name and 'point_out' not in ob.name: md.angle=0.0
_done2=set()
for m in bpy.data.materials:
    if not (m.node_tree and m.name.endswith('_arm')): continue
    for t_ in [x for x in m.node_tree.nodes if x.type=='TEX_IMAGE']:
        im=t_.image
        if not im or im.name in _done2: continue
        _done2.add(im.name); w_,h_=im.size
        if w_<64: continue
        px_=np.array(im.pixels[:],dtype=np.float32).reshape(h_,w_,4); a_=px_[...,3]; e_=a_.copy(); er=max(1,round(min(w_,h_)*0.006))
        for d_ in range(1,er+1):
            for ax in (0,1): e_=np.minimum(e_,np.minimum(np.roll(a_,d_,ax),np.roll(a_,-d_,ax)))
        px_[...,3]=e_; im.pixels[:]=px_.ravel(); im.update()
# 15d. row 14 (429): the window light S14 is lit from (key from screen-left): a mullioned warm patch on the wall and the floor,
#      lined up with the dresser shadow direction; additive emission, no ink.
_wm=bpy.data.materials.new('NX_winpatch'); _wm.use_nodes=True; _wn=_wm.node_tree.nodes; _wl=_wm.node_tree.links
for _x in list(_wn): _wn.remove(_x)
_wt=_wn.new('ShaderNodeTexImage'); _wt.image=bpy.data.images.load(ST+'/fx_window.png')
_we=_wn.new('ShaderNodeEmission'); _we.inputs[0].default_value=(1.0,0.80,0.55,1); _we.inputs['Strength'].default_value=0.9
_wtr=_wn.new('ShaderNodeBsdfTransparent'); _wmx=_wn.new('ShaderNodeMixShader'); _wad=_wn.new('ShaderNodeAddShader'); _wo=_wn.new('ShaderNodeOutputMaterial')
_wl.new(_wt.outputs['Alpha'],_wmx.inputs[0]); _wl.new(_wtr.outputs[0],_wmx.inputs[1]); _wl.new(_wad.outputs[0],_wmx.inputs[2])
_wl.new(_wtr.outputs[0],_wad.inputs[0]); _wl.new(_we.outputs[0],_wad.inputs[1]); _wl.new(_wmx.outputs[0],_wo.inputs[0])
def _patch(name,cam,f,sx,sy,size,skew):
    sc.frame_set(f); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
    tr,br,bl,tl=[cam.matrix_world@v for v in cam.data.view_frame(scene=sc)]; o=cam.matrix_world.translation
    p=bl+(br-bl)*sx+(tl-bl)*sy; d=(p-o).normalized()
    hit,loc,nrm,_i,_ob,_m=sc.ray_cast(dg,o,d)
    if not hit: print('NX patch miss',name); return None
    bpy.ops.mesh.primitive_plane_add(size=size); pl=bpy.context.active_object; pl.name=name; pl.data.materials.append(_wm)
    pl.location=loc+nrm*0.01; pl.rotation_euler=nrm.to_track_quat('Z','Y').to_euler(); pl.scale=(1.0,skew,1.0)
    pl.visible_shadow=False; pl.pass_index=3
    pl.hide_render=True; pl.keyframe_insert('hide_render',frame=0); pl.hide_render=False; pl.keyframe_insert('hide_render',frame=1322); pl.hide_render=True; pl.keyframe_insert('hide_render',frame=1396)
    return pl
_S14_PATCHED=[False]
def _win14(n):
    if n!='S14' or _S14_PATCHED[0]: return
    _S14_PATCHED[0]=True; c=O['cam_S14']
    _patch('NX_win_wall',c,sc.frame_current,0.30,0.86,1.1,1.25); _patch('NX_win_floor',c,sc.frame_current,0.62,0.10,1.3,0.7)
    bpy.context.view_layer.update()
def _spark17(n):
    if n!='S17': return
    c=O['cam_S17']; tl_=[o for o in bpy.data.objects if o.name.startswith('T_') and o.type=='MESH' and 'tree' in o.name.lower()]
    d=(tl_[0].matrix_world.translation-c.matrix_world.translation).length if tl_ else 12.0
    _on_screen(spark,c,sc.frame_current,0.5,0.62,d*0.8); spark.scale=(2.6,2.6,2.6)
_shot_setup_r7=shot_setup
def shot_setup(n):
    _shot_setup_r7(n); _win14(n); _spark17(n)

# 16. aerial haze never touches the sky (Lyon, Nov 30): the base compositor mixed every sky 42-50 % toward a fixed haze colour
#     because the world background has Mist = 1. fac = Mist x strength x (Mist < 0.995); strength by mood (night 0.30, else 0.40).
_hm=N['Math']; _hsrc=_hm.inputs[0].links[0].from_socket
_lt=_n('CompositorNodeMath',operation='LESS_THAN',name='NX_hazesky'); _lt.inputs[1].default_value=0.995; L.new(_hsrc,_lt.inputs[0])
_hm2=_n('CompositorNodeMath',operation='MULTIPLY',name='NX_hazemask'); L.new(_hm.outputs[0],_hm2.inputs[0]); L.new(_lt.outputs[0],_hm2.inputs[1])
for l_ in list(L):
    if l_.from_socket==_hm.outputs[0] and l_.to_node!=_hm2: _to=l_.to_socket; L.remove(l_); L.new(_hm2.outputs[0],_to)
def _haze(n):
    N['Math'].inputs[1].default_value=0.30 if n in NIGHT else 0.40
_shot_setup_r8=shot_setup
def shot_setup(n):
    _shot_setup_r8(n); _haze(n)

# 17. row 9 (round 10): the navy tunics read flat because the card ink key (Map Range 0.022-0.036 on linear luminance)
#     classed the whole dark-navy garment as INK, so it rendered as the flat ink emission and the stripes never showed.
#     Patterned garments: ink key lowered to true ink only (0.003-0.006), key fed from the striped colour, pinstripe pitch
#     36 per card width (about 8-10 px at 1080 on S05/S07 torsos).
for m in bpy.data.materials:
    if not m.get('nx_pat_done') or not m.name.startswith(tuple(PAT)): continue
    nt_=m.node_tree
    mr_=[x for x in nt_.nodes if x.type=='MAP_RANGE']; bw_=[x for x in nt_.nodes if x.type=='RGBTOBW']
    mx_=[x for x in nt_.nodes if x.type=='MIX' and x.blend_type=='ADD']
    if mr_: mr_[0].inputs[1].default_value=0.003; mr_[0].inputs[2].default_value=0.006
    if bw_ and mx_:
        for b_ in bw_:
            if b_.inputs[0].links and b_.inputs[0].links[0].from_node.type=='TEX_IMAGE' and b_.outputs[0].links and b_.outputs[0].links[0].to_node.type=='MAP_RANGE':
                nt_.links.new(mx_[0].outputs[2],b_.inputs[0])
    for x in nt_.nodes:
        if x.type=='MATH' and x.operation=='MULTIPLY' and abs(x.inputs[1].default_value-70)<1e-6: x.inputs[1].default_value=36
    for x in nt_.nodes:   # pinstripe amplitude x3: backlit S05/S07 torsos kept them below what reads at 2x zoom
        if x.type=='MATH' and x.operation=='MULTIPLY' and abs(x.inputs[1].default_value-0.44)<1e-4: x.inputs[1].default_value=1.3

# 18. round 10 verifier fixes
# 18a row 17: the S18 steam card sat behind the vendor's head with no mug in frame (read as head smoke). Steam removed;
#     the three other FX cards (sawdust, snow burst, spark) carry the row.
if O.get('NX_fx_steam'):
    _st=O['NX_fx_steam']
    if _st.animation_data and _st.animation_data.action:
        for fc in list(_st.animation_data.action.fcurves):
            if fc.data_path=='hide_render': _st.animation_data.action.fcurves.remove(fc)
    _st.hide_render=True
# 18b row 20: 1947 read as '19477 9..': extruded glyph sides overlapped at S09's oblique angle and a second year numeral
#     sat right behind. Per shot: the nearest numeral in view turns to face the camera (yaw), shallower extrude, wider
#     spacing; any other numeral whose screen box overlaps it is hidden for that shot.
from bpy_extras.object_utils import world_to_camera_view as _w2cv
_YR=[o for o in bpy.data.objects if o.name.startswith('NX_yr') and o.type=='FONT']
_YR0={o.name:(o.rotation_euler.copy(),o.hide_render) for o in _YR}
_YRS={o.name:o.scale.copy() for o in _YR}
_YRL={o.name:o.location.copy() for o in _YR}
for o in _YR: o.data.extrude=0.20; o.data.space_character=1.32; o.data.offset=0.07
def _yrbox(o,cam):
    pts=[_w2cv(sc,cam,o.matrix_world@Vector(c)) for c in o.bound_box]
    return min(p.x for p in pts),max(p.x for p in pts),min(p.y for p in pts),max(p.y for p in pts),min(p.z for p in pts)
def _years(n):
    cam=O['cam_'+n]
    for o in _YR: o.rotation_euler=_YR0[o.name][0].copy(); o.hide_render=_YR0[o.name][1]; o.scale=_YRS[o.name].copy(); o.location=_YRL[o.name].copy()
    bpy.context.view_layer.update()
    vis=[]
    for o in _YR:
        x0,x1,y0,y1,z=_yrbox(o,cam)
        if z>0 and x1>0 and x0<1 and y1>0 and y0<1: vis.append((z,o,(x0,x1,y0,y1)))
    if not vis: return
    vis.sort(key=lambda t:t[0]); z0,o0,b0=vis[0]
    d=cam.matrix_world.translation-o0.matrix_world.translation
    o0.rotation_euler.z=math.atan2(d.x,-d.y)   # text faces -Y in its local frame after the 90 deg X tilt -> face camera
    bpy.context.view_layer.update(); x0,x1,_,_,_=_yrbox(o0,cam); w=x1-x0
    if w>0.80 or x0<0.05 or x1>0.95:
        o0.scale=_YRS[o0.name]*min(1.0,0.70/max(w,1e-3)); bpy.context.view_layer.update()
        x0,x1,_,_,_=_yrbox(o0,cam); dist=(cam.matrix_world.translation-o0.matrix_world.translation).length
        fw=2*dist*math.tan(cam.data.angle_x/2) if cam.data.sensor_fit!='VERTICAL' else 2*dist*math.tan(cam.data.angle_y/2)*sc.render.resolution_x/sc.render.resolution_y
        rgt=(cam.matrix_world.to_3x3()@Vector((1,0,0))); rgt.z=0; rgt.normalize()
        o0.location=o0.location+rgt*((0.5-(x0+x1)/2)*fw); bpy.context.view_layer.update()
    for z,o,b in vis[1:]:
        if b[0]<b0[1] and b[1]>b0[0] and b[2]<b0[3] and b[3]>b0[2]: o.hide_render=True
    bpy.context.view_layer.update()
# 18c row 20: '21 m' as a 3D prop in S16, not only sign text: gold extruded numerals standing on the paving, front right.
_cu=bpy.data.curves.new('NX_h21','FONT'); _cu.body='21 m'; _cu.font=FONT; _cu.size=1.0; _cu.extrude=0.10; _cu.bevel_depth=0.01; _cu.align_x='CENTER'
H21=bpy.data.objects.new('NX_h21',_cu); sc.collection.objects.link(H21); H21.data.materials.append(bpy.data.materials['NX_num']); H21.data.materials.append(bpy.data.materials['NX_ink'])
_so=H21.modifiers.new('ink','SOLIDIFY'); _so.thickness=0.02; _so.offset=1; _so.use_flip_normals=True; _so.material_offset=1
H21.hide_render=True; H21.pass_index=3
def _h21(n):
    H21.hide_render=(n!='S16')
    if n!='S16': return
    cam=O['cam_S16']; d=(O['T_sign'].matrix_world.translation-cam.matrix_world.translation).length*0.75
    Hd=2*d*math.tan(cam.data.angle_y/2) if cam.data.sensor_fit=='VERTICAL' else 2*d*math.tan(cam.data.angle_x/2)*sc.render.resolution_y/sc.render.resolution_x
    s=0.06*Hd/0.72; H21.scale=(s,s,s)
    _on_screen(H21,cam,sc.frame_current,0.52,0.10,d)
    zg=O['S16_visM'].matrix_world.translation.z if O.get('S16_visM') else 0.0
    o_=cam.matrix_world.translation; v_=(H21.location-o_)
    if v_.z<-1e-4: H21.location=o_+v_*((zg-o_.z)/v_.z)   # slide along the view ray onto the paving
    dd=cam.matrix_world.translation-H21.location
    H21.rotation_euler=(math.radians(90),0,math.atan2(dd.x,-dd.y))
# 18d row 13: S16 is a day exterior but the cast stands in the canopy's shadow, so no character silhouettes read.
#     The big tree meshes stop casting sun shadows in S16 only (their own blob twin stays), restored for other shots.
_TREEB=[o for o in bpy.data.objects if o.type=='MESH' and o.name.startswith('T_t26_c')]
_TREEB0={o.name:o.visible_shadow for o in _TREEB}
def _tshade(n):
    for o in _TREEB: o.visible_shadow=False if n=='S16' else _TREEB0[o.name]
_shot_setup_r9=shot_setup
def shot_setup(n):
    _shot_setup_r9(n); _years(n); _h21(n); _tshade(n)
print('NX r10 trees',[o.name for o in _TREEB][:12])
# 18e row 28: the S01 commando's lower leg 'floated': the leg renders whole, but the tree cone's semi-transparent needle edge
#     in front of the knee claimed the object-index pass (alpha >= 0.5), so the character matte (ink ring + rim) broke
#     there and the dark leg vanished into the deck. Index/depth passes now come from near-opaque surfaces only.
vl.pass_alpha_threshold=0.99
#     Root cause was geometry: the dragged tree (parented to the commando, base 0.09 m behind him) put its bottom cone tier
#     in front of his knee. The tree sits 0.55 m further back (away from cam_S01), so both legs read whole in front of it.
if O.get('S01_tree_base'):
    _tb=O['S01_tree_base']; _mw=_tb.matrix_world.copy(); _mw.translation=_mw.translation+Vector((0.10,0.55,0)); _tb.matrix_world=_mw
# 18f row 11: the key rim read as the same pale blue as the even sticker rim (night KEYCOL was moon blue), so the light had no
#     side. Night beats are keyed by the amber deck lantern (recipe 2.3 indigo + amber): key rim amber, 5 px at 1080, so the
#     lit side carries a warm edge and the shadow side keeps only the cool sticker rim. S02 night haze back to 0.42 (palette
#     row 26: the unhazed S02 sky drifted 24 deg from Rick's night family).
for _n_ in ('S01','S02','S03','S04','S06','S07'): KEYCOL[_n_]=(1.0,0.62,0.28,1)
def _keyrim10(n):
    px=max(1,round(5*sc.render.resolution_x*sc.render.resolution_percentage/100/1080))
    N['NX_kL'].inputs['X'].default_value=px; N['NX_kR'].inputs['X'].default_value=-px
    N['NX_keyrim'].inputs[2].default_value=KEYCOL.get(n,(1.0,0.93,0.78,1))
    N['NX_hazesky'].inputs[1].default_value=1.01 if n=='S02' else 0.995   # S02 keeps its pre-Lyon hazed sky (row 26 palette)
_shot_setup_r10=shot_setup
def shot_setup(n):
    _shot_setup_r10(n); _keyrim10(n)

# 19. round 11 (verifier round 10)
# 19a row 17: the S17 spark card's dark ring read 13 px against the 2-3 px FX border: ring thinned in the texture.
_spx=[x for x in spark.data.materials[0].node_tree.nodes if x.type=='TEX_IMAGE'][0]; _spx.image=bpy.data.images.load(ST+'/fx_spark_b.png')
# 19b row 9: pinstripes still too faint after the grade (S05-S07): wider, brighter lines.
for m in bpy.data.materials:
    if not m.get('nx_pat_done') or not m.name.startswith(tuple(PAT)): continue
    for x in m.node_tree.nodes:
        if x.type=='MATH' and x.operation=='POWER' and abs(x.inputs[1].default_value-9.0)<1e-6: x.inputs[1].default_value=4.0
        if x.type=='MATH' and x.operation=='MULTIPLY' and abs(x.inputs[1].default_value-1.3)<1e-4: x.inputs[1].default_value=3.0
# 19c row 11: key-side rim clearly stronger and warmer than the even sticker rim (the verifier still read them as one).
for _n_ in ('S01','S02','S03','S04','S06','S07'): KEYCOL[_n_]=(1.0,0.52,0.12,1)
def _rim11(n):
    px=max(1,round(6*sc.render.resolution_x*sc.render.resolution_percentage/100/1080))
    N['NX_kL'].inputs['X'].default_value=px; N['NX_kR'].inputs['X'].default_value=-px
    if n in NIGHT and n!='S05': N['NX_rimfac'].inputs[1].default_value=0.20
# 19d row 13: the '21 m' prop hid the S16 sun shadows (they fall right and back of the feet): prop drops to the bottom edge.
def _h21b(n):
    if n!='S16': return
    cam=O['cam_S16']; d=(O['T_sign'].matrix_world.translation-cam.matrix_world.translation).length*0.62
    Hd=2*d*math.tan(cam.data.angle_y/2) if cam.data.sensor_fit=='VERTICAL' else 2*d*math.tan(cam.data.angle_x/2)*sc.render.resolution_y/sc.render.resolution_x
    s=0.05*Hd/0.72; H21.scale=(s,s,s)
    _on_screen(H21,cam,sc.frame_current,0.50,0.035,d)
    zg=O['S16_visM'].matrix_world.translation.z if O.get('S16_visM') else 0.0
    o_=cam.matrix_world.translation; v_=(H21.location-o_)
    if v_.z<-1e-4: H21.location=o_+v_*((zg-o_.z)/v_.z)
    dd=cam.matrix_world.translation-H21.location; H21.rotation_euler=(math.radians(90),0,math.atan2(dd.x,-dd.y))
_shot_setup_r10b=shot_setup
_F26={_fn:O[_fn].data.energy for _fn in ('T_fill26_0','T_fill26_1') if O.get(_fn)}
def shot_setup(n):
    _shot_setup_r10b(n); _rim11(n); _h21b(n)
    if n=='S16':   # 19e row 13: dusk sun strong enough for one hard silhouette per character, from screen-left and BEYOND the
        SUN.data.energy=5.0; SUN.data.color=(1.0,0.86,0.70); sc.world.node_tree.nodes['Background'].inputs[1].default_value=0.45   # cast, so the silhouettes fall toward camera-right onto visible paving
        c=O['cam_S16']; m3=c.matrix_world.to_3x3()
        f=m3@Vector((0,0,-1)); f.z=0; f.normalize(); r=m3@Vector((1,0,0)); r.z=0; r.normalize()
        el=math.radians(34); h=(-r*0.85+f*0.55).normalized(); ts=Vector((h.x*math.cos(el),h.y*math.cos(el),math.sin(el)))
        SUN.rotation_euler=ts.to_track_quat('Z','Y').to_euler(); T_SUN.location=ts*4000.0
        for _fn in ('T_fill26_0','T_fill26_1'):   # the two 9000 W S16 fills flattened the paving; sun shadows need a dark side
            if O.get(_fn): O[_fn].data.energy=600.0
    else:
        for _fn in ('T_fill26_0','T_fill26_1'):
            if O.get(_fn): O[_fn].data.energy=_F26.get(_fn,O[_fn].data.energy)
        SUN.data.color=(1.0,1.0,1.0)

# 20. round 12 row 17: four named FX cards (435 target 4) after the S18 steam was cut: funnel smoke puffs on the S12 crossing,
#     the same flat inked puff card (thin 3 px border), rising off the red funnel 1180-1214.
_fun=O['P_funnel']; _fw=max(_fun.dimensions.x,_fun.dimensions.y)*max(_fun.matrix_world.to_scale())
smoke12,sm_c=fxcard('NX_fx_smoke12',ST+'/fx_steam_b.png',1.0,[(1188,1208)]); sm_c.target=O['cam_S12']; smoke12.pass_index=3
_s_=max(1.0,_fw*5.5); smoke12.scale=(_s_,_s_,_s_)
for _f in range(1178,1216,2):
    sc.frame_set(_f); _bb=[_fun.matrix_world@Vector(c) for c in _fun.bound_box]; _top=max(v.z for v in _bb)
    _cx=sum(v.x for v in _bb)/8; _cy=sum(v.y for v in _bb)/8
    smoke12.location=(_cx-0.02*(_f-1180)*_fw, _cy, _top+_s_*0.30+0.03*(_f-1180)*_fw); smoke12.keyframe_insert('location',frame=_f)

# 21. round 12b (verifier round 11: rows 17, 18, 20, 28)
# 21a rows 18/28: noodle arms that read as curves. A SIMPLE_DEFORM bend about local Y bends along local Z, so an arm drawn
#     along the card's X (the S16 point_out gag arm) stayed a straight rod however far it bent. Those cards get an origin
#     empty turned 90 deg about Y, so the bend runs along the drawn arm. Plain arm cards 48 -> 72 deg (48 still read as rods).
def _armaxis_x(ob):
    for m in ob.data.materials:
        for t in [x for x in m.node_tree.nodes if x.type=='TEX_IMAGE'] if m and m.node_tree else []:
            im=t.image; w,h=im.size
            if w<64: continue
            a=np.array(im.pixels[:],dtype=np.float32).reshape(h,w,4)[...,3]; ys,xs=np.where(a>0.5)
            if len(xs): return (xs.max()-xs.min())>(ys.max()-ys.min())*1.5
    return False
for ob in [o for o in bpy.data.objects if o.type=='MESH' and o.modifiers.get('NX_bend')]:
    bd=ob.modifiers['NX_bend']
    if '_pose_' not in ob.name: bd.angle=math.copysign(math.radians(float(os.environ.get('NXBEND12','72'))),bd.angle if bd.angle else 1.0)
    if 'point_out' in ob.name and _armaxis_x(ob):
        em=bpy.data.objects.new(ob.name+'_bendax',None); ob.users_collection[0].objects.link(em)
        em.parent=ob; em.location=(0,0,0); em.rotation_euler=(0,math.radians(90),0)
        bd.origin=em; bd.angle=math.radians(80)
# 21b rows 18/28: smear frames. Two lagged, faded ghost copies trail the S16 stretch (1603-1609, fanned bend) and the
#     S10 saw stroke (1008-1014); visible only on those frames.
def _ghostmat(m,k):
    g=m.copy(); g.name=m.name+f'_gh{k}'; nt_=g.node_tree; ln=nt_.links
    for x in nt_.nodes:
        if x.type=='MIX_SHADER' and x.inputs[0].links and x.inputs[0].links[0].from_socket.name=='Alpha':
            s_=x.inputs[0].links[0].from_socket; mm=nt_.nodes.new('ShaderNodeMath'); mm.operation='MULTIPLY'; mm.inputs[1].default_value=k
            ln.new(s_,mm.inputs[0]); ln.new(mm.outputs[0],x.inputs[0]); return g
    out=[x for x in nt_.nodes if x.type=='OUTPUT_MATERIAL'][0]; s_=out.inputs['Surface'].links[0].from_socket
    tr=nt_.nodes.new('ShaderNodeBsdfTransparent'); mx=nt_.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value=k
    ln.new(tr.outputs[0],mx.inputs[1]); ln.new(s_,mx.inputs[2]); ln.new(mx.outputs[0],out.inputs['Surface']); g.blend_method='HASHED'
    return g
def _ghost(ob,lag,k,a,b,dbend=0.0):
    g=ob.copy(); g.name=ob.name+f'_ghost{lag}'
    for c in ob.users_collection: c.objects.link(g)
    if ob.animation_data and ob.animation_data.action:
        act=ob.animation_data.action.copy(); g.animation_data.action=act
        for fc in list(act.fcurves):
            if fc.data_path=='hide_render': act.fcurves.remove(fc); continue
            for kp in fc.keyframe_points: kp.co.x+=lag; kp.handle_left.x+=lag; kp.handle_right.x+=lag
    g.data=ob.data.copy(); g.data.materials.clear()
    for m in ob.data.materials: g.data.materials.append(_ghostmat(m,k) if m else None)
    bd=g.modifiers.get('NX_bend')
    if bd: bd.angle+=math.radians(dbend)
    g.hide_render=True; g.keyframe_insert('hide_render',frame=0); g.hide_render=False; g.keyframe_insert('hide_render',frame=a)
    g.hide_render=True; g.keyframe_insert('hide_render',frame=b+1)
    for fc in g.animation_data.action.fcurves:
        if fc.data_path=='hide_render':
            for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
    return g
_GH=[]
for nm in ('S16_visW_arm1_arm_pose_point_out','S16_visW_arm1_arm_pose_point_out_m'):
    if O.get(nm):
        _GH+= [_ghost(O[nm],2,0.50,1603,1609,-22),_ghost(O[nm],4,0.28,1603,1609,-44)]
if O.get('W_saw'):
    _GH+= [_ghost(O['W_saw'],1,0.50,1008,1014),_ghost(O['W_saw'],2,0.28,1008,1014)]
print('NX ghosts',[g.name for g in _GH])
# 21c row 18: comic flood. On the S16 stretch gag (1603-1610) the background floods flat warm yellow with orange speed rays
#     behind the cast (character matte + ink ring stay on top).
_fim=_n('CompositorNodeImage'); _fim.image=bpy.data.images.load(ST+'/fx_flood12.png')
_fsc=_n('CompositorNodeScale'); _fsc.space='RENDER_SIZE'; _fsc.frame_method='CROP'; L.new(_fim.outputs['Image'],_fsc.inputs[0])
_fiv=_n('CompositorNodeMath',operation='SUBTRACT',use_clamp=True); _fiv.inputs[0].default_value=1.0; L.new(union,_fiv.inputs[1])
_ffac=_n('CompositorNodeMath',operation='MULTIPLY',name='NX_floodfac'); L.new(_fiv.outputs[0],_ffac.inputs[0])
_ffac.inputs[1].default_value=0.0; _ffac.inputs[1].keyframe_insert('default_value',frame=0)
_ffac.inputs[1].default_value=1.0; _ffac.inputs[1].keyframe_insert('default_value',frame=1603)
_ffac.inputs[1].default_value=0.0; _ffac.inputs[1].keyframe_insert('default_value',frame=1611)
for fc in (sc.node_tree.animation_data.action.fcurves if sc.node_tree.animation_data and sc.node_tree.animation_data.action else []):
    if 'NX_floodfac' in fc.data_path:
        for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
_fin3=comp.inputs['Image'].links[0].from_socket
_fmx=_n('CompositorNodeMixRGB',name='NX_flood'); L.new(_ffac.outputs[0],_fmx.inputs[0]); L.new(_fin3,_fmx.inputs[1]); L.new(_fsc.outputs[0],_fmx.inputs[2])
L.new(_fmx.outputs[0],comp.inputs['Image'])
# 21d row 17: spark burst = open star of rays on the treetop (the round-11 card hid it under a white disc); snow burst = an
#     open ring of inked snow clumps around the fallen trunk at ground level (round 11: a flat grey star over the tree).
_spx.image=bpy.data.images.load(ST+'/fx_spark_c.png')
_snx=[x for x in snow.data.materials[0].node_tree.nodes if x.type=='TEX_IMAGE'][0]; _snx.image=bpy.data.images.load(ST+'/fx_snowburst_c.png')
for _fx in (spark,snow):
    for x in _fx.data.materials[0].node_tree.nodes:
        if x.type=='EMISSION': x.inputs['Strength'].default_value=max(1.0,x.inputs['Strength'].default_value)
_on_screen(snow,O['cam_S10'],1055,0.5,0.37,_dS)
def _spark12(n):
    if n!='S17': return
    c=O['cam_S17']; tl_=[o for o in bpy.data.objects if o.name.startswith('T_') and o.type=='MESH' and 'tree' in o.name.lower()]
    d=(tl_[0].matrix_world.translation-c.matrix_world.translation).length if tl_ else 12.0
    _on_screen(spark,c,sc.frame_current,0.5,0.775,d*0.8); spark.scale=(1.7,1.7,1.7)
# 21e row 20: "1947" and "21 m" in a heavy sans (Inter ExtraBold) with no outline offset: the 0.07 offset on Montserrat
#     self-intersected (see-through faces, wedge "1"), and the thin "1" in "21 m" read as "i".
FONTB=bpy.data.fonts.load(os.path.join(ST,'Inter-ExtraBold.otf'))
for o in _YR+[H21]: o.data.font=FONTB; o.data.offset=0.0
_shot_setup_r11=shot_setup
def shot_setup(n):
    _shot_setup_r11(n); _spark12(n)

# 22. round 13 (verifier round 12: rows 18, 28)
# 22a the S16 point_out gag arm is only visible from 1612/1613, so the 1598-1610 stretch, its ghosts and the flood all fell
#     on frames where the drawn arm was hidden (1607 showed ghosts with no arm). Stretch re-timed to the visible window:
#     1.0 @1612 -> 1.6 @1617 -> 2.2 @1621, held to 1650, back by 1662. Ghosts 1614-1620, flood 1614-1621, smear still 1618.
# 22b the 80 deg bend about the shoulder + 2.2x X stretch flattened into a straight rod with a hooked V end. The bend now
#     centres mid-arm (origin empty at the arm's midpoint) at 45 deg, so the stretched arm reads as one smooth sag.
for nm in ('S16_visW_arm1_arm_pose_point_out','S16_visW_arm1_arm_pose_point_out_m'):
    a_=O.get(nm)
    if not a_: continue
    act=a_.animation_data.action
    for fc in list(act.fcurves):
        if fc.data_path=='scale': act.fcurves.remove(fc)
    s0=a_.scale.copy(); s0.x=1.0 if abs(s0.x-2.2)<1e-3 else s0.x
    for f_,k_ in ((1610,1.0),(1617,1.5),(1621,1.9),(1660,1.9),(1670,1.0)):   # r16: 2.2 -> 1.9, the hand stops at visM's cheek, not inside his head   # r14: gag beat 1610-1672 (row 18 needs 60-120 f)
        a_.scale=(k_,1.0,1.0+(k_-1)*0.15); a_.keyframe_insert('scale',frame=f_)
    bd=a_.modifiers.get('NX_bend')
    if bd and bd.origin: bd.origin.location=(0.21,0,0); bd.angle=math.radians(45)
_rm=[g for g in _GH if g.name.startswith('S16_')]; _GH=[g for g in _GH if not g.name.startswith('S16_')]
for g in _rm: bpy.data.objects.remove(g,do_unlink=True)
for nm in ('S16_visW_arm1_arm_pose_point_out','S16_visW_arm1_arm_pose_point_out_m'):
    if O.get(nm): _GH+= [_ghost(O[nm],2,0.55,1614,1620,-14),_ghost(O[nm],4,0.32,1614,1620,-28)]
_fcs=[fc for fc in sc.node_tree.animation_data.action.fcurves if 'NX_floodfac' in fc.data_path]
for fc in _fcs:
    while len(fc.keyframe_points): fc.keyframe_points.remove(fc.keyframe_points[0])
for f_,v_ in ((0,0.0),(1614,1.0),(1622,0.0)):
    _ffac.inputs[1].default_value=v_; _ffac.inputs[1].keyframe_insert('default_value',frame=f_)
for fc in [fc for fc in sc.node_tree.animation_data.action.fcurves if 'NX_floodfac' in fc.data_path]:
    for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
# 22c row 28: the saw moves 2-4 cm a frame, so lagged ghosts sat exactly under it (1012 looked like 996). Saw ghosts now
#     trail along the stroke by 0.16 m and 0.32 m (smear-frame exaggeration, 1008-1014 only).
for g in _GH:
    if g.name.startswith('W_saw_ghost'):
        k_=int(g.name[-1]); g.delta_location=(-0.16*k_,0,0)
print('NX r13 ghosts',[g.name for g in _GH])
# 22d round 14 rows 18/28: drawn single-limb pose cards (up, dip, fling, palm, wave, walk swings) were left at 0 deg after
#     round 8, so most on-screen arms stayed straight rods. They now bend 40 deg about the midpoint of the drawn arm, along the
#     arm's own long axis (origin empty per card). Crossed arms, hands-on-belly and claps keep their drawn shape.
_BENDP=('up','dip','fling','palm','wave_a','wave_b','wabrf','wabrn','wanmf','wanmn','wanmt')
import re as _re
def _armbox(ob):
    for m in ob.data.materials:
        if not (m and m.node_tree): continue
        for t in [x for x in m.node_tree.nodes if x.type=='TEX_IMAGE']:
            im=t.image; w,h=im.size
            if w<64: continue
            a=np.array(im.pixels[:],dtype=np.float32).reshape(h,w,4)[...,3]; ys,xs=np.where(a>0.5)
            if len(xs): return xs.min()/w,xs.max()/w,ys.min()/h,ys.max()/h
    return None
_nb=0
for ob in [o for o in bpy.data.objects if o.type=='MESH' and o.modifiers.get('NX_bend') and '_arm_pose_' in o.name]:
    mm=_re.search(r'_arm_pose_([a-z_]+?)(\d*)(_m)?(_L)?$',ob.name)
    if not mm or mm.group(1) not in _BENDP: continue
    bx=_armbox(ob)
    if not bx: continue
    x0,x1,y0,y1=bx; vs=[v.co for v in ob.data.vertices]
    X0,X1=min(v.x for v in vs),max(v.x for v in vs); Z0,Z1=min(v.z for v in vs),max(v.z for v in vs)
    cx=X0+(X1-X0)*(x0+x1)/2; cz=Z0+(Z1-Z0)*(y0+y1)/2
    em=bpy.data.objects.new(ob.name+'_bendax',None); ob.users_collection[0].objects.link(em); em.parent=ob
    if (x1-x0)>(y1-y0)*1.2: em.location=(cx,0,0); em.rotation_euler=(0,math.radians(90),0)
    else: em.location=(0,0,cz)
    bd=ob.modifiers['NX_bend']; bd.origin=em
    sgn=1 if ('arm1' in ob.name or '_L' in ob.name) else -1
    bd.angle=math.radians(40)*sgn; _nb+=1
print('NX r14 pose bends',_nb)
# 22e the stretched gag arm read near-straight at 45 deg once stretched 2.2x: 75 deg about the arm midpoint.
for nm in ('S16_visW_arm1_arm_pose_point_out','S16_visW_arm1_arm_pose_point_out_m'):
    a_=O.get(nm); bd=a_.modifiers.get('NX_bend') if a_ else None
    if bd: bd.angle=math.radians(75)
# 22f the saw ghosts trailed along world X, which is near the S10 camera's depth axis: trail along the camera's right axis.
_cr=(O['cam_S10'].matrix_world.to_3x3()@Vector((1,0,0))); _cr.z=0; _cr.normalize()
for g in _GH:
    if g.name.startswith('W_saw_ghost'):
        k_=int(g.name[-1]); g.delta_location=tuple(-_cr*0.16*k_)
# 23. round 14 row 9: whole-garment patterns that read at 1080 on dark beats (verifier r11-r13: knit yoke a flat patch on a
#     black torso, pinstripes invisible, plaid speckle, rivets missing). One pattern layer per cast member, painted into the
#     garment colour over the whole torso (legs excluded), weighted by darkness so faces, shirts and badges stay clean.
#     1 pinstripe (offA, offB, dockA), 3 tartan (kidB, mayor), 4 rib knit with stitch rows (cmdo, kidA), 5 rivet rows (lordm),
#     6 apron stripes (vendor). The round-10 stripe layer is switched off so lines don't double.
# round 16 (verifier r15): pinstripes invisible on S05 and tartan/apron aliasing into speckle at 1080 -> fewer, bolder
#     lines; plum/red coats were too light for the darkness weight -> codes 3/6 weight darkness^1.2; quilting (7) for dockB/visW,
#     corduroy wale (8) for dockA, rivets (5) for visM's leather vest.
PAT2={'offA':1,'offB':1,'dockA':8,'dockB':7,'visW':7,'visM':5,'kidB':9,'mayor':3,'cmdo':4,'kidA':4,'lordm':5,'vendor':6}
PCOL={9:(0.86,0.70,0.30),7:(0.72,0.68,0.60),8:(0.55,0.42,0.28),1:(0.40,0.46,0.74),3:(0.16,0.03,0.04),4:(0.62,0.62,0.68),5:(0.85,0.62,0.22),6:(0.88,0.84,0.70)}
for m in bpy.data.materials:
    if m.get('nx_pat_done'):
        for x in m.node_tree.nodes:
            if x.type=='MATH' and x.operation=='MULTIPLY' and abs(x.inputs[1].default_value-3.0)<1e-4: x.inputs[1].default_value=0.0
def _pat2(m,code):
    if m.get('nx_pat2'): return
    nt_=m.node_tree; N_=nt_.nodes; L_=nt_.links
    b=[x for x in N_ if x.type=='BSDF_PRINCIPLED'][0]
    if not b.inputs['Base Color'].links: return
    src_=b.inputs['Base Color'].links[0].from_socket
    img=[x for x in N_ if x.type=='TEX_IMAGE'][0]
    tc=N_.new('ShaderNodeTexCoord'); sp=N_.new('ShaderNodeSeparateXYZ'); L_.new(tc.outputs['UV'],sp.inputs[0])
    def M(op,a,b_=None,v=None):
        n=N_.new('ShaderNodeMath'); n.operation=op
        (L_.new(a,n.inputs[0]) if not isinstance(a,(int,float)) else n.inputs[0].__setattr__('default_value',a))
        if b_ is not None: (L_.new(b_,n.inputs[1]) if not isinstance(b_,(int,float)) else n.inputs[1].__setattr__('default_value',b_))
        return n.outputs[0]
    def pp(a,f): return M('PINGPONG',M('MULTIPLY',a,f),0.5)
    X,Y=sp.outputs['X'],sp.outputs['Y']
    if code==1: v=M('POWER',M('MULTIPLY',pp(X,22),2.0),float(os.environ.get('NXPINP','26')))   # r21: thin lines (power 6 drew white bars, verifier r20)
    elif code in (3,9):   # r17: kidB tartan (9) in mustard: red lines on dark plum never read (verifier r16 row 9)
        _tf=float(os.environ.get('NXTARTF','4.5'))   # r19 (verifier r18: kidB plaid invisible, mayor plaid speckle): wider, bolder bands
        v=M('MAXIMUM',M('POWER',M('MULTIPLY',pp(X,_tf),2.0),2.5),M('POWER',M('MULTIPLY',pp(Y,_tf),2.0),2.5))
        v=M('MAXIMUM',M('MULTIPLY',v,0.95),M('MULTIPLY',M('POWER',M('MULTIPLY',pp(M('ADD',X,0.05),_tf),2.0),10.0),0.6))
    elif code==4:
        rib=M('POWER',M('MULTIPLY',pp(X,44),2.0),3.0)
        row=M('POWER',M('MULTIPLY',pp(M('ADD',M('MULTIPLY',Y,64),M('MULTIPLY',pp(X,44),0.8)),1.0),2.0),8.0)
        v=M('MAXIMUM',M('MULTIPLY',rib,0.45),M('MULTIPLY',row,0.8))
    elif code==5:
        fx=M('SUBTRACT',M('FRACT',M('MULTIPLY',X,18)),0.5); fy=M('SUBTRACT',M('FRACT',M('MULTIPLY',Y,18)),0.5)
        d=M('SQRT',M('ADD',M('MULTIPLY',fx,fx),M('MULTIPLY',fy,fy))); v=M('LESS_THAN',d,0.16)
    elif code==7:
        v=M('MAXIMUM',M('POWER',M('MULTIPLY',pp(M('ADD',X,Y),9),2.0),8.0),M('POWER',M('MULTIPLY',pp(M('SUBTRACT',X,Y),9),2.0),8.0))
    elif code==8: v=M('MULTIPLY',M('POWER',M('MULTIPLY',pp(X,26),2.0),2.0),0.7)
    else: v=M('GREATER_THAN',pp(X,6),0.25)   # r21 apron: flat two-colour stripes (r20 soft ramp read as a gradient grid)
    # torso only on combined body+legs cards (legs are the lower 62 % of the card)
    if '_blegs' in m.name: v=M('MULTIPLY',v,M('GREATER_THAN',Y,0.62))
    elif m.name.endswith('_body') and img.image:   # r22 (verifier r20 row 12: visM's rivets leaked onto his legs): legs = rows below the torso
        _w,_h=img.image.size; _a=np.array(img.image.pixels[:],dtype=np.float32).reshape(_h,_w,4)[...,3]>0.5; _wd=_a.sum(1)
        if _wd.max()>0:
            _top=np.where(_wd>0)[0].max(); _r=_top
            while _r>0 and not (_wd[_r]<0.45*_wd.max() and _r<_top-_h*0.15): _r-=1
            v=M('MULTIPLY',v,M('GREATER_THAN',Y,(_r+2)/_h))
    bw=N_.new('ShaderNodeRGBToBW'); L_.new(img.outputs['Color'],bw.inputs[0])
    dk=M('POWER',M('SUBTRACT',1.0,bw.outputs[0]),{9:0.6,3:1.0,6:1.0}.get(code,3.0))
    if code in (1,3):   # r21: weight by garment hue, not darkness (r20: stripes crossed shirt V, belt and buckle; tartan speckled)
        sc_=N_.new('ShaderNodeSeparateColor'); L_.new(img.outputs['Color'],sc_.inputs[0]); R_,G_,B_=sc_.outputs[0],sc_.outputs[1],sc_.outputs[2]
        hue_=M('SUBTRACT',B_,M('MAXIMUM',R_,G_)) if code==1 else M('SUBTRACT',R_,M('MAXIMUM',G_,B_))
        dk=M('MINIMUM',M('MAXIMUM',M('MULTIPLY',M('SUBTRACT',hue_,0.04),8.0),0.0),1.0)
    elif code==6:   # r22: the vendor's apron is the GREEN garment (r21 test: cream was only his bag): cream stripes on the green
        sc6=N_.new('ShaderNodeSeparateColor'); L_.new(img.outputs['Color'],sc6.inputs[0])
        dk=M('MINIMUM',M('MAXIMUM',M('MULTIPLY',M('SUBTRACT',M('SUBTRACT',sc6.outputs[1],M('MAXIMUM',sc6.outputs[0],sc6.outputs[2])),0.015),30.0),0.0),0.9)
    f=M('MINIMUM',M('MULTIPLY',v,dk),1.0)
    mx=N_.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MIX'; L_.new(f,mx.inputs[0]); L_.new(src_,mx.inputs[6])
    mx.inputs[7].default_value=(*PCOL[code],1)
    if code==4:   # r19 (verifier r18: the knit read as a rectangular patch): the cream yoke takes the same knit in navy lines
        f2=M('MINIMUM',M('MULTIPLY',v,M('POWER',bw.outputs[0],0.8)),1.0)
        mx2=N_.new('ShaderNodeMix'); mx2.data_type='RGBA'; mx2.blend_type='MIX'; L_.new(f2,mx2.inputs[0]); L_.new(mx.outputs[2],mx2.inputs[6])
        mx2.inputs[7].default_value=(0.10,0.13,0.24,1); mx=mx2
    for k_ in ('Base Color','Emission Color'):
        if b.inputs[k_].links and b.inputs[k_].links[0].from_socket==src_: L_.new(mx.outputs[2],b.inputs[k_])
    for x in N_:   # the ink key must see the patterned colour, or pattern lines on near-black cloth are keyed to flat ink
        if x.type=='RGBTOBW' and x.inputs[0].links and x.inputs[0].links[0].from_socket==src_ and x!=bw: L_.new(mx.outputs[2],x.inputs[0])
    m['nx_pat2']=code
_npat=0
for m in bpy.data.materials:
    # r17: _blegs cards are legs only (texture probe): walk-frame legs took the pinstripe and read as white ladders
    if not (m.node_tree and (m.name.endswith(('_btop','_body')) or '_btopq' in m.name) and any(x.type=='TEX_IMAGE' for x in m.node_tree.nodes)): continue   # r21: + quarter-view tops (S06 tunics had no stripes)
    code=PAT2.get(m.name.split('_')[0])
    if code: _pat2(m,code); _npat+=1
print('NX r14 pattern mats',_npat)
# 24. round 15, owner Nov 30 4:32 PM CT (realistic new actions + no interpenetration): S06 was a one-hand trunk drag with the
#     tip scraping the paving. Now both officers carry the 1942 tree overhead with BOTH hands up on the trunk line (offA 'up'
#     cards, offB 'clap_up_open' cards), the trunk axis keyed every 2 f through the midpoint of each officer's raised hands,
#     base end behind offB, cones held clear above both heads (cone underside >= 0.12 m over the head tops), a 2 cm
#     weight dip on each step. 606+ (swing down and plant) keeps the build's keys.
def _tophand(card):
    for m in card.data.materials:
        for t in [x for x in m.node_tree.nodes if x.type=='TEX_IMAGE'] if m and m.node_tree else []:
            im=t.image; w,h=im.size
            if w<64: continue
            a=np.array(im.pixels[:],dtype=np.float32).reshape(h,w,4)[...,3]; ys,xs=np.where(a>0.5)
            yt=ys.max(); xt=xs[ys>=yt-max(2,h//100)].mean()
            vs=[v.co for v in card.data.vertices]; X0,X1=min(v.x for v in vs),max(v.x for v in vs); Z0,Z1=min(v.z for v in vs),max(v.z for v in vs)
            return Vector((X0+(X1-X0)*xt/w,0,Z0+(Z1-Z0)*yt/h))
    return Vector((0,0,0))
_ARMS=float(os.environ.get('NXCARRYARM','1.7'))
_CARRY={'S06_offA':('up',),'S06_offB':('up',)}
_CC={}
for sd in ('arm-1','arm1'):
    src=O[f'S06_offA_{sd}_arm_pose_up']; nm=f'S06_offB_{sd}_arm_pose_up'
    if nm not in bpy.data.objects:
        cp=src.copy(); cp.name=nm; cp.animation_data_clear()
        for c_ in src.users_collection: c_.objects.link(cp)
        pa=O[f'S06_offB_ap{sd[3:]}']; cp.parent=pa; cp.matrix_parent_inverse=src.matrix_parent_inverse.copy()
        sc.frame_set(540); bpy.context.view_layer.update(); rel=O[f'S06_offA_ap{sd[3:]}'].matrix_world.inverted()@src.matrix_world
        cp.matrix_parent_inverse.identity(); cp.matrix_basis=rel
        cp.hide_render=True; cp.keyframe_insert('hide_render',frame=0)

for inst,(pz,) in _CARRY.items():
    for sd in ('arm-1','arm1'):
        grp={}
        for o_ in [x for x in bpy.data.objects if (x.name.startswith(f'{inst}_{sd}_arm_pose_') or x.name==f'{inst}_{sd}_arm') and not x.name.endswith(('_SHW','_bendax'))]:
            act=o_.animation_data.action if o_.animation_data else None
            if act: grp.setdefault(act.name,[]).append(o_)
        for an,obs in grp.items():
            act=bpy.data.actions[an]
            fc=next((f for f in act.fcurves if f.data_path=='hide_render'),None)
            if not fc: continue
            want=any(o_.name==f'{inst}_{sd}_arm_pose_{pz}' for o_ in obs)
            after=fc.evaluate(606)   # read BEFORE touching the window (shared actions bit round 15a)
            for kp in [k for k in fc.keyframe_points if 496<=k.co[0]<=605.6][::-1]: fc.keyframe_points.remove(kp)
            fc.keyframe_points.insert(496,0.0 if want else 1.0).interpolation='CONSTANT'
            fc.keyframe_points.insert(605.5,after).interpolation='CONSTANT'
            if want: _CC.setdefault(inst,[]).extend((o_,_tophand(o_)) for o_ in obs if o_.name==f'{inst}_{sd}_arm_pose_{pz}')
    for p_ in [O[f'{inst}_ap-1'],O[f'{inst}_ap1']]:
        act=p_.animation_data.action if p_.animation_data else None
        if act:
            for fc in act.fcurves:
                if fc.data_path=='rotation_euler':
                    for kp in [k for k in fc.keyframe_points if 496<=k.co[0]<=605][::-1]: fc.keyframe_points.remove(kp)
        # both hands close on the trunk (not a V with the tree floating between): each arm swings ~11 deg inward
        _ia=math.radians(float(os.environ.get('NXCARRYIN','11')))*(1 if p_.name.endswith('ap-1') else -1)
        p_.rotation_euler=(0,_ia,0); p_.keyframe_insert('rotation_euler',frame=496); p_.keyframe_insert('rotation_euler',frame=604)
        # arms reach UP past the cap so the trunk rides above the heads (loose-limb stretch, rule 432 noodle findings)
        p_.scale=(1,1,1); p_.keyframe_insert('scale',frame=495); p_.scale=(1,1,_ARMS); p_.keyframe_insert('scale',frame=496); p_.keyframe_insert('scale',frame=604)
        p_.scale=(1,1,1); p_.keyframe_insert('scale',frame=606)
        for fc in p_.animation_data.action.fcurves:
            if fc.data_path=='scale':
                for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
T42_=O['T_t42_base']; _act=T42_.animation_data.action
for fc in _act.fcurves:
    for kp in [k for k in fc.keyframe_points if 496<=k.co[0]<=605][::-1]: fc.keyframe_points.remove(kp)
# tree radius envelope along its local +Z (measured from the mesh, not guessed)
_DROP=float(os.environ.get('NXCARRYDROP','0.0'))   # r17: tried 0.03-0.12 to sink the tree onto the mittens; every drop put a face card through the trunk or the 4th cone (clipcheck), so it stays at the r16 height (no-clip rule wins)
_DROPA=float(os.environ.get('NXCARRYDROPA','0.0'))   # offB end stays put: its face card met the lower cones at any drop (clipcheck r17)
_TS=0.62   # 1942 tree 3.2 m -> ~2.0 m for the whole film: two 1.3 m officers can really carry it; still a full tree beside the later 1947 gift
T42_.scale=(_TS,_TS,_TS)
for fc in _act.fcurves:
    if fc.data_path=='scale': _act.fcurves.remove(fc); break
bpy.context.view_layer.update()
_Mi=T42_.matrix_world.inverted(); _tp=[]
for c in [T42_]+list(T42_.children_recursive):
    if c.type=='MESH': _tp+= [tuple(_Mi@(c.matrix_world@v.co)) for v in c.data.vertices]
_tp=np.array(_tp)*_TS; _tr=np.hypot(_tp[:,0],_tp[:,1])
def _rad(s_,w=0.18):
    m=(_tp[:,2]>s_-w)&(_tp[:,2]<s_+w); return float(_tr[m].max()) if m.any() else 0.05
def _hmid(inst):
    ps=[c.matrix_world@lp for c,lp in _CC.get(inst,[])]
    return sum(ps,Vector())/len(ps) if ps else O[inst].matrix_world.translation+Vector((0,0,1.9))
def _headtop(inst):
    h=O[inst+'_head']; return max((h.matrix_world@Vector(c)).z for c in h.bound_box)
# carry arms: straight-ish under the load (bend 12 deg instead of 40) so the grip point measured on the drawing is where it renders
for inst in ('S06_offA','S06_offB'):
    for sd in ('arm-1','arm1'):
        bd=O[f'{inst}_{sd}_arm_pose_up'].modifiers.get('NX_bend')
        if bd: bd.angle=math.copysign(math.radians(12),bd.angle)
# Round 15c: with the 2.0 m tree both officers carry it overhead, BOTH hands up under the trunk line: offB leads holding
# the trunk 5 cm from the cut end, offA behind holds under the upper branches. Trunk axis keyed every 2 f through the two
# grips (hands sink 2.5 cm on each step for weight). Head/body clearance from the branch envelope printed, must be >= 0.
_SB=0.05
_hd=[]; _cl=[]
for f in range(496,606,2):
    sc.frame_set(f); bpy.context.view_layer.update()
    _ga=_hmid('S06_offB'); _gb=_hmid('S06_offA')   # 15d: offA (front) holds the trunk end, tip runs back over offB's grip
    k=0.025*abs(math.sin(f*math.pi/7))
    pB=_gb+Vector((0,0,_rad(_SB,0.05)-0.01-_DROP-k)); sA=_SB+(_ga-_gb).length
    for _ in range(3):
        pA=_ga+Vector((0,0,_rad(sA,0.08)-0.02-_DROPA-k)); sA=_SB+(pA-pB).length
    d=(pA-pB); d.normalize(); base=pB-d*_SB
    T42_.location=base; T42_.keyframe_insert('location',frame=f)
    T42_.rotation_euler=d.to_track_quat('Z','Y').to_euler(); T42_.keyframe_insert('rotation_euler',frame=f)
    bpy.context.view_layer.update()
    for inst in ('S06_offA','S06_offB'):
        for part in ('_head','_body'):
            ob=O[inst+part]
            for c in ob.bound_box:
                w=ob.matrix_world@Vector(c); s_=(w-base).dot(d)
                if 0.0<s_<2.0: _cl.append(round((w-(base+d*s_)).length-_rad(s_,0.06),2))
    _hd.append(round(sA,2))
print('NX r15 S06 carry: offA grip along tree (m)',min(_hd),max(_hd),' min body/head clearance from branches (m)',min(_cl) if _cl else 'n/a')
# 25. round 16, owner Nov 30 22:34Z (text inside borders centred, balanced margins): the TIL KONGEN gift tag (S03 insert,
#     S18 stall) had the red line ~2 % from the right edge. Redrawn by mktag16.py: ink boxes centred right of the string hole,
#     side margins 13 % / 13 % and 22 % / 22 %, text block top 28 % vs bottom 28 %.
_tg=bpy.data.images.load(ST+'/tag_king_c.png',check_existing=True); _ntag=0
for m in bpy.data.materials:
    if not m.node_tree: continue
    for n in m.node_tree.nodes:
        if n.type=='TEX_IMAGE' and n.image and 'tag_king' in (n.image.name+bpy.path.basename(n.image.filepath)) and n.image!=_tg:
            n.image=_tg; _ntag+=1
print('NX r16 tag nodes',_ntag)
# 25b round 16 row 12: the sticker rim read ~7 px (white + cream bands) against Rick's 2-4 px. Dilate 4 -> 2.5 px at 1080.
_rimpx=float(os.environ.get('NXRIMPX','2.5'))
_ss16=shot_setup
def shot_setup(n,_p=_ss16):
    _p(n); N['NX_dil'].distance=max(2,round(_rimpx*sc.render.resolution_percentage/100*1440/1080))
# 25c round 16 clipcheck (owner 22:32Z, nothing through anything): the S18 vendor's torso card and mug arm passed through the
#     counter slab (card front y -22.55/-22.68 vs counter back edge -22.30). Vendor stands 0.38 m further back, behind the counter.
for o_ in [x for x in bpy.data.objects if x.name.startswith('S18_vendor') and x.parent is None]:
    o_.delta_location=(o_.delta_location[0],o_.delta_location[1]+0.38,o_.delta_location[2])
# 25d round 16 clipcheck: in S10 each two-man-saw handle sat inside its sawyer's torso card (same depth), so the saw ran
#     through both bodies. Tried: sawyers stepping out sideways (hands left the handles) and the saw moving forward (blade left
#     the trunk). Kept: each sawyer stands 0.30 m behind his handle, as a real sawyer does; blade stays in the kerf, hands on.
_cw=O['cam_S10'].matrix_world.to_quaternion()@Vector((0,0,-1)); _cw=Vector((_cw.x,_cw.y,0)).normalized()
for pre in ('S10_mayor','S10_lordm'):
    for o_ in [x for x in bpy.data.objects if x.name.startswith(pre) and x.parent is None]:
        o_.delta_location=Vector(o_.delta_location)+_cw*0.30
# 25e round 16 clip (verifier r15: "the mast runs straight up through the felled tree", S12 1200): the 13 m deck tree had
#     its axis 0.8 m off the mast line (radius 1.77 m) and its lower branches 1.4 m into the hull. Now 0.8x, laid beside the
#     mast (branches clear it by >= 0.1 m) and resting ON the deck (lowest branch at deck top + 0.02 m).
_pt=O['P_tree_base']; _pt.scale=(0.8,0.8,0.8); _pt.location=(-1.5,0.8+0.85,2.6+1.14)
# 25f round 16 clip: S16 a scatter rock intersected the gold "m" of the '21 m' prop (placed in screen space at the bottom
#     edge). Small loose props (< 0.6 m) whose box touches the numerals are left out of S16 only.
_hid21=[]
_ss16b=shot_setup
def shot_setup(n,_p=_ss16b):
    _p(n)
    for o_ in _hid21: o_.hide_render=False
    _hid21.clear()
    if n!='S16': return
    bpy.context.view_layer.update()
    def _bb(o_):
        ps=[o_.matrix_world@Vector(c) for c in o_.bound_box]; return [min(p[i] for p in ps) for i in range(3)],[max(p[i] for p in ps) for i in range(3)]
    a0,a1=_bb(H21)
    for o_ in bpy.data.objects:
        if o_.type!='MESH' or o_.hide_render or o_==H21 or o_.name.startswith(('S16_','cam_','NX_')) or max(o_.dimensions)>1.2: continue
        b0,b1=_bb(o_)
        if all(a0[i]-0.08<=b1[i] and b0[i]-0.08<=a1[i] for i in range(3)): o_.hide_render=True; _hid21.append(o_)
    print('NX r16 S16 left out under 21 m:',[o_.name for o_ in _hid21])
# 25g round 16 clip: S04 the commando stood inside the 2.2 m tree's lower tier (legs behind it, arm in front). The tree
#     stands 0.75 m further back, clear behind him.
_t4=O.get('S04_tree_base') or O.get('S04_tree')
if _t4: _t4.delta_location=(_t4.delta_location[0],_t4.delta_location[1]+0.75,_t4.delta_location[2])
print('NX r16 S04 tree moved',_t4 and _t4.name)

# 25h round 16 clip: S02 the commando stood inside the deck tree's lowest tier. The tree stands 0.75 m further back (as S04).
_t2=O.get('S02_tree_base')
if _t2: _t2.delta_location=(_t2.delta_location[0],_t2.delta_location[1]+0.75,_t2.delta_location[2])
print('NX r17 S02 tree moved',_t2 and _t2.name)

# 25i round 16 clip: the rocks under "21 m" in S16 are our own clutter (NX_cl0-4, skipped by the 25f name filter);
#     a raycast through the numerals at 1630 hit exactly these, so they sit out S16.
_cl16=[O[k] for k in ('NX_cl0','NX_cl1','NX_cl2','NX_cl3','NX_cl4') if O.get(k)]
_cl16h={}
_ss16c=shot_setup
def shot_setup(n,_p=_ss16c):
    _p(n)
    for o_ in _cl16:
        if o_.name not in _cl16h: _cl16h[o_.name]=o_.hide_render
        o_.hide_render=True if n=='S16' else _cl16h[o_.name]
# 25j row 12: on thin legs and arms the 6 px amber key rim filled half the limb, so legs read as cream-striped poles.
#     The key rim is now masked by a morphological opening of the cast silhouette (erode then dilate 12 px at 1080):
#     shapes thinner than ~24 px (limbs) lose the key band, heads and torsos keep it. Limbs keep only the thin sticker rim.
_idu=_max(idL.outputs[0],idR.outputs[0])
_oe=_n('CompositorNodeDilateErode',mode='DISTANCE',name='NX_openE',distance=-12); L.new(_idu,_oe.inputs[0])
_od=_n('CompositorNodeDilateErode',mode='DISTANCE',name='NX_openD',distance=14); L.new(_oe.outputs[0],_od.inputs[0])
_rkx=_n('CompositorNodeMath',operation='MULTIPLY',name='NX_keyrimthick',use_clamp=True)
L.new(_rk,_rkx.inputs[0]); L.new(_od.outputs[0],_rkx.inputs[1]); L.new(_rkx.outputs[0],N['NX_keyrimfac'].inputs[0])
_ss17o=shot_setup
def shot_setup(n,_p=_ss17o):
    _p(n); s_=sc.render.resolution_x*sc.render.resolution_percentage/100/1080
    N['NX_openE'].distance=-max(1,round(12*s_)); N['NX_openD'].distance=max(1,round(14*s_))
# 25k rows 18/28: plain arm cards are drawn hanging straight down (texture x 0.48-0.64, y 0.17-0.98), but BEND about local Y
#     curls the card along its X, so a vertical arm was only shifted, never curved (probe: 72 deg left the arm a rod). Each
#     plain arm now bends about an origin empty at its shoulder, turned 90 deg about Y, so the curl runs down the drawn arm.
_ARMB=float(os.environ.get('NXBEND17','60'))
_nk=0
for ob in [o for o in bpy.data.objects if o.type=='MESH' and o.modifiers.get('NX_bend') and (o.name.endswith('_arm') or o.name.endswith('_arm_SHW'))]:
    bd=ob.modifiers['NX_bend']
    if bd.origin: continue
    vs=[v.co for v in ob.data.vertices]
    X0,X1=min(v.x for v in vs),max(v.x for v in vs); Z0,Z1=min(v.z for v in vs),max(v.z for v in vs)
    em=bpy.data.objects.new(ob.name+'_bendax',None); ob.users_collection[0].objects.link(em); em.parent=ob
    em.location=(X0+(X1-X0)*0.52,0,Z0+(Z1-Z0)*0.98); em.rotation_euler=(0,math.radians(90),0)
    sgn=1 if ('arm1' in ob.name) else -1
    bd.origin=em; bd.angle=math.radians(_ARMB)*sgn; _nk+=1
print('NX r17 plain arm shoulder bends',_nk)

# 25l row 9: S05 is lit from the door behind the officers, so their navy tunics went near-black and the pinstripe vanished.
#     In S05 only, the officers' torso cards glow brighter (emission 0.3 -> 0.95) so the stripe and the navy read, as Rick keeps
#     backlit cards readable.
_offm=[m for m in bpy.data.materials if m.name.split('_')[0] in ('offA','offB') and m.get('nx_pat2')]
_ss17e=shot_setup
def shot_setup(n,_p=_ss17e):
    _p(n)
    for m in _offm:
        for b in [x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED']: b.inputs['Emission Strength'].default_value=float(os.environ.get('NXOFF05','0.5')) if n=='S05' else 0.3   # r20: 0.95 was compensating the ink-key bug (26x)
# 25m row 12: the cool sticker rim still drew two white lines down every thin leg (S04 dock men read as white-striped poles).
#     Rick's halo is nearly invisible on thin limbs: the rim now only draws around the opened silhouette (heads, torsos), grown
#     by the rim width + 2 px so it still wraps their edge; limbs thinner than ~24 px @1080 keep only their ink line.
_rsub=N['NX_rimfac'].inputs[0].links[0].from_socket
_rgd=_n('CompositorNodeDilateErode',mode='DISTANCE',name='NX_rimgrow',distance=6); L.new(N['NX_openD'].outputs[0],_rgd.inputs[0])
_rmm=_n('CompositorNodeMath',operation='MULTIPLY',use_clamp=True,name='NX_rimthick'); L.new(_rsub,_rmm.inputs[0]); L.new(_rgd.outputs[0],_rmm.inputs[1])
L.new(_rmm.outputs[0],N['NX_rimfac'].inputs[0])
_ss17m=shot_setup
def shot_setup(n,_p=_ss17m):
    _p(n); N['NX_rimgrow'].distance=N['NX_dil'].distance+max(1,round(2*sc.render.resolution_x*sc.render.resolution_percentage/100/1080))
# 26a row 21 (round 18): upright build measured 3.58 H on the rig (face card alpha 0.081-0.899 of 0.55 m, feet -0.027, head
#     top 1.582) vs 3.7-4.05 H. Every head (faces, hats, hair: all children of the *_hp neck empty) shrinks 5 % about the
#     neck -> ~3.72 H. The three tightest medium shots (S06 offB 15.6 %, S16 visW 15.4 %, S18 vendor 15.1 % W vs >= 15 %)
#     zoom 6 % so their heads stay inside the 15-30 % W band.
_HPS=float(os.environ.get('NXHEADS','0.95'))
for o_ in bpy.data.objects:
    if o_.type=='EMPTY' and o_.name.endswith('_hp'): o_.delta_scale=(_HPS,_HPS,_HPS)
_ZOOM={'S06':1.06,'S16':1.06,'S18':1.06}
_lens0={}
_ss18z=shot_setup
def shot_setup(n,_p=_ss18z):
    _p(n)
    for k,z in _ZOOM.items():
        c=O.get('cam_'+k)
        if not c: continue
        if c.name not in _lens0: _lens0[c.name]=c.data.lens
        c.data.lens=_lens0[c.name]*(z if n==k else 1.0)
    if n=='S16': _h21('S16')   # the '21 m' numerals are placed by screen position: re-place them for the zoomed lens
# 26b clip (verifier r17): the S16 rocks touching "21 m" are INSTANCES of our clutter scatter on T_sq (hiding the source
#     objects never hid them). The T_sq scatter now deletes its points within 1.8 m of the numerals in S16 only.
_ngq=bpy.data.node_groups.get('NX_scatter_T_sq')
if _ngq:
    _N=_ngq.nodes; _L=_ngq.links
    _dp=[x for x in _N if x.bl_idname=='GeometryNodeDistributePointsOnFaces'][0]; _ip=[x for x in _N if x.bl_idname=='GeometryNodeInstanceOnPoints'][0]
    _ps=_N.new('GeometryNodeInputPosition'); _ct=_N.new('FunctionNodeInputVector'); _ct.name='NX_clear_c'
    _ds=_N.new('ShaderNodeVectorMath'); _ds.operation='DISTANCE'; _L.new(_ps.outputs[0],_ds.inputs[0]); _L.new(_ct.outputs[0],_ds.inputs[1])
    _cm=_N.new('FunctionNodeCompare'); _cm.data_type='FLOAT'; _cm.operation='LESS_THAN'; _cm.name='NX_clear_r'; _cm.inputs[1].default_value=0.0
    _L.new(_ds.outputs['Value'],_cm.inputs[0])
    _dg=_N.new('GeometryNodeDeleteGeometry'); _dg.domain='POINT'
    _L.new(_dp.outputs['Points'],_dg.inputs['Geometry']); _L.new(_cm.outputs['Result'],_dg.inputs['Selection']); _L.new(_dg.outputs[0],_ip.inputs['Points'])
_ss18c=shot_setup
def shot_setup(n,_p=_ss18c):
    _p(n)
    if not _ngq: return
    tq=O['T_sq']; c_=_ngq.nodes['NX_clear_c']; r_=_ngq.nodes['NX_clear_r']
    if n=='S16':
        bpy.context.view_layer.update(); p_=tq.matrix_world.inverted()@H21.matrix_world.translation
        c_.vector=(p_.x,p_.y,p_.z); r_.inputs[1].default_value=1.8/max(tq.matrix_world.to_scale())
    else: r_.inputs[1].default_value=0.0
# 26c row 12 (verifier r17): heads and torsos still read as a DOUBLE halo, 8-10 px (pale sticker band outside + 6 px amber
#     key band inside) vs Rick's single 2-3 px band. Now ONE band per side: the key band is 2.5 px @1080 and the pale sticker
#     rim is dropped wherever the key band runs (key side keeps amber, shadow side keeps the pale band). Row 11 keeps its
#     directional key: warm on the key side only.
_kd=_n('CompositorNodeDilateErode',mode='DISTANCE',name='NX_keygrow',distance=6); L.new(N['NX_keyrimthick'].outputs[0],_kd.inputs[0])
_ki=_n('CompositorNodeMath',operation='SUBTRACT',use_clamp=True,name='NX_keyinv'); _ki.inputs[0].default_value=1.0; L.new(_kd.outputs[0],_ki.inputs[1])
_rs2=N['NX_rimfac'].inputs[0].links[0].from_socket
_rmk=_n('CompositorNodeMath',operation='MULTIPLY',use_clamp=True,name='NX_rimnokey'); L.new(_rs2,_rmk.inputs[0]); L.new(_ki.outputs[0],_rmk.inputs[1])
L.new(_rmk.outputs[0],N['NX_rimfac'].inputs[0])
_ss18r=shot_setup
def shot_setup(n,_p=_ss18r):
    _p(n); s_=sc.render.resolution_x*sc.render.resolution_percentage/100/1080
    px=max(1,round(2.5*s_)); N['NX_kL'].inputs['X'].default_value=px; N['NX_kR'].inputs['X'].default_value=-px
    N['NX_keygrow'].distance=N['NX_dil'].distance+max(1,round(3*s_))
# 26d row 28 (verifier r17): pose-card arms bent 40 deg still read as rods (S05 offB walk swing, S08 kidA spread arms, S02 chest
#     arm). Drawn single-limb pose cards now bend 62 deg (the S06 carry 'up' cards keep their 12 deg grip bend, set later in 24),
#     and the S16 stretched gag arm 75 -> 105 deg so the 1.9x stretch still sags.
for ob in [o for o in bpy.data.objects if o.type=='MESH' and o.modifiers.get('NX_bend') and '_arm_pose_' in o.name]:
    bd=ob.modifiers['NX_bend']
    if bd.origin and bd.origin.name.endswith('_bendax') and abs(abs(math.degrees(bd.angle))-40)<0.5: bd.angle=math.copysign(math.radians(62),bd.angle)
for nm in ('S16_visW_arm1_arm_pose_point_out','S16_visW_arm1_arm_pose_point_out_m'):
    a_=O.get(nm); bd=a_.modifiers.get('NX_bend') if a_ else None
    if bd: bd.angle=math.radians(105)
# 26e row 28 (verifier r17): in wide shots each leg split into 2-3 parallel dark strands with snow between them. The legs are
#     now ~2-4 px wide there, thinner than the steps of the shadow-side ink offsets (translated copies of the cast mask), so
#     each copy drew its own strand. Shadow-side offset ink now only draws around the opened silhouette (heads/torsos);
#     thin limbs keep the single uniform ring.
_mx=[x for x in N if x.bl_idname=='CompositorNodeMath' and x.operation=='MAXIMUM' and x.inputs[0].links and x.inputs[0].links[0].from_node.name in ('NX_ring','NX_ringAA')]
if _mx:
    _mx=_mx[0]; _shs=_mx.inputs[1].links[0].from_socket
    _sg=_n('CompositorNodeDilateErode',mode='DISTANCE',name='NX_shgrow',distance=20); L.new(N['NX_openD'].outputs[0],_sg.inputs[0])
    _sm=_n('CompositorNodeMath',operation='MULTIPLY',use_clamp=True,name='NX_shthick'); L.new(_shs,_sm.inputs[0]); L.new(_sg.outputs[0],_sm.inputs[1])
    L.new(_sm.outputs[0],_mx.inputs[1])
    print('NX r18 shadow-side ink masked to thick shapes')
_ss18s=shot_setup
def shot_setup(n,_p=_ss18s):
    _p(n); s_=sc.render.resolution_x*sc.render.resolution_percentage/100/1080
    if 'NX_shgrow' in N: N['NX_shgrow'].distance=max(2,round(float(os.environ.get('NXINKD','12'))*s_)+2)
# 26f clip (verifier r17, S13 1290): the crane cable above the tree apex ended in empty sky (read as a rod stuck in the apex).
#     Two extensions (copies parented to the cable, one and two cable lengths further up its own axis) carry it out of frame,
#     following its keyed motion and length.
_cb=O.get('S13_cable')
if _cb:
    for k_ in (1,2):
        e_=bpy.data.objects.new(f'S13_cable_ext{k_}',_cb.data)
        for c in _cb.users_collection: c.objects.link(e_)
        e_.parent=_cb; e_.matrix_parent_inverse.identity(); e_.location=(0,0,float(k_))
        e_.pass_index=_cb.pass_index
        if _cb.animation_data and _cb.animation_data.action:
            fh=[f for f in _cb.animation_data.action.fcurves if f.data_path=='hide_render']
            if fh:
                e_.animation_data_create(); ac=bpy.data.actions.new(e_.name+'_hide'); e_.animation_data.action=ac; fc=ac.fcurves.new('hide_render')
                for kp in fh[0].keyframe_points: fc.keyframe_points.insert(kp.co[0],kp.co[1]).interpolation='CONSTANT'
# 26g clip (verifier r16/r17, S17 1724/1732): Nelson's column rose dead-centre out of the tree apex (read as skewered). A camera
#     side-step barely helps (column only 6 m behind the tree, 33 m from camera), so in S17 only the column stands 4.5 m to
#     the right of the tree, as on the real square where the tree stands to one side of it.
_S17DX=float(os.environ.get('NXS17DX','4.5'))
_ss19c=shot_setup
def shot_setup(n,_p=_ss19c):
    _p(n)
    for k_ in ['T_col','T_cap','T_drum','T_plinth','T_plinth2','T_st_body','T_st_hat','T_st_head','T_st_sword']+[f'T_flute{i}' for i in range(10)]:
        c=O.get(k_)
        if c: c.delta_location=(_S17DX,0,0) if n=='S17' else (0,0,0)
# 26h row 16 (measured r17: S07 occluder blur sigma ~2 px vs 6-14): the S07 foreground band (bottom 12 %) is the blurred books
#     plus the sharp floor tiles between them; the floor there is as near the lens as the books, so it is defocused too. In S07
#     the whole bottom band (feathered box) joins the foreground-blur mask.
_bx=_n('CompositorNodeBoxMask',name='NX_fgband'); _bx.x=0.5; _bx.y=0.055; _bx.width=1.2; _bx.height=0.15
_bxb=_n('CompositorNodeBlur',size_x=20,size_y=20,filter_type='GAUSS',name='NX_fgbandAA'); L.new(_bx.outputs['Mask'],_bxb.inputs[0])
_bxk=_n('CompositorNodeMath',operation='MULTIPLY',name='NX_fgbandk'); _bxk.inputs[1].default_value=0.0; L.new(_bxb.outputs[0],_bxk.inputs[0])
_fmx=_n('CompositorNodeMath',operation='MAXIMUM',use_clamp=True,name='NX_fgmaskmax')
L.new(N['NX_fgmask'].outputs[0],_fmx.inputs[0]); L.new(_bxk.outputs[0],_fmx.inputs[1]); L.new(_fmx.outputs[0],N['NX_fgmix'].inputs[0])
_ss19f=shot_setup
def shot_setup(n,_p=_ss19f):
    _p(n); N['NX_fgbandk'].inputs[1].default_value=1.0 if n=='S07' else 0.0
# 26i row 16: the 8-bit output dither (Blender default 1.0) put a +-1 level noise floor on flat regions, which the occluder
#     blur measurer reads as detail (defocused band measured sigma 2.5 whatever the blur). Dither off; row 27 grain is
#     measured from render noise (seed pair), not dither.
sc.render.dither_intensity=0.0
_ss19g=shot_setup
def shot_setup(n,_p=_ss19g):
    _p(n)
    if n=='S07':
        px=sc.render.resolution_x*sc.render.resolution_percentage/100/1080
        N['NX_fgblur'].size_x=N['NX_fgblur'].size_y=max(3,round(48*px))
# 26j row 10 (measured r17: torso falloff 0-7 % on most cast vs cylinder 10-15 %): torso cards get a soft cylinder shade:
#     brightness 1 - 0.14 t^2 across the drawn torso width (t = -1..1 from the texture's alpha box), applied to base and
#     emission colour after the garment pattern. Faces/heads untouched (flat heads, 411a).
def _cyl(m):
    if m.get('nx_cyl'): return
    nt_=m.node_tree; N_=nt_.nodes; L_=nt_.links
    b=[x for x in N_ if x.type=='BSDF_PRINCIPLED']
    if not b or not b[0].inputs['Base Color'].links: return
    b=b[0]; src_=b.inputs['Base Color'].links[0].from_socket
    img=[x for x in N_ if x.type=='TEX_IMAGE']
    if not img or not img[0].image: return
    im=img[0].image; w,h=im.size
    a=np.array(im.pixels[:],dtype=np.float32).reshape(h,w,4)[...,3]; ys,xs=np.where(a>0.5)
    if not len(xs): return
    x0,x1=xs.min()/w,xs.max()/w; xc=(x0+x1)/2; hw=max(1e-3,(x1-x0)/2)
    tc=N_.new('ShaderNodeTexCoord'); sp=N_.new('ShaderNodeSeparateXYZ'); L_.new(tc.outputs['UV'],sp.inputs[0])
    def M(op,a_,b_):
        n_=N_.new('ShaderNodeMath'); n_.operation=op
        (L_.new(a_,n_.inputs[0]) if not isinstance(a_,(int,float)) else n_.inputs[0].__setattr__('default_value',a_))
        (L_.new(b_,n_.inputs[1]) if not isinstance(b_,(int,float)) else n_.inputs[1].__setattr__('default_value',b_)); return n_.outputs[0]
    t=M('DIVIDE',M('SUBTRACT',sp.outputs['X'],xc),hw); f=M('SUBTRACT',1.0,M('MULTIPLY',M('MINIMUM',M('MULTIPLY',t,t),1.0),float(os.environ.get('NXCYL','0.14'))))
    mx=N_.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1.0
    L_.new(src_,mx.inputs[6]); cm=N_.new('ShaderNodeCombineXYZ'); L_.new(f,cm.inputs[0]); L_.new(f,cm.inputs[1]); L_.new(f,cm.inputs[2]); L_.new(cm.outputs[0],mx.inputs[7])
    for k_ in ('Base Color','Emission Color'):
        if b.inputs[k_].links and b.inputs[k_].links[0].from_socket==src_: L_.new(mx.outputs[2],b.inputs[k_])
    m['nx_cyl']=1
_ncy=0
for m in bpy.data.materials:
    if m.node_tree and m.name.endswith(('_btop','_body')) and any(x.type=='TEX_IMAGE' for x in m.node_tree.nodes): _cyl(m); _ncy+=1
print('NX r19 torso cylinder shade mats',_ncy)

# 26k row 19 (measured r18: S18 vendor face G/R 0.824 B/R 0.714 under the warm stall lamp, S05 offA 0.906/0.820 vs
#     0.92/0.86 +-0.04): the face cards of those shots self-light more, so the cream texture outweighs the lamp colour.
_FEM={'S18':float(os.environ.get('NXFEM18','3.0')),'S05':float(os.environ.get('NXFEM05','1.3'))}
_femm={}
for _o in bpy.data.objects:
    if _o.type=='MESH' and _o.name[:3] in ('S18','S05') and ('_d_' in _o.name or _o.name.endswith('_head')):
        for _s in _o.material_slots:
            if _s.material and '_h_' in _s.material.name: _femm.setdefault(_o.name[:3],set()).add(_s.material)
_ssK=shot_setup
def shot_setup(n,_p=_ssK):
    _p(n)
    for k_,ms_ in _femm.items():
        for m_ in ms_:
            for b_ in m_.node_tree.nodes:
                if b_.type=='BSDF_PRINCIPLED': b_.inputs['Emission Strength'].default_value=_FEM[k_] if n==k_ else FACEEM
print('NX r19 face self-light', {k:len(v) for k,v in _femm.items()})

# 26l rows 7/9/10 (measured r18 with mask boxes): near-black garments (cmdo sweater, officers' navy, dark coats) graded to
#     grey 27-38, the same as the ink, so the knit/pinstripe base fused with the outline into one ink blob (Lyon: "dark
#     garments, grey below 90, merge with the outline"), and the torso shading had nothing to fall off from. Each torso card's
#     garment colour gets a hue-kept floor: LIGHTEN with the card's own median garment colour scaled to luminance NXGFLOOR
#     (linear). The ink key reads the raw texture, so the outline stays ink; only the cloth lifts to a dark mid-tone.
GFLOOR=float(os.environ.get('NXGFLOOR','0.07'))   # r20: 0.10 still rendered officers' tunics at ink level (S05 torso (13,9,29) = the limbs); 0.18 shows tunic, belt, pinstripe
# r19: done on the PIXELS (the ink key reads the raw texture: offA's black jacket (24,21,23) was darker than the plum ink
#      (50,28,42) and keyed to ink outright). Torso rows only (legs = lower 62 % of a body card stay dark tubes); plum ink
#      pixels (R > 1.3 G, the outline ring and drawn seams) keep their colour.
_gfd=set()
def _gfloor(m):
    im=[x for x in m.node_tree.nodes if x.type=='TEX_IMAGE'][0].image
    if im is None or im.name in _gfd: return
    _gfd.add(im.name); w,h=im.size
    if w<64: return
    px=np.array(im.pixels[:],dtype=np.float32).reshape(h,w,4)
    c=px[...,:3]; lin=np.where(c<=0.04045,c/12.92,((c+0.055)/1.055)**2.4); l=lin@np.array([0.2126,0.7152,0.0722],dtype=np.float32)
    ink_=(c[...,0]>c[...,1]*1.3)&(l<0.04)
    sel=(px[...,3]>0.5)&(l<GFLOOR)&~ink_; sel[:int(h*0.62)]=False
    if sel.sum()<50: return
    k=(GFLOOR/np.maximum(l,0.004))[...,None]; nl=np.clip(lin*k,0,1)
    nl=np.where(nl<=0.0031308,nl*12.92,1.055*nl**(1/2.4)-0.055)
    px[...,:3]=np.where(sel[...,None],nl,c); im.pixels[:]=px.ravel(); im.update()
    print('NX r19 garment floor',im.name,'px',int(sel.sum()))
for m in bpy.data.materials:
    if m.node_tree and m.name.endswith(('_btop','_body')) and any(x.type=='TEX_IMAGE' for x in m.node_tree.nodes): _gfloor(m)

# 26m row 7 (measured r18/r19 test with the Lyon enclosing-outline measurer: lit contour 0-0.9 px): on the key side the
#     outline read ink 5 px | key rim 3 px | uniform ring 2 px, so the OUTERMOST stroke (the one the silhouette shows) was the
#     2 px ring. The uniform ring is dropped where the key band is (heads/torsos on the key side, NX_keyinv); the card's own
#     line (~5 px left after the key band) is then the lit contour, with the key light edge just outside it as in Rick's
#     lit sides. Shadow side, limbs and shapes without a key band keep the ring.
_mx2=[x for x in N if x.bl_idname=='CompositorNodeMath' and x.operation=='MAXIMUM' and x.inputs[0].links and x.inputs[0].links[0].from_node.name in ('NX_ring','NX_ringAA')]
if _mx2 and 'NX_keyinv' in N:
    _mx2=_mx2[0]; _rgs=_mx2.inputs[0].links[0].from_socket
    _rk2=_n('CompositorNodeMath',operation='MULTIPLY',use_clamp=True,name='NX_ringnokey'); L.new(_rgs,_rk2.inputs[0]); L.new(N['NX_keyinv'].outputs[0],_rk2.inputs[1])
    L.new(_rk2.outputs[0],_mx2.inputs[0]); print('NX r19 uniform ring off on the key side')

# 26n row 7 (r19 test, profile across the S01 lit head edge: card ink 5 px | key band 3 px | ink 1-2 px | sky): the key band
#     sat 2 px inside the card's drawn line (the ID mask edge is inside the card's soft alpha edge), so the outermost lit
#     stroke was a 1-2 px sliver. The key band moves outward by NXKEYOUT px @1080: the drawn line stays whole as the lit
#     contour and the light edge sits on its outside (Rick's lit-side light edge).
_kfix=0
for x in list(N):
    if x.bl_idname=='CompositorNodeMath' and x.operation=='SUBTRACT' and len(x.inputs)>1 and x.inputs[1].links and x.inputs[1].links[0].from_node.name in ('NX_kL','NX_kR'):
        side=x.inputs[1].links[0].from_node.name
        outs=[l_.to_socket for l_ in list(L) if l_.from_socket==x.outputs[0]]
        t_=_n('CompositorNodeTranslate',name='NX_kout'+side[-1]); L.new(x.outputs[0],t_.inputs[0])
        for s_ in outs:
            for l_ in list(L):
                if l_.from_socket==x.outputs[0] and l_.to_socket==s_: L.remove(l_)
            L.new(t_.outputs[0],s_)
        _kfix+=1
_ssN=shot_setup
def shot_setup(n,_p=_ssN):
    _p(n); px_=float(os.environ.get('NXKEYOUT','2.5'))*sc.render.resolution_x*sc.render.resolution_percentage/100/1080
    if 'NX_koutL' in N: N['NX_koutL'].inputs['X'].default_value=-px_   # key from screen-left: band on the left edge, move left
    if 'NX_koutR' in N: N['NX_koutR'].inputs['X'].default_value=px_
print('NX r19 key band moved outward', _kfix)

# 26o rows 7/12 (r19 test: the shadow-side sticker rim in night shots was screen 0.20, sky 48 -> rim 61, so the shadow-side
#     ink band (35-43) had no pale edge against the night and the outline did not read as a line on that side). Night/dusk
#     sticker rim to screen NXRIMF; shadow-side offset ink 12 -> NXINKD2 px @1080 so card line + ring + offset stays <= 20 px.
_ssO=shot_setup
def shot_setup(n,_p=_ssO):
    _p(n)
    if n in RIM and n!='S05': N['NX_rimfac'].inputs[1].default_value=float(os.environ.get('NXRIMF','0.6'))
    s_=sc.render.resolution_x*sc.render.resolution_percentage/100/1080; px=float(os.environ.get('NXINKD2','8'))*s_
    N['NX_tL'].inputs['X'].default_value=px; N['NX_tL'].inputs['Y'].default_value=-0.3*px
    N['NX_tR'].inputs['X'].default_value=-px; N['NX_tR'].inputs['Y'].default_value=-0.3*px
    for _k in (1,2):
        if f'NX_tL{_k}' in N:
            N[f'NX_tL{_k}'].inputs['X'].default_value=px*_k/3; N[f'NX_tL{_k}'].inputs['Y'].default_value=-0.3*px*_k/3
            N[f'NX_tR{_k}'].inputs['X'].default_value=-px*_k/3; N[f'NX_tR{_k}'].inputs['Y'].default_value=-0.3*px*_k/3

# 26p row 28 (r18/r19: S11 kidA legs 19.9 px at Rick's 200 px head vs 12-15): in S11 kidA has no separate leg cards; its
#     legs are the lower part of the kidA_body card, which the leg erosion (blegs only) never touched. That card's leg rows
#     (lower 62 %) are cut per run to median x 13.5/19.9. (S01 cmdo's 9.5 px reading was the caption "commando" lying across
#     its legs, not the legs: no change there.)
_LRB={'kidA':13.5/19.9*13.5/15.4}   # r20: S11 kidA measured 15.4 in r19
for m in bpy.data.materials:
    k_=m.name.split('_')[0]
    if not (m.node_tree and m.name.endswith('_body') and k_ in _LRB): continue
    im=[x for x in m.node_tree.nodes if x.type=='TEX_IMAGE'][0].image; w_,h_=im.size
    px_=np.array(im.pixels[:],dtype=np.float32).reshape(h_,w_,4); y1=int(h_*0.62); sub=px_[:y1,:,3].copy(); sb_=sub>0.5
    rr_=[]
    for yy in range(0,y1,3):
        r_=sb_[yy]
        if r_.any():
            dd=np.diff(np.concatenate(([0],r_.view(np.int8),[0]))); rr_+=[int(v) for v in (np.where(dd==-1)[0]-np.where(dd==1)[0]) if v>=4]
    if not rr_: continue
    md0=float(np.median(rr_)); Rt=md0*_LRB[k_]; e_=np.zeros_like(sub)
    for yy in range(y1):
        r_=sb_[yy]
        if not r_.any(): continue
        dd=np.diff(np.concatenate(([0],r_.view(np.int8),[0])))
        for a0,b0 in zip(np.where(dd==1)[0],np.where(dd==-1)[0]):
            if b0-a0>2.5*md0: e_[yy,a0:b0]=sub[yy,a0:b0]; continue   # wide runs are the coat/torso hem, not legs
            kk=max(0,int(round((b0-a0-Rt)/2))) if b0-a0>Rt else 0; kk=min(kk,max(0,(b0-a0-6)//2)); e_[yy,a0+kk:b0-kk]=sub[yy,a0+kk:b0-kk]
    px_[:y1,:,3]=e_; im.pixels[:]=px_.ravel(); im.update(); print('NX r19 body-card legs',im.name,'median',float(np.median(rr_)),'->',round(Rt,1))

# 26q clip (verifier r18, S16 1630): after the 6 % zoom visM's leg was drawn over the stem of the gold "m" and visW's feet sat
#     on the top of the "2". The numerals shrink to 70 % and sit centred in the paving gap between the two pairs of legs.
def _h21c(n):
    if n!='S16': return
    cam=O['cam_S16']; d=(O['T_sign'].matrix_world.translation-cam.matrix_world.translation).length*0.62
    Hd=2*d*math.tan(cam.data.angle_y/2) if cam.data.sensor_fit=='VERTICAL' else 2*d*math.tan(cam.data.angle_x/2)*sc.render.resolution_y/sc.render.resolution_x
    s=float(os.environ.get('NX21S','0.035'))*Hd/0.72; H21.scale=(s,s,s)
    _on_screen(H21,cam,sc.frame_current,float(os.environ.get('NX21X','0.535')),0.03,d)
    zg=O['S16_visM'].matrix_world.translation.z if O.get('S16_visM') else 0.0
    o_=cam.matrix_world.translation; v_=(H21.location-o_)
    if v_.z<-1e-4: H21.location=o_+v_*((zg-o_.z)/v_.z)
    dd=cam.matrix_world.translation-H21.location; H21.rotation_euler=(math.radians(90),0,math.atan2(dd.x,-dd.y))
_ssQ=shot_setup
def shot_setup(n,_p=_ssQ):
    _p(n); _h21c(n)
    # 26r row 11 (verifier r18: key band and sticker rim both near-white, read as one even outline): the sticker rim goes cool
    #     pale blue-white so the key side (warm/lamp colour, now outside the drawn line) is the only warm edge.
    _mixs=[x for x in N if x.bl_idname=='CompositorNodeMixRGB' and x.blend_type=='SCREEN' and x.inputs[0].links and x.inputs[0].links[0].from_node.name=='NX_rimfac']
    for x in _mixs: x.inputs[2].default_value=(0.80,0.88,1.0,1)

# 26s rows 18/28 (verifier r18: the S16 stretch ghosts and S10 saw ghosts read as grainy speckle, not clean 55/32 % tints):
#     the ghost copies kept the cast's object index (7/8), and at 50/28 % alpha the index pass (alpha threshold 0.5) flipped
#     per sample, so the compositor ink ring and rims flickered on and off pixel by pixel. Ghosts take index 0 (no ring).
for g_ in _GH: g_.pass_index=0
print('NX r19 ghosts off the ink matte',len(_GH))

# 26t rows 18/28 (verifier r16-r18: "the 62 deg / 105 deg bends don't show, arms are straight rods"): the bend origin of every
#     arm card was fixed at rotation (0, 90, 0) or (0, 0, 0), so SIMPLE_DEFORM progressed along the card's HEIGHT or WIDTH,
#     not along the drawn arm. A horizontal arm (S16 stretch, 1.39 x 1.09 card) or a raised arm (S06 'up', 0.95 x 1.88) then
#     bent across its own thickness and stayed a straight rod. Each card's bend origin now sits on the drawn arm's midpoint with
#     its X axis along the arm's principal axis (texture alpha PCA), so the curve runs down the arm's length.
from mathutils import Matrix
_ab_cache={}
def _armaxis(ob):
    m=ob.data.materials[0] if ob.data.materials else None
    t=[x for x in m.node_tree.nodes if x.type=='TEX_IMAGE'] if m and m.node_tree else []
    if not t or not t[0].image: return None
    im=t[0].image
    if im.name not in _ab_cache:
        w,h=im.size
        if w<16: _ab_cache[im.name]=None
        else:
            a=np.array(im.pixels[:],dtype=np.float32).reshape(h,w,4)[...,3]; ys,xs=np.where(a>0.5)
            if len(xs)<50: _ab_cache[im.name]=None
            else:
                u=xs/w; v=ys/h; cu,cv=u.mean(),v.mean(); C=np.cov(np.vstack([u-cu,v-cv])); ev,evec=np.linalg.eigh(C)
                _ab_cache[im.name]=(cu,cv,evec[:,1],float(ev[1]/max(ev[0],1e-9)))
    return _ab_cache[im.name]
_nax=0
for ob in [o for o in bpy.data.objects if o.type=='MESH' and o.modifiers.get('NX_bend')]:
    bd=ob.modifiers['NX_bend']
    r=_armaxis(ob)
    if not r or r[3]<2.0: continue   # roundish shapes (mittens, props): leave
    cu,cv,d,_=r; vs=[v.co for v in ob.data.vertices]
    X0,X1=min(v.x for v in vs),max(v.x for v in vs); Z0,Z1=min(v.z for v in vs),max(v.z for v in vs)
    c=Vector((X0+(X1-X0)*cu,0,Z0+(Z1-Z0)*cv)); dx,dz=d[0]*(X1-X0),d[1]*(Z1-Z0)
    beta=math.atan2(-dz,dx)
    og=bpy.data.objects.new('NX_bax_'+ob.name,None); [c_.objects.link(og) for c_ in ob.users_collection]   # own origin per card (some shared one)
    og.parent=ob; og.matrix_parent_inverse=Matrix.Identity(4); og.location=c; og.rotation_euler=(0,beta,0); og.hide_render=True   # r22: back to r20 axes (r21's +90 deg straightened the S01 arms; the gag arm sag is now in its mesh, 27b)
    bd.origin=og
    _nax+=1
print('NX r19 arm bend axes along the drawn arm',_nax)

# 26u clip (verifier r17/r18, S06 560): the 1942 tree runs from offA's grip (front) back over offB's (behind), almost along
#     the camera's line of sight, so the tree's body sat BEHIND both heads and the raised mittens read in front of it, not under
#     it (a raised or lowered camera did not help: the tree is simply further away than the heads). The S06 camera orbits
#     NXC6YAW deg about the two officers' midpoint (a pivot empty above the camera; identity in every other shot), so the trunk
#     runs ACROSS the frame above both heads with each pair of mittens under it.
_c6=O['cam_S06']
if _c6.parent is None:
    _piv=bpy.data.objects.new('NX_c6pivot',None); sc.collection.objects.link(_piv)
    _piv.location=(597.62,-1.70,0.0); bpy.context.view_layer.update()
    _mw=_c6.matrix_world.copy(); _c6.parent=_piv; _c6.matrix_parent_inverse=_piv.matrix_world.inverted()
_ssU=shot_setup
def shot_setup(n,_p=_ssU):
    _p(n)
    if 'NX_c6pivot' in bpy.data.objects: bpy.data.objects['NX_c6pivot'].rotation_euler=(0,0,math.radians(float(os.environ.get('NXC6YAW','30'))) if n=='S06' else 0)

# 26v row 10 (r19/r20 calibration with mask-measured falloff): in some shots the torso falloff stayed 16-42 % with K=0 (the
#     shading comes from the scene light itself, and the S06 carry-pose torso cards (_btop_q*) have no cylinder node). Those
#     shots' torso cards get their own material copy that self-lights more (emission = the card's own colour), which flattens
#     the light-to-shadow ratio toward Rick's 10-15 % without changing hue. Per shot+character strengths in NXTFILL (JSON).
_TFILL={}
_tfp=os.path.join(ST,'tfill.json')
if os.path.exists(_tfp): _TFILL.update(json.load(open(_tfp)))
if os.environ.get('NXTFILL'): _TFILL.update(json.loads(os.environ['NXTFILL']))
_tfm={}
for _o in bpy.data.objects:
    _p_=_o.name.split('_')
    if _o.type!='MESH' or len(_p_)<3 or f'{_p_[0]}_{_p_[1]}' not in _TFILL or not any(t_ in _o.name for t_ in ('_body','_btop')): continue
    for _s in _o.material_slots:
        m_=_s.material
        if not m_ or not m_.node_tree or not any(x.type=='BSDF_PRINCIPLED' for x in m_.node_tree.nodes): continue
        if not m_.get('nx_tfcopy'):
            m2=m_.copy(); m2.name=f'{m_.name}__tf{_p_[0]}'; m2['nx_tfcopy']=1; _s.link='OBJECT'; _s.material=m2; m_=m2
        b_=[x for x in m_.node_tree.nodes if x.type=='BSDF_PRINCIPLED'][0]
        if b_.inputs['Base Color'].links and not b_.inputs['Emission Color'].links: m_.node_tree.links.new(b_.inputs['Base Color'].links[0].from_socket,b_.inputs['Emission Color'])
        _tfm[m_.name]=float(_TFILL[f'{_p_[0]}_{_p_[1]}'])
_ssV=shot_setup
def shot_setup(n,_p=_ssV):
    _p(n)
    for mn_,v_ in _tfm.items():
        for b_ in bpy.data.materials[mn_].node_tree.nodes:
            if b_.type=='BSDF_PRINCIPLED': b_.inputs['Emission Strength'].default_value=max(b_.inputs['Emission Strength'].default_value,v_)
print('NX r20 torso fill copies',len(_tfm))

# 26w row 25 (r19 mask boxes: S05 offB head box right edge 0.849, the platform chrome starts at 0.84): the S05 frame slides
#     NXS05SH of the frame width so the officers sit 2.5 % further left (lens shift; size, perspective and pose unchanged).
_ssW=shot_setup
def shot_setup(n,_p=_ssW):
    _p(n)
    if n=='S05' and 'cam_S05' in O:
        c_=O['cam_S05'].data
        if 'nx_sx0' not in c_: c_['nx_sx0']=c_.shift_x
        c_.shift_x=c_['nx_sx0']+float(os.environ.get('NXS05SH','0.015'))

# 26x rows 7/9/10 ROOT CAUSE (r20 probe of the torso node trees): the 12c/13b/13g torso-K hooks rewrote EVERY Map Range with
#     To Min 1 and To Max < 1, and the card's ink key (luminance 0.022-0.036 -> ink 1..0) matches that too. So the ink key's
#     To Max became 1-K: a bright garment was still mixed (1-K) toward flat ink (K 0.13 -> 87 % ink: the officers' tunics,
#     kidB's and visM's coats rendered as ink blobs; K 0 -> a solid ink torso). The ink key gets its To Max back (0): only the
#     drawn lines are ink, and K drives the cylinder shading alone.
_nik=0
for m_ in bpy.data.materials:
    if not m_.node_tree: continue
    for x_ in m_.node_tree.nodes:
        if x_.type=='MAP_RANGE' and x_.inputs['Value'].links and x_.inputs['Value'].links[0].from_node.type=='RGBTOBW' \
           and abs(x_.inputs['To Min'].default_value-1.0)<1e-6 and x_.outputs[0].links and x_.outputs[0].links[0].to_node.type=='MIX_SHADER':
            for l_ in list(x_.inputs['To Max'].links): m_.node_tree.links.remove(l_)
            x_.inputs['To Max'].default_value=0.0; _nik+=1
print('NX r20 ink key To Max restored',_nik)

# 26y clip (verifier r19, S17 1724): two inner spark rays ran down into the tree's top cone (the burst card sat in front of
#     the apex at 0.8 of the tree distance). The burst now sits just BEHIND the apex (1.04 x the distance, scaled to keep
#     its screen size), so the cone hides the downward rays and the burst reads as light from behind the top.
_ss20y=shot_setup
def shot_setup(n,_p=_ss20y):
    _p(n)
    if n!='S17': return
    c=O['cam_S17']; tl_=[o for o in bpy.data.objects if o.name.startswith('T_') and o.type=='MESH' and 'tree' in o.name.lower()]
    from bpy_extras.object_utils import world_to_camera_view as _w2c
    tl_=[o for o in bpy.data.objects if o.name.startswith('T_t26_c') and not o.name.endswith('_ink')] or tl_   # r21: the tree's cones are T_t26_c*, none is named 'tree'
    def _apex(o):   # r21: depth from the APEX of the tree under the burst (r20 used the first tree's origin = trunk base, burst stayed in front)
        bb=[o.matrix_world@Vector(v) for v in o.bound_box]; zt=max(v.z for v in bb)
        return sum(bb,Vector())/8*Vector((1,1,0))+Vector((0,0,zt))
    best=None
    for o_ in tl_:
        p_=_apex(o_); q_=_w2c(sc,c,p_)
        if q_.z>0:
            e_=(q_.x-0.5)**2+(q_.y-0.775)**2
            if best is None or e_<best[0]: best=(e_,p_)
    d=(best[1]-c.matrix_world.translation).length if best else 12.0
    print('NX r21 spark depth',[o_.name for o_ in tl_][:6],best,d)
    k_=float(os.environ.get('NXSPKD','1.12'))
    _on_screen(spark,c,sc.frame_current,0.5,0.775,d*k_); spark.scale=(1.7*k_/0.8*float(os.environ.get('NXSPKS','2.3')),)*3   # r21: true apex depth is ~2.3x the old one: keep the burst's screen size

# 26z row 16 (r19: S07 occluder blur sigma 3.5 px vs 6-14): the S07 foreground band is blurred harder (36 -> NXFG07 px @1080)
#     and the band's feather grows, so the defocused books and floor no longer keep a sharp edge where the officer meets them.
_ss20z=shot_setup
def shot_setup(n,_p=_ss20z):
    _p(n)
    if n=='S07':
        px=sc.render.resolution_x*sc.render.resolution_percentage/100/1080
        N['NX_fgblur'].size_x=N['NX_fgblur'].size_y=max(3,round(float(os.environ.get('NXFG07','30'))*px))
        N['NX_fgbandAA'].size_x=N['NX_fgbandAA'].size_y=max(2,round(28*px))

# 26aa row 10 (r20 calibration, mask-measured falloff at K 0 and 0.4): the 6b/13g shade (K) only darkens a UV band that
#     covers part of each torso, and on some cards the darkened side was the key side, so K moved the falloff by 0-3 %.
#     K is set to 0 everywhere (torkshot20.json) and the 26j cylinder (1 - c t^2 across the drawn torso width, symmetric, so
#     no side error) takes a strength c per shot and character from cylshot.json (object attribute nx_cylv; default 0.14):
#     c = 0.14 + (12.5 % - measured falloff) / 0.8.
_CYL={}
_cyp=os.environ.get('NXCYLSH',os.path.join(ST,'cylshot.json'))
if os.path.exists(_cyp): _CYL.update(json.load(open(_cyp)))
_ncy2=0
for m_ in bpy.data.materials:
    if not (m_.node_tree and m_.get('nx_cyl')): continue
    for x_ in m_.node_tree.nodes:
        if x_.type=='MATH' and x_.operation=='MULTIPLY' and not x_.inputs[1].links and abs(x_.inputs[1].default_value-float(os.environ.get('NXCYL','0.14')))<1e-6 \
           and x_.inputs[0].links and x_.inputs[0].links[0].from_node.type=='MATH' and x_.inputs[0].links[0].from_node.operation=='MINIMUM':
            at_=m_.node_tree.nodes.new('ShaderNodeAttribute'); at_.attribute_type='OBJECT'; at_.attribute_name='nx_cylv'
            m_.node_tree.links.new(at_.outputs['Fac'],x_.inputs[1]); _ncy2+=1
print('NX r20 per-shot cylinder strength nodes',_ncy2)
_ss20aa=shot_setup
def shot_setup(n,_p=_ss20aa):
    _p(n)
    for ob in CHRMESH.get(n,[]):
        ch=ob.name.split('_')[1] if ob.name.count('_')>=1 else ''
        ob['nx_cylv']=float(_CYL.get(f'{n}_{ch}',float(os.environ.get('NXCYL','0.14'))))

# 26ab row 10 (r20 test: the 26aa cylinder moved the falloff by < 2 %): the cylinder's width came from the WHOLE card's alpha box,
#     and body cards are wider than the torso (coat tails, hands, the legs' spread), so the torso sat in the flat middle
#     (t < 0.5). The centre and half-width now come from the torso rows (upper 38 % of the card) only.
_nhw=0
for m_ in bpy.data.materials:
    if not (m_.node_tree and m_.get('nx_cyl')): continue
    img_=[x for x in m_.node_tree.nodes if x.type=='TEX_IMAGE']
    if not img_ or not img_[0].image: continue
    im_=img_[0].image; w_,h_=im_.size
    if w_<64: continue
    a_=np.array(im_.pixels[:],dtype=np.float32).reshape(h_,w_,4)[...,3][int(h_*0.62):]; ys_,xs_=np.where(a_>0.5)
    if not len(xs_): continue
    xc_=(xs_.min()+xs_.max())/2/w_; hw_=max(1e-3,(xs_.max()-xs_.min())/2/w_)
    for x_ in m_.node_tree.nodes:
        if x_.type=='MATH' and x_.operation=='DIVIDE' and x_.inputs[0].links and x_.inputs[0].links[0].from_node.type=='MATH' \
           and x_.inputs[0].links[0].from_node.operation=='SUBTRACT' and x_.inputs[0].links[0].from_node.inputs[0].links \
           and x_.inputs[0].links[0].from_node.inputs[0].links[0].from_node.type=='SEPXYZ' and not x_.inputs[1].links:
            x_.inputs[0].links[0].from_node.inputs[1].default_value=xc_; x_.inputs[1].default_value=hw_; _nhw+=1
print('NX r20 cylinder fitted to the torso rows',_nhw)

# 27a rows 18/28 (verifier r18-r20: the S16 stretch ghosts and S10 saw ghosts read as grainy speckle): the ghosts were
#     part-transparent cards, and the ink/rim compositor keys from passes that flip per sample under a 32-55 % surface.
#     Ghosts are now OPAQUE copies whose colour is faded toward a pale warm tint (55 % / 32 % strength), so they read as clean
#     smear copies (Rick's multiples) with no per-sample flicker.
_ngf=0
for g_ in _GH:
    for m_ in g_.data.materials:
        if not (m_ and m_.node_tree) or m_.get('nx_gh21'): continue
        nt_=m_.node_tree; ln_=nt_.links; k_=None
        for x in nt_.nodes:
            if x.type=='MATH' and x.operation=='MULTIPLY' and x.inputs[0].links and x.inputs[0].links[0].from_socket.name=='Alpha' \
               and x.outputs[0].links and x.outputs[0].links[0].to_node.type=='MIX_SHADER':
                k_=x.inputs[1].default_value; mx_=x.outputs[0].links[0].to_node; x.inputs[1].default_value=1.0
                sh_=mx_.inputs[2].links[0].from_socket if mx_.inputs[2].links else None
                if sh_ is None: break
                em_=nt_.nodes.new('ShaderNodeEmission'); em_.inputs[1].default_value=1.0   # r22: flat faded-plum copy (the cream tint vanished on the sunburst, leaving only dotted outlines)
                em_.inputs[0].default_value=(0.10,0.05,0.11,1) if k_>0.4 else (0.30,0.20,0.28,1)
                ms_=nt_.nodes.new('ShaderNodeMixShader'); ms_.inputs[0].default_value=1.0
                ln_.new(sh_,ms_.inputs[1]); ln_.new(em_.outputs[0],ms_.inputs[2]); ln_.new(ms_.outputs[0],mx_.inputs[2]); _ngf+=1
                break
        m_['nx_gh21']=1
print('NX r21 opaque tinted ghosts',_ngf)

# 27b rows 18/28 (verifier r16-r20: the S16 stretch arm is a straight rod): SIMPLE_DEFORM on the near-square point_out card
#     bent the whole card, and the drawn arm (a thin band across it) barely moved at any angle (0 / 105 / -105 deg renders were
#     the same). The gag arm (and its ghosts) now carry a real sag in the mesh: the card is cut into 32 columns and each column
#     drops by A*(1-t^2) along the drawn arm (t = -1..1 shoulder to fist), so the stretched arm reads as one rubber droop.
import bmesh
_SAG=float(os.environ.get('NXSAG','0.32'))   # r22: 0.16 read as 'slight curve, still a rod' (verifier r21)
_nsag=0
for ob in [o for o in bpy.data.objects if o.type=='MESH' and 'S16_visW_arm1_arm_pose_point_out' in o.name and not o.name.endswith('_SHW')]:
    for mn in ('NX_bend','NX_sub'):
        if ob.modifiers.get(mn): ob.modifiers.remove(ob.modifiers[mn])
    me=ob.data
    if me.get('nx_sag'): continue
    bm=bmesh.new(); bm.from_mesh(me)
    bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if abs(e.verts[0].co.x-e.verts[1].co.x)>1e-6],cuts=32,use_grid_fill=True)
    xs=[v.co.x for v in bm.verts]; x0,x1=min(xs),max(xs); xc=(x0+x1)/2; hw=(x1-x0)/2
    for v in bm.verts:
        t=(v.co.x-xc)/hw; v.co.z-=_SAG*(1-t*t)
    bm.to_mesh(me); bm.free(); me['nx_sag']=1; _nsag+=1
print('NX r21 gag arm sag meshes',_nsag)

# 28a row 12 (verifier r20: S06 sticker rim = broken white dashes and flecks): the rim mask (ring minus key band minus card)
#     breaks wherever the key mask or the opened silhouette flickers along thin caps/arms. Close the gaps: blur the rim mask
#     ~1.5 px, re-threshold to a solid band, then a 1 px anti-alias, so the shadow side carries one continuous thin line.
_rin=N['NX_rimfac'].inputs[0].links[0].from_socket
for l_ in list(L):
    if l_.to_socket==N['NX_rimfac'].inputs[0]: L.remove(l_)
_rbl=_n('CompositorNodeBlur',name='NX_rimclose',filter_type='GAUSS'); L.new(_rin,_rbl.inputs[0])
_rth=_n('CompositorNodeMath',operation='GREATER_THAN',name='NX_rimthr'); _rth.inputs[1].default_value=0.22; L.new(_rbl.outputs[0],_rth.inputs[0])
_raa=_n('CompositorNodeBlur',name='NX_rimAA2',filter_type='GAUSS'); L.new(_rth.outputs[0],_raa.inputs[0])
L.new(_raa.outputs[0],N['NX_rimfac'].inputs[0])
# 28b row 11 (verifier r20): S16's key (right) band was a cream line SCREENed onto the bright orange burst and vanished, while the
#     shadow-side sticker rim read as a bright white key on the left; S04 read as one even near-white outline on both sides.
#     S16: saturated gold key band, sticker rim at half strength. S04 (wide): wider key band, quieter sticker rim.
KEYCOL['S16']=(1.0,0.70,0.25,1)
_ss28=shot_setup
def shot_setup(n,_p=_ss28):
    _p(n); s_=sc.render.resolution_x*sc.render.resolution_percentage/100/1080
    N['NX_rimclose'].size_x=N['NX_rimclose'].size_y=max(1,round(1.5*s_)); N['NX_rimAA2'].size_x=N['NX_rimAA2'].size_y=max(1,round(1*s_))
    if n=='S16': N['NX_rimfac'].inputs[1].default_value=float(os.environ.get('NXRIM16','0.3')); N['NX_keyrim'].inputs[2].default_value=KEYCOL['S16']
    if n=='S04':
        N['NX_rimfac'].inputs[1].default_value=float(os.environ.get('NXRIM04','0.3'))
        px=max(1,round(float(os.environ.get('NXKEY04','5'))*s_)); N['NX_kL'].inputs['X'].default_value=px; N['NX_kR'].inputs['X'].default_value=-px
print('NX r22 rim closed + S16/S04 key')
# 28c row 7 (measured r20: S01 cmdo / S04 / S05 offA lit contour 1-3 px vs 4-8): in these wider shots the card's own drawn line
#     is only 1-3 px at 1080, and the r19 change dropped the ink ring on the key side, so the lit outline was the thin card line.
#     For those shots the ring comes back on the key side (NX_ringkey = 1), and the key band moves out past it (ring + 1.5 px),
#     so the lit side reads card line + ring as one 4-6 px outline with the warm light edge outside it.
if 'NX_ringnokey' in N:
    _rkn=N['NX_ringnokey']; _kis=_rkn.inputs[1].links[0].from_socket
    for l_ in list(L):
        if l_.to_socket==_rkn.inputs[1]: L.remove(l_)
    _rkx2=_n('CompositorNodeMath',operation='MAXIMUM',use_clamp=True,name='NX_ringkey'); L.new(_kis,_rkx2.inputs[0]); L.new(_rkx2.outputs[0],_rkn.inputs[1])
_THINLIT=tuple(os.environ.get('NXTHINLIT','S01,S04,S05').split(','))
_ss28c=shot_setup
def shot_setup(n,_p=_ss28c):
    _p(n); s_=sc.render.resolution_x*sc.render.resolution_percentage/100/1080
    if 'NX_ringkey' in N: N['NX_ringkey'].inputs[1].default_value=1.0 if n in _THINLIT else 0.0
    if n in _THINLIT:
        px_=(RINGD+1.5)*s_
        if 'NX_koutL' in N: N['NX_koutL'].inputs['X'].default_value=-px_
        if 'NX_koutR' in N: N['NX_koutR'].inputs['X'].default_value=px_
print('NX r22 key-side ring for thin lit outlines',_THINLIT)
# 28d row 12 (verifier r20: the S18 vendor 'outlined in washed lilac'): the 'lit' beat grade lifts S18/S17/S14 hard (mean luma
#     to 0.40-0.65), so the plum ink (46,28,54) graded to lilac (73,50,78). In those shots the comp ink starts darker (about
#     half), so it grades back to Rick's near-black plum.
_inkm=[x for x in N if x.bl_idname=='CompositorNodeMixRGB' and abs(x.inputs[2].default_value[0]-0.027)<1e-4 and abs(x.inputs[2].default_value[2]-0.036)<1e-4]
_ss28d=shot_setup
def shot_setup(n,_p=_ss28d):
    _p(n)
    k_=float(os.environ.get('NXINKLIT','0.35')) if n in ('S14','S17','S18') else 1.0
    for x in _inkm: x.inputs[2].default_value=(0.027*k_,0.012*k_,0.036*k_,1)
print('NX r22 lit-beat ink', len(_inkm))
# 28e row 11 (r22 test: S16's gold key band, sitting outside the drawn line, was SCREENed onto the bright sunburst and still
#     vanished): in S16 the ink ring stays on the key side and the key band sits ON that ring (half a ring out), so the gold
#     edge is drawn over dark ink and reads, and the card's own line stays whole inside it.
_ss28e=shot_setup
def shot_setup(n,_p=_ss28e):
    _p(n)
    if n in ('S16',):
        s_=sc.render.resolution_x*sc.render.resolution_percentage/100/1080
        if 'NX_ringkey' in N: N['NX_ringkey'].inputs[1].default_value=1.0
        px_=float(os.environ.get('NXKOUT16','1.0'))*s_
        if 'NX_koutL' in N: N['NX_koutL'].inputs['X'].default_value=-px_
        if 'NX_koutR' in N: N['NX_koutR'].inputs['X'].default_value=px_
# 28f row 9 (verifier r19-r21: the mayor's 'tartan' and the vendor's apron read as grey/brown '+' speckle grids, not cloth):
#     the drawn card art carries a dithered cross pattern. Those torso textures get two 5x5 median passes on the cloth (not
#     the ink, alpha edge or light shirt), so the speckle dissolves and the shader tartan/stripes carry the pattern alone.
from numpy.lib.stride_tricks import sliding_window_view as _swv
_dsp=set()
for m_ in bpy.data.materials:
    if not (m_.node_tree and m_.name.split('_')[0] in ('mayor','vendor') and (m_.name.endswith(('_btop','_body')) or '_btopq' in m_.name)): continue
    for t_ in [x for x in m_.node_tree.nodes if x.type=='TEX_IMAGE']:
        im=t_.image
        if not im or im.name in _dsp or im.size[0]<64: continue
        w,h=im.size; px=np.array(im.pixels[:],dtype=np.float32).reshape(h,w,4); c=px[...,:3].copy()
        y=c@np.array([0.2126,0.7152,0.0722],np.float32); sel=(px[...,3]>0.9)&(y>0.03)&(y<0.6)
        for _ in range(2):
            p_=np.pad(c,((2,2),(2,2),(0,0)),mode='edge'); md=np.median(_swv(p_,(5,5),axis=(0,1)),axis=(-2,-1))
            c=np.where(sel[...,None],md,c)
        px[...,:3]=c; im.pixels[:]=px.ravel(); im.update(); _dsp.add(im.name)
print('NX r22 despeckled cloth',sorted(_dsp))
# ---------- 29. video (Dec 2, v22 eye pass): dolly() re-solved EVERY FRAME in the full-video render. In S18 the camera's push-in
#     to the poster moved the vendor toward the frame edge, so the re-aim swung the camera off the poster onto the tag and floor
#     (payoff ended without the poster). The dolly is meant to be constant per shot (12e): NXDFREEZE='S18:1790' solves it once
#     at the style-still frame and holds that offset for the whole shot, so the shot's own push-in to the poster plays.
_dolly_r22=dolly
_DFZ={}
def dolly(n):
    spec=dict(x.split(':') for x in os.environ.get('NXDFREEZE','').split(',') if x)
    if n not in spec: return _dolly_r22(n)
    cam=O['cam_'+n]; tg=O.get('tgt_'+n)
    if n not in _DFZ:
        f0=sc.frame_current; sc.frame_set(int(spec[n])); k=_dolly_r22(n)
        _DFZ[n]=(cam.delta_location.copy(),tg.delta_location.copy() if tg else None,k); sc.frame_set(f0)
        print('NX r29 dolly frozen',n,spec[n],k,flush=True)
    d,t,k=_DFZ[n]; w=1.0
    rp=dict((x.split(':')[0],x.split(':')[1:]) for x in os.environ.get('NXDRAMP','').split(',') if x)
    if n in rp:   # hand the frame back to the shot's own camera (push-in to the poster) over r0..r1
        r0,r1=int(rp[n][0]),int(rp[n][1]); u=min(1.0,max(0.0,(sc.frame_current-r0)/max(1,r1-r0))); w=1-u*u*(3-2*u)
    cam.delta_location=d*w
    if tg is not None and t is not None: tg.delta_location=t*w
    vl.update()
    if n=='S18' and n in rp and O.get('poster'):   # rack focus vendor -> poster across the same ramp (f/1.6 would leave the payoff poster soft)
        c0=cam.matrix_world.translation; dv=(O['S18_vendor'].matrix_world.translation-c0).length; dp=(O['poster'].matrix_world.translation-c0).length
        cam.data.dof.focus_object=None; cam.data.dof.focus_distance=dv*w+dp*(1-w)
    return k
#     The S18 TIL KONGEN tag (14j) is also re-placed in camera space every frame (_props6), so with the push-in it grew to fill
#     the lens over the poster. With NXDFREEZE the tag is placed once from the freeze frame and then stays put in the world (on the counter).
_props6_r22=_props6
_TFZ={}
def _props6(n):
    spec=dict(x.split(':') for x in os.environ.get('NXDFREEZE','').split(',') if x)
    if n=='S18' and n in spec and O.get('NX_tag18'):
        tg=O['NX_tag18']
        if n not in _TFZ:
            f0=sc.frame_current; c=O['cam_S18']; sc.frame_set(int(spec[n])); bpy.context.view_layer.update()
            d=(O['S18_vendor'].matrix_world.translation-c.matrix_world.translation).length
            _on_screen(tg,c,int(spec[n]),0.22,0.26,d-1.6); _TFZ[n]=tg.location.copy(); sc.frame_set(f0)
        tg.location=_TFZ[n]; bpy.context.view_layer.update()
        if n=='S05': pass
        return
    return _props6_r22(n)
# ---------- 30. owner review of the v22 video (Dec 2): every prop a style-round helper re-placed from the CURRENT camera
#     each frame (built for one still) jumped, slid or floated in motion. In video mode (NXVIDEO=1) these are solved ONCE
#     per shot and then stay put in the world. Plus the sawing stroke, the ship's tree lashing and the S16 flash.
_VID=os.environ.get('NXVIDEO')=='1'
if _VID:
    _d0=os.environ.get('NXDFREEZE','')
    pass   # 30a (test r30: freezing S05/S16 framing changed their composition, which the owner did not flag; only S18 is frozen, via env)
# 30b S09 years (owner: numerals 'glitch and spaz'): _years() turned/scaled/moved/hid the nearest numeral every frame, and the
#     8.4 m numerals stood 5 m from the camera path, so they flew through the lens. Video: fixed world layout, 0.32 scale
#     (2.7 m wide, like the round-2 signs), 3 m further from the path, turned 25 deg toward the oncoming camera, never hidden.
_years_r22=_years
def _years(n):
    if not _VID: return _years_r22(n)
    for o in _YR:
        o.hide_render=_YR0[o.name][1]; o.scale=_YRS[o.name]*0.42
        o.location=_YRL[o.name]+Vector((0,0.0,0)); o.rotation_euler=(math.radians(90),0,math.radians(-25))
    bpy.context.view_layer.update()
# 30c S16 '21 m' (owner: too quick to read): the paving numerals were re-placed in screen space each frame and left the frame
#     as the crane rose during '21 metres tall'. Video: paving numerals placed once (1495) and kept; plus a gold '21 m' tag hung
#     on the front of the tree by two gold cords, placed once from the 1530 camera, readable through the whole crane-up.
_h21_r22=_h21
_H21FZ={}
def _h21(n):
    if not _VID: return _h21_r22(n)
    H21.hide_render=(n!='S16')
    if n!='S16': return
    if 'p' not in _H21FZ:
        f0=sc.frame_current; sc.frame_set(1495); _h21_r22(n); _H21FZ['p']=(H21.location.copy(),H21.rotation_euler.copy(),H21.scale.copy()); sc.frame_set(f0)
    H21.location,H21.rotation_euler,H21.scale=_H21FZ['p']
_tag21=None
if _VID and O.get('cam_S16'):
    sc.frame_set(1530); bpy.context.view_layer.update(); c16=O['cam_S16']; dg=bpy.context.evaluated_depsgraph_get()
    fr=[c16.matrix_world@v for v in c16.data.view_frame(scene=sc)]; tr,br,bl,tl=fr; o_=c16.matrix_world.translation
    p_=bl+(br-bl)*0.5+(tl-bl)*0.50; d_=(p_-o_).normalized()
    hit,loc,nrm,idx,ob,mx=sc.ray_cast(dg,o_,d_)
    print('NX r30 21m tag ray',hit,ob.name if ob else None,flush=True)
    if hit:
        dist=(loc-o_).length; Hd=2*dist*math.tan(c16.data.angle_y/2) if c16.data.sensor_fit=='VERTICAL' else 2*dist*math.tan(c16.data.angle_x/2)*sc.render.resolution_y/sc.render.resolution_x
        cu=bpy.data.curves.new('NX_tag21','FONT'); cu.body='21 m'; cu.font=FONT; cu.size=1.0; cu.extrude=0.06; cu.bevel_depth=0.01; cu.align_x='CENTER'; cu.align_y='CENTER'
        _tag21=bpy.data.objects.new('NX_tag21',cu); sc.collection.objects.link(_tag21); _tag21.data.materials.append(bpy.data.materials['NX_num']); _tag21.data.materials.append(bpy.data.materials['NX_ink'])
        so_=_tag21.modifiers.new('ink','SOLIDIFY'); so_.thickness=0.02; so_.offset=1; so_.use_flip_normals=True; so_.material_offset=1
        s_=0.075*Hd/0.72; _tag21.scale=(s_,s_,s_); _tag21.location=loc-d_*0.35; dd=o_-_tag21.location
        _tag21.rotation_euler=(math.radians(90),0,math.atan2(dd.x,-dd.y)); _tag21.pass_index=3
        cm=bpy.data.materials['NX_num']; rgt=(c16.matrix_world.to_3x3()@Vector((1,0,0))); rgt.z=0; rgt.normalize()
        for sx in ():   # cords removed: from the low S16 camera they read as loose floating sticks
            a=_tag21.location+rgt*(sx*0.9*s_)+Vector((0,0,0.32*s_)); b=a+Vector((0,0,0.55*s_))
            bpy.ops.mesh.primitive_cylinder_add(radius=0.03*s_/1.0,depth=(b-a).length,location=(a+b)/2); cy=bpy.context.active_object; cy.name=f'NX_tag21cord{sx}'
            cy.rotation_mode='QUATERNION'; cy.rotation_quaternion=Vector((0,0,1)).rotation_difference((b-a).normalized()); cy.data.materials.append(cm); cy.parent=None
        for o_t in [_tag21]+[O.get(f'NX_tag21cord{sx}') for sx in (-1,1)]:
            if o_t: o_t.hide_render=True; o_t.keyframe_insert('hide_render',frame=0); o_t.hide_render=False; o_t.keyframe_insert('hide_render',frame=1480); o_t.hide_render=True; o_t.keyframe_insert('hide_render',frame=1666)
# 30d S16 gold flash (owner: 'weird golden flash' 53-54 s): the 8-frame sunburst flood behind the point_out gag (1614-1621).
#     Video: flood off (the stretch gag itself stays).
if _VID:
    for fc in [fc for fc in sc.node_tree.animation_data.action.fcurves if 'NX_floodfac' in fc.data_path]:
        for kp in fc.keyframe_points: kp.co[1]=0.0
    _ffac.inputs[1].default_value=0.0
# 30e S05 spy novel (owner: levitating): re-placed at a fixed screen point each frame, so it rode with the camera above the step.
#     Video: placed once from the 470 camera (the approved still), then dropped onto the floor below it by a ray cast.
_SPYFZ={}
_props6_r29=_props6
def _props6(n):
    _props6_r29(n)
    if not _VID or n!='S05' or not O.get('NX_spynovel05'): return
    bk=O['NX_spynovel05']
    if 'p' not in _SPYFZ:
        f0=sc.frame_current; sc.frame_set(470); bpy.context.view_layer.update(); c=O['cam_S05']
        d=(O['S05_offA'].matrix_world.translation-c.matrix_world.translation).length
        _on_screen(bk,c,470,0.50,0.13,d-0.15); bpy.context.view_layer.update()
        dg=bpy.context.evaluated_depsgraph_get(); lo=min((bk.matrix_world@Vector(v)).z for v in bk.bound_box)
        st=bk.location+Vector((0,0,0.05)); hit=False
        for _i in range(8):
            hit,loc,_,_,ob,_=sc.ray_cast(dg,st,Vector((0,0,-1)))
            if not hit or not any(k in ob.name for k in ('shadow','_SHW','SHT_','blob','NX_spynovel')): break
            st=loc-Vector((0,0,0.001))
        if hit: bk.location.z+=loc.z-lo+0.002
        _SPYFZ['p']=bk.location.copy(); sc.frame_set(f0); print('NX r30 spy novel on',ob.name if hit else None,round(_SPYFZ['p'].z,3),flush=True)
    bk.location=_SPYFZ['p']; bpy.context.view_layer.update()
# 30f S10 sawing (owner: 'sawing incorrectly'): the saw sat still (7 cm once) with both sawyers' arms hanging. Video: a real
#     two-man crosscut stroke: saw slides +-0.14 m along its blade every 16 f (986-1046, eased in/out), each sawyer's BOTH arms
#     reach his handle every frame (pivot turned at the handle, arm stretched to the grip: loose-limb), bodies rock with the pull.
_SAWL={}
_HLH={1:Vector((0.0666,0,-0.146)),-1:Vector((-0.0677,0,-0.146))}   # handlib.HL: hand centre on the plain 'arm' card
def _saw10(n):
    if not _VID or n!='S10' or not O.get('W_saw'): return
    f=sc.frame_current; s=O['W_saw']; s.delta_location=(0,0,0)
    for who in ('mayor','lordm'):
        for side in ('1','-1'):
            pv=O.get(f'S10_{who}_ap{side}')
            if pv: pv.scale=(1.0,1.0,1.0)
    a0,a1=986,1046
    if not (a0-4<=f<=a1+4): return
    env=min(1.0,max(0.0,(f-(a0-4))/8.0),max(0.0,((a1+4)-f)/8.0))
    ph=math.sin(2*math.pi*(f-a0)/16.0); s.delta_location=(0.14*env*ph,0,0)
    for who,hn in (('mayor','W_sawh-1'),('lordm','W_sawh1')):
        ln=O.get(f'S10_{who}_lean')
        if ln: ln.rotation_euler.y=ln.rotation_euler.y+0.07*env*ph
        bpy.context.view_layer.update()
        for side in ('1','-1'):
            pv=O.get(f'S10_{who}_ap{side}')
            if not pv: continue
            for k in [x for x in pv.children if 'pose' in x.name]: k.hide_render=True
            arm=O.get(f'S10_{who}_arm{side}_arm')
            if arm: arm.hide_render=False
            if not arm: continue
            corr=Vector((0,0,0))
            for _it in range(4):   # aim, measure the drawn hand, correct (pivot planes on mirrored rigs are not exactly the picture plane)
                pv.rotation_euler.y=0.0; pv.scale=(1.0,1.0,1.0); bpy.context.view_layer.update()
                h=pv.matrix_world.inverted()@(arm.matrix_world@_HLH[int(side)])   # hand centre (handlib HL) in pivot space at zero turn
                H=O[hn].matrix_world.translation+corr; P=pv.matrix_world.translation
                hw=arm.matrix_world@_HLH[int(side)]; Cc=O['cam_S10'].matrix_world.translation; Ht=Cc+(H-Cc)*((hw.y-Cc.y)/max(H.y-Cc.y,1e-3))   # sawyers stand 0.30 m behind the handles (25d): aim along the camera ray through the handle, at the hand's depth, so on screen the hand sits on the grip
                dv=pv.matrix_world.inverted()@Ht   # target in the pivot's own rest frame (handles mirrored rigs: lordm faces the other way)
                ld=math.hypot(dv.x,dv.z); k=1.0
                for _i in range(3):   # stretch along the arm (pivot local Z: the arm hangs along -Z), then aim the stretched hand
                    k=min(1.7,max(0.85,k*ld/max(math.hypot(h.x,k*h.z),1e-3)))
                th=math.atan2(dv.x,dv.z)-math.atan2(h.x,k*h.z); th=(th+math.pi)%(2*math.pi)-math.pi
                pv.rotation_euler.y=th; pv.scale=(1.0,1.0,k)
                bpy.context.view_layer.update(); hw2=arm.matrix_world@_HLH[int(side)]; Cc=O['cam_S10'].matrix_world.translation; Hh=O[hn].matrix_world.translation; Hp=Cc+(Hh-Cc)*((hw2.y-Cc.y)/max(Hh.y-Cc.y,1e-3)); e=Hp-hw2; corr=corr+Vector((e.x,0,e.z))*((Hh.y-Cc.y)/max(hw2.y-Cc.y,1e-3))
    bpy.context.view_layer.update()
# 30g S12 tree on the ship (owner: not attached; 'weird beam'): the cones sat half through the deck and the mast ran through
#     the tree. Video: tree lifted onto three timber cradles, lashed with three ropes shrink-wrapped round it, mast hidden in S12.
_shipdone=[False]
def _ship12(n):
    if not _VID: return
    for nm in ('P_mast','P_mast_ink'):
        if O.get(nm): O[nm].hide_render=(n=='S12')
    if n!='S12' or _shipdone[0]: return
    _shipdone[0]=True; tb=O['P_tree_base']; deck=O['P_deck']; bpy.context.view_layer.update()
    parts=[o for o in tb.children_recursive if o.type=='MESH' and not o.name.endswith('_ink')]
    lo=min((o.matrix_world@Vector(v)).z for o in parts for v in o.bound_box)
    dtop=max((deck.matrix_world@Vector(v)).z for v in deck.bound_box)
    lift=dtop+0.10-lo; tb.location.z+=lift; bpy.context.view_layer.update()
    wood=bpy.data.materials.get('NX_cradle') or bpy.data.materials.new('NX_cradle'); wood.use_nodes=True; wood.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0.30,0.17,0.08,1)
    rope=bpy.data.materials.get('NX_rope') or bpy.data.materials.new('NX_rope'); rope.use_nodes=True; rope.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0.86,0.74,0.50,1)
    tgt=[o for o in parts if 'trunk' in o.name]+sorted([o for o in parts if '_c' in o.name],key=lambda o:-o.matrix_world.translation.x)
    for i,t in enumerate(tgt[:3]):
        c=t.matrix_world.translation; r=max(t.dimensions.y,t.dimensions.z)/2
        z0=min((t.matrix_world@Vector(v)).z for v in t.bound_box)
        bpy.ops.mesh.primitive_cube_add(size=1,location=(c.x,c.y,(dtop+z0)/2)); cr=bpy.context.active_object; cr.name=f'NX_cradle{i}'
        cr.scale=(0.6,min(2.6,2*r*0.9),max(0.12,z0-dtop+0.20)); cr.data.materials.append(wood); cr.parent=deck; cr.matrix_parent_inverse=deck.matrix_world.inverted()
        bpy.ops.mesh.primitive_torus_add(major_radius=r*1.3,minor_radius=0.10,location=c,rotation=(0,math.radians(90),0)); ro=bpy.context.active_object; ro.name=f'NX_rope{i}'
        sw=ro.modifiers.new('wrap','SHRINKWRAP'); sw.target=t; sw.wrap_method='NEAREST_SURFACEPOINT'; sw.offset=0.07
        ro.data.materials.append(rope); ro.parent=t; ro.matrix_parent_inverse=t.matrix_world.inverted()
        for col in list(cr.users_collection): pass
    print('NX r30 ship tree lifted',round(lift,2),'cradles/ropes',len(tgt[:3]),flush=True)
_shot_setup_r29=shot_setup
def shot_setup(n):
    _shot_setup_r29(n); _saw10(n); _ship12(n)
    if _VID: _years(n); _h21(n)
