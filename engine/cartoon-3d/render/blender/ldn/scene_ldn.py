# London / Trafalgar Square Christmas tree short (thu-london, Dec 3 2026): Blender builder.  blender -b --python scene_ldn.py  -> /root/cc/blend/ldn.blend
# Base: Barcelona pipeline (mvp-media icrzj6 b03bf93) + ldn rule 411/412 cast (tall build, shaded cards). Sets are all new:
# D blackout dock 1942 (x=0), H hotel front night (x=300), T Trafalgar Square (x=600; night 1942, day crane, dusk today, lit 6 pm),
# O Oslo street 1945 snow (x=1000), Y year row of spruces (x=1300), W Norwegian woods snow (x=1600), P ship at sea (x=2000),
# R lamp-lit room with the drawer (x=2400), M market stall with the poster (x=600 side of the square).
# Edit mode (rule 417): MODERN ESCALATION: dissolves to S09, then 7 hard 1 f cuts all after 26 s (800,1150,1322,1395,1665,1718,1735).
import sys, os, math, random, json
sys.path.insert(0,'/root/cc/src')
import bpy, bmesh
from mathutils import Vector
import lib as L
from lib import combo,box,cyl,sph,plane,flat,surf,card_mat,lin,vis,kloc,krot,kscale,empty,cam,char,face,faces,arm,bob,finish,lipsync,turn,look
END=1866
sc=L.init(END); R=random.Random(7)
WORDS=json.load(open('/root/cc/vo/vo_trim.wav.words.json'))
WT=[(w['w'],w['s'],w['e']) for w in WORDS]
SH={'S01':(0,166),'S02':(156,266),'S03':(258,306),'S04':(298,430),'S05':(420,506),'S06':(496,642),'S07':(632,708),'S08':(698,800),
    'S09':(800,916),'S10':(906,1066),'S11':(1056,1150),'S12':(1150,1258),'S13':(1248,1322),'S14':(1322,1395),'S15':(1395,1490),
    'S16':(1480,1665),'S17':(1665,1735),'S18':(1735,END)}
sc['shots']=json.dumps(SH)
LENS={'S01':24,'S02':32,'S03':30,'S04':24,'S05':28,'S06':24,'S07':34,'S08':26,'S09':20,'S10':26,'S11':30,'S12':16,'S13':20,'S14':32,
      'S15':24,'S16':20,'S17':40,'S18':28}
FSTOP={'S03':1.6,'S15':1.8}   # rule 419 prop macros (tag, plaque): shallow focus, no faces in frame
for n in SH: cam(n,LENS[n],FSTOP.get(n,11.0))
def C(n): return L.chr_coll(n)
ALL=[]; COMBOS=[]
INK=flat('inkc',lin((50,28,42)),0.9)
def char_on(inst,kind,shot,loc,rng,face0=None,arms=('arm','arm'),walker=False,scale=1.0):
    if os.environ.get('LDN_SUB') and not os.path.exists(f'/root/cc/tex/{kind}_arm_L.png'): kind='cmdo'; arms=('arm','arm')   # test builds only, while the cast is still generating
    ch=char(inst,kind,shot,loc,rng,face0,arms=arms,walker=walker,scale=scale); ALL.append(ch); return ch
def drift_faces(ch,f0,f1,pool,seed,step=(20,38)):
    rr=random.Random(seed); f=f0; seq=[]
    while f<f1: seq.append((f,rr.choice(pool))); f+=rr.randint(*step)
    faces(ch,seq)
def hardcut(shot,f):
    for o_ in (L.CAM[shot],L.TGT[shot]):
        for fc in o_.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                if int(round(kp.co[0]))==f-1: kp.interpolation='CONSTANT'
def skydome(n,c,rad,h,img,z0=-20,rep=5):
    bm=bmesh.new(); seg=72; lo=[];hi=[]
    for i in range(seg+1):
        a=2*math.pi*i/seg; lo.append(bm.verts.new((c[0]+rad*math.cos(a),c[1]+rad*math.sin(a),z0))); hi.append(bm.verts.new((c[0]+rad*math.cos(a),c[1]+rad*math.sin(a),z0+h)))
    for i in range(seg): bm.faces.new((lo[i],hi[i],hi[i+1],lo[i+1]))
    me=bpy.data.meshes.new(n); bm.to_mesh(me); bm.free(); uv=me.uv_layers.new()
    for p in me.polygons:
        for li in p.loop_indices:
            v=me.vertices[me.loops[li].vertex_index].co; a=math.atan2(v.y-c[1],v.x-c[0])%(2*math.pi); uv.data[li].uv=(a/(2*math.pi)*rep,(v.z-z0)/h)
    for p in me.polygons:
        us=[uv.data[li].uv[0] for li in p.loop_indices]
        if max(us)-min(us)>rep/2:
            for li in p.loop_indices:
                if uv.data[li].uv[0]<rep/2: uv.data[li].uv=(uv.data[li].uv[0]+rep,uv.data[li].uv[1])
    o=bpy.data.objects.new(n,me); L.C_NOI.objects.link(o); m=card_mat(img,img,emit=1.0); me.materials.append(m); o['fly']=1; o['noink']=1
    m.node_tree.nodes['Image Texture'].extension='REPEAT'
    cb=bmesh.new(); cv=[cb.verts.new((c[0]+rad*math.cos(2*math.pi*i/seg),c[1]+rad*math.sin(2*math.pi*i/seg),z0+h-0.5)) for i in range(seg)]; cb.faces.new(cv)
    cm=bpy.data.meshes.new(n+'_cap'); cb.to_mesh(cm); cb.free(); cu=cm.uv_layers.new()
    for li in range(len(cu.data)): cu.data[li].uv=(0.5,0.985)
    co_=bpy.data.objects.new(n+'_cap',cm); L.C_NOI.objects.link(co_); cm.materials.append(m); co_['fly']=1; co_['noink']=1
    for o2 in (o,co_): o2.visible_diffuse=False; o2.visible_glossy=False; o2.visible_transmission=False; o2.visible_volume_scatter=False; o2.visible_shadow=False
    return o
def skycard(n,loc,face_,w,h,img,coll=None,emit=1.0):
    s_=plane(n,loc,w,h,card_mat(img,img,emit=emit),coll=coll or L.C_NOI,face=face_); s_['fly']=1; s_['noink']=1; s_.visible_shadow=False; return s_
def card(n,loc,w,h,img,rotz=0.0,emit=0.25,coll=None,ink=False):
    o=plane(n,loc,w,h,card_mat(img,img,emit=emit),coll=coll or L.C_NOI,face='-Y'); o.rotation_euler=(0,0,rotz)
    if not ink: o['noink']=1
    return o
def ring(n,cx,cy,a0,b0,a1,b1,z0,z1,m,seg=64,coll=None,ink=False):
    bm=bmesh.new(); inn=[];out=[]
    for i in range(seg):
        t=2*math.pi*i/seg; inn.append(bm.verts.new((cx+a0*math.cos(t),cy+b0*math.sin(t),z0))); out.append(bm.verts.new((cx+a1*math.cos(t),cy+b1*math.sin(t),z1)))
    for i in range(seg): j=(i+1)%seg; bm.faces.new((inn[i],inn[j],out[j],out[i]))
    me=bpy.data.meshes.new(n); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(n,me); (coll or L.C_SET).objects.link(o); me.materials.append(m)
    if not ink: o['noink']=1
    return o
def disc(n,cx,cy,a,b,z,m,seg=64,coll=None):
    bm=bmesh.new(); vs=[bm.verts.new((cx+a*math.cos(2*math.pi*i/seg),cy+b*math.sin(2*math.pi*i/seg),z)) for i in range(seg)]; bm.faces.new(vs)
    me=bpy.data.meshes.new(n); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(n,me); (coll or L.C_SET).objects.link(o); me.materials.append(m); o['noink']=1; return o
def plight(n,loc,energy,col=(1.0,0.8,0.55),size=0.3):
    ld=bpy.data.lights.new(n,'POINT'); ld.energy=energy; ld.color=col; ld.shadow_soft_size=size; lo=bpy.data.objects.new(n,ld); L.C_SET.objects.link(lo); lo.location=loc; return lo
