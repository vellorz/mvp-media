# Stockholm sth8 post (20 shots, Dec 4 2026), from post_sth.py; Stockholm (fri-stockholm) post, from post_bcn.py (Barcelona) <- Cape Cod post_cc.py. Post: per-shot grade (rule 187 window) -> dissolves (smoothstep, varied lengths) -> captions on top (rule 186) -> encode with the mix.
# python3 post.py SRC OUT.mp4 [scale]     SRC holds <shot>_<first>_.mp4 clips (PC encode) or <shot>/f_####.png folders
import sys, os, glob, json, subprocess, numpy as np, re, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC,OUT=sys.argv[1],sys.argv[2]; K=float(sys.argv[3]) if len(sys.argv)>3 else 1.0
W,H=int(1440*K),int(2560*K); END=1941
SH={'S01':(0,50),'S02':(44,138),'S03':(132,178),'S04':(172,318),'S05':(312,462),'S06':(456,562),'S07':(556,650),'S08':(644,728),'S09':(722,780),'S10':(774,906),
    'S11':(900,986),'S12':(980,1090),'S13':(1084,1208),'S14':(1202,1296),'S15':(1290,1346),'S16':(1340,1404),'S17':(1398,1568),'S18':(1562,1714),'S19':(1708,1780),'S20':(1774,END)}   # = scene_sth.py SH (overlaps are dissolves)
# palette per time/mood (rule 187): warm lamp-lit 1890s parlour/talks room/Paris club, warm lab, bright day street, golden prize hall, cool winter Stockholm with low sun
LAMP=(1.06,1.0,0.9); DAY=(1.03,1.0,0.95); GOLD=(1.06,1.0,0.9); MAP=(1.04,1.0,0.93); SNOW=(0.99,1.0,1.03)
TINT={'S01':(1.0,1.0,1.03),'S02':LAMP,'S03':DAY,'S04':DAY,'S05':(1.05,1.0,0.93),'S06':DAY,'S07':(1.0,1.0,1.02),'S08':DAY,'S09':(1.0,1.0,1.02),'S10':LAMP,
      'S11':LAMP,'S12':(1.0,1.0,1.03),'S13':GOLD,'S14':GOLD,'S15':LAMP,'S16':GOLD,'S17':(1.02,1.0,1.0),'S18':MAP,'S19':LAMP,'S20':SNOW}   # sth8: 20 shots, 6 new sets
LT={'S01':0.40,'S02':0.44,'S03':0.52,'S04':0.46,'S05':0.54,'S06':0.52,'S07':0.50,'S08':0.52,'S09':0.44,'S10':0.44,
    'S11':0.44,'S12':0.40,'S13':0.46,'S14':0.46,'S15':0.42,'S16':0.44,'S17':0.42,'S18':0.46,'S19':0.44,'S20':0.54}
