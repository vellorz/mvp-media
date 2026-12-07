# autohead.py VID T DUR LABEL : dump 30 fps frames, auto-find the biggest cream head disc in the first frame,
# track it with translation + x/y scale (NCC), detrend camera zoom, report bob/squash statistics in head widths.
import sys,glob,os,subprocess,json,math,numpy as np
from PIL import Image
from scipy import ndimage as ndi
v,t,du,lab=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
D=f'/root/g61/heads/{lab}'; os.makedirs(D,exist_ok=True)
if not os.path.exists(D+'/001.png'):
    src=glob.glob(f'/root/gap/rick/{v}_*.mp4')[0]
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(t),'-i',src,'-t',str(du),'-vf','scale=540:960',D+'/%03d.png'],check=True)
fs=sorted(glob.glob(D+'/*.png'))
# G67b: keep only the longest cut-free run (hard cuts and dissolves made fake squash/bob in the first batch)
_sm=[np.asarray(Image.open(f).convert('L').resize((54,96)),dtype=np.float32) for f in fs]
_dd=np.array([np.abs(_sm[i]-_sm[i-1]).mean() for i in range(1,len(_sm))]) if len(_sm)>1 else np.array([])
_med=np.median(_dd) if len(_dd) else 0; _cut=[i+1 for i,v in enumerate(_dd) if v>max(12.0,5*_med)]
_b=[0]+_cut+[len(fs)]; _seg=max(zip(_b[:-1],_b[1:]),key=lambda ab:ab[1]-ab[0])
if not os.environ.get('NOCUT'): fs=fs[_seg[0]:_seg[1]]
CUTS=len(_cut)
def find(f,near=None):
    a=np.asarray(Image.open(f).convert('RGB')).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]
    mx=np.maximum(np.maximum(r,g),b); mn=np.minimum(np.minimum(r,g),b)
    m=(mx>190)&((mx-mn)<60)&(r>=b-10)
    m=ndi.binary_opening(m,iterations=2); lab_,n=ndi.label(m); best=None
    for i,sl in enumerate(ndi.find_objects(lab_)):
        c=ndi.binary_fill_holes(lab_[sl]==i+1); A=c.sum(); h,w=c.shape
        if A<1500 or h<35 or w<35 or sl[0].start<40 or sl[0].stop>900: continue
        circ=A/(math.pi*(max(w,h)/2)**2); asp=w/h
        if circ<0.55 or asp<0.75 or asp>1.6: continue
        cx=(sl[1].start+sl[1].stop)/2; cy=(sl[0].start+sl[0].stop)/2
        sc=A*(1 if near is None else math.exp(-math.hypot(cx-near[0],cy-near[1])/80))
        if best is None or sc>best[0]: best=(sc,sl[1].start,sl[0].start,w,h,circ)
    return best
BX=os.environ.get('BOX'); TAG=os.environ.get('TAG','')
b=(0,*map(int,BX.split(',')),1.0) if BX else find(fs[0])
if not b: print(lab,'NO HEAD'); sys.exit()
_,x,y,w,h,circ=b
G=lambda f: np.asarray(Image.open(f).convert('L'),dtype=np.float32)
def nz(A): return (A-A.mean())/(A.std()+1e-6)
pad=4; x0,y0,x1,y1=max(0,x-pad),max(0,y-pad),x+w+pad,y+h+pad
T0=Image.open(fs[0]).convert('L').crop((x0,y0,x1,y1)); W,H=x1-x0,y1-y0
S=np.arange(0.80,1.201,0.02); TT={}
for sx in S:
    for sy in S: TT[(round(sx,2),round(sy,2))]=nz(np.asarray(T0.resize((max(8,int(round(W*sx))),max(8,int(round(H*sy)))),Image.BILINEAR),dtype=np.float32))
cx,cy=(x0+x1)/2,(y0+y1)/2; out=[]; R=int(max(12,W*0.25)); psx=psy=1.0
for i,f in enumerate(fs):
    B=G(f)
    def score(T,ccx,ccy):
        th,tw=T.shape; xa=int(round(ccx-tw/2)); ya=int(round(ccy-th/2)); P=B[ya:ya+th,xa:xa+tw]
        if P.shape!=T.shape or xa<0 or ya<0: return -9
        return float((nz(P)*T).mean())
    best=(-9,cx,cy,psx,psy); T1=TT[(round(psx,2),round(psy,2))]
    for yy in range(int(cy)-R,int(cy)+R+1,2):
        for xx in range(int(cx)-R,int(cx)+R+1,2):
            s=score(T1,xx,yy)
            if s>best[0]: best=(s,xx,yy,psx,psy)
    _,bx,by,_,_=best
    for (sx,sy),T in TT.items():
        if abs(sx-psx)>0.09 or abs(sy-psy)>0.09: continue
        for yy in range(int(by)-2,int(by)+3):
            for xx in range(int(bx)-2,int(bx)+3):
                s=score(T,xx,yy)
                if s>best[0]: best=(s,xx,yy,sx,sy)
    s,cx,cy,psx,psy=best; out.append(dict(f=i,x=cx,y=cy,sx=psx,sy=psy,s=round(s,3))); R=int(max(10,W*0.18))
# longest run of confident frames: a run ends after 2 consecutive frames below 0.48 (dissolve, occlusion, lost track)
_runs=[]; _st=0; _bad=0
for _i,_o in enumerate(out):
    if _o['s']<0.48: _bad+=1
    else: _bad=0
    if _bad==2: _runs.append((_st,_i-1)); _st=_i+1; _bad=0
_runs.append((_st,len(out))); _r=max(_runs,key=lambda ab:ab[1]-ab[0])
good=out[_r[0]:_r[1]]
json.dump(dict(box=[x0,y0,W,H],circ=circ,track=out,run=list(_r)),open(D+TAG+'_hs.json','w'))
if len(good)<12: print(f'{lab}: too short ({len(good)} confident frames)'); sys.exit()
y=np.array([o['y'] for o in good]); sc=np.array([math.sqrt(o['sx']*o['sy']) for o in good]); q=np.array([o['sx']/o['sy'] for o in good])
HWp=W*np.median(sc)
# detrend: remove a 9-frame moving average (camera moves/zoom), keep the step-scale wiggle
def hp(a,k=25):
    if len(a)<k+2: return a-a.mean()
    pad_=np.pad(a,(k//2,k//2),mode='edge'); return a-np.convolve(pad_,np.ones(k)/k,mode='valid')
yd=hp(y); qd=q/np.median(q)
# step shape: sharp bottom/round top -> skew of yd (+ = long low tail... y down is +)
sk=float(((yd-yd.mean())**3).mean()/(yd.std()**3+1e-9))
# dominant period of the bob by autocorrelation (3..20 f)
ac=[np.corrcoef(yd[:-L],yd[L:])[0,1] if len(yd)>L+5 else -1 for L in range(3,21)]
P=3+int(np.argmax(ac)) if ac else 0
print(f'{lab}: cuts {CUTS} frames {len(out)} good {len(good)} headW {HWp:.0f}px circ {circ:.2f} | bob p2p {np.ptp(yd)/HWp:.3f} HW (std {yd.std()/HWp:.3f}) period {P} f (ac {max(ac):.2f}) | squash q min {qd.min():.3f} max {qd.max():.3f} std {qd.std():.3f} | skew {sk:+.2f}')