def building(n,x,y,w,h,img,face_='-Y',depth=6.0,emit=0.22,roof=(110,104,100)):
    sgn=1 if face_=='-Y' else -1; yb=y+sgn*depth/2
    box(n+'_blk',(x,yb,h/2),(w,depth,h),flat(n+'_wall',lin((170,160,150)),0.9),bv=0.02)
    o=card(n+'_fac',(x,y-sgn*0.012,h/2),w,h,img,rotz=(0 if face_=='-Y' else math.pi),emit=emit)
    box(n+'_corn',(x,y-sgn*0.12,h+0.12),(w+0.2,0.36,0.24),flat('cornice',lin((206,200,186)),0.8),bv=0.02)
    box(n+'_roof',(x,yb,h+0.32),(w,depth,0.2),flat('roof'+str(roof[0]),lin(roof),0.9),bv=0.02)
    return o
NEEDLE=surf('needlesm','needles',(1.5,1.5)); NEEDLEN=surf('needlesNm','needlesN',(1.5,1.5)); BARK=surf('barkm','bark',(1,1))
def spruce(n,loc,h,needles=None,coll=None,lights=None,seed=0,wr=1.0,t0=0.16):
    """3D spruce: ink-lined trunk + 5 stacked cones (needle texture). Returns its base empty (rotate/move the empty to drag/fell/stand it).
    lights=(material, count) studs the cones with emissive bulbs (the tree-lighting relight)."""
    rr=random.Random(seed); base=empty(n+'_base',loc,coll=coll or L.C_SET); parts=[]
    t=cyl(n+'_trunk',(0,0,max(0.12,t0*0.75)*h),0.035*h*max(wr,0.6),max(0.24,t0*1.5)*h,BARK,v=10,coll=coll); parts.append(t)
    tiers=5
    for k in range(tiers):
        z0=t0*h+k*(0.84-t0)/0.84*0.15*h; r_=0.34*h*wr*(1-k/tiers*0.82); hh=0.3*h*(0.84-t0)/0.68
        o=cyl(f'{n}_c{k}',(0,0,z0+hh/2),r_,hh,needles or NEEDLE,v=18,coll=coll,r2=r_*0.12); parts.append(o)
        if lights:
            m_,cnt=lights
            for j in range(cnt):
                a=rr.uniform(0,2*math.pi); u=rr.uniform(0.15,0.85); rad=r_*(1-u)+r_*0.12*u
                b=sph(f'{n}_lb{k}_{j}',(rad*1.02*math.cos(a),rad*1.02*math.sin(a),z0+hh*u),0.006*h+0.01,m_,coll=coll,seg=6); b['noink']=1; b.visible_shadow=False; parts.append(b)
    for p in parts: p.parent=base
    return base
def falling(prefix,cx,cy,n,f0,f1,seed,w=8,d=4,z=(3.0,6.0),mat=None,size=0.05,coll=None):
    """snowflakes (rule 379 environment life)"""
    rr=random.Random(seed); m_=mat or flat('snowflake',lin((250,250,252)),0.6,emit=0.6)
    for i in range(n):
        x=cx+rr.uniform(-w/2,w/2); y=cy+rr.uniform(-d/2,d/2); z0=rr.uniform(*z); o=plane(f'{prefix}{i}',(x,y,z0),size,size,m_,coll=coll); o['noink']=1; o.visible_shadow=False
        st=f0+rr.randint(-60,0); du=rr.randint(140,220)
        for k in range(0,du+1,4):
            t_=k/du; kloc(o,st+k,(x+0.3*math.sin(t_*6+i),y,z0-(z0-0.05)*t_))
        vis(o,[(max(f0,st),min(f1,st+du))])
def glowmat(n,rgb,strength,alpha=None):
    m=bpy.data.materials.new(n); N_,L_=L.nodes(m); p=N_['Principled BSDF']; p.inputs['Base Color'].default_value=(*lin(rgb),1); p.inputs['Emission Color'].default_value=(*lin(rgb),1)
    p.inputs['Emission Strength'].default_value=strength
    if alpha is not None:
        p.inputs['Alpha'].default_value=alpha; m.blend_method='BLEND' if hasattr(m,'blend_method') else None
    return m
# ======================= world: per-shot sky light (hard cuts or dissolves on changes) =======================
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; BG=w.node_tree.nodes['Background']
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(55),0,math.radians(35))); SUN=bpy.context.object; SUN.name='sun'; SUN.data.angle=math.radians(3)
# (frame, sun energy, sun colour, world colour, world strength): night blackout, night hotel/square, snow day, sea day, dusk, lit night
MOODS={'night':(0.8,(0.62,0.7,1.0),(44,52,92),0.6),'snow':(1.2,(0.92,0.95,1.0),(186,196,214),0.9),'sea':(4.4,(1.0,0.93,0.82),(160,196,226),1.0),
       'dusk':(0.9,(0.95,0.72,0.8),(84,84,140),0.55),'room':(0.0,(1,1,1),(90,70,58),0.45),'grey':(2.0,(0.96,0.96,1.0),(170,178,192),0.85)}
MOODSEQ=[(0,'night'),(698,'snow'),(800,'dusk'),(906,'snow'),(1150,'sea'),(1248,'grey'),(1322,'room'),(1395,'grey'),(1480,'dusk'),(1735,'night')]
def moods():
    for f,k in MOODSEQ:
        e,c_,wc,ws=MOODS[k]; SUN.data.energy=e; SUN.data.color=c_; SUN.data.keyframe_insert('energy',frame=f); SUN.data.keyframe_insert('color',frame=f)
        BG.inputs['Color'].default_value=(*lin(wc),1); BG.inputs['Strength'].default_value=ws
        BG.inputs['Color'].keyframe_insert('default_value',frame=f); BG.inputs['Strength'].keyframe_insert('default_value',frame=f)
    for ad in (SUN.data.animation_data,w.node_tree.animation_data):
        for fc in ad.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
moods()
# NOTE dissolve overlaps (S07/S08 698-708, S09/S10 906-916, S12/S13 1248-1258, S15/S16 1480-1490): each shot renders on its own and post blends;
# post renders the overlap frames of the OUTGOING shot with its own mood (post_ldn reads MOODSEQ per shot) - see SHOT_MOOD
SHOT_MOOD={'S01':'night','S02':'night','S03':'night','S04':'night','S05':'night','S06':'night','S07':'night','S08':'snow','S09':'dusk','S10':'snow','S11':'snow',
           'S12':'sea','S13':'grey','S14':'room','S15':'grey','S16':'dusk','S17':'dusk','S18':'night'}
