# Grade style stills with the London post chain (post_ldn functions) + restyle targets, add captions (+ scrim 434), measure matrix rows.
import sys, os, json, glob, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
K=0.75
ARGV=list(sys.argv); sys.argv=['post_ldn.py','/tmp','/tmp/x',str(K)]
src=open('/root/cc/src/post_ldn.py').read().split("if __name__=='__main__':")[0]
G={'__name__':'pl'}; exec(src,G)
gray=G['gray']; apply=G['apply']; finish=G['finish']; floor_=G['floor_']; vig=G['vig']; hotcap=G['hotcap']; solve=G['solve']; vratio=G['vratio']; hsv_s=G['hsv_s']; CAPS=G['CAPS']; cap_layer=G['cap_layer']
W,H=G['W'],G['H']
NIGHT=('S01','S02','S03','S04','S05','S06','S07')
BEAT={**{n:'dark' for n in NIGHT},**{n:'day' for n in ('S08','S09','S10','S11','S13','S15')},'S12':'sea','S14':'lit','S16':'day','S17':'lit','S18':'lit'}
LT={'dark':0.22,'day':0.50,'sea':0.50,'lit':0.47}
VK={'dark':0.80,'day':0.28,'sea':0.0,'lit':0.70}      # 415 classes: pool/iris 0.05-0.40, daylight 0.70-0.90, open sea 0.95-1.05
VCLASS={'dark':(0.05,0.40),'day':(0.70,0.90),'sea':(0.95,1.05),'lit':(0.05,0.40)}
TINT=G['TINT']
def grain(o,sig):
    rng=np.random.default_rng(7); n=rng.normal(0,sig,o.shape[:2]).astype(np.float32)[...,None]; return np.clip(o+n,0,1)
def lap(g):
    return float((-4*g[1:-1,1:-1]+g[:-2,1:-1]+g[2:,1:-1]+g[1:-1,:-2]+g[1:-1,2:]).var())
def hue(c):
    r,g,b=c; return float(np.degrees(np.arctan2(np.sqrt(3)*(g-b),2*r-g-b))%360)
def cvd(x,kind):
    M={'protan':[[0.152286,1.052583,-0.204868],[0.114503,0.786281,0.099216],[-0.003882,-0.048116,1.051998]],
       'deutan':[[0.367322,0.860646,-0.227968],[0.280085,0.672501,0.047413],[-0.011820,0.042940,0.968881]],
       'tritan':[[1.255528,-0.076749,-0.178779],[-0.078411,0.930809,0.147602],[0.004733,0.691367,0.303900]]}[kind]   # Machado 2009 severity 1.0
    lin=x**2.2; y=np.clip(lin@np.array(M,np.float32).T,0,1)**(1/2.2)
    return float(np.abs(y-x).mean()/max(x.mean(),1e-4)*100)
def swatches(x,k=4):
    z=x[::6,::6].reshape(-1,3).astype(np.float32); crit=(cv2.TERM_CRITERIA_EPS+cv2.TERM_CRITERIA_MAX_ITER,20,0.5)
    _,lab,cen=cv2.kmeans(z,k,None,crit,3,cv2.KMEANS_PP_CENTERS); cnt=np.bincount(lab.ravel(),minlength=k)
    return [(cen[i].tolist(),int(cnt[i])) for i in np.argsort(-cnt)]
PREF={}; PARAMS={}
if os.environ.get('GRADEREF'): PREF=json.load(open(os.environ['GRADEREF']))

BOXES=json.load(open('/root/ldn/style/boxes.json'))
# r22 (verifier r20: the S05 face light spilled ~60 px off offA's head): boxes.json is the Nov 30 hand-drawn set, and S05's
#     frame has since moved (lens shift), so the skin/face-lift ellipse sat off the head. With GRADEBOX=<shotlist with mask-render
#     head boxes> the head boxes come from the current round's mask render instead.
if os.environ.get('GRADEBOX') and os.path.exists(os.environ['GRADEBOX']):
    for _s in json.load(open(os.environ['GRADEBOX']))['scenes']:
        _k=f"{_s['id']}:{_s.get('still_frame')}"; _hb={h['name']:h['box'] for h in _s.get('head_boxes',[])}
        for _kk in [k for k in BOXES if k.split(':')[0]==_s['id']]:
            for _h in BOXES[_kk]:
                if _h['name'] in _hb: _h['head']=list(_hb[_h['name']])
