# Amsterdam / Sinterklaas steamboat short (sat-amsterdam, Sat Dec 5 2026): Blender builder.  blender -b --python scene_ams.py -> /root/cc/blend/ams.blend
# Base: Barcelona pipeline (bcn icrzj6 b03bf93: lib.py rig + combos + cast cards + ink + render setup), Cape Cod ocean(), rule 430 gags (gags.py).
# Sets: A 1850 canal street (x 0), A2 modern canal at night (x 3000), B schoolroom (x 300), C 1850 harbour (x 600), E storybook sea (x 900),
#       F night rooftops (x 1200), C2 modern harbour (x 1500), J modern living room + fireplace (x 1800).
import sys, os, math, random, json
sys.path.insert(0,'/root/cc/src')
import bpy, bmesh
from mathutils import Vector, Euler, Matrix
import lib as L
L.BUMP=0.45   # restyle row 8 surface detail (normal-bump on every painted set material)
L.SKIN_LOCK=0.95   # r8 row 19: faces mostly self-lit (lib.card_mat skin lock)
from lib import combo,box,cyl,sph,plane,flat,surf,card_mat,lin,vis,kloc,krot,kscale,empty,cam,char,face,faces,arm,bob,finish,lipsync,turn,look
END=1940
sc=L.init(END); R=random.Random(5)
import gags as G
WORDS=json.load(open('/root/cc/vo/vo_trim.wav.words.json'))
WT=[(w['w'],w['s'],w['e']) for w in WORDS]
SH={'S01':(0,66),'S02':(66,118),'S03':(118,158),'S04':(158,320),'S05':(320,426),'S06':(426,500),'S07':(500,598),'S08':(598,728),
    'S09':(728,815),'S10':(815,961),'S11':(961,1045),'S12':(1045,1120),'S13':(1120,1237),'S14':(1237,1365),'S15':(1365,1490),
    'S16':(1490,1648),'S17':(1648,1801),'S18':(1801,END)}
sc['shots']=json.dumps(SH)
LENS={'S01':24,'S02':32,'S03':50,'S04':26,'S05':30,'S06':40,'S07':28,'S08':30,'S09':28,'S10':24,'S11':32,'S12':30,'S13':28,'S14':32,
      'S15':28,'S16':24,'S17':30,'S18':30}
for n in SH: cam(n,LENS[n],11.0)
L.CAM['S03'].data.dof.aperture_fstop=1.8   # rule 419 macro f/1.4-2.0 on the sketch page (restyle; was 2.8)
NIGHT=[(815,1044),(1648,END)]
def C(n): return L.chr_coll(n)
def S(n): return SH[n]
CI=L.CI
def FZ(kind,f):
    fs=set(x.split('@')[0] for x in CI[kind]['faces'])
    if f in fs: return f
    for alt in ('happy','smile','grin','neutral'):
        if alt in fs: return alt
    return sorted(fs)[0]
PATHS={}
def path(n,keys): PATHS.setdefault(n,[]).extend(keys); L.path(n,keys)
ALL=[]
def char_on(inst,kind,shot,loc,rng,face0=None,arms=('arm','arm'),walker=False,scale=1.0):
    if kind.startswith('kid') and scale==1.0: scale=0.84   # children shorter than adults (Rick kids ~0.8-0.85 of adult height) [INFERRED]
    ch=char(inst,kind,shot,loc,rng,FZ(kind,face0) if face0 else None,arms=arms,walker=walker,scale=scale)
    if scale<1.0:
        _sh=bpy.data.objects.get(inst+'_shadow')
        if _sh: _sh.location.z/=scale   # ams probes: kid scale squeezed the 1.1 mm blob spacing to 0.92 mm (rigcheck SHADOW_OVERLAP)
        ch['root'].scale.y=1.0   # ams probes: kid scale 0.84 squeezed the card depth stack under rigcheck's 1 mm (COPLANAR S16/S18 kidM3); depth keeps adult gaps
    ALL.append(ch); return ch
def fcs(ch,seq): faces(ch,[(f,FZ(ch['kind'],k)) for f,k in seq])
def drift_faces(ch,f0,f1,pool,seed,step=(20,38)):
    rr=random.Random(seed); f=f0; seq=[]
    while f<f1: seq.append((f,rr.choice(pool))); f+=rr.randint(*step)
    fcs(ch,seq)
def onone(o):
    if o.animation_data and o.animation_data.action:
        for fc in o.animation_data.action.fcurves:
            if fc.data_path=='hide_render' or len(fc.keyframe_points)<2: continue
            ks=sorted(int(round(kp.co[0])) for kp in fc.keyframe_points)
            vals=[(f,fc.evaluate(f)) for f in range(ks[0],ks[-1]+1)]
            for f,v in vals: fc.keyframe_points.insert(f,v,options={'FAST'})
            fc.update()
            for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
def hardcut(shot,f):
    for o_ in (L.CAM[shot],L.TGT[shot]):
        for fc in o_.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                if int(round(kp.co[0]))==f-1: kp.interpolation='CONSTANT'
def ease_lin(shot):
    for o_ in (L.CAM[shot],L.TGT[shot]):
        for fc in o_.animation_data.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation='LINEAR'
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
def card(n,loc,w,h,img,rotz=0.0,emit=0.25,coll=None,ink=False,face_='-Y'):
    o=plane(n,loc,w,h,card_mat(img,img,emit=emit),coll=coll or L.C_NOI,face=face_); o.rotation_euler=(0,0,rotz)
    if not ink: o['noink']=1
    return o
def grid(n,cx,cy,w,d,res,hf,m,coll=None,z0=0.0):
    bm=bmesh.new(); nx,ny=res
    vs=[[bm.verts.new((cx-w/2+w*i/(nx-1),cy-d/2+d*j/(ny-1),z0+hf(cx-w/2+w*i/(nx-1),cy-d/2+d*j/(ny-1)))) for i in range(nx)] for j in range(ny)]
    for j in range(ny-1):
        for i in range(nx-1): bm.faces.new((vs[j][i],vs[j][i+1],vs[j+1][i+1],vs[j+1][i]))
    me=bpy.data.meshes.new(n); bm.to_mesh(me); bm.free(); uv=me.uv_layers.new()
    for p in me.polygons:
        for li in p.loop_indices:
            v=me.vertices[me.loops[li].vertex_index].co; uv.data[li].uv=((v.x-cx)/6.0,(v.y-cy)/6.0)
    o=bpy.data.objects.new(n,me); (coll or L.C_SET).objects.link(o); me.materials.append(m); o['noink']=1; return o
