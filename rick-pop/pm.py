import sys,glob,numpy as np
from PIL import Image,ImageFilter
def met(im):
    im=im.convert('RGB').resize((270,480)); a=np.asarray(im).astype(np.float32)/255
    L=a.mean(2)
    # crop out caption band (Rick captions at ~0.33-0.36 & 0.82-0.86 h) -> ignore rows 140-170? keep simple
    gx=np.zeros_like(L);gy=np.zeros_like(L);gx[:,1:-1]=L[:,2:]-L[:,:-2];gy[1:-1]=L[2:]-L[:-2]
    m=np.hypot(gx,gy);ang=np.degrees(np.arctan2(gy,gx))%180
    strong=m>0.08
    off=np.minimum(np.abs(((ang)%90)), 90-np.abs(((ang)%90)))  # 0 = axis aligned
    obl=(strong&(off>15)).sum()/max(strong.sum(),1)
    hsv=np.asarray(im.convert('HSV')).astype(np.float32)/255
    top=a[:96]; sky=((top[...,2]>top[...,0]+0.08)&(top.mean(2)>0.45)).mean()
    Lb=np.asarray(im.convert('L').resize((27,48)).filter(ImageFilter.GaussianBlur(2))).astype(np.float32)/255
    light=Lb.std()
    hi=(L>0.92).mean()
    sat=np.percentile(hsv[...,1],90)
    return obl,sky,light,hi,sat
rows=[]
for f in sys.argv[2:]:
    im=Image.open(f)
    if sys.argv[1]=='strip7':  # 7-panel assembly
        W=im.width/7; ims=[im.crop((int(i*W)+2,20,int((i+1)*W)-2,im.height)) for i in range(7)]
    elif sys.argv[1].startswith('strip'):
        n=int(sys.argv[1][5:]);W=im.width/n; ims=[im.crop((int(i*W)+2,0,int((i+1)*W)-2,im.height)) for i in range(n)]
    else: ims=[im]
    for i in ims: rows.append(met(i))
r=np.array(rows); print(len(r)); 
for k,n in enumerate(['oblique_edges','sky_top20','light_pattern_std','highlights>0.92','sat_p90']):
    print(f"{n:20s} p10 {np.percentile(r[:,k],10):.3f} med {np.median(r[:,k]):.3f} p90 {np.percentile(r[:,k],90):.3f}")