sc['shot_mood']=json.dumps(SHOT_MOOD); sc['moods']=json.dumps(MOODS)
# ======================= SET D: blackout dock 1942 (x=0) =======================
DX=0
BOARDS=surf('dockb','dockboards',(2,2)); WAT=surf('watd','water_dock',(6,6),rough=0.06)   # rule 420 reflective hero surface: night harbour water, roughness 0.06
box('D_dock',(DX,-2,-0.1),(40,9,0.2),BOARDS,bv=0); bpy.data.objects['D_dock']['noink']=1
box('D_edge',(DX,2.45,-0.05),(40,0.3,0.3),flat('dockedge',lin((70,56,44)),0.8),bv=0.02)
for i in range(14): cyl(f'D_pile{i}',(DX-19+i*3,2.65,-0.6),0.14,1.6,flat('pile',lin((60,48,40)),0.8),v=10)
wat=plane('D_water',(DX,30,-0.7),120,56,WAT,horiz=True); wat['noink']=1
# fishing boat moored (the commando's boat), hull + cabin + mast
HULL=flat('hull',lin((60,70,84)),0.7); box('D_hull',(DX+2.5,4.6,-0.25),(6.0,2.2,1.3),HULL,bv=0.25); box('D_cabin',(DX+3.6,4.6,0.85),(1.8,1.6,1.3),flat('cabin',lin((196,190,170)),0.8),bv=0.05)
box('D_deck',(DX+2.5,4.6,0.42),(5.8,2.0,0.06),BOARDS,bv=0.01); cyl('D_mast',(DX+1.2,4.6,2.6),0.07,4.6,flat('mast',lin((110,84,60)),0.8),v=8)
box('D_stripe',(DX+2.5,3.48,0.1),(6.0,0.02,0.18),flat('stripe',lin((170,40,40)),0.8),bv=0)
# warehouses behind (blacked-out), crates, bollards, a hooded blackout lamp
for i,x in enumerate([-14,-7,7,14]): building(f'D_w{i}',DX+x,-7.0,7.0,7.5,'facLN%d'%(i%4),face_='+Y',emit=0.18)
building('D_wh',DX,-7.0,7.0,7.5,'warehouse',face_='+Y',emit=0.22)
CRATE=flat('crate',lin((140,104,66)),0.85)
for i,(x,y,s_) in enumerate([(-3.6,-3.4,0.8),(-2.9,-3.6,0.6),(-3.3,-3.2,0.5),(5.4,-3.0,0.9),(6.2,-3.4,0.7)]): box(f'D_crate{i}',(DX+x,y,s_/2),(s_,s_,s_),CRATE,bv=0.03)
for i,x in enumerate([-6,-1,4,9]): cyl(f'D_boll{i}',(DX+x,1.9,0.25),0.16,0.5,flat('iron',lin((40,44,48)),0.6),v=12)
IRON=flat('iron',lin((40,44,48)),0.6)
cyl('D_lpost',(DX+2.6,-3.4,1.6),0.06,3.2,IRON,v=10); box('D_lhood',(DX+2.6,-3.4,3.25),(0.5,0.5,0.14),IRON,bv=0.02)
sph('D_lbulb',(DX+2.6,-3.4,3.1),0.1,flat('blkbulb',lin((150,170,255)),0.3,emit=4.0))   # blue-shaded blackout lamp
plight('D_lampL',(DX+2.6,-3.0,2.9),160,(0.7,0.78,1.0),0.4); plight('D_moon',(DX+6,-1,7),500,(0.75,0.82,1.0),2.0); plight('D_fill',(DX-2,-6.5,4),420,(0.72,0.8,1.0),2.5)
skydome('D_sky',(DX,0),120,90,'sky_blackout',z0=-10,rep=3)
# searchlight beams: thin emissive cones from beyond the warehouses sweeping the sky (hook light)
BEAM=bpy.data.materials.new('beam'); Nb,Lb=L.nodes(BEAM); pb=Nb['Principled BSDF']; Nb.remove(pb); out=Nb['Material Output']
em=Nb.new('ShaderNodeEmission'); em.inputs['Color'].default_value=(*lin((230,236,255)),1); em.inputs['Strength'].default_value=1.4
tr=Nb.new('ShaderNodeBsdfTransparent'); mx=Nb.new('ShaderNodeMixShader'); mx.inputs['Fac'].default_value=0.22
Lb.new(tr.outputs[0],mx.inputs[1]); Lb.new(em.outputs[0],mx.inputs[2]); Lb.new(mx.outputs[0],out.inputs['Surface'])
for i,(x,y,a0,a1) in enumerate([(-10,-16,-25,20),(9,-18,30,-15),(0,30,-10,25)]):
    pv=empty(f'D_beam{i}',(DX+x,y,0),coll=L.C_SET)
    bo=cyl(f'D_beamc{i}',(0,0,30),0.15,60,BEAM,v=16,r2=2.2); bo.parent=pv; bo['noink']=1; bo.visible_shadow=False; bo['fly']=1
    for f,a in ((0,a0),(END,a1)):
        pv.rotation_euler=(math.radians(a*0.5),math.radians(a),0); pv.keyframe_insert('rotation_euler',frame=f)
# the two spruces: one he carries (parented to him), one tied up on the deck
TAGT=card('D_tag',(0,0,0),0.16,0.1,'tag_king',emit=0.35)
# ======================= SET H: hotel front at night (x=300) =======================
HX=300; PAVN=surf('pavN','paving',(2.5,2.5))
box('H_walk',(HX,0,0.06),(40,8,0.12),PAVN,bv=0.01); bpy.data.objects['H_walk']['noink']=1
box('H_road',(HX,-7,-0.05),(40,6,0.1),flat('roadN',lin((44,44,50)),0.9),bv=0); bpy.data.objects['H_road']['noink']=1
building('H_hotel',HX,4.2,10.0,12.0,'hotel',emit=0.35)
for i,(x,img) in enumerate([(-10,'facLD0'),(10,'facLD1'),(-20,'facLD2'),(20,'facLD3')]): building(f'H_b{i}',HX+x,4.2,10.0,11.0,img,emit=0.3)
box('H_canopy',(HX,2.6,3.0),(4.2,3.0,0.18),flat('canopy',lin((120,30,40)),0.8),bv=0.03)
for sx in (-1,1): cyl(f'H_cpost{sx}',(HX+sx*1.9,1.3,1.5),0.05,3.0,flat('brass',lin((200,160,80)),0.4,metal=0.6),v=10)
box('H_door',(HX,4.15,1.3),(1.8,0.1,2.6),flat('doorglowH',lin((255,206,130)),0.5,emit=1.2),bv=0.01); bpy.data.objects['H_door']['noink']=1
plight('H_doorL',(HX,3.0,2.2),220,(1.0,0.78,0.5),0.8)
skydome('H_sky',(HX,0),100,80,'sky_blackout',z0=-10,rep=3)
# ======================= SET T: Trafalgar Square (x=600): column, plinth, fountains, gallery across the north side =======================
TX=600; STONE=surf('stonesq','paving',(3,3)); GRAN=flat('granite',lin((150,146,140)),0.85)
box('T_sq',(TX,0,-0.05),(120,90,0.1),STONE,bv=0); bpy.data.objects['T_sq']['noink']=1
COLY=6.0   # Nelson's Column sits behind the tree spot (tree at y=0)
box('T_plinth',(TX,COLY,2.6),(7,7,5.2),GRAN,bv=0.05); box('T_plinth2',(TX,COLY,5.6),(5.2,5.2,0.8),GRAN,bv=0.04)
cyl('T_col',(TX,COLY,26),1.0,40,flat('colstone',lin((176,170,160)),0.85),v=24)
for k in range(10): cyl(f'T_flute{k}',(TX+1.0*math.cos(k*0.628),COLY+1.0*math.sin(k*0.628),26),0.05,40,flat('colsh',lin((150,144,136)),0.85),v=6)
box('T_cap',(TX,COLY,46.3),(3.0,3.0,0.8),flat('bronze',lin((70,84,70)),0.5,metal=0.4),bv=0.06); cyl('T_drum',(TX,COLY,47.3),1.0,1.2,GRAN,v=16)
# the admiral: a simple bronze statue silhouette (coat, one arm, bicorne hat) seen from below
BR=flat('bronze2',lin((60,74,62)),0.5,metal=0.4)
cyl('T_st_body',(TX,COLY,49.3),0.7,2.8,BR,v=16,r2=0.5); sph('T_st_head',(TX,COLY,51.1),0.42,BR); box('T_st_hat',(TX,COLY,51.55),(1.4,0.36,0.34),BR,bv=0.12)
box('T_st_sword',(TX+0.75,COLY-0.1,48.6),(0.1,0.1,1.8),BR,bv=0.02)
for sx in (-1,1):
    ring(f'T_fount{sx}',TX+sx*14,14,5.0,3.4,5.4,3.8,0.0,0.7,GRAN,ink=True); disc(f'T_fwater{sx}',TX+sx*14,14,5.0,3.4,0.55,surf('fwat','water_dock',(3,3),rough=0.05))
GALN=card('T_galN',(TX,46,9),80,20,'gallery_night',emit=0.45); GALD=card('T_galD',(TX,45.9,9),80,20,'gallery_dusk',emit=0.6); GALG=card('T_galG',(TX,45.8,9),80,20,'gallery_day',emit=0.5)
for sx in (-1,1):
    building(f'T_sideN{sx}',TX+sx*44,10,30,14,'facLN%d'%(sx+1),face_='-Y',emit=0.3)