def water(n,cx,cy,w,d,img,amp=0.12,speed=0.22,z=0.0,res=70):
    m=card_mat('w_'+img,img,emit=0.35,rough=0.25); m.node_tree.nodes['Image Texture'].extension='REPEAT'
    o=grid(n,cx,cy,w,d,(res,res),lambda x,y:z,m)
    for k,(h,wd,sp) in enumerate([(amp,9.0,speed),(amp*0.6,4.2,speed*1.3)]):
        md=o.modifiers.new(f'wave{k}','WAVE'); md.height=h; md.width=wd; md.speed=sp; md.narrowness=1.2; md.use_normal=False
        md.start_position_x=cx-60+k*90; md.start_position_y=cy-40-k*70; md.time_offset=-200; md.lifetime=0
    o.visible_shadow=False; return o
def plight(n,loc,energy,col=(1.0,0.8,0.55),size=0.3,coll=None):
    ld=bpy.data.lights.new(n,'POINT'); ld.energy=energy; ld.color=col; ld.shadow_soft_size=size; lo=bpy.data.objects.new(n,ld); (coll or L.C_SET).objects.link(lo); lo.location=loc; return lo
def spot(n,loc,rot,energy,col=(1.0,0.92,0.8),size=0.6,ang=60):
    ld=bpy.data.lights.new(n,'SPOT'); ld.energy=energy; ld.color=col; ld.shadow_soft_size=size; ld.spot_size=math.radians(ang); ld.spot_blend=0.25
    lo=bpy.data.objects.new(n,ld); L.C_SET.objects.link(lo); lo.location=loc; lo.rotation_euler=rot; return lo
IRON=flat('iron',lin((52,58,62)),0.6)
def lamp(n,loc,night=True,old=True):
    cyl(n+'_post',(loc[0],loc[1],loc[2]+1.5),0.06,3.0,IRON,v=10); cyl(n+'_base',(loc[0],loc[1],loc[2]+0.2),0.14,0.4,IRON,v=10)
    box(n+'_cage',(loc[0],loc[1],loc[2]+3.2),(0.32,0.32,0.42),flat('lampglass',lin((255,214,140)),0.3,emit=(6.0 if night else 0.5)),bv=0.02)
    cyl(n+'_cap',(loc[0],loc[1],loc[2]+3.5),0.24,0.14,IRON,v=10,r2=0.04)
    if night: plight(n+'_L',(loc[0],loc[1]-0.25,loc[2]+3.05),140,(1.0,0.78,0.5))
def gablehouse(n,x,y,img,face_='-Y',depth=7.0,emit=0.25,w=3.6,h=9.6):
    """painted canal-house front card (gable top is in the card's alpha) + a block behind it lower than the gable shoulders"""
    sgn=1 if face_=='-Y' else -1
    box(n+'_blk',(x,y+sgn*depth/2,3.6),(w-0.02,depth,7.2),flat('hwall',lin((150,96,74)),0.9),bv=0.0)
    box(n+'_roof',(x,y+sgn*(depth/2+0.4),7.4),(w-0.05,depth-0.8,0.4),flat('hroof',lin((70,56,56)),0.9),bv=0.0)
    return card(n+'_fac',(x,y-sgn*0.01,h/2),w,h,img,rotz=(0 if face_=='-Y' else math.pi),emit=emit)
def bollard(n,loc):
    cyl(n,(loc[0],loc[1],loc[2]+0.35),0.16,0.7,flat('bollard',lin((40,40,44)),0.6),v=14,r2=0.12); sph(n+'_t',(loc[0],loc[1],loc[2]+0.72),0.17,flat('bollard',lin((40,40,44)),0.6))
def barrel(n,loc):
    cyl(n,(loc[0],loc[1],loc[2]+0.45),0.32,0.9,flat('barrel',lin((140,96,58)),0.85),v=16)
    for dz in (0.15,0.75): cyl(n+f'_h{dz}',(loc[0],loc[1],loc[2]+dz),0.335,0.06,IRON,v=16)
def crate(n,loc,s=0.6): box(n,(loc[0],loc[1],loc[2]+s/2),(s,s,s),flat('crate',lin((170,128,80)),0.85),bv=0.02)
# ======================= world: per-frame day/night =======================
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; BG=w.node_tree.nodes['Background']
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(55),0,math.radians(-35))); SUN=bpy.context.object; SUN.name='sun'; SUN.data.angle=math.radians(3)
def daynight():
    for f in range(0,END+1):
        night=any(a<=f<=b for a,b in NIGHT); prev=any(a<=f-1<=b for a,b in NIGHT)
        if f==0 or night!=prev:
            # restyle (rule 414 / recipe 2.3 nocturnal indigo-amber rig): moon sun #536180 at 22 deg, world #0e1636 x0.15; warm 2200 K practicals carry the night sets
            SUN.data.energy=1.8 if night else 4.2; SUN.data.color=lin((83,97,128)) if night else (1.0,0.92,0.80)
            SUN.rotation_euler=(math.radians(68 if night else 55),0,math.radians(-35)); SUN.keyframe_insert('rotation_euler',frame=f)
            SUN.data.keyframe_insert('energy',frame=f); SUN.data.keyframe_insert('color',frame=f)
            BG.inputs['Color'].default_value=(*lin((14,22,54) if night else (170,196,222)),1); BG.inputs['Strength'].default_value=0.15 if night else 1.0
            BG.inputs['Color'].keyframe_insert('default_value',frame=f); BG.inputs['Strength'].keyframe_insert('default_value',frame=f)
    for ad in (SUN.data.animation_data,w.node_tree.animation_data,SUN.animation_data):
        for fc in ad.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
