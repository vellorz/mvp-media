"""genfit.py [ids...] -> genfit.json: how likely a prop is to SURVIVE AI video generation (LTX/Wan start-end frame clips)
unchanged. INFERRED heuristic (Dec 15 video-generator pivot) until checked on real generated clips: generators keep bold,
solid, few-part, flat-coloured objects and melt thin parts (spokes, legs, rails), fine texture and low-contrast edges.
Measured on the in-set look-dev render (ld/rick or ld/own, 720x1280). Fields:
 solidity  = mask area / convex hull area (1 = blob; chairs/bikes low)
 thin      = share of mask removed by an opening of 4 % of object height (thin parts)
 parts     = connected components of the mask (>0.5 % of area)
 fine      = mean |gray - blur2| inside (high-frequency texture; flicker/boil risk)
 sep       = Lab distance between object median colour and the ground/backdrop around it
 score     = 0..100 (weights below); band: >=70 'keyframe-safe', 50-70 'check', <50 'avoid near camera / simplify'."""
import os,sys,json,glob,numpy as np,cv2,OpenEXR
W=os.environ.get('ALIB_WORK','/home/user/alib')
def idxmask(exr):
    f=OpenEXR.File(exr); ch=f.parts[0].channels; return np.asarray(ch['ViewLayer.IndexMA.X'].pixels)>0.5
def run(aid):
    own=os.path.exists(f'{W}/ld/own/{aid}.exr'); exr=f'{W}/ld/own/{aid}.exr' if own else f'{W}/ld/rick/{aid}.exr'
    if not os.path.exists(exr): return None
    m=idxmask(exr).astype(np.uint8); img=cv2.imread(exr[:-4]+'.png')
    if m.shape!=img.shape[:2]: m=cv2.resize(m,img.shape[1::-1],interpolation=cv2.INTER_NEAREST)
    A=int(m.sum())
    if A<2000: return None
    ys,xs=np.where(m); h=ys.max()-ys.min()+1
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); hull=cv2.convexHull(np.vstack(cs)); solidity=A/max(cv2.contourArea(hull),1)
    k=max(3,int(h*.04)|1); op=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))); thin=1-op.sum()/A
    n,lab,st,_=cv2.connectedComponentsWithStats(m); parts=int(sum(1 for i in range(1,n) if st[i,4]>.005*A))
    g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY).astype(np.float32); inner=cv2.erode(m,np.ones((7,7),np.uint8))>0
    fine=float(np.abs(g-cv2.GaussianBlur(g,(0,0),2))[inner].mean()) if inner.sum()>500 else 0.
    L=cv2.cvtColor(img,cv2.COLOR_BGR2LAB).astype(np.float32)
    ring=(cv2.dilate(m,np.ones((31,31),np.uint8))>0)&(m==0)
    sep=float(np.linalg.norm(np.median(L[m>0],0)-np.median(L[ring],0))*100/255)
    s=100*(.30*min(solidity/.85,1)+.25*(1-min(thin/.35,1))+.15*(1-min((parts-1)/8,1))+.15*(1-min(fine/6,1))+.15*min(sep/30,1))
    return dict(solidity=round(solidity,3),thin=round(thin,3),parts=parts,fine=round(fine,2),sep=round(sep,1),score=round(s),
                band='keyframe-safe' if s>=70 else 'check' if s>=50 else 'avoid near camera / simplify')
if __name__=='__main__':
    ids=sys.argv[1:] or sorted({os.path.basename(p)[:-4] for p in glob.glob(f'{W}/ld/rick/*.exr')+glob.glob(f'{W}/ld/own/*.exr')})
    out={a:r for a in ids if (r:=run(a))}
    json.dump(out,open(f'{W}/genfit.json','w'),indent=0)
    for a,r in sorted(out.items(),key=lambda x:-x[1]['score']): print(f"{r['score']:3d} {r['band']:28s} {a:28s} sol {r['solidity']} thin {r['thin']} parts {r['parts']} fine {r['fine']} sep {r['sep']}")