plight('T_moon',(TX-4,-6,9),900,(0.7,0.78,1.0),3.0); plight('T_blkL',(TX-6,-3.5,3.2),160,(0.75,0.82,1.0),0.5)
vis(GALN,[(0,642)]); vis(GALG,[(1248,1322)]); vis(GALD,[(1480,END)])
SKYTN=skydome('T_skyN',(TX,0),140,110,'sky_blackout',z0=-10,rep=3); SKYTG=skydome('T_skyG',(TX,0),139,110,'sky_snow',z0=-10,rep=3); SKYTD=skydome('T_skyD',(TX,0),138,110,'sky_dusk',z0=-10,rep=3)
vis(SKYTN,[(0,642)]); vis(bpy.data.objects['T_skyN_cap'],[(0,642)]); vis(SKYTG,[(1248,1322)]); vis(bpy.data.objects['T_skyG_cap'],[(1248,1322)]); vis(SKYTD,[(1480,END)]); vis(bpy.data.objects['T_skyD_cap'],[(1480,END)])
# 1942 tree (3.2 m, the officers drag it in S06; stands up at 613-626)
T42=spruce('T_t42',(TX-6.0,-1.0,0),3.2,needles=NEEDLEN,seed=42); vis_parts=[c for c in T42.children]
for o_ in vis_parts: vis(o_,[(496,642)])
# today's tree (21 m): bulbs dark until 6 pm (1718), then lit; plus warm lights on the square at the relight
BULB=bpy.data.materials.new('treebulb'); Nl,Ll=L.nodes(BULB); pl=Nl['Principled BSDF']; pl.inputs['Base Color'].default_value=(*lin((250,236,190)),1); pl.inputs['Emission Color'].default_value=(*lin((255,226,150)),1)
for f,e in ((0,0.0),(1717,0.0),(1718,24.0),(END,24.0)):
    pl.inputs['Emission Strength'].default_value=e; pl.inputs['Emission Strength'].keyframe_insert('default_value',frame=f)
for fc in BULB.node_tree.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
T26=spruce('T_t26',(TX,0,0.0),21.0,seed=26,lights=(BULB,26))
for o_ in T26.children: vis(o_,[(1248,1322),(1480,END)])
# the crane that stands it up (S13): yellow mobile crane with a jib and a cable to the tree top
CRY=flat('craney',lin((226,180,40)),0.7)
box('T_crbody',(TX+9,-4,1.4),(6,3,2.4),CRY,bv=0.1); jib=empty('T_jib',(TX+8,-4,2.8),coll=L.C_SET)
jb=box('T_jibarm',(0,0,0),(24,0.6,0.6),CRY,bv=0.05); jb.parent=jib; jb.location=(-12*math.cos(0),0,0)
jib.rotation_euler=(0,math.radians(-50),0)
for o_ in ('T_crbody','T_jibarm'): vis(bpy.data.objects[o_],[(1248,1322)])
for sx in (-1,1):
    for k in range(3): plight(f'T_relight{sx}{k}',(TX+sx*(3+k*2.5),-3-k*1.5,1.5+k*3),0,(1.0,0.78,0.45),1.0)
RL=[o for o in bpy.data.objects if o.name.startswith('T_relight')]
for o_ in RL:
    for f,e in ((0,0),(1717,0),(1718,900),(END,900)): o_.data.energy=e; o_.data.keyframe_insert('energy',frame=f)
    for fc in o_.data.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
# JOLLY CHEERY sign on a post by the tree, plaque on a stone block (S15), crowd card, lamps
SIGN=card('T_sign',(TX-3.6,-6.2,1.5),1.5,0.625,'sign_jolly',emit=0.5,ink=True); cyl('T_signpost',(TX-3.6,-6.15,0.6),0.05,1.2,IRON,v=8)
box('T_plaqueblk',(TX+2.4,-6.0,0.45),(1.4,0.8,0.9),GRAN,bv=0.04)
PLQ=plane('T_plaque',(TX+2.4,-6.415,0.55),0.46,0.285,card_mat('plaque','plaque',emit=0.3),face='-Y'); PLQ['noink']=1
CRW=card('T_crowd',(TX,-19,1.2),24,2.4,'crowd_dusk',emit=0.4); CRW.rotation_euler=(0,0,math.pi); vis(CRW,[(1480,END)])
for i,x in enumerate([-12,-6,6,12]):
    cyl(f'T_lamp{i}',(TX+x,-9,1.7),0.07,3.4,IRON,v=8); sph(f'T_lampg{i}',(TX+x,-9,3.5),0.2,flat('lampglass',lin((255,214,140)),0.3,emit=5.0))
# ======================= SET M: market stall at the edge of the square (x=600, y=-30), facing the tree =======================
MX=TX-5; MY=-22
STALLB=surf('stallbm','stallboard',(1,1))
box('M_back',(MX,MY+1.1,1.4),(3.4,0.12,2.8),STALLB,bv=0.01)
for sx in (-1,1): box(f'M_side{sx}',(MX+sx*1.7,MY+0.3,1.4),(0.12,1.7,2.8),STALLB,bv=0.01)
box('M_counter',(MX,MY-0.55,0.95),(3.4,0.5,0.08),flat('ctr',lin((120,80,50)),0.8),bv=0.01); box('M_ctrfront',(MX,MY-0.78,0.48),(3.4,0.06,0.95),STALLB,bv=0.01)
rf=box('M_roof',(MX,MY+0.2,3.05),(3.9,2.4,0.14),flat('stallroof',lin((60,90,70)),0.8),bv=0.02); rf.rotation_euler=(math.radians(-8),0,0)
for k in range(6): sph(f'M_bulb{k}',(MX-1.5+k*0.6,MY-0.85,2.75),0.05,flat('mbulb',lin((255,214,140)),0.3,emit=8.0))
plight('M_light',(MX,MY-1.4,2.5),160,(1.0,0.8,0.5),0.8)
for k in range(4): box(f'M_gift{k}',(MX+0.05+k*0.32,MY-0.55,1.08),(0.24,0.24,0.2),surf(f'gm{k}',f'gift{k}',(1,1)),bv=0.01)
PW,PH=0.80,1.20; PZ=1.85; PXc=MX+0.65; PYc=MY+1.02
box('poster_frame',(PXc,PYc+0.03,PZ),(PW+0.12,0.04,PH+0.12),flat('pframe',lin((246,236,214)),0.35,emit=0.9),bv=0.01)
pmat=bpy.data.materials.new('poster'); N_,L_=L.nodes(pmat); pp_=N_['Principled BSDF']; it_=N_.new('ShaderNodeTexImage'); it_.image=bpy.data.images.load('/root/cc/poster_2k.png'); it_.interpolation='Cubic'
L_.new(it_.outputs['Color'],pp_.inputs['Base Color']); L_.new(it_.outputs['Color'],pp_.inputs['Emission Color']); pp_.inputs['Emission Strength'].default_value=0.15; pp_.inputs['Roughness'].default_value=1.0; pp_.inputs['Specular IOR Level'].default_value=0.0
poster=plane('poster',(PXc,PYc-0.005,PZ),PW,PH,pmat,coll=L.C_NOI,face='-Y'); poster['noink']=1
# ======================= SET O: Oslo street 1945, snow (x=1000) =======================
OX=1000; SNOW=surf('snowm','snow',(3,3))
box('O_street',(OX,0,-0.05),(60,30,0.1),SNOW,bv=0); bpy.data.objects['O_street']['noink']=1
for i,x in enumerate([-15,-9,-3,3,9,15]): building(f'O_b{i}',OX+x,5.0,6.0,10.0,f'facO{i%3}',emit=0.25,roof=(60,60,70))
card('O_banner',(OX,4.6,6.2),4.0,2.5,'sign_1945',emit=0.5,ink=True)
for sx in (-1,1): cyl(f'O_flagpole{sx}',(OX+sx*5,3.5,3.5),0.05,7,IRON,v=8)
for sx,(c1,c2) in zip((-1,1),[((186,12,47),(0,32,91)),((186,12,47),(0,32,91))]):   # Norwegian flags (red field, white-edged blue cross)
    fl=box(f'O_flag{sx}',(OX+sx*5+0.75,3.5,6.4),(1.4,0.02,0.95),flat('nflag',lin(c1),0.8),bv=0)
    box(f'O_flagw{sx}',(OX+sx*5+0.6,3.49,6.4),(0.26,0.02,0.95),flat('white',lin((246,246,246)),0.8),bv=0); box(f'O_flagwh{sx}',(OX+sx*5+0.75,3.49,6.4),(1.4,0.02,0.26),flat('white',lin((246,246,246)),0.8),bv=0)
    box(f'O_flagb{sx}',(OX+sx*5+0.6,3.48,6.4),(0.13,0.02,0.95),flat('nblue',lin(c2),0.8),bv=0); box(f'O_flagbh{sx}',(OX+sx*5+0.75,3.48,6.4),(1.4,0.02,0.13),flat('nblue',lin(c2),0.8),bv=0)
