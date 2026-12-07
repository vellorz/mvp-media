# G99 face feature-count probe: dark connected components inside the cream face disc, ours (texture) vs the Rick trace (rasterised)
import json,sys,glob,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
def comps(dark,light):
    ys,xs=np.nonzero(light); cy,cx=ys.mean(),xs.mean(); R=np.sqrt(light.sum()/np.pi)
    lab,n=nd.label(dark); out=[]
    for i,s in enumerate(nd.find_objects(lab)):
        m=lab[s]==i+1; a=m.sum(); y,x=np.argwhere(m).mean(0)+[s[0].start,s[1].start]
        if a>=0.0004*np.pi*R*R and a<0.15*np.pi*R*R and np.hypot(y-cy,x-cx)<0.78*R: out.append((round((y-cy)/R,2),round((x-cx)/R,2),int(a)))
    return out,R
def ours(p):
    a=np.asarray(Image.open(p).convert('RGBA')).astype(int); L=a[...,:3].mean(-1); al=a[...,3]>128
    light=al&(L>200)&(abs(a[...,0]-a[...,2])<60); dark=al&(L<90)
    lab,n=nd.label(light); big=np.argmax(np.bincount(lab.ravel())[1:])+1; light=lab==big
    F=nd.binary_fill_holes(light); return comps(dark&F,F)
def rick(v):
    W=1400; im=Image.new('L',(W,W),255); d=ImageDraw.Draw(im)
    pts=[q for p in v['polys'] for q in p['pts']]; xs=[q[0] for q in pts]; ys=[q[1] for q in pts]
    for p in v['polys']: d.polygon([tuple(q) for q in p['pts']],fill=0)
    a=np.asarray(im); dark=a<128
    cx,cy=np.mean(xs),np.mean(ys); r=v['head_w_px']/2; Y,X=np.mgrid[:W,:W]; light=np.hypot(X-cx,Y-cy)<r
    return comps(dark&light,light)
if __name__=='__main__':
    kind=sys.argv[1]; T=json.load(open('/root/cc/src/rick_face_traces.json')); rows=[]
    for k,v in T.items():
        p=f'/root/cc/tex/{kind}_h_{k}.png'
        try: o,_=ours(p)
        except Exception as e: continue
        r,_=rick(v); rows.append((k,len(r),len(o)))
    bad=[x for x in rows if x[1]!=x[2]]
    print(kind,'faces',len(rows),'count mismatches',len(bad)); [print(' ',x) for x in bad]