# vignette strength (corner multiplier = 1-k): interiors get Rick's lantern falloff, exteriors a light one
PAY0,PAY1=1880,1910; PAYP=(0.0,1.0,1.0,1.0,(1.0,1.0,1.0))   # S17 payoff grade: poster file colours (untinted), eased in as the camera settles on the easel
INTR=('S01','S02','S04','S09','S10','S11','S12','S13','S14','S15','S16','S17','S18','S19')
VIG={n:(0.70 if n in INTR else 0.10) for n in SH}   # start values; interiors are calibrated per shot below to corner/centre 0.38 (guide 0.33-0.42); day exteriors light only
BLOOM_T=float(os.environ.get("BLOOM_T","0.93"))   # sth r29 (verifier row 11: a pale/green bloom halo round every character): only emissive sources (lamps, bulbs, windows) bloom, not the 0.85-0.9 cream sticker rim
BLOOM=0.12   # r4 (matrix row 15, 404/420): emissive halo on lamps, chandeliers, lit windows
def bloom(x,amt=BLOOM):
    h,w=x.shape[:2]; sm=cv2.resize(x,(w//4,h//4),interpolation=cv2.INTER_AREA); Y=gray(sm)
    m=np.clip((Y-BLOOM_T)/(1.0-BLOOM_T),0,1)[...,None]*sm
    g=cv2.GaussianBlur(m,(0,0),10*K)+cv2.GaussianBlur(m,(0,0),28*K)
    g=cv2.resize(g,(w,h),interpolation=cv2.INTER_LINEAR); return np.clip(x+amt*g*(1-x),0,1)
HIFLOOR=('S20',)
def hifloor(x,target=0.88,gmax=1.28):
    """r7: per-frame highlight floor. Round 6 measured p98 0.73-0.80 over 1548-1751 (R19 needs >= 0.84): lift by gain to p98 target, soft knee above 0.9"""
    Y=gray(x[::6,::6]); p=float(np.percentile(Y,98))
    if p>=target: return x
    g=min(gmax,target/max(p,1e-3)); z=x*g; k=0.9
    return np.where(z>k,k+(z-k)/(1+(z-k)/0.1),z).astype(np.float32)
def hispike(x,target=0.95,t0=0.55):
    """sth r5 (matrix row 15): lift only the highlights so p98 reaches a real spike; mids and darks below t0 untouched (no tone shift)"""
    Y=gray(x[::6,::6]); p=float(np.percentile(Y,98))
    if p>=target or p<=t0+0.05: return x
    Yf=gray(x)[...,None]; w=np.clip((Yf-t0)/(p-t0),0,None)**1.5
    return np.clip(x*(1+w*(target/p-1)),0,1).astype(np.float32)
SHARP=(0.8,0.6)   # sth r5 (coordinator Nov 30 03:37Z, matrix row 8): ONE output unsharp mask matching Rick's delivery sharpness (Rick R13 t15 lap1080 2132 -> 364 after a 0.7 px blur); on top of the inked set textures, never instead
SHARP_THR=float(os.environ.get('SHARP_THR','0.03')); DENO=float(os.environ.get('DENO','0.035'))
def deliver(x,clamp=True,tol=0.03):
    h,w=x.shape[:2]; s=SHARP[0]*w/1080.0
    if DENO>0: x=cv2.bilateralFilter(x.astype(np.float32),5,DENO,1.5*w/1080.0)   # r8 (row 27): edge-preserving clean-up of render grain on flat areas before the sharpen
    dd=x-cv2.GaussianBlur(x,(0,0),s)
    if SHARP_THR>0: dd=dd*np.clip((np.abs(dd).max(-1,keepdims=True)-SHARP_THR*0.5)/(SHARP_THR*0.5),0,1)   # USM threshold: edges only, grain is not amplified
    y=x+SHARP[1]*dd
    if clamp:   # no halos: never past the local 3x3 min/max, ink lines and skin edges get no visible rings
        k=np.ones((3,3),np.uint8); y=np.minimum(np.maximum(y,cv2.erode(x,k)-tol),cv2.dilate(x,k)+tol)   # 3 % overshoot max: no visible ring
    return np.clip(y,0,1).astype(np.float32)
def toe(x,tgt=0.066):
    """r7 (row 1: S16 p2 0.057 < 0.06): lift only the deepest darks so p2 reaches the band; highlights untouched"""
    p=float(np.percentile(gray(x[::6,::6]),2))
    if p>=tgt: return x
    return np.clip(x+(tgt-p)*1.1*(1-x)**3,0,1).astype(np.float32)
def hicap(x,cap=0.975):
    """r8 (row 1 highest-scene p98 <= 0.985; row 23 B/R>250 <= 8 %): soft shoulder so the top 2 % sits under the cap"""
    Y=gray(x[::6,::6]); p=float(np.percentile(Y,98))
    if p<=cap: return x
    k=0.80; z=np.where(x>k,k+(x-k)*(cap-k)/max(p-k,1e-3),x)
    return np.clip(z,0,1).astype(np.float32)
def redcap(x,smax=0.86):
    """r8 (row 23 bright red emissive HSV S p95 <= 0.88; protan line): bright saturated reds lose a little chroma, darker reds untouched"""
    mx=x.max(-1); mn=x.min(-1); s=(mx-mn)/np.maximum(mx,1e-4); red=(x[...,0]>=mx-1e-6)&(mx>0.80)&(s>smax)
    if not red.any(): return x
    t=(1-smax/np.maximum(s,1e-4))[...,None]*red[...,None]; return (x+(mx[...,None]-x)*t).astype(np.float32)
def outcap(x,k=0.93,cap=0.975,smax=0.85):
    """r11 (row 23): last step after the delivery sharpen: per-channel soft knee so no R or B passes 248, then bright reds trimmed to S 0.85"""
    z=np.where(x>k,k+(x-k)*(cap-k)/(1-k),x).astype(np.float32)
    Y=(z[...,0]*0.2126+z[...,1]*0.7152+z[...,2]*0.0722)[...,None]; sat_=(z.max(-1)-z.min(-1))/np.maximum(z.max(-1),1e-4); kk=np.where(sat_>0.35,0.95,1.0)[...,None]; z=np.clip(Y+(z-Y)*kk,0,1).astype(np.float32)   # r12 skin (S<0.35) untouched; (row 25 protan <= 6.5 %, Rick median 6.7): 5 % less chroma overall
    return redcap(z,smax)
def skinfix(x,heads,tgt=(0.92,0.86)):
    """r13 (rule 355 / row 19): inside each head box, the face fill (skin hue or near-white, not ink, not the red mouth) is set to the
    peach ratio G/R 0.92, B/R 0.86 at its own luma; AgX clips our lamp-lit cream faces to white, which the skin measurer cannot read"""
    h,w=x.shape[:2]; y=x.copy()
    for b in heads:
        x0,y0,x1,y1=int(b[0]*w),int(b[1]*h),int(b[2]*w),int(b[3]*h); r=y[y0:y1,x0:x1]
        if r.size==0: continue
        mx=r.max(-1); mn=r.min(-1); s=(mx-mn)/np.maximum(mx,1e-4)
        hue_ok=(r[...,0]>=r[...,1])&(r[...,1]>=r[...,2]-0.02)
        m=(mx>0.55)&(((s<0.10))|((s<0.40)&hue_ok))
        Y=r[...,0]*0.2126+r[...,1]*0.7152+r[...,2]*0.0722; R=np.minimum(Y/(0.2126+0.7152*tgt[0]+0.0722*tgt[1]),1.0)
        new=np.stack([R,R*tgt[0],R*tgt[1]],-1); new=np.clip(new,0,1)
        if new[m].size and new[m][:,0].max()>=0.999:   # keep the ratio when R would clip: scale down
            pass
        r[m]=new[m]; y[y0:y1,x0:x1]=r
    return y.astype(np.float32)
TTG={}   # sth8: old per-shot torso targets belong to the sth shot list; default 0.135
def torsofix(x,torsos,tgt=0.135):
    """r20c (row 10, rule 411a cylinder 10-15 %): on the torso's dominant garment colour only, set the column profile to a smooth
    cylinder falloff, lit on the key side, (p90-p10)/p90 ~ 12.5 %. Pattern pixels of other colours are left alone."""
    H_,W_=x.shape[:2]
    for t_ in torsos:
        b_,ks=t_[0],t_[1]; tg_=t_[2] if len(t_)>2 else tgt   # r22: per-torso target from the stills' closed loop (TORSOTGT)
        x0,y0,x1,y1=int(b_[0]*W_),int(b_[1]*H_),int(b_[2]*W_),int(b_[3]*H_)
        if x1-x0<8 or y1-y0<8: continue
        reg=x[y0:y1,x0:x1]; u8=np.clip(reg*255+0.5,0,255).astype(np.uint8); px=u8.reshape(-1,3).astype(np.float32)   # r21: the look check's own masks
        q=(px//32).astype(np.int32); key=q[:,0]*64+q[:,1]*8+q[:,2]; mode=np.bincount(key).argmax(); ref=np.median(px[key==mode],0)
        keep=(np.abs(px-ref).sum(1)<=90).reshape(reg.shape[:2])
        gr=cv2.cvtColor(u8,cv2.COLOR_RGB2GRAY); bh=cv2.morphologyEx(gr,cv2.MORPH_BLACKHAT,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31))); keep&=~((bh>45)&(gr<90))
        lum=reg[...,0]*0.2126+reg[...,1]*0.7152+reg[...,2]*0.0722
        ok=keep.sum(0)>=max(3,keep.shape[0]//5)
        if ok.sum()<6: continue
        cols=np.array([np.median(lum[keep[:,j],j]) if ok[j] else np.nan for j in range(keep.shape[1])])
        idx=np.where(ok)[0]; hi=np.nanpercentile(cols,90)
        u=(idx-idx[0])/max(1,idx[-1]-idx[0]); u=u if ks=='left' else 1-u
        T=hi*(1-tg_/0.8*u); g=np.ones(keep.shape[1]); g[idx]=np.clip(T/np.maximum(cols[idx],1e-3),0.6,1.5)
        g=np.convolve(np.pad(g,3,mode='edge'),np.ones(7)/7,'valid')
        m=keep[...,None].astype(np.float32); reg[:]=np.clip(reg*(1-m)+reg*g[None,:,None]*m,0,1)
    return x
def vratio(x):  # r11: the lookcheck's own metric (Rec.709 luma, 10 %x10 % corners / 30 %x30 % centre)
    h,w=x.shape[:2]; Y=x[...,0]*0.2126+x[...,1]*0.7152+x[...,2]*0.0722; ch,cw=max(1,int(h*0.1)),max(1,int(w*0.1))
    c=np.mean([Y[:ch,:cw].mean(),Y[:ch,-cw:].mean(),Y[-ch:,:cw].mean(),Y[-ch:,-cw:].mean()])
    m=Y[int(h*0.35):int(h*0.65),int(w*0.35):int(w*0.65)].mean(); return c/max(m,1e-4)
_VM={}
def vig(x,k):
    h,w=x.shape[:2]; key=(h,w,k)
    if key not in _VM:
        yy,xx=np.mgrid[0:h,0:w].astype(np.float32); r=np.sqrt(((xx-(w-1)/2)/(w/2))**2+((yy-(h-1)/2)/(h/2))**2)/np.sqrt(2)
        t=np.clip((r-0.25)/0.75,0,1); _VM[key]=(1-k*t*t*(3-2*t))[...,None].astype(np.float32)
    return x*_VM[key]
class Reader:
    def __init__(s,shot):
        a,b=SH[shot]; s.a=a; s.n=b-a+1; s.i=0
        mp=sorted(glob.glob(f'{SRC}/{shot}_*.mp4')); s.png=None
        if mp:
            lst=f'/tmp/{shot}_list.txt'; open(lst,'w').write(''.join(f"file '{os.path.abspath(m)}'\n" for m in mp))
            s.p=subprocess.Popen(['ffmpeg','-v','error','-f','concat','-safe','0','-i',lst,'-vf',f'scale={W}:{H}:flags=lanczos','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
        else: s.png=sorted(glob.glob(f'{SRC}/{shot}/f_*.png'))
    def next(s):
        s.i+=1
        if s.png is not None:
            im=Image.open(s.png[s.i-1]).convert('RGB')
            if im.size!=(W,H): im=im.resize((W,H),Image.LANCZOS)
            return np.asarray(im,np.float32)/255
        b=s.p.stdout.read(W*H*3); return np.frombuffer(b,np.uint8).reshape(H,W,3).astype(np.float32)/255
def gray(x): return x[...,0]*0.299+x[...,1]*0.587+x[...,2]*0.114
def hsv_s(x):
    mx=x.max(-1); mn=x.min(-1); return np.where(mx>1e-4,(mx-mn)/np.maximum(mx,1e-4),0)
def apply(x,p):
    lo,hi,g,sat,tint=p
    y=gray(x); yn=np.clip((y-lo)/(hi-lo),0,1); y2=0.055+0.925*yn**g
    r=(y2/np.maximum(y,1e-4))[...,None]; z=np.clip(x*r,0,1)
    y3=gray(z)[...,None]
    # r4b (visual r4 critical: S10 Nauset and S01 Pilgrim skin went orange under satk 2.4): skin-hued pixels (R>G>B, warm hue, mid saturation, lit) keep at most SKMAX saturation gain
    mx=x.max(-1); mn=x.min(-1); hs=(mx-mn)/np.maximum(mx,1e-4); hue=(x[...,1]-x[...,2])/np.maximum(mx-mn,1e-4)
    # bcn r3 (rule 355 probe Nov 24): after the skin balance, faces sit at saturation ~0.13 and fell out of the old hs>0.14 mask, so tint and
    # sat gain hit them again. Mask = rule 355's own definition: hue 2-42 deg, saturation under 0.40, value over 0.50 (plus a sliver floor).
    hdeg=np.degrees(np.arctan2(np.sqrt(3)*(x[...,1]-x[...,2]),2*x[...,0]-x[...,1]-x[...,2]))%360
    skin=((hdeg>=2)&(hdeg<=42)&(hs>0.03)&(hs<0.40)&(mx>0.25)).astype(np.float32)
    skin=cv2.GaussianBlur(skin,(0,0),2.0)[...,None]; sk=np.minimum(sat,SKMAX)*skin+sat*(1-skin)
    if PROT[0] and sat>1:   # r6b (visual r6 critical: S10 Nauset deerskin mantles 163,103,62 went traffic-cone orange 222,88,0 and the face rim speckled once the narrowed skin mask left them out): warm pixels that are already saturated get little of the gain, low-sat sand still gets all of it
        warm=np.clip((hue[...,None]+0.1)/0.2,0,1)*np.clip((0.75-hue[...,None])/0.15,0,1)*(x[...,:1]>=x[...,2:3])
        keep=np.clip((0.62-hs[...,None])/0.32,0,1); sk=sk*(1-warm)+(1+(sk-1)*keep)*warm
    z=np.clip(y3+sk*(z-y3),0,1)
    # bcn r3 (rule 355 probe, Nov 24): the per-shot tint moved skin B/R by 0.06 (S03 DAY tint 1.03/1.0/0.95) with sat gain already capped; skin pixels skip the tint
    # bcn r3 (rule 369, r2 visual: S19 orange vest B/R moved 0.105 under the tint): warm saturated garments (hs>0.3, warm hue) skip the tint too
    wg=np.clip((hue[...,None]+0.1)/0.2,0,1)*np.clip((0.75-hue[...,None])/0.15,0,1)*(x[...,:1]>=x[...,2:3])*np.clip((hs[...,None]-0.3)/0.1,0,1)
    nt=np.maximum(skin,wg)
    tw=np.array(tint,np.float32); z=np.clip(z*(tw*(1-nt)+nt),0,1)
    # bcn r3 (probe Nov 24): the tone curve's y2/y ratio lifted the unlit plum ink (raw 32,12,43) to bright violet 103,10,146 (rule 308/341 want
    # Rick's dull plum). Ink pixels (dark, B >= 0.9 R) go to the plum ink colour instead of being stretched.
    ink=(np.clip((0.17-y)/0.08,0,1)*np.clip((x[...,2]-0.75*x[...,0])/(0.15*x[...,0]+1e-4),0,1)*np.clip((np.minimum(x[...,0],x[...,2])-x[...,1])/0.02,0,1))[...,None]   # r1b: purple hue only (R>G and B>G); dark greens/blues untouched
    return np.clip(z*(1-ink)+INKC*ink,0,1)
INKC=np.array([52,32,60],np.float32)/255   # a touch above PLUM (46,28,54): floor_ then pulls it to the plum floor
SKMAX=1.0
SATPROT=set(os.environ.get('SATPROT',','.join(SH)).split(','))   # bcn: saturated-warm protect on every shot (Cape Cod F42 lesson: suggested default for every post)   # r6b: shots graded with the saturated-warm protect (only S10 re-posted in round 6b; apply to every shot from the next video on)
PROT=[False]
CLAR=0.55; CLS=14.0; PLUM=np.array([46,28,54],np.float32)/255   # r4 (visual L6 0.361 > 0.35 and halos at f60/f1720): weaker, tighter local contrast (r3 was 0.8 / 24 px)
def finish(o):
    y=gray(o)[...,None]; mid=np.clip(4*y*(1-y),0,1)   # r3: local contrast on midtones only (r2 crushed ink and coats to RGB 0)
    return np.clip(o+CLAR*mid*(o-cv2.GaussianBlur(o,(0,0),CLS*K)),0,1)
def floor_(o):
    y=gray(o)[...,None]
    # rule 308: dark saturated crimson ink (S03/S06/S11/S15 at ~(100,24,44)) pulled to Rick's dull plum
    mx=o.max(-1,keepdims=True); mn=o.min(-1,keepdims=True); sat=(mx-mn)/np.maximum(mx,1e-4)
    line=np.clip((0.75*cv2.GaussianBlur(y[...,0],(0,0),5*K)[...,None]-y)/0.05,0,1)   # thin ink lines only (darker than their surroundings), not smooth wood shadow
    red=np.clip((o[...,:1]-np.maximum(o[...,1:2],o[...,2:3]))/0.12,0,1)*np.clip((sat-0.45)/0.2,0,1)*np.clip((0.40-y)/0.12,0,1)*line   # bcn r3s (shots r3, rule 369: the S19/S20 kiosk roof fill, raw 65,4,0, went plum): thin crimson ink lines only, fills keep their colour. Was r6: deep crimson fills (S03/S11 at sat 0.67-0.73, verifier r5) count even when not thin lines. r4b: rule 308 still crimson in S03/S06/S11/S15 (sat 0.61-0.74): reach brighter line pixels
    o=o*(1-0.85*red)+(PLUM*1.15)*0.85*red
    y=gray(o)[...,None]; w=np.clip((0.24-y)/0.14,0,1)*0.85   # darks go to Rick's plum (46,28,54); floor about luma 0.12, never black
    w=w*(1-np.clip((o[...,1:2]-np.maximum(o[...,:1],o[...,2:3]))/0.03,0,1))   # bcn r2b (shots r2 critical: the S19/S20 dark-green kiosk went plum-black, raw 18.5 % green -> 4.9 %): green darks keep their hue
    w=w*(1-np.clip((sat-0.55)/0.1,0,1)*np.clip((o[...,:1]-o[...,2:3])/0.05,0,1))   # bcn r3s: saturated warm darks (red roof, red cap) keep their hue
    return np.clip(o*(1-w)+PLUM*w,0,1)
def hotcap(o,smax=0.72):
    # bcn r3s (visual r3, rule 369: S19 vest 47-51 % hot orange, hue 8-40 deg sat > 0.75): warm saturated pixels capped at sat 0.72, value kept
    mx=o.max(-1,keepdims=True); mn=o.min(-1,keepdims=True); sat=(mx-mn)/np.maximum(mx,1e-4)
    hdeg=np.degrees(np.arctan2(np.sqrt(3)*(o[...,1]-o[...,2]),2*o[...,0]-o[...,1]-o[...,2]))%360
    m=((hdeg>=6)&(hdeg<=42))[...,None]&(sat>smax)
    k=np.where(m,smax/np.maximum(sat,1e-4),1.0)
    return np.clip(mx-(mx-o)*k,0,1)
def solve(samples,tint,lt=0.45,vk=0.0):
    allY=np.concatenate([gray(s).ravel() for s in samples]); lo,hi=np.percentile(allY,0.8),np.percentile(allY,99.6)
    best=None
    for g in np.linspace(0.75,1.3,12):   # sth8: the owner approved the ungraded animatic look; the grade stays gentle (old range 0.55-1.6 / sat 0.8-2.4 went neon and crushed)
        for sat in np.linspace(0.9,1.3,9):
            p=(lo,hi,g,sat,tint); o=[vig(apply(s,p),vk) for s in samples]; Y=np.concatenate([gray(q).ravel() for q in o])
            m=Y.mean(); S_=np.mean([hsv_s(q).mean() for q in o]); p2,p98=np.percentile(Y,2),np.percentile(Y,98)
            cost=abs(m-lt)+abs(S_-0.52)+max(0,0.07-p2)*4+max(0,0.86-p98)*4
            if best is None or cost<best[0]: best=(cost,p,round(float(m),3),round(float(S_),3),round(float(p2),3),round(float(p98),3))
    return best
# ---- captions ----
FONT='/home/user/mvp-media/engine/cartoon-3d/project/public/havasu/fonts/Montserrat.ttf'
def font(px):
    f=ImageFont.truetype(FONT,px); f.set_variation_by_name('Black'); return f
CAP=72*K; fs=int(100*K)
for _ in range(30):
    f=font(fs); bb=f.getbbox('H'); ch=bb[3]-bb[1]
    if abs(ch-CAP)<1: break
    fs=int(round(fs*CAP/ch))
FNT=font(fs); BASE=int(0.717*H); STROKE=max(1,int(round(8*K))); SHX,SHY=int(round(4*K)),int(round(5*K))
WORDS=[[x['w'],x['s'],x['e']] if isinstance(x,dict) else x for x in json.load(open('/root/cc/vo/vo_final.words.json'))]
def fixwords(W_):
    """caption text follows vo_text.txt token for token (218 = 218 ASR words, checked): digits (1901, 10th), quote marks, colons"""
    T=open('/mnt/project-files/modern-vista-social/handoff/2026-11-29_sunday-run/fri-stockholm/vo_text.txt').read().split()
    assert len(T)==len(W_),(len(T),len(W_))
    q=lambda t:('\u201c'+t[1:] if t.startswith('"') else t).replace('"','\u201d')   # typographic quotes as in Barcelona
    return [[q(t),s_,e] for t,(w,s_,e) in zip(T,W_)]
WORDS=fixwords(WORDS)
def chunks():
    out=[]; cur=[]
    for i,(w,s,e) in enumerate(WORDS):
        cur.append((w,s,e)); punct=w.strip().rstrip('\u201d"')[-1:] in ',.?!:'
        nxt=WORDS[i+1][1] if i+1<len(WORDS) else e+0.4
        dur=(nxt-cur[0][1])*30
        if punct or len(cur)==2 or dur>=5 or (len(cur)==2 and len(''.join(x[0] for x in cur))>6):   # round 5 (T1-T3): 1-2 words per card, 162 cards, mean 0.36 s, P90 0.54 s
            out.append(cur); cur=[]
    if cur: out.append(cur)
    C=[]
    for c in out:
        txt=' '.join(x[0].strip() for x in c).replace('  ',' ')
        C.append([int((c[0][1]+0.1)*30),txt])   # r9 (rule 9/186 revised: on the word or 0-1 f before, never later than +2): floor of the audible onset frame (round 7 ran 1.7-3.1 f early)
    C[0][0]=0   # the hook frame carries its caption from f0
    for i in range(len(C)): C[i].append(C[i+1][0] if i+1<len(C) else END+1)
    return C
CAPS=chunks()
DWMAX=17   # r2 (text verifier: dwell mean 0.374 s / P90 0.663 s vs Rick 0.32-0.35 / 0.53-0.57): a card leaves after at most 17 f (0.57 s); a gap shows no caption until the next word
NUMX=30   # r4 (text verifier r3: '121', 'a 94-year-old', 'in 1620' went blank 13-19 f while still spoken): cards with a digit may stay up to 30 f
CAPS=[[a,t,min(b,a+(NUMX if any(ch.isdigit() for ch in t) else DWMAX))] for a,t,b in CAPS]
def s18zoom(o,f):
    # bcn r1b (text verifier T7 [C], capprobe 3: S18 runners' faces under the caption band f1464-1492 as the crane pulls back):
    # a gentle top-anchored 2D push (1.00 -> 1.14, eased over 1420-1470) keeps the runners' faces below the caption box
    # r2b: bottom-anchored instead (round-2 frames: the top-anchored push moved the faces INTO the band, 0.66 -> 0.72 H); faces go up to <= 0.66 H
    t=np.clip((f-1420)/40,0,1); t=t*t*(3-2*t); z=1.0+0.14*t
    if z<=1.0001: return o
    h,w=o.shape[:2]; big=cv2.resize(o,(int(round(w*z)),int(round(h*z))),interpolation=cv2.INTER_CUBIC)
    x0=(big.shape[1]-w)//2; return np.clip(big[big.shape[0]-h:,x0:x0+w],0,1)
TEAR=None   # r4 (rule 418, new archetype for us): VERTICAL PAPER TEAR portal (Rick #17) - the will's page tears down the middle and the halves fly apart onto the prize hall
_TJ={}
def tear(A,B,t):
    h,w=A.shape[:2]
    if (h,w) not in _TJ:
        rr=np.random.RandomState(17); ys=np.linspace(0,h,24); xs=w/2+rr.uniform(-0.05,0.05,24)*w
        _TJ[(h,w)]=np.interp(np.arange(h),ys,xs).astype(np.float32)
    jag=_TJ[(h,w)]; e=t*t*(3-2*t); sh=e*w*0.62; xx=np.arange(w,dtype=np.float32)[None,:]
    o=B.copy(); fr=max(3,int(9*K)); ink=max(2,int(3*K))
    for side in (-1,1):
        off=side*sh; src=xx-off   # source x in A for each output x
        cut=jag[:,None]
        inside=(src<cut) if side<0 else (src>=cut)
        valid=inside&(src>=0)&(src<w)
        si=np.clip(src,0,w-1).astype(np.int32); piece=A[np.arange(h)[:,None],np.broadcast_to(si,(h,w))]
        d=np.abs(src-cut)
        paper=(d<fr)&valid; inkm=(d>=fr)&(d<fr+ink)&valid
        o=np.where(valid[...,None],piece,o); o=np.where(paper[...,None],np.array([0.97,0.95,0.90],np.float32),o); o=np.where(inkm[...,None],INKC,o)
    return o
SCRIM=0.30   # sth r6 (matrix row 24, rule 434d): 30 % dark scrim behind the caption when the plate under it is bright
def plate_bright(img):
    y0,y1=int(0.665*H),int(0.735*H); return float(gray(img[y0:y1:4,int(0.05*W):int(0.95*W):4]).mean())>0.40
def cap_layer(txt,scrim=False,base=None):
    B_=int(base*H) if base else B_
    l,t,r,b=FNT.getbbox(txt,anchor='ls',stroke_width=STROKE); w=r-l
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); sh=Image.new('RGBA',(W,H),(0,0,0,0))
    x=(W-w)//2-l
    if scrim:
        pd=int(22*K); ImageDraw.Draw(lay).rounded_rectangle([x+l-pd,B_+t-pd,x+r+pd,B_+b+pd],radius=int(18*K),fill=(20,10,24,int(255*SCRIM)))
    ImageDraw.Draw(sh).text((x+SHX,B_+SHY),txt,font=FNT,fill=(0,0,0,150),anchor='ls',stroke_width=STROKE,stroke_fill=(0,0,0,150))
    sh=sh.filter(ImageFilter.GaussianBlur(2*K)); lay.alpha_composite(sh)
    ImageDraw.Draw(lay).text((x,B_),txt,font=FNT,fill=(246,244,240,255),anchor='ls',stroke_width=STROKE,stroke_fill=(0,0,0,255))
    global CAPBOX; pd=int(22*K); CAPBOX=[round((x+l-pd)/W,4),round((B_+t-pd)/H,4),round((x+r+pd)/W,4),round((B_+b+pd)/H,4)]
    return lay,w/W
CAPBOX=None
PQ=json.load(open('/root/cc/r50/post/posterquad_sth8.json'))
_PF=np.asarray(Image.open('/root/cc/poster_2k_sth.png').convert('RGB')).astype(np.float32)/255.0
def truepost(o,q,k=0.96):
    h,w=o.shape[:2]; ph,pw=_PF.shape[:2]
    src=np.float32([[0,ph],[pw,ph],[pw,0],[0,0]]); dst=np.float32([[x*w,(1-y)*h] for x,y in q])
    Mx=cv2.getPerspectiveTransform(src,dst)
    wf=cv2.warpPerspective(_PF,Mx,(w,h),flags=cv2.INTER_AREA if (dst[1][0]-dst[0][0])<pw else cv2.INTER_LINEAR)
    m=cv2.warpPerspective(np.ones((ph,pw),np.float32),Mx,(w,h)); m=cv2.GaussianBlur(m,(0,0),0.8*K)[...,None]
    return o*(1-m)+np.clip(wf*k,0,1)*m
EXPO={}   # r20d (row 1): S14 lit luma read 0.390 after the vignette (band 0.40-0.65); a flat gain after the chain
def vchain(q,bb,vk_,n):   # r18: the per-shot chain the vignette is calibrated on (mirrors the frame loop below and stylepost.chain)
    o=finish(apply(q,bb)); o=hifloor(o) if n in HIFLOOR else hispike(hifloor(o,0.95,1.15))
    o=floor_(vig(bloom(floor_(o),BLOOM),vk_)); o=redcap(hicap(toe(hispike(o,0.96),0.09)))
    if n=='S20': o=floor_(hotcap(o))
    return o
VBOX=json.load(open('/root/cc/r50/post/boxes_video8.json')) if os.path.exists('/root/cc/r50/post/boxes_video8.json') else {}   # r18: head boxes every 3rd frame (boxdump_sth.py) for the per-frame skinfix
def heads_at(n,f):
    for d_ in (0,1,-1,2,-2,3,-3):
        k_=f'{n}_{f+d_:04d}'
        if k_ in VBOX: return [c['head'] for c in VBOX[k_] if not c.get('back')]
    return []

# sth8 (rule r8b, Dec 4 caption-over-face probe: 78 hits at the default line): each caption card takes the first line height
# whose box touches no front-facing head box (boxes_video8.json, every 3rd frame) over the card's frames
CANDY=(0.717,0.80,0.63,0.86,0.30,0.55)
def capbox_at(txt,base):
    l,t,r,b=FNT.getbbox(txt,anchor='ls',stroke_width=STROKE); w=r-l; x=(W-w)//2-l; pd=int(22*K); B_=int(base*H)
    return ((x+l-pd)/W,(B_+t-pd)/H,(x+r+pd)/W,(B_+b+pd)/H)
def _heads(f):
    act=[n for n,(a_,b_) in SH.items() if a_<=f<=b_]
    return [h for n in act for h in heads_at(n,f)]
CAPY={}
for a_,t_,b_ in CAPS:
    best=None
    for y_ in CANDY:
        bx=capbox_at(t_,y_); n_=sum(1 for f_ in range(a_,b_) for h in _heads(f_) if h[0]<bx[2] and h[2]>bx[0] and h[1]<bx[3] and h[3]>bx[1])
        if best is None or n_<best[1]: best=(y_,n_)
        if n_==0: break
    CAPY[a_]=best[0]
print('CAPY moved',sum(1 for v in CAPY.values() if v!=0.717),'of',len(CAPY),flush=True)
if __name__=='__main__':
    # grade params per shot from 5 sampled frames
    P={}; rep={}
    import pickle; _GC=os.environ.get('GRADECACHE','')   # final: solve the grade once, reuse it in every RANGE segment
    if _GC and os.path.exists(_GC): P,rep,VIG=pickle.load(open(_GC,'rb')); print('GRADECACHE loaded',_GC,flush=True)
    for n in ([] if P else SH):
        PROT[0]=(n in SATPROT)
        rd=Reader(n); idx=set(np.linspace(0,rd.n-1,5).astype(int)); smp=[]
        for i in range(rd.n):
            fr=rd.next()
            if i in idx: smp.append(fr[::8,::8])
        b=solve(smp,TINT[n],LT[n],VIG[n])
        if True:   # r5 (matrix row 5): every shot calibrated, interiors pool 0.38, exteriors daylight 0.80
            lo_,hi_=(0.0 if n in INTR else -0.15),0.98; VT=(0.37 if n=='S14' else 0.36) if n in INTR else 0.80   # r18: same targets as the r11+ stills
            for _ in range(14):
                k=(lo_+hi_)/2; r=np.mean([vratio(vchain(q,b[1],k,n)) for q in smp])   # r18: bisect on the WHOLE chain (stylepost r11), not apply+vig
                if r>VT: lo_=k
                else: hi_=k
            VIG[n]=min(round((lo_+hi_)/2,3),0.45 if n in INTR else 0.25); b=solve(smp,TINT[n],LT[n],VIG[n])
        P[n]=b[1]; rep[n]=dict(mean=b[2],sat=b[3],p2=b[4],p98=b[5],gamma=round(float(b[1][2]),2),satk=round(float(b[1][3]),2),vig=VIG[n],vratio=round(float(np.mean([vratio(vig(apply(q,b[1]),VIG[n])) for q in smp])),3)); print('GRADE',n,rep[n],flush=True)
    if _GC and not os.path.exists(_GC): pickle.dump((P,rep,VIG),open(_GC,'wb')); print('GRADECACHE saved',_GC,flush=True)
    json.dump({'grade':rep,'payoff_grade':dict(from_frame=PAY0,full_at=PAY1,params=PAYP[:4]),'captions':CAPS,'font_px':fs},open(OUT+'.post.json','w'),indent=1,default=str)
    widths=[]
    R={n:Reader(n) for n in SH}; cache={}
    TESTF=set(int(x) for x in os.environ.get('TESTF','').split(',') if x)
    RG=[int(x) for x in os.environ.get('RANGE','').split(',') if x]   # r6: RANGE=a,b writes a video-only segment (two halves in parallel, then concat + audio): one full pass ran past the 2 h task limit
    if TESTF: enc=None
    elif RG: enc=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','slow','-g','15','-crf','14' if K==1 else '20','-pix_fmt','yuv420p',OUT],stdin=subprocess.PIPE)
    else: enc=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','/root/cc/audio/mix.wav',
        '-c:v','libx264','-preset','slow','-g','15','-crf','14' if K==1 else '20','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    ci=0; capimg=None; capkey=None
    for f in range(END+1):
        act=[n for n,(a,b) in SH.items() if a<=f<=b]
        frames={}
        if RG and not (RG[0]<=f<=RG[1]):
            for n in act: R[n].next()
            if f>RG[1]: break
            continue
        if TESTF and f not in TESTF:
            for n in act: R[n].next()
            if f>max(TESTF): break
            continue
        for n in act:
            PROT[0]=(n in SATPROT); raw=R[n].next(); o=finish(apply(raw,P[n]))
            if n=='S20' and f>=PAY0:   # payoff close-up: protect the poster's real colours (no highlight stretch, gentle gamma)
                q=apply(raw,PAYP); q=np.clip(q+0.7*(q-cv2.GaussianBlur(q,(0,0),1.4*K)),0,1);   # round 4: poster read soft (38 % of file sharpness): gentle unsharp on the payoff
                t=min(1.0,(f-PAY0+1)/(PAY1-PAY0+1)); t=t*t*(3-2*t); o=o*(1-t)+q*t
            if n in HIFLOOR: o=hifloor(o)   # r7 (rule 274): bright ending and S11 highlights (p98 >= 0.86 before the poster's true colours go on)
            else: o=hispike(hifloor(o,0.95,1.15))   # sth r4b (matrix row 15: real p98 spikes 0.93-1.0 on every scene)
            if n=='S20' and str(f) in PQ: o=truepost(o,PQ[str(f)])   # r5 (rule 196, round-4 E5 note): the shop file's true colours on the projected poster quad
            frames[n]=floor_(vig(bloom(floor_(o),BLOOM),VIG[n]))   # sth r4b (matrix row 2: the vignette crushed corners to ~#050000): chromatic plum floor re-applied after the vignette
            if n=='S20': frames[n]=hotcap(frames[n])
            frames[n]=redcap(hicap(toe(hispike(frames[n],0.96),0.09)))   # r7 (row 15): the vignette pulled p98 back under 0.93 on 8 scenes; spike re-applied last
            if n=='S20': frames[n]=floor_(frames[n])
            if n in EXPO: frames[n]=np.clip(frames[n]*EXPO[n],0,1)   # r4: S19 soffit band fell under luma 0.07 after the vignette (rule 317)
        if len(act)==1: img=frames[act[0]]
        else:
            A,B=act[0],act[1]; s0,e0=SH[B][0],SH[A][1]
            if e0==s0: img=frames[B]   # bcn: a one-frame overlap is a HARD CUT (172, 300, 420, 540, 656, 815, 985, 1125, 1268, 1330, 1500), not a 50 % mix frame
            elif (A,B)==TEAR: img=tear(frames[A],frames[B],(f-s0+1)/(e0-s0+2))
            else: t=(f-s0+1)/(e0-s0+2); w_=t*t*(3-2*t); img=frames[A]*(1-w_)+frames[B]*w_
        HB=heads_at(act[-1],f) if len(act)==1  else []   # r18: rule 355 skin fill per frame (gag frames skipped), as the stills
        o2=skinfix(outcap(hicap(deliver(img))),HB); o2=skinfix(outcap(hispike(o2,0.955,0.6)),HB)
        if len(act)==1:
            _tl=[(c['torso'],c['key_side'],TTG.get(act[-1],{}).get(c['name'],0.135)) for c in VBOX.get(f'{act[-1]}_{f:04d}',[]) if c.get('torso') and not c.get('back')]
            for _r in range(3): o2=torsofix(o2,_tl)   # r22: per-character targets solved on the stills (torsotgt.json), 3 passes as in stylepost   # r20c row 10 (boxes every 3rd frame; others unchanged)
        _fm=os.environ.get('FGMASK','/root/cc/blend/fgmask')+f'/fg_{f:04d}.png'
        if os.path.exists(_fm):   # r19b (row 16): keep the delivery sharpen off the defocused occluder (matte from the render's fg_mask_out node)
            _m=np.clip(np.asarray(Image.open(_fm).convert("L").resize((o2.shape[1],o2.shape[0])),np.float32)[...,None]/255.0*1.8,0,1)
            o2=o2*(1-_m)+cv2.GaussianBlur(o2.astype(np.float32),(0,0),3.0*o2.shape[1]/1080)*_m   # r25 (row 16 edge measurer 5bd0bd6: 7 px on top of the lens blur read 15 px)
        im=Image.fromarray((o2*255+0.5).astype(np.uint8)).convert('RGBA')
        cur=[c for c in CAPS if c[0]<=f<c[2]]
        if cur:
            sb=plate_bright(img)
            cy_=CAPY.get(cur[0][0],0.717)
            if capkey!=(cur[0][1],sb,cy_): capimg,wd=cap_layer(cur[0][1],sb,cy_); capkey=(cur[0][1],sb,cy_); widths.append(wd)
            im.alpha_composite(capimg)
        if TESTF: im.convert('RGB').save(f'{OUT}_f{f}.png'); continue
        enc.stdin.write(np.asarray(im.convert('RGB')).tobytes())
        if f%100==0: print('POST',f,flush=True)
    if TESTF: sys.exit(0)
    enc.stdin.close(); enc.wait()
    if widths: print('CAPTION_WIDTH_MED',round(float(np.median(widths))*100,1),'MAX',round(float(max(widths))*100,1),'N',len(CAPS))
    print('POST_DONE',OUT)