skydome('O_sky',(OX,0),100,80,'sky_snow',z0=-10,rep=3)
# ======================= SET Y: the year row of spruces (x=1300): one tree a year, a sign under each, receding to the horizon =======================
YX=1300
box('Y_snow',(YX+60,0,-0.05),(200,40,0.1),SNOW,bv=0); bpy.data.objects['Y_snow']['noink']=1
YEARS=[1947,1948,1949,1950,1960,1970,1980,1990,2000,2010,2020,2026]
for i,yr in enumerate(YEARS):
    x=YX+i*9.0; spruce(f'Y_t{i}',(x,3.0,0),7.5+0.12*i,seed=100+i)
    card(f'Y_sign{i}',(x,0.2,1.3),2.6,1.46,f'yr{yr}',emit=0.5,ink=True); cyl(f'Y_sp{i}',(x,0.25,0.3),0.05,0.6,IRON,v=6)
skydome('Y_sky',(YX+50,0),160,110,'sky_dusk',z0=-10,rep=3)
# the portal wall at the end of the row: a dense spruce the camera flies into (needle occluder wipe -> S10)
spruce('Y_portal',(YX+12*9.0+4,1.6,0),9.0,seed=199)
# ======================= SET W: Norwegian woods in snow (x=1600) =======================
WX=1600
box('W_snow',(WX,0,-0.05),(80,60,0.1),SNOW,bv=0); bpy.data.objects['W_snow']['noink']=1
for i in range(26):
    x=WX+R.uniform(-22,22); y=R.uniform(4,26)
    if abs(x-WX)<3 and y<8: continue
    spruce(f'W_bg{i}',(x,y,0),R.uniform(6,11),seed=300+i)
for i,(x,y) in enumerate([(-6.5,2.0),(6.0,3.0),(-9.0,5.0),(8.5,6.0)]): spruce(f'W_fg{i}',(WX+x,y,0),R.uniform(5,7),seed=400+i)
WT10=spruce('W_fell',(WX+0.0,1.2,0),8.0,seed=500,wr=0.42,t0=0.26)   # the tree they saw down (falls away from camera 1039-1046)
box('W_stump',(WX,1.2,0.12),(0.5,0.5,0.24),BARK,bv=0.05); vis(bpy.data.objects['W_stump'],[(1040,END)])
SAW=box('W_saw',(WX,1.2,0.55),(1.8,0.02,0.16),flat('sawsteel',lin((190,196,204)),0.3,metal=0.7),bv=0.005)
for sx in (-1,1): cyl(f'W_sawh{sx}',(sx*0.95,0,0.0),0.035,0.36,flat('sawwood',lin((140,96,56)),0.8),v=8).parent=SAW
skydome('W_sky',(WX,0),110,90,'sky_snow',z0=-10,rep=3)
# ======================= SET P: the ship at sea (x=2000), tree lashed on deck =======================
PX=2000; SEA=surf('seam','water_sea',(10,10),rough=0.08)
sea=plane('P_sea',(PX,0,0),400,400,SEA,horiz=True); sea['noink']=1
SHIP=empty('P_ship',(PX,0,0),coll=L.C_SET)
parts=[box('P_hull',(0,0,0.9),(26,6.0,2.6),flat('shiphull',lin((40,52,70)),0.7),bv=0.6),box('P_hullred',(0,0,-0.1),(25.6,5.9,0.6),flat('shipred',lin((160,40,40)),0.8),bv=0.2),
       box('P_deck',(0,0,2.25),(25,5.6,0.1),BOARDS,bv=0.01),box('P_bridge',(7,0,3.6),(5,4.6,2.6),flat('bridge',lin((236,232,220)),0.8),bv=0.08),
       box('P_funnel',(5,0,5.6),(1.6,1.6,2.0),flat('funnel',lin((190,40,40)),0.8),bv=0.1),cyl('P_mast',(-6,0,6.0),0.12,7.6,flat('mast',lin((110,84,60)),0.8),v=8)]
for p_ in parts: p_.parent=SHIP
PT=spruce('P_tree',(0,0,0),13.0,seed=77,wr=0.4); PT.parent=SHIP; PT.location=(-1.5,0.8,2.6); PT.rotation_euler=(0,math.radians(-90),0)   # lying along the deck, top to the stern
for f in range(1140,1270,10):   # gentle pitch and roll on the swell
    SHIP.location=(PX+(f-1150)*0.05,0,0.25*math.sin(f*0.07)); SHIP.rotation_euler=(math.radians(1.5*math.sin(f*0.05)),math.radians(1.2*math.sin(f*0.07+1)),0)
    SHIP.keyframe_insert('location',frame=f); SHIP.keyframe_insert('rotation_euler',frame=f)
skydome('P_sky',(PX,0),220,140,'sky_sea',z0=-10,rep=3)
# ======================= SET R: the lamp-lit room with the drawer of forgotten gifts (x=2400) =======================
RX=2400; WR=surf('wallr','wall_room',(2,2)); FR=surf('floorr','floor_room',(2,2)); DW=flat('dwood',lin((104,70,46)),0.8)
box('R_floor',(RX,0,-0.05),(8,8,0.1),FR,bv=0); bpy.data.objects['R_floor']['noink']=1
box('R_back',(RX,2.6,1.75),(8,0.2,3.5),WR,bv=0); box('R_left',(RX-3.5,0,1.75),(0.2,8,3.5),WR,bv=0)
box('R_dresser',(RX,1.9,0.55),(1.8,0.9,1.1),DW,bv=0.03); box('R_top',(RX,1.9,1.12),(1.9,0.95,0.05),DW,bv=0.01)
DRW=empty('R_drawer',(RX,1.9,0.72),coll=L.C_SET)
for p_ in [box('R_dfront',(0,-0.47,0),(1.6,0.04,0.3),flat('dfront',lin((130,88,56)),0.8),bv=0.01),box('R_dbase',(0,-0.05,-0.13),(1.6,0.8,0.03),DW,bv=0.0),
           box('R_dsideL',(-0.78,-0.05,0),(0.03,0.8,0.28),DW,bv=0.0),box('R_dsideR',(0.78,-0.05,0),(0.03,0.8,0.28),DW,bv=0.0),sph('R_knob',(0,-0.51,0),0.035,flat('brass',lin((200,160,80)),0.4,metal=0.6))]: p_.parent=DRW
for k,(x,y) in enumerate([(-0.5,-0.15),(-0.1,0.1),(0.3,-0.2),(0.55,0.15)]):
    g=box(f'R_g{k}',(x,y,-0.03),(0.3,0.26,0.18),surf(f'gm{k}',f'gift{k}',(1,1)),bv=0.01); g.parent=DRW
kloc(DRW,1322,(RX,1.9,0.72)); kloc(DRW,1352,(RX,1.2,0.72)); kloc(DRW,1395,(RX,1.2,0.72))
cyl('R_lamp',(RX+0.7,2.0,1.4),0.04,0.5,IRON,v=8); cyl('R_shade',(RX+0.7,2.0,1.72),0.24,0.26,flat('shade',lin((240,200,130)),0.6,emit=1.6),v=16,r2=0.12)
plight('R_lampL',(RX+0.7,1.7,1.6),160,(1.0,0.76,0.45),0.2); plight('R_fill',(RX-0.6,0.2,2.4),90,(1.0,0.82,0.6),1.0)
card('R_frame',(RX-0.6,2.49,2.0),0.6,0.45,'book1',emit=0.2,ink=True)
# ======================= CAST + CAMERAS =======================
def S(n): return SH[n]
SPEED={'st':0.096/10,'nm':0.140/8,'br':0.186/6}
WALKS=[]
def walk_move(ch,f,name,side,face_,axis='x',dirv=None):
    WALKS.append((ch,f,name,side,face_,axis,dirv)); combo(ch,f,name,side=side,face=face_)
    st=L.MO.COMBOS[name]['walk_style']; ev=[e for e in L.MO.COMBOS[name]['events'] if e['ch']=='legs']; a,b=f+ev[0]['at'],f+ev[-1]['at']
    r=ch['root']; p0=tuple(r.location); d=SPEED[st]*(b-a)*L.HR   # ldn: taller legs, longer strides (rule 412 / 360)
    if dirv: p1=(p0[0]+dirv[0]*d,p0[1]+dirv[1]*d,p0[2])
    elif axis=='x': p1=(p0[0]+side*d,p0[1],p0[2])
    else: p1=(p0[0],p0[1]-d,p0[2])
    kloc(r,a,p0); kloc(r,b,p1)
    for fc in r.animation_data.action.fcurves:
        if fc.data_path=='location':
            for kp in fc.keyframe_points:
                if kp.co[0] in (a,b): kp.interpolation='LINEAR'
    r.location=p1; return f+max(e['at'] for e in L.MO.COMBOS[name]['events'])
