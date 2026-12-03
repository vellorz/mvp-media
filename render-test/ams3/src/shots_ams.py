# Amsterdam shots (exec'd by scene_ams.py after the sets). Frames from the VO words json (frame = round((s+0.1)*30)).
# Kinetic plan (rules 384-396, kineticcheck at Gate 2): S01 crane dive, S04 whip, S08 portal into the page + rush, S10 tracking trot,
# S15 whip to the steamer, S16 crane + whip, S17 whip off the calendar, S18 push to the poster landing on the last word (1911).
COMBOS=[]; WALKS=[]
SPEED={'st':0.096/10,'nm':0.140/8,'br':0.186/6}
def walk_move(ch,f,name,side,face_,axis='x',dirv=None):
    face_=FZ(ch['kind'],face_)
    WALKS.append((ch,f,name,side,face_,axis,dirv)); combo(ch,f,name,side=side,face=face_)
    st=L.MO.COMBOS[name]['walk_style']; ev=[e for e in L.MO.COMBOS[name]['events'] if e['ch']=='legs']; a,b=f+ev[0]['at'],f+ev[-1]['at']
    r=ch['root']; p0=tuple(r.location); d=SPEED[st]*(b-a)*getattr(L,'HR',1.0)   # rule 412 tall legs: stride travel x HR (London note)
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
def CB(ch,f,name,side,fc): COMBOS.append((ch,f,name,side,FZ(ch['kind'],fc)))
def lockcam(o,shot):
    tc=o.constraints.new('LOCKED_TRACK'); tc.target=L.CAM[shot]; tc.track_axis='TRACK_NEGATIVE_Y'; tc.lock_axis='LOCK_Z'
def fxcard(n,img,loc,f0,dur,size,shot,grow=1.6,rise=0.0,drift=(0,0)):
    o=plane(n,loc,size,size,card_mat(img+'_fx',img,emit=0.22),coll=C(shot)); o['noink']=1; o['fx']=1; o.visible_shadow=False; lockcam(o,shot)
    _m=o.data.materials[0]; _p=_m.node_tree.nodes['Principled BSDF']
    if _p.inputs['Base Color'].is_linked and not _m.get('fxflat'):   # r10 row 17: FX cards unlit (flat colour = texture, emission 1.0), so the S11 fire can't blow soot to white
        for _l in list(_p.inputs['Base Color'].links): _m.node_tree.links.remove(_l)
        _p.inputs['Base Color'].default_value=(0,0,0,1); _p.inputs['Emission Strength'].default_value=1.0; _m['fxflat']=1   # r10 row 17: low self-glow (soot no longer reads white); border drawn in the comp (FXDIL)
    for k in range(0,dur+1,2):
        t=k/dur; s_=1+(grow-1)*t; o.scale=(s_,s_,s_); o.keyframe_insert('scale',frame=f0+k)
        o.location=(loc[0]+drift[0]*t,loc[1]+drift[1]*t,loc[2]+rise*t); o.keyframe_insert('location',frame=f0+k)
    vis(o,[(f0,f0+dur)]); return o
def snow(prefix,cx,cy,n,f0,f1,seed,shot,w=6.0,d=3.0,top=4.0):
    rr=random.Random(seed); M=flat('snowflake',lin((250,250,255)),0.6,emit=1.2)
    for i in range(n):
        x=cx+rr.uniform(-w/2,w/2); y=cy+rr.uniform(-d/2,d/2); z0=rr.uniform(1.0,top); o=sph(f'{prefix}{i}',(x,y,z0),0.022,M,coll=C(shot)); o['noink']=1; o.visible_shadow=False
        st=f0-rr.randint(0,60); du=rr.randint(90,140)
        for k in range(0,du+1,4):
            t=k/du; kloc(o,st+k,(x+0.15*math.sin(t*6+i),y,z0+0.4-(z0+0.4)*t))
        vis(o,[(max(f0,st),min(f1,st+du))])
