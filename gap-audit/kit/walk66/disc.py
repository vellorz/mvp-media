# disc.py DIR [cream thresholds default] : per frame, the cream head component (seeded below the tracked mustache),
# holes filled; prints width (max horizontal extent), bottom y, top y (hat underside), visible height, mustache-relative
# positions. Output DIR_disc.json. Head bob = bottom y; squash = width/height; hat sink = top y vs bottom y.
import sys,json,numpy as np
from PIL import Image
from scipy import ndimage as ndi
d=sys.argv[1]; T=json.load(open(d+'_headphys.json')); out=[]
for t in T:
    a=np.asarray(Image.open('%s/%03d.png'%(d,t['f']+1)).convert('RGB')).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]
    m=(r>205)&(g>195)&(b>175)&(abs(r-g)<35)&(b>r-80)
    lab,n=ndi.label(m); x,y=int(t['fx']),int(t['fy'])
    seed=None
    for dy in range(14,40):
        for dx in (0,-6,6,-12,12):
            if lab[y+dy,x+dx]>0: seed=lab[y+dy,x+dx]; break
        if seed: break
    if not seed: out.append(None); continue
    c=ndi.binary_fill_holes(lab==seed); ys,xs=np.nonzero(c)
    rows=np.bincount(ys-ys.min()); wmax=0
    for yy in range(ys.min(),ys.max()+1):
        xx=xs[ys==yy]
        if len(xx): wmax=max(wmax,xx.max()-xx.min())
    o=dict(f=t['f'],w=int(wmax),top=int(ys.min()),bot=int(ys.max()),cx=float(xs.mean()),cy=float(ys.mean()),area=int(c.sum()),mx=t['fx'],my=t['fy'])
    out.append(o)
json.dump(out,open(d+'_disc.json','w'))
for o in out:
    if o: print('%2d w %3d top %3d bot %3d h %3d  w/h %.3f  area %5d  must-top %3d  bot-must %3d'%(o['f'],o['w'],o['top'],o['bot'],o['bot']-o['top'],o['w']/(o['bot']-o['top']),o['area'],o['my']-o['top'],o['bot']-o['my']))
