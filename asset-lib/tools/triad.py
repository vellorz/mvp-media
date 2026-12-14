"""Triad swatch test: reference R (Rick surface patch) + two candidates (raw scan vs Rick-adjusted, same asset,
same view), sides randomised. Reader: which candidate looks like it comes from the same video as R?
python3 triad.py OUTDIR id1:cls:material id2:... -> tN.jpg + key.json"""
import os as _os, sys, json, random, glob, cv2, numpy as np, OpenEXR
W=_os.environ.get('ALIB_WORK','/home/user/alib'); RK=_os.environ.get('RICK_FRAMES','/home/user/rk')
OUT=sys.argv[1]; _os.makedirs(OUT,exist_ok=True); S=200
P=[p for f in glob.glob(W+'/rick-measure/*.json') for p in json.load(open(f)) if not p['frame'].startswith('r25') and p['side']!='shade']
def swatch(exr,png):
    f=OpenEXR.File(exr); ch=f.parts[0].channels; g=lambda k: np.asarray(ch['ViewLayer.'+k].pixels)
    idx=np.round(g('IndexMA.X')); n=np.stack([g('Normal.X'),g('Normal.Y'),g('Normal.Z')],-1)
    sd=np.array(list(map(float,open(exr+'.sun').read().split('\n')[0].split())))
    vals,cnt=np.unique(idx[idx>0],return_counts=True); main=vals[np.argmax(cnt)]
    m=((idx==main)&((n*sd).sum(-1)>.35)).astype(np.uint8)
    dt=cv2.distanceTransform(m,cv2.DIST_L2,5); y,x=np.unravel_index(np.argmax(dt),dt.shape); r=int(min(dt[y,x]*.95,150))
    im=cv2.imread(png); return cv2.resize(im[y-r:y+r,x-r:x+r],(S,S),interpolation=cv2.INTER_AREA)
def rick(cls,mat,k):
    big=[p for p in P if not any(k in (p.get('note') or '').lower() for k in ('perforat','hole','text','pattern','letter','print','glow')) and min(p['box'][2]-p['box'][0],p['box'][3]-p['box'][1])>=50]; c=[p for p in big if cls in p['cls'].lower() and p['material']==mat] or [p for p in big if p['material']==mat]
    p=random.Random(k).choice(c); im=cv2.imread(f"{RK}/{p['frame']}"); x0,y0,x1,y1=p['box']; r=min(x1-x0,y1-y0)//2; cx,cy=(x0+x1)//2,(y0+y1)//2
    return cv2.resize(im[cy-r:cy+r,cx-r:cx+r],(S,S),interpolation=cv2.INTER_CUBIC),p['frame']
key={}; rnd=random.Random(11)
for i,spec in enumerate(sys.argv[2:]):
    aid,cls,mat=spec.split(':')
    R,fr=rick(cls,mat.replace('_',' '),aid)
    raw=swatch(f'{W}/ld/raw/{aid}.exr',f'{W}/ld/raw/{aid}.png'); adj=swatch(f'{W}/ld/rick/{aid}.exr',f'{W}/ld/rick/{aid}.png')
    side=rnd.choice('AB'); A,B=(adj,raw) if side=='A' else (raw,adj)
    pad=np.full((S,20,3),255,np.uint8); img=np.hstack([R,pad,pad,A,pad,B])
    img=np.vstack([np.full((30,img.shape[1],3),255,np.uint8),img])
    for x,t in ((5,'R (reference)'),(S+45,'A'),(2*S+65,'B')): cv2.putText(img,t,(x,22),0,.6,(0,0,0),2)
    cv2.imwrite(f'{OUT}/t{i+1}.jpg',img,[cv2.IMWRITE_JPEG_QUALITY,90]); key[f't{i+1}']=dict(adjusted=side,asset=aid,rick_frame=fr)
json.dump(key,open(f'{OUT}/key.json','w'),indent=1); print(json.dumps(key))