daynight()
SETTS=surf('setts','setts',(2,2)); SETTSW=surf('settsW','settsW',(2,2)); QSTONE=surf('quaystone','quaystone',(3,3)); QBRICK=surf('quaybrick','quaybrick',(2,2)); PLANK=surf('quayplank','quayplank',(2,2))
WOOD=flat('wood',lin((150,104,66)),0.8); DWOOD=flat('dwood',lin((104,70,46)),0.8)
# ======================= SET A: 1850 canal street by day (x=0) =======================
def canal_street(X,night=False,suffix=''):
    P='A2_' if night else 'A_'
    water(P+'canal',X,0,90,6.4,'canal',amp=0.04,speed=0.12,z=-0.7,res=60)
    for sy in (-1,1):
        box(P+f'quay{sy}',(X,sy*5.6,-0.05),(90,5.2,0.1),SETTSW if night else SETTS,bv=0); bpy.data.objects[P+f'quay{sy}']['noink']=1
        box(P+f'wall{sy}',(X,sy*3.1,-0.45),(90,0.24,0.9),QBRICK,bv=0)
        box(P+f'edge{sy}',(X,sy*3.1,0.03),(90,0.4,0.08),flat('quayedge',lin((150,146,140)),0.8),bv=0.01)
    imgs=['ch0','ch1','ch2','ch3','ch4','ch5','ch6','ch7']
    for i in range(17):
        x=-29.6+i*3.7
        im=imgs[(i*3)%8] if not (i==9) else 'chshop'
        gablehouse(P+f'hN{i}',X+x,8.2,im+('N' if night else ''),emit=(0.45 if night else 0.25))
        gablehouse(P+f'hS{i}',X+x,-8.2,imgs[(i*5+2)%8]+('N' if night else ''),face_='+Y',emit=(0.45 if night else 0.25))
    # bridge with a low arch
    BX_=X-11.1
    box(P+'bridge',(BX_,0,0.55),(3.2,6.8,0.3),QSTONE,bv=0.03)
    for sx in (-1,1): box(P+f'brail{sx}',(BX_+sx*1.5,0,0.95),(0.2,6.8,0.5),QBRICK,bv=0.02)
    for sy in (-1,1): box(P+f'bpier{sy}',(BX_,sy*2.6,-0.2),(3.2,1.0,1.1),QBRICK,bv=0.02)
    for i,x in enumerate([-18,-7,4,15]): lamp(P+f'lamp{i}',(X+x,4.0,0.0),night=night)
    for i,x in enumerate([-15,-3,9,21]): bollard(P+f'bol{i}',(X+x,3.5,0.0))
    if not night:
        for i,(x,y) in enumerate([(6.5,5.2),(7.2,5.6),(-20,-5.0)]): barrel(P+f'brl{i}',(X+x,y,0))
    # moored boats
    for i,x in enumerate([-24,-4,12]):
        box(P+f'boat{i}',(X+x,1.9,-0.55),(4.2,1.4,0.5),flat('boat%d'%i,lin([(60,90,70),(120,50,40),(70,70,100)][i]),0.8),bv=0.15)
    skydome(P+'sky',(X,0),120,90,'sky_nightR' if night else 'sky_winter',z0=-10,rep=3)
canal_street(0)
TEACH_X=0.0   # his house = north row house 8 (x 0); the bookshop is house 9 (x 3.7)
card('A_yr',(TEACH_X-1.0,8.18,3.3),1.2,0.56,'yr1850',emit=0.3,ink=True)   # r11 verifier: at TEACH_X the S01 frame edge cut it to '185'; moved 1 m left on the same facade   # gable stone with the year (world text, rules 327/424)
# ======================= SET A2: the same canal today, at night (x=3000), bookshop with the poster =======================
AX2=3000
canal_street(AX2,night=True)
box('A2_shopwin',(AX2+3.7,8.15,1.35),(2.6,0.06,1.7),flat('shopglow',lin((255,176,96)),0.4,emit=1.2),bv=0.0); bpy.data.objects['A2_shopwin']['noink']=1
PW,PH=0.80,1.20; PZ=1.5; PXc=AX2+3.7+0.45; PYc=8.05
box('poster_frame',(PXc,PYc+0.03,PZ),(PW+0.12,0.04,PH+0.12),flat('pframe',lin((246,236,214)),0.35,emit=0.9),bv=0.01)
pmat=bpy.data.materials.new('poster'); N_,L_=L.nodes(pmat); pp_=N_['Principled BSDF']; it_=N_.new('ShaderNodeTexImage'); it_.image=bpy.data.images.load('/root/cc/poster_2k.png'); it_.interpolation='Cubic'
L_.new(it_.outputs['Color'],pp_.inputs['Base Color']); L_.new(it_.outputs['Color'],pp_.inputs['Emission Color']); pp_.inputs['Emission Strength'].default_value=0.25; pp_.inputs['Roughness'].default_value=1.0; pp_.inputs['Specular IOR Level'].default_value=0.0
poster=plane('poster',(PXc,PYc,PZ),PW,PH,pmat,coll=L.C_NOI,face='-Y'); poster['noink']=1
# the old 1850 picture book on a little stand beside the poster
box('A2_bookstand',(AX2+3.7-0.6,8.0,0.8),(0.5,0.3,0.06),DWOOD,bv=0.005)
bk=card('A2_oldbook',(AX2+3.7-0.6,8.0,1.12),0.42,0.574,'book_cover',emit=0.4,ink=True); bk.rotation_euler=(math.radians(-8),0,0)
card('A2_sign',(AX2+3.7,8.182,3.4),2.6,0.53,'sign_boek',emit=0.6,ink=True)
plight('A2_shopL',(AX2+3.7,7.2,2.2),90,(1.0,0.82,0.6))
# bikes along the railing (today)
for i,x in enumerate([-1.2,-0.4,6.6,7.4]):
    bx=AX2+x; by=4.4
    for dx in (-0.48,0.48):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.33,minor_radius=0.025,location=(bx+dx,by,0.36),rotation=(math.radians(90),0,0)); t_=bpy.context.object; t_.name=f'A2_bike{i}w{dx}'; t_.data.materials.append(IRON)
        for c_ in list(t_.users_collection): c_.objects.unlink(t_)
        L.C_SET.objects.link(t_)
    cyl(f'A2_bike{i}f',(bx,by,0.58),0.025,0.96,flat('bikef%d'%i,lin([(40,40,46),(150,40,40),(40,80,140),(60,110,70)][i]),0.6),v=8,rot=(0,math.radians(90),0))
    cyl(f'A2_bike{i}s',(bx-0.2,by,0.72),0.02,0.3,IRON,v=8); cyl(f'A2_bike{i}h',(bx+0.42,by,0.8),0.02,0.4,IRON,v=8)