TROT_N=4
def horse_card(n,coat,shot,loc0,keys,f0,f1,step=4):
    """2D horse (NEW): 4 trot cards swapped every `step` frames while moving, a stand card when still; card faces the camera (Z lock).
    keys: [(frame,(x,y,ground_z))]; the hooves sit on ground_z. Returns the root empty (rider parent)."""
    root=empty(n,loc0,coll=C(shot)); lockcam(root,shot)
    for f,(x,y,z) in keys: kloc(root,f,(x,y,z))
    for fc in root.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation='LINEAR'
    moving=[]
    for (fa,pa),(fb,pb) in zip(keys,keys[1:]):
        if math.dist(pa[:2],pb[:2])>0.05: moving.append((fa,fb))
    cards={}
    for ph in ['stand',0,1,2,3]:
        o=plane(f'{n}_{ph}',(0,0,0),3.2,2.4,card_mat(f'horse_{coat}_{ph}',f'horse_{coat}_{ph}',emit=0.25),coll=C(shot)); o.parent=root; o.location=(0,0.02,1.11); o['noink']=1; cards[ph]=o
    rngs={ph:[] for ph in cards}
    for f in range(f0,f1+1):
        mv=next(((a,b) for a,b in moving if a<=f<b),None)
        ph=((f-mv[0])//step)%TROT_N if mv else 'stand'
        rngs[ph].append(f)
    for ph,fr in rngs.items():
        rs=[]
        for f in fr:
            if rs and f==rs[-1][1]+1: rs[-1][1]=f
            else: rs.append([f,f])
        vis(cards[ph],rs if rs else [(-10,-9)])
    sh=plane(n+'_shadow',(0,0,0),2.8,0.9,card_mat('shadowblob','shadow',emit=0.0),coll=C(shot),horiz=True); sh.parent=root; sh.location=(0,0,0.006); sh.visible_shadow=False; vis(sh,[(f0,f1)])
    return root
def rider(ch,horse,dz=0.95,dy=-0.05):
    # owner Nov 30 (r11 verifier): the saint stood in front of the horse with his legs below its belly. He now SITS: rider card
    # (rider_tex_ams.py: robe cut at mid-thigh, near leg bent over the flank) with the hip row on the saddle top (~1.6 m)
    ch['root'].parent=horse; ch['root'].location=(-0.02,dy,dz)
    ch['rider']=True
    for nm_ in (ch['root'].name+'_body',ch['root'].name+'_body_SHW'):
        o_=bpy.data.objects.get(nm_)
        if o_: o_.data.materials[0]=card_mat('saint_ride','saint_ride',emit=0.3)
# ---- S01 (0-66): hook. Crane dive over the 1850 canal to the teacher walking home with his book; the year on his gable stone ----
s='S01'; r=S(s)
t1=char_on('S01_teach','teach',s,(TEACH_X-3.0,5.0,0),r,'determined',arms=('arm','arm_book'))
walk_far(t1,4,66,'walk',1,'determined'); fcs(t1,[(0,'determined'),(36,'happy'),(52,'proud')])
fb=char_on('S01_friendB','friendB',s,(TEACH_X+4.5,6.4,0),r,'neutral'); walk_far(fb,0,66,'walk_stroll',-1,'neutral')
path(s,[(0,(TEACH_X-7,-1.5,15.0),(TEACH_X+1,7.0,5.0)),(40,(TEACH_X-2.45,2.0,2.0),(TEACH_X-2.65,5.6,1.6)),(66,(TEACH_X-2.05,2.4,1.7),(TEACH_X-2.35,5.4,1.75))])   # r18: 0.45 (0.9 put his face in the platform chrome, row 25); r17 row 7: camera 0.9 left so the teacher's lit side is off the dark doorway (the door merged with his outline)
# ---- S02 (66-118): "put a saint on a steamboat": at his desk he draws the saint on a paddle steamer ----
s='S02'; r=S(s)
t2=char_on('S02_teach','teach',s,(BXs+2.6,-0.55,0),r,'look_down',arms=('arm','arm_quill'))
fcs(t2,[(66,'look_down'),(96,'grin'),(108,'look_down')]); arm(t2,1,66,-20); arm(t2,1,88,-20); arm(t2,1,94,-115); arm(t2,1,112,-105)
path(s,[(66,(BXs+2.72,-3.3,1.78),(BXs+2.6,-0.9,1.05)),(118,(BXs+2.62,-2.9,1.7),(BXs+2.6,-0.95,1.02))])   # r12 verifier (c): board was cut by the frame edge ('850 / b c'); near straight-on view puts it fully out of frame   # restyle row 21: head 32 -> <30 % W
# ---- S03 (118-158): "and he never got off": macro of the sketch, shallow focus, slow push ----
s='S03'; r=S(s)
path(s,[(118,(BXs+2.55,-1.72,1.22),(BXs+2.53,-1.25,0.79)),(158,(BXs+2.55,-1.6,1.08),(BXs+2.54,-1.25,0.79))])
# ---- S04 (158-320): steamboats were the hot new gadget: whip to the paddle steamer puffing into the 1850 harbour, kids point ----
s='S04'; r=S(s)
STC=steamer('STC',(560,-2.9,-0.35),0.0)
for f,x in [(158,570),(300,594),(321,595)]: kloc(STC,f,(x,-2.9,-0.35))
for fc in STC.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation='LINEAR'
kloc(STC,1236,(595,-2.9,-0.35)); kloc(STC,1237,(588,-2.9,-0.35)); kloc(STC,1490,(588,-2.9,-0.35))   # docked for S14/S15
puffs('S04_smoke',STC,s,158,320,every=8)
K4=[]
for i,(k,x,y,fc_) in enumerate([('kidA',602.9,0.9,'surprise'),('kidC',602.4,1.7,'open_smile'),('friendB',601.4,1.2,'stunned'),('kidB',604.4,1.3,'happy')]):
    a_=char_on(f'S04_{k}',k,s,(x,y,0),r,fc_); K4.append(a_); look(a_,158,FZ(k,fc_),-2)
CB(K4[0],190,'point_out_tilt',-1,'surprise'); CB(K4[1],206,'startle_recoil',1,'shock'); CB(K4[2],240,'cross_arms_huff',-1,'stunned')   # probes: the double-take arm covered kidC's face 270-294; CB(K4[3],226,'victory_up',1,'happy')
fcs(K4[0],[(158,'surprise'),(230,'laugh')]); fcs(K4[1],[(158,'open_smile'),(206,'shock'),(250,'laugh')])
path(s,[(158,(608.6,-1.1,1.8),(610,10,2.6)),(167,(608.6,-1.1,1.8),(596,-1.8,1.6)),(244,(608.4,-1.3,2.1),(603.4,0.95,1.3)),(320,(608.0,-1.4,2.0),(603.2,0.95,1.3))])
# ---- S05 (320-426): his friends laugh; one says the quote (lipsync only on the quoted words 353-425, rule 185) ----
s='S05'; r=S(s)
t5=char_on('S05_teach','teach',s,(BXs+1.65,-0.15,0),r,'happy',arms=('arm_book','arm'))
fA=char_on('S05_friendA','friendA',s,(BXs+0.9,-0.9,0),r,'laugh'); fB=char_on('S05_friendB','friendB',s,(BXs+0.2,0.05,0),r,'laugh')
fcs(t5,[(320,'happy'),(344,'nervous'),(392,'worried'),(414,'sad')]); look(t5,320,'happy',-2)
fcs(fA,[(320,'smug'),(334,'laugh'),(352,'smug_grin')]); look(fA,320,'smug',2)
fcs(fB,[(320,'grin'),(338,'laugh'),(390,'cry_laugh')]); look(fB,320,'grin',2)
CB(fB,336,'laugh_lean_back',1,'laugh'); CB(fB,392,'laugh_bob',1,'cry_laugh'); CB(t5,346,'glance_shift',-1,'nervous')
lipsync(fA,WT,353,425,shapes=('talkA','talkB','talkC','talkD'))
path(s,[(320,(BXs+0.95,-4.5,1.5),(BXs+0.95,-0.4,1.25)),(426,(BXs+0.95,-4.0,1.45),(BXs+0.95,-0.4,1.27))])
# ---- S06 (426-500): "But he wasn't writing for grown-ups": close on him, a blush flood up the face (rule 430 gag 1, NEW) ----
s='S06'; r=S(s)
t6=char_on('S06_teach','teach',s,(BXs+2.2,-0.3,0),r,'nervous',arms=('arm_book','arm'))
G.hue(t6,430,496,'nervous','blush',steps=5)
fcs(t6,[(497,'determined')]); turn(t6,497,'determined',-1,1)
path(s,[(426,(BXs+2.35,-2.1,1.3),(BXs+2.2,-0.3,1.18)),(500,(BXs+2.33,-1.8,1.28),(BXs+2.2,-0.3,1.18))])
# ---- S07 (500-598): "he was making a picture book for kids": the class leans in as he holds up the book ----
s='S07'; r=S(s)
t7=char_on('S07_teach','teach',s,(BXs-0.14,-0.37,0),r,'proud',arms=('arm','arm_book'))
look(t7,500,'proud',-2); arm(t7,1,500,-10); arm(t7,1,520,-110); arm(t7,1,590,-100)
KS=[]
for i,(k,x,y,fc_) in enumerate([('kidA',-3.4,1.78,'surprise'),('kidB',-2.64,1.78,'open_smile'),('kidC',-2.64,3.18,'happy'),('kidD',-1.85,3.18,'grin')]):
    a_=char_on(f'S07_{k}',k,s,(BXs+x,y,0),r,fc_); KS.append(a_); look(a_,500,FZ(k,fc_),2); drift_faces(a_,540,598,['open_smile','laugh','happy','grin','surprise'],70+i)
CB(KS[0],560,'victory_up',1,'laugh'); CB(KS[3],548,'clap',-1,'grin')
path(s,[(500,(BXs+0.8,-3.6,1.75),(BXs-1.45,1.4,1.05)),(598,(BXs+0.5,-3.1,1.7),(BXs-1.45,1.4,1.05))])   # restyle row 25: his face out of the right platform chrome
# ---- S08 (598-728): portal: push into the coloured page and out over the storybook sea; the saint sails from Spain toward the harbour ----
s='S08'; r=S(s)
STE=steamer('STE',(EX-58,0,-0.15),0.0)
for f,x in [(598,EX-58),(728,EX-10),(729,EX+18.0),(815,EX+18.0)]: kloc(STE,f,(x,0 if f<729 else 0.6,-0.15))
for fc in STE.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation='LINEAR'
sn8=char_on('S08_saint','saint',s,(0,0,0),r,'happy',arms=('arm','arm_crozier')); sn8['root'].parent=STE; sn8['root'].location=(-0.55,-0.5,0.98)   # owner Nov 30 clipcheck: was inside the deck cabin (cabin ends at local x -1.5; the wave arm reaches ~0.9 m back)
fcs(sn8,[(598,'happy'),(660,'grin'),(700,'proud')]); look(sn8,598,'happy',-1); CB(sn8,664,'wave_hello',-1,'grin')
puffs('S08_smoke',STE,s,612,728,every=8)
xb=lambda f: EX-58+(EX-10-(EX-58))*(f-598)/130.0
path(s,[(598,(BXs+2.62,-1.62,1.45),(BXs+2.6,-1.25,0.79)),(614,(BXs+2.6,-1.28,0.86),(BXs+2.6,-1.25,0.79)),
        (615,(xb(615)-9,-3.5,0.5),(xb(615)+2,0,1.2)),(636,(xb(636)-2.5,-8.0,1.9),(xb(636),0,1.7)),(728,(xb(728)-1.0,-9.0,2.1),(xb(728),0,1.7))])
hardcut(s,615)
# ---- S09 (728-815): "the patron of sailors": at the storybook pier the sailors salute the saint ----
s='S09'; r=S(s)
sn9=char_on('S09_saint','saint',s,(0,0,0),r,'proud',arms=('arm','arm_crozier')); sn9['root'].parent=STE; sn9['root'].location=(4.0,0.4,0.98)
look(sn9,728,'proud',1); CB(sn9,770,'tilt_talk',1,'content')
SA=[]
for i,(k,x,y) in enumerate([('sailorA',EX+26.7,3.6),('sailorB',EX+26.9,4.9),('sailorA',EX+28.5,3.7)]):
    a_=char_on(f'S09_s{i}',k,s,(x,y,0.15),r,'happy',arms=('arm','arm') if i!=0 else ('arm','arm_spyglass')); SA.append(a_); look(a_,728,FZ(k,'happy'),-2)
CB(SA[1],744,'wave_hello',1,'grin'); CB(SA[2],752,'wave_hello',1,'happy'); fcs(SA[0],[(728,'surprise'),(760,'proud')])
path(s,[(728,(EX+28.8,-6.8,2.3),(EX+24.6,2.0,1.6)),(815,(EX+28.5,-6.2,2.2),(EX+24.6,2.0,1.6))])
# ---- S10 (815-961): "a grey horse that trots over the rooftops at night": the saint rides along the ridges, camera alongside ----
s='S10'; r=S(s)
kx=[(815,FX-15.0),(961,FX+9.0)]
keys=[]
def ridge_hop(x):   # ams v3 (fresh verifier Dec 3): the old max-of-neighbours base floated the horse 0.2-0.5 m over the lower ridges for ~4 s and
    # dropped 0.31 m in one frame (f911->912). Now: planted on its own ridge while the 3.2 m body fits on one house (centre within 0.4 m of
    # the house centre), and a bounding leap centre-to-centre across every ridge step (steep take-off so the leading hooves clear the step).
    b0=FX-24; k=math.floor((x-b0)/4.0); u=(x-b0)-4.0*k   # house k spans [b0+4k, b0+4k+4), centre at u=2
    if abs(u-2.0)<=0.4: return RIDGE(x)-0.02
    if u>2.0: c0=b0+4*k+2.0; c1=c0+4.0
    else: c1=b0+4*k+2.0; c0=c1-4.0
    t=(x-(c0+0.4))/3.2; t=min(1.0,max(0.0,t)); z0=RIDGE(c0)-0.02; z1=RIDGE(c1)-0.02; sm=t*t*(3-2*t)
    arc=math.sin(math.pi*t)**(0.6 if t<0.5 else 1.0)   # steep take-off, soft landing
    return z0+(z1-z0)*sm+(0.45+abs(z1-z0))*arc
for f in range(815,962,1):
    x=kx[0][1]+(kx[1][1]-kx[0][1])*(f-815)/146.0; keys.append((f,(x,0.0,ridge_hop(x))))
HG=horse_card('S10_horse','grey',s,keys[0][1],keys,815,961)
sn10=char_on('S10_saint','saint',s,(0,0,0),r,'grin',arms=('arm','arm_crozier')); rider(sn10,HG)
for f_ in (815,961): arm(sn10,1,f_,-32); arm(sn10,-1,f_,-38)   # r12 verifier (b): hanging arms put the crozier mitten behind the saddle cloth (staff floated, no hand); rider holds it out to the side, other hand forward on the reins [INFERRED]
fcs(sn10,[(815,'grin'),(880,'happy'),(930,'wink_grin')]); look(sn10,815,'grin',1)
hx=lambda f: kx[0][1]+(kx[1][1]-kx[0][1])*(f-815)/146.0
path(s,[(815,(hx(815)-1.6,-5.0,10.2),(hx(815)+0.5,0,10.9)),(888,(hx(888)-0.4,-4.6,10.1),(hx(888)+0.7,0,10.9)),(961,(hx(961)+0.5,-5.0,10.3),(hx(961)+0.9,0,11.0))])
ease_lin(s)
# ---- S11 (961-1045): "presents that come down the chimney, soot and all": three parcels drop into the hearth, soot puffs ----
s='S11'; r=S(s)
vis(bpy.data.objects['J_flame'],[(0,960),(1046,END)])
for g in GIFTS: vis(g,[(0,960),(1046,END)])
for i,(f0,x,img,s_) in enumerate([(984,-0.25,'wrap1',0.34),(998,0.22,'wrap3',0.3),(1016,0.0,'wrap0',0.38)]):
    g=box(f'S11_gift{i}',(JX+x,2.75,1.0),(s_,s_*0.9,s_),surf(f'wrap{i}b',img,(1,1)),coll=C(s),bv=0.01)
    land=0.06+s_/2 if i!=2 else 0.06+0.34+s_/2   # the third lands on top of the first
    if i==2: land=0.06+s_/2; x=x
    for f in range(961,1046):
        if f<f0: z=1.0
        elif f<f0+8: t=(f-f0)/8; z=1.0-(1.0-land)*t*t
        elif f<f0+12: z=land+0.03*math.sin((f-f0-8)/4*math.pi)
        else: z=land
        kloc(g,f,(JX+x,2.75-0.06*max(0,min(1,(f-f0)/8)),z))
    onone(g); vis(g,[(f0,1045)])
    fxcard(f'S11_soot{i}','fx_soot',(JX+x,2.7,land+0.1),f0+7,12,0.5,s,grow=1.8,rise=0.2)   # ams v3 (verifier row 17): 22 f puffs overlapped into ~50 f of soot; 12 f puffs leave gaps (991-1003, 1005-1017, 1023-1035)
path(s,[(961,(JX-0.2,0.2,0.75),(JX,3.0,0.55)),(1045,(JX-0.15,0.7,0.7),(JX,3.0,0.5))])
# ---- S12 (1045-1120): "that winter his little book finally hit the shops": kids at the bookshop window, he beams ----
s='S12'; r=S(s)
card('A_shopbook',(3.7+0.6,8.17,1.25),0.34,0.46,'book_cover',emit=0.4,ink=True,coll=C(s))
k12a=char_on('S12_kidA','kidA',s,(3.1,7.25,0),r,'back'); k12b=char_on('S12_kidD','kidD',s,(3.85,7.05,0),r,'back',arms=('arm','arm_book'))
fcs(k12a,[(1045,'back'),(1080,'surprise'),(1094,'laugh')]); turn(k12a,1080,'surprise',2,-1)
fcs(k12b,[(1045,'back'),(1086,'grin')]); turn(k12b,1086,'grin',-2,1)
t12=char_on('S12_teach','teach',s,(5.1,6.2,0),r,'proud',arms=('arm','arm_book')); look(t12,1045,'proud',-1); CB(t12,1100,'tilt_talk',1,'grin')
path(s,[(1045,(6.4,3.3,1.65),(4.2,7.6,1.45)),(1120,(6.1,3.7,1.6),(4.2,7.6,1.45))])
# ---- S13 (1120-1237): "he even wrote a song about the steamboat": he conducts, the class sings (note FX) ----
s='S13'; r=S(s)
t13=char_on('S13_teach','teach',s,(BXs+0.45,-0.9,0),r,'happy',arms=('arm','arm_baton')); look(t13,1120,'happy',-2)
for f in range(1120,1237,12): arm(t13,1,f,-60); arm(t13,1,f+6,-100)
KS13=[]
for i,(k,x,y) in enumerate([('kidA',-3.4,1.78),('kidB',-2.64,1.78),('kidC',-2.64,3.18),('kidD',-3.1,3.18)]):
    a_=char_on(f'S13_{k}',k,s,(BXs+x,y,0),r,'open_smile'); KS13.append(a_); look(a_,1120,FZ(k,'open_smile'),2)
    fcs(a_,[(f,('open_smile','laugh','happy')[(f//8+i)%3]) for f in range(1120,1237,8)])
    for j,f in enumerate(range(1130+i*9,1225,36)): fxcard(f'S13_note{i}_{j}','fx_notes',(BXs+x+0.1,y-0.1,1.9),f,22,0.42,s,grow=1.3,rise=0.7,drift=(0.2,0))
CB(KS13[3],1200,'victory_up',1,'laugh')   # probes: kidC's arms covered kidD's face 1200-1230
path(s,[(1120,(BXs+1.5,-3.6,1.6),(BXs-1.0,1.3,1.15)),(1237,(BXs+1.8,-3.3,1.65),(BXs-1.1,1.4,1.15))])
# ---- S14 (1237-1365): "And his friends? Still waiting for that boat to sink": on the quay in the snow, the steamer fine behind them ----
s='S14'; r=S(s)
f14a=char_on('S14_friendA','friendA',s,(600.6,0.9,0),r,'skeptical',arms=('arm','arm_spyglass')); f14b=char_on('S14_friendB','friendB',s,(601.8,1.3,0),r,'deadpan')
look(f14a,1237,'skeptical',-1); look(f14b,1237,'deadpan',-1)
fcs(f14a,[(1237,'skeptical'),(1290,'side_eye'),(1330,'deadpan')]); fcs(f14b,[(1237,'deadpan'),(1270,'sleepy'),(1300,'asleep'),(1352,'startle'),(1358,'sleepy')])
arm(f14a,1,1250,-10); arm(f14a,1,1262,-120); arm(f14a,1,1320,-10)
CB(f14b,1240,'cross_arms_huff',1,'deadpan')
puffs('S14_smoke',STC,s,1237,1365,every=14)
snow('S14_snow',601.5,0.6,70,1237,1365,14,s)
path(s,[(1237,(604.6,-2.0,1.5),(601.3,1.0,1.35)),(1365,(604.4,-1.85,1.5),(601.3,1.0,1.35))])
# ---- S15 (1365-1490): "most hot new gadgets get old fast": a steam contraption falls apart beside the friends; "but this steamboat stuck":
# the steamer docked right behind them blows its whistle, friendA's arms go noodle (rule 430 gag 2, NEW); camera on the quay looking at the water
s='S15'; r=S(s)
for f,x in [(1364,588),(1365,598.6),(1490,598.6)]: kloc(STC,f,(x,-2.9,-0.35))
for fc in STC.animation_data.action.fcurves:
    for kp in fc.keyframe_points:
        if 1364<=kp.co[0]<=1365: kp.interpolation='CONSTANT'
GX0=(604.9,2.5)
gad=empty('S15_gadget',(GX0[0],GX0[1],0),coll=C(s))
RED_=flat('gadred',lin((176,46,40)),0.7); BRASS=flat('brass',lin((206,160,70)),0.4,metal=0.3)
gb=box('S15_gbody',(0,0,0.5),(0.9,0.55,0.4),RED_,coll=C(s),bv=0.04); gb.parent=gad
gboil=cyl('S15_gboil',(0,0,0.95),0.22,0.5,BRASS,coll=C(s),v=18); gboil.parent=gb; gboil.location=(-0.1,0,0.45)
gf=cyl('S15_gfun',(0.25,0,1.05),0.07,0.55,IRON,coll=C(s),v=12); gf.parent=gad
gg=cyl('S15_ggauge',(0,0,0),0.11,0.04,flat('gauge',lin((240,236,220)),0.5),coll=C(s),v=16,rot=(math.radians(90),0,0)); gg.parent=gb; gg.location=(0.25,0.3,0.05)
gcr=box('S15_gcrank',(0,0,0),(0.05,0.05,0.35),IRON,coll=C(s),bv=0.0); gcr.parent=gb; gcr.location=(-0.5,0,0.1); gcr.rotation_euler=(0,math.radians(30),0)
gw=[]
for i,(dx,dy) in enumerate([(-0.35,0.31),(0.35,0.31)]):
    w_=cyl(f'S15_gwheel{i}',(dx,dy,0.25),0.25,0.06,flat('gwheel',lin((60,52,48)),0.8),coll=C(s),v=20,rot=(math.radians(90),0,0)); w_.parent=gad; gw.append(w_)
for f in range(1365,1411,3): krot(gad,f,(0,math.radians(4*math.sin((f-1365)/3.0)),0))
krot(gad,1411,(0,0,0))
for f,(dz,ry) in [(1411,(0.5,0)),(1416,(0.28,10)),(1420,(0.22,16)),(1490,(0.22,16))]: kloc(gb,f,(0,0,dz)); krot(gb,f,(0,math.radians(ry),0))
for f,(x,z,ry) in [(1411,(0.25,1.05,0)),(1418,(0.75,0.4,60)),(1422,(1.0,0.07,90)),(1490,(1.0,0.07,90))]: kloc(gf,f,(x,0,z)); krot(gf,f,(0,math.radians(ry),0))
for i,w_ in enumerate(gw):
    sg=-1 if i==0 else 1
    for f,(x,rz) in [(1411,(sg*0.35,0)),(1430,(sg*1.3,sg*200)),(1440,(sg*1.5,sg*230)),(1490,(sg*1.5,sg*230))]: kloc(w_,f,(x,0.31+0.25*(f>=1430),0.25)); krot(w_,f,(math.radians(90),0,math.radians(rz)))
fxcard('S15_puff','fx_soot',(GX0[0],GX0[1]+0.2,0.6),1412,18,0.9,s,grow=1.3,rise=0.2)   # probes: the 2.0x puff covered friendB 1421-1435
f15a=char_on('S15_friendA','friendA',s,(601.6,1.0,0),r,'smug',arms=('arm','arm')); f15b=char_on('S15_friendB','friendB',s,(603.2,1.18,0),r,'smug')
look(f15a,1365,'smug',1); look(f15b,1365,'smug',1)
fcs(f15a,[(1365,'smug'),(1412,'smug_grin'),(1428,'startle'),(1446,'panic'),(1488,'stunned')]); fcs(f15b,[(1365,'smug'),(1412,'laugh'),(1428,'startle'),(1450,'stunned')])
G.noodle(f15a,1428,1488,sides=(-1,1))
CB(f15b,1430,'startle_recoil',-1,'startle')
puffs('S15_smoke',STC,s,1365,1490,every=12)
fxcard('S15_whistle','fx_steam',(598.6+0.6,-2.9,4.2),1426,22,1.6,s,grow=2.4,rise=1.4)
snow('S15_snow',603.0,2.2,50,1365,1490,15,s)
path(s,[(1365,(606.3,5.4,1.7),(604.6,2.4,0.8)),(1432,(606.2,5.3,1.72),(604.5,2.4,0.85)),(1442,(606.1,5.2,1.9),(600.2,-1.2,1.9)),(1490,(606.0,5.0,1.9),(600.2,-1.2,1.9))])
# ---- S16 (1490-1648): today, every November: kids on the flag-hung quay watch the steamer come in (backs, then they turn); whip right to the saint on his white horse ----
s='S16'; r=S(s)
ST2=steamer('ST2',(1470,-2.9,-0.35),0.0,flags=True)
for f,x in [(1490,1474),(1590,1494),(1648,1495)]: kloc(ST2,f,(x,-2.9,-0.35))
for fc in ST2.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation='LINEAR'
puffs('S16_smoke',ST2,s,1490,1648,every=9)
sn16=char_on('S16_saintB','saint',s,(0,0,0),(1490,1600),'happy',arms=('arm','arm_crozier')); sn16['root'].parent=ST2; sn16['root'].location=(2.2,-0.5,0.98)
look(sn16,1490,'happy',-1); CB(sn16,1540,'wave_hello',-1,'grin')
K16=[]
for i,(k,x,y,arms_) in enumerate([('kidM1',1501.6,1.3,('arm','arm_pennant')),('kidM2',1502.8,1.9,('arm_pennant','arm')),('kidM3',1502.2,0.6,('arm','arm_pennant')),('mum',1500.4,2.1,('arm','arm')),('dad',1504.22,2.76,('arm','arm_camera'))]):
    a_=char_on(f'S16_{k}',k,s,(x,y,0),r,FZ(k,'happy'),arms=arms_); K16.append(a_)   # r9 (verifier: back-of-head discs read as blank faces): faces front from the start
    tf=1556+i*5; drift_faces(a_,1500+i*7,1648,['happy','laugh','open_smile','grin','surprise'],160+i)
CB(K16[0],1530,'victory_up',1,'laugh'); CB(K16[2],1580,'clap',-1,'laugh'); CB(K16[3],1520,'wave_hello',1,'happy')
hW=horse_card('S16_horse','white',s,(1515.0,3.4,0.0),[(1601,(1515.0,3.4,0.0)),(1640,(1510.0,3.4,0.0)),(1648,(1510.0,3.4,0.0))],1601,1648)
sn16h=char_on('S16_saintH','saint',s,(0,0,0),(1601,1648),'proud',arms=('arm','arm_crozier')); rider(sn16h,hW)
for f_ in (1601,1648): arm(sn16h,1,f_,-32); arm(sn16h,-1,f_,-38)
look(sn16h,1601,'proud',-1); fcs(sn16h,[(1601,'proud'),(1626,'wink_grin')])
path(s,[(1490,(1506.4,6.2,2.3),(1498.0,-2.6,0.9)),(1596,(1506.2,6.0,2.4),(1496.5,-2.8,1.1)),   # r14: tilted down 0.6, the caption band no longer crosses dad's chest (row 10 + text over the hero)
(1605,(1506.2,6.0,2.2),(1511.0,3.2,1.8)),(1648,(1506.6,5.6,2.0),(1510.6,3.3,1.8))])
# ---- S17 (1648-1801): "until December fifth": the calendar page tears off to 5; families open their presents ----
s='S17'; r=S(s)
for f,(dz,rx) in [(1676,(0,0)),(1682,(-0.25,-30)),(1690,(-0.9,-80))]: kloc(CAL4,f,(JX-2.6,3.48-0.05*(f>1676),1.8+dz)); krot(CAL4,f,(math.radians(rx),0,0))
J17=[]
for i,(k,x,y,arms_,fc_) in enumerate([('kidM1',-0.6,1.1,('arm','arm_gift'),'manic_grin'),('kidM2',0.2,1.2,('arm_gift','arm'),'laugh'),('mum',1.1,0.6,('arm','arm'),'happy'),('dad',-1.15,1.7,('arm','arm_camera'),'grin')]):
    a_=char_on(f'S17_{k}',k,s,(JX+x,y,0),r,fc_,arms=arms_); J17.append(a_); look(a_,1700,FZ(k,fc_),1 if x<0 else -1)
    drift_faces(a_,1700,1801,['happy','laugh','open_smile','grin','surprise'],170+i)
CB(J17[0],1781,'victory_up',1,'laugh'); CB(J17[1],1786,'victory_up',-1,'laugh'); CB(J17[2],1740,'clap',1,'laugh')
path(s,[(1648,(JX-2.6,2.25,1.8),(JX-2.6,3.48,1.8)),(1698,(JX-2.6,2.35,1.8),(JX-2.6,3.48,1.8)),(1706,(JX+0.3,-3.9,1.6),(JX+0.45,1.0,0.8)),(1801,(JX+0.25,-3.6,1.55),(JX+0.45,1.0,0.8))])
# ---- S18 (1801-1940): payoff: the canal today at night; push to the bookshop window, the poster whole beside the old book; lands on "steamboat" (1911) ----
s='S18'; r=S(s)
m18=char_on('S18_mum','mum',s,(AX2+7.5,5.4,0),r,'happy'); k18=char_on('S18_kidM3','kidM3',s,(AX2+8.4,5.2,0),r,'happy',arms=('arm_gift','arm'))
walk_far(m18,1801,1890,'walk_stroll',-1,'happy'); walk_far(k18,1801,1890,'walk_stroll',-1,'happy')
look(k18,1860,'happy',2)
path(s,[(1801,(AX2+5.2,2.4,2.3),(AX2+3.9,8.0,2.0)),(1911,(PXc,PYc-2.05,PZ+0.05),(PXc,PYc,PZ)),(END,(PXc,PYc-2.0,PZ+0.05),(PXc,PYc,PZ))])
# ======================= ground snap =======================
CHRN=set()
def _ground(x,y,f,z0):
    sc.frame_set(f); dg=bpy.context.evaluated_depsgraph_get(); o_=Vector((x,y,z0+1.2))
    for k in range(40):
        ok,loc,nrm,i,ob,m=sc.ray_cast(dg,o_,Vector((0,0,-1)))
        if not ok: return None
        o_=loc+Vector((0,0,-0.001))
        if ob.name in CHRN or ob.name.endswith('_ink') or ob.get('fly') or ob.hide_render or ob.type!='MESH': continue
        if ob.get('noink') and len(ob.data.vertices)<=4 and not ob.name.startswith(('A_','A2_','B_','C_','C2_','E_','F_','J_')): continue
        if ob.name.startswith(('S','B_page','A_yr','B_song','poster','A2_oldbook','A2_sign','A2_bookstand')) and len(ob.data.vertices)<=4: continue
        if 'snow' in ob.name or ob.name.startswith(('B_desk','B_bdesk','B_bbench','J_sofa','J_gift','A2_bike','A_boat','C_brl','C_crt','A_brl','B_stove')): continue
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
spin_wheels(0,END)
# saints on the moving steamers show only in their own shots' ranges (each is in its shot's CHR_ collection already)
for c_,f_,k_,sd_,fc_ in COMBOS: combo(c_,f_,k_,side=sd_,face=fc_)
print('COMBOS',len(COMBOS)+len(WALKS),len(set([k for _,_,k,_,_ in COMBOS]+[w_[2] for w_ in WALKS])))
# kineticcheck (rules 384-388) on the r1 preview: move 20 %, burst 6.8 %, p90 10 vs floors 80 / 8 / 18. Pushes read as scale, not
# translation, so the calm shots measured ~0 px/f. Every calm shot now also trucks sideways (an arc around its target, parallax),
# k = total sweep as a share of the camera-target distance; signs alternate so neighbouring shots never drift the same way.
def arc(n,k,sign,win=None):
    a_,b_=win or SH[n]; nk=[]
    for kk in PATHS[n]:
        f,cp,tp=kk[:3]
        if a_<=f<=b_:
            t=(f-a_)/max(1,(b_-a_)); dx,dy=tp[0]-cp[0],tp[1]-cp[1]; d=math.hypot(dx,dy) or 1.0; px,py=-dy/d,dx/d; off=k*math.dist(cp,tp)*(t-0.5)*sign
            cp=(cp[0]+px*off,cp[1]+py*off,cp[2])
            tp=(tp[0]+px*off*0.3,tp[1]+py*off*0.3,tp[2])   # kinetic r2: an orbit round a target on the back wall barely moves the picture; truck the target too (60 %)
        nk.append((f,cp,tp)+tuple(kk[3:]))
    L.path(n,nk)
for i,(n,k,w) in enumerate([('S02',0.30,None),('S03',0.15,None),('S05',0.30,None),('S06',0.15,None),('S09',0.15,None),
    ('S10',0.20,None),('S11',0.25,None),('S12',0.20,None),('S14',0.12,None),('S15',-0.12,(1365,1432)),('S17',0.15,(1706,1801))]):   # probes r2: group shots S04/S07/S13/S16 keep their own moves (arcs crossed heads)
    arc(n,k,1 if i%2==0 else -1,w)
sc['air']=json.dumps(sorted(L.AIR))
# r14 (owner Dec 1: every still row passes; row 28 legs 12-15 px, row 7 contour on head+torso): every non-rider character gets the
# split torso/legs cards (lean 0 = same drawing), so the legs card can be inked as a thin tube (pass 8, no silhouette ring), like the arms
import os as _os
for a in ALL:
    if not a.get('rider') and 'split' not in a and _os.path.exists(f"/root/cc/tex/{a['kind']}_btop.png") and _os.path.exists(f"/root/cc/tex/{a['kind']}_blegs.png"):
        L._lean_rig(a)
for a in ALL: finish(a)
# r14 row 19 (rule 355): measured raw faces read G/R .95 B/R .90 (AgX pulls the texture's warmth toward neutral) and the neutral preset
# (245,233,229) sits under the skin mask's saturation floor. Each skin preset's self-lit tint is set so the texture lands near
# G/R .895 B/R .795 before AgX, i.e. Rick's .92/.86 on screen.
import json as _js
_SKT={'rick_warm':(1.0,0.975,1.03),'rick_pink':(1.0,0.994,0.891),'rick_neutral':(1.0,0.941,0.850)}
_CJ=_js.load(open('/root/cc/src/cast.json'))
for _m in bpy.data.materials:
    if '_h_' not in _m.name or not _m.node_tree: continue
    _k=_m.name.split('_h_')[0]; _f=_SKT.get((_CJ.get(_k) or {}).get('skin'))
    if not _f: continue
    for _n in _m.node_tree.nodes:
        if _n.type=='MIX' and _n.blend_type=='MULTIPLY' and getattr(_n,'data_type','')=='RGBA':
            _n.inputs[7].default_value=(L.SKIN_TINT[0]*_f[0],L.SKIN_TINT[1]*_f[1],L.SKIN_TINT[2]*_f[2],1)
# r14 row 19: S10 (the only night beat) lifts the frame ~1.8x in the grade, which pushed the self-lit faces to flat white; its head
# cards get half the skin emission (tested 0.7 / 0.5: 0.5 keeps a light skin tone after the grade). Constant keys per shot.
# r16 row 10: the cylinder falloff painted into the cards (15 %) adds to each shot's own light, so shots read 2-23 %. A per-shot
# correction in the torso shader (multiply by 1 - d*u^1.5 across the card, lit side left, keyed per shot) brings each to ~12.5 %.
_TFD={}   # r18: zeroed while the cards' own shading is re-lit key-left (r17 values were fitted to the two-sided shading)   # from checker 0c8b4e0 on r16: 0.125 - reading
_ntf=0
for _m in bpy.data.materials:
    if not _m.node_tree or not ('_btop' in _m.name or _m.name.startswith('saint_ride')): continue
    _N2=_m.node_tree.nodes; _L2=_m.node_tree.links; _p=_N2.get('Principled BSDF')
    if not _p or not _p.inputs['Base Color'].is_linked: continue
    _src=_p.inputs['Base Color'].links[0].from_socket
    _tc=_N2.new('ShaderNodeTexCoord'); _sx=_N2.new('ShaderNodeSeparateXYZ'); _L2.new(_tc.outputs['UV'],_sx.inputs[0])
    _pw=_N2.new('ShaderNodeMath'); _pw.operation='POWER'; _pw.inputs[1].default_value=1.5; _L2.new(_sx.outputs['X'],_pw.inputs[0])
    _dv=_N2.new('ShaderNodeValue'); _dv.name='TFD'
    _ml=_N2.new('ShaderNodeMath'); _ml.operation='MULTIPLY_ADD'; _L2.new(_pw.outputs[0],_ml.inputs[0]); _L2.new(_dv.outputs[0],_ml.inputs[1]); _ml.inputs[2].default_value=0.0
    _one=_N2.new('ShaderNodeMath'); _one.operation='SUBTRACT'; _one.inputs[0].default_value=1.0; _L2.new(_ml.outputs[0],_one.inputs[1])
    _mx=_N2.new('ShaderNodeMix'); _mx.data_type='RGBA'; _mx.blend_type='MULTIPLY'; _mx.inputs['Factor'].default_value=1.0
    _L2.new(_src,_mx.inputs[6]); _cb=_N2.new('ShaderNodeCombineColor'); [_L2.new(_one.outputs[0],_cb.inputs[i]) for i in range(3)]; _L2.new(_cb.outputs[0],_mx.inputs[7])
    _L2.new(_mx.outputs[2],_p.inputs['Base Color'])
    if _p.inputs['Emission Color'].is_linked and _p.inputs['Emission Color'].links[0].from_socket==_src: _L2.new(_mx.outputs[2],_p.inputs['Emission Color'])
    for n_,(a_,b_) in SH.items():
        _dv.outputs[0].default_value=_TFD.get(n_,0.0); _dv.outputs[0].keyframe_insert('default_value',frame=a_)
    for fc in _m.node_tree.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
    _ntf+=1
print('TORSO_FALLOFF_KEYS',_ntf)
_SKE={'S10':0.5}
_SKS={'S13':(1.0,0.96,0.94)}   # r16 row 19: the S13 lamp-lit room reads the same teacher face too neutral (0.975 / 0.905); per-shot tint key
for _m in bpy.data.materials:
    if '_h_' not in _m.name or not _m.node_tree: continue
    _x=next((n for n in _m.node_tree.nodes if n.type=='MIX' and n.blend_type=='MULTIPLY' and getattr(n,'data_type','')=='RGBA'),None)
    if not _x: continue
    _v0=tuple(_x.inputs[7].default_value)
    for n_,(a_,b_) in SH.items():
        _k=_SKS.get(n_,(1,1,1)); _x.inputs[7].default_value=(_v0[0]*_k[0],_v0[1]*_k[1],_v0[2]*_k[2],1); _x.inputs[7].keyframe_insert('default_value',frame=a_)
    _x.inputs[7].default_value=_v0
for _m in bpy.data.materials:
    if '_h_' not in _m.name or not _m.node_tree: continue
    _e=next((n for n in _m.node_tree.nodes if n.type=='EMISSION' and n.inputs['Color'].is_linked and n.inputs['Color'].links[0].from_node.type=='MIX'),None)
    if not _e: continue
    for n_,(a_,b_) in SH.items():
        _e.inputs['Strength'].default_value=L.SKIN_EMIT*_SKE.get(n_,1.0); _e.inputs['Strength'].keyframe_insert('default_value',frame=a_)
    if _m.node_tree.animation_data and _m.node_tree.animation_data.action:
        for fc in _m.node_tree.animation_data.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
for a in ALL: G.finalize(a)
print('GAGS',G.report())
print('hulls',L.ink())
for o_ in bpy.data.objects:
    if o_.type=='LIGHT' and o_.data.type!='SUN': o_.visible_camera=False
L.render_setup(100,8)
# stills r7: the fixed pale mist haze (0.62,0.68,0.78) x0.42 greyed the night skies; night ranges get a deep blue haze (keyed, constant)
_mx=next(n for n in sc.node_tree.nodes if n.type=='MIX_RGB')
for f in range(0,END+1):
    nt_=any(a<=f<=b for a,b in NIGHT); pv=any(a<=f-1<=b for a,b in NIGHT)
    if f==0 or nt_!=pv:
        _mx.inputs[2].default_value=(0.03,0.05,0.16,1) if nt_ else (0.62,0.68,0.78,1); _mx.inputs[2].keyframe_insert('default_value',frame=f)
for fc in sc.node_tree.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
# RESTYLE rule 433 (H6, owner APPROVED Nov 30 1:24 AM CT) / recipe 1.2: pale sticker rim on characters in dark or busy rooms.
# character matte (IndexOB 7) -> dilate 3 px -> minus the matte -> screen #f5f0e8 at fac 0.24; keyed per shot (0 in daylight exteriors)
RIM_SHOTS={'S02','S05','S06','S07','S10','S11','S13','S17','S18'}; RIM_FAC=0.24
_ni=0
for c_ in bpy.data.collections:
    if not c_.name.startswith('CHR_'): continue
    for o_ in c_.all_objects:
        if o_.type=='MESH' and not o_.name.endswith('_shadow') and '_fx_' not in o_.name and not o_.name.startswith(('fx','S11_gift')) and not o_.get('noink'):
            o_.pass_index=8 if ('_arm' in o_.name or '_body_blegs' in o_.name) else 7; _ni+=1   # r9 (verifier rows 17/28): FX cards get no contour; arms keep their 12-15 px tube (no shadow-side thickening)
for o_ in bpy.data.objects:   # r13 (S10 crozier, verifier r12 (b)): plum arms vanish on the night sky, so the rider's hand and grip never read; in the night shot arms join the matte and get the pale rim like the body
    pass   # r13b: ring on the arms traced the card's soft alpha halo (a stray bowed outline beside the crozier arm); the lifted violet ink alone reads on the night sky
for o_ in bpy.data.objects:   # verifier r13: rimmed plum arms still read hollow on the plum night sky; the rider's arm/mitten ink is lifted to a moonlit violet so the tube and the grip on the crozier read solid
    if o_.type=='MESH' and o_.name.startswith('S10_saint') and '_arm' in o_.name and not o_.name.endswith('_SHW') and o_.data.materials:
        _m=o_.data.materials[0].copy(); _m.name=o_.data.materials[0].name+'_night'
        for _n in _m.node_tree.nodes:
            if _n.type=='EMISSION': _n.inputs['Color'].default_value=(*lin((128,108,160)),1.0)
        o_.data.materials[0]=_m
sc.view_layers[0].use_pass_object_index=True; sc.view_layers[0].pass_alpha_threshold=0.5
_N=sc.node_tree.nodes; _Lk=sc.node_tree.links
_gl=next(n for n in _N if n.type=='GLARE'); _cp=next(n for n in _N if n.type=='COMPOSITE'); _rl=next(n for n in _N if n.type=='R_LAYERS')
_gl.threshold=1.1; _gl.mix=-0.5; _gl.size=7   # recipe 4.3 localized bloom on emitters only
_idm=_N.new('CompositorNodeIDMask'); _idm.index=7; _idm.use_antialiasing=True; _Lk.new(_rl.outputs['IndexOB'],_idm.inputs[0])
# r10 (verifier row 28): IndexOB is filtered, so the soft edge of a thin arm card (index 8) over the set reads as stray 7-pixels;
# every dilate below blew them up into a chain of beads along the arm. A 2 px opening (erode then dilate, min with the original)
# drops anything thinner than ~4 px from the character matte and leaves the body silhouettes as they were.
_oe=_N.new('CompositorNodeDilateErode'); _oe.name='OPENE'; _oe.mode='STEP'; _oe.distance=-2; _Lk.new(_idm.outputs[0],_oe.inputs[0])
_od=_N.new('CompositorNodeDilateErode'); _od.name='OPEND'; _od.mode='STEP'; _od.distance=2; _Lk.new(_oe.outputs[0],_od.inputs[0])
_idc=_N.new('CompositorNodeMath'); _idc.operation='MINIMUM'; _idc.name='IDCLEAN'; _Lk.new(_od.outputs[0],_idc.inputs[0]); _Lk.new(_idm.outputs[0],_idc.inputs[1])
# r11: where a defocused foreground (S06 desk/books) cuts a character, the filtered IndexOB is speckled and the contour became a
# dotted band; a 2 px blur + 0.5 threshold of the matte turns speckle into one clean edge
_ibl=_N.new('CompositorNodeBlur'); _ibl.name='IDBLUR'; _ibl.filter_type='GAUSS'; _ibl.size_x=2; _ibl.size_y=2; _Lk.new(_idc.outputs[0],_ibl.inputs['Image'])
_ith=_N.new('CompositorNodeMath'); _ith.operation='GREATER_THAN'; _ith.inputs[1].default_value=0.5; _Lk.new(_ibl.outputs['Image'],_ith.inputs[0])
class _IDO: outputs=[_ith.outputs[0]]
_idm_raw=_idm; _idm=_IDO
_dil=_N.new('CompositorNodeDilateErode'); _dil.mode='DISTANCE'; _dil.distance=max(1,round(3*sc.render.resolution_percentage/100)); _Lk.new(_idm.outputs[0],_dil.inputs[0])
_sub=_N.new('CompositorNodeMath'); _sub.operation='SUBTRACT'; _sub.use_clamp=True; _Lk.new(_dil.outputs[0],_sub.inputs[0]); _Lk.new(_idm.outputs[0],_sub.inputs[1])
_rim=_N.new('CompositorNodeMath'); _rim.operation='MULTIPLY'; _rim.name='RIM_FAC'; _Lk.new(_sub.outputs[0],_rim.inputs[0])
_scr=_N.new('CompositorNodeMixRGB'); _scr.blend_type='SCREEN'; _scr.inputs[2].default_value=(*lin((245,240,232)),1)
# restyle rows 7/11 (434f, 411b): shadow-side contour thickens to 8-20 px (key from the left in every setup, shadow side right),
# plus a 2 px key-tinted rim on the lit (left) edge inside the silhouette; the pale rim (433) then wraps the thickened outline evenly
_pc=sc.render.resolution_percentage/100
_d5=_N.new('CompositorNodeDilateErode'); _d5.name='SHDIL'; _d5.mode='DISTANCE'; _d5.distance=max(1,round(8*_pc)); _Lk.new(_idm.outputs[0],_d5.inputs[0])
_tr=_N.new('CompositorNodeTranslate'); _tr.name='SHTR'; _tr.inputs['X'].default_value=round(7*_pc); _Lk.new(_d5.outputs[0],_tr.inputs['Image'])
_d4=_N.new('CompositorNodeDilateErode'); _d4.name='EVDIL'; _d4.mode='DISTANCE'; _d4.distance=max(1,round(1*_pc))   # r16: checker 4792674 read lit 9-13 px at 5 -> 1; r14 row 7: lit-side outline read 1-3 px on close-ups (target 4-8), 4 -> 7; r14b 7 read 8.5-9.5, -> 5
_d4.name='EVDIL'; _Lk.new(_idm.outputs[0],_d4.inputs[0])
_mx2=_N.new('CompositorNodeMath'); _mx2.operation='MAXIMUM'; _Lk.new(_tr.outputs['Image'],_mx2.inputs[0]); _Lk.new(_d4.outputs[0],_mx2.inputs[1])
_e1=_N.new('CompositorNodeDilateErode'); _e1.name='SEAMERO'; _e1.mode='STEP'; _e1.distance=-max(1,round(2*_pc)); _Lk.new(_idm.outputs[0],_e1.inputs[0])   # r6: plum overlaps the card's anti-aliased edge (no light seam between card ink and contour, row 7)
_cr=_N.new('CompositorNodeMath'); _cr.operation='SUBTRACT'; _cr.use_clamp=True; _Lk.new(_mx2.outputs[0],_cr.inputs[0]); _Lk.new(_e1.outputs[0],_cr.inputs[1])
_ink=_N.new('CompositorNodeMixRGB'); _ink.blend_type='MIX'; _ink.inputs[2].default_value=(*lin((50,30,58)),1)
_crg=_N.new('CompositorNodeMath'); _crg.operation='MULTIPLY'; _crg.name='CRARM'; _Lk.new(_cr.outputs[0],_crg.inputs[0])
_Lk.new(_crg.outputs[0],_ink.inputs[0]); _Lk.new(_gl.outputs['Image'],_ink.inputs[1])
_un=_N.new('CompositorNodeMath'); _un.operation='MAXIMUM'; _Lk.new(_idm.outputs[0],_un.inputs[0]); _Lk.new(_cr.outputs[0],_un.inputs[1])
_Lk.new(_un.outputs[0],_dil.inputs[0]); _Lk.new(_un.outputs[0],_sub.inputs[1])
_er=_N.new('CompositorNodeDilateErode'); _er.name='LITERO'; _er.mode='STEP'; _er.distance=-max(1,round(6*_pc)); _Lk.new(_idm.outputs[0],_er.inputs[0])   # r5: rim inside the ink line, ink keeps its width on the lit side (434f)
_tl=_N.new('CompositorNodeTranslate'); _tl.name='LITTR'; _tl.inputs['X'].default_value=round(2*_pc); _Lk.new(_er.outputs[0],_tl.inputs['Image'])
_lr=_N.new('CompositorNodeMath'); _lr.operation='SUBTRACT'; _lr.use_clamp=True; _Lk.new(_er.outputs[0],_lr.inputs[0]); _Lk.new(_tl.outputs['Image'],_lr.inputs[1])
_lrm=_N.new('CompositorNodeMath'); _lrm.operation='MULTIPLY'; _lrm.inputs[1].default_value=0.55; _Lk.new(_lr.outputs[0],_lrm.inputs[0])
# r14 row 7: on big close-ups the 2 px lit rim landed INSIDE the card's own ink outline and split it, so the outer lit-side stroke
# read 1.7-2.8 px (target 4-8). The rim now only lights fill pixels (pre-ink luminance above the plum ink), the ink stays one stroke.
_lbw=_N.new('CompositorNodeRGBToBW'); _Lk.new(_gl.outputs['Image'],_lbw.inputs[0])
_lgt=_N.new('CompositorNodeMath'); _lgt.operation='GREATER_THAN'; _lgt.name='LITNOINK'; _lgt.inputs[1].default_value=0.035; _Lk.new(_lbw.outputs[0],_lgt.inputs[0])
_lrk=_N.new('CompositorNodeMath'); _lrk.operation='MULTIPLY'; _Lk.new(_lrm.outputs[0],_lrk.inputs[0]); _Lk.new(_lgt.outputs[0],_lrk.inputs[1])
_lit=_N.new('CompositorNodeMixRGB'); _lit.blend_type='SCREEN'; _lit.name='LITRIM'; _Lk.new(_lrk.outputs[0],_lit.inputs[0]); _Lk.new(_ink.outputs['Image'],_lit.inputs[1])
for n_,(a_,b_) in SH.items():
    _lit.inputs[2].default_value=(*(lin((150,170,230)) if n_=='S10' else lin((255,226,180))),1); _lit.inputs[2].keyframe_insert('default_value',frame=a_)
_a8=_N.new('CompositorNodeIDMask'); _a8.index=8; _a8.use_antialiasing=True; _Lk.new(_rl.outputs['IndexOB'],_a8.inputs[0])
_a8i=_N.new('CompositorNodeMath'); _a8i.operation='SUBTRACT'; _a8i.use_clamp=True; _a8i.inputs[0].default_value=1.0; _Lk.new(_a8.outputs[0],_a8i.inputs[1])
# r16 (S06 seed pair): the pale rim and the shadow ink were also drawn ON an arm card lying next to the torso, where the noisy 7/8 matte
# edge cut random pale gaps into the thick shadow outline (they changed every seed = flicker). Neither is drawn on arm/leg pixels now.
_Lk.new(_a8i.outputs[0],_crg.inputs[1])
_rmg=_N.new('CompositorNodeMath'); _rmg.operation='MULTIPLY'; _Lk.new(_rim.outputs[0],_rmg.inputs[0]); _Lk.new(_a8i.outputs[0],_rmg.inputs[1])
_Lk.new(_rmg.outputs[0],_scr.inputs[0]); _Lk.new(_lit.outputs['Image'],_scr.inputs[1])
# r10 (verifier row 17): every FX card (pass 6) gets the SAME screen-space dark border, 3 px @1080 whatever the card's size,
# and nothing of the character contour/rim chain shows through or under a card (the S15 puff sat on a 10-14 px plum backing)
for o_ in bpy.data.objects:
    if o_.get('fx'):
        o_.pass_index=20; _m=o_.data.materials[0]   # r13: was 6; IndexOB is filtered, so char(7)/set(0) mixes under DOF read as 6 and drew an FX border along the S06 hem. 20 lies above every other index, no mix of others can reach it
        _m=o_.data.materials[0]; _p=_m.node_tree.nodes['Principled BSDF']
        if _p.inputs['Base Color'].is_linked:
            for _l in list(_p.inputs['Base Color'].links): _m.node_tree.links.remove(_l)
            _p.inputs['Base Color'].default_value=(0,0,0,1); _p.inputs['Emission Strength'].default_value=1.0
_fxm=_N.new('CompositorNodeIDMask'); _fxm.index=20; _fxm.use_antialiasing=True; _Lk.new(_rl.outputs['IndexOB'],_fxm.inputs[0])
_fxk=_N.new('CompositorNodeMixRGB'); _fxk.blend_type='MIX'; _Lk.new(_fxm.outputs[0],_fxk.inputs[0]); _Lk.new(_scr.outputs['Image'],_fxk.inputs[1]); _Lk.new(_gl.inputs[0].links[0].from_socket,_fxk.inputs[2])   # pre-glare: no fire bloom on the card fill
_fxd=_N.new('CompositorNodeDilateErode'); _fxd.name='FXDIL'; _fxd.mode='DISTANCE'; _fxd.distance=max(1,round(4*_pc)); _Lk.new(_fxm.outputs[0],_fxd.inputs[0])
_fxr=_N.new('CompositorNodeMath'); _fxr.operation='SUBTRACT'; _fxr.use_clamp=True; _Lk.new(_fxd.outputs[0],_fxr.inputs[0]); _Lk.new(_fxm.outputs[0],_fxr.inputs[1])
_fxi=_N.new('CompositorNodeMixRGB'); _fxi.blend_type='MIX'; _fxi.inputs[2].default_value=(*lin((50,30,58)),1); _Lk.new(_fxr.outputs[0],_fxi.inputs[0]); _Lk.new(_fxk.outputs['Image'],_fxi.inputs[1])
_Lk.new(_fxi.outputs['Image'],_cp.inputs['Image'])
for n_,(a_,b_) in SH.items():
    _rim.inputs[1].default_value=RIM_FAC if n_ in RIM_SHOTS else 0.0; _rim.inputs[1].keyframe_insert('default_value',frame=a_)
for fc in sc.node_tree.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
# r11 (owner Nov 30 + verifier r11): the contour/rim ring was also drawn where a NEARER object (desk, table, books) cuts a
# character, so pupils behind desks read as cut-off stubs with floating feet. Depth gate: a ring pixel is inked only if it is
# farther from camera than the character next to it (inverse depth of the matte, spread by a max filter, vs the pixel's own).
sc.view_layers[0].use_pass_z=True
_dz=_rl.outputs['Depth']
_iz=_N.new('CompositorNodeMath'); _iz.operation='DIVIDE'; _iz.inputs[0].default_value=1.0; _Lk.new(_dz,_iz.inputs[1])
_cz=_N.new('CompositorNodeMath'); _cz.operation='MULTIPLY'; _Lk.new(_iz.outputs[0],_cz.inputs[0]); _Lk.new(_idm.outputs[0],_cz.inputs[1])
_zd=_N.new('CompositorNodeDilateErode'); _zd.name='ZDIL'; _zd.mode='DISTANCE'; _zd.distance=max(1,round(18*_pc)); _Lk.new(_cz.outputs[0],_zd.inputs[0])
_zt=_N.new('CompositorNodeMath'); _zt.operation='MULTIPLY'; _zt.inputs[1].default_value=0.97; _Lk.new(_zd.outputs[0],_zt.inputs[0])
_zv=_N.new('CompositorNodeMath'); _zv.operation='LESS_THAN'; _zv.name='ZVALID'; _Lk.new(_iz.outputs[0],_zv.inputs[0]); _Lk.new(_zt.outputs[0],_zv.inputs[1])
# r13 (verifier r12 eye check, S06 hem): under depth of field IndexOB is DITHERED, not averaged (each pixel keeps one sample's
# index), so where a defocused desk cuts a character the matte is a wide band of salt-and-pepper and its 0.5 line, and the ring
# drawn along it, became a jagged speckled cut. Dither is found as specks: pixels a 2 px opening removes plus holes a 2 px closing fills,
# averaged over 8 px (a clean edge leaves ~0, dither ~0.3-0.5); the ring is dropped there, so the body melts into the blur as in the raw render.
# r15 (seed pair S06: shadow-side contour came and went per seed): where an arm card (index 8) lies along the torso, the filtered index
# between 7 and 8 speckled the index-7 matte and the speck detector dropped the ring there at random. Specks are now found on the
# character union (7 OR 8), so only real DOF dither (character vs set) counts.
_id8=_N.new('CompositorNodeIDMask'); _id8.index=8; _id8.use_antialiasing=True; _Lk.new(_rl.outputs['IndexOB'],_id8.inputs[0])
_idu=_N.new('CompositorNodeMath'); _idu.operation='MAXIMUM'; _Lk.new(_idm_raw.outputs[0],_idu.inputs[0]); _Lk.new(_id8.outputs[0],_idu.inputs[1])
_mb=_N.new('CompositorNodeMath'); _mb.operation='GREATER_THAN'; _mb.inputs[1].default_value=0.5; _Lk.new(_idu.outputs[0],_mb.inputs[0])
def _de(src,d,nm):
    n=_N.new('CompositorNodeDilateErode'); n.name=nm; n.mode='STEP'; n.distance=d; _Lk.new(src,n.inputs[0]); return n.outputs[0]
_opn=_de(_de(_mb.outputs[0],-2,'DTOE'),2,'DTOD'); _cls=_de(_de(_mb.outputs[0],2,'DTCD'),-2,'DTCE')
_r1=_N.new('CompositorNodeMath'); _r1.operation='SUBTRACT'; _r1.use_clamp=True; _Lk.new(_mb.outputs[0],_r1.inputs[0]); _Lk.new(_opn,_r1.inputs[1])
_r2=_N.new('CompositorNodeMath'); _r2.operation='SUBTRACT'; _r2.use_clamp=True; _Lk.new(_cls,_r2.inputs[0]); _Lk.new(_mb.outputs[0],_r2.inputs[1])
_r3=_N.new('CompositorNodeMath'); _r3.operation='ADD'; _Lk.new(_r1.outputs[0],_r3.inputs[0]); _Lk.new(_r2.outputs[0],_r3.inputs[1])
_nb8=_N.new('CompositorNodeBlur'); _nb8.filter_type='GAUSS'; _nb8.size_x=16; _nb8.size_y=16;   # r16: 8 px flagged the thin closing residue in the gap between an arm and the torso (S06 shadow outline bitten away at random per seed); real DOF dither is a wide band
_Lk.new(_r3.outputs[0],_nb8.inputs['Image'])
_nz=_N.new('CompositorNodeMath'); _nz.operation='GREATER_THAN'; _nz.inputs[1].default_value=0.2; _Lk.new(_nb8.outputs['Image'],_nz.inputs[0])
_nzd=_N.new('CompositorNodeDilateErode'); _nzd.name='DITHDIL'; _nzd.mode='DISTANCE'; _nzd.distance=max(1,round(16*_pc)); _Lk.new(_nz.outputs[0],_nzd.inputs[0])
_nzb=_N.new('CompositorNodeBlur'); _nzb.filter_type='GAUSS'; _nzb.size_x=3; _nzb.size_y=3; _Lk.new(_nzd.outputs[0],_nzb.inputs['Image'])
_nok=_N.new('CompositorNodeMath'); _nok.operation='SUBTRACT'; _nok.use_clamp=True; _nok.inputs[0].default_value=1.0; _Lk.new(_nzb.outputs['Image'],_nok.inputs[1])
_zv2=_N.new('CompositorNodeMath'); _zv2.operation='MULTIPLY'; _zv2.name='DITHOK'; _Lk.new(_zv.outputs[0],_zv2.inputs[0]); _Lk.new(_nok.outputs[0],_zv2.inputs[1])
for _src in (_cr,_sub):
    _tos=[l.to_socket for l in _Lk if l.from_node==_src]
    _g=_N.new('CompositorNodeMath'); _g.operation='MULTIPLY'; _Lk.new(_src.outputs[0],_g.inputs[0]); _Lk.new(_zv2.outputs[0],_g.inputs[1])
    for t_ in _tos: _Lk.new(_g.outputs[0],t_)
print('RIM chars',_ni,'shots',sorted(RIM_SHOTS))
for o_ in bpy.data.objects:
    if o_.get('fly') and o_.type=='MESH' and ('sky' in o_.name): o_.pass_index=9
_mm=next(n for n in _N if n.type=='MATH' and n.operation=='MULTIPLY' and n.name!='RIM_FAC' and n.inputs[0].links and n.inputs[0].links[0].from_socket.name=='Mist')
_ids=_N.new('CompositorNodeIDMask'); _ids.index=9; _Lk.new(_rl.outputs['IndexOB'],_ids.inputs[0])
_inv=_N.new('CompositorNodeMath'); _inv.operation='SUBTRACT'; _inv.inputs[0].default_value=1.0; _Lk.new(_ids.outputs[0],_inv.inputs[1])
_mk=_N.new('CompositorNodeMath'); _mk.operation='MULTIPLY'; _Lk.new(_mm.outputs[0],_mk.inputs[0]); _Lk.new(_inv.outputs[0],_mk.inputs[1])
_lt=_N.new('CompositorNodeMath'); _lt.operation='LESS_THAN'; _lt.inputs[1].default_value=0.995; _Lk.new(_rl.outputs['Mist'],_lt.inputs[0])   # Lyon Nov 30: world background (Mist=1) never hazed
_mk2=_N.new('CompositorNodeMath'); _mk2.operation='MULTIPLY'; _Lk.new(_mk.outputs[0],_mk2.inputs[0]); _Lk.new(_lt.outputs[0],_mk2.inputs[1])
_mxh=_mm.outputs[0].links[0].to_node; _Lk.new(_mk2.outputs[0],_mxh.inputs[0])
print('SKY out of mist')
sc.cycles.samples=4; sc.cycles.transparent_max_bounces=8; sc.cycles.diffuse_bounces=1; sc.cycles.max_bounces=3
nsh=0
for c_ in bpy.data.collections:   # rule 367c one shadow system (until the rule 410/429 directional character shadows land from the shared rig)
    if not c_.name.startswith('CHR_'): continue
    for o_ in c_.all_objects:
        if o_.type=='MESH' and o_.visible_shadow: o_.visible_shadow=False; nsh+=1
print('ONE_SHADOW cards off',nsh)
_nfx=0
for o_ in bpy.data.objects:   # dshadow gate S04: steamer smoke puff cards cast moving blotches on the deck (rule 377: cards cast no lamp shadows)
    if o_.type=='MESH' and o_.visible_shadow and any(k in o_.name for k in ('smoke','puff','_fx','fx_','snow','note','whistle','soot','steam')): o_.visible_shadow=False; _nfx+=1
print('FX_SHADOW off',_nfx)
# rules 410/429 (rule 431 default): Stockholm's shared directional shadow twins (shared-rig/dshadow). Outdoor shots: twin faces the sun
# (moon at night, S10); B schoolroom and J living room are soft lamp-lit interiors -> keep the blob (rule 429)
import dshadow as DS
_TS=DS.sun_target(SUN); _IN={'S02','S03','S05','S06','S07','S11','S13','S17'}; _nt=_nb=0
# restyle (matrix row 14, rule 429): interiors get ONE directional shadow from the visible source too, no blob:
# schoolroom = the window sun through the left-wall windows; living room = the fire (S11) / the far lamp (S17)
_TB=DS.lamp_target(bpy.data.objects['B_winsun']); _TJ=DS.lamp_target(bpy.data.objects['J_fireL']); _TJ2=DS.lamp_target(bpy.data.objects['J_lamp1'])
for a in ALL:
    if a['shot'] in _IN: _nt+=DS.attach(a,_TJ if a['shot'] in ('S11','S17') else _TB); _nb+=1   # r8 row 14: S17 shadows from the fire IN frame (was the off-frame lamp)
    else: _nt+=DS.attach(a,_TS)
# ams v3 (verifier row 13): the horses had a soft purple blob while every rider and kid cast a crisp sun shadow.
# Horses get the same directional twin. The rider root is unhooked while the twin is built, so it is not copied twice.
for _hn in ('S10_horse','S16_horse'):
    _h=bpy.data.objects[_hn]; _kids=[(k,k.matrix_parent_inverse.copy()) for k in _h.children if k.type!='MESH']
    for k,_m in _kids: k.parent=None
    _nt+=DS.attach({'root':_h,'shot':_hn[:3],'inst':_hn,'shadow':bpy.data.objects[_hn+'_shadow']},_TS)
    for k,_m in _kids: k.parent=_h; k.matrix_parent_inverse=_m
    for k in _h.children:
        if k.type=='MESH' and not k.name.endswith('_shadow'): k['chr_horse']=1
print('DSHADOW twins cards',_nt,'blob chars',_nb); DS.check_static()
# r5: no self-shadow from the twins. A twin stands at its character's root turned to the light, so half of it sat between the
# light and the character's own cards: a hard vertical shadow split every head and torso (rows 10/19). Light linking per twin light:
# the original light lights everything EXCEPT character cards; a copy lights ONLY character cards and the twins never block it.
_chrc=bpy.data.collections.new('LL_chr_cards'); _twc=bpy.data.collections.new('LL_twins')
for c_ in bpy.data.collections:
    if not c_.name.startswith('CHR_'): continue
    for o_ in c_.all_objects:
        if o_.type!='MESH': continue
        if o_.get('chr_shw') or o_.name.endswith('_SHW'): continue
        if not o_.name.endswith('_shadow') and o_.name not in _chrc.objects: _chrc.objects.link(o_)
for o_ in bpy.data.objects:   # ams v3: horse cards are lit like character cards (their own twin never blocks them)
    if o_.get('chr_horse') and o_.name not in _chrc.objects: _chrc.objects.link(o_)
for o_ in bpy.data.objects:
    if o_.type=='MESH' and (o_.get('chr_shw') or o_.name.endswith('_SHW')) and o_.name not in _twc.objects: _twc.objects.link(o_)
for k_ in _chrc.collection_objects: k_.light_linking.link_state='EXCLUDE'
_chri=bpy.data.collections.new('LL_chr_only')
for o_ in _chrc.objects: _chri.objects.link(o_)
for k_ in _twc.collection_objects: k_.light_linking.link_state='EXCLUDE'
_nl=0
for L_ in [SUN]+[bpy.data.objects[n_] for n_ in ('B_winsun','J_fireL','J_lamp1')]:
    L2=L_.copy(); L2.data=L_.data.copy(); L2.name=L_.name+'_CHR'
    for c_ in L_.users_collection: c_.objects.link(L2)
    if L_.data.animation_data and L_.data.animation_data.action:
        L2.data.animation_data_create(); L2.data.animation_data.action=L_.data.animation_data.action
    L_.light_linking.receiver_collection=_chrc
    L2.light_linking.receiver_collection=_chri; L2.light_linking.blocker_collection=_twc; _nl+=1
print('LIGHTLINK lights',_nl,'char cards',len(_chrc.objects),'twins',len(_twc.objects))
# ams v3 (owner's-eye pass): after the S16 whip the C2_lamp3 cap sat right behind the saint's mitre (~54.5 s).
# That lamp is only in frame after the whip, so it is hidden for 1597-1648 and nowhere else.
_nl3=0
for o_ in bpy.data.objects:
    if o_.name.startswith('C2_lamp3') and o_.type=='MESH':
        for f_,h_ in ((1596,o_.hide_render),(1597,True),(1648,True),(1649,o_.hide_render)):
            o_.hide_render=h_; o_.keyframe_insert('hide_render',frame=f_)
        o_.hide_render=False; _nl3+=1
print('S16_LAMP3_HIDDEN',_nl3)
bpy.ops.wm.save_as_mainfile(filepath='/root/cc/blend/ams.blend'); print('SCENE_OK all')