def walk_far(ch,f0,f1,name,side,face_,axis='x',dirv=None):
    f=f0
    while f+60<=f1: f=walk_move(ch,f,name,side,face_,axis,dirv)+1
    return f
def rootpos(ch,f):
    r=ch['root']; ad=r.animation_data
    if not(ad and ad.action): return tuple(r.location)
    v=list(r.location)
    for fc in ad.action.fcurves:
        if fc.data_path=='location': v[fc.array_index]=fc.evaluate(f)
    return tuple(v)
def path(n,keys): L.path(n,keys)
# ---- S01 (0-166): HOOK. Crane dive out of the searchlight sky down to the blacked-out dock; the commando steps off his boat with a spruce ----
s='S01'; r=S(s)
cm=char_on('S01_cmdo','cmdo',s,(DX+0.6,1.2,0),r,'determined',arms=('arm','arm'))
CT=spruce('S01_tree',(0,0,0),2.2,seed=11,coll=C(s)); CT.parent=cm['root']; CT.location=(0.62,0.06,0.0)   # carried upright beside him, held by the trunk
spruce('D_deck_tree',(DX+1.8,4.4,0.45),2.2,seed=12)   # the second tree, still on the deck
for o_ in bpy.data.objects['D_deck_tree_base'].children: o_.rotation_euler=(0,0,0)
bpy.data.objects['D_deck_tree_base'].rotation_euler=(0,math.radians(-80),0)
arm(cm,1,0,-24); arm(cm,-1,0,-6)
faces(cm,[(0,'determined'),(90,'happy'),(130,'proud')]); turn(cm,96,'happy',0,-1); turn(cm,128,'proud',-1,0)
walk_far(cm,60,166,'walk',-1,'determined')
COMBOS.append((cm,140,'glance_shift',1,'proud'))
path(s,[(0,(DX+1.5,-1.0,19),(DX+0.6,1.6,0)),(20,(DX+1.6,-2.8,7.5),(DX+0.5,1.2,0.8)),(40,(DX+1.2,-2.6,1.8),(DX+0.4,1.2,1.2)),(166,(DX-0.5,-1.9,1.55),(DX-0.8,1.2,1.15))])   # rule 416 crane dive, peak ~40 px/f by 1.3 s
# ---- S02 (156-266): he ties a gift tag on the trunk: "one tree was a gift for him" ----
s='S02'; r=S(s)
c2=char_on('S02_cmdo','cmdo',s,(DX-1.2,1.0,0),r,'happy',arms=('arm','arm_tag'))
T2=spruce('S02_tree',(DX-0.45,1.15,0),2.2,seed=11,coll=C(s))
faces(c2,[(156,'happy'),(200,'determined'),(240,'proud'),(256,'grin')]); look(c2,156,'happy',1)
arm(c2,1,156,30); arm(c2,1,205,44); arm(c2,1,232,20); arm(c2,-1,156,-6)
COMBOS.append((c2,246,'tilt_talk',-1,'proud'))
path(s,[(156,(DX-0.6,-2.8,1.45),(DX-0.85,1.1,1.25)),(266,(DX-0.75,-2.2,1.4),(DX-0.85,1.1,1.2))])
# ---- S03 (258-306): MACRO insert (rule 419): the tag on the branch, "TIL KONGEN / God Jul!" ----
s='S03'; r=S(s)
spruce('S03_tree',(DX+20,1.15,0),2.2,seed=11,coll=C(s))
tg=card('S03_tag',(DX+20,0.6,1.05),0.32,0.2,'tag_king',emit=0.45,coll=C(s)); tg.rotation_euler=(0,math.radians(-6),0)
for f,a_ in ((258,-6),(272,4),(286,-3),(306,2)): krot(tg,f,(0,math.radians(a_),0))
cyl('S03_string',(DX+19.85,0.62,1.2),0.004,0.2,flat('string',lin((150,30,40)),0.8),v=6,coll=C(s))
path(s,[(258,(DX+20.04,-0.08,1.08),(DX+20,0.6,1.05)),(306,(DX+20.0,0.04,1.06),(DX+20,0.6,1.05))])   # 0.6 m: prop macro, set blurred behind
# ---- S04 (298-430): the dock workers laugh; dockA says the quote (lipsync only on the quoted words) ----
s='S04'; r=S(s)
dA=char_on('S04_dockA','dockA',s,(DX-2.6,-2.0,0),r,'laugh'); dB=char_on('S04_dockB','dockB',s,(DX-3.5,-1.3,0),r,'grin')
c4=char_on('S04_cmdo','cmdo',s,(DX-1.0,-1.2,0),r,'happy'); T4=spruce('S04_tree',(DX-0.35,-1.1,0),2.2,seed=11,coll=C(s))
arm(c4,1,298,-24)
faces(c4,[(298,'happy'),(352,'neutral'),(380,'annoyed'),(414,'deadpan')]); turn(c4,330,'neutral',0,-2)
faces(dA,[(298,'smug'),(330,'laugh'),(358,'smug_grin')]); faces(dB,[(298,'grin'),(340,'laugh'),(400,'cry_laugh')])
lipsync(dA,WT,360,414,shapes=('talkA','talkB','talkC','talkD'))
look(dA,298,'smug',2); look(dB,298,'grin',2)
COMBOS+=[(dB,318,'laugh_lean_back',1,'laugh'),(dA,416,'laugh_bob',1,'laugh'),(c4,384,'cross_arms_huff',-1,'annoyed')]
path(s,[(298,(DX-1.95,-6.6,1.5),(DX-1.95,-1.5,1.15)),(430,(DX-2.0,-6.1,1.45),(DX-2.0,-1.5,1.15))])
# ---- S05 (420-506): "after a fancy dinner at the Savoy": two navy officers step out of a hotel under its canopy ----
s='S05'; r=S(s)
oA=char_on('S05_offA','offA',s,(HX-0.5,2.8,0.12),r,'happy'); oB=char_on('S05_offB','offB',s,(HX+0.4,3.2,0.12),r,'grin')
faces(oA,[(420,'happy'),(470,'grin')]); faces(oB,[(420,'grin'),(456,'smug'),(484,'manic_grin')])
walk_far(oA,428,506,'walk_toward',1,'happy',dirv=(0,-1)); walk_far(oB,434,506,'walk_toward',1,'grin',dirv=(0,-1))
COMBOS.append((oB,488,'turn_and_point',-1,'manic_grin'))
path(s,[(420,(HX+0.3,-3.6,1.6),(HX,2.6,2.2)),(506,(HX+0.1,-2.6,1.45),(HX,1.2,1.3))])
# ---- S06 (496-642): Trafalgar Square, blackout 1942: they drag the other tree in and stand it up (613-626) ----
s='S06'; r=S(s)
o6a=char_on('S06_offA','offA',s,(TX-5.0,-1.4,0),r,'determined'); o6b=char_on('S06_offB','offB',s,(TX-3.8,-1.2,0),r,'grin')
fA=walk_far(o6a,500,604,'walk_brisk',1,'determined'); fB=walk_far(o6b,504,604,'walk_brisk',1,'grin')
for ch_ in (o6a,o6b): arm(ch_,-1,500,-62); arm(ch_,-1,604,-30)   # trailing hands hold the trunk behind them
T42.rotation_euler=(0,math.radians(-88),0)
for f in range(496,606,4):
    pa,pb=rootpos(o6a,f),rootpos(o6b,f); kloc(T42,f,((pa[0]+pb[0])/2-0.55,(pa[1]+pb[1])/2+0.35,0.25))
