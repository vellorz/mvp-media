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
    if key in PREF: k=PREF[key]['k']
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
        t=np.clip((y_-q95)/(q98-q95),0,1); t=t*t*(3-2*t); gain=min(2.2 if b=='lit' else 1.6,0.945/max(q98,1e-3))
        o=np.clip(o*(1+(gain-1)*t)[...,None],0,1)
    # row 23: soft knee so no channel clips (B or R > 250 share <= 8 %), and bright saturated reds capped at S 0.86
    kn=0.90; o=np.where(o>kn, kn+0.075*np.tanh((o-kn)/0.075), o)
    mx=o.max(-1,keepdims=True); mn=o.min(-1,keepdims=True); sat=(mx-mn)/np.maximum(mx,1e-4)
    hd=np.degrees(np.arctan2(np.sqrt(3)*(o[...,1]-o[...,2]),2*o[...,0]-o[...,1]-o[...,2]))%360
    rm=(((hd<20)|(hd>340))[...,None])&(mx>0.50)&(sat>0.82)
    o=np.where(rm, mx-(mx-o)*(0.82/np.maximum(sat,1e-4)), o)
    if b in ('day','lit','sea') and float(np.percentile(gray(o),2))<0.065: o=0.014+o*(1-0.014)   # p2 >= 0.06 in day/lit beats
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
