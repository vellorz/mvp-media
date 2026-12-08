# Shared Blender helpers for the Black Friday short (Rick method: painted 3D sets + flat 2D cut-out cast)
import bpy, bmesh, math, random, json, os
from mathutils import Vector
TX='/root/cc/tex/'
sc=None; C_SET=None; C_NOI=None; MC={}; CHRC={}; CAM={}; TGT={}
def init(end):
    global sc,C_SET,C_NOI
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc=bpy.context.scene; sc.render.fps=30; sc.frame_start=0; sc.frame_end=end
    C_SET=col('SET'); C_NOI=col('NOINK'); return sc
def col(n,parent=None):
    c=bpy.data.collections.new(n); (parent or bpy.context.scene.collection).children.link(c); return c
def put(o,c):
    if c in o.users_collection and len(o.users_collection)==1: return o
    for cc in list(o.users_collection): cc.objects.unlink(o)
    c.objects.link(o); return o
def apply(o):
    bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active=o; o.select_set(True)
    bpy.ops.object.transform_apply(location=False,rotation=True,scale=True); o.select_set(False)
def lin(c): return tuple((v/255)**2.2 for v in c)
def nodes(m): m.use_nodes=True; return m.node_tree.nodes,m.node_tree.links
# ---------------- materials ----------------
def _paint(m,grain=0.10,ao=0.30):
    """round 4: painted look for set materials: low-freq brush grain (object space) + AO crease darkening (Rick's painted sets, not clean CG)."""
    N,L=m.node_tree.nodes,m.node_tree.links; p=N['Principled BSDF']; bc=p.inputs['Base Color']
    if bc.links: src=bc.links[0].from_socket
    else:
        rg=N.new('ShaderNodeRGB'); rg.outputs[0].default_value=tuple(bc.default_value); src=rg.outputs[0]
    tc=N.new('ShaderNodeTexCoord'); nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=3.2; nz.inputs['Detail'].default_value=6.0; nz.inputs['Roughness'].default_value=0.62
    L.new(tc.outputs['Object'],nz.inputs['Vector'])
    mr=N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=0.3; mr.inputs['From Max'].default_value=0.7; mr.inputs['To Min'].default_value=1-grain; mr.inputs['To Max'].default_value=1+grain*0.6
    L.new(nz.outputs['Fac'],mr.inputs['Value'])
    # round 5 (A2/A4): fine grit in object space (~1-3 cm features) so near surfaces carry painted detail, not flat CG colour
    nf=N.new('ShaderNodeTexNoise'); nf.inputs['Scale'].default_value=55.0; nf.inputs['Detail'].default_value=8.0; nf.inputs['Roughness'].default_value=0.75
    L.new(tc.outputs['Object'],nf.inputs['Vector'])
    mf=N.new('ShaderNodeMapRange'); mf.inputs['From Min'].default_value=0.35; mf.inputs['From Max'].default_value=0.65; mf.inputs['To Min'].default_value=0.76; mf.inputs['To Max'].default_value=1.10   # r6: stronger grit (round-5 surface detail 17.9 vs Rick 75+)
    L.new(nf.outputs['Fac'],mf.inputs['Value'])
    vo=N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=140.0; L.new(tc.outputs['Object'],vo.inputs['Vector'])
    vr=N.new('ShaderNodeMapRange'); vr.inputs['From Min'].default_value=0.0; vr.inputs['From Max'].default_value=0.12; vr.inputs['To Min'].default_value=0.58; vr.inputs['To Max'].default_value=1.0
    L.new(vo.outputs['Distance'],vr.inputs['Value'])
    mg=N.new('ShaderNodeMath'); mg.operation='MULTIPLY'; L.new(mf.outputs['Result'],mg.inputs[0]); L.new(vr.outputs['Result'],mg.inputs[1])
    # r6: vertical brush streaks (stretched noise) + fine speckle, the painted surface marks Rick's sets carry
    ms=N.new('ShaderNodeMapping'); ms.inputs['Scale'].default_value=(34.0,34.0,3.0); L.new(tc.outputs['Object'],ms.inputs['Vector'])
    ns=N.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=1.0; ns.inputs['Detail'].default_value=10.0; ns.inputs['Roughness'].default_value=0.7; L.new(ms.outputs['Vector'],ns.inputs['Vector'])
    rs=N.new('ShaderNodeMapRange'); rs.inputs['From Min'].default_value=0.3; rs.inputs['From Max'].default_value=0.7; rs.inputs['To Min'].default_value=0.84; rs.inputs['To Max'].default_value=1.10; L.new(ns.outputs['Fac'],rs.inputs['Value'])
    nk=N.new('ShaderNodeTexNoise'); nk.inputs['Scale'].default_value=260.0; nk.inputs['Detail'].default_value=2.0; L.new(tc.outputs['Object'],nk.inputs['Vector'])
    rk=N.new('ShaderNodeMapRange'); rk.inputs['From Min'].default_value=0.35; rk.inputs['From Max'].default_value=0.65; rk.inputs['To Min'].default_value=0.88; rk.inputs['To Max'].default_value=1.06; L.new(nk.outputs['Fac'],rk.inputs['Value'])
    mg3=N.new('ShaderNodeMath'); mg3.operation='MULTIPLY'; L.new(mg.outputs[0],mg3.inputs[0]); L.new(rs.outputs['Result'],mg3.inputs[1])
    mg4=N.new('ShaderNodeMath'); mg4.operation='MULTIPLY'; L.new(mg3.outputs[0],mg4.inputs[0]); L.new(rk.outputs['Result'],mg4.inputs[1])
    if PAINT_INK:   # sth r4b (HEAVY COMIC tier, matrix row 27: inked tier carries no grain): fine grit, voronoi pits and speckle neutral; detail comes from traced ink in the textures
        for n_ in (mf,vr,rk): n_.inputs['To Min'].default_value=1.0; n_.inputs['To Max'].default_value=1.0
        rs.inputs['To Min'].default_value=0.95; rs.inputs['To Max'].default_value=1.03
    mg2=N.new('ShaderNodeMath'); mg2.operation='MULTIPLY'; L.new(mg4.outputs[0],mg2.inputs[0]); L.new(mr.outputs['Result'],mg2.inputs[1])
    a=N.new('ShaderNodeAmbientOcclusion'); a.samples=6; a.inputs['Distance'].default_value=0.35
    ar=N.new('ShaderNodeMapRange'); ar.inputs['To Min'].default_value=1-ao; ar.inputs['To Max'].default_value=1.0
    L.new(a.outputs['AO'],ar.inputs['Value'])
    m1=N.new('ShaderNodeMix'); m1.data_type='RGBA'; m1.blend_type='MULTIPLY'; m1.inputs['Factor'].default_value=1.0
    L.new(src,m1.inputs[6]); L.new(mg2.outputs[0],m1.inputs[7])
    m2=N.new('ShaderNodeMix'); m2.data_type='RGBA'; m2.blend_type='MULTIPLY'; m2.inputs['Factor'].default_value=1.0
    L.new(m1.outputs[2],m2.inputs[6]); L.new(ar.outputs['Result'],m2.inputs[7])
    L.new(m2.outputs[2],bc)
    return m