# ======================= SET B: schoolroom 1850 (x=300) =======================
BXs=300; WB=surf('schoolwall','school_wall',(3,3)); FB=surf('schoolfloor','schoolfloor',(2,2))
box('B_floor',(BXs,0,-0.05),(11,9,0.1),FB,bv=0); bpy.data.objects['B_floor']['noink']=1
box('B_back',(BXs,4.0,1.8),(11,0.2,3.6),WB,bv=0); box('B_left',(BXs-5.4,0,1.8),(0.2,9,3.6),WB,bv=0); box('B_right',(BXs+5.4,0,1.8),(0.2,9,3.6),WB,bv=0)
c_=box('B_ceil',(BXs,0,3.65),(11,9,0.1),flat('ceil',lin((214,200,178)),0.9),bv=0); c_.visible_shadow=False; c_['noink']=1
card('B_board',(BXs-1.0,3.88,1.9),2.6,1.52,'board_1850',emit=0.2,ink=True)
for k in range(2):   # windows on the left wall: winter sky, a warm cross frame; sun comes through them (rule 429 window light)
    card(f'B_win{k}',(BXs-5.28,-1.6+k*2.6,2.0),1.2,1.5,'sky_winter',rotz=math.radians(90),emit=0.9,face_='-Y')
    box(f'B_winframe{k}',(BXs-5.29,-1.6+k*2.6,2.0),(0.02,1.34,1.64),DWOOD,bv=0.0)
spot('B_winsun',(BXs-8.0,-0.4,4.2),(math.radians(62),0,math.radians(-90)),900,(1.0,0.9,0.75),0.5,50)
# teacher's desk (front right) with the picture book pages, a quill and an ink pot
box('B_desk',(BXs+2.6,-1.2,0.76),(1.6,0.8,0.06),DWOOD,bv=0.01)
for sx,sy in((-1,-1),(1,-1),(-1,1),(1,1)): box(f'B_deskleg{sx}{sy}',(BXs+2.6+sx*0.74,-1.2+sy*0.34,0.37),(0.06,0.06,0.74),DWOOD,bv=0.005)
box('B_deskfront',(BXs+2.6,-1.56,0.43),(1.5,0.03,0.6),DWOOD,bv=0.005)   # r12 verifier (a): teacher's foot showed as a cut-off dark piece under the desk edge; solid modesty panel
PG=plane('B_page',(BXs+2.6,-1.25,0.792),0.56,0.4,card_mat('book_sketch','book_sketch',emit=0.3),horiz=True); PG['noink']=1; PG.rotation_euler=(0,0,math.radians(-4))
PG2=plane('B_page2',(BXs+2.6,-1.25,0.793),0.56,0.4,card_mat('book_steamboat','book_steamboat',emit=0.3),horiz=True); PG2['noink']=1; PG2.rotation_euler=(0,0,math.radians(-4))
vis(PG,[(0,160)]); vis(PG2,[(161,END)])   # the sketch is coloured in by the time the book is shown (prop-state log, rule 423)
cyl('B_inkpot',(BXs+3.15,-1.0,0.83),0.05,0.1,flat('inkpot',lin((30,30,40)),0.4),v=12)
# pupils' benches (two rows), a stove, the song sheet on an easel
for r_ in range(2):
    for c2 in range(2):
        x=BXs-2.8+c2*2.2; y=1.0+r_*1.4
        box(f'B_bdesk{r_}{c2}',(x,y,0.6),(1.8,0.5,0.05),WOOD,bv=0.01); box(f'B_bbench{r_}{c2}',(x,y+0.45,0.32),(1.8,0.3,0.05),DWOOD,bv=0.01)
        for sx in (-1,1): box(f'B_bdleg{r_}{c2}{sx}',(x+sx*0.82,y+0.2,0.3),(0.06,0.7,0.6),DWOOD,bv=0.005)
        box(f'B_bdfront{r_}{c2}',(x,y-0.22,0.31),(1.7,0.03,0.52),DWOOD,bv=0.005)   # owner Nov 30 / r11 verifier: school-desk modesty panel, so pupils standing behind read as behind a desk (no shin fragments floating between the desk legs)
cyl('B_stove',(BXs+4.4,3.2,0.6),0.36,1.2,IRON,v=20); cyl('B_pipe',(BXs+4.4,3.2,2.4),0.08,2.4,IRON,v=10)
plight('B_stoveL',(BXs+4.2,2.8,0.7),40,(1.0,0.6,0.3),0.2)
EAS=card('B_song',(BXs+1.4,3.0,1.55),1.0,0.714,'song',emit=0.3,ink=True); EAS.rotation_euler=(math.radians(-10),0,math.radians(-12))
for sx in (-1,1): cyl(f'B_easel{sx}',(BXs+1.4+sx*0.42,3.1,0.9),0.025,1.8,DWOOD,v=6)
vis(EAS,[(1100,1240)]); [vis(bpy.data.objects[f'B_easel{sx}'],[(1100,1240)]) for sx in (-1,1)]
plight('B_fill',(BXs+1,-3,2.6),160,(1.0,0.9,0.8),1.2)
# ======================= SET C: 1850 harbour (x=600) =======================
def harbour(X,modern=False):
    P='C2_' if modern else 'C_'
    water(P+'water',X,-40,160,80,'harbour',amp=0.16,speed=0.25,z=-0.9)
    box(P+'quay',(X,6,-0.25),(120,12,0.5),QSTONE if not modern else SETTS,bv=0); bpy.data.objects[P+'quay']['noink']=1
    box(P+'quaywall',(X,-0.05,-0.75),(120,0.3,1.0),QBRICK,bv=0)
    box(P+'deck',(X,1.0,0.02),(120,2.0,0.06),PLANK,bv=0); bpy.data.objects[P+'deck']['noink']=1
    imgs=['ch2','ch4','ch6','ch0','ch3','ch5','ch1','ch7']
    for i in range(14): gablehouse(P+f'wh{i}',X-24+i*3.7,12.0,imgs[i%8],emit=0.25)
    for i,x in enumerate([-16,-8,0,8,16]): bollard(P+f'bol{i}',(X+x,0.5,0.0))
    skycard(P+'far',(X,-75,4),'+Y',220,59,'amsfar',emit=0.8)
    skydome(P+'sky',(X,0),150,120,'sky_winter',z0=-10,rep=3)
    if not modern:
        for i,(x,y) in enumerate([(-6,3.0),(-5.3,3.4),(9,2.8)]): barrel(P+f'brl{i}',(X+x,y,0))
        for i,(x,y) in enumerate([(-4.2,3.2),(10.4,3.0),(10.4,3.0+0.62)]): crate(P+f'crt{i}',(X+x,y,0))
    else:
        f_=card(P+'flags',(X,1.6,3.4),14.0,1.75,'flags',emit=0.5); f_.visible_shadow=False
        for sx in (-1,1): cyl(P+f'flagpole{sx}',(X+sx*7.0,1.6,1.7),0.05,3.6,IRON,v=8)
        card(P+'welkom',(X,11.982,4.2),5.2,1.07,'sign_welkom',emit=0.6,ink=True)
        for i,x in enumerate([-12,-4,4,12]): lamp(P+f'lamp{i}',(X+x,2.2,0.0),night=False)