for f,a_ in ((604,-88),(612,-88),(618,-40),(623,6),(627,-3),(632,0)): krot(T42,f,(0,math.radians(a_),0))   # stood up with a small overshoot
pe=rootpos(o6a,604); kloc(T42,612,((pe[0]+rootpos(o6b,604)[0])/2-0.55,pe[1]+0.75,0.25)); kloc(T42,618,((pe[0]+rootpos(o6b,604)[0])/2+0.4,pe[1]+1.3,0.0))
faces(o6a,[(612,'look_up'),(628,'proud')]); faces(o6b,[(612,'look_up'),(628,'laugh')])
COMBOS+=[(o6a,628,'victory_up',1,'proud'),(o6b,630,'clap',-1,'laugh')]
path(s,[(496,(TX-6.0,-5.0,2.2),(TX-4.6,-0.9,1.3)),(560,(TX-3.9,-4.8,1.9),(TX-2.9,-0.9,1.3)),(604,(TX-2.9,-4.6,1.7),(TX-2.5,-0.4,1.5)),(642,(TX-2.8,-4.8,1.4),(TX-2.4,0.0,2.1))])
# ---- S07 (632-708): offB puts on shades (approved cool_shades face); the spy-novel covers pop up beside him ----
s='S07'; r=S(s)
o7=char_on('S07_offB','offB',s,(TX-2.2,-1.2,0),r,'smug')
faces(o7,[(632,'smug'),(652,'cool_shades'),(690,'cool_shades')]); look(o7,632,'smug',1)
COMBOS.append((o7,646,'tilt_talk',1,'cool_shades'))
for k in range(3):
    b=card(f'S07_book{k}',(TX-1.42+k*0.02,-1.4-k*0.05,1.55-k*0.36),0.5,0.72,f'book{k}',emit=0.4,coll=C(s),ink=True); b.rotation_euler=(0,math.radians(-6+k*7),0)
    f0=668+k*6
    for f,s_ in ((632,0.001),(f0,0.001),(f0+3,1.15),(f0+5,0.95),(f0+7,1.0)): kscale(b,f,(s_,s_,s_))
path(s,[(632,(TX-1.75,-4.0,1.5),(TX-1.8,-1.2,1.35)),(708,(TX-1.75,-3.5,1.45),(TX-1.75,-1.2,1.35))])
# ---- S08 (698-800): "When the war ended Oslo didn't forget": snowy Oslo street, FRED! 1945, people cheer ----
s='S08'; r=S(s)
O8=[]
for i,(k,(x,y)) in enumerate(zip(['kidA','visW','visM','kidB'],[(-1.6,0.6),(-0.4,1.6),(0.9,0.9),(2.0,1.8)])):
    a_=char_on(f'S08_{k}',k,s,(OX+max(x,-2.1),y,0),r,'happy'); O8.append(a_); faces(a_,[(698,'happy'),(730+i*4,'laugh')])
    COMBOS.append((a_,722+i*7,['victory_up','wave_hello','clap','victory_up','wave_hello'][i],1 if i%2 else -1,'laugh'))
falling('S08_snow',OX,0,70,698,800,8,w=10,d=6,coll=C(s))
path(s,[(698,(OX+0.4,-6.5,1.5),(OX,2,2.0)),(800,(OX+0.1,-5.6,1.8),(OX,4.6,3.3))])
# ---- S09 (800-916): "since 1947 they've sent London a giant spruce every single year": fast crane fly-along the year row; ends diving into needles ----
s='S09'; r=S(s)
path(s,[(800,(YX-6,-6,2.0),(YX,1.5,2.5)),(830,(YX+14,-5.0,3.2),(YX+22,1.5,3.0)),(872,(YX+58,-4.5,3.6),(YX+70,1.5,3.4)),(898,(YX+96,-3.0,3.2),(YX+112,1.6,3.0)),(916,(YX+109,-0.4,3.2),(YX+112,1.6,3.2))])
# ---- S10 (906-1066): Oslo's mayor and London's Lord Mayor saw one down together; it falls away 1039-1046 ----
s='S10'; r=S(s)
my=char_on('S10_mayor','mayor',s,(WX-1.2,1.0,0),r,'determined'); lm=char_on('S10_lordm','lordm',s,(WX+1.2,1.0,0),r,'determined')
faces(my,[(906,'determined'),(990,'grin'),(1040,'shock'),(1050,'laugh')]); faces(lm,[(906,'determined'),(1000,'happy'),(1040,'shock'),(1052,'laugh')])
for f in range(948,1036,12):   # the saw strokes, arms follow
    kloc(SAW,f,(WX-0.22,1.2,0.55)); kloc(SAW,f+6,(WX+0.22,1.2,0.55))
    arm(my,1,f,24); arm(my,1,f+6,8); arm(lm,-1,f,8); arm(lm,-1,f+6,24)
kloc(SAW,1036,(WX,1.2,0.55)); vis(SAW,[(906,1048)])
for o_ in [SAW]+list(SAW.children): vis(o_,[(906,1048)])
for f,a_ in ((1038,0),(1041,-12),(1044,-45),(1047,-88),(1050,-84),(1053,-88)): krot(WT10,f,(math.radians(a_),0,0))
COMBOS+=[(my,1046,'startle_recoil',-1,'shock'),(lm,1047,'startle_recoil',1,'shock')]
falling('S10_snow',WX,0,60,906,1066,10,w=8,d=5,coll=C(s))
path(s,[(906,(WX-1.2,-1.0,5.0),(WX,3,3.5)),(926,(WX-2.2,-3.2,1.8),(WX,1.0,1.3)),(1000,(WX-2.1,-3.3,1.75),(WX,1.0,1.3)),(1066,(WX-3.6,-4.6,2.8),(WX+0.6,3.0,1.8))])
# ---- S11 (1056-1150): "This year local kids even sang carols while they sawed" ----
s='S11'; r=S(s)
kA=char_on('S11_kidA','kidA',s,(WX-0.6,-3.2,0),r,'happy',arms=('arm','arm_songbook')); kB=char_on('S11_kidB','kidB',s,(WX+0.5,-2.7,0),r,'happy',arms=('arm_songbook','arm'))
arm(kA,1,1056,24); arm(kB,-1,1056,24)
for ch_,sd in ((kA,0),(kB,7)):
    seq=[]; f=1058+sd
    while f<1150: seq+=[(f,'open_smile'),(f+9,'happy'),(f+15,'laugh')]; f+=24
    faces(ch_,seq); bob(ch_,list(range(1064+sd,1146,24)),3)
