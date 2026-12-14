"""Blind prop pairs: python3 blindprop.py OUTDIR -> pN.jpg (A|B, 300x300 each) + key.json
Each pair = one Rick crop of a class vs our Rick-adjusted (or raw) asset of that class, cropped tight around the
object, sides randomised. One FRESH reader per pair (sets-thread protocol), neutral names."""
import os as _os, sys, json, random, glob, cv2, numpy as np
W=_os.environ.get('ALIB_WORK','/home/user/alib'); RK=_os.environ.get('RICK_FRAMES','/home/user/rk')
OUT=sys.argv[1]; VAR=sys.argv[2] if len(sys.argv)>2 else 'rick'; _os.makedirs(OUT,exist_ok=True)
PAIRS=[('wine_barrel_01','r24_025.jpg',None),('wooden_crate_01','r23_013.jpg',None),('treasure_chest',None,'chest'),
       ('wooden_bucket_01',None,'washtub'),('wooden_lantern_01',None,'lantern'),('island_tree_02',None,'canopy')]
P=[p for f in glob.glob(W+'/rick-measure/*.json') for p in json.load(open(f))]
def obj_crop(png):
    im=cv2.imread(png); g=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
    bg=cv2.imread(png)  # object bbox = pixels differing from the studio ground/sky gradient: use row-median difference
    med=np.median(im,axis=1,keepdims=True); d=np.abs(im.astype(int)-med).sum(-1)>40
    ys,xs=np.where(d); x0,x1=np.percentile(xs,[1,99]).astype(int); y0,y1=np.percentile(ys,[1,99]).astype(int)
    cx,cy=(x0+x1)//2,(y0+y1)//2; r=int(max(x1-x0,y1-y0)*.6)
    return cv2.resize(im[max(0,cy-r):cy+r,max(0,cx-r):cx+r],(300,300))
def rick_crop(cls):
    c=[p for p in P if cls in p['cls'].lower() and not p['frame'].startswith('r25')]
    p=random.Random(cls).choice(c); im=cv2.imread(f"{RK}/{p['frame']}"); x0,y0,x1,y1=p['box']
    cx,cy=(x0+x1)//2,(y0+y1)//2; r=max(x1-x0,y1-y0,60)*1.3; r=int(r)
    return cv2.resize(im[max(0,cy-r):cy+r,max(0,cx-r):cx+r],(300,300)),p['frame']
key={}; rnd=random.Random(7)
for i,(aid,fr,cls) in enumerate(PAIRS):
    ours=obj_crop(f"{W}/ld/{'rick' if VAR=='rick' else 'raw'}/{aid}.png")
    rc,frm=rick_crop(cls or ('barrel' if 'barrel' in aid else 'crate'))
    side=rnd.choice('AB'); pair=np.hstack([rc,ours] if side=='A' else [ours,rc])
    cv2.putText(pair,'A',(8,24),0,.8,(255,255,255),2); cv2.putText(pair,'B',(308,24),0,.8,(255,255,255),2)
    cv2.imwrite(f'{OUT}/p{i+1}.jpg',pair,[cv2.IMWRITE_JPEG_QUALITY,88]); key[f'p{i+1}']=dict(rick=side,asset=aid,rick_frame=frm,variant=VAR)
json.dump(key,open(f'{OUT}/key.json','w'),indent=1); print(key)