harbour(600); harbour(1500,modern=True)
# ---- the paddle steamer (NEW asset): black hull, white rail, red-banded funnel, paddle boxes with the sunburst, turning wheels, smoke
def steamer(n,loc,heading=0.0,flags=False):
    root=empty(n,loc); root.rotation_euler=(0,0,heading)
    HULL=flat('hull',lin((34,32,40)),0.7); RED=flat('hullred',lin((170,40,40)),0.7); WHITE=flat('rail',lin((236,232,222)),0.7)
    bm=bmesh.new(); Lh=14.0; Bh=3.0; pts=[(-Lh/2,-Bh/2),(Lh/2-2.6,-Bh/2),(Lh/2,0),(Lh/2-2.6,Bh/2),(-Lh/2,Bh/2),(-Lh/2-0.4,0)]
    vb=[bm.verts.new((x*0.92,y*0.8,-0.9)) for x,y in pts]; vt=[bm.verts.new((x,y,0.9)) for x,y in pts]
    bm.faces.new(vb[::-1]); bm.faces.new(vt)
    for i in range(len(pts)): j=(i+1)%len(pts); bm.faces.new((vb[i],vb[j],vt[j],vt[i]))
    me=bpy.data.meshes.new(n+'_hull'); bm.to_mesh(me); bm.free(); h=bpy.data.objects.new(n+'_hull',me); L.C_SET.objects.link(h); me.materials.append(HULL); h.parent=root
    for sy in (-1,1):
        b=box(n+f'_stripe{sy}',(0,sy*1.52,0.5),(11.0,0.04,0.18),RED,bv=0); b.parent=root
        rl=box(n+f'_rail{sy}',(-0.6,sy*1.42,1.25),(11.5,0.06,0.08),WHITE,bv=0); rl.parent=root
        for k in range(12): p_=cyl(n+f'_rp{sy}{k}',(-6+k*1.0,sy*1.42,1.08),0.03,0.36,WHITE,v=6); p_.parent=root
        # paddle box: half drum + sunburst card
        pb=cyl(n+f'_pbox{sy}',(0.4,sy*1.75,0.95),1.25,0.5,flat('pboxc',lin((236,232,222)),0.7),v=28,rot=(math.radians(90),0,0)); pb.parent=root
        pc=card(n+f'_pboxc{sy}',(0.4,sy*2.01,1.5),2.4,1.5,'paddlebox',emit=0.3,ink=True,face_=('-Y' if sy<0 else '+Y'),coll=L.C_SET); pc.parent=root
        wh=empty(n+f'_wheel{sy}',(0.4,sy*1.75,0.95),root)
        for k in range(8):
            sp=box(n+f'_paddle{sy}{k}',(0,0,0),(0.12,0.44,1.1),DWOOD,bv=0.0); sp.parent=wh; a=k*math.pi/4; sp.location=(math.cos(a)*0.75,0,math.sin(a)*0.75); sp.rotation_euler=(0,-a,0)
        WHEELS.append(wh)
    dk=box(n+'_deck',(-0.4,0,0.92),(12.4,2.8,0.06),PLANK,bv=0); dk.parent=root; dk['noink']=1
    cab=box(n+'_cabin',(-3.2,0,1.5),(3.4,2.0,1.1),WHITE,bv=0.03); cab.parent=root
    for sy in (-1,1):
        for k in range(4): wcard=card(n+f'_cw{sy}{k}',(-4.5+k*0.9,sy*1.011,1.55),0.42,0.42,'winglow',emit=0.5,face_=('-Y' if sy<0 else '+Y'),coll=L.C_SET); wcard.parent=root
    fn=cyl(n+'_funnel',(0.6,0,2.6),0.36,3.2,flat('funnel',lin((30,28,34)),0.6),v=20); fn.parent=root
    bd=cyl(n+'_fband',(0.6,0,3.7),0.37,0.4,RED,v=20); bd.parent=root
    ms=cyl(n+'_mast',(4.6,0,2.6),0.06,3.4,DWOOD,v=8); ms.parent=root
    fl=card(n+'_flag',(4.6+0.45,0,4.0),0.9,0.55,'wrap0' if not flags else 'wrap4',emit=0.3,coll=L.C_SET); fl.parent=root; fl.rotation_euler=(0,0,0)
    if flags:
        fg=card(n+'_garland',(0,0,3.2),12.0,1.0,'flags',emit=0.5,coll=L.C_SET); fg.parent=root
    root['funnel']=(0.6,0,4.3); return root
WHEELS=[]
def spin_wheels(f0,f1,rate=0.12):
    for wh in WHEELS:
        krot(wh,f0,(0,0,0)); krot(wh,f1,(0,rate*(f1-f0),0))
        for fc in wh.animation_data.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation='LINEAR'
def puffs(n,root,shot,f0,f1,every=10,img='fx_steam',size=0.9,rise=2.6,drift=(-1.2,0)):
    """smoke puffs from the funnel top: each grows, rises and drifts back; source = funnel, landing = fades into the sky (rule 382)"""
    rr=random.Random(sum(map(ord,n))); fx_=root['funnel']; k=0
    for f in range(f0,f1,every):
        sc.frame_set(f)
        o=plane(f'{n}_p{k}',(0,0,0),size,size,card_mat(img+'_fx',img,emit=0.22),coll=C(shot)); o['noink']=1; o['fx']=1; o.visible_shadow=False   # r10 row 17: funnel puffs are FX cards too (comp border, unlit)
        tc=o.constraints.new('LOCKED_TRACK'); tc.target=L.CAM[shot]; tc.track_axis='TRACK_NEGATIVE_Y'; tc.lock_axis='LOCK_Z'
        du=rr.randint(34,46); base=root.matrix_world@Vector(fx_)
        for j in range(0,du+1,2):
            t=j/du; s_=0.5+1.4*t; o.scale=(s_,s_,s_); o.keyframe_insert('scale',frame=f+j)
            o.location=(base.x+drift[0]*t*3+rr.uniform(-0.05,0.05),base.y+drift[1]*t*3,base.z+rise*t); o.keyframe_insert('location',frame=f+j)
        vis(o,[(f,f+du)]); k+=1