PAINT=True
PAINT_INK=True   # sth r4b
def surf(name,img,tile,rough=0.85,rot=0.0,gen=False,emit=0.0):
    """tiled painted texture, box projected. gen=True fits the image once over the object's bounding box."""
    key=name
    if key in MC: return MC[key]
    m=bpy.data.materials.new(name); N,L=nodes(m); p=N['Principled BSDF']; p.inputs['Roughness'].default_value=rough
    p.inputs['Specular IOR Level'].default_value=0.2
    tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping')
    if gen: L.new(tc.outputs['Generated'],mp.inputs['Vector'])
    else:
        L.new(tc.outputs['Object'],mp.inputs['Vector']); mp.inputs['Scale'].default_value=(1/tile[0],1/tile[1],1/tile[1]); mp.inputs['Rotation'].default_value=(0,0,rot)
    it=N.new('ShaderNodeTexImage'); it.image=bpy.data.images.load(TX+img+'.png',check_existing=True); it.projection='BOX'; it.projection_blend=0.1
    L.new(mp.outputs['Vector'],it.inputs['Vector']); L.new(it.outputs['Color'],p.inputs['Base Color'])
    if emit: L.new(it.outputs['Color'],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=emit
    if PAINT and not emit: _paint(m)
    MC[key]=m; return m
def flat(name,rgb,rough=0.7,emit=0.0,metal=0.0):
    if name in MC: return MC[name]
    m=bpy.data.materials.new(name); N,L=nodes(m); p=N['Principled BSDF']
    p.inputs['Base Color'].default_value=(*rgb,1); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal
    p.inputs['Specular IOR Level'].default_value=0.3
    if emit: p.inputs['Emission Color'].default_value=(*rgb,1); p.inputs['Emission Strength'].default_value=emit
    if PAINT and not emit and not metal: _paint(m)
    MC[name]=m; return m
INK_EMIT=1.0   # dc14 rule 341
import os as _os
INK_RGB=tuple(int(v) for v in _os.environ.get('INK_RGB','62,36,72').split(','))
HEAD_TINT=(0.93,0.98,1.10)
TORSO_EMIT,TORSO_BASE=0.55,0.5   # r11 (row 10): torso/body cards take less lamp light so the baked 12 % cylinder falloff is what reads (lamp gradients made it 0-41 %)
HEAD_EMIT,HEAD_BASE=1.0,0.12   # r8: heads hold their cream (411a flat cream heads; 355 skin B/R)
def card_mat(name,img,emit=0.3,rough=1.0,base=1.0,tint=True):
    if name in MC: return MC[name]
    m=bpy.data.materials.new(name); N,L=nodes(m); p=N['Principled BSDF']; p.inputs['Roughness'].default_value=rough
    p.inputs['Specular IOR Level'].default_value=0.0
    it=N.new('ShaderNodeTexImage'); it.image=bpy.data.images.load(img if img.startswith('/') else TX+img+'.png',check_existing=True); it.interpolation='Cubic'
    if base<1.0:   # sth r7 (411a flat cream heads, 355 skin): less lamp-tinted diffuse, more of the card's own cream emission
        mb=N.new('ShaderNodeMixRGB'); mb.blend_type='MULTIPLY'; mb.inputs['Fac'].default_value=1.0; mb.inputs['Color2'].default_value=(base,base,base,1)
        L.new(it.outputs['Color'],mb.inputs['Color1']); L.new(mb.outputs['Color'],p.inputs['Base Color'])
    else: L.new(it.outputs['Color'],p.inputs['Base Color'])
    if emit and base<1.0 and tint:   # r10 (row 19): AgX Punchy pushes cream toward peach (raw B/R 0.80); heads emit a slightly cooler cream so the graded face reads G/R 0.92 B/R 0.86
        mt=N.new('ShaderNodeMixRGB'); mt.blend_type='MULTIPLY'; mt.inputs['Fac'].default_value=1.0; mt.inputs['Color2'].default_value=(*HEAD_TINT,1)
        oi=N.new('ShaderNodeObjectInfo'); mo=N.new('ShaderNodeMixRGB'); mo.blend_type='MULTIPLY'; mo.inputs['Fac'].default_value=1.0   # r11 (row 19): per-shot skin trim via the object colour (default white = no change)
        L.new(it.outputs['Color'],mt.inputs['Color1']); L.new(mt.outputs['Color'],mo.inputs['Color1']); L.new(oi.outputs['Color'],mo.inputs['Color2']); L.new(mo.outputs['Color'],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=emit
    elif emit: L.new(it.outputs['Color'],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=emit
    # dc14 rule 341: ink is unlit. Texture pixels as dark as the plum ink (linear luminance <= 0.022) render as pure emission of their own
    # colour, so lamp light cannot push line cores red or magenta; alpha is applied once, outside the mix
    bw=N.new('ShaderNodeRGBToBW'); L.new(it.outputs['Color'],bw.inputs[0])
    mr=N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=0.022; mr.inputs['From Max'].default_value=0.036; mr.inputs['To Min'].default_value=1.0; mr.inputs['To Max'].default_value=0.0
    L.new(bw.outputs[0],mr.inputs['Value'])
    em=N.new('ShaderNodeEmission'); em.inputs['Color'].default_value=(*lin(INK_RGB),1.0); em.inputs['Strength'].default_value=INK_EMIT   # one calibrated plum, pre-compensated for AgX Punchy (raw (50,28,42) showed as (45,25,24))
    mx=N.new('ShaderNodeMixShader'); L.new(mr.outputs[0],mx.inputs['Fac']); L.new(p.outputs[0],mx.inputs[1]); L.new(em.outputs[0],mx.inputs[2])
    ac=N.new('ShaderNodeMapRange'); ac.clamp=True; ac.inputs['From Min'].default_value=0.04; ac.inputs['From Max'].default_value=1.0; L.new(it.outputs['Alpha'],ac.inputs['Value'])   # sth r29 (verifier row 28: dotted pale rings at the feet): texels with alpha < 4 % (paint residue, cubic overshoot) are fully transparent, so they never enter IndexOB and grow an ink ring
    tr=N.new('ShaderNodeBsdfTransparent'); ma=N.new('ShaderNodeMixShader'); L.new(ac.outputs[0],ma.inputs['Fac']); L.new(tr.outputs[0],ma.inputs[1]); L.new(mx.outputs[0],ma.inputs[2])
    out=N['Material Output']; L.new(ma.outputs[0],out.inputs['Surface'])
    MC[name]=m; return m
# ---------------- geometry (bmesh, no operators: fast with thousands of objects) ----------------
from mathutils import Matrix, Euler
def _obj(n,bm,m,coll,smooth=False):
    me=bpy.data.meshes.new(n); bm.to_mesh(me); bm.free()
    if smooth:
        for f in me.polygons: f.use_smooth=True
    o=bpy.data.objects.new(n,me); (coll or C_SET).objects.link(o); me.materials.append(m); return o
def box(n,c,s,m,coll=None,bv=0.03,seg=2):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1.0); bmesh.ops.scale(bm,vec=Vector(s),verts=bm.verts)
    o=_obj(n,bm,m,coll); o.location=c
    if bv: b=o.modifiers.new('bv','BEVEL'); b.width=bv; b.segments=seg; b.limit_method='ANGLE'
    return o
def cyl(n,c,r,d,m,v=24,coll=None,r2=None,rot=(0,0,0)):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,cap_tris=False,segments=v,radius1=r,radius2=(r if r2 is None else r2),depth=d)
    bmesh.ops.rotate(bm,cent=(0,0,0),matrix=Euler(rot).to_matrix(),verts=bm.verts)
    o=_obj(n,bm,m,coll,smooth=v>12); o.location=c
    if v>12:
        try: o.data.set_sharp_from_angle(angle=math.radians(40))
        except Exception: pass
    return o
def sph(n,c,r,m,sc_=(1,1,1),coll=None,seg=16):
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=max(6,seg//2),radius=r)
    bmesh.ops.scale(bm,vec=Vector(sc_),verts=bm.verts); o=_obj(n,bm,m,coll,smooth=True); o.location=c; return o
FACING={'-Y':0.0,'+X':math.pi/2,'+Y':math.pi,'-X':-math.pi/2}
def plane(n,c,w,h,m,coll=None,face='-Y',horiz=False):
    """card whose front (readable side, UV upright) faces the given axis; horiz=True lies flat, image up = +Y"""
    me=bpy.data.meshes.new(n); vs=[(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)]
    me.from_pydata(vs,[],[(0,1,2,3)]); uv=me.uv_layers.new(name='UVMap')
    for i,co in enumerate([(0,0),(1,0),(1,1),(0,1)]): uv.data[i].uv=co
    if not horiz: me.transform(Matrix.Rotation(FACING[face],4,'Z')@Matrix.Rotation(math.pi/2,4,'X'))
    o=bpy.data.objects.new(n,me); (coll or C_SET).objects.link(o); me.materials.append(m); o.location=c; return o
def vis(o,ranges):
    """hide_render keyed so the object shows only inside the given frame ranges (merged, sorted)"""
    rs=sorted([list(r) for r in ranges if r[1]>=r[0]]); M=[]
    for a,b in rs:
        if M and a<=M[-1][1]+1: M[-1][1]=max(M[-1][1],b)
        else: M.append([a,b])
    o.hide_render=True; o.keyframe_insert('hide_render',frame=-1)
    for a,b in M:
        o.hide_render=False; o.keyframe_insert('hide_render',frame=a)
        o.hide_render=True; o.keyframe_insert('hide_render',frame=b+1)
    for fc in o.animation_data.action.fcurves:
        if fc.data_path=='hide_render':
            for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
    o['vis']=json.dumps(M)
def kloc(o,f,loc,interp=None):
    o.location=loc; o.keyframe_insert('location',frame=f)
def krot(o,f,rot): o.rotation_euler=rot; o.keyframe_insert('rotation_euler',frame=f)
def kscale(o,f,s): o.scale=s; o.keyframe_insert('scale',frame=f)
def linear(o):
    if o.animation_data and o.animation_data.action:
        for fc in o.animation_data.action.fcurves:
            if fc.data_path!='hide_render':
                for kp in fc.keyframe_points: kp.interpolation='LINEAR'
def empty(n,loc=(0,0,0),parent=None,coll=None):
    e=bpy.data.objects.new(n,None); (coll or C_SET).objects.link(e); e.location=loc
    if parent: e.parent=parent
    return e
# ---------------- cameras ----------------
def cam(n,lens,fs=5.6):
    cd=bpy.data.cameras.new('cam_'+n); cd.lens=lens; cd.dof.use_dof=True; cd.dof.aperture_fstop=fs; cd.clip_start=0.05; cd.clip_end=800
    co=bpy.data.objects.new('cam_'+n,cd); sc.collection.objects.link(co); tg=bpy.data.objects.new('tgt_'+n,None); sc.collection.objects.link(tg)
    c=co.constraints.new('TRACK_TO'); c.target=tg; c.track_axis='TRACK_NEGATIVE_Z'; c.up_axis='UP_Y'; cd.dof.focus_object=tg
    CAM[n]=co; TGT[n]=tg; return co,tg
TILT=json.load(open('/root/cc/src/tilt.json')) if os.path.exists('/root/cc/src/tilt.json') else {}
def path(n,keys):
    """keys: (frame, cam_loc, target_loc[, lens])"""
    co,tg=CAM[n],TGT[n]
    for k in keys:
        f,l,t=k[:3]
        dv=TILT.get(n,0)   # det r4 (text T1): tilt down so faces clear the 71.7 % caption band (tiltcalc.py writes tilt.json)
        if dv:
            ln=k[3] if len(k)>3 else co.data.lens; dist=math.dist(l,t); t=(t[0],t[1],t[2]-dv*36.0/ln*dist)
        kloc(co,f,l); kloc(tg,f,t)
        if len(k)>3: co.data.lens=k[3]; co.data.keyframe_insert('lens',frame=f)
# ---------------- 2D cut-out cast ----------------
import expressions as XL   # Rick-style expression library: adds LIBRARY faces to characters with "library" in cast.json
import os as _os_; CI=XL.expand(json.load(open(_os_.environ.get('CASTJSON', '/root/cc/src/cast.json'))))
if _os_.environ.get('FACES152','0')=='1':   # rule 633 (owner 22:00Z): faces152 cards exist in the texture set (l607/regen_heads.py); add the
    for _c in CI.values():                  # keys the scene uses: deadpan_tick (resting face, replaces neutral at every angle) + blink_half
        _fs=_c.get('faces')
        if not isinstance(_fs,dict): continue
        for _k in [k for k in list(_fs) if k.split('@')[0]=='neutral']:
            _fs.setdefault('deadpan_tick'+_k[len('neutral'):],_fs[_k])
        if 'blink' in _fs: _fs.setdefault('blink_half',_fs['blink'])
# r7 (round-6 visual: round bodies torso 0.63, legs 0.88 head-heights; need 0.7-1.05 / 0.9-1.5): round body cards stretched 1.118x up from the feet
BSY={'kid':0.82,'tall':1.075,'short':1.075,'round':1.075}   # sth r4c (matrix row 21: upright 3.7-4.05 H; rig412 read 3.65 H): body cards 1.075 -> ~3.75 H   # rvk Dec 5: 'kid' = Rick kids (T008 kid 2 of 12; same head, shorter body; 0.82 INFERRED, no kid lengths measured)
BSY_OLD={'tall':1.035,'short':1.035,'round':1.035}   # bcn: 1.035 (1.045 put legs on the 1.30 H edge on this rig); rule 336 rig fix ported from DC z0l0eh 09eca41 (torso ~1.0 H, legs ~1.25 H, total ~3.25 H); was 0.91
LEGX=-50; H1=1100+LEGX   # rvk Dec 5: = cast.LEGX (T008 legs 1.27 head H); was 150   # ldn rule 412: = cast.LEGX/H1 (taller legs; body/leg cards H1 rows)
HR=H1/1100.0
def LEG_DZ(sy): return 1.1*sy*LEGX/1100.0   # every torso/arm/head pivot moves up by this
ARM_Q=0.91   # arm cards keep their rule-329 size   # det r4: body cards z 0.91 about the feet (torso/legs were 1.10/1.36 head widths)
BSY0=1.0   # r8b: one Rick build for every kind (cast.py GB/HEMY), no stretch
# r8b (owner Nov 20: clone Rick's build; guide v1.3 x.3): head 0.43 m wide = H; torso 0.962->0.532 = 1.00 H; legs 0.532->-0.014 = 1.27 H;
# head disc centre 1.167 (top 1.382): total 3.25 H. Shoulder pivots 0.95, hand (HAND_Z 0.407) at the hem.
HS=0.43/0.586   # head card scale vs rounds 1-7 (disc 800/1024 of a 0.75 card)
GEO={'kid':(0.966,0.120,0.868),'tall':(0.966,0.125,0.868),'short':(0.966,0.112,0.868),'round':(0.966,0.179,0.868)}   # rvk Dec 5: pivots follow WK (was 0.150/0.156/0.154)   # bcn: rule 336 pivots from DC 09eca41 (narrower torsos)
GEO_OLD={'tall':(0.966,0.141,0.86),'short':(0.966,0.156,0.86),'round':(0.966,0.165,0.86)}   # r7b (owner Nov 22 sheet comment 'arm issue?': arm roots poked out above the rounded shoulders): shoulder pivot 0.92 -> 0.86 and x out to the outline (0.126/0.142/0.151 -> 0.141/0.156/0.165) so the arm stroke grows out of the side outline instead of a parallel line with a sliver.   # r7det (rule 329, Rick f606: head overlaps the capsule top ~0.3 H): head and shoulders 0.03 lower; was 0.996/0.95
#   # r9: shoulders follow the narrower torso (0.73-0.89 H)
# r5b (owner Nov 23 test clip, rule 354b): both arm pivots sat at y -0.006, so the two arm cards were COPLANAR; where one arm's
# transparent canvas overlapped the other arm's ink, Cycles skipped the ink on some samples (grey, see-through arm, hand 'behind' the body).
# Every card of one character now has its own depth: body 0 > left arm -0.004 > right arm -0.006 > pose cards 3.5 mm nearer still > face -0.012.
ARM_Y={-1:-0.004,1:-0.006}; POSE_DY=-0.0035
# r8b (owner review 2, Nov 23 14:46Z: clap hands higher and touching, chin taps higher on the face): these four pose drawings sit IN
# FRONT of the face disc (-12 mm) and behind the head effects (-16 mm): left -13.25, right -14.75 mm (rule 354b gaps >= 1.25 mm).
# Exception to rule 268 for these poses only (= cast.FRONT_POSES).
FRONT_POSES={'clap_up_open','clap_up','chin_hi','chin_hi_tap'}; FRONT_Y={-1:-0.01325,1:-0.01475}
BACK_Y=0.00275   # r10 walk: leading-side arm card 2.75 mm behind the body card (1.25 mm from the legs card and the 'behind' fx layer)   # depths -4, -6, -7.5, -9.5 mm: every pair >= 1.5 mm apart, all behind the face (-12)
FOOT_LIFT=0.0173   # r5b (owner Nov 23: 'feet clipping through the floor'): drawn foot bottom sat at z -0.016 (over half the 2.9 cm foot under the floor); now +0.001
ARM_W,ARM_H,ARM_OFF=0.744,0.558,0.242   # r6: arm canvas 1200 wide (bent forearm swings outward)
SHADOW=None
def chr_coll(shot):
    if shot not in CHRC: CHRC[shot]=col('CHR_'+shot)
    return CHRC[shot]
# r11 (owner Nov 23 3:40 PM CT: "when the people walk really closely together ... their overlapping shadows cause the shadow to kind of
# disappear or glitch out"): every ground blob sat at z 0.004, so two overlapping blobs were coplanar transparent cards and Cycles
# flickered between them. Each character now gets its own blob height, 1.3 mm apart (2.5-6.4 mm above the floor, under every card),
# and rigcheck SHADOW_OVERLAP fails any two overlapping blobs closer than 1 mm in height.
_SHN=[0]
def _shadow_z():
    z=0.0025+0.0011*(_SHN[0]%12); _SHN[0]+=1; return z   # bcn r3: %4 put the 1st and 5th blob of a 12-founder shot on one plane (rigcheck SHADOW_OVERLAP S10/S12)

def char(inst,kind,shot,loc,rng,face0=None,arms=('arm','arm'),scale=1.0,walker=False,camname=None):
    c=CI[kind]; top,shx,shz=GEO[c['body']]; _q=BSY[c['body']]; top=-0.04+(top+0.04)*_q+FOOT_LIFT+LEG_DZ(_q); shz=-0.04+(shz+0.04)*_q+FOOT_LIFT+LEG_DZ(_q); C=chr_coll(shot)
    root=empty(inst,loc,coll=C); root.scale=(scale,)*3
    bb=root.constraints.new('LOCKED_TRACK'); bb.target=CAM[camname or shot]; bb.track_axis='TRACK_NEGATIVE_Y'; bb.lock_axis='LOCK_Z'
    bodies={}
    for key in (['body','bodyw1','bodyw2'] if walker else ['body']):
        sy=BSY[c['body']]; b=plane(f'{inst}_{key}',(0,0,0),0.8,1.1*sy*HR,card_mat(f'{kind}_{key}',f'{kind}_{key}'),coll=C); b.parent=root; b.location=(0,0,-0.04+0.55*sy*HR+FOOT_LIFT); bodies[key]=b
    hp=empty(inst+'_hp',(0,0,top),root,coll=C)
    _sk=XL.SKIN.get(c.get('skin'),(252,246,236)) if isinstance(c.get('skin'),str) else tuple(c.get('skin',(252,246,236)))[:3]; neck=plane(inst+'_head',(0,0,0),0.16*HS,0.16*HS,flat('skin_'+str(_sk[0])+'_'+str(_sk[1]),lin(_sk),0.9),coll=C); neck.parent=hp; neck.location=(0,0.004,0.04)
    F={}
    for fk in c['faces']:
        _pt,_pb=XL.pads(c)   # round 3: tall hats/hair/beards use a taller head texture; card grows by the same ratio, head disc stays put
        f=plane(f'{inst}_d_{fk}',(0,0,0),0.75*HS,0.75*HS*(1024+_pt+_pb)/1024,card_mat(f'{kind}_h_{fk}',f'{kind}_h_{fk}',emit=HEAD_EMIT,base=HEAD_BASE),coll=C); f.parent=hp; f.location=(0,-0.012,0.2535*HS+0.75*HS*(_pt-_pb)/2048); F[fk]=f
    A={}
    for sx,ak in zip((-1,1),arms):
        # r7 (rule 268): arms sit BEHIND the face disc (face -0.012) and in front of the body (0): a raised hand can never paint over its own face
        ap=empty(f'{inst}_ap{sx}',(sx*shx,ARM_Y[sx],shz),root,coll=C); A[sx]={'piv':ap,'cards':{}}
        keys=[ak] if isinstance(ak,str) else sorted(set(k for _,k in ak))
        if 'armS' not in keys: keys=keys+['armS']   # r7: straight card swapped in automatically while the arm is raised past 70 deg
        for k in keys:
            tk=f'{kind}_{k}'+('_L' if sx<0 else '')   # r7 (rule 272): mirrored texture, never a negative scale
            a=plane(f'{inst}_arm{sx}_{k}',(0,0,0),ARM_W*ARM_Q,ARM_H*ARM_Q,card_mat(tk,tk),coll=C); a.parent=ap; a.location=(0,0,-ARM_OFF*ARM_Q)
            a.visible_shadow=False   # r7b (owner Nov 22 'arm issue?'): the sun cast the arm card's shadow onto the torso as a dark notch on the lit side; Rick's arms cast none
            A[sx]['cards'][k]=a
        A[sx]['sched']=[(rng[0],ak)] if isinstance(ak,str) else ak
    sh=plane(inst+'_shadow',(0,0,0),1.0,0.45,card_mat('shadowblob','shadow',emit=0.0),coll=C,horiz=True); sh.parent=root; sh.location=(0,0,_shadow_z())   # r11: each character's blob on its own height, so two blobs never share a plane
    sh.visible_shadow=False   # r5b (owner Nov 23 'box-like shadow on the ground'): the flat blob card blocked the sun over its whole rectangle, so a dark box sat under every character
    ch=dict(inst=inst,kind=kind,root=root,hp=hp,F=F,A=A,bodies=bodies,rng=rng,faces=[],walk=[],neck=neck,shadow=sh,top=top,shot=shot)
    if face0: ch['faces'].append((rng[0],face0))
    for sx in (-1,1): krot(A[sx]['piv'],rng[0],(0,math.radians(-8)*sx,0))
    return ch
def face(ch,f,k):
    if _os_.environ.get('FACES152','0')=='1' and k.split('@')[0]=='neutral' and 'deadpan_tick'+k[len('neutral'):] in ch['F']: k='deadpan_tick'+k[len('neutral'):]   # rule 633 rest face
    if k not in ch['F']:
        alt={'shock':['horror','wow','raise'],'happy':['hope','cheer','excited','grin'],'cheer':['happy','excited'],'laugh':['happy','cheer'],'sad':['deadpan','worry'],'smug':['grin','happy']}.get(k,[])
        alt=alt+XL.alternates(k)   # library: same-family fallback before the first face
        k0_=k; k=next((a for a in alt if a in ch['F']),list(ch['F'])[0])
        print('FACEFALLBACK',ch['kind'],k0_,'->',k)
    ch['faces'].append((f,k))
def faces(ch,seq):
    for f,k in seq: face(ch,f,k)
def arm(ch,sx,f,deg): krot(ch['A'][sx]['piv'],f,(0,math.radians(deg)*sx,0))
def bob(ch,frames,amt=7):
    hp=ch['hp']
    for f in frames:
        krot(hp,f,(0,0,0)); krot(hp,f+3,(math.radians(-amt),0,math.radians(amt*0.4))); krot(hp,f+6,(math.radians(amt*0.4),0,math.radians(-amt*0.15))); krot(hp,f+9,(0,0,0))
def walk(ch,f0,f1,p0,p1,step=4,swing=(-1,1)):
    """root moves p0->p1 linearly; body card cycles stride poses so the feet step (rule 162)"""
    r=ch['root']; kloc(r,f0,p0); kloc(r,f1,p1)
    for fc in r.animation_data.action.fcurves:
        if fc.data_path=='location':
            for kp in fc.keyframe_points:
                if kp.co[0] in (f0,f1): kp.interpolation='LINEAR'
    ch['walk'].append((f0,f1,step))
    for i,f in enumerate(range(f0,f1,step*2)):
        for sx in swing: krot(ch['A'][sx]['piv'],f,(0,math.radians(-(16 if (i%2)==(sx>0) else 2))*sx,0))   # round 4: a working arm (chalk) is left out of the stride swing
def finish(ch,blink_every=34):
    a,b=ch['rng']
    # faces: sorted, inside range, auto blinks so no face holds longer than ~1.3 s (rule 185), exactly one per frame (rule 168)
    seq=sorted(ch['faces'],key=lambda x:x[0]); seq=[(max(a,f),k) for f,k in seq if f<=b]
    if not seq: seq=[(a,list(ch['F'])[0])]
    seq[0]=(a,seq[0][1]); ded={}
    for f,k in seq: ded[f]=k
    seq=sorted(ded.items())
    out=[]
    for i,(f,k) in enumerate(seq):
        nx=seq[i+1][0] if i+1<len(seq) else b+1
        out.append((f,k)); t=f+blink_every
        bk='blink'+(k[k.index('@'):] if '@' in k else '')   # round 5 proposal: a turned face blinks at its own angle (keys with '@' exist only with cast.json "turns")
        if bk not in ch['F']: bk='blink'
        if 'blink' in ch['F'] and not k.startswith('blink'):
            while t+2<nx-6: out.append((t,bk)); out.append((t+2,k)); t+=blink_every+((t//7)%9)
    R={}
    for i,(f,k) in enumerate(out):
        nx=out[i+1][0] if i+1<len(out) else b+1
        R.setdefault(k,[]).append((f,nx-1))
    for k,o in ch['F'].items(): vis(o,R.get(k,[]))
    ch['face_seq']=out
    # bodies (stride poses while walking)
    st={}
    for f in range(a,b+1): st[f]='body'
    for f0,f1,step in ch['walk']:
        for f in range(f0,min(f1,b+1)):
            ph=((f-f0)//step)%4; st[f]=['bodyw1','body','bodyw2','body'][ph]
    BR={}
    cur=None
    for f in range(a,b+1):
        if st[f]!=cur: BR.setdefault(st[f],[]).append([f,f]); cur=st[f]
        else: BR[cur][-1][1]=f
    for k,o in ch['bodies'].items(): vis(o,BR.get(k,[]))
    vis(ch['neck'],[(a,b)]); vis(ch['shadow'],[(a,b)])
    for sx in (-1,1):
        s=sorted(ch['A'][sx]['sched'])
        cur={}
        for i,(f,k) in enumerate(s):
            nx=s[i+1][0] if i+1<len(s) else b+1
            for g in range(max(a,f),min(nx,b+1)): cur[g]=k
        # sth r29 (port of ams r13; verifier row 12/28 S07: the sprint ended on its pump smear '*_m', a comb of ghost arms for the rest of the shot):
        # a smear is an in-between, shown at most 2 frames; then the same pose's clean card (or the rest arm) takes over
        _run=None
        for g in range(a,b+1):
            k_=cur.get(g)
            if k_ and k_.endswith('_m'):
                _run=_run if (_run and _run[1]==k_) else (g,k_)
                if g-_run[0]>=2: cur[g]=k_[:-2] if k_[:-2] in ch['A'][sx]['cards'] else 'arm'
            else: _run=None
        # r7 (rule 269): a raised arm (|angle| > 70 deg) shows the straight card so the bent forearm never folds over the head
        piv=ch['A'][sx]['piv']; fc=None
        if piv.animation_data and piv.animation_data.action:
            fc=next((c for c in piv.animation_data.action.fcurves if c.data_path=='rotation_euler' and c.array_index==1),None)
        if fc and not ch.get('keep_arm_cards'):
            for g in range(a,b+1):
                if cur.get(g)=='arm' and abs(fc.evaluate(g))>math.radians(70): cur[g]='armS'
        AR={}; prev=None
        for g in range(a,b+1):
            k=cur.get(g,prev)
            if k!=prev or not AR.get(k) or AR[k][-1][1]!=g-1: AR.setdefault(k,[]).append([g,g])
            else: AR[k][-1][1]=g
            prev=k
        for k,o in ch['A'][sx]['cards'].items(): vis(o,[tuple(r) for r in AR.get(k,[])])
    for o in [ch['root']]+list(ch['root'].children_recursive):
        o['chr']=ch['inst']
    return ch
# ==== ROUND 5 PROPOSAL (Nov 23 2026; awaits owner approval; opt-in: nothing below runs unless a scene calls it) ====
# (1) Face turns in steps, Rick's way (research/rick-style-spec/face-turns-arms/ in project files):
#     - one level apart, or front <-> back view: a 1-frame snap (Rick #03 f1014-1015, #04 f349-350)
#     - left <-> right: pass through FRONT for 1-2 frames (#14 f1254-1258, #12 f1455-1462, #03 f1422 back-of-head in-between)
#     - two or more levels on the same side (e.g. strong 3/4 -> front): every level in between, 1 frame each, the last step held 2 frames
#       (#22 f379-385: 6 frames, 4 drawings; #10 f257-265; #24 f413-417; #22 f1458-1464)
#     Variants come from cast.json "turns" (expressions.turn_name: smug@L3 .. smug@F .. smug@R3); missing variants fall back to the base.
def turn_plan(frm,to,holds=None):
    """[(frame offset, level)] for a turn from level frm to level to (-3 left .. 0 front .. 3 right)"""
    if frm==to: return []
    if abs(to-frm)==1: return [(0,to)]
    if frm*to<0: return [(0,0),(2 if abs(frm)+abs(to)>=4 else 1,to)]
    step=1 if to>frm else -1; lv=list(range(frm+step,to+step,step)); out=[]; o=0
    for i,l in enumerate(lv):
        out.append((o,l)); o+=(holds[i] if holds and i<len(holds) else (2 if i==len(lv)-2 else 1))
    return out
def turn(ch,f,face_base,frm,to,holds=None,tilt=0):
    """schedule a stepped head turn starting at frame f; returns the frame the last level lands on. tilt: optional head lean in degrees
    during the turn (Rick #22 f379-385 leans ~6 deg into the turn and comes back)"""
    plan=turn_plan(frm,to,holds); last=f
    for o,l in plan:
        k=XL.turn_name(face_base,l)
        face(ch,f+o,k if k in ch['F'] else face_base); last=f+o
    if tilt and plan:
        hp=ch['hp']; krot(hp,f-1,(0,0,0)); krot(hp,f+max(1,(last-f)//2),(0,math.radians(tilt),0)); krot(hp,last+2,(0,0,0))
    return last
def look(ch,f,face_base,lv):
    """put the face straight at a level (no steps), e.g. the start of a shot"""
    k=XL.turn_name(face_base,lv); face(ch,f,k if k in ch['F'] else face_base)
# (2) Arm gestures: whole-arm POSE cards (cast.POSES, generated when cast.json has "poses"), swapped like Rick's drawings:
#     snap 1-2 f (59 of 144 labelled Rick arm actions, median 2 f), optional 1-frame in-between (_m), optional 1-2 frame settle on an
#     overshoot drawing (_o; 21 of 144), optional 2-frame anticipation dip (12 of 144: throws, strikes, points). One arm gestures, the
#     other usually stays put. Return to rest with gesture(ch,sx,f,'hang') or back to the old card with gesture(ch,sx,f,None).
ARM_PX=0.744/1200   # metres per arm-texture pixel (ARM_W covers 1200 px)
POSE_W,POSE_H=1600,1800   # = cast.POSE_W/POSE_H (r5b: wider canvas so no pose drawing is sliced by the card edge)
def _pose_card(ch,sx,key):
    A=ch['A'][sx]
    if key in A['cards']: return A['cards'][key]
    c=CI[ch['kind']]; _q=ARM_Q; tk=f"{ch['kind']}_{key}"+('_L' if sx<0 else '')   # bcn: pose arms match the plain arm cards (rule 336 keeps arms at their 329 size)
    a=plane(f"{ch['inst']}_arm{sx}_{key}",(0,0,0),POSE_W*ARM_PX*_q,POSE_H*ARM_PX*_q,card_mat(tk,tk),coll=chr_coll(ch['shot'])); a.parent=A['piv']
    a.location=(0,POSE_DY,(ARM_H/2-ARM_OFF-40*ARM_PX)*_q)   # drawn shoulder sits where the hanging card's shoulder sits
    _b=key.replace('arm_pose_','',1); _b=_b[:-2] if _b.endswith(('_m','_o')) else _b
    if _b.startswith('wa') and len(_b)>4 and _b[4]=='f':   # r10: leading-side walk arm sits BEHIND the torso (body 0, legs +1.5 mm, behind fx +4 mm)
        a.location.y=BACK_Y-ARM_Y[sx]
    if _b in FRONT_POSES:   # r8b: hand in front of the face (owner Nov 23)
        a.location.y=FRONT_Y[sx]-ARM_Y[sx]
    a.visible_shadow=False; A['cards'][key]=a; vis(a,[]); return a
def _piv_hold(ch,sx,f,deg):
    piv=ch['A'][sx]['piv']; fc=None
    if piv.animation_data and piv.animation_data.action:
        fc=next((c for c in piv.animation_data.action.fcurves if c.data_path=='rotation_euler' and c.array_index==1),None)
    if fc: krot(piv,f-1,(0,fc.evaluate(f-1),0))
    krot(piv,f,(0,math.radians(deg)*sx,0))
    for c in piv.animation_data.action.fcurves:
        for kp in c.keyframe_points:
            if kp.co[0] in (f-1,f): kp.interpolation='CONSTANT'
def gesture(ch,sx,f,pose,inb=True,settle=0,anticip=0):
    """swap arm sx (-1 left, 1 right) to a pose at frame f. inb: 1-frame in-between first; settle: frames on the overshoot drawing after
    landing (0-2); anticip: frames on the 'dip' drawing before it (0 or 2). pose 'hang' or None = back to the character's normal arm card."""
    A=ch['A'][sx]; seq=[]
    if pose in (None,'hang'):
        if inb and A.get('pose'): seq.append((f,f"arm_pose_{A['pose']}_m"))
        seq.append((f+(1 if inb and A.get('pose') else 0),'arm')); A['pose']=None
    else:
        g=f
        if anticip: seq.append((g,'arm_pose_dip')); g+=anticip
        if inb: seq.append((g,f'arm_pose_{pose}_m')); g+=1
        if settle: seq.append((g,f'arm_pose_{pose}_o')); g+=settle
        seq.append((g,f'arm_pose_{pose}')); A['pose']=pose
    for g,k in seq:
        if k!='arm': _pose_card(ch,sx,k)
        A['sched']=[s_ for s_ in A['sched'] if s_[0]!=g]+[(g,k)]
        _piv_hold(ch,sx,g,-8 if k=='arm' else 0)   # pose drawings carry their own angle; the rest card keeps its -8 deg hang
    return seq[-1][0]
# ==== ROUND 6 (Nov 23 2026): COORDINATED MOTION (owner: "face turns, arm gestures, leg motion and body posture are ONE movement") ====
# Opt-in and additive: nothing below runs unless a scene calls combo(). Combos live in motion_combos.json (catalogue + Rick evidence +
# agreement rates; research/rick-style-spec/motion-library/ in project files). motion.frames() is the single plan for both this
# function and the 2D preview sheet (m6sheet.py). Rules 356+ (RULES_CONSOLIDATED.md).
import motion as MO
HIP_ROW=455 if _os.environ.get('RULE674','0')=='1' else 520   # rule 674 (owner 21:24Z): hem 480, hip row 455 (cast regen_prop HEMYT/HIPT)
#HIP_ROW=520   # = cast.HIP_ROW: lean pivot row in the 1100-row body texture
def _lean_rig(ch):
    """Round 6 hierarchy, made on first combo() only: root -> whole (feet: squash, hop) -> [legs card, lean (hip: torso lean) ->
    [torso card, head pivot, arm pivots]]. The torso and legs cards are cut from the same body drawing (cast.split_body), so at
    lean 0 the character looks exactly as before; the original body card is hidden for this character (finish())."""
    if 'split' in ch: return ch['lean']   # r6b: 'in', not truthiness (a bpy object tested falsy here and the rig was rebuilt on every combo call)
    c=CI[ch['kind']]; sy=BSY[c['body']]; C_=chr_coll(ch['shot'])
    zc=-0.04+0.55*sy*HR+FOOT_LIFT; zh=-0.04+1.1*sy*(H1-HIP_ROW)/1100+FOOT_LIFT   # ldn rule 412: H1-row cards   # r5b FOOT_LIFT (rule 354b): same lift as char()
    wh=empty(ch['inst']+'_whole',(0,0,0),ch['root'],coll=C_)
    ln=empty(ch['inst']+'_lean',(0,0,zh),wh,coll=C_)
    tp=plane(f"{ch['inst']}_btop",(0,0,0),0.8,1.1*sy*HR,card_mat(f"{ch['kind']}_btop",f"{ch['kind']}_btop",emit=TORSO_EMIT,base=TORSO_BASE,tint=False),coll=C_); tp.parent=ln; tp.location=(0,0,zc-zh)
    for o in [ch['hp']]+[ch['A'][sx]['piv'] for sx in (-1,1)]:
        x,y,z=o.location; o.parent=ln; o.location=(x,y,z-zh)
    ch['top']=ch['top']-zh   # head pivot z is now measured from the hip
    ch['split']=dict(whole=wh,top=tp,legs={},zc=zc); ch['lean']=ln; return ln
def _const(o):
    if o.animation_data and o.animation_data.action:
        for fc in o.animation_data.action.fcurves:
            if fc.data_path!='hide_render':
                for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
LEGTEX={'body':'blegs','bodyw1':'blegsw1','bodyw2':'blegsw2'}
LEGTEX.update({f'run{d}{p}':f'blegsrun{d}{p}' for d in 'RL' for p in (1,2,3,4)})   # r7: run cycle legs (cast.run_legs)
LEGTEX.update({f'walk{d}{p}':f'blegswalk{d}{p}' for d in 'RL' for p in (1,2,3,4)})
WALK_N={'st':10,'nm':8,'br':6}   # = cast.WALK_STYLES n
LEGTEX.update({f'wk{v}{st}{i}':f'blegswk{v}{st}{i}' for v in 'RLF' for st,n in WALK_N.items() for i in range(n)})   # r9 walk v2   # r8c: walk cycle legs (cast.walk_legs), never airborne
LEGTEX.update({'turnR':'blegsturnR','turnL':'blegsturnL','back':'blegsback'})   # r8: turned feet (cast.turned_legs)
TOPTEX={'qR':'btopqR','qL':'btopqL','qbR':'btopqbR','qbL':'btopqbL','back':'btopback'}   # r8: turned torso cards (cast.turn_top)
def _body_card(ch,key):
    """legs card for 'body' (standing) or a stride drawing used as a step / weight shift / run (made on first use)"""
    L=ch['split']['legs']
    if key in L: return L[key]
    c=CI[ch['kind']]; sy=BSY[c['body']]; t=f"{ch['kind']}_{LEGTEX[key]}"
    b=plane(f"{ch['inst']}_body_{LEGTEX[key]}",(0,0,0),0.8,1.1*sy*HR,card_mat(t,t,emit=TORSO_EMIT,base=TORSO_BASE,tint=False),coll=chr_coll(ch['shot']))   # '_body' in the name: rigcheck FOOT tests it
    b.parent=ch['split']['whole']; b.location=(0,0.0015,ch['split']['zc']); L[key]=b; return b   # 1.5 mm behind the torso card (rule 354b: no coplanar cards)
_setface=face
def combo(ch,f,name,side=1,face=None,frm=0,face2=None):
    """Rick combined move `name` (motion_combos.json) starting at frame f, toward screen side `side` (+1 right, -1 left).
    face: base face (default: the character's current face); frm: head level at the start (-3..3).
    Bakes every channel on the same plan: face/turn (353a grammar), arm pose cards (354a), body lean/squash/hop on the lean pivot,
    head drop/tilt on the head pivot, stride cards for steps. Returns the last frame the combo changes anything."""
    st_=MO.COMBOS[name].get('status')
    if st_ not in ('MEASURED','APPROVED') and name not in (CI[ch['kind']].get('combos_approved') or []):   # r7: APPROVED = owner OK'd (Nov 23)
        raise ValueError(f"combo {name} is {st_}: owner approval needed (cast.json 'combos_approved')")   # inferred moves stay OFF (rule 360)
    base=face or (sorted(ch['faces'])[-1][1].split('@')[0] if ch['faces'] else list(ch['F'])[0].split('@')[0])
    seq=MO.frames(name,side,base,frm,face2,pre=0,post=0)
    ln=_lean_rig(ch); wh=ch['split']['whole']; hp=ch['hp']; top=ch['top']; prev=None; last=f
    _body_card(ch,'body')
    for s in seq:
        g=f+s['f']
        if prev is None or s['lv']!=prev['lv'] or s['face']!=prev['face']:
            k=XL.turn_name(s['face'],s['lv']) if s['lv'] is not None else s['face']
            _setface(ch,g,k if k in ch['F'] else s['face']); last=g
        for sx in (-1,1):
            a=s['arms'][sx]; pa=prev['arms'][sx] if prev else 'hang'
            if a!=pa:
                if a=='hang': ch['A'][sx]['sched']=[x for x in ch['A'][sx]['sched'] if x[0]!=g]+[(g,'arm')]; _piv_hold(ch,sx,g,-8); ch['A'][sx]['pose']=None
                else:
                    _pose_card(ch,sx,'arm_pose_'+a); ch['A'][sx]['sched']=[x for x in ch['A'][sx]['sched'] if x[0]!=g]+[(g,'arm_pose_'+a)]; _piv_hold(ch,sx,g,0)
                    ch['A'][sx]['pose']=a.split('_m')[0].split('_o')[0]
                last=g
        sw,psw=s.get('swing',0.0),(prev.get('swing',0.0) if prev else 0.0)   # r9 walk arm swing: rest arm rotates about the shoulder (one out, one in)
        if sw!=psw:
            for sx in (-1,1):
                if s['arms'][sx]=='hang': _piv_hold(ch,sx,g,-8+sw)   # same delta in each arm's own frame = opposite screen directions: one arm forward, one back
            last=g
        if prev is None or (s['lean'],s['squash'],s['hop'])!=(prev['lean'],prev['squash'],prev['hop']):
            if prev is None: krot(ln,g-1,(0,0,0)); kscale(wh,g-1,(1,1,1)); kloc(wh,g-1,(0,0,0))
            krot(ln,g,(0,math.radians(s['lean']),0)); kscale(wh,g,(1+s['squash']*0.6,1,1-s['squash'])); kloc(wh,g,(0,0,s['hop'])); last=g
        if prev is None or (s['hdy'],s['htilt'])!=(prev['hdy'],prev['htilt']):
            if prev is None: kloc(hp,g-1,(0,0,top)); krot(hp,g-1,(0,0,0))
            kloc(hp,g,(0,0,top-s['hdy'])); krot(hp,g,(0,math.radians(s['htilt']),0)); last=g
        if s['hop']>0.001 or (s['legs'].startswith('run') and s['legs'][-1] in '24'): AIR.add((ch['root'].name,g))   # r7: planned airborne frame
        if prev is None or s.get('top','front')!=prev.get('top','front'):   # r8: turned torso card
            if s.get('top','front')!='front': _top_card(ch,s['top'])
            ch.setdefault('topsched',[]).append((g,s.get('top','front'))); last=g
            if _os_.environ.get('ARM16','0')=='1': _q_ranges(ch)   # rule 674: arm16 reads ch['q_ranges'] per frame (3/4 roots + far-arm hide)
        for e in s.get('fx',[]):   # r7: effect cards, shown on the frames the plan lists them
            ch.setdefault('fxf',{}).setdefault(_fx_card(ch,*e),[]).append(g)
        if prev is None or s['legs']!=prev['legs']:
            if s['legs']!='body': _body_card(ch,s['legs'])
            ch.setdefault('legsched',[]).append((g,s['legs'])); last=g
        prev=s
    _const(ln); _const(wh); _const(hp)
    return last
def _q_ranges(ch):
    """rule 674 / arm16 8916bcb: [(f0,f1,facing,near)] inclusive frames showing a qL/qR torso card; facing qR +1 / qL -1, near = -facing"""
    ts=sorted(ch.get('topsched',[])); b=ch['rng'][1]; out=[]
    for i,(g,k) in enumerate(ts):
        nx=ts[i+1][0]-1 if i+1<len(ts) else b
        if k in ('qR','qL') and nx>=g: fa=1 if k=='qR' else -1; out.append((g,nx,fa,-fa))
    ch['q_ranges']=out
def _top_card(ch,key):
    """r8: a turned torso card (3/4, 3/4 back, back), same size and place as the split torso card"""
    T_=ch['split'].setdefault('tops',{})
    if key in T_: return T_[key]
    c=CI[ch['kind']]; sy=BSY[c['body']]; t=f"{ch['kind']}_{TOPTEX[key]}"
    o=plane(f"{ch['inst']}_btop_{key}",(0,0,0),0.8,1.1*sy*HR,card_mat(t,t),coll=chr_coll(ch['shot'])); o.parent=ch['lean']
    o.location=ch['split']['top'].location.copy(); vis(o,[]); T_[key]=o; return o
FX_Y={'head':-0.016,'torso':-0.0108,'feet':-0.002,'behind':0.004}   # r7 depths (rule 354b: >= 1 mm from every other card layer)
def _fx_card(ch,kind,anchor,dx,dz,size,side):
    """effect card (cast.fx textures) on the head pivot, the hip/lean pivot or the feet ('whole'); one card per kind/anchor/facing"""
    key=(kind,anchor,round(dx,3),round(dz,3),round(size,3),side); C_=ch.setdefault('fxc',{})
    if key in C_: return C_[key]
    t='fx_'+kind+('_L' if side<0 else '')
    o=plane(f"{ch['inst']}_fx_{kind}_{len(C_)}",(0,0,0),size,size,card_mat(t,t,emit=0.6),coll=chr_coll(ch['shot']))
    par={'head':ch['hp'],'torso':ch['lean'],'behind':ch['lean'],'feet':ch['split']['whole']}[anchor]
    o.parent=par; o.location=(dx,FX_Y[anchor]-0.0012*len(C_),dz); o.visible_shadow=False; vis(o,[]); C_[key]=o; return o   # bcn r3: each fx card its own depth (rigcheck COPLANAR_CARD S19 startle+sweat)
def _revis(o,ranges):
    if o.animation_data and o.animation_data.action:
        for fc in list(o.animation_data.action.fcurves):
            if fc.data_path=='hide_render': o.animation_data.action.fcurves.remove(fc)
    vis(o,ranges)
_finish_r5=finish
def finish(ch,blink_every=34):
    """round 6: as before; a character that used combo() shows the split torso card for its whole range, its original body cards
    never, and the legs card that matches each frame (standing, or the stride drawings for walks and combo steps)"""
    ch=_finish_r5(ch,blink_every)
    if not ch.get('split'): return ch
    a,b=ch['rng']; st={}
    for fr in range(a,b+1): st[fr]='body'
    ls=sorted(ch.get('legsched',[]))
    for i,(g,k) in enumerate(ls):
        nx=ls[i+1][0] if i+1<len(ls) else b+1
        for fr in range(max(a,g),min(nx,b+1)): st[fr]=k
    for f0,f1,step in ch['walk']:
        for fr in range(f0,min(f1,b+1)):
            ph=((fr-f0)//step)%4; st[fr]=['bodyw1','body','bodyw2','body'][ph]
    for k in set(st.values()): _body_card(ch,k)
    BR={}; cur=None
    for fr in range(a,b+1):
        if st[fr]!=cur: BR.setdefault(st[fr],[]).append([fr,fr]); cur=st[fr]
        else: BR[cur][-1][1]=fr
    for o in ch['bodies'].values(): _revis(o,[])
    for k,o in ch['split']['legs'].items(): vis(o,BR.get(k,[]))
    vis(ch['split']['top'],[(a,b)])
    for o in [ch['split']['whole'],ch['lean']]+list(ch['split']['legs'].values())+[ch['split']['top']]: o['chr']=ch['inst']
    return ch
_finish_r6=finish
def finish(ch,blink_every=34):
    """round 7: as before, plus effect cards shown on their planned frames"""
    ch=_finish_r6(ch,blink_every)
    if ch.get('topsched'):   # r8: torso card per frame (front split card, or a turned one)
        a_,b_=ch['rng']; st={fr:'front' for fr in range(a_,b_+1)}; ts=sorted(ch['topsched'])
        for i,(g,k) in enumerate(ts):
            nx=ts[i+1][0] if i+1<len(ts) else b_+1
            for fr in range(max(a_,g),min(nx,b_+1)): st[fr]=k
        R={}; cur=None
        for fr in range(a_,b_+1):
            if st[fr]!=cur: R.setdefault(st[fr],[]).append([fr,fr]); cur=st[fr]
            else: R[cur][-1][1]=fr
        _revis(ch['split']['top'],[tuple(r) for r in R.get('front',[])])
        for k,o in ch['split'].get('tops',{}).items(): vis(o,[tuple(r) for r in R.get(k,[])]); o['chr']=ch['inst']
    for o,frs in (ch.get('fxf') or {}).items():
        frs=sorted(set(frs)); R=[]
        for f in frs:
            if R and f==R[-1][1]+1: R[-1][1]=f
            else: R.append([f,f])
        vis(o,[tuple(r) for r in R]); o['chr']=ch['inst']
    return ch
def lipsync(ch,words,f0,f1,shapes=('talkA','talkB','talkC','talkD'),rest='talkD'):
    """mouth shapes on the quoted words only (rule 185: lips move only on quoted lines)"""
    seq=[]
    for w,s,e in words:
        fs,fe=int(round((s+0.1)*30)),int(round((e+0.1)*30))
        if fs<f0 or fs>f1: continue
        k=0
        for f in range(fs,max(fs+3,fe),3): seq.append((f,shapes[k%3])); k+=1
        seq.append((max(fs+3,fe),rest))
    for f,k in seq: face(ch,f,k)
# ---------------- ink: camera-only inverted hulls ----------------
def ink(skip_prefix=()):
    hm=bpy.data.materials.new('hull'); N,L=nodes(hm)
    for n in list(N): N.remove(n)
    geo=N.new('ShaderNodeNewGeometry'); tr=N.new('ShaderNodeBsdfTransparent'); em=N.new('ShaderNodeEmission'); em.inputs['Color'].default_value=(0.02,0.016,0.014,1)
    oi=N.new('ShaderNodeObjectInfo'); L.new(oi.outputs['Color'],em.inputs['Color'])   # round 5 (A1): line in the surface's own dark colour, not black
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
        if o.type!='MESH' or C_NOI in o.users_collection or o.get('chr') or o.get('noink') or len(o.data.vertices)<=4 or o.name.startswith(skip_prefix): continue
        if max(o.dimensions)>25 or o.name.startswith(('road','walk','car','curb','sky')): continue   # round 5 (A1): no lines on large clean surfaces
        t_=0.5*min(0.05,0.009+0.0062*math.sqrt(max(o.dimensions)))*o.get('inkmul',1.0)   # round 5: about half as thick (Rick 2-3 px vs our 4-8 px)
        h=o.copy(); h.name=o.name+'_ink'; cc_=[c for c in o.users_collection if c.name.startswith('CHR_')]; (cc_[0] if cc_ else C_H).objects.link(h);  # round 4: a shot-only prop's ink hull stays in that shot's CHR_ collection (S07 mailbox hull showed as a black blob in S08)
        bc_=(0.30,0.22,0.18)
        m_=o.active_material
        if m_ and m_.use_nodes and 'Principled BSDF' in m_.node_tree.nodes:
            pb_=m_.node_tree.nodes['Principled BSDF'].inputs['Base Color']
            rgb_=[n_ for n_ in m_.node_tree.nodes if n_.type=='RGB']
            if not pb_.is_linked: bc_=tuple(pb_.default_value)[:3]
            elif rgb_: bc_=tuple(rgb_[0].outputs[0].default_value)[:3]
        h.color=(bc_[0]*0.22+0.004,bc_[1]*0.22+0.004,bc_[2]*0.22+0.004,1)
        h.parent=o; h.matrix_parent_inverse.identity(); h.location=(0,0,0); h.rotation_euler=(0,0,0); h.scale=(1,1,1)
        if h.animation_data: h.animation_data_clear()
        if o.animation_data and o.animation_data.action and any(fc.data_path=='hide_render' for fc in o.animation_data.action.fcurves):
            for fc in [fc for fc in o.animation_data.action.fcurves if fc.data_path=='hide_render']:
                for kp in fc.keyframe_points: h.hide_render=bool(kp.co[1]); h.keyframe_insert('hide_render',frame=int(kp.co[0]))
            for fc in h.animation_data.action.fcurves:
                for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
        else: h.hide_render=False
        gm_=h.modifiers.new('hull','NODES'); gm_.node_group=ng; gm_[ng.interface.items_tree['T'].identifier]=t_/(max(o.matrix_world.to_scale()) or 1)
        h.visible_shadow=False; h.visible_diffuse=False; h.visible_glossy=False; h.visible_transmission=False; h.visible_volume_scatter=False
        if o.get('fly'): h['fly']=1
        nh+=1
    return nh
def render_setup(pct=100,samples=8):
    r=sc.render; r.engine='CYCLES'; r.resolution_x=1440; r.resolution_y=2560; r.resolution_percentage=pct
    cy=sc.cycles; cy.device='CPU'; cy.samples=samples; cy.use_adaptive_sampling=True; cy.adaptive_threshold=0.03; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'
    cy.max_bounces=4; cy.diffuse_bounces=2; cy.glossy_bounces=1; cy.transmission_bounces=1; cy.transparent_max_bounces=16; cy.caustics_reflective=False; cy.caustics_refractive=False
    r.use_persistent_data=True; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Punchy'
    sc.use_nodes=True; nt=sc.node_tree; N=nt.nodes; L=nt.links
    for n in list(N): N.remove(n)
    rl=N.new('CompositorNodeRLayers'); comp=N.new('CompositorNodeComposite'); gl=N.new('CompositorNodeGlare'); gl.glare_type='FOG_GLOW'; gl.threshold=0.9; gl.size=8; gl.mix=-0.75; gl.quality='LOW'
    # aerial haze (rule L8): mist pass mixes far geometry toward a warm-blue haze; starts at 14 m so interiors (rooms <= 9 m) are untouched
    vl=sc.view_layers[0]; vl.use_pass_mist=True
    if sc.world: sc.world.mist_settings.start=14; sc.world.mist_settings.depth=110; sc.world.mist_settings.falloff='LINEAR'
    mx=N.new('CompositorNodeMixRGB'); mx.blend_type='MIX'; mx.inputs[2].default_value=(0.62,0.68,0.78,1)
    mm=N.new('CompositorNodeMath'); mm.operation='MULTIPLY'; mm.inputs[1].default_value=0.42
    L.new(rl.outputs['Mist'],mm.inputs[0]); L.new(mm.outputs[0],mx.inputs[0]); L.new(rl.outputs['Image'],mx.inputs[1])
    L.new(mx.outputs['Image'],gl.inputs['Image']); L.new(gl.outputs['Image'],comp.inputs['Image'])
    r.image_settings.file_format='PNG'; r.image_settings.compression=30
# ---------------- rig check (rule 354b, owner Nov 23 test clip) ----------------
def _root(o):
    while o.parent: o=o.parent
    return o
_LOWROW={}
def _low_row(img):
    """lowest texture row (from the bottom, 0..1) holding opaque ink"""
    if img.name in _LOWROW: return _LOWROW[img.name]
    import numpy as np
    w,h=img.size; a=np.array(img.pixels[:]).reshape(h,w,4)[...,3]   # Blender rows start at the bottom
    rows=np.where(a.max(1)>0.5)[0]; v=(rows.min()/h) if len(rows) else 0.0
    _LOWROW[img.name]=v; return v
def _set_blocks(p):
    """r11c (DC thread feedback, dc16: 100 false FAILs on blobs hidden behind tables / crates): True when a set mesh (anything that is
    not a character card, ink hull or ground blob) sits between the camera and floor point p. Character hits are stepped through, so
    only furniture / walls count; the character cards themselves are dealt with by shadow_only_pass()."""
    dg=bpy.context.evaluated_depsgraph_get(); o=sc.camera.matrix_world.translation.copy(); d=(p-o); L_=d.length; d.normalize(); t=0.0
    for _ in range(40):
        hit,loc,_n,_i,ob,_m=sc.ray_cast(dg,o+d*t,d,distance=L_-t-0.02)
        if not hit: return False
        if ob.name.endswith('_shadow') or any(c.name.startswith('CHR_') for c in ob.users_collection): t=(loc-o).length+1e-4; continue
        return True
    return False
def shadow_pairs(frames,out_json,head_w=0.40):
    """r11 / rule 367 probe, part 1 (in Blender). r11b: only pairs whose ground blobs really overlap on the floor (the first version
    also took pairs up to 0.9 m apart, whose midpoint is plain floor). For each overlap it writes the screen pixels of
    M = centre of the overlap rectangle, A = M mirrored through blob A's centre (same distance from A's centre, outside B, so it shows
    A's darkness alone at that falloff), B likewise for blob B. shadowcheck.py then requires the overlap to be at least as dark as
    the darker single blob there (minus limit). Returns the number of overlapping pairs."""
    import json, itertools
    from mathutils import Vector
    from bpy_extras.object_utils import world_to_camera_view
    R=sc.render; W=int(R.resolution_x*R.resolution_percentage/100); H=int(R.resolution_y*R.resolution_percentage/100); out=[]
    for f in frames:
        sc.frame_set(f)
        shs=[]
        for o in bpy.data.objects:
            if o.type=='MESH' and o.name.endswith('_shadow') and not o.hide_render:
                vs=[o.matrix_world@v.co for v in o.data.vertices]
                shs.append((o,min(v.x for v in vs),max(v.x for v in vs),min(v.y for v in vs),max(v.y for v in vs),sum(v.z for v in vs)/len(vs),o.matrix_world.translation.copy()))
        for (a,ax0,ax1,ay0,ay1,az,ca),(b,bx0,bx1,by0,by1,bz,cb) in itertools.combinations(shs,2):
            ox0,ox1,oy0,oy1=max(ax0,bx0),min(ax1,bx1),max(ay0,by0),min(ay1,by1)
            if ox1<=ox0 or oy1<=oy0: continue
            z=max(az,bz); M=Vector(((ox0+ox1)/2,(oy0+oy1)/2,z))
            pts=[]; hid=[]
            for p in (Vector((2*ca.x-M.x,2*ca.y-M.y,z)),M,Vector((2*cb.x-M.x,2*cb.y-M.y,z))):
                v=world_to_camera_view(sc,sc.camera,p); pts.append((round(v.x*W,1),round((1-v.y)*H,1)))
                # r11c: a mirror reference that falls inside a third character's blob reads two blobs, not one: drop it like a hidden one
                crowd=p is not M and any(s_[0] not in (a,b) and s_[1]<p.x<s_[2] and s_[3]<p.y<s_[4] for s_ in shs)
                hid.append(crowd or _set_blocks(p))
            out.append(dict(f=f,a=a.name,b=b.name,dist=round((ca-cb).length,3),overlap_m=(round(ox1-ox0,3),round(oy1-oy0,3)),A=pts[0],M=pts[1],B=pts[2],hidden=hid))
    json.dump(out,open(out_json,'w'),indent=0); print('SHADOW_PAIRS',len(out)); return len(out)
def shadow_only_pass():
    """r11b / rule 367 probe: hide every character card and ink hull from the camera and from the sun (ray visibility, so the card
    swaps keep working) and leave only the ground blobs on the floor. Rendered for the close-pair frames, this lets shadowcheck.py
    read the blobs without legs or ink crossing its sample windows. Probe renders only, never a delivery render."""
    n=0
    for o in bpy.data.objects:
        if o.type=='MESH' and not o.name.endswith('_shadow') and any(c.name.startswith('CHR_') for c in o.users_collection):
            o.visible_camera=False; o.visible_shadow=False; n+=1
    print('SHADOW_ONLY_PASS hidden',n); return n
AIR=set()   # r7: (character root name, frame) where combo() plans the feet off the ground (jumps, run air drawings); FOOT skips them
def rigcheck(frames,floor_z=None):
    """Prints RIGCHECK lines and returns the number of faults:
    COPLANAR_CARD  two visible cards of one character in the same plane (< 1 mm apart) that overlap on screen -> see-through ink
    FOOT           drawn foot bottom below the floor (clipping) or more than 6 mm above it (floating)
    SHADOW_CARD    a character's flat ground-blob card casts a sun shadow (dark box on the floor)
    SHADOW_OVERLAP two characters' ground blobs overlap on the floor at the same height (< 1 mm): the shadows flicker or vanish (r11)"""
    import itertools
    bad=0
    for o in bpy.data.objects:
        if o.name.endswith('_shadow') and o.type=='MESH' and o.visible_shadow:
            print('RIGCHECK SHADOW_CARD',o.name); bad+=1
    seen=set()
    for f in frames:
        sc.frame_set(f)
        shs=[]   # r11: SHADOW_OVERLAP
        for o in bpy.data.objects:
            if o.type=='MESH' and o.name.endswith('_shadow') and not o.hide_render:
                vs=[o.matrix_world@v.co for v in o.data.vertices]; shs.append((o,min(v.x for v in vs),max(v.x for v in vs),min(v.y for v in vs),max(v.y for v in vs),sum(v.z for v in vs)/len(vs)))
        for (a,ax0,ax1,ay0,ay1,az),(b,bx0,bx1,by0,by1,bz) in itertools.combinations(shs,2):
            if abs(az-bz)<0.001 and min(ax1,bx1)>max(ax0,bx0) and min(ay1,by1)>max(ay0,by0):
                k=('SHOV',a.name,b.name)
                if k not in seen: seen.add(k); print('RIGCHECK SHADOW_OVERLAP',f,a.name,b.name,f'{abs(az-bz)*1000:.2f}mm'); bad+=1
        by={}
        for o in bpy.data.objects:
            if o.type!='MESH' or o.hide_render or not any(c.name.startswith('CHR_') for c in o.users_collection): continue
            if o.name.endswith('_shadow'): continue
            by.setdefault(_root(o).name,[]).append(o)
        for r,obs in by.items():
            P=[]
            for o in obs:
                vs=[o.matrix_world@v.co for v in o.data.vertices]
                if len(vs)!=4: continue
                n=(vs[1]-vs[0]).cross(vs[3]-vs[0]).normalized(); P.append((o,vs,n))
            for (a,va,na),(b,vb,nb) in itertools.combinations(P,2):
                if abs(na.dot(nb))<0.999: continue
                d=abs((vb[0]-va[0]).dot(na))
                if d>=0.001: continue
                u=(va[1]-va[0]).normalized(); w=na.cross(u)
                ra=[((p-va[0]).dot(u),(p-va[0]).dot(w)) for p in va]; rb=[((p-va[0]).dot(u),(p-va[0]).dot(w)) for p in vb]
                ov=all(min(max(x[k] for x in ra),max(x[k] for x in rb))>max(min(x[k] for x in ra),min(x[k] for x in rb)) for k in (0,1))
                key=(a.name,b.name)
                if ov and key not in seen: seen.add(key); print('RIGCHECK COPLANAR_CARD',f,a.name,b.name,f'{d*1000:.2f}mm'); bad+=1
            for o,vs,n in P:
                if '_body' not in o.name or not o.active_material: continue
                im=next((nd.image for nd in o.active_material.node_tree.nodes if nd.type=='TEX_IMAGE' and nd.image),None)
                if not im: continue
                zb=min(v.z for v in vs); zt=max(v.z for v in vs); fz=zb+_low_row(im)*(zt-zb)-(_root(o).matrix_world.translation.z if floor_z is None else floor_z)   # floor = the character's root (feet planted on its own ground)
                if (_root(o).name,f) in AIR: continue   # r7: a planned jump or run air drawing, not a floating foot
                k=('FOOT',o.name)
                if (fz<0 or fz>0.006) and k not in seen: seen.add(k); print('RIGCHECK FOOT',f,o.name,f'{fz*1000:+.1f}mm'); bad+=1
    print('RIGCHECK_FAULTS',bad); return bad
# ==== ARM2 (Dec 5 2026, owner: "I want everything copied ... his arm movement"): Rick's bending noodle arms ====
# Evidence: Antigravity T009 (tegld4 render-test/rvk3/RICK_EXPRESSIONS_ARMS_HEAD_MEASURE.md): shoulder 0..+112 deg, elbow (inner) 40..172 deg,
# rest = soft bend 163 deg (T008, n=6); poses hold 0.6-1.4 s, transitions 0.2-0.6 s, 2-7 deg shoulder overshoot then settle.
# T008: arm stroke 3.5 % of head width, mitten 10.4 %. Arm length ~1.2 head widths (T009 d at El 170, Sh 82 = 1.18 HW).
# Build: shoulder pivot (the existing ap, keyed by arm()) -> elbow pivot (keyed by elbow()) -> hand. A 5-point NURBS curve hooked to
# the two pivots draws one smooth unlit plum noodle through them; the hand card (mitten + any prop, cast '<kind>_hand[_prop]') rides
# on the elbow pivot. Opt-in per scene: ARM2=True before char() calls. Pose-drawing cards (combos) still work: while one shows,
# the noodle and hand hide.
ARM2=False
HEADW=0.43; ARM2_LU,ARM2_LF=0.25*HEADW/0.43*1.0,0.26*HEADW/0.43*1.0   # upper arm / forearm to the mitten centre, metres (sum 1.2 HW)
ARM2_R=0.058*HEADW/2  # rule607 G59 Rick #13 arm 0.054-0.060 HW (was 0.037)   # tube radius (3.7 % HW stroke; round 7 spot checks on Rick #18/#19/#13: 3.4-3.9 %)
ARM2_REST=163
def _ink_mat():
    if 'arm2ink' in MC: return MC['arm2ink']
    m=bpy.data.materials.new('arm2ink'); N,L=nodes(m)
    for n in list(N): N.remove(n)
    em=N.new('ShaderNodeEmission'); em.inputs['Color'].default_value=(*lin(INK_RGB),1.0); em.inputs['Strength'].default_value=INK_EMIT
    out=N.new('ShaderNodeOutputMaterial'); L.new(em.outputs[0],out.inputs['Surface']); MC['arm2ink']=m; return m
def _mw(o):
    """world matrix from the parent chain and local transforms, without a depsgraph update (rvk3 v3 speed)"""
    m=o.matrix_basis.copy()
    if o.parent: m=_mw(o.parent)@o.matrix_parent_inverse@m
    return m
def _arm2_build(ch):
    root=ch['root']; inst=ch['inst']; kind=ch['kind']; C=chr_coll(ch['shot'])
    _kq=BSY[CI[kind]['body']]/1.075; ARM2_LU=globals()['ARM2_LU']*_kq; ARM2_LF=globals()['ARM2_LF']*_kq   # rvk Dec 5: kid arms follow the shorter body
    bpy.context.view_layer.update()
    for sx in (-1,1):
        A=ch['A'][sx]; ap=A['piv']
        el=empty(f'{inst}_el{sx}',(0,0,-ARM2_LU),ap,coll=C)
        A['el']=el
        # curve in ap-local space, parented to ap: points 0-1 follow the shoulder pivot (ap) for free, 2-4 are hooked to the elbow
        cu=bpy.data.curves.new(f'{inst}_noodle{sx}','CURVE'); cu.dimensions='3D'; cu.bevel_depth=ARM2_R; cu.bevel_resolution=2; cu.use_fill_caps=True
        sp=cu.splines.new('NURBS'); sp.points.add(4); sp.order_u=3; sp.use_endpoint_u=True; sp.resolution_u=10
        P=[(0,0,0.0),(0,0,-ARM2_LU*0.55),(0,0,-ARM2_LU),(0,0,-ARM2_LU-ARM2_LF*0.5),(0,0,-ARM2_LU-ARM2_LF)]
        for p,co in zip(sp.points,P): p.co=(*co,1.0)
        ob=bpy.data.objects.new(f'{inst}_noodle{sx}',cu); C.objects.link(ob); ob.parent=ap; ob.data.materials.append(_ink_mat())
        ob.scale=(1,0.12,1); ob.visible_shadow=False
        pass   # rvk3 v3 speed: no depsgraph update per arm (minutes per character on a full scene); hooks use _mw()
        hk=ob.modifiers.new('elbow','HOOK'); hk.object=el; hk.vertex_indices_set([2,3,4])
        hk.matrix_inverse=_mw(el).inverted()@_mw(ob)
        A['noodle']=ob
        # hand cards, one per plain arm key (arm / armS -> 'hand', arm_<prop> -> 'hand_<prop>')
        A['hands']={}
        for k in list(A['cards']):
            if k.startswith('arm_pose_'): continue
            hk_='hand' if k in ('arm','armS') else 'hand_'+k[4:]
            if hk_ in A['hands']: continue
            tk=f'{kind}_{hk_}'+('_L' if sx<0 else '')
            h=plane(f'{inst}_h{sx}_{hk_}',(0,0,0),400*ARM_PX*ARM_Q,900*ARM_PX*ARM_Q,card_mat(tk,tk),coll=C); h.parent=el
            h.location=(0,0,-ARM2_LF+(450-712)*ARM_PX*ARM_Q*-1*-1)   # card centre row 450, mitten centre row 712 -> mitten on the hand point
            h.location.z=-ARM2_LF+(712-450)*ARM_PX*ARM_Q
            h.visible_shadow=False; A['hands'][hk_]=h
        krot(el,ch['rng'][0],(0,math.radians(180-ARM2_REST)*sx,0))
def elbow(ch,sx,f,inner=ARM2_REST,fold=1):
    """key arm sx's elbow to an inner angle (180 = straight, Rick rest 163, tight bend 40); fold +1 = toward the body midline, -1 = the other way"""
    krot(ch['A'][sx]['el'],f,(0,math.radians(180-inner)*sx*fold,0))
def _fold_for(sh,el):
    """rvk Dec 5 (Rick 07 side-by-side: a raised arm's forearm hung DOWN instead of rising to the head): T009 gives the inner elbow angle
    without a side. A real elbow folds the hand toward the face/chest, so pick the side whose hand lands nearer the head
    (head centre ~0.25 m in from the shoulder and ~0.22 m above it, Rick head width units). Soft bends (>=120) keep the inward rest fold."""
    if el>=120: return 1
    lu,lf=ARM2_LU,ARM2_LF; a=math.radians(sh); ex,ez=-math.sin(a)*lu,-math.cos(a)*lu   # +x = toward the midline; sh + = outward
    best=None
    for fd in (1,-1):   # +1 = inward fold (lowers the forearm's outward angle)
        a2=a-math.radians(180-el)*fd; hx,hz=ex-math.sin(a2)*lf,ez-math.cos(a2)*lf
        d=math.hypot(hx-0.25,hz-0.22)
        if best is None or d<best[0]: best=(d,fd)
    return best[1]
def rarm(ch,sx,f,sh,el=None):
    """Rick convention (T009): sh = upper arm angle from straight down, + = out toward the gesture side, 90 = horizontal, 180 = up;
    el = inner elbow angle (180 straight). Our arm() is + inward, so the shoulder sign flips; the elbow folds toward the head."""
    arm(ch,sx,f,-sh)
    if el is not None: elbow(ch,sx,f,el,_fold_for(sh,el))
def pose2(ch,sx,f,sh,el,hold=None,overshoot=0,trans=6):
    """Rick pose-to-pose (T009): hold the previous pose until f-trans, move over `trans` frames (6-18), land on sh+overshoot (2-7 deg on
    energetic gestures) and settle to sh over 4 frames; optional hold key."""
    A=ch['A'][sx]
    if trans:
        sc_=bpy.context.scene; sc_.frame_set(f-trans); arm(ch,sx,f-trans,math.degrees(A['piv'].rotation_euler[1])*sx); krot(A['el'],f-trans,tuple(A['el'].rotation_euler))
    rarm(ch,sx,f,sh+overshoot,el)
    if overshoot: rarm(ch,sx,f+4,sh)
    if hold: rarm(ch,sx,f+hold,sh,el)
# ==== ARM ROOT (owner Dec 5 13:45Z: "the limb seems to go through his body and connect ... to the very middle point of his head and
# its intersection of the body ... adjusts relative to the different actions ... walking to someone ... viewed from his side").
# Study (RICK_HEAD_BODY_MEASURE.md s10, 52 upper-body crops, 12 Rick videos, one measurer, guidance grade): the root ALWAYS sits just
# under the head (50/52); its x slides between the torso edge and the neck centre. Front + hand outside the body (idle, akimbo, wave,
# raise, arms out): edge 16/16. Front + hands working in front (spear across, box, cup, clasp, chin): centre 10/12. 3/4 or side view
# (walks, turned to someone, reaching forward): near arm at the centre 14/19, edge only for raised/waving arms.
# u = 1 torso edge (old fixed shoulder), 0 = neck centre under the chin. The arm noodle is drawn over the torso, behind the face.
ROOT_AUTO=True
ROOT_CHEST=-0.05   # T010: active 3/4 near-arm root at chest centre / mid-torso front, below the shoulder line
ROOT_DZ=0.035   # a centred root tucks up under the chin (Rick: the root hides behind the head, 50/52)
def aroot(ch,sx,f,u,trans=None,dz=None):
    """key arm sx's root: u 1 = torso edge, 0 = torso centre line; dz = height offset (chin + / chest -). A turn's root slide takes
    0.6-0.8 s in Rick (T010 clips 02, 29): default transition = 4 f + 14 f per full edge-to-centre move."""
    A=ch['A'][sx]; ap=A['piv']
    if 'x0' not in A: A['x0']=ap.location.x
    if 'z0' not in A: A['z0']=ap.location.z
    if dz is None: dz=ROOT_DZ*(1-u)
    pu,pdz=A.get('u'),A.get('dz',0.0)
    if trans is None: trans=int(round(4+14*abs((pu if pu is not None else u)-u)))
    if trans and pu is not None and (abs(pu-u)>1e-3 or abs(pdz-dz)>1e-4): kloc(ap,f-trans,(A['x0']*pu,ap.location.y,A['z0']+pdz))
    kloc(ap,f,(A['x0']*u,ap.location.y,A['z0']+dz)); A['u']=u; A['dz']=dz
def root_for(ch,sh,el,sx=1):
    lu,lf=ARM2_LU,ARM2_LF; a=math.radians(sh); ex,ez=-math.sin(a)*lu,-math.cos(a)*lu
    e=180 if el is None else el; fd=_fold_for(sh,e); a2=a-math.radians(180-e)*fd
    return _u_for_hand(ch,ex-math.sin(a2)*lf,ez-math.cos(a2)*lf,sx)
def _ik_from_root(sh,el,d,dz=0.0):
    """same hand point, shoulder moved d metres toward the midline: re-solve (sh, el) keeping the fold side (2-bone IK).
    Rick draws the line from the neck to wherever the action puts the hand, so the hand target never moves with the root."""
    lu,lf=ARM2_LU,ARM2_LF; e=180 if el is None else el; fd=_fold_for(sh,e)
    a=math.radians(sh); ex,ez=-math.sin(a)*lu,-math.cos(a)*lu; a2=a-math.radians(180-e)*fd
    hx,hz=ex-math.sin(a2)*lf,ez-math.cos(a2)*lf
    vx,vz=hx-d,hz-dz; L=max(abs(lu-lf)+1e-4,min(lu+lf-1e-4,math.hypot(vx,vz)))
    inner=math.degrees(math.acos(max(-1,min(1,(lu*lu+lf*lf-L*L)/(2*lu*lf)))))
    beta=math.degrees(math.acos(max(-1,min(1,(lu*lu+L*L-lf*lf)/(2*lu*L)))))
    phi=math.degrees(math.atan2(-vx,-vz))
    return phi+fd*beta, inner, fd
_rarm_pre_root=rarm
def rarm(ch,sx,f,sh,el=None,root=None):
    if root is not None: u,dz=root,ROOT_DZ*(1-root)
    elif ROOT_AUTO and ch.get('arm2'): u,dz=root_for(ch,sh,el,sx)
    else: u=None
    if u is None or (u>0.999 and abs(dz)<1e-4): _rarm_pre_root(ch,sx,f,sh,el)
    else:
        sh2,el2,fd=_ik_from_root(sh,el,GEO['tall'][1]*(1-u),dz); arm(ch,sx,f,-sh2); elbow(ch,sx,f,el2,fd)
    if u is not None and ch.get('arm2'): aroot(ch,sx,f,u,dz=dz)
def _u_for_hand(ch,hx,hz,sx=1):
    """-> (u, dz). Front: my 52-crop read (hand outside -> edge, hands in front -> neck). Turned bodies: Antigravity T010 (20 chars,
    15 videos, MEASURED): 3/4 IDLE keeps both roots at the shoulder edge (5/5); the FAR arm stays at the edge or hidden (5/5 + 7 occ);
    the NEAR arm of an active 3/4/side pose moves onto the torso (11/12: chest centre 6, mid-torso front 4, neck base 1 on a high
    reach); a steady 3/4 walk keeps it inside the front torso at 0.12-0.27 of torso width (u ~0.4)."""
    shx=GEO['tall'][1]
    v=ch.get('view')
    if v in ('3q','side'):
        if sx!=ch.get('near',1): return 1.0,0.0
        if ch.get('idle'): return 1.0,0.0
        if ch.get('walk3q') or ch.get('walk'): return 0.4,ROOT_CHEST
        if hz>0.15: return 0.05,ROOT_DZ   # high reach: neck base
        return 0.08,ROOT_CHEST            # carry / point / talk: chest centre
    u=1.0 if hx<=0 else (0.15 if hx>=0.6*shx else 1.0-0.85*hx/(0.6*shx))
    return u,ROOT_DZ*(1-u)
def rhand(ch,sx,f,hx,hz,root=None,fold=None):
    """place arm sx's hand at (hx inward toward the midline, hz up), metres from the torso-edge shoulder, and draw the arm from
    wherever its root belongs (Rick: the action decides the hand, the line runs from the root to it). fold +1 inward, -1 outward."""
    u,dz=_u_for_hand(ch,hx,hz,sx) if root is None else (root,ROOT_DZ*(1-root))
    lu,lf=ARM2_LU,ARM2_LF; d=GEO['tall'][1]*(1-u); vx,vz=hx-d,hz-dz
    L=max(abs(lu-lf)+1e-4,min(lu+lf-1e-4,math.hypot(vx,vz)))
    inner=math.degrees(math.acos(max(-1,min(1,(lu*lu+lf*lf-L*L)/(2*lu*lf)))))
    beta=math.degrees(math.acos(max(-1,min(1,(lu*lu+L*L-lf*lf)/(2*lu*L)))))
    phi=math.degrees(math.atan2(-vx,-vz))
    if fold is None:   # elbow bends away from the head side, so a hand raised to the face keeps its elbow low and out (Rick 05/24)
        fold=1 if vz<0 else -1
    arm(ch,sx,f,-(phi+fold*beta)); elbow(ch,sx,f,inner,fold)
    if ch.get('arm2'): aroot(ch,sx,f,u,dz=dz)
_char_pre_arm2=char
def char(*a,**k):
    ch=_char_pre_arm2(*a,**k)
    if ARM2: _arm2_build(ch); ch['arm2']=True
    return ch
_finish_pre_arm2=finish
def finish(ch,blink_every=34):
    ch=_finish_pre_arm2(ch,blink_every)
    if not ch.get('arm2'): return ch
    for sx in (-1,1):
        A=ch['A'][sx]; R={}
        for k,o in A['cards'].items():
            if k.startswith('arm_pose_'): continue
            rr=[]
            if o.animation_data and o.animation_data.action:
                fc=next((c for c in o.animation_data.action.fcurves if c.data_path=='hide_render'),None)
                if fc:
                    a_,b_=ch['rng']; cur=None
                    for g in range(a_,b_+1):
                        v=fc.evaluate(g)<0.5
                        if v and (not rr or rr[-1][1]!=g-1): rr.append([g,g])
                        elif v: rr[-1][1]=g
            hk_='hand' if k in ('arm','armS') else 'hand_'+k[4:]
            R.setdefault(hk_,[]).extend(rr); _revis(o,[])
        allr=sorted([r for v in R.values() for r in v])
        for hk_,h in A['hands'].items(): _revis(h,[tuple(r) for r in R.get(hk_,[])]); h['chr']=ch['inst']
        _revis(A['noodle'],[tuple(r) for r in allr]); A['noodle']['chr']=ch['inst']; A['el']['chr']=ch['inst']
    return ch

# ==== ARM3 (owner Dec 5 17:16Z: "the arms still don't move like he has his arms move ... way too robotic") ====
# Frame-by-frame study of Rick (RICK_HEAD_BODY_MEASURE.md s13; clip 07 wave f1-30, 22 reach, T009/T010):
#  1. Rick's arm is ONE smooth curve from root to hand: no hinge corner ever shows (ours: FK elbow -> sharp corner, forearm dangling).
#  2. The HAND leads: it goes to the target (prop, face, button, out wide) and the line is drawn between root and hand. The arm
#     stretches to reach (22: up to ~1.4x rest) and bows when the hand comes close (rubber hose, length roughly kept).
#  3. The hand travels on an ARC around the root (07: out sideways first, then up), not a straight line or a joint rotation.
#  4. Timing on ones: 1 slow frame, a fast middle, a long settle (07: ~70 % of the travel in the first 40 % of the move), small
#     overshoot on energetic moves, then a MOVING hold (the hand keeps drifting/waggling; nothing freezes).
#  5. The curve drags behind the hand while it moves (bend leads from where the hand was 2 frames ago) = follow-through.
#  6. Open spread hand when waving/presenting (07 f12+), mitten otherwise.
# Build: per arm a 3-point NURBS (order 3 = quadratic Bezier, cannot make a corner) hooked to the root (ap), a bend control and the
# hand empty; hand card rides a hand pivot aimed along the end tangent. Keys are baked per frame at finish() (on ones, rule 470).
ARM3=False
ARM3_L0=0.92*(0.25+0.26)   # rest length (m): a hanging arm is almost straight
ARM3_STRETCH=1.45
ARM3_ARC=False      # round 7: rubber-hose arm = exact circular arc of fixed hose length (cubic Bezier), Rubberhose-style
ARM3_ARC_K=0.92     # hose length / rest length (arc length kept when the hand comes closer: the arm bends instead of shrinking)
ARM3_ARC_MAXH=0.5   # apex height cap / chord (0.5 = half circle, never a loop)
def _open_hand_tex(kind):
    import os
    try:
        from PIL import Image as _I, ImageDraw as _D
    except ImportError: return   # Blender's Python has no PIL: textures are made beforehand (python3 -c 'import lib' is not possible; see arm3_tex.py)
    for suf in ('','_L'):
        dst=f'/root/cc/tex/{kind}_hand_open{suf}.png'
        if os.path.exists(dst): continue
        im=_I.new('RGBA',(400,900),(0,0,0,0)); d=_D.Draw(im); K=(30,22,30,255)
        d.ellipse([162,674,238,750],fill=K)
        d.ellipse([150,662,250,762],fill=K)   # rule607: open hand = bigger plain mitten, no splayed claw strokes
        (im if suf=='' else im.transpose(_I.FLIP_LEFT_RIGHT)).save(dst)
def _arm3_build(ch):
    root=ch['root']; inst=ch['inst']; kind=ch['kind']; C=chr_coll(ch['shot']); _open_hand_tex(kind)
    _kq=BSY[CI[kind]['body']]/1.075; ch['arm3_L0']=ARM3_L0*_kq
    bpy.context.view_layer.update()
    for sx in (-1,1):
        A=ch['A'][sx]; ap=A['piv']
        if 'noodle' in A: A['noodle'].scale=(0,0,0)   # ARM2 drawing retired for this character; its hide schedule is reused below
        for h in A.get('hands',{}).values(): h.scale=(0,0,0)
        x0,z0=ap.location.x,ap.location.z
        L=ch['arm3_L0']; hp=(x0+sx*0.03,z0-L*0.99)
        he=empty(f'{inst}_h3{sx}',(hp[0],ap.location.y,hp[1]),root,coll=C)
        be=empty(f'{inst}_b3{sx}',((x0+hp[0])/2,ap.location.y,(z0+hp[1])/2),root,coll=C)
        hr=empty(f'{inst}_hr3{sx}',(0,0,0),he,coll=C)
        cu=bpy.data.curves.new(f'{inst}_n3{sx}','CURVE'); cu.dimensions='3D'; cu.bevel_depth=ARM2_R; cu.bevel_resolution=2; cu.use_fill_caps=True
        sp=cu.splines.new('NURBS'); sp.points.add(3 if ARM3_ARC else 2); sp.order_u=4 if ARM3_ARC else 3; sp.use_endpoint_u=True; sp.resolution_u=20
        ob=bpy.data.objects.new(f'{inst}_n3{sx}',cu); C.objects.link(ob); ob.parent=root; ob.data.materials.append(_ink_mat()); ob.visible_shadow=False
        ob.location=(0,0,0); ob.scale=(1,1,1)
        b2=empty(f'{inst}_b3b{sx}',((x0+hp[0])/2,ap.location.y,(z0+hp[1])/2),root,coll=C) if ARM3_ARC else None
        E_=(ap,be,b2,he) if ARM3_ARC else (ap,be,he)
        for p,e in zip(sp.points,E_): p.co=(e.location.x,e.location.y,e.location.z,1.0)
        pass   # rvk3 v3 speed: no depsgraph update per arm (minutes per character on a full scene); hooks use _mw()
        for i,e in enumerate(E_):
            hk=ob.modifiers.new(f'h{i}','HOOK'); hk.object=e; hk.vertex_indices_set([i]); hk.matrix_inverse=_mw(e).inverted()@_mw(ob)
        H={}
        for hk_ in list(A.get('hands',{}).keys())+['hand_open']:
            tk=f'{kind}_{hk_}'+('_L' if sx<0 else '')
            h=plane(f'{inst}_h3{sx}_{hk_}',(0,0,0),400*ARM_PX*ARM_Q,900*ARM_PX*ARM_Q,card_mat(tk,tk),coll=C); h.parent=hr
            h.location=(0,0.0005,(712-450)*ARM_PX*ARM_Q); h.visible_shadow=False; H[hk_]=h
        A.update(n3=ob,h3=he,b3=be,b3b=b2,hr3=hr,H3=H,keys3=[])
def apose(ch,sx,f,hx,hz,dur=None,overshoot=None,hand='mitt',bend=0.0,root=None):
    """ARM3 pose key: hand at (hx inward, hz up) metres from the torso-edge shoulder (same frame as rhand), reached AT frame f.
    dur = move frames (default from distance, Rick 6-14 f); overshoot = share of the move (default 0.06 when the move is long)."""
    A=ch['A'][sx]
    if root is None: u,dz=_u_for_hand(ch,hx,hz,sx)
    else: u,dz=root,ROOT_DZ*(1-root)
    aroot(ch,sx,f,u,dz=dz)
    A['keys3'].append(dict(f=f,hx=hx,hz=hz,dur=dur,ov=overshoot,hand=hand,bend=bend))
_EASE3=[0,.10,.30,.45,.60,.70,.80,.87,.92,.96,.98,1.0]   # Rick 07 f5-f16 hand travel share per frame (read by eye from the frame strip)
def _ease3(t):
    """Rick clip 07 wave: gentle first frame, fast middle, long settle (table above)"""
    if t<=0: return 0.0
    if t>=1: return 1.0
    x=t*(len(_EASE3)-1); i=int(x); return _EASE3[i]+(_EASE3[i+1]-_EASE3[i])*(x-i)
def _arm3_bake(ch):
    a,b=ch['rng']; L0=ch['arm3_L0']; sc=bpy.context.scene
    for sx in (-1,1):
        A=ch['A'][sx]
        if 'n3' not in A: continue
        ap,he,be,hr=A['piv'],A['h3'],A['b3'],A['hr3']
        # rvk3d owner review (Dec 6: "the arms reach the feet"): lib.combo's lean rig re-parents the arm root (ap) under the lean pivot,
        # so ap.location is no longer root space while the hand/bend empties stayed on the root: every combo character's hands landed
        # ~0.6 m too low. The hand/bend empties now share ap's parent and parent-inverse, so all four live in one space.
        for o_ in (he,be,A.get('b3b')):
            if o_ is not None and ap.parent is not None and o_.parent is not ap.parent:
                o_.parent=ap.parent; o_.matrix_parent_inverse=ap.matrix_parent_inverse.copy()
        ks=sorted(A['keys3'],key=lambda k:k['f'])
        if not ks or ks[0]['f']>a: ks=[dict(f=a,hx=-0.02,hz=-L0*0.985,dur=0,ov=0,hand='mitt',bend=0.0)]+ks
        def hand_at(g):   # polar interpolation about the shoulder: the hand swings on an arc
            prev=ks[0]
            for k in ks[1:]:
                if g<k['f']:
                    d_=math.hypot(k['hx']-prev['hx'],k['hz']-prev['hz'])
                    _a0=math.atan2(prev['hz'],-prev['hx']); _a1=math.atan2(k['hz'],-k['hx']); _da=abs((_a1-_a0+math.pi)%(2*math.pi)-math.pi)
                    if max(abs(_a0),abs(_a1))<=2.0: d_=max(d_,0.5*(math.hypot(prev['hx'],prev['hz'])+math.hypot(k['hx'],k['hz']))*_da)   # swing = arc path length
                    dur=k['dur'] or int(max(6,min(20,round(6+14*d_))))   # round 7 fuzz: long swings got 14 f max -> 0.4-0.5 m/frame jumps
                    dur=max(1,min(dur,k['f']-prev['f']))   # round 7 fuzz: a move may not start before the previous key is reached (one-frame jump)
                    s=k['f']-dur
                    if g<=s: return prev['hx'],prev['hz'],prev,0.0
                    t=(g-s)/dur; ov=k['ov'] if k['ov'] is not None else (0.07 if d_>0.25 else 0.0)
                    e=_ease3(min(1,t/0.82)); e=e*(1+ov) if t<0.82 else (1+ov)-ov*(0.5-0.5*math.cos(math.pi*min(1,(t-0.82)/0.18)))
                    r0=math.hypot(prev['hx'],prev['hz']); r1=math.hypot(k['hx'],k['hz'])
                    a0=math.atan2(prev['hz'],-prev['hx']); a1=math.atan2(k['hz'],-k['hx'])   # angle measured from OUTWARD, up +
                    if a1-a0>math.pi: a1-=2*math.pi
                    if a0-a1>math.pi: a1+=2*math.pi
                    if max(abs(a0),abs(a1))>2.0:   # hand starts/ends in front of the body: an arc over the head would be wrong;
                        # travel straight with a small downward sag (Rick 22 reach, 17 spear)
                        hx_=prev['hx']+(k['hx']-prev['hx'])*e; hz_=prev['hz']+(k['hz']-prev['hz'])*e-0.12*d_*math.sin(math.pi*min(1,e))
                        return hx_,hz_,(k if t>0.35 else prev),t
                    r=r0+(r1-r0)*e; an=a0+(a1-a0)*e
                    return -r*math.cos(an),r*math.sin(an),(k if t>0.35 else prev),t
                prev=k
            return prev['hx'],prev['hz'],prev,1.0
        hist=[]; A['_pn']=None; A['_pa']=None; A['_po']=None
        ph=(hash(ch['inst'])%100)/100.0*6.28+sx
        _apf={fc.array_index:fc for fc in (ap.animation_data.action.fcurves if ap.animation_data and ap.animation_data.action else []) if fc.data_path=='location'}
        for g in range(a,b+1):
            # rvk3 v3 speed: evaluate the root's own curves instead of sc.frame_set (a whole-scene depsgraph update per frame per arm took hours)
            if 0 in _apf: ap.location.x=_apf[0].evaluate(g)
            if 2 in _apf: ap.location.z=_apf[2].evaluate(g)
            hx,hz,k,t=hand_at(g)
            # moving hold: the hand never freezes (Rick 07 f16-30 waggle/drift); a waving open hand waggles more
            amp=0.010 if k['hand']=='open' else 0.004
            hx+=amp*math.sin(g*0.55+ph); hz+=amp*0.6*math.sin(g*0.31+ph*1.7)
            # shoulder-edge coords -> character-root local: outward = sx
            rx,rz=ap.location.x,ap.location.z
            ex=sx*GEO['tall'][1]   # torso-edge shoulder x before the root slide
            Hx=ex-sx*hx; Hz=A.get('z0',rz)-(rz-rz)+hz if 'z0' in A else rz+hz
            Hz=(A.get('z0',rz))+hz
            vx,vz=Hx-rx,Hz-rz; c=math.hypot(vx,vz)
            if c>L0*ARM3_STRETCH: f_=L0*ARM3_STRETCH/c; vx*=f_; vz*=f_; Hx,Hz=rx+vx,rz+vz; c=L0*ARM3_STRETCH
            if hist:   # speed cap: the hand never jumps more than ~0.6 head widths in one frame (armcheck HANDJUMP); it catches up next frame
                jx,jz=Hx-hist[-1][0],Hz-hist[-1][1]; jd=math.hypot(jx,jz); JM=0.26
                if jd>JM: Hx,Hz=hist[-1][0]+jx*JM/jd,hist[-1][1]+jz*JM/jd; vx,vz=Hx-rx,Hz-rz; c=math.hypot(vx,vz)
            hist.append((Hx,Hz))
            # rubber hose: keep the arc length near L0 -> bow height from the chord (quadratic: control offset = 2 x apex height)
            lag=hist[max(0,len(hist)-2)]   # bend leads from where the hand was 1 frame ago (drag / follow-through)
            mx,mz=(rx+lag[0])/2*0.5+(rx+Hx)/2*0.5,(rz+lag[1])/2*0.5+(rz+Hz)/2*0.5
            h_=0.6*math.sqrt(max(0.0,(L0*L0-c*c)*3/8))+k.get('bend',0.0)*L0
            hang=vz<-0.8*c and c>0.8*L0   # truly hanging (hand far below the root), not a hand resting on the belly/hip
            if hang: h_*=0.12   # owner 21:05Z: arms by the sides hang straight, no inward or outward elbow
            if not hang: h_=max(h_,0.08*L0)   # a raised/working arm always shows his soft C curve, never a ruler line
            spd=math.hypot(Hx-lag[0],Hz-lag[1]); h_+=min(0.025,spd*0.15)
            nx_,nz_=(-vz/c,vx/c) if c>1e-6 else (sx,0.0)
            # owner 21:58Z Dec 5: hand on hip/belly bent the elbow INWARD (the neck-centre root made the old down-weighted pick choose
            # the inner side). Every working arm now bows OUTWARD, away from the torso (Rick akimbo / belly pat: elbow out).
            want=(-sx*0.6,-0.4) if hang else (sx*1.0,-0.25)
            dw=nx_*want[0]+nz_*want[1]
            if dw<0: nx_,nz_=-nx_,-nz_; dw=-dw
            # near a tie (chord pointing straight out from the body) the bow fades to a straight extended arm and grows again on the
            # new side: the elbow never snaps from one side to the other (armcheck FLIP), and never bows inward (INWARD)
            if not hang: h_*=min(1.0,dw/0.3)**0.5
            h_=min(h_,0.55*max(c,0.05))   # a bend stays a rounded curve, never a pointed V (armcheck KINK; quadratic apex = h)
            ox_,oz_=nx_*h_,nz_*h_; pn=A.get('_pn') if not ARM3_ARC else None   # ARC mode has its own single guard (_po) at the end
            if pn is not None:   # the bow vector moves continuously: at most 0.10 L0 per frame (a flip passes through straight)
                dx_,dz_=ox_-pn[0],oz_-pn[1]; dd=math.hypot(dx_,dz_); lim=0.10*L0
                if dd>lim: ox_,oz_=pn[0]+dx_*lim/dd,pn[1]+dz_*lim/dd
            A['_pn']=(ox_,oz_); h_=math.hypot(ox_,oz_); nx_,nz_=(ox_/h_,oz_/h_) if h_>1e-9 else (nx_,nz_)
            Bx,Bz=mx+nx_*2*h_,mz+nz_*2*h_
            if ARM3_ARC:   # rubber hose: the arm keeps its hose length S and bends into a circular arc when the hand comes closer
                S=L0*ARM3_ARC_K; th=0.0
                if c<S*0.999 and c>1e-4:   # solve sin(t)/t = c/S for the half angle t
                    q=c/S; t=math.sqrt(6*(1-q))
                    for _ in range(12): t-=(math.sin(t)-q*t)/(math.cos(t)-q) if abs(math.cos(t)-q)>1e-6 else 0
                    th=2*max(0.0,min(t,math.pi*0.999))
                Ra=S/th if th>1e-4 else 0.0; ha=Ra*(1-math.cos(th/2)) if th>1e-4 else 0.0
                if hang: ha*=0.12
                elif not hang: ha=max(ha,0.08*L0)*min(1.0,dw/0.3)**0.5
                ha=min(ha,ARM3_ARC_MAXH*max(c,0.05))
                tgt=(nx_*ha,nz_*ha); pa=None
                if pa is not None:
                    dx_,dz_=tgt[0]-pa[0],tgt[1]-pa[1]; dd=math.hypot(dx_,dz_); lim=0.10*L0
                    if dd>lim: tgt=(pa[0]+dx_*lim/dd,pa[1]+dz_*lim/dd)
                A['_pa']=tgt; h_=math.hypot(*tgt); nx_,nz_=(tgt[0]/h_,tgt[1]/h_) if h_>1e-9 else (nx_,nz_)
                ux,uz=(vx/c,vz/c) if c>1e-6 else (0.0,-1.0)
                if h_>1e-5 and c>1e-5:
                    Rr=(c*c/4+h_*h_)/(2*h_); th=2*math.asin(min(1.0,c/(2*Rr)))
                    if h_>c/2: th=2*math.pi-th
                    kk=4/3*math.tan(th/4)*Rr; a2=th/2
                    # start tangent = chord direction rotated by th/2 toward the bow side; end tangent mirrored
                    sgn=1 if (ux*nz_-uz*nx_)<0 else -1
                    def rot(x,z,a): return x*math.cos(a)-z*math.sin(a),x*math.sin(a)+z*math.cos(a)
                    t0=rot(ux,uz,-sgn*a2); t1=rot(ux,uz,sgn*a2)
                    P1=(rx+t0[0]*kk,rz+t0[1]*kk); P2=(Hx-t1[0]*kk,Hz-t1[1]*kk)
                else:
                    P1=(rx+vx/3,rz+vz/3); P2=(rx+2*vx/3,rz+2*vz/3)
                # hand comes right up to the arm root (chest, chin, neck): an arc would shrink the arm to a blob. Rick's arm then
                # loops OUT: the elbow pokes away from the body and the hose keeps its length (teardrop loop, elbow out-and-down).
                wl=max(0.0,min(1.0,(0.62*S-c)/(0.17*S))) if not hang else 0.0
                if wl>0:
                    wl=wl*wl*(3-2*wl); ex_,ez_=sx*0.82,-0.57
                    d_=max(0.0,(S-c)/1.55)
                    L1=(rx+ex_*d_,rz+ez_*d_); L2=(Hx+ex_*d_,Hz+ez_*d_)
                    P1=(P1[0]+(L1[0]-P1[0])*wl,P1[1]+(L1[1]-P1[1])*wl); P2=(P2[0]+(L2[0]-P2[0])*wl,P2[1]+(L2[1]-P2[1])*wl)
                    h_=h_*(1-wl)+0.75*d_*wl; nx_,nz_=(nx_*(1-wl)+ex_*wl,nz_*(1-wl)+ez_*wl); nn=math.hypot(nx_,nz_) or 1; nx_,nz_=nx_/nn,nz_/nn
                # final continuity guard: the two control offsets (from the straight-line thirds) move at most 0.09 L0 a frame
                # offsets are kept in the CHORD's own frame (along / across the root->hand line), so the bow turns with the arm
                A['_dbg']=((P1[0]-(rx+vx/3)+P2[0]-(rx+2*vx/3))/2,(P1[1]-(rz+vz/3)+P2[1]-(rz+2*vz/3))/2,wl)
                W=lambda o:o; Wi=lambda l:l   # world-frame guard (the chord frame spun the bow when the hand passed the root)
                o1=W((P1[0]-(rx+vx/3),P1[1]-(rz+vz/3))); o2=W((P2[0]-(rx+2*vx/3),P2[1]-(rz+2*vz/3))); po=A.get('_po')
                if po is not None:
                    lim=0.09*L0; q1=[o1[0]-po[0][0],o1[1]-po[0][1]]; q2=[o2[0]-po[1][0],o2[1]-po[1][1]]
                    m_=max(math.hypot(*q1),math.hypot(*q2))
                    if m_>lim: o1=(po[0][0]+q1[0]*lim/m_,po[0][1]+q1[1]*lim/m_); o2=(po[1][0]+q2[0]*lim/m_,po[1][1]+q2[1]*lim/m_)
                A['_po']=(o1,o2); o1=Wi(o1); o2=Wi(o2); P1=(rx+vx/3+o1[0],rz+vz/3+o1[1]); P2=(rx+2*vx/3+o2[0],rz+2*vz/3+o2[1])
                av=((o1[0]+o2[0])/2,(o1[1]+o2[1])/2); h_=0.75*math.hypot(*av)
                if h_>1e-6: nx_,nz_=av[0]/math.hypot(*av),av[1]/math.hypot(*av)
                Bx,Bz=P1; kloc(A['b3b'],g,(P2[0],A['b3b'].location.y,P2[1]))
            ch.setdefault('armlog',[]).append(dict(g=g,sx=sx,rx=rx,rz=rz,Hx=Hx,Hz=Hz,Bx=Bx,Bz=Bz,c=c,L0=L0,h=h_,hang=hang,nx=nx_,nz=nz_,**({'p2x':P2[0],'p2z':P2[1],'dbg':A.get('_dbg')} if ARM3_ARC else {})))
            kloc(he,g,(Hx,he.location.y,Hz)); kloc(be,g,(Bx,be.location.y,Bz))
            tx,tz=(P2[0]-Hx,P2[1]-Hz) if ARM3_ARC else (Bx-Hx,Bz-Hz)   # hand card points back along the end tangent
            krot(hr,g,(0,math.atan2(tx,tz),0))
            A.setdefault('handsched',[]).append((g,'hand_open' if k['hand']=='open' else None))
        for o in (he,be,hr)+((A['b3b'],) if A.get('b3b') else ()):
            if o.animation_data and o.animation_data.action:
                for fc in o.animation_data.action.fcurves:
                    for kp in fc.keyframe_points: kp.interpolation='CONSTANT'   # on ones
def _arm3_vis(ch):
    for sx in (-1,1):
        A=ch['A'][sx]
        if 'n3' not in A: continue
        def ranges_of(o):
            rr=[]
            if o.animation_data and o.animation_data.action:
                fc=next((c for c in o.animation_data.action.fcurves if c.data_path=='hide_render'),None)
                if fc:
                    for g in range(ch['rng'][0],ch['rng'][1]+1):
                        if fc.evaluate(g)<0.5:
                            if rr and rr[-1][1]==g-1: rr[-1][1]=g
                            else: rr.append([g,g])
            return rr
        nr=ranges_of(A['noodle']); _revis(A['n3'],[tuple(r) for r in nr])
        sch=dict(A.get('handsched',[]))
        for hk_,h in A.get('hands',{}).items():
            r=ranges_of(h); _revis(h,[])
            frames=[g for s_,e_ in r for g in range(s_,e_+1)]
            mine=[g for g in frames if not (hk_=='hand' and sch.get(g)=='hand_open')]
            op=[g for g in frames if hk_=='hand' and sch.get(g)=='hand_open']
            def runs(fs):
                out=[]
                for g in fs:
                    if out and out[-1][1]==g-1: out[-1][1]=g
                    else: out.append([g,g])
                return [tuple(x) for x in out]
            _revis(A['H3'][hk_],runs(mine))
            if hk_=='hand': _revis(A['H3']['hand_open'],runs(op))
        if 'hand_open' in A['H3'] and 'hand' not in A.get('hands',{}): _revis(A['H3']['hand_open'],[])
_char_pre_arm3=char
def char(*a,**k):
    global ARM2
    if ARM3: ARM2=True
    ch=_char_pre_arm3(*a,**k)
    if ARM3: _arm3_build(ch); ch['arm3']=True
    return ch
_finish_pre_arm3=finish
def finish(ch,blink_every=34):
    if ch.get('arm3'): _arm3_bake(ch)
    ch=_finish_pre_arm3(ch,blink_every)
    if ch.get('arm3'): _arm3_vis(ch)
    return ch

# ==== ALIVE (owner Dec 5 18:14Z: "limb movement asynchronous across his whole body ... the listener bounces on his feet ...
# not bounded by a rule ... full creative freedom ... supposed to be natural"; 18:15Z: no re-measuring, the bounce was one invented
# moment among thousands). So this is NOT a lookup of Rick moves. It is a small physics + intent layer that INVENTS the secondary
# motion of every character in every shot from what that character is doing at that moment:
#  - each body part (legs/knees, torso lean, head height, head tilt, the free arm) is its own spring with its own stiffness and
#    damping, drawn per character from a seed, so parts arrive at different times and overshoot differently (asynchronous);
#  - intent drives it: a gesture kicks the body (anticipation dip, lift, lean toward the side used, head catching up late, the
#    other arm shifting), speech throws beats at irregular word-like intervals, listening/idle produces wandering weight shifts,
#    bounces, nods and settles at random moments; energy scales all of it;
#  - nothing repeats: event timings and sizes are random per character/shot, noise channels have unrelated frequencies.
# A builder can still add a hand-placed beat for a specific joke (alive_kick).
import random as _rnd
def alive(ch,talk=(),listen=False,energy=1.0,seed=None,mood='calm'):
    ch['alive']=dict(talk=list(talk),listen=listen,energy=energy,seed=seed if seed is not None else hash(ch['inst'])&0xffff,mood=mood,kicks=[])
    rng=_rnd.Random(ch['alive']['seed'])
    # the free arm answers a gesture of the other arm a few frames later (small shift, its own size), never mirrored
    if ch.get('arm3'):
        for sx in (-1,1):
            for k in list(ch['A'][sx]['keys3']):
                d_=math.hypot(k['hx'],k['hz']+0.46)
                if d_<0.15 or k['f']<=ch['rng'][0]+1: continue
                o=ch['A'][-sx]; prev=[q for q in o['keys3'] if q['f']<=k['f']]
                if not prev or any(abs(q['f']-k['f'])<12 for q in o['keys3']): continue
                p=prev[-1]; lag=rng.randint(2,6)
                o['keys3'].append(dict(f=k['f']+lag,hx=p['hx']-rng.uniform(0.02,0.08),hz=p['hz']+rng.uniform(0.01,0.07)*energy,dur=rng.randint(6,11),ov=0.0,hand=p['hand'],bend=0.0))
                o['keys3'].append(dict(f=k['f']+lag+rng.randint(14,30),hx=p['hx'],hz=p['hz'],dur=rng.randint(8,14),ov=0.0,hand=p['hand'],bend=0.0))
    # idle fidgets: a character left without an arm action for a while invents a small business of its own (hand to the hip,
    # scratch the head, hands together, touch the chin, rub the belly, tug the collar), different size/timing/arm every time
    if ch.get('arm3') and P_fidget(ch):
        a_,b_=ch['rng']; FID={'hip':[(-0.04,-0.21)],'scratch':[(-0.07,0.40),(-0.05,0.44),(-0.08,0.40)],'flick':[(-0.16,-0.32),(-0.10,-0.40)],
             'shrug1':[(-0.22,-0.20)],'swing':[(-0.10,-0.42),(0.02,-0.45),(-0.08,-0.43)],'adjust':[(-0.09,0.47)]}
             # owner 21:06Z: nothing folded inward across the body when the character isn't doing anything with it
        busy=sorted(set(k['f'] for sx in (-1,1) for k in ch['A'][sx]['keys3'] if k['f']>a_))
        t=a_+rng.randint(20,50)
        while t<b_-40:
            if all(abs(t-q)>40 for q in busy) and rng.random()<0.65*energy:
                sx=rng.choice((-1,1)); nm=rng.choice(list(FID)); seq=FID[nm]; A_=ch['A'][sx]
                prev=[q for q in A_['keys3'] if q['f']<=t]; p=prev[-1] if prev else dict(hx=-0.02,hz=-0.46,hand='mitt')
                f=t+rng.randint(7,12)
                for hx,hz in seq:
                    A_['keys3'].append(dict(f=f,hx=hx+rng.uniform(-0.03,0.03),hz=hz+rng.uniform(-0.03,0.03),dur=rng.randint(6,10),ov=0.0,hand='mitt',bend=0.0)); f+=rng.randint(4,8)
                hold=rng.randint(15,45)
                A_['keys3'].append(dict(f=f+hold,hx=p['hx'],hz=p['hz'],dur=rng.randint(8,13),ov=0.0,hand=p.get('hand','mitt'),bend=0.0))
                busy.append(t); t=f+hold+rng.randint(30,70)
            else: t+=rng.randint(15,35)
    return ch
def P_fidget(ch): return ch['alive'].get('fidget',True)
def alive_kick(ch,f,dip=0.0,lean=0.0,nod=0.0):
    """hand-placed beat: dip (m, + down), lean (deg, + toward screen right), nod (deg head tilt)"""
    ch.setdefault('alive',dict(talk=[],listen=False,energy=1.0,seed=hash(ch['inst'])&0xffff,mood='calm',kicks=[]))['kicks'].append((f,dip,lean,nod))
def _alive_rig(ch):
    root=ch['root']; C=chr_coll(ch['shot']); inst=ch['inst']
    sway=empty(f'{inst}_sway',(0,0,0),root,coll=C); up=empty(f'{inst}_upper',(0,0,0),sway,coll=C)
    bodies=set(ch['bodies'].values())
    for o in list(root.children):
        if o in (sway,ch['shadow']): continue
        # rvk3 v4 (owner Dec 6 rejection: cards edge-on, arm roots over the head): matrix_local was read from a stale matrix_world for
        # pivots made after the last depsgraph update (combo 'whole'), so they got minus the root's billboard yaw baked in (S02 girl -96 deg,
        # the torso/head edge-on and the arm roots swung into depth). sway/upper sit at identity under the root: keep the old parent inverse
        # and the old basis, which leaves every child exactly where it was.
        pi=o.matrix_parent_inverse.copy()
        if o in bodies: o.parent=sway
        else: o.parent=up
        o.matrix_parent_inverse=pi
    ch['sway'],ch['upper']=sway,up
def _alive_bake(ch):
    P=ch['alive']; a,b=ch['rng']; E=P['energy']; rng=_rnd.Random(P['seed'])
    _alive_rig(ch); sway,up,hp=ch['sway'],ch['upper'],ch['hp']
    HW=0.43
    # per-character spring personalities (stiffness rad/frame, damping ratio): legs firm, head loose and late
    S={'dip':(rng.uniform(0.30,0.42),rng.uniform(0.35,0.55)),'lean':(rng.uniform(0.18,0.28),rng.uniform(0.45,0.7)),
       'head':(rng.uniform(0.16,0.24),rng.uniform(0.3,0.5)),'tilt':(rng.uniform(0.14,0.22),rng.uniform(0.35,0.6))}
    imp={k:[0.0]*(b-a+12) for k in ('dip','lean','tilt')}
    def add(ch_,f,v):
        i=f-a
        if ch_ in ('lean','tilt'): v*=1.8
        if ch_=='dip': v*=7.0   # degrees of swing per kick -> velocity kick (amplitude ~ v / stiffness)
        if 0<=i<len(imp[ch_]): imp[ch_][i]+=v
    # gestures -> anticipation dip, lift, lean toward the working side, head tilt that arrives late
    if ch.get('arm3'):
        for sx in (-1,1):
            for k in ch['A'][sx]['keys3']:
                d_=math.hypot(k['hx'],k['hz']+0.46)
                if d_<0.12: continue
                dur=k['dur'] or 9; f0=k['f']-dur; s_=min(1.0,d_/0.6)*E*rng.uniform(0.7,1.3)
                add('dip',f0-rng.randint(2,4),0.020*HW*10*s_*rng.uniform(0.6,1.0))   # sink into the knees before the move
                add('dip',f0+rng.randint(1,3),-0.028*HW*10*s_)                       # lift with it
                add('lean',f0+rng.randint(0,3),sx*rng.uniform(1.0,2.6)*s_)
                add('tilt',f0+rng.randint(2,6),sx*rng.uniform(2.0,5.0)*s_*(1 if k['hz']>-0.1 else -0.6))
    # speech: irregular word-like beats (bounce in the knees + small nods), never on a grid
    for t0,t1 in P['talk']:
        f=t0+rng.randint(0,4)
        while f<t1:
            s_=E*rng.uniform(0.4,1.1)
            add('dip',f,0.012*HW*10*s_); add('tilt',f+rng.randint(1,3),rng.choice((-1,1))*rng.uniform(1.0,3.5)*s_)
            if rng.random()<0.25: add('lean',f,rng.uniform(-1.2,1.2)*s_)
            f+=rng.randint(5,13)
    # listening / idle: wandering weight shifts, little bounces and nods at random moments
    f=a+rng.randint(6,20)
    while f<b:
        kind=rng.random(); s_=E*(1.8 if P['listen'] else 0.8)
        if kind<0.4: add('dip',f,rng.uniform(0.004,0.012)*HW*10*s_)                       # small bounce on the feet
        elif kind<0.7: add('lean',f,rng.uniform(-1.6,1.6)*s_)                               # weight shift
        else: add('tilt',f,rng.uniform(-3.0,3.0)*s_)                                        # nod / tilt
        f+=rng.randint(10,36) if P['listen'] else rng.randint(16,48)
    for fk,dip,lean,nod in P['kicks']: add('dip',fk,dip*10); add('lean',fk,lean); add('tilt',fk,nod)
    # continuous breath / sway noise, unrelated frequencies per channel
    ph=[rng.uniform(0,6.28) for _ in range(6)]; fq=[rng.uniform(0.07,0.11),rng.uniform(0.031,0.05),rng.uniform(0.05,0.08),rng.uniform(0.023,0.04)]
    st={k:[0.0,0.0] for k in S}
    bodies=list(ch['bodies'].values()); B0={o:(o.location.z,o.scale.z) for o in bodies}
    Hb=1.1*BSY[CI[ch['kind']]['body']]*HR; bot=-0.04+FOOT_LIFT
    for i,g in enumerate(range(a,b+1)):
        for k_,(w,z) in S.items():
            src={'dip':'dip','lean':'lean','head':'dip','tilt':'tilt'}[k_]
            x,v=st[k_]
            v+=imp[src][i]*(w if k_!='head' else w*0.8)   # impulses are velocity kicks; the head gets the body's kick, later and looser
            if k_=='head': v+=(st['dip'][0]-x)*w*w*0.6
            v+=-w*w*x-2*z*w*v; x+=v; st[k_]=[x,v]
        n_dip=0.0035*E*math.sin(g*fq[0]+ph[0])*(1.4 if P['listen'] else 1.0)
        n_lean=0.6*E*math.sin(g*fq[1]+ph[1])+0.3*E*math.sin(g*fq[3]+ph[3])
        n_tilt=1.2*E*math.sin(g*fq[2]+ph[2])
        dip=max(-0.03,min(0.045,st['dip'][0]/10+n_dip))
        lean=max(-4,min(4,st['lean'][0]+n_lean)); tilt=max(-9,min(9,st['tilt'][0]+n_tilt))
        hd=max(-0.03,min(0.045,st['head'][0]/10))
        kloc(up,g,(0,0,-dip)); krot(sway,g,(0,math.radians(lean),0))
        for o in bodies:   # knees take the dip: the body card squashes about the feet, feet stay planted
            z0,s0=B0[o]; s=s0*(1-dip/Hb); o.scale.z=s; o.keyframe_insert('scale',frame=g); o.location.z=bot+(z0-bot)*(1-dip/Hb); o.keyframe_insert('location',frame=g)
        hp.delta_location=(0,0,-(hd-dip)); hp.keyframe_insert('delta_location',frame=g)
        hp.delta_rotation_euler=(0,math.radians(tilt),0); hp.keyframe_insert('delta_rotation_euler',frame=g)
    if ch.get('arm3'):   # owner 21:05Z: no inactivity: a hanging arm swings like a pendulum from the body's lean and bounce,
        # each arm its own length/lag/damping, plus its own slow drift; arms that are doing something keep their pose
        sc_=bpy.context.scene; L0=ch['arm3_L0']
        for sx in (-1,1):
            A_=ch['A'][sx]; he,be,ap=A_['h3'],A_['b3'],A_['piv']
            def fcs(o): return {fc.array_index:fc for fc in o.animation_data.action.fcurves if fc.data_path=='location'}
            FH,FB=fcs(he),fcs(be); FB2=fcs(A_['b3b']) if A_.get('b3b') else None
            w=rng.uniform(0.16,0.26); z=rng.uniform(0.12,0.25); x=0.0; v=0.0; prevlean=0.0
            ph2=rng.uniform(0,6.28); fq2=rng.uniform(0.04,0.07)
            for g in range(a,b+1):
                sw=math.radians(sway.animation_data.action.fcurves[1].evaluate(g)*180/math.pi) if False else 0.0
                lean=next(fc for fc in sway.animation_data.action.fcurves if fc.data_path=='rotation_euler' and fc.array_index==1).evaluate(g)
                dipv=next(fc for fc in up.animation_data.action.fcurves if fc.data_path=='location' and fc.array_index==2).evaluate(g)
                v+=-(lean-prevlean)*L0*1.2*w+(dipv*0.0)   # body tips one way -> the hanging hand lags the other way
                v+=-w*w*x-2*z*w*v; x+=v; prevlean=lean
                hz=FH[2].evaluate(g); azp=ap.location.z
                hang=max(0.0,min(1.0,((azp-hz)/L0-0.70)/0.2))   # 1 when the hand hangs by the hip, 0 when it is up doing something
                if hang<=0: continue
                off=hang*(x+0.006*E*math.sin(g*fq2+ph2))
                for F,frac in ((FH,1.0),(FB,0.33))+(((FB2,0.66),) if FB2 else ()):
                    for kp in F[0].keyframe_points:
                        if abs(kp.co.x-g)<0.01: kp.co.y+=off*frac; break
    for o in [up,sway,hp]+bodies:
        if o.animation_data and o.animation_data.action:
            for fc in o.animation_data.action.fcurves:
                if fc.data_path in (('delta_location','delta_rotation_euler') if o is hp else ('location','rotation_euler','scale')):
                    for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
_finish_pre_alive=finish
def finish(ch,blink_every=34):
    if ch.get('alive') and ch.get('arm3'): pass
    ch=_finish_pre_alive(ch,blink_every)
    if ch.get('alive'): _alive_bake(ch)
    return ch

# ==== ARMCHECK (owner 21:59Z Dec 5: limbs must move freely "on a consistent basis without any glitches") ====
def armcheck(chars,out=None):
    """per-frame arm glitch check on the baked ARM3 curves. Faults: INWARD (working arm bows toward the torso), FLIP (bow side
    changes between frames while bent), KINK (bow control too far for a smooth quadratic: apex > 0.6 chord), HANDJUMP (hand moves
    > 0.30 m in one frame, ~0.7 head widths), ROOTJUMP (root > 0.04 m in one frame), OVERSTRETCH (chord at the stretch cap 4+ frames running),
    LENGTHPOP (arc length changes > 18 % in one frame). Returns the fault list and writes it to out."""
    import json as _j
    F=[]
    for ch in chars:
        lg=ch.get('armlog',[])
        for sx in (-1,1):
            rows=[r for r in lg if r['sx']==sx]; prev=None; cap=0
            for r in rows:
                L0=r['L0']; c=r['c']; ap=2*r['h']   # control offset; apex = h
                if 'p2x' in r:   # true cubic length (ARC mode)
                    Q=[(r['rx'],r['rz']),(r['Bx'],r['Bz']),(r['p2x'],r['p2z']),(r['Hx'],r['Hz'])]; arc=0.0; pp=Q[0]
                    for i_ in range(1,25):
                        t_=i_/24; u_=1-t_; p_=tuple(u_**3*Q[0][j]+3*u_*u_*t_*Q[1][j]+3*u_*t_*t_*Q[2][j]+t_**3*Q[3][j] for j in (0,1)); arc+=math.hypot(p_[0]-pp[0],p_[1]-pp[1]); pp=p_
                else: arc=c+(8/3)*r['h']**2/max(c,1e-6)
                ux_,uz_=(r['Hx']-r['rx'],r['Hz']-r['rz']); cb=ux_*r['nz']-uz_*r['nx']; cc=ux_*(-0.3)-uz_*(0.0-r['rx'])   # torso centre ~(0, root-0.3)
                if not r['hang'] and r['h']>0.08*L0 and cb*cc>0 and abs(cc)>0.02*max(c,0.05) and r['nx']*sx<-0.35: F.append((ch['inst'],sx,r['g'],'INWARD',round(r['nx']*sx,2)))
                if r['h']>0.6*max(c,0.05) and not ARM3_ARC: F.append((ch['inst'],sx,r['g'],'KINK',round(r['h']/max(c,1e-6),2)))
                cap=cap+1 if c>=L0*ARM3_STRETCH*0.995 else 0
                if cap==4: F.append((ch['inst'],sx,r['g'],'OVERSTRETCH',round(c/L0,2)))
                if prev:
                    if r['h']>0.10*L0 and prev['h']>0.10*L0 and r['nx']*prev['nx']+r['nz']*prev['nz']<0: F.append((ch['inst'],sx,r['g'],'FLIP',0))
                    dh=math.hypot(r['Hx']-prev['Hx'],r['Hz']-prev['Hz'])
                    if dh>0.30: F.append((ch['inst'],sx,r['g'],'HANDJUMP',round(dh,3)))
                    dr=math.hypot(r['rx']-prev['rx'],r['rz']-prev['rz'])
                    if dr>0.04: F.append((ch['inst'],sx,r['g'],'ROOTJUMP',round(dr,3)))
                    if abs(arc-prev['_arc'])>0.18*prev['_arc'] and dh<0.03 and dr<0.01: F.append((ch['inst'],sx,r['g'],'LENGTHPOP',round(arc/prev['_arc'],2)))
                r['_arc']=arc; prev=r
    if out:
        with open(out,'w') as fh: _j.dump(F,fh)
        with open(out.replace('.json','_log.json'),'w') as fh:
            _j.dump({ch['inst']:[{k:(round(v,4) if isinstance(v,float) else v) for k,v in r.items() if not k.startswith('_')} for r in ch.get('armlog',[])] for ch in chars},fh)
    print('ARMCHECK faults=%d'%len(F), {k:sum(1 for f in F if f[3]==k) for k in set(f[3] for f in F)})
    return F
