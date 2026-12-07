# Flat 2D cut-out cast, Rick construction: round cream head, monoline dark outline (~2.3 % of head width), drawn face,
# bean/stick body with one costume cue, flat colour blocks + soft gradient + fabric lines. Our own designs.
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import json, math
import expressions as X   # Rick-style expression library (opt-in per character via cast.json "library")
T='/root/cc/tex/'; K=(50,28,42,255); SK=(251,244,241,255); OUT=15   # r8 (owner Nov 20: clone Rick's characters): pure white heads like Rick's. r8b (guide v1.3 x.3): dark plum ink, never pure black; 27 px on an 800 px disc = 3.4 % lit side
def new(w,h): im=Image.new('RGBA',(w,h),(0,0,0,0)); return im,ImageDraw.Draw(im)
def dk(c,f=0.75): return tuple(int(v*f) for v in c[:3])+(255,)
CX,CY=512,540
def eyes(d,kind,cy=520,gap=108,glasses=None):   # r8b: centres 27 % of head width apart (216 px of 800)
    if kind in X.EYES:
        X.eyes(d,kind,K,cy,gap); kind='_lib'
    for sx in(-1,1):
        x=CX+sx*gap
        if kind=='dot': d.ellipse([x-33,cy-50,x+33,cy+50],fill=K)   # r8b: 100 px tall = 12.5 % of head width
        elif kind=='wide': d.ellipse([x-56,cy-56,x+56,cy+56],fill=(255,255,255,255),outline=K,width=13); d.ellipse([x-20,cy-20,x+20,cy+20],fill=K)
        elif kind=='tiny': d.ellipse([x-14,cy-14,x+14,cy+14],fill=K)
        elif kind=='up': d.ellipse([x-33,cy-62,x+33,cy+38],fill=K)
        elif kind=='side': d.ellipse([x-2,cy-50,x+62,cy+50],fill=K)
        elif kind=='squeeze': d.line([x-40*sx,cy-30,x+34*sx,cy],fill=K,width=19); d.line([x+34*sx,cy,x-40*sx,cy+30],fill=K,width=19)
        elif kind=='half': d.chord([x-38,cy-38,x+38,cy+38],0,180,fill=K); d.line([x-48,cy,x+48,cy],fill=K,width=16)
        elif kind=='happy': d.arc([x-48,cy-24,x+48,cy+54],200,340,fill=K,width=18)
        elif kind=='closed': d.line([x-44,cy+4,x+44,cy+4],fill=K,width=17)
        elif kind=='swirl':
            for rr in (44,28,12): d.arc([x-rr,cy-rr,x+rr,cy+rr],0,300,fill=K,width=8)
        elif kind=='wink':
            if sx<0: d.arc([x-44,cy-20,x+44,cy+30],200,340,fill=K,width=17)
            else: d.ellipse([x-33,cy-50,x+33,cy+50],fill=K)
        if glasses: d.ellipse([x-74,cy-66,x+74,cy+66],outline=glasses,width=12)
    if glasses: d.line([CX-51,cy-6,CX+51,cy-6],fill=glasses,width=11)
def brows(d,kind,cy=405,gap=108):
    if kind in X.BROWS: return X.brows(d,kind,K,cy,gap)
    for sx in(-1,1):
        x=CX+sx*gap
        if kind=='flat': d.line([x-52,cy,x+52,cy],fill=K,width=30)
        elif kind=='angry': d.line([x-52*sx,cy-24,x+52*sx,cy+20],fill=K,width=32)
        elif kind=='up': d.line([x-52,cy-36,x+52,cy-36],fill=K,width=30)
        elif kind=='worry': d.line([x-52*sx,cy+16,x+52*sx,cy-26],fill=K,width=30)
        elif kind=='raise': yy=cy-(46 if sx>0 else 0); d.line([x-52,yy,x+52,yy-(8 if sx>0 else 0)],fill=K,width=30)
        elif kind=='none': pass
def mouth(d,kind,cy=715,cx=CX):
    if kind in X.MOUTHS: return X.mouth(d,kind,K,cy,cx)
    R=(110,28,34,255)
    if kind=='line': d.line([cx-52,cy,cx+52,cy],fill=K,width=17)
    elif kind=='smile': d.arc([cx-82,cy-64,cx+82,cy+44],25,155,fill=K,width=17)
    elif kind=='grin': d.chord([cx-96,cy-50,cx+96,cy+70],0,180,fill=(255,255,255,255),outline=K,width=14); d.line([cx-90,cy+8,cx+90,cy+8],fill=K,width=8)
    elif kind=='smirk': d.arc([cx-82,cy-74,cx+62,cy+26],20,110,fill=K,width=17)
    elif kind=='O': d.ellipse([cx-40,cy-48,cx+40,cy+48],fill=R,outline=K,width=13)
    elif kind=='o': d.ellipse([cx-24,cy-26,cx+24,cy+26],fill=R,outline=K,width=12)
    elif kind=='open': d.chord([cx-80,cy-50,cx+80,cy+80],0,180,fill=R,outline=K,width=13); d.rectangle([cx-60,cy+12,cx+60,cy+26],fill=(255,255,255,255))
    elif kind=='wide': d.rounded_rectangle([cx-90,cy-40,cx+90,cy+70],40,fill=R,outline=K,width=13); d.rectangle([cx-70,cy-30,cx+70,cy-14],fill=(255,255,255,255))
    elif kind=='wavy': d.line([(cx-68,cy),(cx-34,cy-16),(cx,cy),(cx+34,cy-16),(cx+68,cy)],fill=K,width=15,joint='curve')
    elif kind=='grit':
        d.rounded_rectangle([cx-98,cy-38,cx+98,cy+38],18,fill=(255,255,255,255),outline=K,width=13)
        for i in range(-2,3): d.line([cx+i*35,cy-38,cx+i*35,cy+38],fill=K,width=8)
    elif kind=='laugh':
        d.chord([cx-108,cy-78,cx+108,cy+98],0,180,fill=R,outline=K,width=13)
        d.rectangle([cx-84,cy+12,cx+84,cy+34],fill=(255,255,255,255)); d.ellipse([cx-38,cy+44,cx+38,cy+84],fill=(220,90,100,255))
    elif kind=='frown': d.arc([cx-78,cy-4,cx+78,cy+88],205,335,fill=K,width=17)
    elif kind=='whistle': d.ellipse([cx-30,cy-30,cx+30,cy+30],fill=R,outline=K,width=12); d.rounded_rectangle([cx-18,cy-10,cx+110,cy+26],10,fill=(200,200,210,255),outline=K,width=10); d.ellipse([cx+80,cy-20,cx+150,cy+46],fill=(200,200,210,255),outline=K,width=10)
def extras(d,kind):
    if 'sweat' in kind: d.polygon([(800,320),(770,400),(830,400)],fill=(120,190,255,255)); d.ellipse([768,372,832,436],fill=(120,190,255,255),outline=K,width=8)
    if 'blush' in kind: pass   # r8: Rick's faces carry no blush
    if 'puff' in kind:
        for x in(300,724): d.ellipse([x-80,600,x+80,740],fill=(250,180,170,170))
    if 'tear' in kind: d.ellipse([370,580,410,640],fill=(120,190,255,255),outline=K,width=6)
    if 'angryfill' in kind: pass
    X.extras(d,kind,K)   # library extras: tears, tear1, blushR, vein, zzz, shades, sweat2
C=X.expand(json.load(open('/root/cc/src/cast.json')))
TRACES=json.load(open('/root/cc/src/rick_face_traces.json'))
FEATDY=77; MOUTHUP=65; BROWUP=55; MOUTHCY=715-MOUTHUP; FHDY=FEATDY+105-MOUTHUP   # Dec 5 measured Rick feature placement (RICK_HEAD_BODY_MEASURE.md)
FH_JAW=('stubbledots','whitebeard','fullbeard')
FRONT_EYE_DX=None   # set below from the front-facing neutral trace
def _fh_fit(fh,kind,tr,feat,TD,gap=22):
    """Dec 5 owner 10:33Z: "facial hair must not affect how an expression is interpreted ... mustaches are getting in the way of
    facial expressions and mouths". The face's real mouth (traced polys, or our drawn mouth band) is found first; a moustache is then
    moved so its bottom sits `gap` px ABOVE the mouth's top edge and centred on the mouth (Rick's moustaches follow off-centre mouths),
    shrunk if it would reach the eyes, and dropped if it cannot fit (the expression wins). Jaw items (stubble, beards) keep their place
    but are cleared from the mouth area plus a margin, so the mouth reads on its own."""
    M=Image.new('L',(1024,1024),0); md=ImageDraw.Draw(M); eyeb=None; EB=[]
    if tr is not None:
        _ey,_eyy,_mo=_classify(tr); _mid=[id(p_) for p_ in _mo]
        for p_ in tr['polys']:
            cy_=sum(q[1] for q in p_['pts'])/len(p_['pts'])
            if id(p_) in _mid: md.polygon([(q[0]+TD,q[1]) for q in p_['pts']],fill=255)
            elif cy_>430: yb_=max(q[1] for q in p_['pts']); eyeb=yb_ if eyeb is None else max(eyeb,yb_); EB.append((min(q[0] for q in p_['pts'])+TD,max(q[0] for q in p_['pts'])+TD,yb_))
    else:
        fa=feat.getchannel('A'); y0=MOUTHCY-130
        M.paste(fa.crop((0,y0,1024,1024-FEATDY)),(TD,y0+FEATDY))
        eb=fa.crop((0,380,1024,y0)).getbbox(); eyeb=(380+eb[3]+FEATDY) if eb else None
    mb=M.getbbox()
    if mb is None: return fh
    if kind in FH_JAW:
        from PIL import ImageFilter
        clr=M.filter(ImageFilter.MaxFilter(41)); a_=fh.getchannel('A'); a_=ImageChops.subtract(a_,clr); fh=fh.copy(); fh.putalpha(a_); return fh
    from PIL import ImageFilter
    A_=np.array(fh.getchannel('A'))>8; rows=np.nonzero(A_.any(1))[0]
    if len(rows)==0: return fh
    brk=np.nonzero(np.diff(rows)>6)[0]; r_end=rows[brk[0]] if len(brk) else rows[-1]   # first block from the top = the moustache
    stache=fh.copy(); jaw=fh.copy()
    stache.paste((0,0,0,0),(0,int(r_end)+1,1024,1024)); jaw.paste((0,0,0,0),(0,0,1024,int(r_end)+1))
    clr=M.filter(ImageFilter.MaxFilter(31))
    out=Image.new('RGBA',(1024,1024),(0,0,0,0))
    if jaw.getbbox(): a_=ImageChops.subtract(jaw.getchannel('A'),clr); jaw.putalpha(a_); out.alpha_composite(jaw)   # goatee/chin parts stay, mouth cleared
    fb=stache.getbbox()
    if fb is None: return out
    AF={'droop':0.45,'curled':0.8,'walrus':0.8}.get(kind,1.0)   # share of the moustache height that must sit above the mouth (droop ends frame it)
    # Dec 5 owner 13:45Z: on a turned/tilted face (organbuilder smile) the moustache must follow the face's angle, not sit central.
    # Face axis from the two EYES (roundest shapes in the eye band): tilt = eye-line angle; foreshortening = eye spacing / front spacing.
    ang=0.0; fsx=1.0; EY=[]
    if tr is not None:
        EY=[(e[1]+TD,e[2],e[3]*e[4],e[5]) for e in _ey]
        if len(EY)==2:
            (x1,y1,_,_),(x2,y2,_,_)=sorted(EY)
            ang=max(-25.0,min(25.0,math.degrees(math.atan2(y2-y1,x2-x1)))); fsx=max(0.7,min(1.0,abs(x2-x1)/FRONT_EYE_DX))
    Ma=np.array(M)>0; ys_,xs_=np.nonzero(Ma); mx=float(xs_.mean())   # mouth centroid, not its box: lopsided smiles pull it
    fw,fh_=fb[2]-fb[0],fb[3]-fb[1]
    piece=stache.crop(fb)
    if fsx<1: piece=piece.resize((max(1,int(fw*fsx)),fh_),Image.LANCZOS); fw=piece.size[0]
    def _mtop(x0,x1):   # mouth top edge under the moustache's own span (a tilted mouth is higher on one side)
        cols=Ma[:,max(0,int(x0)):min(1024,int(x1))]; r=np.nonzero(cols.any(1))[0]; return int(r[0]) if len(r) else mb[1]
    mt=_mtop(mx-fw/2,mx+fw/2)
    if EB:
        _o=[yb for x0,x1,yb in EB if x1>mx-fw*0.4 and x0<mx+fw*0.4]; eyeb=max(_o) if _o else min(yb for _,_,yb in EB)
    if tr is not None and len(EY)==2 and min(EY[0][0],EY[1][0])-20<mx<max(EY[0][0],EY[1][0])+20:   # between the eyes: both eyes bound it (no moustache in the nose gap)
        (ex1,_,_,eb1),(ex2,_,_,eb2)=sorted(EY); _t=(mx-ex1)/max(ex2-ex1,1)
        eyeb=eb1+(eb2-eb1)*max(0.0,min(1.0,_t))   # the eye line is tilted on turned faces: its height right above the moustache
    top_lim=(eyeb+14) if eyeb else 520
    room=(mt-gap)-top_lim
    if room<14: return out   # no space between eyes and mouth: the expression wins
    sv=min(1.0,room/float(AF*fh_)); sv=max(sv,0.35); sw=1.0 if sv>=1 else max(sv,0.8)
    if sv<1: piece=piece.resize((max(1,int(fw*sw)),max(1,int(fh_*sv))),Image.LANCZOS); fw,fh_=piece.size
    if abs(ang)>1.5: piece=piece.rotate(-ang,resample=Image.BICUBIC,expand=True); fw,fh_=piece.size
    if mt-gap-AF*fh_<top_lim-4:   # still reaches the eyes after squash + tilt: shrink to fit, or leave it off
        k_=(mt-gap-top_lim)/float(AF*fh_)
        if k_<0.3: return out
        piece=piece.resize((max(1,int(fw*max(k_,0.8))),max(1,int(fh_*k_))),Image.LANCZOS); fw,fh_=piece.size
    ly=Image.new('RGBA',(1024,1024),(0,0,0,0)); ly.alpha_composite(piece,(int(mx-fw/2),int(mt-gap-AF*fh_)))
    ly.putalpha(ImageChops.subtract(ly.getchannel('A'),M.filter(ImageFilter.MaxFilter(2*gap-1))))   # never touches the mouth
    out.alpha_composite(ly)
    return out
def _mirror_trace(t,side):
    """3/4 trace for a turn to `side`: mirrored if Rick's frame turned the other way, then re-centred (the turn slide TD is added by head())."""
    P=t['polys'] if t.get('side',side)==side else [dict(p,pts=[[1024-q[0],q[1]] for q in p['pts']]) for p in t['polys']]
    cx=sum(sum(q[0] for q in p['pts'])/len(p['pts']) for p in P)/len(P); d=512-cx
    return dict(t,side=side,polys=[dict(p,pts=[[q[0]+d,q[1]] for q in p['pts']]) for p in P])
def _pinfo(p):
    xs=[q[0] for q in p['pts']]; ys=[q[1] for q in p['pts']]
    return sum(xs)/len(xs),sum(ys)/len(ys),max(xs)-min(xs),max(ys)-min(ys),max(ys),min(ys)
def _classify(t):
    """Dec 5: eyes = the two largest roundish shapes in the face's upper-middle (60+ px apart); mouth = everything whose centre is 70+ px
    below the eye line (a fixed y threshold mis-read low eyes / high mouths: shock's O mouth sat at 678 and the moustache went between the eyes)."""
    P=[(p,)+_pinfo(p) for p in t['polys']]
    cand=sorted([e for e in P if 430<e[2]<670 and e[3]>8 and e[4]/max(e[3],1)>0.45],key=lambda e:-e[3]*e[4])
    eyes=[]
    for e in cand:
        if not eyes or all(abs(e[1]-x[1])>45 and abs(e[2]-x[2])<90 and e[3]*e[4]>0.3*x[3]*x[4] for x in eyes): eyes.append(e)   # a second eye is near level and similar in size (look_up's mouth blob is not an eye)
        if len(eyes)==2: break
    ey=sum(e[2] for e in eyes)/len(eyes) if eyes else 560
    eid=[id(e[0]) for e in eyes]
    mouth=[e[0] for e in P if id(e[0]) not in eid and ((e[2]>ey+70 and e[6]>ey) or e[2]>700)]
    return eyes,ey,mouth
def _two_eyes(EY):   # largest round shape, then the largest one at least 60 px away in x (eye whites and pupils share a centre)
    if not EY: return []
    for e in EY[1:]:
        if abs(e[0]-EY[0][0])>60: return [EY[0],e]
    return [EY[0]]
def _front_eye_dx():
    t=TRACES.get('neutral'); EY=[]
    for p_ in t['polys']:
        xs=[q[0] for q in p_['pts']]; ys=[q[1] for q in p_['pts']]; cy_=sum(ys)/len(ys); w_,h_=max(xs)-min(xs),max(ys)-min(ys)
        if 430<cy_<=680 and w_>8 and h_/max(w_,1)>0.45: EY.append((sum(xs)/len(xs),w_*h_))
    EY=_two_eyes(sorted(EY,key=lambda e:-e[-1])); return abs(EY[0][0]-EY[1][0]) if len(EY)==2 else 230.0