# ======================= SET E: the storybook sea (x=900): flat painted sea, Spain coast, the harbour city far off =======================
EX=900
water('E_sea',EX,0,200,160,'seabook',amp=0.22,speed=0.3,z=-0.4,res=80)
skycard('E_spain',(EX-40,60,6),'-Y',180,48,'spain',emit=0.85); skycard('E_city',(EX+40,-70,4),'+Y',200,54,'amsfar',emit=0.85)
skydome('E_sky',(EX,0),150,120,'sky_book',z0=-10,rep=3)
box('E_pier',(EX+30,4.5,-0.1),(8,3,0.5),PLANK,bv=0.02)
for k in range(5): cyl(f'E_pile{k}',(EX+26.5+k*1.8,3.1,-0.6),0.12,1.4,DWOOD,v=8)
# ======================= SET F: night rooftops (x=1200): a row of houses with roofs ridged along x =======================
FX=1200; PANT=surf('pantile','pantile',(1.5,1.5))
for i in range(12):
    x=FX-22+i*4.0; hgt=7.4+(i%3)*0.25
    box(f'F_blk{i}',(x,0,hgt/2),(4.0,7.0,hgt),flat('fwall',lin((120,76,60)),0.9),bv=0.0)
    bm=bmesh.new(); xs=(x-2.0,x+2.0)
    v=[bm.verts.new(p) for p in [(xs[0],-3.6,hgt),(xs[1],-3.6,hgt),(xs[1],0,hgt+2.2),(xs[0],0,hgt+2.2),(xs[0],3.6,hgt),(xs[1],3.6,hgt)]]
    bm.faces.new((v[0],v[1],v[2],v[3])); bm.faces.new((v[3],v[2],v[5],v[4])); bm.faces.new((v[0],v[3],v[4])); bm.faces.new((v[1],v[5],v[2]))
    me=bpy.data.meshes.new(f'F_roof{i}'); bm.to_mesh(me); bm.free(); uv=me.uv_layers.new()
    for p in me.polygons:
        for li in p.loop_indices: co=me.vertices[me.loops[li].vertex_index].co; uv.data[li].uv=(co.x/2.0,(co.y+co.z)/2.0)
    o=bpy.data.objects.new(f'F_roof{i}',me); L.C_SET.objects.link(o); me.materials.append(PANT)
    card(f'F_fac{i}',(x,-3.61,4.8),3.6,9.6,['ch0N','ch2N','ch4N','ch6N','ch1N','ch3N'][i%6],emit=0.5)
    if i%2==0: box(f'F_chim{i}',(x+0.8,-0.9,hgt+2.4),(0.6,0.6,1.4),QBRICK,bv=0.02)
    box(f'F_ridge{i}',(x,0,hgt+2.24),(4.0,0.3,0.12),flat('ridge',lin((90,60,50)),0.8),bv=0.01)