falling('S11_snow',WX,-1.5,40,1056,1150,11,w=5,d=3,coll=C(s))
path(s,[(1056,(WX-0.4,-6.6,1.3),(WX-0.2,-2.9,1.1)),(1150,(WX-0.3,-6.0,1.25),(WX-0.2,-2.9,1.1))])
# ---- S12 (1150-1258): "Then it sails across the sea": aerial swing round the ship, tree on deck ----
s='S12'; r=S(s)
path(s,[(1150,(PX-26,-20,12),(PX,0,3)),(1200,(PX-6,-23,7),(PX+3,0,3.5)),(1258,(PX+14,-19,6),(PX+6,0,3.5))])
hardcut(s,1150)
# ---- S13 (1248-1322): "and London stands it up right under Nelson, who still gets to look down on it": crane lifts it; tilt up to the statue ----
s='S13'; r=S(s)
T26.rotation_euler=(0,0,0)
for f,a_ in ((1248,-62),(1262,-40),(1278,-12),(1290,4),(1296,0)): krot(T26,f,(0,math.radians(a_),0))
for f,a_ in ((1248,-30),(1296,-50)): krot(jib,f,(0,math.radians(a_),0))
path(s,[(1248,(TX-14,-30,3.0),(TX,0,9)),(1288,(TX-10,-28,4.0),(TX,2,20)),(1322,(TX-6,-24,6.0),(TX,COLY,50))])   # fast tilt up the column at the end (rule 391 vertical reveal)
# ---- S14 (1322-1395): "Most thank-you gifts end up forgotten in a drawer": lamp-lit room, the drawer slides open on dusty gifts ----
s='S14'; r=S(s)
path(s,[(1322,(RX+0.3,-1.1,1.9),(RX,1.3,0.8)),(1395,(RX+0.08,0.1,1.62),(RX,1.12,0.66))])
# ---- S15 (1395-1490): MACRO (rule 419): the plaque, "Not this one, its plaque still says thanks" ----
s='S15'; r=S(s)
path(s,[(1395,(TX+2.43,-7.12,0.72),(TX+2.4,-6.42,0.55)),(1490,(TX+2.4,-7.04,0.7),(TX+2.4,-6.42,0.55))])
# ---- S16 (1480-1665): today's tree at dusk: 21 m, JOLLY CHEERY sign, two visitors; double take on "Yes, really" ----
s='S16'; r=S(s)
vW=char_on('S16_visW','visW',s,(TX-2.9,-7.6,0),r,'happy',arms=('arm','arm_phone')); vM=char_on('S16_visM','visM',s,(TX-1.9,-8.3,0),r,'skeptical')
faces(vW,[(1480,'happy'),(1560,'look_up'),(1606,'laugh'),(1640,'grin')]); faces(vM,[(1480,'skeptical'),(1560,'look_up'),(1608,'deadpan'),(1630,'shock'),(1650,'cry_laugh')])
arm(vW,1,1480,60); arm(vW,1,1590,20)
look(vW,1480,'happy',1); look(vM,1480,'skeptical',-1)
COMBOS+=[(vM,1628,'double_take',-1,'shock'),(vW,1612,'point_out_tilt',1,'laugh')]
path(s,[(1480,(TX-3.0,-11.4,1.55),(TX-2.5,-7.6,1.3)),(1508,(TX-3.0,-13.0,1.8),(TX-1.6,-7,4.0)),(1530,(TX-2.6,-15.5,3.0),(TX,0,16)),(1580,(TX-2.7,-12.4,1.9),(TX-2.3,-7.6,2.0)),(1665,(TX-2.5,-11.0,1.5),(TX-2.4,-7.9,1.3))])   # tilt up the 21 m tree on "twenty-one metres" and back down
# ---- S17 (1665-1735): "Its lights go on December third at six": clock 5:59 -> 6:00 (hard cut 1718) and the tree bursts alight ----
s='S17'; r=S(s)
CK=card('S17_clock',(TX+30,-4,2.0),1.0,1.0,'clock559',emit=0.5,coll=C(s),ink=True); CK6=card('S17_clock6',(TX+30,-4.01,2.0),1.0,1.0,'clock600',emit=0.6,coll=C(s),ink=True)
vis(CK,[(1665,1707)]); vis(CK6,[(1708,1717)])
path(s,[(1665,(TX+30,-6.2,2.0),(TX+30,-4,2.0)),(1717,(TX+30,-5.6,2.0),(TX+30,-4,2.0)),(1718,(TX-1,-34,3.0),(TX,0,9)),(1735,(TX-0.8,-30,5.0),(TX,0,12))])
hardcut(s,1718)
# ---- S18 (1735-1866): payoff at the market stall: the vendor shows the poster; push lands on "war" (1841) with the poster whole ----
s='S18'; r=S(s)
vd=char_on('S18_vendor','vendor',s,(MX-0.75,MY-0.2,0),r,'happy',arms=('arm_mug','arm'))
faces(vd,[(1735,'happy'),(1770,'grin'),(1800,'proud'),(1830,'open_smile')])
look(vd,1735,'happy',1)
COMBOS+=[(vd,1764,'turn_and_point',1,'grin')]
path(s,[(1735,(MX+0.9,MY-6.4,1.7),(MX+0.3,MY+0.6,1.6)),(1800,(PXc+0.1,MY-3.6,1.82),(PXc,PYc,1.72)),(1841,(PXc,MY-1.0,PZ),(PXc,PYc,PZ)),(END,(PXc,MY-0.96,PZ),(PXc,PYc,PZ))])
hardcut(s,1735)
# ======================= ground snap =======================
CHRN=set()
def _ground(x,y,f,z0):
    sc.frame_set(f); dg=bpy.context.evaluated_depsgraph_get(); o_=Vector((x,y,z0+1.2))
    for k in range(40):
        ok,loc,nrm,i,ob,m=sc.ray_cast(dg,o_,Vector((0,0,-1)))
        if not ok: return None
        o_=loc+Vector((0,0,-0.001))
        if ob.name in CHRN or ob.name.endswith('_ink') or ob.get('fly') or ob.hide_render or ob.type!='MESH': continue
        if ob.get('noink') and len(ob.data.vertices)<=4 and not ob.name.startswith(('D_','H_','T_','O_','Y_','W_','P_','R_')): continue
        if ob.name.startswith('S') and len(ob.data.vertices)<=4: continue
        if 'snow' in ob.name and len(ob.data.vertices)<=4: continue
        if '_c' in ob.name or 'trunk' in ob.name or ob.name.startswith(('M_counter','W_saw','D_crate','T_plaque','D_hull','D_deck')): continue
        return loc.z
    return None
def snap_all():
    global CHRN
    CHRN=set(o.name for c in bpy.data.collections if c.name.startswith('CHR_') for o in c.all_objects)
    n=0
    for ch in ALL:
        r=ch['root']
        if r.parent: continue
        fcz=None
        if r.animation_data and r.animation_data.action:
            fcz=next((fc for fc in r.animation_data.action.fcurves if fc.data_path=='location' and fc.array_index==2),None)
        if fcz is None:
            g=_ground(r.location.x,r.location.y,ch['rng'][0],r.location.z)
            if g is not None: r.location.z=g; n+=1
            continue
        fx_=[fc for fc in r.animation_data.action.fcurves if fc.data_path=='location' and fc.array_index in (0,1)]
        for kp in fcz.keyframe_points:
            f=kp.co[0]; x=fx_[0].evaluate(f); y=fx_[1].evaluate(f); g=_ground(x,y,int(f),kp.co[1])
            if g is not None: kp.co[1]=g; kp.handle_left[1]=g; kp.handle_right[1]=g; n+=1
    print('SNAPPED',n)
snap_all()
# ======================= gag (rule 430): ONE named gag, noodle arms on the S16 visitor's double take =======================
GAGS=[]
try:
    sys.path.insert(0,'/root/cc/src/gags'); import gags as G
    G.noodle(vM,1600,1662,sides=(-1,1),peak=1.7,deg=48); GAGS.append(('S16_visM','noodle',1600,1662))
except Exception as e: print('GAG_SKIP',e); G=None
COMBOS=[c_ for c_ in COMBOS if not (c_[0] is vM and 1600<=c_[1]<=1662)]   # gags.py: no combo on the same arms inside the gag
faces(vM,[(1600,'shock')])
# ======================= finish, ink, render settings =======================
for c_,f_,k_,sd_,fc_ in COMBOS: combo(c_,f_,k_,side=sd_,face=fc_)
print('COMBOS',len(COMBOS)+len(WALKS),len(set([k for _,_,k,_,_ in COMBOS]+[w_[2] for w_ in WALKS])))
sc['air']=json.dumps(sorted(L.AIR)); sc['gags']=json.dumps(GAGS)
for a in ALL:
    finish(a)
    if G: G.finalize(a)
if G: G.report()
print('hulls',L.ink())
for o_ in bpy.data.objects:
    if o_.type=='LIGHT' and o_.data.type!='SUN': o_.visible_camera=False
L.render_setup(100,8)
sc.cycles.samples=4; sc.cycles.transparent_max_bounces=8; sc.cycles.diffuse_bounces=1; sc.cycles.max_bounces=3
nsh=0
for c_ in bpy.data.collections:
    if not c_.name.startswith('CHR_'): continue
    for o_ in c_.all_objects:
        if o_.type=='MESH' and o_.visible_shadow and not ('_tree' in o_.name or o_.name.startswith(('S03_','S07_book','S17_'))): o_.visible_shadow=False; nsh+=1
print('ONE_SHADOW cards off',nsh)
bpy.ops.wm.save_as_mainfile(filepath='/root/cc/blend/ldn.blend'); print('SCENE_OK all')