SPEAK_FACE=0.95
def skinprot(o,shot,f):
    """355/369: undo the grade's colour cast on skin (skin-hued pixels in each head box are scaled so their G/R, B/R medians sit
    on the reference 0.92/0.86; per channel, clamped) and 397b: lift a dim face so its p98 luma reaches 0.90. Soft elliptical mask."""
    hs=BOXES.get(f'{shot}:{f}',[]); Hh,Ww=o.shape[:2]
    for h in hs:
        x0,y0,x1,y1=h['head']; bw,bh=(x1-x0)*Ww,(y1-y0)*Hh; px,py=0.2*bw,0.2*bh
        X0,Y0,X1,Y1=int(x0*Ww-px),int(y0*Hh-py),int(x1*Ww+px)+1,int(y1*Hh+py)+1
        X0,Y0=max(X0,0),max(Y0,0); X1,Y1=min(X1,Ww),min(Y1,Hh)
        if X1-X0<8 or Y1-Y0<8: continue
        yy,xx=np.mgrid[Y0:Y1,X0:X1]
        dx=np.maximum(np.maximum(x0*Ww-xx,xx-x1*Ww),0)/px; dy=np.maximum(np.maximum(y0*Hh-yy,yy-y1*Hh),0)/py
        e=np.clip(1-np.maximum(dx,dy),0,1).astype(np.float32); e=e*e*(3-2*e)   # 1 inside the head box, fades to 0 over 20 % outside
        cy,cx=(y0+y1)/2*Hh,(x0+x1)/2*Ww; el=np.clip((1.0-np.sqrt(((xx-cx)/(bw/2))**2+((yy-cy)/(bh/2))**2))/0.5,0,1).astype(np.float32); el=el*el*(3-2*el)
        c0=o[Y0:Y1,X0:X1].copy(); TG,TB=0.92,0.86
        bx0,by0,bx1,by1=int(x0*Ww)-X0,int(y0*Hh)-Y0,int(x1*Ww)-X0,int(y1*Hh)-Y0
        for outer in range(4):
          c=c0.copy(); gr=br=sg=sb=0; msum=0
          for it in range(6):
              mx=c.max(-1); mn=c.min(-1); sat=(mx-mn)/np.maximum(mx,1e-4)
              hd=np.degrees(np.arctan2(np.sqrt(3)*(c[...,1]-c[...,2]),2*c[...,0]-c[...,1]-c[...,2]))%360
              m=((((hd<50)|(hd>345))&(sat<0.6))|(sat<0.08))&(mx>0.22)&(el>0.05)   # face-card skin incl. pale (unsaturated) skin, not hats/ink
              if it==0: m0=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8))>0; msum=int(m0.sum())   # open: drop stubble dots/ink specks
              m=m0
              if msum<30: break
              q=c[m]; r=np.maximum(q[:,0],1e-3); gr=float(np.median(q[:,1]/r)); br=float(np.median(q[:,2]/r))
              if abs(gr-TG)<0.01 and abs(br-TB)<0.01: break
              sg=np.clip(TG/max(gr,1e-3),0.85,1.4); sb=np.clip(TB/max(br,1e-3),0.85,1.6)
              w=cv2.GaussianBlur((e*m0).astype(np.float32),(0,0),1.2)
              n=c.copy(); n[...,1]*=1+(sg-1)*w; n[...,2]*=1+(sb-1)*w; c=np.clip(n,0,1)
          Y0_=gray(c0); Y1_=gray(c); c=np.clip(c*np.clip(Y0_/np.maximum(Y1_,1e-4),1,1.25)[...,None],0,1)
          cb=c[by0:by1,bx0:bx1]; mxb=cb.max(-1); snb=(mxb-cb.min(-1))/np.maximum(mxb,1e-4)
          hb=np.degrees(np.arctan2(np.sqrt(3)*(cb[...,1]-cb[...,2]),2*cb[...,0]-cb[...,1]-cb[...,2]))%360
          mb=((hb<50)|(hb>345))&(snb>0.08)&(snb<0.75)&(mxb>0.25)   # the look check's own skin mask on the head box
          if mb.sum()<30: break
          qb=cb[mb]; rb=np.maximum(qb[:,0],1e-3); gl=float(np.median(qb[:,1]/rb)); bl=float(np.median(qb[:,2]/rb))
          if abs(gl-0.92)<0.015 and abs(bl-0.86)<0.015: break
          TG=float(np.clip(TG+(0.92-gl),0.8,1.0)); TB=float(np.clip(TB+(0.86-bl),0.7,1.0))
        # r22 (verifier r20 row 11: a pale cream disc spilled ~60 px off offA's head onto the S05 door): the lift weight was the
        #     head ellipse alone, so the cream door inside it brightened too. The lift now stays on the face card: the skin mask,
        #     closed and grown 3 px, and only where it touches the head box's own connected skin region.
        _sk=(m0 if msum>=30 else np.ones(c.shape[:2],bool)).astype(np.uint8)
        _n_,_lab=cv2.connectedComponents(_sk); _cc=_lab[min((by0+by1)//2,_sk.shape[0]-1),min((bx0+bx1)//2,_sk.shape[1]-1)] if _n_>1 else 0
        if _cc>0: _sk=(_lab==_cc).astype(np.uint8)
        _skw=cv2.GaussianBlur(cv2.dilate(_sk,np.ones((7,7),np.uint8)).astype(np.float32),(0,0),1.5)
        Yf=gray(c); p98=float(np.percentile(Yf[e>0.99],98))
        for _ in range(3):
            if p98>=SPEAK_FACE-0.01: break
            c=np.clip(c*(1+(SPEAK_FACE/max(p98,1e-3)-1)*np.maximum(el,0.6*e)*_skw)[...,None],0,1); p98=float(np.percentile(gray(c)[e>0.99],98))
        o[Y0:Y1,X0:X1]=c; m=np.ones(1); w=e
        if os.environ.get("SKDBG"): print("skinprot",shot,h["name"],msum,round(gr,3),round(br,3),round(float(sg),3),round(float(sb),3),round(p98,3),float(w.max()),file=sys.stderr)
    return o
def deliver(x):
    sig=0.8*x.shape[1]/1080; y=x+0.6*(x-cv2.GaussianBlur(x,(0,0),sig))
    k=np.ones((3,3),np.uint8); lo=cv2.erode(x,k)-0.03; hi=cv2.dilate(x,k)+0.03
    return np.clip(np.clip(y,lo,hi),0,1).astype(np.float32)
def grade(path,shot,f,caption=True):
    raw=np.asarray(Image.open(path).convert('RGB').resize((W,H),Image.LANCZOS),np.float32)/255
    b=G['beat']=BEAT[shot]; G['PROT'][0]=True
    key=f'{shot}_{f}'
    if key in PREF: best=(0,tuple(PREF[key]['p']))
    else: best=solve([raw[::8,::8]],TINT[shot],LT[b],VK[b],1.8 if b!='day' else 2.0)
    o0=finish(apply(raw,best[1])); o0=floor_(o0)
    lo_,hi_=VCLASS[b]; tgt=(lo_+hi_)/2; a_,b_=0.0,0.98
    if False: k=PREF[key]['k']   # r6: always re-solve the vignette (geometry changes move the class ratio)
    elif vratio(o0)<=tgt and lo_<0.9: k=0.0
    elif vratio(o0)<lo_:   # r3: open class below 0.95 (S12 sea): lift the corners (negative vignette)
        a_,b_=-0.8,0.0
        for _ in range(16):
            k=(a_+b_)/2
            if vratio(vig(o0,k))>tgt: a_=k
            else: b_=k
        k=(a_+b_)/2
    else:
        for _ in range(16):
            k=(a_+b_)/2
            if vratio(vig(o0,k))>tgt: a_=k
            else: b_=k
        k=(a_+b_)/2
    G['VKUSED']=k; o=vig(o0,k)
    PARAMS[key]=dict(p=[float(x) if not isinstance(x,(list,tuple)) else list(x) for x in best[1]],k=float(k))
    if shot in ('S16','S17','S18'): o=hotcap(o)
    BAND={'dark':(0.12,0.30),'day':(0.40,0.65),'sea':(0.40,0.65),'lit':(0.40,0.65)}[b]
    for _ in range(24):   # tone clamp into the beat band (414), gamma on luma
        m_=float(gray(o).mean())
        if m_>BAND[1]-0.015: o=np.clip(o,0,1)**1.08
        elif m_<BAND[0]+0.015: o=np.clip(o,0,1)**0.92
        else: break
    # 397e chromatic black floor: the darkest values lean indigo, never neutral or red-black
    y_=gray(o)[...,None]; w_=np.clip((0.09-y_)/0.09,0,1)**0.7; IND=np.array([16,11,34],np.float32)/255
    o=np.clip(o*(1-w_)+(0.15*o+0.85*IND)*w_ ,0,1)   # r3: stronger, so red-black darks (S05 door) also land on indigo
    # 404/420 highlight spike: the brightest real sources (lamp glass, bulbs, snow glints) reach 0.93-1.0 in their top 2-3 %
    y_=gray(o); q95,q98=np.percentile(y_,95),np.percentile(y_,98)
    if q98<0.95 and q98>q95+1e-3:
        t=np.clip((y_-q95)/(q98-q95),0,1); t=t*t*(3-2*t); gain=min(3.0 if b=='lit' else 1.8,0.975/max(q98,1e-3))   # r6: aim 0.975 so the knee lands ~0.955
        o=np.clip(o*(1+(gain-1)*t)[...,None],0,1)
        mxc=o.max(-1,keepdims=True); o=o+(mxc-o)*(0.7*t*t)[...,None]   # r6: hot cores burn toward white (clipped warm glass reads as a spike, not orange)
        if os.environ.get("SKDBG"): print("hl",shot,round(float(q95),3),round(float(q98),3),round(float(gain),3),round(float(np.percentile(gray(o),98)),3),file=sys.stderr)
    # row 23: soft knee so no channel clips (B or R > 250 share <= 8 %), and bright saturated reds capped at S 0.86
    kn=0.90; o=np.where(o>kn, kn+0.075*np.tanh((o-kn)/0.075), o)
    mx=o.max(-1,keepdims=True); mn=o.min(-1,keepdims=True); sat=(mx-mn)/np.maximum(mx,1e-4)
    hd=np.degrees(np.arctan2(np.sqrt(3)*(o[...,1]-o[...,2]),2*o[...,0]-o[...,1]-o[...,2]))%360
    rm=(((hd<20)|(hd>340))[...,None])&(mx>0.50)&(sat>0.82)
    o=np.where(rm, mx-(mx-o)*(0.82/np.maximum(sat,1e-4)), o)
    for _ in range(6):   # p2 >= 0.06 in day/lit beats (r8: loop, the S14 window patch widened the range)
        if b in ('day','lit','sea') and float(np.percentile(gray(o),2))<0.075: o=0.014+o*(1-0.014)
        else: break
    o=skinprot(o,shot,f)   # r6: 355/369 skin protection + 397b speaking-face lift
    o=deliver(o)   # matching Rick's delivery sharpness (shared step, Stockholm/coordinator Nov 30): one unsharp mask after grade, before captions
    im=Image.fromarray((o*255+0.5).astype(np.uint8)).convert('RGBA'); capinfo=None
    if caption:
        cur=[c for c in CAPS if c[0]<=f<c[2]] or [min(CAPS,key=lambda c:abs(c[0]-f))]
        txt=cur[0][1]; BASE=G['BASE']; CAPH=G['CAP']
        lay,wd=cap_layer(txt)
        bbox=lay.getbbox(); plate=o[max(0,bbox[1]):bbox[3],max(0,bbox[0]):bbox[2]]; bgL=float(gray(plate).mean())
        scrim=0.0
        if bgL>=0.48: scrim=0.30   # 434: 25-35 % scrim when the plate is bright (our stroke is 5.25 px at 1080)
        if scrim:
            sc_=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(sc_); pad=int(24*K)
            d.rounded_rectangle([bbox[0]-pad,bbox[1]-pad//2,bbox[2]+pad,bbox[3]+pad//2],radius=int(40*K),fill=(0,0,0,int(255*scrim)))
            im.alpha_composite(sc_.filter(ImageFilter.GaussianBlur(10*K)))
        im.alpha_composite(lay)
        # WCAG at 360 px: white text vs plate behind it after scrim
        t=np.asarray(im.convert('RGB').resize((360,640),Image.LANCZOS),np.float32)/255; y0,y1=int(bbox[1]*640/H),int(bbox[3]*640/H)
        band=t[y0:y1+1, int(bbox[0]*360/W):int(bbox[2]*360/W)+1]; L_=lambda c:(np.where(c<=0.03928,c/12.92,((c+0.055)/1.055)**2.4)@np.array([0.2126,0.7152,0.0722]))
        lum=L_(band.reshape(-1,3)); hi=np.percentile(lum,97); lo=np.percentile(lum,30); capinfo=dict(box=[round(bbox[0]/W,3),round(bbox[1]/H,3),round(bbox[2]/W,3),round(bbox[3]/H,3)],text=txt,plate_luma=round(bgL,3),scrim=scrim,wcag360=round(float((hi+0.05)/(lo+0.05)),2))
    out=np.asarray(im.convert('RGB'),np.float32)/255
    return out,best,capinfo,o
def measure(o,shot):
    Y=gray(o); b=BEAT[shot]; m={}
    m['beat']=b; m['luma_mean']=round(float(Y.mean()),3); m['p2']=round(float(np.percentile(Y,2)),3); m['p98']=round(float(np.percentile(Y,98)),3)
    dk=o[Y<=np.percentile(Y,0.5)]; c=dk.mean(0); m['black_floor_rgb']=[int(v*255) for v in c]; m['black_floor_chroma']=round(float(c.max()-c.min()),3); m['black_floor_hue']=round(hue(c),0)
    m['sat_mean']=round(float(hsv_s(o).mean()),3)
    m['vratio']=round(float(vratio(o)),3); m['vclass']=VCLASS[b]
    g=(cv2.resize(o,(1080,1920),interpolation=cv2.INTER_AREA)@np.array([0.299,0.587,0.114],np.float32))*255
    m['lap1080']=round(lap(g),1)
    g120=cv2.resize(g,(120,213),interpolation=cv2.INTER_AREA); m['lap120_ratio']=round(lap(g120)/max(lap(g),1e-3),2)
    for k in ('protan','deutan','tritan'): m[k+'_pct']=round(cvd(o,k),2)
    top=o[:int(0.06*o.shape[0])].reshape(-1,3).mean(0); hz=o[int(0.30*o.shape[0]):int(0.36*o.shape[0])].reshape(-1,3).mean(0)
    m['sky_top_hz_hue']=[round(hue(top)),round(hue(hz))]; m['sky_luma_step']=round(float(abs(gray(top[None,None])[0,0]-gray(hz[None,None])[0,0])),3)
    flat=Y[int(0.85*Y.shape[0]):, :]; m['noise_sigma']=round(float((flat-cv2.GaussianBlur(flat,(0,0),3)).std()),4)
    q=(o*255); m['B250_pct']=round(float((q[...,2]>250).mean()*100),2); m['R250_pct']=round(float((q[...,0]>250).mean()*100),2)
    m['vig_k']=G.get('VKUSED')
    m['swatches']=[([int(v*255) for v in c_],n) for c_,n in swatches(o)]
    return m
if __name__=='__main__':
    ind,outd=ARGV[1],ARGV[2]; os.makedirs(outd,exist_ok=True); R={}
    for p in sorted(glob.glob(ind+'/st_*.png')):
        _,shot,f=os.path.basename(p)[:-4].split('_'); f=int(f)
        img,best,cap,nocap=grade(p,shot,f)
        Image.fromarray((img*255+0.5).astype(np.uint8)).save(f'{outd}/g_{shot}_{f:04d}.png')
        m=measure(nocap,shot); m['caption']=cap; m['grade']=dict(gamma=round(float(best[1][2]),2),satk=round(float(best[1][3]),2)); R[f'{shot}_{f}']=m; print(shot,f,json.dumps(m),flush=True)
    json.dump(R,open(outd+'/measure.json','w'),indent=1); json.dump(PARAMS,open(outd+'/params.json','w'))