RIDGE=lambda x: 7.4+(int((x-(FX-24))//4.0)%3)*0.25+2.3
skycard('F_moon',(FX+8,60,30),'-Y',14,14,'moon',emit=2.0); skycard('F_city',(FX,80,6),'-Y',220,59,'amsfarN',emit=0.7)
skydome('F_sky',(FX,0),150,120,'sky_nightR',z0=-10,rep=3)
ml=bpy.data.lights.new('F_moonL','SUN'); ml.energy=0.0; mlo=bpy.data.objects.new('F_moonL',ml); L.C_SET.objects.link(mlo)
# ======================= SET J: modern living room + fireplace (x=1800) =======================
JX=1800; WJ=surf('homewall','home_wall',(3,3)); FJ=surf('homefloor','homefloor',(2,2)); BRK=surf('fireb','fireb',(1.5,1.5))
box('J_floor',(JX,0,-0.05),(10,8,0.1),FJ,bv=0); bpy.data.objects['J_floor']['noink']=1
box('J_back',(JX,3.6,1.6),(10,0.2,3.2),WJ,bv=0); box('J_left',(JX-4.9,0,1.6),(0.2,8,3.2),WJ,bv=0); box('J_right',(JX+4.9,0,1.6),(0.2,8,3.2),WJ,bv=0)
c_=box('J_ceil',(JX,0,3.25),(10,8,0.1),flat('ceil',lin((220,210,190)),0.9),bv=0); c_.visible_shadow=False; c_['noink']=1
box('J_fire',(JX,3.3,0.8),(2.0,0.6,1.6),BRK,bv=0.02); box('J_mantel',(JX,3.05,1.62),(2.4,0.5,0.12),DWOOD,bv=0.02)
box('J_hole',(JX,3.01,0.48),(1.1,0.04,0.86),flat('hearthdark',lin((26,18,18)),0.9),bv=0.0); bpy.data.objects['J_hole']['noink']=1
box('J_hearth',(JX,2.6,0.03),(2.2,0.9,0.06),QSTONE,bv=0.01)
box('J_flue',(JX,3.3,2.4),(1.0,0.5,1.6),BRK,bv=0.02)
for k in range(3): box(f'J_log{k}',(JX-0.25+k*0.25,3.05,0.14),(0.18,0.5,0.14),DWOOD,bv=0.03)
FL=sph('J_flame',(JX,3.05,0.32),0.22,flat('flame',lin((255,170,70)),0.3,emit=6.0),sc_=(1.4,0.6,1.0)); FL['noink']=1
plight('J_fireL',(JX,2.6,0.6),220,(1.0,0.6,0.3),0.3)
CAL4=card('J_cal4',(JX-2.6,3.476,1.8),0.6,0.76,'cal4',emit=0.3,ink=True); CAL5=card('J_cal5',(JX-2.6,3.481,1.8),0.6,0.76,'cal5',emit=0.3,ink=True)
vis(CAL4,[(0,1692)])   # the 4 page tears off and falls in front of the 5 (rule 382 source + landing below frame)
box('J_sofa',(JX+1.8,-0.6,0.42),(2.4,0.9,0.5),flat('sofa',lin((70,110,120)),0.9),bv=0.08); box('J_sofab',(JX+1.8,-1.0,0.8),(2.4,0.2,0.6),flat('sofa',lin((70,110,120)),0.9),bv=0.06)
box('J_rug',(JX,0.8,0.01),(3.4,2.4,0.02),flat('rug',lin((150,50,50)),0.95),bv=0.0); bpy.data.objects['J_rug']['noink']=1
GIFTS=[]
for i,(x,y,s_) in enumerate([(-0.6,1.7,0.42),(0.2,1.9,0.34),(0.8,1.6,0.5),(-1.2,1.2,0.3),(1.3,1.1,0.36)]):
    g=box(f'J_gift{i}',(JX+x,y,s_/2),(s_,s_*0.9,s_),surf(f'wrap{i}',f'wrap{i}',(1,1)),bv=0.01); GIFTS.append(g)
for i,(x,y) in enumerate([(-2.2,-2.0),(3.4,2.0)]): plight(f'J_lamp{i}',(JX+x,y,2.6),180,(1.0,0.82,0.6),0.8)
WJN=card('J_win',(JX-4.795,0.4,1.7),1.4,1.6,'sky_nightA',rotz=math.radians(90),emit=0.6)
# ======================= RESTYLE (owner Nov 30: Antigravity look, rules 413-433 / MANDATED_LOOK_CHECKS) =======================
def kfe(o_,sock,pairs):
    for f,v in pairs: sock.default_value=v; sock.keyframe_insert('default_value',frame=f)
def _lin_all(idb):
    if idb.animation_data and idb.animation_data.action:
        for fc in idb.animation_data.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation='LINEAR'
# rule 400 relight (1 of 1): S18 the bookshop window lights up in shot, 1828-1852 (24 f) -- dark street first, then warm amber pool
_sw=bpy.data.objects['A2_shopwin'].active_material.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
kfe(None,_sw,[(1801,1.2),(1802,0.15),(1828,0.15),(1852,1.6)]); _lin_all(bpy.data.objects['A2_shopwin'].active_material.node_tree)
_sl=bpy.data.objects['A2_shopL'].data
for f,v in [(1801,90),(1802,8),(1828,8),(1852,70)]: _sl.energy=v; _sl.keyframe_insert('energy',frame=f)
_lin_all(_sl)
# rule 400 relight (2 of 2, rule 435 target 2): S11 the fire flares as the third parcel lands, 1016-1034 (18 f), then settles
_fl=bpy.data.objects['J_fireL'].data
for f,v in [(961,220),(1016,220),(1024,520),(1034,330),(1647,330),(1648,950),(1801,950),(1802,330)]: _fl.energy=v; _fl.keyframe_insert('energy',frame=f)   # r9 row 14: S17 the fire in frame casts the character shadows
_fl.shadow_soft_size=0.03   # r10 row 14: point-like fire = one crisp silhouette per kid on the rug
for _i in range(2):   # r10 row 14: the room lamps dip while the fire is the S17 key, so the fire shadows read clearly darker (not 15-20 %)
    _ld=bpy.data.objects[f'J_lamp{_i}'].data
    for f,v in [(1646,180),(1647,45),(1801,45),(1802,180)]: _ld.energy=v; _ld.keyframe_insert('energy',frame=f)
    for fc in _ld.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
_lin_all(_fl)
_fe=bpy.data.objects['J_flame'].active_material.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
kfe(None,_fe,[(961,6.0),(1016,6.0),(1024,12.0),(1034,8.0)]); _lin_all(bpy.data.objects['J_flame'].active_material.node_tree)
# row 16 (401/434e): ONE foreground-bokeh shot on the S06 close-up: a book stack on the desk's front corner, out of focus (f/2.0, focus on his face)
FGB=box('FG_books',(BXs+2.22,-1.5,0.79+0.23),(0.30,0.22,0.20),surf('fgbooks','book_cover',(0.4,0.4)),bv=0.01)
_c6=L.CAM['S06'].data; _c6.dof.use_dof=True; _c6.dof.aperture_fstop=2.2; _c6.dof.focus_distance=1.85   # r14: lens CoC at f/1.4 put the books at sigma 18-40 px, past Rick's 6-14; f/2.8 = ~9-20. r11: f/0.6 tried for row 16 (measured 2.0 px only) but smeared the shot; back to f/1.4   # r16: Lyon's grain-proof blur measurer read the books at >=30 px at f/2.8; f/6 targets ~10-14   # r18: f/2.0 read 14.5 px (band 6-14); f/2.2 for the video render, not re-measured
# second prop macro (435 target 2): the S17 calendar close-up f/1.8, focus racks out to f/8 at the whip to the family
_c17=L.CAM['S17'].data; _c17.dof.use_dof=True
for f,(fd,fs) in [(1648,(1.23,1.8)),(1698,(1.23,1.8)),(1706,(4.6,8.0))]:
    _c17.dof.focus_distance=fd; _c17.dof.aperture_fstop=fs; _c17.dof.keyframe_insert('focus_distance',frame=f); _c17.dof.keyframe_insert('aperture_fstop',frame=f)
# rules 404/420 reflective hero surface: a rain puddle on the night quay in front of the bookshop (roughness 0.06), S18
_pm=bpy.data.materials.new('puddle'); _pn=_pm.node_tree.nodes['Principled BSDF'] if _pm.use_nodes else None
_pm.use_nodes=True; _pn=_pm.node_tree.nodes['Principled BSDF']; _pn.inputs['Base Color'].default_value=(*lin((18,24,44)),1)
_pn.inputs['Roughness'].default_value=0.06; _pn.inputs['Metallic'].default_value=0.2; _pn.inputs['Specular IOR Level'].default_value=0.8
PUD=cyl('A2_puddle',(AX2+4.3,6.0,0.004),1.0,0.008,_pm,v=40); PUD.scale=(1.5,0.75,1.0); PUD['noink']=1; PUD.visible_shadow=False
cyl('A2_puddle2',(AX2+5.9,5.3,0.004),0.42,0.008,_pm,v=28)['noink']=1
# rule 405/423 easter eggs (1-2 per act). Act 1: a toy steamboat on the schoolroom shelf (S05/S07). Act 2: a carrot in a wooden shoe on the hearth (S11).
# Act 3: a paper boat afloat in the S18 puddle + the toy steamboat again on the S17 mantel (the book's boat came home)
def toyboat(n,loc,s_=1.0,rz=0.0):
    e_=bpy.data.objects.new(n,None); L.C_SET.objects.link(e_); e_.location=loc; e_.rotation_euler=(0,0,rz); e_.scale=(s_,s_,s_)
    for o_ in (box(n+'_hull',(0,0,0.05),(0.36,0.12,0.1),flat('toyhull',lin((40,40,52)),0.6),bv=0.02),
               box(n+'_deck',(0,0,0.13),(0.22,0.1,0.06),flat('toydeck',lin((236,226,206)),0.7),bv=0.01),
               cyl(n+'_stack',(0.02,0,0.22),0.025,0.14,flat('toystack',lin((190,40,40)),0.6),v=10),
               cyl(n+'_wheel',(0,-0.065,0.07),0.06,0.02,flat('toywheel',lin((190,40,40)),0.6),v=14,rot=(math.radians(90),0,0))): o_.parent=e_
    return e_
box('B_shelf',(BXs-2.9,3.8,1.25),(1.0,0.3,0.04),DWOOD,bv=0.005); toyboat('B_toyboat',(BXs-2.9,3.8,1.27),1.0,math.radians(-12))
toyboat('J_toyboat',(JX+0.75,3.05,1.68),0.9,math.radians(10))
_wm=flat('clog',lin((222,186,110)),0.7); _sh=box('J_clog',(JX-0.62,2.38,0.12),(0.14,0.3,0.12),_wm,bv=0.04)
cyl('J_carrot',(JX-0.62,2.42,0.2),0.03,0.24,flat('carrot',lin((236,120,30)),0.7),v=10,rot=(math.radians(70),0,0),r2=0.004)
_pb=bpy.data.materials.new('paperboat'); _pb.use_nodes=True; _pb.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*lin((246,240,226)),1)
pbm=bpy.data.meshes.new('pboat'); pbm.from_pydata([(-0.12,0,0),(0.12,0,0),(-0.16,0,0.05),(0.16,0,0.05),(0,0,0.13),(-0.1,0.05,0.04),(0.1,0.05,0.04),(-0.1,-0.05,0.04),(0.1,-0.05,0.04)],[],
    [(0,1,3,2),(2,4,3),(0,1,6,5),(0,1,8,7)]); PBO=bpy.data.objects.new('A2_paperboat',pbm); L.C_SET.objects.link(PBO); pbm.materials.append(_pb)
PBO.location=(AX2+4.0,6.15,0.01); PBO.rotation_euler=(0,0,math.radians(-25)); PBO.scale=(1.3,1.3,1.3)
for f in range(1801,END+1,20): PBO.rotation_euler=(0,math.radians(2.5*math.sin(f*0.21)),math.radians(-25+3*math.sin(f*0.13))); PBO.keyframe_insert('rotation_euler',frame=f)
# restyle row 4 (rules 397/400/414): saturated sky gradients, zenith to horizon hue shift (the domes' painted texture read flat in frame)
def skygrad(mname,stops):
    m_=bpy.data.materials.get(mname)
    if not m_: return
    N_=m_.node_tree.nodes; L_=m_.node_tree.links; it_=N_['Image Texture']; pr_=N_['Principled BSDF']
    uvn=N_.new('ShaderNodeUVMap'); sep=N_.new('ShaderNodeSeparateXYZ'); L_.new(uvn.outputs['UV'],sep.inputs[0])
    cr=N_.new('ShaderNodeValToRGB'); L_.new(sep.outputs['Y'],cr.inputs['Fac']); el=cr.color_ramp.elements
    el[0].position=stops[0][0]; el[0].color=(*stops[0][1],1); el[1].position=stops[-1][0]; el[1].color=(*stops[-1][1],1)
    for pos,col in stops[1:-1]: e_=el.new(pos); e_.color=(*col,1)
    mx_=N_.new('ShaderNodeMix'); mx_.data_type='RGBA'; mx_.blend_type='MULTIPLY'; mx_.inputs['Factor'].default_value=1.0
    L_.new(it_.outputs['Color'],mx_.inputs[6]); L_.new(cr.outputs['Color'],mx_.inputs[7])
    for sock in ('Base Color','Emission Color'): L_.new(mx_.outputs[2],pr_.inputs[sock])
# night: warm amber city glow at the horizon -> violet -> deep indigo zenith (#0e1636 family)
skygrad('sky_nightR',[(0.0,(1.7,1.1,0.7)),(0.06,(1.2,0.9,1.0)),(0.18,(0.6,0.6,1.0)),(0.4,(0.26,0.3,0.68)),(1.0,(0.14,0.17,0.45))])
# day winter sky: pale warm horizon -> saturated blue zenith
for _sk in ('sky_winter','sky_book'):   # steep: the visible band of the 120 m dome spans uv ~0.03-0.3
    skygrad(_sk,[(0.0,(1.25,1.08,0.85)),(0.05,(1.1,1.02,0.95)),(0.14,(0.6,0.84,1.1)),(0.3,(0.38,0.56,1.05)),(1.0,(0.28,0.4,0.95))])   # r5: deeper zenith + warmer horizon (row 4: S14 read 8 deg / 0.09)
# r6 row 4: S08 sees only the zenith part of the E dome (flat, 3 deg). E_sky gets its own copy with a SCREEN-space gradient
# (window y): pale warm haze at the sky's lower edge -> saturated blue at the frame top, whatever part of the dome is in view
_es=bpy.data.objects.get('E_sky')
if _es and _es.active_material:
    _m=_es.active_material.copy(); _m.name='sky_E_window'; _es.active_material=_m
    _N2=_m.node_tree.nodes; _L2=_m.node_tree.links
    _mix=next(n for n in _N2 if n.type=='MIX' and n.blend_type=='MULTIPLY')
    _tc=_N2.new('ShaderNodeTexCoord'); _sp=_N2.new('ShaderNodeSeparateXYZ'); _L2.new(_tc.outputs['Window'],_sp.inputs[0])
    _cr=_N2.new('ShaderNodeValToRGB'); _L2.new(_sp.outputs['Y'],_cr.inputs['Fac']); _el=_cr.color_ramp.elements
    _el[0].position=0.72; _el[0].color=(1.2,1.08,0.9,1); _el[1].position=1.0; _el[1].color=(0.42,0.6,1.08,1)
    _e=_el.new(0.84); _e.color=(0.8,0.92,1.08,1)
    _L2.new(_cr.outputs['Color'],_mix.inputs[7])
# S18 shop window reads as a window: dark mullions + a sill over the glowing pane
for i_,dx in enumerate((-0.87,-0.15,1.0)): box(f'A2_mull{i_}',(AX2+3.7+dx,8.12,1.35),(0.06,0.02,1.72),DWOOD,bv=0.0)
box('A2_transom',(AX2+3.7,8.12,1.95),(2.62,0.02,0.06),DWOOD,bv=0.0); box('A2_sill',(AX2+3.7,8.0,0.47),(2.8,0.26,0.08),DWOOD,bv=0.01)
# ======================= SETS ONLY? =======================
if os.environ.get('SETS_ONLY'): bpy.ops.wm.save_as_mainfile(filepath='/root/cc/blend/ams_sets.blend'); print('SETS_OK'); raise SystemExit(0)
exec(open('/root/cc/src/shots_ams.py').read())