FRONT_EYE_DX=_front_eye_dx()
def head(name,fk):
    c=C[name]; e,b,m=c['faces'][fk][:3]; ex=c['faces'][fk][3] if len(c['faces'][fk])>3 else ''
    _tb=fk.split('@')[0]; _tr=TRACES.get(_tb) if not c.get('glasses') and not c.get('no_trace') else None
    if _tr is not None and '@' in fk and fk.split('@')[1] in ('L2','L3','R2','R3') and TRACES.get(_tb+'_3q'):   # Dec 5 owner 13:45Z: turned faces use Rick's own 3/4 trace
        _tr=_mirror_trace(TRACES[_tb+'_3q'],fk.split('@')[1][:1])
    _mdy=0
    if _tr is not None:   # facial hair follows the TRACED mouth (its top edge), not our drawn mouth line
        _mp=_classify(_tr)[2]
        if _mp: _mdy=int(min(q[1] for p in _mp for q in p['pts'])-(MOUTHCY+FEATDY-20))
    im,d=new(1024,1024); hair=tuple(c.get('hair',(60,40,30)))+(255,)
    hs=c.get('hairstyle','short') if not c.get('rick') else 'none'   # Rick characters bring their own traced hair
    HD=c.get('hairdo'); TD=X.turn_dx(c,ex); PT,PB=X.pads(c); PB=PB+FHDY if PB else PB   # library round 3: PT/PB = extra texture rows for tall hats, hair and beards
    #   # library round 2: Rick hairstyles; TD = face slide toward the turned side
    if HD: hs='_hairdo'; X.hairdo_back(d,HD,hair,K)
    if hs=='bun': d.ellipse([382,40,642,280],fill=hair,outline=K,width=OUT)
    if hs=='bob': d.rounded_rectangle([70,200,954,800],250,fill=hair,outline=K,width=OUT)   # ldn: approved M1 side-part bob, back hair to the jaw
    if hs=='long': d.rounded_rectangle([100,260,924,980],200,fill=hair,outline=K,width=OUT)
    if hs=='mullet': d.rounded_rectangle([170,320,854,1010],140,fill=hair,outline=K,width=OUT)   # back hair, crown to shoulders
    if hs=='tied': d.rounded_rectangle([150,250,874,1000],180,fill=hair,outline=K,width=OUT)   # cc: long hair falling behind the shoulders
    if hs=='white': d.rounded_rectangle([130,300,894,860],200,fill=hair,outline=K,width=OUT)   # cc: old man's white hair at the sides
    if hs=='perm':
        for a in range(0,360,30): x=CX+380*math.cos(math.radians(a)); y=500+360*math.sin(math.radians(a))*0.95; d.ellipse([x-120,y-120,x+120,y+120],fill=hair,outline=K,width=OUT)
    skin=tuple(X.skin_rgb(c.get('skin'),SK[:3]))+(255,)   # library round 4: 'skin' may name a Rick skin preset (X.SKIN)
    # r8b (guide v1.3 x.3): ink 3.4 % of head width toward the light (upper right), 6 % away from it and under the chin
    d.polygon(EGG,fill=K); d.polygon(EGG_IN,fill=skin)   # rule 543 egg head (was circle [112,140,912,940])
    head_shade(im,skin); d=ImageDraw.Draw(im)
    # r9 (RENDER_SPEC_v1.4 A: eyes centred ~69 % up the head): hair and hats are drawn on their own layer and squashed to the top 40 % of the
    # head (x0.6 from the top), the face features on a layer moved up 105 px (eyes at 65.6 % up)
    if 'angryfill' in ex: 
        ov=Image.new('RGBA',(1024,1024),(0,0,0,0)); od=ImageDraw.Draw(ov); od.polygon(EGG_IN,fill=(170,60,170,120)); im.alpha_composite(ov); d=ImageDraw.Draw(im)
    if 'gloom' in ex or 'redglow' in ex: X.pre(im,ex); d=ImageDraw.Draw(im)   # library: rage gloom on the head top
    PRE=im.copy() if c.get('hat3d') else None   # library round 3: head before any front hair, to undo hair under a hat
    if hs in('short','bald','bun','mullet','tied','white','bob'):   # r9: hairlines raised with the features (hair ends ~285, brows at 300)
        if hs=='short': d.chord([150,150,874,420],180,360,fill=hair,outline=K,width=OUT)
        if hs=='bun': d.chord([150,150,874,410],180,360,fill=hair,outline=K,width=OUT)
        if hs=='bald':
            for sx in(-1,1): d.chord([CX+sx*390-100,300,CX+sx*390+100,580],90 if sx>0 else 270,270 if sx>0 else 450,fill=hair)
        if hs=='mullet': d.chord([150,150,874,420],180,360,fill=hair,outline=K,width=OUT)
        if hs=='tied': d.chord([150,150,874,420],180,360,fill=hair,outline=K,width=OUT)
        if hs=='white': d.chord([200,160,824,380],180,360,fill=hair,outline=K,width=OUT)
        if hs=='bob':   # ldn M1: crown cap with a side part, fringe swept to one side
            d.chord([140,140,884,440],180,360,fill=hair,outline=K,width=OUT); d.pieslice([150,150,700,560],185,290,fill=hair,outline=K,width=OUT-4)
            d.arc([330,175,760,420],200,245,fill=tuple(min(255,int(v*1.4)+30) for v in hair[:3])+(255,),width=10)
    if HD: X.hairdo(d,HD,hair,K,dx=TD//3)
    base=im; im,d=new(1024,1024)   # hats on their own layer, squashed x0.6 from the top (peaks end <= 245)
    hat=c.get('hat')
    if hat=='cop':
        d.chord([140,60,884,400],180,360,fill=(28,36,70,255),outline=K,width=OUT); d.rectangle([150,230,874,300],fill=(28,36,70,255),outline=K,width=OUT)
        d.chord([180,270,844,400],0,180,fill=(20,20,26,255),outline=K,width=OUT)   # peak; r8b (round-7 C4: brows were drawn on the dark peak): peak ends at y 400, brows sit below it
        d.polygon([(CX,130),(CX+44,175),(CX+30,225),(CX-30,225),(CX-44,175)],fill=(214,180,80,255),outline=K)  # plain shield, no text
    if hat=='flatcap': d.chord([150,140,874,480],180,360,fill=(90,90,96,255),outline=K,width=OUT); d.chord([200,300,760,400],0,180,fill=(70,70,76,255),outline=K,width=OUT)
    if hat=='ladyhat': d.ellipse([60,250,964,380],fill=(150,40,60,255),outline=K,width=OUT); d.chord([230,90,794,420],180,360,fill=(150,40,60,255),outline=K,width=OUT); d.ellipse([680,150,780,250],fill=(240,200,80,255),outline=K,width=10)
    if hat=='beanie': d.chord([140,110,884,460],180,360,fill=tuple(c['scarf'])+(255,),outline=K,width=OUT); d.ellipse([462,60,562,160],fill=(250,250,250,255),outline=K,width=12)
    if hat=='fedora': d.ellipse([90,300,934,400],fill=(80,60,44,255),outline=K,width=OUT); d.rounded_rectangle([250,90,774,350],60,fill=(80,60,44,255),outline=K,width=OUT); d.rectangle([250,280,774,330],fill=(40,30,24,255))
    if hat=='capotain':   # cc: Pilgrim's tall felt hat (tapered crown, flat brim, plain band; no buckle: buckles are a later myth)
        hc=tuple(c.get('hatc',(40,34,36)))+(255,)
        d.ellipse([70,300,954,420],fill=hc,outline=K,width=OUT); d.polygon([(250,360),(300,0),(724,0),(774,360)],fill=hc,outline=K); d.line([(250,360),(300,0),(724,0),(774,360)],fill=K,width=OUT)
        d.rectangle([262,270,762,330],fill=dk(hc,0.6),outline=K,width=10)
    if hat=='knit': d.chord([140,110,884,460],180,360,fill=tuple(c.get('hatc',(150,40,40)))+(255,),outline=K,width=OUT); d.rectangle([150,330,874,400],fill=dk(tuple(c.get('hatc',(150,40,40))),0.75)+(255,) if False else (120,32,32,255),outline=K,width=10)
    if hat=='tricorn':
        hc=(40,34,40,255); d.chord([200,100,824,420],180,360,fill=hc,outline=K,width=OUT)
        d.polygon([(40,380),(512,250),(984,380),(512,330)],fill=hc,outline=K); d.line([(40,380),(512,250),(984,380),(512,330),(40,380)],fill=K,width=OUT)
        d.line([(80,372),(512,262),(944,372)],fill=(200,170,90,255),width=10)
    if hat=='sunhat': hc=(236,214,150,255); d.ellipse([20,300,1004,420],fill=hc,outline=K,width=OUT); d.chord([230,90,794,420],180,360,fill=hc,outline=K,width=OUT); d.rectangle([236,300,788,340],fill=(60,110,150,255))
    if hat=='cap': hc=tuple(c.get('hatc',(40,90,140)))+(255,); d.chord([150,120,874,440],180,360,fill=hc,outline=K,width=OUT); d.chord([420,330,980,420],180,360,fill=hc,outline=K,width=OUT)
    top=im.resize((1024,int(1024*0.6)),Image.LANCZOS); im=base
    if c.get('hat_tilt') or TD:   # library round 2: hats sit tilted and slide a little with the turn (Rick #24 trucker, #03 bowler)
        tl=Image.new('RGBA',(1024,1024),(0,0,0,0)); tl.alpha_composite(top,(0,0)); top=tl.rotate(-c.get('hat_tilt',0),resample=Image.BICUBIC,center=(CX,180),translate=(TD//2,0))
    im.alpha_composite(top,(0,0)); top=None
    HAT=None
    if c.get('hat3d'):   # library round 3: Rick-proportioned hat on a padded layer, composited last; hair above its brim removed
        HAT,_by=X.hat3d_layer(c['hat3d'],c.get('hatcol',(80,60,44)),K,tilt=c.get('hat_tilt',0),dx=TD//2,col2=c.get('hatcol2'),top=PT,bottom=PB)
        HREG=X.hat_region(HAT); X.restore_under_hat(im,PRE,HREG.crop((0,PT,1024,PT+1024)))
    _FH=None; _TL=None
    if c.get('fhair'): _fh=Image.new('RGBA',(1024,1024),(0,0,0,0)); X.fhair(_fh,c['fhair'],c.get('fhaircol',c.get('hair',(60,40,30))),K,dx=TD); _FH=_fh   # Dec 5 owner 10:33Z: placed later by _fh_fit, clear of the mouth
    if _FH is not None and _tr is not None and c['fhair'] not in FH_JAW:   # Dec 5 owner 13:45Z round 3: make ROOM for the moustache
        # instead of squashing it to a sliver: Rick's moustached faces carry the mouth lower (17_004, 22_005, 04_007), so the traced
        # mouth slides down (max 70 px, chin limit 850) until the moustache fits between the eyes and the mouth at >= 75 % height.
        _ey_,_eyy_,_mo_=_classify(_tr)
        if _mo_ and _ey_:
            _A=np.array(_FH.getchannel('A'))>8; _r=np.nonzero(_A.any(1))[0]
            if len(_r):
                _b=np.nonzero(np.diff(_r)>6)[0]; _h=(_r[_b[0]] if len(_b) else _r[-1])-_r[0]
                _af={'droop':0.45,'curled':0.8,'walrus':0.8}.get(c['fhair'],1.0)
                _mt=min(q[1] for p_ in _mo_ for q in p_['pts']); _mbot=max(q[1] for p_ in _mo_ for q in p_['pts'])
                _eb=max(e_[5] for e_ in _ey_)
                _sh=int(max(0,min(70,850-_mbot,(_af*_h*0.75+22+14)-(_mt-_eb))))
                if _sh>0:
                    _mid_=set(id(p_) for p_ in _mo_)
                    _tr=dict(_tr,polys=[dict(p_,pts=[[q[0],q[1]+_sh] for q in p_['pts']]) if id(p_) in _mid_ else p_ for p_ in _tr['polys']])
    feat,d=new(1024,1024)
    if _tr is not None:   # Dec 5 owner "I want everything copied": Rick's own eye/brow/mouth shapes traced from his frames (rick_face_traces.json)
        _tl=Image.new('RGBA',(1024,1024),(0,0,0,0)); _td=ImageDraw.Draw(_tl)
        for _p in _tr['polys']: _td.polygon([tuple(q) for q in _p['pts']],fill=K if _p['fill']=='K' else tuple(_p['fill'])+(255,))
        _TL=_tl   # composited after the facial hair (_fh_fit)
    FS=X.feat_scale(c)   # library round 4 (owner OK 00:20Z Nov 23): Rick-sized eyes / brows / mouth
    _gl=(tuple(c['glasses'])+(255,)) if c.get('glasses') else None; _bk=b if hat not in('cop','flatcap','fedora','beanie','ladyhat','capotain','tricorn','knit','cap','sunhat') or b!='up' else 'flat'
    if _tr is not None: pass
    elif FS:
        X.scaled(feat,lambda dd: eyes(dd,e,glasses=_gl),X.EYE_BOXES,FS[0]); X.scaled(feat,lambda dd: brows(dd,_bk,cy=405-BROWUP),[(x,y-BROWUP,r) for x,y,r in X.BROW_BOXES],FS[1]); d=ImageDraw.Draw(feat)
    else:
        eyes(d,e,glasses=_gl); brows(d,_bk,cy=405-BROWUP)
    MSIDE=X.mouth_side(c,ex)   # library round 3: per-face mouthL/mouthR/lookL/lookR tokens override mouth_side
    if _tr is not None: pass
    elif FS:
        _ml,_md=new(1024,1024); X.scaled(_ml,lambda dd: mouth(dd,m,cy=MOUTHCY),X.MOUTH_BOXES,FS[2]); feat.alpha_composite(X.mouth_set(_ml,m,MSIDE,cy=MOUTHCY)); d=ImageDraw.Draw(feat)
    elif MSIDE: feat.alpha_composite(X.mouth_layer(mouth,m,MSIDE,cy=MOUTHCY)); d=ImageDraw.Draw(feat)   # library round 2: Rick's off-centre, lopsided mouths
    else: mouth(d,m,cy=MOUTHCY)
    if c.get('mustache'):   # r8: Rick's bushy two-lobe mustache
        mc=tuple(c['mustache'])+(255,)
        for sx in(-1,1): d.ellipse([CX+sx*80-95,605-MOUTHUP,CX+sx*80+95,705-MOUTHUP],fill=mc,outline=K,width=12)
        d.ellipse([CX-70,610-MOUTHUP,CX+70,690-MOUTHUP],fill=mc)
    if c.get('stache_small'):   # 326a D2 (from Detroit r5): one slim rounded mustache, narrower than the mouth
        mc=tuple(c['stache_small'])+(255,); d.rounded_rectangle([CX-105,628-MOUTHUP+_mdy,CX+105,672-MOUTHUP+_mdy],22,fill=mc,outline=K,width=10)
    if c.get('stubble'):   # 326a D3: light jaw shadow, no outline
        ov=Image.new('RGBA',(1024,1024),(0,0,0,0)); od=ImageDraw.Draw(ov); od.chord([CX-330,520,CX+330,860],0,180,fill=tuple(c['stubble'])+(42,)); feat.alpha_composite(ov); d=ImageDraw.Draw(feat)
    if c.get('nose',False): d.arc([CX-30,560,CX+30,640],-30,200,fill=K,width=10)   # Dec 5: Rick heads #01 #05 #08 #17 have no nose
    extras(d,ex if _tr is None else '+'.join(t for t in (ex or '').split('+') if t not in ('zzz',)))
    if _FH is not None: im.alpha_composite(_fh_fit(_FH,c['fhair'],_tr,feat,TD))
    if _TL is not None: im.alpha_composite(_TL,(TD,0))
    im.alpha_composite(feat.crop((0,0,1024,1024-FEATDY)),(TD,FEATDY))   # Dec 5 measured Rick: eyes 57 % down (was 35 %)
    HL=X.hair_layer(HD,hair,K,dx=TD//2,top=PT) if HD else None
    FL=X.fhair_layer(c['fhair'],c.get('fhaircol',c.get('hair',(60,40,30))),K,dx=TD,top=PT,bottom=PB) if c.get('fhair') else None
    if FL is not None and c['fhair'] not in ('stubbledots','whitebeard','fullbeard'): _s=Image.new('RGBA',FL.size,(0,0,0,0)); _s.alpha_composite(FL.crop((0,0,FL.size[0],FL.size[1]-FHDY-_mdy)),(0,FHDY+_mdy)); FL=_s
    TILT=X.head_tilt(c,ex)
    RC_=X.rick_char(c)
    if RC_ is not None:   # Dec 5 owner 21:09Z: Rick's own hat/hair/facial hair, traced from his frame (rick_char_traces.json)
        out=Image.new('RGBA',(1024,PT+1024+PB),(0,0,0,0)); out.alpha_composite(im,(0,PT)); od=ImageDraw.Draw(out)
        for L_ in (('fh',) if c.get('hatcard') else ('fh','top')):   # G70 hat cards (gap thread 11:18Z): a kind with a hatcard draws no traced headwear
            for p_ in RC_.get(L_,[]): od.polygon([(q[0]+(TD if L_=='fh' else TD//2),q[1]+PT) for q in p_['pts']],fill=K if p_['fill']=='K' else tuple(p_['fill'])+(255,))
        _OF=X.rick_outfit(c); _G=(_OF or {}).get('glasses')
        _fhm=(_OF or {}).get('fh',[])
        if _fhm:   # hand-traced facial hair; owner 10:33Z rule: it never covers the face's real mouth -> lift it above the traced mouth top
            _mt=min((q[1] for p__ in (_classify(_tr)[2] if _tr is not None else []) for q in p__['pts']),default=None)
            _fb=max(q[1] for p__ in _fhm for q in p__['poly']); _dy=min(0,(_mt+FEATDY-28-_fb)) if _mt is not None else 0
            for p_ in _fhm:
                P_=[(q[0]+TD,q[1]+_dy+PT) for q in (X._cr(p_['poly'],6) if p_.get('smooth',True) else p_['poly'])]; od.polygon(P_,fill=tuple(p_['fill'])+(255,)); od.line(P_+P_[:1],fill=K,width=p_.get('ink',10),joint='curve')
        for p_ in ([] if c.get('hatcard') else (_OF or {}).get('top',[])):   # hand-traced hat/hair pieces (our 1024 head space) where the auto trace fails
            P_=[(q[0]+TD//2,q[1]+PT) for q in (X._cr(p_['poly'],6) if p_.get('smooth') else p_['poly'])]; od.polygon(P_,fill=tuple(p_['fill'])+(255,))
            if p_.get('ink',12): od.line(P_+P_[:1],fill=K,width=p_.get('ink',12),joint='curve')
        if _G:   # Rick's glasses, hand-traced on the grid (ring centres/radii, or lens polygons for cat-eye frames, in our 1024 head space)
            w_=_G.get('w',13); GC=tuple(_G.get('col',(0,0,0))[:3])+(255,) if _G.get('col') else K
            if _G.get('polys'):
                LP=[[(q[0]+TD,q[1]+PT) for q in P] for P in _G['polys']]
                for P in LP: od.line(P+P[:1],fill=GC,width=w_,joint='curve')
                a=max(LP[0],key=lambda q:q[0]); b=min(LP[1],key=lambda q:q[0]); od.line([a,b],fill=GC,width=w_)
            else:
                for k_ in ('l','r'):
                    x_,y_,r_=_G[k_]; x_+=TD; y_+=PT
                    if _G.get('shape')=='rect': od.rounded_rectangle([x_-r_*1.15,y_-r_*0.8,x_+r_*1.15,y_+r_*0.8],int(r_*0.25),outline=GC,width=w_)
                    else: od.ellipse([x_-r_,y_-r_,x_+r_,y_+r_],outline=GC,width=w_)
                (xl,yl,rl),(xr,yr,rr)=_G['l'],_G['r']
                od.line([(xl+rl*(1.15 if _G.get('shape')=='rect' else 1)+TD,yl+PT),(xr-rr*(1.15 if _G.get('shape')=='rect' else 1)+TD,yr+PT)],fill=GC,width=w_)
        if TILT: out=out.rotate(TILT,resample=Image.BICUBIC,center=(512,PT+540))
        return out
    if not (PT or PB or HL or HAT or TILT): return im
    # library round 3: final texture is 1024 x (PT+1024+PB); lib.char() sizes the face card to match (head stays in place)
    out=Image.new('RGBA',(1024,PT+1024+PB),(0,0,0,0)); out.alpha_composite(im,(0,PT))
    if FL is not None and PB: out.alpha_composite(FL.crop((0,PT+1024,1024,PT+1024+PB)),(0,PT+1024))
    if HL is not None:
        if HAT is not None: HL=X.erase_under_hat(HL,HREG,PT)
        out.alpha_composite(HL,(0,0))
    if HAT is not None: out.alpha_composite(HAT,(0,0))
    if TILT: out=out.rotate(TILT,resample=Image.BICUBIC,center=(512,PT+540))   # tiltL/tiltR tokens tip the whole head
    return out
# ---- round 3 (rule 193): Rick-style construction ----
# slim column garment (narrower than the head), long coat/robe to the shins, hard cel shadow on the left third,
# light rim on the right, ink detail (collar, placket, buttons, belt + buckle, hem band, fold lines),
# stick legs with small shoes; thin sleeves with a cuff and a small hand. Drawn at 2x and downsampled (clean edges).
# ldn (rule 412, owner Nov 27 + rule 431): TALLER UPRIGHT BUILD. Legs get LEGX extra px (of the 800 px card); body/leg canvases grow
# from 1100 to H1 rows at the bottom; torso rows keep their pixel rows, so every torso/arm/head pivot moves up by the same amount
# (lib.LEG_DZ). Leg geometry is drawn in the old 1100-row space and mapped by _my(): rows below the hip line Y0L stretch by LS,
# foot ellipses keep their size (only their centre row moves). LEGX 150 -> legs ~1.63 H, total ~3.61 H (Rick #24 3.72/1.56, #25 3.93/1.62).
LEGX=-50; H1=1100+LEGX; Y0L=545-120;   # rvk Dec 5 (owner 'copy everything', T008 n=12: legs 1.27 head H, head H/total 0.31): was 150
LS=(1056+LEGX-Y0L)/(1056-Y0L)
def _my(y): return y if y<=Y0L else Y0L+(y-Y0L)*LS
def _LP(P): return [(x,_my(y)) for x,y in P]
SS=2; BOUT=11   # round 4: body outline as heavy as the head's (verifier: thin body outlines vs heads)
def lt(c,f=1.12): return tuple(min(255,int(v*f)) for v in c[:3])+(255,)
GB={'kid':(98,175,215),'tall':(98,175,215),'short':(98,180,222),'round':(98,200,238)}   # r8b: one build for all (guide v1.3 x.3: torso 1.00 H, legs 1.25-1.3 H, total 3.2-3.35 H); kinds differ in width only   # top px, shoulder half-width, hem half-width
HEMY={'kid':545,'tall':545,'short':545,'round':545}   # r6det (rule 329, Rick f606/f771: torso ~1.05 H capsule): hem lower   # r8b: torso 430 px = 1.00 H (head 0.43 m), legs 528->1074 = 1.27 H   # r6 (round-5: legs 0.64-0.90 H, Rick 0.93-1.31): shorter torso, longer legs   # round 5 (B1/B2): torso ~0.86 H tall (H = head disc ~560 px), legs ~0.85 H visible
WK={'kid':0.62,'tall':0.645,'short':0.56,'round':0.80}   # rvk Dec 5 (T008 n=12: head W / torso W median 1.54, types average 5 slim 3 stocky 2): tall=average ~0.65 W, short=slim ~0.57 W, round=stocky ~0.9 W; was 0.775/0.78/0.69   # bcn: rule 336 (DC 09eca41) torso width <= 0.85 H   # r6det (rule 329, Rick f606: torso ~0.85-0.9 H wide): was 0.72-0.745
def _sil(kind):
    y0,w0,w1=GB[kind]; y1=HEMY[kind]; pts=[]
    k_=WK[kind]; w0=int(w0*k_); w1=int(w1*k_)   # r9 (RENDER_SPEC_v1.4 A: torso width 0.73-0.89 H): widths x0.72-0.745
    w1=int(w0*0.90); rr=int(0.36*2*w1)   # bcn: rule 336a hem narrower than the middle (DC 09eca41)   # r6det (rule 329): Rick's bean is widest near the hem (pear), sides near-straight   # r6det (rule 329): near-straight sides like Rick's capsule torso (was hem x0.74 = egg)   # r6: hem narrower than the middle (Rick: widest at mid-torso)   # rounded bottom: corner radius >= 0.35 of the torso width (Rick bean)
    BG_=int(46*k_)   # rule 336a: widest row mid-torso   # r6det: small side bulge (was 62)
    R_=int(w0*0.85)   # r7det (rule 329, Rick f606: capsule top is fully rounded and sits behind the head, no square shoulders): was 70
    yb=y1-rr*0.55   # sides end here, then a half-ellipse closes the bottom
    for i in range(0,11): t=i/10; pts.append((400-(w1+(w0-w1)*t)-BG_*math.sin(math.pi*t), yb+(y0+R_-yb)*t))
    for i in range(0,13): a=math.radians(180+i*7.5); pts.append((400-w0+R_+R_*math.cos(a), y0+R_+R_*math.sin(a)))
    pts.append((400-w0+R_,y0)); pts.append((400+w0-R_,y0))
    for i in range(0,13): a=math.radians(270+i*7.5); pts.append((400+w0-R_+R_*math.cos(a), y0+R_+R_*math.sin(a)))
    for i in range(0,11): t=i/10; pts.append((400+(w0+(w1-w0)*t)+BG_*math.sin(math.pi*t), y0+R_+(yb-y0-R_)*t))
    for i in range(1,24): a=math.pi*i/24; pts.append((400+w1*math.cos(a), yb+rr*0.55*math.sin(a)))
    return pts,y0,w0,w1,y1
def _S(p): return [(x*SS,y*SS) for x,y in p]
def _hw(y,y0,w0,w1,y1): return w0+(w1-w0)*max(0,min(1,(y-y0-70)/(y1-y0-70)))

# ldn (rule 411, owner Nov 27 + rule 431): SHADED CHARACTERS like Rick #21-#25. (a) cylinder falloff 12 % across the torso (light from the
# upper right) on top of a softer cel crescent; (b) a 2-3 px rim on the lit edge tinted by the scene light (cast.json "rim": amber lamp
# f8c70f default, "moon" bec9e2, "pink" f6dae1); (c) one costume texture tier per hero (cast.json "tex": knit, tweed, cord, quilt, plaid),
# drawn inside the garment. Heads stay flat cream (head_shade unchanged), ink stays plum and unlit.
RIMS={'amber':(248,199,15),'moon':(190,201,226),'pink':(246,218,225)}
CREASE=0.84   # cel crescent tone (was 0.74, flat-era); the cylinder falloff carries the rest
def _tex411(c,W,H,R,y0,y1):
    t=c.get('tex'); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); s=lambda v:int(v*SS)
    if not t: return L
    a=dk(R,0.80); b=lt(R,1.18)
    if t in ('cord','quilt'): a=dk(R,0.60); b=lt(R,1.40)   # r20 (verifier row 9: niece quilt and inventor corduroy read flat): stronger stitch / rib contrast
    if t=='knit':   # Norwegian sweater: cream yoke band with a row of eight-point stars and dots, ribbed hem
        cr=tuple(c.get('knit2',(236,228,210)))+(255,); yb0,yb1=y0+40,y0+190
        d.rectangle([0,s(yb0),W,s(yb1)],fill=cr)
        for x in range(250,560,62):
            cx,cy=x,(yb0+yb1)/2
            for k in range(8):
                an=math.radians(k*45); d.line([s(cx),s(cy),s(cx+24*math.cos(an)),s(cy+24*math.sin(an))],fill=R,width=s(9))
            d.ellipse([s(cx+27),s(yb0+14),s(cx+37),s(yb0+24)],fill=R); d.ellipse([s(cx+27),s(yb1-24),s(cx+37),s(yb1-14)],fill=R)
        for x in range(200,620,24): d.line([s(x),s(yb0+2),s(x+12),s(yb0+14)],fill=R,width=s(5)); d.line([s(x),s(yb1-2),s(x+12),s(yb1-14)],fill=R,width=s(5))
        for x in range(200,620,18): d.line([s(x),s(y1-70),s(x),s(y1+40)],fill=a,width=s(5))
    elif t=='tweed':   # herringbone
        for x in range(150,660,28):
            for y in range(y0,y1+60,22): d.line([s(x),s(y),s(x+12),s(y+14)] if (x//28)%2 else [s(x+12),s(y),s(x),s(y+14)],fill=a,width=s(3))
    elif t=='cord':   # corduroy ribs with dots
        b=tuple(min(255,int(v*1.3+55)) for v in R[:3])+(255,)   # r23 (verifier row 9: ribs did not read on the near-black vest): additive lift, lt() on a dark base stayed dark
        for x in range(150,660,34): d.line([s(x),s(y0),s(x),s(y1+60)],fill=a,width=s(10)); d.line([s(x+17),s(y0),s(x+17),s(y1+60)],fill=b,width=s(8))   # r23: bolder ribs (5 px pitch blurred away at 1080)
        for x in range(160,660,40):
            for y in range(y0+20,y1+60,40): d.ellipse([s(x-3),s(y-3),s(x+3),s(y+3)],fill=b)
    elif t=='quilt':   # quilted diamond stitching
        for k in range(-12,14):
            x0=400+k*60
            for y in range(y0,y1+60,14): d.line([s(x0+(y-y0)),s(y),s(x0+(y-y0)+8),s(y+8)],fill=a,width=s(5)); d.line([s(x0-(y-y0)),s(y),s(x0-(y-y0)-8),s(y+8)],fill=a,width=s(5))
        for k in range(-12,14):   # r20: puffed diamond centres (light) so the quilting reads at 0.24 screen
            for j in range(0,12): cx,cy=430+k*60,y0+30+j*60; d.ellipse([s(cx-9),s(cy-9),s(cx+9),s(cy+9)],fill=b)
    elif t=='plaid':
        p=tuple(c.get('plaid2',(150,40,40)))+(110,)
        for x in range(150,660,70): d.rectangle([s(x),0,s(x+18),H],fill=p)
        for y in range(y0,y1+60,70): d.rectangle([0,s(y),W,s(y+18)],fill=p)
        for x in range(185,660,70): d.line([s(x),0,s(x),H],fill=a,width=s(3))
    return L
def _shade411(im,gm,c,y0,w0,w1,y1):
    W,H=im.size; A=np.asarray(im).astype(np.float32); g=np.asarray(gm)>0
    cols=np.nonzero(g.any(0))[0]
    if len(cols)==0: return im
    xl,xr=cols[0],cols[-1]; u=(np.arange(W)-(xl+xr)/2)/max(1,(xr-xl)/2)   # -1 left (shadow) .. +1 right (lit)
    f=1.0-0.24*np.clip((1-u)/2,0,1)   # sth r6 (matrix row 10): linear cylinder falloff; the central 50 % torso patch spans ~12 % (was 0.12^1.3: ~6 %)
    A[...,:3]=np.where(g[...,None],A[...,:3]*f[None,:,None],A[...,:3])
    out=Image.fromarray(A.clip(0,255).astype(np.uint8),'RGBA')
    # rim: inside the lit-side outline, 3 px (6 at SS) band just inside the ink, environment tint
    rc=RIMS.get(c.get('rim','amber'),RIMS['amber']) if isinstance(c.get('rim','amber'),str) else tuple(c['rim'])
    from PIL import ImageChops as _C
    er1=gm.filter(ImageFilter.MinFilter(2*(BOUT//2)*SS//2+1)); er2=er1.filter(ImageFilter.MinFilter(2*3*SS+1))
    band=_C.subtract(er1,er2)
    side=Image.fromarray(((u[None,:]>0.25)&np.ones((H,1),bool)).astype(np.uint8)*255).filter(ImageFilter.GaussianBlur(8*SS))
    top_=Image.fromarray((np.arange(H)[:,None]<(y1-30)*SS).repeat(W,1).astype(np.uint8)*255)
    m=_C.multiply(_C.multiply(band,side),top_).point(lambda v:int(v*0.85))
    out.paste(Image.new('RGBA',(W,H),tuple(rc)+(255,)),(0,0),m)
    return out
LEGCURVE=10   # px control offset, same sign for both legs (was sx*140 = bowed out, r16/r20 verifier fixes reversed by the owner)
def body(name,stride=0):
    c=C[name]; kind=c.get('body','tall'); R=tuple(c['coat'])+(255,); cue=c.get('cue')
    W,H=800*SS,H1*SS; im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    legc=dk(tuple(c.get('legs',(40,36,40))),0.8); shoe=(34,26,22,255)
    pts,y0,w0,w1,y1=_sil(kind); s=lambda v:int(v*SS)
    # legs (thin sticks) + small shoes; stride poses spread the feet, one lifted
    # r8 (Rick clone): legs are one dark noodle line each (6.5 % of head width, no taper), knee bowed outward ~156 deg, small dark stub feet <= 0.12 H
    # r8b (guide v1.3 x.3): one smooth noodle curve per leg (no knee joint), 5.5 % H thick; foot oval ~15 % H wide
    LW=28  # rule607 (was 14)   # r23 (row 28: legs read 15.0-15.5 at a 200 px head, cap 15): was 15   # r18 (row 28, fixed 8-40 px measurer: legs read 17-25 px vs Rick 12-15 at a 200 px head): was 22   # rule 336a limb width (DC 09eca41)   # r6det (rule 329, Rick legs 6-7.5 % H filled tubes): ink tube 34 px with a trouser fill inside
    for sx in(-1,1):
        x=400+sx*62; fx=x+sx*20+(sx*60 if stride else 0); lift=(70 if (stride==1 and sx<0) or (stride==2 and sx>0) else 0); fy=1056-lift
        y_0=y1-60; cx_=(x+fx)/2+LEGCURVE; cy_=(y_0+fy)/2   # rvk (OWNER Dec 3 Lyon review: 'Why are the legs bowed out like that? ... looks horrible'): no outward bow; both legs share one slight same-side curve   # r20 (verifier: legs still read as rigid sticks): bow 75 -> 140   # r16 (verifier row 28: legs dead-straight rods): visible outward noodle bow
        P=[((1-t)**2*x+2*(1-t)*t*cx_+t*t*fx,(1-t)**2*y_0+2*(1-t)*t*cy_+t*t*fy) for t in [i/24 for i in range(25)]]
        P=_LP(P); fy=_my(fy)
        d.line(_S(P),fill=K,width=s(LW),joint='curve')
        d.line(_S(P),fill=legc,width=s(LW-9),joint='curve')   # r6det: filled tube (trouser colour) inside the ink
        for p_ in (P[0],P[-1]): d.ellipse([s(p_[0]-LW/2),s(p_[1]-LW/2),s(p_[0]+LW/2),s(p_[1]+LW/2)],fill=K)
        d.ellipse([s(fx-30+sx*16),s(fy-14),s(fx+34+sx*16),s(fy+18)],fill=K)
    # garment base
    gm=Image.new('L',(W,H),0); ImageDraw.Draw(gm).polygon(_S(pts),fill=255)
    base=Image.new('RGBA',(W,H),R); im.paste(base,(0,0),gm); d=ImageDraw.Draw(im)
    _tx=_tex411(c,W,H,R,y0,y1); im.paste(_tx,(0,0),Image.composite(_tx.split()[3],Image.new('L',(W,H),0),gm)); d=ImageDraw.Draw(im)   # ldn rule 411(c)
    L=[]   # detail layer drawn clipped to the garment
    det=Image.new('RGBA',(W,H),(0,0,0,0)); dd=ImageDraw.Draw(det)
    shade=dk(R,CREASE); rim=lt(R,1.10); line2=dk(R,0.52)   # ldn rule 411: softer crescent (cylinder falloff in _shade411)
    # hard cel shadow: left third, slightly curved edge (light from the upper right, Rick-style)
    sh=[(400-260,0)]+[(400-60-int(40*math.sin(math.pi*t)), int(H1*t)) for t in [i/20 for i in range(21)]]+[(400-260,H1)]
    dd.polygon(_S(sh),fill=shade)
    dd.polygon(_S([(400+w0-16,y0+40),(400+w0+30,y0+40),(400+w0+30+(w1-w0)*0.5+40,(y0+y1)/2),(400+w1+40,y1),(400+w1-22,y1),(400+(w0+w1)/2+24-19,(y0+y1)/2)]),fill=rim)   # rim follows the bulge
    hemh=34 if cue not in('apron',) else 0
    if hemh: dd.polygon(_S([(0,y1-hemh-40),(800,y1-hemh-40),(800,y1+60),(0,y1+60)]),fill=dk(R,0.6))
    beltY=y0+int((y1-y0)*0.46)
    def belt(col=(30,24,22,255),buck=(214,180,80,255)):
        dd.rectangle([0,s(beltY),W,s(beltY+42)],fill=col); dd.line([0,s(beltY),W,s(beltY)],fill=K,width=s(6)); dd.line([0,s(beltY+42),W,s(beltY+42)],fill=K,width=s(6))
        dd.rectangle([s(372),s(beltY-6),s(428),s(beltY+48)],fill=buck,outline=K,width=s(6)); dd.rectangle([s(388),s(beltY+8),s(412),s(beltY+34)],fill=col)
    def placket(x=400,top=None,bot=None): dd.line([s(x),s(top or y0+30),s(x),s(bot or y1)],fill=K,width=s(7))
    def buttons(xs,ys,col=(214,180,80,255),r=13):
        for x in xs:
            for y in ys: dd.ellipse([s(x-r),s(y-r),s(x+r),s(y+r)],fill=col,outline=K,width=s(5)); dd.ellipse([s(x-r+5),s(y-r+4),s(x-r+11),s(y-r+10)],fill=(255,250,230,255))
    def folds(n=4,ytop=None):
        yt=ytop or beltY+60
        for k in range(n):
            x=400-int(_hw(y1,y0,w0,w1,y1)*0.7)+k*int(_hw(y1,y0,w0,w1,y1)*1.4/(n-1)) if n>1 else 400
            dd.line(_S([(x,y1-30),(x+6,y1-110),(x-4,yt+80)]),fill=line2,width=s(5),joint='curve')
        dd.arc([s(330),s(beltY+50),s(470),s(beltY+120)],20,160,fill=line2,width=s(5))
    def lapels(col,shirt=(248,246,238,255),depth=230):
        dd.polygon(_S([(400-90,y0-10),(400,y0+depth),(400+90,y0-10)]),fill=shirt)
        for sx in(-1,1): dd.polygon(_S([(400+sx*92,y0-12),(400+sx*20,y0+depth-10),(400+sx*70,y0+depth-60),(400+sx*150,y0+60)]),fill=col,outline=K,width=s(7))
    def collar(col,h=46):
        dd.rounded_rectangle([s(400-120),s(y0-10),s(400+120),s(y0+h)],s(18),fill=col,outline=K,width=s(7))
    if cue=='cop':
        collar(dk(R,0.8)); placket(); belt(); buttons((360,440),[y0+110,y0+190,beltY+90,beltY+170])
        for sx in(-1,1): dd.rounded_rectangle([s(400+sx*w0-60-(0 if sx>0 else -0)),s(y0+8),s(400+sx*w0+(-10 if sx>0 else 60)),s(y0+44)],s(10),fill=dk(R,0.6),outline=K,width=s(6))
        dd.polygon(_S([(278,y0+120),(318,y0+100),(340,y0+150),(300,y0+178),(268,y0+150)]),fill=(214,180,80,255),outline=K)
        dd.line(_S([(282,y0+128),(330,y0+140)]),fill=dk((214,180,80),0.6),width=s(4))
        folds(4)
    elif cue=='bowtie':
        lapels(dk(R,0.7)); placket(400,y0+230); buttons((400,),[y0+290,beltY+30],col=(70,46,30,255),r=12)
        dd.polygon(_S([(338,y0+30),(400,y0+58),(462,y0+30),(462,y0+100),(400,y0+72),(338,y0+100)]),fill=(170,30,40,255),outline=K,width=s(6)); dd.ellipse([s(388),s(y0+52),s(412),s(y0+80)],fill=(140,20,30,255),outline=K,width=s(5))
        for sx in(-1,1): dd.rectangle([s(400+sx*150-55),s(beltY+60),s(400+sx*150+55),s(beltY+82)],fill=dk(R,0.65),outline=K,width=s(5))
        dd.polygon(_S([(470,y0+150),(520,y0+150),(510,y0+178),(480,y0+178)]),fill=(240,236,226,255),outline=K,width=s(4))
        folds(3)
    elif cue=='blazer':
        lapels(dk(R,0.72),shirt=(250,248,244,255)); placket(400,y0+230); buttons((400,),[y0+280,beltY+20],col=(230,200,110,255))
        dd.line(_S([(400,y0+234),(400,y0+120)]),fill=(200,190,180,255),width=s(4))
        belt(col=(28,24,26,255),buck=(230,200,110,255)); folds(3)
    elif cue=='stripes':
        dd.polygon(_S([(400-110,y0),(400+110,y0),(400+90,y1),(400-90,y1)]),fill=(236,234,228,255))
        for y in range(y0+40,y1,56): dd.line([s(300),s(y),s(500),s(y)],fill=(40,40,48,255),width=s(22))
        for sx in(-1,1): dd.line(_S([(400+sx*112,y0),(400+sx*92,y1)]),fill=K,width=s(7))
        buttons((300,),[y0+200,beltY+40],col=(60,60,66,255),r=11); folds(3)
    elif cue=='pearls':
        collar(lt(R,1.08),36); placket(400,y0+40,beltY); buttons((400,),[y0+120,y0+200,y0+280],col=(246,240,226,255),r=11)
        belt(col=dk(R,0.55),buck=(230,210,150,255))
        for k in range(5): x=400-150+k*75; dd.line(_S([(x,beltY+60),(x+(k-2)*22,y1)]),fill=line2,width=s(5))
        for k in range(11): dd.ellipse([s(310+k*18-9),s(y0+50+abs(k-5)*7-9),s(310+k*18+9),s(y0+50+abs(k-5)*7+9)],fill=(252,250,244,255),outline=K,width=s(3))
    elif cue=='camera':
        lapels(dk(R,0.7),shirt=(250,240,200,255)); placket(400,y0+230); buttons((400,),[y0+290,beltY+40],col=(90,60,30,255),r=12)
        dd.line(_S([(290,y0+10),(470,y0+330)]),fill=(50,40,32,255),width=s(18)); dd.line(_S([(290,y0+10),(470,y0+330)]),fill=K,width=s(4))
        dd.rounded_rectangle([s(420),s(y0+300),s(540),s(y0+380)],s(10),fill=(40,40,44,255),outline=K,width=s(7)); dd.ellipse([s(456),s(y0+312),s(512),s(y0+368)],fill=(120,140,170,255),outline=K,width=s(5))
        for sx in(-1,1): dd.rectangle([s(400+sx*150-50),s(beltY+40),s(400+sx*150+50),s(beltY+62)],fill=dk(R,0.65),outline=K,width=s(5))
        folds(3)
    elif cue=='scarf':
        placket(); buttons((370,430),[y0+140,y0+230,beltY+40,beltY+130],col=(230,220,190,255),r=12)
        belt(col=dk(R,0.55),buck=(200,190,170,255)); folds(4)
    elif cue=='apron':
        collar(dk(R,0.8)); placket(); buttons((400,),[y0+110,y0+190,y0+270,beltY+60],col=(90,70,50,255),r=11)
        dd.line(_S([(260,y0+10),(560,beltY+40)]),fill=(110,84,52,255),width=s(26)); dd.line(_S([(260,y0+10),(560,beltY+40)]),fill=K,width=s(5))
        dd.rounded_rectangle([s(430),s(beltY+20),s(650),s(beltY+190)],s(16),fill=(214,196,150,255),outline=K,width=s(8)); dd.line([s(430),s(beltY+60),s(650),s(beltY+60)],fill=K,width=s(6))
        for k in range(3): dd.rectangle([s(450+k*55),s(beltY+5),s(495+k*55),s(beltY+40)],fill=(240,236,222,255),outline=K,width=s(4))
        folds(3)
    elif cue=='pilgrim':   # cc: doublet buttoned down the front, plain white falling collar, breeches band at the hem
        placket(); buttons((400,),[y0+120,y0+180,y0+240,beltY+20,beltY+80,beltY+140],col=dk(R,0.55),r=11)
        dd.rectangle([0,s(beltY),W,s(beltY+26)],fill=dk(R,0.6)); dd.line([0,s(beltY),W,s(beltY)],fill=K,width=s(5))
        folds(3)
    elif cue=='sailor':   # cc: loose undyed shirt, open neck, coloured sash
        dd.polygon(_S([(400-70,y0-10),(400,y0+120),(400+70,y0-10)]),fill=(246,236,214,255)); dd.line(_S([(400-70,y0-10),(400,y0+120),(400+70,y0-10)]),fill=K,width=s(6))
        dd.rectangle([0,s(beltY),W,s(beltY+46)],fill=tuple(c.get('sash',(170,50,40)))+(255,)); dd.line([0,s(beltY),W,s(beltY)],fill=K,width=s(5)); dd.line([0,s(beltY+46),W,s(beltY+46)],fill=K,width=s(5))
        dd.polygon(_S([(470,beltY+40),(510,beltY+150),(450,beltY+150)]),fill=tuple(c.get('sash',(170,50,40)))+(255,),outline=K)
        folds(3)
    elif cue=='mantle':   # cc: deerskin mantle tied over one shoulder, fringed hem; plain, no costume clichés
        sk=(184,140,92,255)
        dd.polygon(_S([(100,y0-20),(330,y0-20),(700,y1+40),(100,y1+40)]),fill=sk)
        dd.line(_S([(330,y0-20),(700,y1+40)]),fill=K,width=s(7)); dd.line(_S([(120,y0+10),(300,y0+10)]),fill=dk(sk,0.6),width=s(6))
        for k in range(14): x=140+k*38; dd.line([s(x),s(y1-10),s(x+4),s(y1+40)],fill=dk(sk,0.62),width=s(6))
        dd.ellipse([s(290),s(y0-10),s(340),s(y0+40)],fill=(200,190,160,255),outline=K,width=s(5))   # shell tie at the shoulder
        for k in range(3): dd.line(_S([(200+k*90,y0+120+k*60),(160+k*90,y1-60)]),fill=dk(sk,0.78),width=s(5))
    elif cue=='coat18':   # cc: 1740s long coat with big turned cuffs, white neck cloth
        lapels(dk(R,0.78),shirt=(246,242,232,255),depth=160); placket(400,y0+160)
        buttons((360,440),[y0+190,y0+250,beltY+20,beltY+80],col=(214,190,120,255),r=11)
        for sx in(-1,1): dd.rectangle([s(400+sx*150-45),s(beltY+60),s(400+sx*150+45),s(beltY+90)],fill=dk(R,0.65),outline=K,width=s(5))
        folds(4)
    elif cue=='kit1899':   # bcn: 1899 football shirt: long sleeves, lace-up neck, no badge, no stripes, no number (no club kit)
        dd.polygon(_S([(400-70,y0-10),(400,y0+70),(400+70,y0-10)]),fill=dk(R,0.8)); dd.line(_S([(400-70,y0-10),(400,y0+70),(400+70,y0-10)]),fill=K,width=s(6))
        dd.line([s(400),s(y0+70),s(400),s(y0+190)],fill=K,width=s(6))
        for k in range(3): yy=y0+90+k*34; dd.line(_S([(384,yy),(416,yy+20)]),fill=(120,96,70,255),width=s(5)); dd.line(_S([(416,yy),(384,yy+20)]),fill=(120,96,70,255),width=s(5))
        dd.rectangle([0,s(y1-120),W,s(y1-96)],fill=dk(R,0.86))   # shirt tucked into the knickerbockers
        folds(3)
    elif cue=='chain':   # ldn: civic chain of office over a dark coat (generic gold links + plain round badge; no arms or crest)
        lapels(dk(R,0.72),shirt=(250,248,244,255)); placket(400,y0+230); buttons((400,),[y0+290,beltY+40],col=(40,36,40,255),r=11)
        for k in range(17):
            t=k/16; x=400-150+300*t; y=y0+30+190*(1-(2*t-1)**2)
            dd.ellipse([s(x-15),s(y-11),s(x+15),s(y+11)],fill=(222,186,74,255),outline=K,width=s(4))
        dd.ellipse([s(400-36),s(y0+226),s(400+36),s(y0+298)],fill=(232,198,84,255),outline=K,width=s(6)); dd.ellipse([s(400-18),s(y0+244),s(400+18),s(y0+280)],fill=(190,150,50,255))
        folds(3)
    elif cue=='sweater':   # ldn: roll-neck wool jumper (the knit yoke comes from "tex": "knit")
        dd.rounded_rectangle([s(400-120),s(y0-14),s(400+120),s(y0+40)],s(18),fill=dk(R,0.86),outline=K,width=s(7))
        for x in range(290,520,22): dd.line([s(x),s(y0-8),s(x),s(y0+36)],fill=dk(R,0.7),width=s(4))
    elif cue=='duffel':   # ldn: dock worker's heavy jacket with toggles and a patch pocket
        placket(400,y0+40); 
        for y in (y0+110,y0+200,beltY+30): dd.rounded_rectangle([s(380),s(y-10),s(420),s(y+10)],s(8),fill=(214,196,150,255),outline=K,width=s(4))
        dd.rounded_rectangle([s(450),s(beltY+40),s(590),s(beltY+150)],s(12),fill=dk(R,0.86),outline=K,width=s(6))
        folds(3)
    elif cue=='vest':
        dd.polygon(_S([(400-100,y0),(400+100,y0),(400+80,y1),(400-80,y1)]),fill=(240,238,232,255))
        for sx in(-1,1): dd.polygon(_S([(400+sx*100,y0-10),(400+sx*20,y0+260),(400+sx*20,y1),(400+sx*260,y1),(400+sx*260,y0-10)]),fill=dk(R,0.8),outline=K,width=s(7))
        for y in range(y0+80,y1,70): dd.line([0,s(y),s(380),s(y)],fill=K,width=s(4)); dd.line([s(420),s(y),W,s(y)],fill=K,width=s(4))
        folds(3)
    # clip detail to the garment, paste
    clip=Image.new('RGBA',(W,H),(0,0,0,0)); clip.paste(det,(0,0),Image.composite(det.split()[3],Image.new('L',(W,H),0),gm))
    RC_=X.rick_char(c)
    if RC_ is not None and (RC_.get('torso') or X.rick_outfit(c)):   # Dec 5 owner 21:09Z: Rick's own outfit, traced from his frame, fitted to the torso card
        xs_=[p[0] for p in pts]; ys_=[p[1] for p in pts]; gx0,gx1,gy0,gy1=min(xs_),max(xs_),min(ys_),max(ys_)
        tl=Image.new('RGBA',(W,H),(0,0,0,0)); td=ImageDraw.Draw(tl)
        _OF=X.rick_outfit(c)
        if _OF is not None:   # hand-traced from Rick's frame on a 50 px grid (u,v = 0..1 across his torso box)
            M_=lambda q:(s(gx0+q[0]*(gx1-gx0)),s(gy0+(0.07+0.93*q[1])*(gy1-gy0)))   # v=0 is Rick's collar line, just under our capsule top
            for e_ in _OF.get('details',[]):
                if 'poly' in e_: P_=[M_(q) for q in e_['poly']]; td.polygon(P_,fill=tuple(e_['fill'])+(255,)); td.line(P_+P_[:1],fill=K,width=s(e_.get('ink',7)),joint='curve')
                if 'line' in e_:
                    P_=[M_(q) for q in e_['line']]; w_=e_.get('w',0.02)*(gx1-gx0)
                    if e_.get('ink',True): td.line(P_,fill=K,width=s(w_+10),joint='curve')
                    td.line(P_,fill=tuple(e_['col'])+(255,),width=s(w_),joint='curve')
                if 'dot' in e_:
                    (u_,v_),r_=e_['dot'],e_['r']*(gx1-gx0); x_,y_=M_((u_,v_)); td.ellipse([x_-s(r_),y_-s(r_),x_+s(r_),y_+s(r_)],fill=tuple(e_['fill'])+(255,),outline=K,width=s(e_.get('ink',6)))
            RC_=dict(RC_,torso=[])
        _base=next((p_['fill'] for p_ in RC_['torso'] if p_['fill']!='K'),None)
        _det=[p_ for p_ in RC_['torso'] if p_['fill']!='K' and max(abs(a-b) for a,b in zip(p_['fill'],_base))>=RC_.get('basetol',50)]
        for p_ in _det:   # Rick's outfit details (bowtie, tie, buttons, lapels, lanyard...) in his colours, with his ink edge
            P_=[(s(gx0+q[0]*(gx1-gx0)),s(gy0+q[1]*(gy1-gy0))) for q in p_['pts']]
            td.polygon(P_,fill=tuple(p_['fill'])+(255,)); td.line(P_+P_[:1],fill=K,width=s(6),joint='curve')
        clip=Image.new('RGBA',(W,H),(0,0,0,0)); clip.paste(tl,(0,0),Image.composite(tl.split()[3],Image.new('L',(W,H),0),gm))
    im.alpha_composite(clip); im=_shade411(im,gm,c,y0,w0,w1,y1); d=ImageDraw.Draw(im)   # ldn rule 411(a,b)
    if cue=='pilgrim':   # cc: plain white falling collar over the shoulders
        cw_=min(215,w0-45)   # r4 (castcheck shoulder join, Detroit b54a72c): the collar stays inside the torso outline so the arm grows out of the side
        d.chord([s(400-cw_),s(y0-70),s(400+cw_),s(y0+150)],0,180,fill=(248,246,238,255),outline=K,width=s(8)); d.line([s(400),s(y0+40),s(400),s(y0+148)],fill=K,width=s(6))
    if cue=='scarf':   # scarf sits over the coat and the shoulder line
        sc=tuple(c['scarf'])+(255,)
        d.rounded_rectangle([s(400-150),s(y0-24),s(400+150),s(y0+56)],s(30),fill=sc,outline=K,width=s(BOUT-4))
        d.rounded_rectangle([s(450),s(y0+30),s(520),s(y0+330)],s(16),fill=sc,outline=K,width=s(BOUT-4))
        for yy in (y0+110,y0+190): d.line([s(452),s(yy),s(518),s(yy)],fill=(250,250,250,255),width=s(16))
        for k in range(5): d.line([s(458+k*14),s(y0+330),s(458+k*14),s(y0+362)],fill=sc,width=s(6))
    d.line(_S(pts+[pts[0]]),fill=K,width=s(BOUT),joint='curve')
    return im.resize((800,H1),Image.LANCZOS)
def arm(name,prop=None,straight=None,raw=False):
    # r8b (guide v1.3 x.3, rule 253 reversed): ONE smooth noodle stroke, no elbow joint, 5.5 % of head width thick (38 px; head 0.43 m = 694 arm px),
    # ending in a plain round mitten 12 % of head width (83 px), no thumb, no fingers. Drawn straight here; noodle() curves it.
    c=C[name]
    im=Image.new('RGBA',(400,900),(0,0,0,0)); d=ImageDraw.Draw(im)
    def mitt(): d.ellipse([160,672,240,752],fill=K)   # Dec 5 v3: 80 px = 10.4 % of head width (Antigravity T008 median, n=9; head = 762 arm-card px)   # v2 MEASURED (Rick #08 f540: mitten ~30 px vs 344 px head = 8.7 %; head = 694 arm px -> 64 px). r6det had 100 px (14 %)
    mitt()
    if prop=='bag': d.rectangle([90,760,310,890],fill=(200,170,120,255),outline=K,width=11); d.arc([140,700,260,820],180,360,fill=K,width=9); d.rectangle([150,790,250,830],fill=(200,40,40,255)); d.line([100,800,300,800],fill=dk((200,170,120),0.7),width=4)
    if prop=='box':   # r25 (verifier grip: the box hung off one mitten corner like a pasted card): gift box carried by its ribbon bow, mitten closed round the knot
        d.rectangle([90,742,310,892],fill=(60,120,180,255),outline=K,width=11); d.line([200,742,200,892],fill=(250,230,120,255),width=16); d.line([90,815,310,815],fill=(250,230,120,255),width=16)
        d.polygon([(90,742),(132,742),(90,784)],fill=(40,96,150,255))
        d.ellipse([118,690,198,748],outline=(250,230,120,255),width=14); d.ellipse([202,690,282,748],outline=(250,230,120,255),width=14)
        d.line([200,700,200,744],fill=(250,230,120,255),width=18); mitt()
    if prop=='chalk': d.rectangle([186,740,214,800],fill=(250,250,250,255),outline=K,width=6)
    if prop=='pen': d.line([200,720,200,880],fill=(20,20,24,255),width=16); d.polygon([(192,880),(208,880),(200,900)],fill=K)
    if prop=='redpen': d.line([200,720,200,880],fill=(196,30,30,255),width=16); d.polygon([(192,880),(208,880),(200,900)],fill=K)
    if prop=='megaphone': d.polygon([(180,720),(220,720),(330,890),(70,890)],fill=(236,230,220,255),outline=K); d.ellipse([70,860,330,900],fill=(60,60,64,255),outline=K,width=8); d.line([200,724,200,860],fill=(200,190,176,255),width=6)
    if prop=='pennant': d.line([200,600,200,120],fill=(120,80,40,255),width=12); d.polygon([(200,120),(390,180),(200,250)],fill=tuple(c.get('scarf',(40,60,140)))+(255,),outline=K)
    if prop=='camera': d.rounded_rectangle([110,720,290,840],20,fill=(40,40,44,255),outline=K,width=12); d.ellipse([160,740,240,820],fill=(120,140,170,255),outline=K,width=8)
    if prop=='paper':   # bcn r2 (shots r1: read as an ID card): a folded broadsheet hanging from the mitten by its top edge: masthead, headline, photo, columns
        P=[(40,700),(360,712),(352,898),(32,890)]
        d.polygon(P,fill=(240,234,216,255)); d.line(P+[P[0]],fill=K,width=9)
        d.polygon([(52,722),(348,733),(347,768),(51,757)],fill=(40,36,40,255))
        for k in range(4): d.line([(80+k*66,740+k*2),(118+k*66,741+k*2)],fill=(240,234,216,255),width=8)
        d.polygon([(48,778),(178,782),(176,846),(46,842)],fill=(150,140,128,255))
        for k in range(5):
            d.line([(196,784+k*21),(340,788+k*21)],fill=(120,112,104,255),width=7)
        for k in range(2): d.line([(46,858+k*16),(176,862+k*16)],fill=(120,112,104,255),width=7)
        d.line([(188,772),(186,892)],fill=(170,160,148,255),width=4); mitt()
    if prop=='musket': d.line([200,860,200,60],fill=(90,64,44,255),width=26); d.line([200,860,200,60],fill=K,width=6); d.line([200,300,200,60],fill=(70,70,76,255),width=14); d.polygon([(178,860),(222,860),(236,900),(164,900)],fill=(90,64,44,255),outline=K); mitt()
    if prop=='shovel': d.line([200,860,200,200],fill=(130,96,60,255),width=18); d.line([200,860,200,200],fill=K,width=4); d.polygon([(150,860),(250,860),(240,900),(160,900)],fill=(120,120,126,255),outline=K); d.rectangle([170,180,230,210],fill=(130,96,60,255),outline=K,width=6); mitt()
    if prop=='spyglass': d.rounded_rectangle([170,560,230,760],12,fill=(170,130,60,255),outline=K,width=8); d.rectangle([178,560,222,600],fill=(90,70,40,255)); mitt()
    if prop=='quill': d.line([200,720,240,520],fill=(246,244,238,255),width=22); d.line([200,720,240,520],fill=K,width=4); d.line([200,720,196,780],fill=K,width=6); mitt()
    if prop=='bow': d.arc([60,100,340,900],300,60,fill=(120,84,50,255),width=18); d.line([200,120,200,880],fill=(230,222,200,255),width=4); mitt()
    if prop=='cane': d.line([200,720,200,900],fill=(90,60,40,255),width=18); d.arc([150,660,250,760],180,360,fill=(90,60,40,255),width=18); mitt()
    if prop=='basket': d.rounded_rectangle([90,740,310,890],30,fill=(170,128,70,255),outline=K,width=10); [d.line([100,770+k*36,300,770+k*36],fill=(120,84,44,255),width=5) for k in range(3)]; [d.ellipse([110+k*36,712,150+k*36,752],fill=[(214,170,60,255),(190,60,40,255),(120,60,110,255)][k%3],outline=K,width=5) for k in range(6)]; d.arc([110,640,290,800],180,360,fill=K,width=10); mitt()
    if prop=='oar': d.line([200,900,200,100],fill=(150,110,70,255),width=20); d.line([200,900,200,100],fill=K,width=4); mitt()
    if prop=='lantern': d.line([200,700,200,760],fill=K,width=6); d.rounded_rectangle([150,760,250,880],12,fill=(255,214,120,255),outline=K,width=9); d.rectangle([140,750,260,770],fill=(60,50,44,255)); mitt()
    if prop=='ball':   # bcn: 1899 leather football held in the mitten (r2: fits inside the 900 px arm canvas; was cut at the bottom)
        d.ellipse([86,646,314,874],fill=(150,96,52,255),outline=K,width=12); d.arc([86,680,314,850],200,340,fill=dk((150,96,52),0.6),width=8)
        d.line([200,658,200,862],fill=dk((150,96,52),0.6),width=7); d.arc([126,648,274,874],100,260,fill=dk((150,96,52),0.6),width=7)
        for k in range(4): d.line([186,728+k*20,214,728+k*20],fill=(240,226,190,255),width=6)
        d.ellipse([126,684,170,720],fill=(196,146,96,255)); mitt()
    if prop=='dumbbell':   # bcn r2 (shots r1: read as black dots): iron dumbbell side on, stacked grey plates on a long bar, held at the middle
        G=(108,110,118,255); GD=(78,80,88,255)
        d.line([20,712,380,712],fill=(150,150,158,255),width=22); d.line([20,712,380,712],fill=K,width=4)
        for x0,w in ((24,34),(60,30),(310,30),(342,34)):
            d.rounded_rectangle([x0,(712-95 if w==34 else 712-80),x0+w,(712+95 if w==34 else 712+80)],8,fill=(G if w==34 else GD),outline=K,width=8)
        mitt()
    if prop=='suitcase':   # bcn: leather travel case hanging from the mitten by its handle (r2: whole case inside the canvas)
        d.arc([150,680,250,770],180,360,fill=K,width=14); d.rounded_rectangle([40,725,360,880],16,fill=(120,72,40,255),outline=K,width=12)
        d.line([40,772,360,772],fill=dk((120,72,40),0.6),width=8)
        for x in(90,310): d.rectangle([x-14,715,x+14,880],fill=(90,54,30,255),outline=K,width=5)
    if prop=='tag':   # ldn: paper gift tag on a string hanging from the mitten ("TIL KONGEN" reads in the S03 insert, here just a cream tag)
        d.line([200,712,206,790],fill=(150,30,40,255),width=6); d.polygon([(150,790),(262,790),(262,880),(150,880),(130,835)],fill=(236,222,186,255),outline=K); d.ellipse([140,826,156,842],fill=K)
        d.line([170,818,246,818],fill=(150,30,40,255),width=10); d.line([178,850,238,850],fill=(60,80,64,255),width=8)
    if prop=='songbook':   # ldn: open carol songbook held from below (red cover, two cream pages with a staff)
        d.polygon([(70,700),(330,700),(340,820),(60,820)],fill=(170,40,48,255),outline=K); d.polygon([(84,690),(198,700),(198,808),(80,800)],fill=(246,240,222,255),outline=K); d.polygon([(202,700),(316,690),(320,800),(202,808)],fill=(246,240,222,255),outline=K)
        for k in range(3): d.line([96,722+k*22,186,728+k*22],fill=(90,86,80,255),width=4); d.line([214,728+k*22,304,722+k*22],fill=(90,86,80,255),width=4)
        d.ellipse([120,736,138,750],fill=K); d.ellipse([250,746,268,760],fill=K); mitt()
    if prop=='books':   # rvk v2 (owner Dec 5 rule 535: "held up a stack of books" must show books): a tied stack of 4 closed books gripped from below, carried beyond the mitten (overhead when the arm is raised)
        cols=[(170,40,48),(40,80,140),(60,120,70),(200,160,60)]
        for k in range(4):
            y=890-k*44; x0=78+(k%2)*14; x1=322-(k%2)*10
            d.rectangle([x0,y-40,x1,y],fill=cols[k]+(255,),outline=K,width=8)
            d.rectangle([x1-40,y-34,x1-8,y-6],fill=(246,240,222,255),outline=K,width=4)   # page edge block on the fore-edge side
            d.line([x0+22,y-20,x0+120,y-20],fill=(236,206,120,255),width=7)   # gilt title on the spine
        d.line([200,710,200,890],fill=(150,110,70,255),width=8); mitt()
    if prop=='readbook':   # rvk v2 (rule 538: multi-page book, not one flipping sheet): open hardback with a thick page block, held from below
        d.polygon([(52,700),(348,700),(356,800),(44,800)],fill=(120,40,44,255),outline=K)
        for k in range(5): d.line([(60,790-k*5),(340,790-k*5)],fill=(214,206,186,255),width=3)   # stacked page edges = many pages
        d.polygon([(66,664),(198,676),(198,782),(60,772)],fill=(248,242,226,255),outline=K); d.polygon([(202,676),(334,664),(340,772),(202,782)],fill=(248,242,226,255),outline=K)
        for k in range(4): d.line([80,694+k*20,186,700+k*20],fill=(90,86,80,255),width=5); d.line([214,700+k*20,320,694+k*20],fill=(90,86,80,255),width=5)
        mitt()
    if prop=='paperream':   # rvk v2 (rule 538: "paper" must read as paper): a wrapped ream of white sheets, PAPPIR band, edges showing
        d.rectangle([70,720,330,890],fill=(246,244,238,255),outline=K,width=9)
        for k in range(9): d.line([76,738+k*17,324,738+k*17],fill=(200,196,188,255),width=3)
        d.rectangle([70,780,330,826],fill=(176,60,52,255),outline=K,width=5); from PIL import ImageFont as _IF; d.text((200,803),'PAPPÍR',fill=(246,240,222,255),font=_IF.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',34),anchor='mm'); mitt()
    if prop=='mug':   # ldn: hot drink mug (market stall)
        d.rounded_rectangle([140,700,260,830],16,fill=(196,60,52,255),outline=K,width=10); d.arc([240,730,300,800],270,90,fill=K,width=12); d.line([150,720,250,720],fill=(246,240,222,255),width=10); mitt()
    if prop=='will':   # sth: the will, a single sheet held by its top edge: heading bar, cursive lines, red seal (rule 375: reads as a document)
        P=[(70,700),(330,708),(326,898),(66,892)]
        d.polygon(P,fill=(244,234,208,255)); d.line(P+[P[0]],fill=K,width=9)
        d.line([(110,730),(290,734)],fill=(70,40,48,255),width=12)
        for k in range(6): d.line([(96,762+k*20),(300,765+k*20)],fill=(110,96,100,255),width=6)
        d.ellipse([250,850,296,890],fill=(176,36,44,255),outline=K,width=5); mitt()
    if prop=='bondcase':   # sth: leather briefcase stuffed with green bond papers sticking out of the top (rule 375)
        for k,x in enumerate((90,150,230)): d.polygon([(x,700+k*6),(x+90,694+k*6),(x+96,760),(x+6,766)],fill=(196,220,184,255),outline=K)
        d.arc([150,680,250,770],180,360,fill=K,width=14); d.rounded_rectangle([40,735,360,885],16,fill=(110,64,36,255),outline=K,width=12)
        d.line([40,780,360,780],fill=dk((110,64,36),0.6),width=8); d.rectangle([186,770,214,800],fill=(214,180,80,255),outline=K,width=5)
    if prop=='phone': d.rounded_rectangle([160,640,240,780],12,fill=(40,40,48,255),outline=K,width=8); mitt()
    if prop in ('box','bag','paper','megaphone','camera'): mitt()   # the mitten sits over the prop so it is held, not floating
    if raw: return im   # ARM2 hand card: mitten + prop only, the noodle is a Blender curve
    return noodle(im,BEND.get(prop,7) if straight is None else straight)
# r7 (owner Nov 19: forearms stuck out sideways and swung across faces): natural hang 18 deg; 'armS' = straight card for raised and gripping arms
BEND={'suitcase':0,'ball':10,'dumbbell':8,'musket':0,'shovel':6,'spyglass':25,'quill':30,'bow':4,'cane':10,'basket':22,'oar':0,'lantern':18,'phone':28,'pennant':0,'megaphone':15,'paper':20,'bag':20,'box':10,'camera':25,'chalk':30,'pen':30,'redpen':30,'tag':16,'songbook':24,'mug':26,'books':4,'readbook':22,'paperream':6}
AW=26   # rule 336a (DC 09eca41)   # r4 (rule 329, from Detroit e1ed5d1: Rick arms 5.5-6 % H): was 38
NBOW=70   # rule 544 (owner Dec 5: bowed-out elbows banned; was 190 = 95 px sagitta, read as elbows out). r4: control-point offset in px (sagitta = NBOW/2)
def noodle(hand,deg,ey=330):
    # the hand (with its prop) swings outward by deg about a point 330 px down; the arm is one quadratic curve from the shoulder to the hand
    W,H=hand.size; out=Image.new('RGBA',(W*3,H),(0,0,0,0)); X=W*3//2
    lay=Image.new('RGBA',(W*3,H),(0,0,0,0)); lay.paste(hand,(W,0),hand)
    if deg: lay=lay.rotate(deg,resample=Image.BICUBIC,center=(X,ey))   # PIL rotates counter-clockwise: the hand swings to +x (outward)
    a=math.radians(deg); hx=X+(712-ey)*math.sin(a); hy=ey+(712-ey)*math.cos(a)
    sx0,sy0=X,40; cxp,cyp=X,(sy0+hy)/2+40   # control point straight below the shoulder: leaves the shoulder down, bends smoothly into the hand
    # r4 (visual verifier r3, must-have 3: every arm read as a straight stick; guide x.3: 85 of 113 Rick arms are curved noodles):
    # bow the curve sideways so the arm reads as a soft noodle (~35-40 deg total turn, sagitta ~55 px on a 670 px arm), elbow side outward
    mx_,my_=(sx0+hx)/2,(sy0+hy)/2; dx_,dy_=hx-sx0,hy-sy0; ln_=math.hypot(dx_,dy_) or 1
    nx_,ny_=dy_/ln_,-dx_/ln_
    if nx_<0: nx_,ny_=-nx_,-ny_
    cxp,cyp=mx_+nx_*NBOW,my_+ny_*NBOW
    P=[((1-t)**2*sx0+2*(1-t)*t*cxp+t*t*hx,(1-t)**2*sy0+2*(1-t)*t*cyp+t*t*hy) for t in [i/40 for i in range(41)]]
    big=Image.new('RGBA',(W*3*SS,H*SS),(0,0,0,0)); bd=ImageDraw.Draw(big)
    bd.line([(x*SS,y*SS) for x,y in P],fill=K,width=AW*SS,joint='curve')
    for x,y in (P[0],P[-1]): bd.ellipse([(x-AW/2)*SS,(y-AW/2)*SS,(x+AW/2)*SS,(y+AW/2)*SS],fill=K)
    out.alpha_composite(big.resize((W*3,H),Image.LANCZOS)); out.alpha_composite(lay)
    return out
def elbow(im,dx,ey=330,wy=640):
    # round 5 (B4): never a dead-straight arm. Shear the forearm sideways so the elbow reads at ~165 deg (Rick hanging arms 155-175)
    if not dx: return im
    a=np.asarray(im); out=np.zeros_like(a); H=a.shape[0]
    for y in range(H):
        sh=0 if y<ey else int(round(dx*min(1.0,(y-ey)/(wy-ey))))
        if sh: out[y,sh:]=a[y,:-sh]
        else: out[y]=a[y]
    return Image.fromarray(out)
# rule 543 v2 (owner Dec 5 08:32Z: the v1 egg "does not look like Rick at all" - it was drawn by eye, broad crown tapering to the chin).
# MEASURED on Rick's ink outlines (cloud, Dec 5; RICK_HEAD_MEASURE.md): #08 f540 standing man H/W 1.04, #17 f840 smith 0.98 (hat), #01 f180 boy lower half.
# Near-round, a touch taller than wide, widest row at ~58 % of the height, the LOWER half FULLER than a circle (broad rounded jaw: width 0.955 at
# 70 %, 0.85 at 80 % vs a circle's 0.917 / 0.80), the crown slightly narrower (0.80 at 20 %). Width profile below = smoothed #08 f540 + #01 f180.
_RHP = [(0.0, 0.0), (0.03, 0.38), (0.06, 0.52), (0.10, 0.63), (0.20, 0.80), (0.30, 0.91), (0.40, 0.975), (0.50, 0.995), (0.58, 1.0), (0.70, 0.955),
        (0.80, 0.85), (0.88, 0.72), (0.94, 0.55), (0.97, 0.40), (1.0, 0.0)]
RHW, RHH = 810, 782   # Dec 5 v4: H/W 0.965 = PC median of traced heads #25 #07 #05 (Antigravity 0.93, cloud #07 1.03)   # head width / height in head-canvas px (was the 800 px disc); H/W 1.02 = median of the measured heads
from scipy.interpolate import PchipInterpolator as _Pchip
_RHI = _Pchip([a for a, b in _RHP], [b for a, b in _RHP])   # Dec 5 v2b: smooth C1 profile (per-segment smoothstep made flat spots = a lumpy outline)
def _rhw(t):
    return float(max(0.0, _RHI(min(1.0, max(0.0, t)))))
# Dec 5 v4: _TRACE = mean of the PC trace median (n=3: #25 t28, #07 t34, #05 t60) and the cloud #07 trace, notch-free envelope. v3 was:
# Dec 5 v3 (owner 09:06Z "can you not just copy his exact shape?"): outline TRACED from Rick #07 t34 (bald cowboy, f1020): ink-enclosed
# silhouette incl. outer ink, left/right half-widths averaged (symmetric), 5-row smoothing, 51 samples crown -> chin. H/W 1.03.
# Cross-check: Rick #25 t28 lower half 0.90 / 0.755 / 0.54 at 70/80/90 % (this trace 0.92 / 0.80 / 0.59).
_TRACE = [0.0, 0.235, 0.366, 0.449, 0.521, 0.583, 0.634, 0.677, 0.72, 0.764, 0.803, 0.838, 0.865, 0.88, 0.888, 0.899, 0.921, 0.946, 0.965, 0.976, 0.983, 0.987, 0.99, 0.993, 0.996, 1.0, 0.999, 0.992, 0.986, 0.981, 0.973, 0.962, 0.951, 0.939, 0.924, 0.905, 0.881, 0.856, 0.831, 0.803, 0.772, 0.737, 0.699, 0.66, 0.617, 0.567, 0.509, 0.434, 0.337, 0.208, 0.0]
def egg_pts(cx=512, cy=540, n=240, dx=0, dy=0, shrink=0, **_):
    """Rick head outline (name kept for callers): traced from Rick #07 t34, scaled to RHW x RHH. Poles rounded with a sqrt ease over the first/last 6 %."""
    W = RHW - 2 * shrink; H = RHH - 2 * shrink; top = cy - H / 2 + dy; L = []; R = []
    N = len(_TRACE) - 1
    for i in range(n + 1):
        t = i / n
        if t < 0.06: w = _TRACE[3] * math.sqrt(t / 0.06)
        elif t > 0.94: w = _TRACE[N - 3] * math.sqrt((1 - t) / 0.06)
        else:
            u = t * N; k = min(N - 1, int(u)); f = u - k; w = _TRACE[k] * (1 - f) + _TRACE[k + 1] * f
        y = top + t * H; hw = w * W / 2
        L.append((cx + dx - hw, y)); R.append((cx + dx + hw, y))
    return R + L[::-1]
EGG = egg_pts(); EGG_IN = egg_pts(shrink=26, dx=5, dy=-5)   # Dec 5 v2c ink 3.4 % W (Antigravity 3.2 % n=12, Claude 3.8 %)   # ink 30 px = 3.75 % of head width (Rick #08: 13 px / 344 = 3.8 %)
def head_shade(im,skin):
    # Rick heads: soft cel shadow crescent on the lower-left of the face disc
    # sth r29 (verifier row 11: a pale crescent inside the face on the NON-key side): the old mask was blurred on both edges, so the shade faded
    # out 10 px before the ink and left a light cream arc along the lower-left of every face. Only the inner terminator is soft now; the shade
    # runs right up to the ink line.
    from PIL import ImageChops
    lit=Image.new('L',im.size,0); ImageDraw.Draw(lit).polygon(egg_pts(dx=70,dy=-45,shrink=20),fill=255); lit=lit.filter(ImageFilter.GaussianBlur(10))
    cl=Image.new('L',im.size,0); ImageDraw.Draw(cl).polygon(EGG_IN,fill=255)   # r8b: shade stays inside the ink (= the skin disc)
    m=ImageChops.multiply(ImageChops.invert(lit),cl)
    sh=Image.new('RGBA',im.size,dk(skin,0.88)); im.paste(sh,(0,0),m)

# ---- ROUND 5 PROPOSAL (Nov 23 2026, owner: "arms ... slightly bent downwards, and they are raised from down to up ... a basic repetitive
# motion ... repeated for all of the characters"; awaits owner approval). Rick arm-gesture library: whole-arm POSE drawings swapped as
# snaps (1-2 f) with an optional 1-frame in-between, instead of rotating one bent card about the shoulder.
# Evidence (144 labelled Rick arm actions, 20 checked frame by frame): research/rick-style-spec/face-turns-arms/ (project files).
# Each pose = (upper-arm angle, forearm angle) in degrees, 0 = straight down, 90 = straight out, 180 = straight up, negative = across
# the body; drawn as ONE smooth noodle (rounded elbow, no joint; rule 253) of the same thickness and mitten as the hanging arm.
POSES={
 'hang':(8,14),            # rest (our current arm)
 'akimbo':(42,-38),        # hand on hip, elbow out: Rick #03 f466-485 (elbow ~75), #04 f700, #22 f212-235
 'scratch':(122,198),      # hand to the back/side of the head: #03 f370-372 (elbow ~60)
  'chin':(-10,-160),        # hand to chin, thinking: #24 f1112-1116 (elbow ~50)
 'point_up':(168,174),     # straight arm up: #04 f343-344, #04 f405-425 (180)
 'point_out':(96,92),      # straight arm out to the side: #22 f1253-1256 (180), #14 f428-431 (~120)
 'raise':(100,172),        # forearm up beside the head, elbow ~90 ('here is the thing'): #04 f1352, #22 f1077-1084
 'up':(138,168),           # both arms flung up in a U (shock): #03 f1619-1621 (~130), #22 f779-795
 'shrug':(62,118),         # elbows bent down, hands out ('come at me' / shrug): #22 f1325-1331, #10 f397-403
 'belly':(16,-82),         # hand on the belly (laugh): #14 f184-186
 'palm':(24,78),           # forearm out, palm up (talking): #12 f488-498, #10 f600-603
 'windup':(140,218),       # arm cocked back over the shoulder (anticipation of a throw/strike): #03 f625-627, #04 f569-575
 'fling':(108,112),        # arm flung out wide, nearly straight (panic): #14 f141-144, #14 f1089-1100
 'lift':(20,152),          # hand raised to shoulder height in front (toast, sip, show a prop): #04 f702-711, #14 f790-796, #03 f834-838
 'dip':(4,-18),            # 2-frame anticipation dip before a point (#14 f117-119); also the 'pull in' breakdown
}
# ---- ROUND 6 (Nov 23 2026, coordinated motion): more Rick arm drawings, from 70 new strips (#05 #08 #13 #21 #23, two measurers).
# Additive: existing poses unchanged; cards are only made for characters with cast.json "poses". INFERRED = fewer than 2 Rick examples.
POSES.update({
 'reach':(74,84),          # arm out and forward to take something: #13 f722, #08 f983, #21 f1054-1061, #23 f506
 'swing':(34,30),          # arm swung down-forward after an overhead strike/stamp: #21 f359-373, #05 f28-31
 'throw':(86,64),          # follow-through after a fling/toss: #21 f437-443, #23 f1298
 'hands_head':(150,250),   # hand clamped on the head/neck (panic): #21 f1468, #22 f1325-1327 (old labels)
 'wave_a':(128,158),       # [INFERRED] wave, hand up beside the head: #05 f139, #05 f469 (one measurer each)
 'wave_b':(128,196),       # [INFERRED] wave, hand tipped over
 'clap_open':(18,-58),     # [INFERRED] forearms in front, apart: #08 f1116 (one measurer)
 'clap':(10,-96),          # [INFERRED] mittens together in front of the chest
 'cross':(-4,-104),        # [INFERRED] arms folded across the belly (owner list; no Rick example in the new strips)
})
# ROUND 6: Rick leans the TORSO while the legs stay planted (70 new strips: legs moved in 5 of 63, torso leans 10-30 deg, median ~12).
# For characters that use lib.combo() the body card is split in two cards cut from the SAME drawing: the garment (torso) and the legs.
HIP_ROW=520   # texture row (of 1100) of the lean pivot, inside the rounded hem (HEMY 545) so the turning torso always covers the leg tops
def split_body(name,stride=0):
    from PIL import ImageFilter as _F
    im=body(name,stride); kind=C[name].get('body','tall'); pts=_sil(kind)[0]
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).polygon(pts,fill=255); m=m.filter(_F.MaxFilter(2*BOUT+5))
    a=im.getchannel('A'); from PIL import ImageChops as _C
    top=im.copy(); top.putalpha(_C.multiply(a,m))
    legs=im.copy(); legs.putalpha(_C.multiply(a,_C.invert(m)))
    # leg tubes redrawn from higher up (same curve as body(), start 120 px above the hem) and laid BEHIND, so a leaning torso never
    # uncovers a cut leg top
    c=C[name]; legc=dk(tuple(c.get('legs',(40,36,40))),0.8); y1=_sil(kind)[4]; LW=28  # rule607 (was 14)   # r23 row 28: was 15   # r18 row 28: was 21
    W,H=800*SS,H1*SS; ul=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ul); s_=lambda v:int(v*SS)
    for sx in(-1,1):
        x=400+sx*62; fx=x+sx*20+(sx*60 if stride else 0); lift=(70 if (stride==1 and sx<0) or (stride==2 and sx>0) else 0); fy=1056-lift
        y_0=y1-60; cx_=(x+fx)/2+LEGCURVE; cy_=(y_0+fy)/2   # rvk (OWNER Dec 3 Lyon review: 'Why are the legs bowed out like that? ... looks horrible'): no outward bow; both legs share one slight same-side curve   # r20 (verifier: legs still read as rigid sticks): bow 75 -> 140   # r16 (verifier row 28: legs dead-straight rods): visible outward noodle bow
        P=[((1-t)**2*x+2*(1-t)*t*cx_+t*t*fx,(1-t)**2*y_0+2*(1-t)*t*cy_+t*t*fy) for t in [i/24 for i in range(25)]]
        P=[(x+(P[1][0]-x)*-5*k/5,y_0-60*k/5) for k in range(5,0,-1)]+P   # extend the tube straight up 60 px
        P=_LP(P)
        d.line(_S(P),fill=K,width=s_(LW),joint='curve'); d.line(_S(P),fill=legc,width=s_(LW-10),joint='curve')
    ul=ul.resize((800,H1),Image.LANCZOS); ul.putalpha(_C.multiply(ul.getchannel('A'),m.point(lambda v:255 if v>0 else 0)))
    out=Image.new('RGBA',im.size,(0,0,0,0)); out.alpha_composite(ul); out.alpha_composite(legs)
    return top,out
POSE_W,POSE_H,POSE_MARGIN=1600,1800,20   # r5b (owner Nov 23 test clip: a shrugging hand was cut off by a straight 'wall graphic' edge): 14 of 45 pose drawings ran past the old 1200 px canvas; shoulder stays at the canvas centre
def pose_arm(name,pose,mix=1.0,over=0.0,frm='hang'):
    """POSE_W x POSE_H card, shoulder at the centre: the pose (or a mix toward it from `frm` for in-betweens, `over` degrees of overshoot)"""
    P0=tuple(POSES[frm])+(330,372)[len(POSES[frm])-2:]; P1=tuple(POSES[pose])+(330,372)[len(POSES[pose])-2:]   # r7: optional (a, cc, U, F) lengths
    a0,c0=P0[:2]; a1,c1=P1[:2]
    a=a0+(a1-a0)*mix+over*(1 if a1>=a0 else -1); cc=c0+(c1-c0)*mix+over*(1 if c1>=c0 else -1)
    U,F=P0[2]+(P1[2]-P0[2])*mix,P0[3]+(P1[3]-P0[3])*mix   # upper arm and forearm; default 330/372 = noodle() reach (712 px at y=40)
    sx0,sy0=POSE_W//2,POSE_H//2
    ex_=sx0+U*math.sin(math.radians(a)); ey_=sy0+U*math.cos(math.radians(a))
    hx=ex_+F*math.sin(math.radians(cc)); hy=ey_+F*math.cos(math.radians(cc))
    # rounded elbow: quadratic through points pulled 28 % in from the elbow on each segment, straight segments elsewhere
    def lerp(p,q,t): return (p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)
    S,E,H=(sx0,sy0),(ex_,ey_),(hx,hy); P1=lerp(E,S,0.28); P2=lerp(E,H,0.28)
    # r15 (rule 438 / verifier row 28: 'reaching arm a dead-straight rod'): ONE smooth noodle curve shoulder->hand, no fixed elbow, no straight runs;
    # the control point sits beyond the elbow side (or bows sideways when the pose is straight) so every pose arm reads as a bent tube
    dx_,dy_=H[0]-S[0],H[1]-S[1]; ln_=math.hypot(dx_,dy_) or 1; nx_,ny_=dy_/ln_,-dx_/ln_; mx_,my_=(S[0]+H[0])/2,(S[1]+H[1])/2
    side=(E[0]-mx_)*nx_+(E[1]-my_)*ny_
    if abs(side)<1: side=NBOW*0.5*(1 if nx_>=0 else -1)
    bow=math.copysign(max(abs(side)*1.6,NBOW*0.45),side)
    C_=(mx_+nx_*bow,my_+ny_*bow)
    pts=[((1-t)**2*S[0]+2*(1-t)*t*C_[0]+t*t*H[0],(1-t)**2*S[1]+2*(1-t)*t*C_[1]+t*t*H[1]) for t in [i/48 for i in range(49)]]
    W,Hh=POSE_W,POSE_H; big=Image.new('RGBA',(W*SS,Hh*SS),(0,0,0,0)); bd=ImageDraw.Draw(big)
    bd.line([(x*SS,y*SS) for x,y in pts],fill=K,width=AW*SS,joint='curve')
    for x,y in (pts[0],): bd.ellipse([(x-AW/2)*SS,(y-AW/2)*SS,(x+AW/2)*SS,(y+AW/2)*SS],fill=K)
    bd.ellipse([(hx-50)*SS,(hy-50)*SS,(hx+50)*SS,(hy+50)*SS],fill=K)   # mitten 100 px, as arm()
    im=big.resize((W,Hh),Image.LANCZOS)
    # rule 354b (a): the drawing (arm stroke + mitten) must stay POSE_MARGIN px inside the canvas, or the card edge slices it
    bb=im.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox()
    if bb and (bb[0]<POSE_MARGIN or bb[1]<POSE_MARGIN or bb[2]>W-POSE_MARGIN or bb[3]>Hh-POSE_MARGIN):
        raise SystemExit(f'POSE_CLIP {name} {pose} mix={mix} over={over} bbox={bb} canvas={W}x{Hh}')
    return im
def pose_list(c):
    want=c.get('poses')
    if not want: return []
    return list(POSES) if want=='all' else [p for p in want if p in POSES]

# ---- ROUND 6: back-of-head face ('backview' token, expressions.py round 6). Wraps head() for that one token only.
_head_r5=head
def head(name,fk):
    c=C[name]; spec=c['faces'][fk]; ex=spec[3] if len(spec)>3 else ''
    if 'backview' not in ex: return _head_r5(name,fk)
    keep={k:c.get(k) for k in ('nose','fhair','mustache','stache_small','stubble','beard','glasses')}
    c['nose']=False
    for k in ('fhair','mustache','stache_small','stubble','beard','glasses'): c.pop(k,None)
    try: im=_head_r5(name,fk)
    finally:
        for k,v in keep.items():
            if v is None: c.pop(k,None)
            else: c[k]=v
    # Rick's back views (#04 f349-350 chef and captain, #05 f577 farmer) are the PLAIN head disc: no hair mass, no nape line; hats and the
    # hair that shows above the outline stay as drawn. (A first try painted a hair mass over the crown; the rule-330 sheet showed Rick does not.)
    return im
# ---- ROUND 7 (Nov 23 2026, owner review of the inferred moves): new arm drawings, run legs, 2D effect cards, 3/4 back head.
# Owner: clap with elbows out and hands meeting under the chin; chin taps; a jog and a sprint with all four limbs moving; small
# Rick-style effect drawings (his own: speed lines #14 f143-156, dust puffs under heels #12 f1071-1079, blow arcs #04 f1464-1497,
# impact ticks #14 f570-576, sweat drop #04 f394). All [INFERRED] until the owner approves them on the page.
POSES.update({
 'clap_hi_open':(40.4,-122.2,262,319),   # elbows out to the sides, hands apart just under the chin (owner Nov 23); arms sit behind the face disc, so the hands stay below it
 'clap_hi':(40.4,-112.0,262,426),        # mittens meet under the chin
 'chin_tap':(-10,-146),                  # hand 14 deg off the chin, between taps
 'pump_out_hi':(62,150),                 # run: arm forward and up on the outer side, elbow ~90 deg
 'pump_out_lo':(38,12),                  # run: arm swung back and low on the outer side
 'pump_in_hi':(-8,-132),                 # run: forearm swung up across the chest
 'pump_in_lo':(-14,-38),                 # run: hand low across the belly
})
def run_legs(name,phase,side=1):
    """legs card for a run cycle drawn like split_body()'s legs: phase 1 contact (near leg reaching forward, far leg back), 2 air
    (near knee up, far foot kicked back), 3 and 4 the same with the legs swapped. side +1 = running toward screen right."""
    from PIL import ImageFilter as _F, ImageChops as _C
    c=C[name]; kind=c.get('body','tall'); pts,y0,w0,w1,y1=_sil(kind)
    legc=dk(tuple(c.get('legs',(40,36,40))),0.8); LW=32; s_=lambda v:int(v*SS)   # rule607 (was 16)
    W,H=800*SS,H1*SS; im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    fwd,bk=((1,-1) if phase in (1,2) else (-1,1))
    def leg(x,knee,foot,lift_toe,col=None):
        h0=(x,y1-120); cpt=(2*knee[0]-(h0[0]+foot[0])/2,2*knee[1]-(h0[1]+foot[1])/2)   # one noodle curve through the knee (Rick legs bend, no joint)
        P=[((1-t)**2*h0[0]+2*(1-t)*t*cpt[0]+t*t*foot[0],(1-t)**2*h0[1]+2*(1-t)*t*cpt[1]+t*t*foot[1]) for t in [i/28 for i in range(29)]]
        P=_LP(P)
        d.line(_S(P),fill=K,width=s_(LW),joint='curve'); d.line(_S(P),fill=col or legc,width=s_(LW-10),joint='curve')
        for p_ in (P[0],P[-1]): d.ellipse([s_(p_[0]-LW/2),s_(p_[1]-LW/2),s_(p_[0]+LW/2),s_(p_[1]+LW/2)],fill=K)
        fx,fy=foot; fy=_my(fy); d.ellipse([s_(fx-30+side*16),s_(fy-14-lift_toe),s_(fx+34+side*16),s_(fy+18-lift_toe)],fill=K)
    # the leg on the far side of the body is drawn first and a shade darker, so phases 3/4 read as the other leg (front-on cards)
    farleg=('near' if phase in (3,4) else 'far')
    for who,sx in sorted((('near',side*fwd),('far',side*bk)),key=lambda w:w[0]!=farleg):
        x=400+sx*40; col=dk(legc,0.7) if who==farleg else None
        if phase in (1,3):   # contact: front leg reaches, back leg pushes off
            if who=='near': leg(x,(x+side*120,y1+170),(x+side*230,1056),0,col)   # contact foot on the same row as the standing feet
            else: leg(x,(x-side*70,y1+200),(x-side*190,1010),0,col)
        else:               # air: front knee lifted, back foot kicked up behind
            if who=='near': leg(x,(x+side*150,y1+120),(x+side*120,y1+330),0,col)
            else: leg(x,(x-side*60,y1+240),(x-side*220,y1+170),0,col)
    return im.resize((800,H1),Image.LANCZOS)   # sits 1.5 mm behind the torso card, which covers the hip ends
FX_SIZE=600
def fx(kind):
    """2D effect cards, 600x600, drawn in our ink colour. Anchor = card centre."""
    S2=FX_SIZE*SS; im=Image.new('RGBA',(S2,S2),(0,0,0,0)); d=ImageDraw.Draw(im); s_=lambda v:int(v*SS); cx=cy=300
    W_=(255,255,255,255)
    if kind=='clap':      # short dashed strokes bursting out of the clap, both sides
        for ang in (-150,-120,-90,-60,-30,30,150):
            r=math.radians(ang)
            for r0,r1 in ((90,140),(160,210)):
                p0=(cx+r0*math.cos(r),cy+r0*math.sin(r)); p1=(cx+r1*math.cos(r),cy+r1*math.sin(r))
                d.line([(p0[0]*SS,p0[1]*SS),(p1[0]*SS,p1[1]*SS)],fill=K,width=s_(20)); d.line([(p0[0]*SS,p0[1]*SS),(p1[0]*SS,p1[1]*SS)],fill=W_,width=s_(8))   # white core: reads on dark coats
    elif kind=='puff':    # huff: three blow arcs and a small cloud puff out of the nose (to the right; mirrored for left)
        for k,(r0,w) in enumerate(((60,14),(105,12),(150,10))):
            d.arc([s_(cx-r0),s_(cy-r0),s_(cx+r0),s_(cy+r0)],-35,35,fill=K,width=s_(w))
        for (px,py,r) in ((cx+200,cy-20,34),(cx+240,cy+18,28),(cx+186,cy+30,24)):
            d.ellipse([s_(px-r),s_(py-r),s_(px+r),s_(py+r)],fill=W_,outline=K,width=s_(9))
    elif kind=='startle': # jolt ticks all round the head (teardrop ticks like Rick's impact bursts)
        for ang in range(-170,10,20):
            r=math.radians(ang); r0,r1=215,280
            p0=(cx+r0*math.cos(r),cy+r0*math.sin(r)); p1=(cx+r1*math.cos(r),cy+r1*math.sin(r))
            d.line([(p0[0]*SS,p0[1]*SS),(p1[0]*SS,p1[1]*SS)],fill=K,width=s_(13))
        for ang in (-170,-10):
            r=math.radians(ang); p0=(cx+215*math.cos(r),cy+215*math.sin(r)); p1=(cx+290*math.cos(r),cy+290*math.sin(r))
            d.line([(p0[0]*SS,p0[1]*SS),(p1[0]*SS,p1[1]*SS)],fill=K,width=s_(13))
    elif kind=='sweat':   # one sweat drop
        P=[(cx,cy-70)]+[(cx+42*math.sin(t),cy+20-42*math.cos(t)) for t in [math.radians(a) for a in range(-120,121,10)]]
        d.polygon(_S(P),fill=(150,205,240,255),outline=K,width=s_(10)); d.ellipse([s_(cx-14),s_(cy-8),s_(cx-2),s_(cy+10)],fill=W_)
    elif kind=='speed':   # speed lines trailing behind a runner (runner faces right; mirrored for left)
        for y_,x0,x1 in ((-170,40,250),(-90,0,230),(-10,30,270),(70,10,220),(150,50,240)):
            d.line([(s_(x0)),s_(cy+y_),s_(x1),s_(cy+y_)],fill=K,width=s_(10))
    elif kind=='dust':    # dust puffs kicked up under the heels
        for (px,py,r) in ((cx-60,cy+40,52),(cx-130,cy+60,40),(cx+10,cy+70,36),(cx-190,cy+20,28)):
            d.ellipse([s_(px-r),s_(py-r),s_(px+r),s_(py+r)],fill=(236,228,214,255),outline=K,width=s_(9))
    elif kind=='think':   # three small bubbles rising beside the head
        for (px,py,r) in ((cx+40,cy+120,16),(cx+90,cy+60,24),(cx+150,cy-10,34)):
            d.ellipse([s_(px-r),s_(py-r),s_(px+r),s_(py+r)],fill=W_,outline=K,width=s_(8))
    return im.resize((FX_SIZE,FX_SIZE),Image.LANCZOS)
FX_KINDS=('clap','puff','startle','sweat','speed','dust','think')
_head_r6=head
def head(name,fk):
    """'back3qL' / 'back3qR' (token backview + ear side): the back view turned a little toward one side, so an ear and the edge of the
    cheek show at that side (Rick #22 f468-469, #03 f80: on the way round to the back the face slides off the disc)."""
    c=C[name]; spec=c['faces'][fk]; ex=spec[3] if len(spec)>3 else ''
    if 'back3q' not in ex: return _head_r6(name,fk)
    side=1 if 'back3qR' in ex else -1
    sp0=c['faces'][fk]; c['faces'][fk]=[sp0[0],sp0[1],sp0[2],'backview']
    try: im=_head_r6(name,fk)
    finally: c['faces'][fk]=sp0
    w,h=im.size; d=ImageDraw.Draw(im); pt,pb=X.pads(c)
    R=w*400/1024; cx=w/2+side*0; cy=pt+512   # disc centre in card px
    ex_=cx+side*R*0.93; ey=cy+R*0.12; er=R*0.15
    skin=im.getpixel((int(cx),int(cy+R*0.3)))[:3]+(255,)   # the disc's own (scene-tinted) skin
    d.ellipse([ex_-er,ey-er*1.3,ex_+er,ey+er*1.3],fill=skin,outline=K,width=int(OUT*w/1024*0.8))
    d.arc([cx-R*0.98,cy-R*0.98,cx+R*0.98,cy+R*0.98],(10 if side>0 else 150),(30 if side>0 else 170),fill=K,width=int(OUT*w/1024*0.5))
    return im
# ---- ROUND 8 (Nov 23 2026, owner review of round 7): the BODY turns with the head (look back, turn away).
# Rick swaps the whole figure, not just the head, when someone turns to the back: #04 f349-350 (captain: whole figure to a back view),
# #22 f469-470 (head + torso swap to the back drawing, one 3/4 in-between), #03 f80 (body to 3/4 back in 1 f). Our torso card is turned
# like a cylinder: the front details slide toward the turned side and wrap out of view, the revealed side is plain coat (the back), and
# the original outline is kept, so the silhouette and limb joins do not move. Feet turn with it. [INFERRED drawings]
def turn_top(name,theta):
    """torso card turned theta degrees (+ = toward screen right; 180 = back view)"""
    top=split_body(name,0)[0]; A=np.asarray(top).astype(np.float32); H,W=A.shape[:2]; a=A[...,3]
    from PIL import ImageFilter as _F
    m=Image.fromarray((a>8).astype(np.uint8)*255); er=np.asarray(m.filter(_F.MinFilter(2*int(BOUT*0.8)+1)))>0
    ring=(a>8)&~er
    c=C[name]; coat=np.array(list(c['coat'][:3])+[255],np.float32); shade=np.array(list(dk(tuple(c['coat'][:3]),0.74)),np.float32)
    out=A.copy(); th=math.radians(theta)
    for y in range(H):
        xs=np.nonzero(er[y])[0]
        if len(xs)<4: continue
        xl,xr=xs[0],xs[-1]; cx=(xl+xr)/2; R=max(1.0,(xr-xl)/2)
        for x in range(xl,xr+1):
            u=max(-1.0,min(1.0,(x-cx)/R)); phi=math.asin(u)-th
            if abs(phi)<=math.pi/2:
                sx_=int(round(cx+R*math.sin(phi)))
                if er[y,min(W-1,max(0,sx_))]: out[y,x]=A[y,sx_]; continue
            out[y,x]=shade if x<cx-0.33*R else coat   # the coat's back, with the same cel shadow side as the front
        if abs(theta)>=150:   # back view: a centre seam
            for x in range(int(cx)-3,int(cx)+4): out[y,x]=np.array(list(dk(tuple(c['coat'][:3]),0.55)),np.float32)
    out[ring]=A[ring]
    return Image.fromarray(out.clip(0,255).astype(np.uint8),'RGBA')
def turned_legs(name,kind,side=1):
    """legs card for a turned body: kind 'turn' (both feet point to `side`) or 'back' (feet seen from behind)"""
    c=C[name]; k_=c.get('body','tall'); pts,y0,w0,w1,y1=_sil(k_)
    legc=dk(tuple(c.get('legs',(40,36,40))),0.8); LW=32; s_=lambda v:int(v*SS)   # rule607 (was 16)
    im=Image.new('RGBA',(800*SS,H1*SS),(0,0,0,0)); d=ImageDraw.Draw(im)
    for sx in (-1,1):
        x=400+sx*(44 if kind=='turn' else 56); fx=x+(side*14 if kind=='turn' else sx*8); fy=1056
        y_0=y1-120; cx_=(x+fx)/2+(side*18 if kind=='turn' else sx*14); cy_=(y_0+fy)/2
        P=[((1-t)**2*x+2*(1-t)*t*cx_+t*t*fx,(1-t)**2*y_0+2*(1-t)*t*cy_+t*t*fy) for t in [i/24 for i in range(25)]]
        col=dk(legc,0.7) if (kind=='turn' and sx==-side) else legc   # far leg a shade darker
        P=_LP(P); fy=_my(fy)
        d.line(_S(P),fill=K,width=s_(LW),joint='curve'); d.line(_S(P),fill=col,width=s_(LW-10),joint='curve')
        for p_ in (P[0],P[-1]): d.ellipse([s_(p_[0]-LW/2),s_(p_[1]-LW/2),s_(p_[0]+LW/2),s_(p_[1]+LW/2)],fill=K)
        if kind=='turn': d.ellipse([s_(fx-24+side*30),s_(fy-14),s_(fx+40+side*30),s_(fy+18)],fill=K)   # foot pointing to the side
        else: d.ellipse([s_(fx-26),s_(fy-12),s_(fx+26),s_(fy+16)],fill=K)                             # heel seen from behind
    return im.resize((800,H1),Image.LANCZOS)
TOP_TURNS={'q':45,'qb':135,'back':180}
# ---- ROUND 8b (owner review 2, Nov 23 14:46Z): clap hands higher and touching; chin taps higher on the face; clap dashes start
# outside the body outline. These hands sit IN FRONT of the face (owner asked for it; exception to rule 268, see FRONT_POSES).
POSES.update({
 'clap_up_open':(40.4,-130.65,262,421.5),   # elbows out, hands apart over the chin line (hand centre -150,-75 px from the shoulder)
 'clap_up':(40.4,-123.2,262,501.6),        # mittens touch at the body centre, over the chin line (hand centre -250,-75)
 'chin_hi':(32.7,-149.67,166,474.7),        # hand on the chin and lower face, elbow tucked (Rick #24 f1112-1116 think pose, higher contact)
 'chin_hi_tap':(36.0,-145.78,166,422.4),    # hand drops off the face between taps
})
FRONT_POSES={'clap_up_open','clap_up','chin_hi','chin_hi_tap'}   # drawn between the face (-12 mm) and the head effects (-16 mm)
def _fx_clap2(d,cx,cy,s_,W_):
    """r8b clap dashes: two short strokes per ray, upward and outward only, starting OUTSIDE the body outline (radius 205-290 px of
    a 600 px card = 0.24-0.34 m at 0.7 m), so they read off to the side of the character but close to it (owner Nov 23 14:46Z)"""
    for ang in (-172,-155,-138,-42,-25,-8):
        r=math.radians(ang)
        for r0,r1 in ((218,250),(262,292)):
            p0=(cx+r0*math.cos(r),cy+r0*math.sin(r)); p1=(cx+r1*math.cos(r),cy+r1*math.sin(r))
            d.line([(p0[0]*SS,p0[1]*SS),(p1[0]*SS,p1[1]*SS)],fill=K,width=s_(20)); d.line([(p0[0]*SS,p0[1]*SS),(p1[0]*SS,p1[1]*SS)],fill=W_,width=s_(8))
_fx_r7=fx
def fx(kind):
    if kind!='clap2': return _fx_r7(kind)
    S2=FX_SIZE*SS; im=Image.new('RGBA',(S2,S2),(0,0,0,0)); d=ImageDraw.Draw(im); s_=lambda v:int(v*SS)
    _fx_clap2(d,300,300,s_,(255,255,255,255))
    return im.resize((FX_SIZE,FX_SIZE),Image.LANCZOS)
FX_KINDS=FX_KINDS+('clap2',)
# ---- ROUND 8c (owner Nov 23 15:02Z: "make a walking animation"): walk cycle legs + arm swing drawings. Rick #12 f145-205 walks with the
# legs redrawn on every drawing, one foot always on the ground, short strides, arms swinging opposite the legs. [INFERRED] timing.
POSES.update({
 'walk_out':(22,30),     # walk: arm swung forward/out, a soft elbow (opposite the forward leg)
 'walk_in':(-10,-4),     # walk: arm swung back/in, nearly straight
 'walk_mid':(4,6),       # walk passing drawing: arm by the side
})
def walk_legs(name,phase,side=1):
    """legs card for a walk cycle, same build as run_legs(): 1 contact (front heel down, back toe pushing off, both feet on the floor row),
    2 passing (support leg straight under the hip, swing foot lifted 60 px and passing), 3/4 the same with the legs swapped.
    side +1 = walking toward screen right. No airborne drawing: one foot is always on row 1056."""
    c=C[name]; kind=c.get('body','tall'); pts,y0,w0,w1,y1=_sil(kind)
    legc=dk(tuple(c.get('legs',(40,36,40))),0.8); LW=32; s_=lambda v:int(v*SS)   # rule607 (was 16)
    W,H=800*SS,H1*SS; im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    def leg(x,knee,foot,lift_toe,col=None,heel=False):
        h0=(x,y1-120); cpt=(2*knee[0]-(h0[0]+foot[0])/2,2*knee[1]-(h0[1]+foot[1])/2)
        P=[((1-t)**2*h0[0]+2*(1-t)*t*cpt[0]+t*t*foot[0],(1-t)**2*h0[1]+2*(1-t)*t*cpt[1]+t*t*foot[1]) for t in [i/28 for i in range(29)]]
        P=_LP(P)
        d.line(_S(P),fill=K,width=s_(LW),joint='curve'); d.line(_S(P),fill=col or legc,width=s_(LW-10),joint='curve')
        for p_ in (P[0],P[-1]): d.ellipse([s_(p_[0]-LW/2),s_(p_[1]-LW/2),s_(p_[0]+LW/2),s_(p_[1]+LW/2)],fill=K)
        fx,fy=foot; fy=_my(fy); d.ellipse([s_(fx-30+side*16),s_(fy-14-lift_toe),s_(fx+34+side*16),s_(fy+18-lift_toe)],fill=K)
    farleg=('near' if phase in (3,4) else 'far')
    fwd,bk=((1,-1) if phase in (1,2) else (-1,1))
    for who,sx in sorted((('near',side*fwd),('far',side*bk)),key=lambda w:w[0]!=farleg):
        x=400+(side if who=='near' else -side)*36; col=dk(legc,0.7) if who==farleg else None   # forward/support role on the walk side's hip: legs never cross
        if phase in (1,3):   # contact: front heel down ahead, back foot behind on its toe; both on the floor row
            if who=='near': leg(x,(x+side*70,y1+230),(x+side*130,1056),6,col)
            else: leg(x,(x-side*50,y1+240),(x-side*120,1050),0,col)
        else:               # passing: support leg under the hip, swing foot lifted beside it
            if who=='near': leg(x,(x+side*6,y1+250),(x+side*10,1056),0,col)
            else: leg(x,(x+side*40,y1+190),(x-side*10,996),0,col)
    return im.resize((800,H1),Image.LANCZOS)
# ---- ROUND 9 (owner Nov 23 10:49 AM CT: the round-8 walk "feels unnatural"; vary stride by situation, better arms and legs).
# Rick #12 f145-205: legs redrawn every 2 f, noodle legs that bend at the knee as the foot swings, a step every ~7.5 f (median of 23
# Rick walk cadences), no squash and stretch on walks, bodies slide while the legs cycle, arms hang and swing a little about the shoulder
# (guide: rotating the rest arm about the shoulder is kept for walking swing). Our walk v2 is a CONTINUOUS cycle (not 4 held drawings):
# each leg follows a stance (foot flat, sliding back) and a swing (foot lifts on a sine and comes forward with ease-in-out); the knee
# bends by keeping the leg length, so a lifted or reaching foot bends it the way Rick's do. [INFERRED: stride, lift, cadence]
WALK_STYLES={   # stride px (foot travel per step on an 800 px card), lift px, drawings per cycle (on 2s), hips apart px, toe lift px
 'st':dict(name='stroll',stride=96,lift=36,n=10,toe=6),    # 20 f cycle = 10 f a step: easy, unhurried
 'nm':dict(name='walk',  stride=140,lift=52,n=8, toe=8),   # 16 f cycle = 8 f a step (Rick median 7.5)
 'br':dict(name='brisk', stride=186,lift=70,n=6, toe=10),  # 12 f cycle = 6 f a step: in a hurry
}
def walk2_legs(name,style,i,view='R'):
    """walk v2 legs card: drawing i of WALK_STYLES[style]['n']; view 'R'/'L' = walking across toward screen right/left (3/4 body),
    'F' = walking toward the camera (front body; knees bend outward, feet lift; feet never below row 1056). Leg A (light) and leg B (a shade darker, drawn first)
    are half a cycle apart; one foot is always on row 1056 (each leg is in stance for half the cycle)."""
    W_=WALK_STYLES[style]; c=C[name]; kind=c.get('body','tall'); pts,y0,w0,w1,y1=_sil(kind)
    legc=dk(tuple(c.get('legs',(40,36,40))),0.8); LW=32; s_=lambda v:int(v*SS)   # rule607 (was 16)
    im=Image.new('RGBA',(800*SS,H1*SS),(0,0,0,0)); d=ImageDraw.Draw(im)
    side=-1 if view=='L' else 1; hy=y1-120; L0=1056-hy; Lc=L0*1.01
    def foot_at(p):
        if p<0.5:   # stance: foot flat, slides from front to back; heel rises in the last fifth (toe-off)
            t=p/0.5; return W_['stride']/2-W_['stride']*t,0.0,(W_['toe']*max(0.0,(t-0.8)/0.2))
        t=(p-0.5)/0.5; e=(1-math.cos(math.pi*t))/2   # swing: ease-in-out forward, sine lift
        return -W_['stride']/2+W_['stride']*e,W_['lift']*math.sin(math.pi*t),0.0
    def draw(hx,p,col,sx):
        dx,lift,toe=foot_at(p)
        if view=='F':   # toward the camera: travel is depth, so the foot stays under the hip; the knee bows outward
            fx_=hx+sx*6; fy=1056-lift; dd=math.hypot(dx*0.35,fy-hy); kdir=sx   # feet stay on the floor row (rigcheck FOOT); depth shortens the leg only a little   # a foot further forward sits a touch lower
        else:
            fx_=hx+side*dx; fy=1056-lift; dd=math.hypot(fx_-hx,fy-hy); kdir=side
        # thigh + shin of equal length Lc/2 with a ROUNDED knee (like the arm elbow), knee pushed out perpendicular to the hip-foot line
        cx_,cy_=(hx+fx_)/2,(hy+fy)/2; ux,uy=(fx_-hx)/max(dd,1),(fy-hy)/max(dd,1); nx,ny=-uy,ux
        if nx*kdir<0: nx,ny=-nx,-ny
        if view=='F': nx,ny=kdir*0.25,0.0   # rvk (owner Dec 3: bowed-out legs look horrible): knee flares a little only, was 0.8
        b=0.5*math.sqrt(max(0.0,Lc*Lc-dd*dd)); Kn=(cx_+nx*b,cy_+ny*b)
        def lerp(P_,Q_,t): return (P_[0]+(Q_[0]-P_[0])*t,P_[1]+(Q_[1]-P_[1])*t)
        S0,F0=(hx,hy),(fx_,fy); A_=lerp(Kn,S0,0.30); B_=lerp(Kn,F0,0.30)
        P=[lerp(S0,A_,k/12) for k in range(13)]+[((1-t)**2*A_[0]+2*(1-t)*t*Kn[0]+t*t*B_[0],(1-t)**2*A_[1]+2*(1-t)*t*Kn[1]+t*t*B_[1]) for t in [k/16 for k in range(1,17)]]+[lerp(B_,F0,k/12) for k in range(1,13)]
        P=_LP(P); fy=_my(fy)
        d.line(_S(P),fill=K,width=s_(LW),joint='curve'); d.line(_S(P),fill=col,width=s_(LW-10),joint='curve')
        for p_ in (P[0],P[-1]): d.ellipse([s_(p_[0]-LW/2),s_(p_[1]-LW/2),s_(p_[0]+LW/2),s_(p_[1]+LW/2)],fill=K)
        if view=='F': d.ellipse([s_(fx_-28),s_(fy-14-toe),s_(fx_+28),s_(fy+16-toe)],fill=K)
        else: d.ellipse([s_(fx_-30+side*16),s_(fy-14-toe),s_(fx_+34+side*16),s_(fy+18-toe)],fill=K)
    p=i/W_['n']; hs=40 if view=='F' else 20   # hips: wide apart from the front, nearly one line from the side (legs overlap, never an X)
    draw(400+(-hs if view=='F' else -side*hs),(p+0.5)%1.0,dk(legc,0.7),-1)   # leg B, far / darker, first
    draw(400+(hs if view=='F' else side*hs),p,legc,1)                        # leg A
    return im.resize((800,H1),Image.LANCZOS)
# ---- ROUND 10 (owner Nov 23 2:31 PM CT: walk arms swung together and stayed bent inward; arms must swing opposite each other, changing
# with each step). Rick #24 f733-771 (pedestrian walking across, 3/4 body): the arm on the trailing side hangs in FRONT of the torso and
# swings forward (hand toward the walk direction, elbow softly bent, hand up to the belly) and back (nearly straight, hand behind the
# hip); the leading-side arm is mostly hidden BEHIND the torso and shows its hand ahead of or behind the body on the opposite beat.
# Rick #04 f941-952 / #12 f145-205 (toward camera): arms hang a little away from the body and swing gently. Drawings on 2s like the legs.
WALK_ARMS={   # (a, cc) back extreme -> forward extreme, per role; a = upper arm from straight down (+ outward), cc = forearm direction
 'st':{'n':((10,14),(-14,-38)),'f':((-6,-6),(16,34)),'t':((8,10),(3,-16))},
 'nm':{'n':((16,22),(-24,-62)),'f':((-8,-8),(22,50)),'t':((10,13),(2,-28))},
 'br':{'n':((22,30),(-32,-92)),'f':((-10,-10),(28,72)),'t':((12,16),(0,-44))},
}
def _walk_arm_poses():
    for st,R in WALK_ARMS.items():
        n=WALK_STYLES[st]['n']
        for role,(bk,fw) in R.items():
            for k in range(n):
                w=(1+math.cos(2*math.pi*k/n))/2   # k=0: forward extreme, k=n/2: back extreme
                POSES[f'wa{st}{role}{k}']=(round(bk[0]+(fw[0]-bk[0])*w,2),round(bk[1]+(fw[1]-bk[1])*w,2))
_walk_arm_poses()
BACK_POSE_ROLE='f'   # walk poses 'wa<st>f<k>' (leading-side arm) are drawn BEHIND the torso (lib BACK_Y)
def bodysit(name,drop=258):
    """rvk v2 (owner Dec 5, rule 535: 'the family isn't seated on the couch in any manner'): seated front view. The garment stays; the
    standing legs are erased and redrawn as two foreshortened thighs (knee ovals just under the hem) and short shins to feet on the floor.
    The scene lowers the character by `drop` rows (1.075 mm each) so the hem sits on the seat cushion."""
    import numpy as _np
    im=body(name); a=_np.array(im); al=a[:,:,3]; W_=al.shape[1]
    gb=int(_np.where((al>0).sum(1)>W_*0.25)[0].max())
    a[gb+1:,:,:]=0; im=Image.fromarray(a); d=ImageDraw.Draw(im)
    c=C[name]; legc=dk(tuple(c.get('legs',(40,36,40))),0.8)
    fy=1226-drop-8
    for sx in(-1,1):
        kx=400+sx*70; ky=gb+6
        d.ellipse([kx-50,ky-30,kx+50,ky+42],fill=K); d.ellipse([kx-40,ky-22,kx+40,ky+32],fill=legc)   # knee: the thigh seen end-on
        d.line([(kx,ky+30),(kx+sx*4,fy)],fill=K,width=14); d.line([(kx,ky+30),(kx+sx*4,fy)],fill=legc,width=5)
        d.ellipse([kx+sx*4-30+sx*14,fy-12,kx+sx*4+32+sx*14,fy+16],fill=K)
    return im
if __name__=='__main__':
    out={}
    import os as _os; ONLY=[x for x in _os.environ.get('ONLY','').split(',') if x]
    for n,c in C.items():
        if ONLY and n not in ONLY: continue
        for fk in c['faces']:
            _fp=f'{T}{n}_h_{fk}.png'
            if _os.environ.get('SKIPEXIST') and _os.path.exists(_fp) and _os.path.getsize(_fp)>2000:
                try: Image.open(_fp).load(); continue
                except Exception: pass
            head(n,fk).save(_fp)
        body(n).save(f'{T}{n}_body.png'); body(n,1).save(f'{T}{n}_bodyw1.png'); body(n,2).save(f'{T}{n}_bodyw2.png')
        for p in c.get('props',[None]): arm(n,p).save(f'{T}{n}_arm{"_"+p if p else ""}.png')
        arm(n).save(f'{T}{n}_arm.png'); arm(n,straight=4).save(f'{T}{n}_armS.png')
        if c.get('combos') or c.get('combos_approved'):   # round 6 (opt-in): split torso/legs cards for lib.combo()
            _t,_l=split_body(n); _t.save(f'{T}{n}_btop.png'); _l.save(f'{T}{n}_blegs.png')
            for _s in (1,2): split_body(n,_s)[1].save(f'{T}{n}_blegsw{_s}.png')
            for _k,_t in TOP_TURNS.items():   # round 8: turned torso cards + turned feet
                if _k=='back': turn_top(n,180).save(f'{T}{n}_btopback.png')
                else: turn_top(n,_t).save(f'{T}{n}_btop{_k}R.png'); turn_top(n,-_t).save(f'{T}{n}_btop{_k}L.png')
            turned_legs(n,'turn',1).save(f'{T}{n}_blegsturnR.png'); turned_legs(n,'turn',-1).save(f'{T}{n}_blegsturnL.png'); turned_legs(n,'back').save(f'{T}{n}_blegsback.png')
            for _ph in (1,2,3,4):   # round 7: run cycle legs, both directions (no mirrored cards, rule 272)
                walk_legs(n,_ph,1).save(f'{T}{n}_blegswalkR{_ph}.png'); walk_legs(n,_ph,-1).save(f'{T}{n}_blegswalkL{_ph}.png')   # r8c walk
            for _st,_W in WALK_STYLES.items():   # r9 walk v2 (continuous cycle, three strides, across both ways + toward camera)
                for _i in range(_W['n']):
                    for _v in 'RLF': walk2_legs(n,_st,_i,_v).save(f'{T}{n}_blegswk{_v}{_st}{_i}.png')
            for _ph in (1,2,3,4):   # bcn fix: d5 had this line inside the walk-style loop, so only run phase 4 was ever written (jog/sprint need 1-4)
                run_legs(n,_ph,1).save(f'{T}{n}_blegsrunR{_ph}.png'); run_legs(n,_ph,-1).save(f'{T}{n}_blegsrunL{_ph}.png')
        for _p in pose_list(c):   # round 5 proposal (opt-in "poses"): pose card, 1-frame in-between from rest, overshoot for settles
            pose_arm(n,_p).save(f'{T}{n}_arm_pose_{_p}.png'); pose_arm(n,_p,mix=0.5).save(f'{T}{n}_arm_pose_{_p}_m.png'); pose_arm(n,_p,over=9).save(f'{T}{n}_arm_pose_{_p}_o.png')
        # r7 (rule 272): left arms get their own mirrored texture, never a negative object scale (the PC GPU drew a mirrored card as a black box)
        import glob as _g
        for fp in _g.glob(f'{T}{n}_arm*.png'):
            if fp.endswith('_L.png'): continue
            Image.open(fp).transpose(Image.FLIP_LEFT_RIGHT).save(fp[:-4]+'_L.png')
    if ONLY and '__fx__' not in ONLY: raise SystemExit('PART_OK')
    for _k in FX_KINDS:   # round 7: effect cards (shared by every character), both facings
        _im=fx(_k); _im.save(f'{T}fx_{_k}.png'); _im.transpose(Image.FLIP_LEFT_RIGHT).save(f'{T}fx_{_k}_L.png')
    # preview
    pv=Image.new('RGBA',(300*len(C),700),(236,230,218,255))
    for i,n in enumerate(C):
        b=Image.open(f'{T}{n}_body.png').resize((240,330)); h=Image.open(f'{T}{n}_h_{list(C[n]["faces"])[0]}.png').resize((260,260))
        pv.alpha_composite(b,(i*300+30,330)); pv.alpha_composite(h,(i*300+20,110))
    pv.convert('RGB').save('/root/cc/cast_preview.jpg')
    faces=[]
    for n,c in C.items():
        for fk in c['faces']: faces.append(Image.open(f'{T}{n}_h_{fk}.png').resize((128,128)))
    sh=Image.new('RGBA',(128*16,128*((len(faces)+15)//16)),(236,230,218,255))
    for i,f in enumerate(faces): sh.alpha_composite(f,((i%16)*128,(i//16)*128))
    sh.convert('RGB').save('/root/cc/faces_sheet.jpg'); print('CAST_OK',len(faces),'faces')

def hands(n):
    """ARM2 hand textures (mitten + prop) for kind n, both facings"""
    c=C[n]
    for p in [None]+[q for q in c.get('props',[]) if q]:
        im=arm(n,p,raw=True); nm=f"{T}{n}_hand{'_'+p if p else ''}"
        im.save(nm+'.png'); im.transpose(Image.FLIP_LEFT_RIGHT).save(nm+'_L.png')
