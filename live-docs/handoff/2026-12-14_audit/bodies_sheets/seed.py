import sys, json, numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image, ImageDraw
INK=80
def comp(lab,x,y):
    l=lab[y,x]; return (lab==l) if l else None
def outer_w(ink,y,xl,xr):
    tl=0
    while xl-tl-1>=0 and ink[y,xl-tl-1]: tl+=1
    tr=0
    while xr+tr+1<ink.shape[1] and ink[y,xr+tr+1]: tr+=1
    return tl,tr
def measure(path,items,outdir):
    a=np.asarray(Image.open(path).convert('RGB')).astype(np.int16)
    H,W,_=a.shape
    ink=a.max(2)<INK
    lab,_=ndi.label(~ink)
    vis=Image.fromarray(a.astype(np.uint8)); res=[]
    for it in items:
        name,hx,hy,tx,ty=it[:5]
        hx,hy,tx,ty=int(hx*W),int(hy*H),int(tx*W),int(ty*H)
        h=comp(lab,hx,hy)
        if h is None or h.sum()>0.2*H*W: res.append(dict(name=name,err='head'));continue
        h=ndi.binary_fill_holes(ndi.binary_closing(h,iterations=2))
        ys,xs=np.nonzero(h); 
        rw=[(y,xs[ys==y].min(),xs[ys==y].max()) for y in range(ys.min(),ys.max()+1) if (ys==y).any()]
        y_,xl,xr=max(rw,key=lambda r:r[2]-r[1]); tl,tr=outer_w(ink,y_,xl,xr)
        t_out=(tl+tr)/2
        HW=(xr-xl)+tl+tr; hbot=ys.max()
        c=comp(lab,tx,ty)
        if c is None: res.append(dict(name=name,err='torso-ink'));continue
        reg=c.copy(); r=max(2,int(0.025*HW))
        for _ in range(4):
            grow=ndi.binary_dilation(reg,iterations=r)
            ls=set(np.unique(lab[grow&~reg]))-{0}
            added=False
            for l in ls:
                m=lab==l; yy,xx=np.nonzero(m)
                if m.sum()>3*HW*HW: continue
                if yy.min()<hbot-0.1*HW or xx.min()<xs.min()-0.8*HW or xx.max()>xs.max()+0.8*HW: continue
                if (xx.max()-xx.min())>1.6*HW: continue
                reg|=m; added=True
            if not added: break
        reg=ndi.binary_fill_holes(ndi.binary_closing(reg,iterations=r))
        reg&=np.arange(H)[:,None]>hbot
        if reg.sum()==0: res.append(dict(name=name,err='torso'));continue
        ys2,xs2=np.nonzero(reg); y0,y1=ys2.min(),ys2.max()
        rows=[(y,xs2[ys2==y].min(),xs2[ys2==y].max()) for y in range(y0,y1+1) if (ys2==y).any()]
        wy,wl,wr=max(rows,key=lambda q:q[2]-q[1]); otl,otr=outer_w(ink,wy,wl,wr)
        wide=(wr-wl)+otl+otr; th=(y1-y0)+2*t_out
        def wat(f):
            q=rows[min(len(rows)-1,int(f*len(rows)))]; return (q[2]-q[1]+otl+otr)/HW
        # shape: width at 10/25/50/75/90 %
        prof=[round(wat(f),3) for f in (0.08,0.25,0.5,0.75,0.92)]
        er=ndi.binary_erosion(reg,iterations=max(2,int(0.04*HW)))&~ink
        hsv=cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_RGB2HSV)
        L=cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_RGB2LAB)[...,0].astype(float)*100/255
        px=a[er]; med=np.median(px,0)
        S=hsv[...,1][er]/255.; V=hsv[...,2][er]/255.
        # dominant colour: mode of quantised hue
        d=np.abs(a.astype(float)-med).sum(2)
        main=er&(d<60)
        # shading profile across torso at middle band using main-colour px only
        ym0,ym1=int(y0+0.3*(y1-y0)),int(y0+0.7*(y1-y0))
        xl_,xr_=min(q[1] for q in rows),max(q[2] for q in rows)
        prof_L=[]
        for i in range(5):
            m=np.zeros_like(reg); m[ym0:ym1,int(xl_+i*(xr_-xl_)/5):int(xl_+(i+1)*(xr_-xl_)/5)]=1
            m&=main; prof_L.append(round(float(np.median(L[m])),1) if m.sum()>20 else None)
        # gloss: fraction of torso px much lighter than median
        Lm=np.median(L[er]); gloss=float(((L>Lm+25)&er).sum()/er.sum())
        # details: off-main components and internal ink inside reg
        det=(reg&~ndi.binary_erosion(reg,iterations=0) if False else None)
        inner=ndi.binary_erosion(reg,iterations=max(2,int(0.05*HW)))
        off=inner&(d>80)
        dl,dn=ndi.label(off); sz=ndi.sum(off,dl,range(1,dn+1)) if dn else []
        ndet=int(sum(1 for s in sz if s>0.0015*HW*HW))
        offfrac=float(off.sum()/max(1,inner.sum()))
        inkin=float((inner&ink).sum()/max(1,inner.sum()))
        res.append(dict(name=name,HW=int(HW),outline_px=round(t_out,1),outline_HW=round(t_out/HW,3),wide_HW=round(wide/HW,3),
            torsoH_HW=round(th/HW,3),HoverW=round(th/wide,3),wprof=prof,med=[int(v) for v in med],
            S=round(float(np.median(S)),3),V=round(float(np.median(V)),3),Lprof=prof_L,gloss=round(gloss,3),ndet=ndet,
            offfrac=round(offfrac,3),inkin=round(inkin,3),box=[int(xs.min()-0.6*HW),int(ys.min()-0.4*HW),int(xs.max()+0.6*HW),int(y1+1.6*HW)]))
        arr=np.asarray(vis).copy()
        e=reg&~ndi.binary_erosion(reg,iterations=3); arr[e]=(255,0,255)
        e=h&~ndi.binary_erosion(h,iterations=3); arr[e]=(0,255,0)
        vis=Image.fromarray(arr); dd=ImageDraw.Draw(vis); dd.text((tx,ty),name,fill=(255,255,0))
    vis.save(outdir+'/'+path.split('/')[-1].replace('.png','_s.jpg'))
    return res
if __name__=='__main__':
    spec=json.load(open(sys.argv[1])); out={}
    for p,items in spec.items():
        out[p]=measure(p,items,sys.argv[2])
    json.dump(out,open(sys.argv[2]+'/seed.json','w'),indent=1,default=lambda o:o.item() if hasattr(o,'item') else str(o))
