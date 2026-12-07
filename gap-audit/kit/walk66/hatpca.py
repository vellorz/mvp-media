# hatpca.py DIR cx0 cy0 [n] : colour-segment the tan hat and cream face near a moving centre; prints face centroid,
# face size, hat centroid, hat brim angle (PCA, deg, + = right side UP) and hat-face offsets. Writes DIR_hat.json
import sys,glob,json,math,numpy as np
from PIL import Image
d=sys.argv[1]; cx,cy=float(sys.argv[2]),float(sys.argv[3]); fs=sorted(glob.glob(d+'/*.png'))
if len(sys.argv)>4: fs=fs[:int(sys.argv[4])]
out=[]
for i,f in enumerate(fs):
    a=np.asarray(Image.open(f).convert('RGB'),dtype=np.int32); Hh,Ww,_=a.shape
    x0,x1=int(max(0,cx-140)),int(min(Ww,cx+140)); y0,y1=int(max(0,cy-170)),int(min(Hh,cy+110))
    c=a[y0:y1,x0:x1]; r,g,b=c[...,0],c[...,1],c[...,2]
    face=(r>225)&(g>215)&(b>195)&(abs(r-g)<25)            # cream face
    hat=(r>228)&(g>190)&(g<238)&(b>120)&(b<195)&(r-b>50)   # tan felt (07 cowboy hat 252,218,160)
    ys,xs=np.nonzero(face)
    if len(xs)<200: out.append(None); continue
    # keep the biggest face blob near the previous centre: crude = pixels within 90 px of the previous centre
    m=(np.hypot(xs+x0-cx,ys+y0-cy)<95); xs,ys=xs[m],ys[m]
    fx,fy=xs.mean()+x0,ys.mean()+y0; fw=xs.max()-xs.min()
    hy,hx=np.nonzero(hat); m=(hy+y0<fy-20)&(abs(hx+x0-fx)<120); hx,hy=hx[m],hy[m]
    if len(hx)>100:
        X=np.stack([hx,hy]).astype(float); X-=X.mean(1,keepdims=True); w,v=np.linalg.eigh(X@X.T); e=v[:,1]
        ang=math.degrees(math.atan2(-e[1],e[0]));
        ang=(ang+90)%180-90
        hcx,hcy=hx.mean()+x0,hy.mean()+y0
    else: ang=hcx=hcy=float('nan')
    out.append(dict(f=i,fx=fx,fy=fy,fw=float(fw),hx=hcx,hy=hcy,hang=ang)); cx,cy=fx,fy
json.dump(out,open(d+'_hat.json','w'))
for o in out:
    if o: print('%2d face %5.1f %5.1f w%4.0f  hat %5.1f %5.1f brim %+5.1f  hat-face dx %+5.1f dy %+5.1f'%(o['f'],o['fx'],o['fy'],o['fw'],o['hx'],o['hy'],o['hang'],o['hx']-o['fx'],o['hy']-o['fy']))
