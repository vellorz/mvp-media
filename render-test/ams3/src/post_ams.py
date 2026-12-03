# Barcelona (sat-barcelona) post, from the Cape Cod post_cc.py. Post: per-shot grade (rule 187 window) -> dissolves (smoothstep, varied lengths) -> captions on top (rule 186) -> encode with the mix.
# python3 post.py SRC OUT.mp4 [scale]     SRC holds <shot>_<first>_.mp4 clips (PC encode) or <shot>/f_####.png folders
import sys, os, glob, json, subprocess, numpy as np, re, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC,OUT=sys.argv[1],sys.argv[2]; K=float(sys.argv[3]) if len(sys.argv)>3 else 1.0
W,H=int(1440*K),int(2560*K); END=1940
_E={'S01':(0,66),'S02':(66,118),'S03':(118,158),'S04':(158,320),'S05':(320,426),'S06':(426,500),'S07':(500,598),'S08':(598,728),
    'S09':(728,815),'S10':(815,961),'S11':(961,1045),'S12':(1045,1120),'S13':(1120,1237),'S14':(1237,1365),'S15':(1365,1490),'S16':(1490,1648),'S17':(1648,1801),'S18':(1801,END+1)}
SH={n:(a,b-1) for n,(a,b) in _E.items()}; SH['S18']=(1801,END)   # ams: all hard cuts (shot list); dissolves only where a one-frame overlap exists (none)
# palette per time/mood (rule 187): warm 1850 day canal, lamp-lit schoolroom, storybook day sea, blue night rooftops, warm hearth, snowy quay, modern day harbour, night canal payoff
NT=(0.95,0.99,1.07); LAMP=(1.06,1.0,0.9); DAY=(1.03,1.0,0.95); GOLD=(1.06,1.0,0.9); SNOW=(0.99,1.0,1.03)
TINT={'S01':DAY,'S02':LAMP,'S03':LAMP,'S04':DAY,'S05':LAMP,'S06':LAMP,'S07':LAMP,'S08':DAY,'S09':DAY,'S10':NT,'S11':LAMP,'S12':DAY,'S13':LAMP,'S14':SNOW,'S15':SNOW,'S16':DAY,'S17':LAMP,'S18':NT}
# RESTYLE (rules 414/397, matrix row 1): beat types day / lit / dark; day beats 0.40-0.65, dark beats 0.12-0.30, whole video mixed 0.30-0.54
BEAT={'S01':'day','S02':'lit','S03':'lit','S04':'day','S05':'lit','S06':'lit','S07':'lit','S08':'day','S09':'day','S10':'dark','S11':'lit','S12':'day','S13':'lit','S14':'day','S15':'day','S16':'day','S17':'lit','S18':'lit'}   # S18: shop-window pool after the relight (payoff must read); S10 is the dark beat
LT={n:{'day':0.50,'lit':0.66,'dark':0.24}[b] for n,b in BEAT.items()}; LT['S07']=0.75; LT['S17']=0.70; LT['S18']=0.70   # r10: S07 read 0.400 (edge) at 0.72; r7: S07 read 0.394   # r1 stills: lit rooms measured 0.35-0.38 after vignette + captions at LT 0.42
# vignette class per scene (rules 398/415, row 5): daylight 0.70-0.90, pool/iris 0.05-0.40, open sea/sky 0.95-1.05 (corner/centre)
VCLASS={n:('sea' if n in ('S08','S09') else 'pool' if BEAT[n] in ('lit','dark') else 'day') for n in BEAT}
VTARGET={'day':0.80,'pool':0.30,'sea':0.99}
VSHOT={'S08':0.90,'S15':0.78,'S07':0.36,'S13':0.36}   # r7 row 5: S08 read 1.083 (sea 0.95-1.05) and S15a 0.917 (day 0.7-0.9) after floor/scrim; aim inside the band
# vignette strength (corner multiplier = 1-k): interiors get Rick's lantern falloff, exteriors a light one
PAY0,PAY1=1880,1900; PAYP=(0.0,1.0,1.0,1.0,(1.03,0.99,1.0))   # S19 payoff grade (poster <1% clipped, luma ~143 vs file 117)
INTR=('S02','S03','S05','S06','S07','S11','S13','S17')
VIG={n:(0.70 if n in INTR else 0.10) for n in SH}   # start values; interiors are calibrated per shot below to corner/centre 0.38 (guide 0.33-0.42); day exteriors light only
BLOOM=0.0   # light glow on emitters (lamps, screens, lit windows): guide L8
def bloom(x,amt=BLOOM):
    h,w=x.shape[:2]; sm=cv2.resize(x,(w//4,h//4),interpolation=cv2.INTER_AREA); Y=gray(sm)
    m=np.clip((Y-0.80)/0.2,0,1)[...,None]*sm
    g=cv2.GaussianBlur(m,(0,0),10*K)+cv2.GaussianBlur(m,(0,0),28*K)
    g=cv2.resize(g,(w,h),interpolation=cv2.INTER_LINEAR); return np.clip(x+amt*g*(1-x),0,1)
HIFLOOR=('S03','S02','S05','S06','S07','S10','S11','S13','S14','S15','S16','S17')   # ams2 v2: video lookcheck S16b p98 0.926   # restyle row 15: real highlight spike p98 >= 0.93 in every scene
def hifloor(x,target=0.999,gmax=1.8):   # ams2 v2: S03 read p98 0.929 on the video   # r5: 0.95 landed p98 0.90-0.925 after the vignette
    """r7: per-frame highlight floor. Round 6 measured p98 0.73-0.80 over 1548-1751 (R19 needs >= 0.84): lift by gain to p98 target, soft knee above 0.9"""
    Y=gray(x[::6,::6]); p=float(np.percentile(Y,98))
    if p>=target: return x
    g=min(gmax,target/max(p,1e-3)); z=x*g; k=0.92   # r11 row 15: knee 0.90 left S03/S11 p98 at 0.925-0.929
    # r14 row 19 (rule 355): the knee was per channel, so a lifted face (R 0.98, G 0.91, B 0.84) had every channel squeezed toward
    # white and lamp-room heads read pure white (241,241,241). Knee on LUMINANCE, colour ratios kept; only true overflow desaturates.
    Y=gray(z)[...,None]; Yk=np.where(Y>k,k+(Y-k)/(1+(Y-k)/0.1),Y); o=z*(Yk/np.maximum(Y,1e-4))
    m=o.max(-1,keepdims=True); f=np.where(m>1.0,(1.0-Yk)/np.maximum(m-Yk,1e-4),1.0)
    return np.clip(Yk+(o-Yk)*f,0,1).astype(np.float32)
def vratio(x):  # verifier metric: 4 corner patches (15%W x 10%H) / centre patch (40%W x 30%H)
    h,w=x.shape[:2]; Y=gray(x); cw,ch=int(w*0.15),int(h*0.10)
    c=np.mean([Y[:ch,:cw].mean(),Y[:ch,-cw:].mean(),Y[-ch:,:cw].mean(),Y[-ch:,-cw:].mean()])
    m=Y[int(h*0.35):int(h*0.65),int(w*0.3):int(w*0.7)].mean(); return c/max(m,1e-4)
_VM={}
def vig(x,k):
    h,w=x.shape[:2]; key=(h,w,k)
    if key not in _VM:
        yy,xx=np.mgrid[0:h,0:w].astype(np.float32); r=np.sqrt(((xx-(w-1)/2)/(w/2))**2+((yy-(h-1)/2)/(h/2))**2)/np.sqrt(2)
        t=np.clip((r-0.25)/0.75,0,1); _VM[key]=np.maximum(0.0,1-k*t*t*(3-2*t))[...,None].astype(np.float32)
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
    r=(y2/np.maximum(y,1e-4))[...,None]; z=x*r
    # r14 row 19 (rule 355): a channel pushed past 1 by the tone lift was clipped on its own, so lamp-room faces (R first) lost their
    # warmth and read white. Overflow now compresses toward the pixel's luminance: hue and ratios kept, value capped at 1.
    _m=z.max(-1,keepdims=True); _y=y2[...,None]; z=np.where(_m>1.0,_y+(z-_y)*(1.0-_y)/np.maximum(_m-_y,1e-4),z); z=np.clip(z,0,1)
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
    w=w*(1-np.clip((o[...,1:2]-np.maximum(o[...,:1],o[...,2:3]))/0.03,0,1)*np.clip((y-0.05)/0.03,0,1))   # restyle row 2: the very darkest greens still go plum (S18 canal black read green 1,17,3)   # bcn r2b (shots r2 critical: the S19/S20 dark-green kiosk went plum-black, raw 18.5 % green -> 4.9 %): green darks keep their hue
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
    for g in np.linspace(0.55,1.6,22):
        for sat in np.linspace(0.8,2.4,17):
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
FNT=font(fs); BASE=int(0.717*H); STROKE=max(1,int(round(7*K))); SHX,SHY=int(round(4*K)),int(round(5*K))
WORDS=[[x['w'],x['s'],x['e']] if isinstance(x,dict) else x for x in json.load(open('/root/cc/vo/vo_trim.wav.words.json'))]
def fixwords(W_):
    """caption text follows script.md, not ASR spelling: numbers as digits, Nauset, gray, quote marks"""
    MERGE=[]   # bcn r1b (text verifier): '1-0.' read as a win under the 0-1 board
    SUB={'grownups.':'grown-ups,','visit.':'visit,','gray':'grey','friends,':'friends?','5th':'fifth'}   # ams: vo_text.txt spelling (v5)
    o=[]; i=0
    while i<len(W_):
        hit=False
        for src,dst in MERGE:
            if [w[0].strip() for w in W_[i:i+len(src)]]==src:
                s0,e0=W_[i][1],W_[i+len(src)-1][2]
                if len(dst)==1: o.append([dst[0],s0,e0])
                else: o.append([dst[0],W_[i][1],W_[i][2]]); o.append([dst[1],W_[i+1][1],W_[i+len(src)-1][2]])
                i+=len(src); hit=True; break
        if hit: continue
        w,s_,e=W_[i]; t=w.strip(); t=SUB.get(t,t)
        t={(11.66,'a'):'\u201cA',(14.08,'Tuesday.'):'Tuesday!\u201d',(16.56,'He'):'he',(19.84,'So'):'so',(41.94,'still'):'Still',(43.18,'sink'):'sink,'}.get((round(s_,2),t),t)   # ams: quote marks, case and punctuation from vo_text   # bcn r1b (text verifier R11/S8/rule 212): digits and vo_text punctuation
        o.append([t,s_,e]); i+=1
    return o
WORDS=fixwords(WORDS)
def chunks():
    out=[]; cur=[]
    for i,(w,s,e) in enumerate(WORDS):
        cur.append((w,s,e)); punct=w.strip()[-1] in ',.?!'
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
def deliver(o):
    """matching Rick's delivery sharpness (shared step from the Stockholm build, Nov 30, look-check row 8): ONE unsharp mask after the
    grade/vignette/floor, before captions; sigma 0.8 px x width/1080, amount 0.6; halo guard clamps to the local 3x3 min/max +-0.03"""
    import cv2
    sg=0.8*o.shape[1]/1080.0; x=o.astype(np.float32)
    y=x+0.6*(x-cv2.GaussianBlur(x,(0,0),sg))
    k=np.ones((3,3),np.uint8); lo=cv2.erode(x,k)-0.03; hi=cv2.dilate(x,k)+0.03
    return np.clip(np.minimum(np.maximum(y,lo),hi),0,1)
def fidelity(o):
    """restyle row 23 (rule 434c): bright red emissives capped at HSV saturation 0.86; R/B soft knee above 0.92 so R or B > 250 stays under 8 %"""
    mx=o.max(-1,keepdims=True); mn=o.min(-1,keepdims=True); sat=(mx-mn)/np.maximum(mx,1e-4)
    hdeg=np.degrees(np.arctan2(np.sqrt(3)*(o[...,1]-o[...,2]),2*o[...,0]-o[...,1]-o[...,2]))%360
    m=(((hdeg<22)|(hdeg>338))[...,None])&(mx>0.6)&(sat>0.82)
    k=np.where(m,0.82/np.maximum(sat,1e-4),1.0); o=mx-(mx-o)*k
    kn=0.92; return np.where(o>kn,kn+(o-kn)/(1+(o-kn)/0.055),o).astype(np.float32)
_SCM={}
def scrim(o,amt=0.30):
    amt=amt if gray(o[int(0.655*o.shape[0]):int(0.765*o.shape[0])]).mean()>=0.36 else 0.45   # r6 row 24: mid plates (L 0.28-0.36) need a deeper capsule
    """restyle row 24 (rule 434, recipe 4.4): blurred black capsule at 30 % behind the caption band (y 69-77 % H) when the plate is bright"""
    h,w=o.shape[:2]; y0,y1=int(0.655*h),int(0.765*h); L_=float(gray(o[y0:y1,int(0.1*w):int(0.9*w)]).mean())
    if L_<0.28: return o,0.0   # r5 row 24: S08 plate L 0.32 read WCAG 2.83 at 360 px
    if (h,w) not in _SCM:
        m=np.zeros((h,w),np.float32); cv2.ellipse(m,(w//2,(y0+y1)//2),(int(0.44*w),(y1-y0)//2),0,0,360,1.0,-1); _SCM[(h,w)]=cv2.GaussianBlur(m,(0,0),18*K)[...,None]
    return o*(1-amt*_SCM[(h,w)]),amt
def cap_layer(txt):
    l,t,r,b=FNT.getbbox(txt,anchor='ls',stroke_width=STROKE); w=r-l
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); sh=Image.new('RGBA',(W,H),(0,0,0,0))
    x=(W-w)//2-l; ImageDraw.Draw(sh).text((x+SHX,BASE+SHY),txt,font=FNT,fill=(0,0,0,150),anchor='ls',stroke_width=STROKE,stroke_fill=(0,0,0,150))
    sh=sh.filter(ImageFilter.GaussianBlur(2*K)); lay.alpha_composite(sh)
    ImageDraw.Draw(lay).text((x,BASE),txt,font=FNT,fill=(255,255,255,255),anchor='ls',stroke_width=STROKE,stroke_fill=(0,0,0,255))
    return lay,w/W
PQ=json.load(open('/root/cc/bridge/posterquad.json'))
_PF=np.asarray(Image.open('/root/cc/poster_2k.png').convert('RGB')).astype(np.float32)/255.0
def truepost(o,q,k=0.96):
    h,w=o.shape[:2]; ph,pw=_PF.shape[:2]
    src=np.float32([[0,ph],[pw,ph],[pw,0],[0,0]]); dst=np.float32([[x*w,(1-y)*h] for x,y in q])
    Mx=cv2.getPerspectiveTransform(src,dst)
    wf=cv2.warpPerspective(_PF,Mx,(w,h),flags=cv2.INTER_AREA if (dst[1][0]-dst[0][0])<pw else cv2.INTER_LINEAR)
    m=cv2.warpPerspective(np.ones((ph,pw),np.float32),Mx,(w,h)); m=cv2.GaussianBlur(m,(0,0),0.8*K)[...,None]
    return o*(1-m)+np.clip(wf*k,0,1)*m
if __name__=='__main__':
    # grade params per shot from 5 sampled frames
    P={}; rep={}
    for n in SH:
        PROT[0]=(n in SATPROT)
        rd=Reader(n); idx=set(np.linspace(0,rd.n-1,5).astype(int)); smp=[]
        for i in range(rd.n):
            fr=rd.next()
            if i in idx: smp.append(fr[::8,::8])
        b=solve(smp,TINT[n],LT[n],VIG[n])
        if True:   # restyle: every scene calibrated to its vignette class target (k may go negative to open the corners for the sea class)
            lo_,hi_=-0.6,1.6
            for _ in range(14):
                k=(lo_+hi_)/2; r=np.mean([vratio(vig(apply(q,b[1]),k)) for q in smp])
                if r>VSHOT.get(n,VTARGET[VCLASS[n]]): lo_=k
                else: hi_=k
            VIG[n]=round((lo_+hi_)/2,3); b=solve(smp,TINT[n],LT[n],VIG[n])
        P[n]=b[1]; rep[n]=dict(mean=b[2],sat=b[3],p2=b[4],p98=b[5],gamma=round(float(b[1][2]),2),satk=round(float(b[1][3]),2),vig=VIG[n],vratio=round(float(np.mean([vratio(vig(apply(q,b[1]),VIG[n])) for q in smp])),3)); print('GRADE',n,rep[n],flush=True)
    json.dump({'grade':rep,'payoff_grade':dict(from_frame=PAY0,full_at=PAY1,params=PAYP[:4]),'captions':CAPS,'font_px':fs},open(OUT+'.post.json','w'),indent=1,default=str)
    widths=[]
    R={n:Reader(n) for n in SH}; cache={}
    TESTF=set(int(x) for x in os.environ.get('TESTF','').split(',') if x)
    RG=[int(x) for x in os.environ.get('RANGE','').split(',') if x]   # r6: RANGE=a,b writes a video-only segment (two halves in parallel, then concat + audio): one full pass ran past the 2 h task limit
    if TESTF: enc=None
    elif RG: enc=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','slow','-crf','14' if K==1 else '20','-pix_fmt','yuv420p','-g','15','-keyint_min','15',OUT],stdin=subprocess.PIPE)
    else: enc=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','/root/cc/audio/mix.wav',
        '-c:v','libx264','-preset','slow','-crf','14' if K==1 else '20','-pix_fmt','yuv420p','-g','15','-keyint_min','15','-c:a','aac','-b:a','320k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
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
            if n=='S18' and f>=PAY0:   # payoff close-up: protect the poster's real colours (no highlight stretch, gentle gamma)
                q=apply(raw,PAYP); q=np.clip(q+0.7*(q-cv2.GaussianBlur(q,(0,0),1.4*K)),0,1);   # round 4: poster read soft (38 % of file sharpness): gentle unsharp on the payoff
                t=min(1.0,(f-PAY0+1)/(PAY1-PAY0+1)); t=t*t*(3-2*t); o=o*(1-t)+q*t
            if n in HIFLOOR: o=hifloor(o)   # r7 (rule 274): bright ending and S11 highlights (p98 >= 0.86 before the poster's true colours go on)
            if n=='S18' and str(f) in PQ: o=truepost(o,PQ[str(f)])   # r5 (rule 196, round-4 E5 note): the shop file's true colours on the projected poster quad
            frames[n]=vig(bloom(floor_(o),BLOOM),VIG[n])
            if n in HIFLOOR: frames[n]=hifloor(frames[n])   # r5 row 15: the pool vignette pulled p98 back under 0.93; floor again after it
            if n in ('S18',): frames[n]=hotcap(frames[n])
            if n=='S18': frames[n]=floor_(frames[n])   # r4: S19 soffit band fell under luma 0.07 after the vignette (rule 317)
        if len(act)==1: img=frames[act[0]]
        else:
            A,B=act[0],act[1]; s0,e0=SH[B][0],SH[A][1]
            if e0==s0: img=frames[B]   # bcn: a one-frame overlap is a HARD CUT (172, 300, 420, 540, 656, 815, 985, 1125, 1268, 1330, 1500), not a 50 % mix frame
            else: t=(f-s0+1)/(e0-s0+2); w_=t*t*(3-2*t); img=frames[A]*(1-w_)+frames[B]*w_
        img=fidelity(deliver(img)); cur=[c for c in CAPS if c[0]<=f<c[2]]
        if cur: img,_=scrim(img)
        im=Image.fromarray((img*255+0.5).astype(np.uint8)).convert('RGBA')
        if cur:
            if capkey!=cur[0][1]: capimg,wd=cap_layer(cur[0][1]); capkey=cur[0][1]; widths.append(wd)
            im.alpha_composite(capimg)
        if TESTF: im.convert('RGB').save(f'{OUT}_f{f}.png'); continue
        enc.stdin.write(np.asarray(im.convert('RGB')).tobytes())
        if f%100==0: print('POST',f,flush=True)
    if TESTF: sys.exit(0)
    enc.stdin.close(); enc.wait()
    if widths: print('CAPTION_WIDTH_MED',round(float(np.median(widths))*100,1),'MAX',round(float(max(widths))*100,1),'N',len(CAPS))
    print('POST_DONE',OUT)
