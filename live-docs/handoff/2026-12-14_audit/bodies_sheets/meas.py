import sys, json, numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image, ImageDraw

def load(p):
    return np.asarray(Image.open(p).convert('RGB')).astype(np.int16)

def ink_mask(a):
    mx=a.max(2)
    return mx<80

def heads(a):
    mn=a.min(2); mx=a.max(2)
    white=(mn>195)&((mx-mn)<35)
    white=ndi.binary_fill_holes(ndi.binary_closing(white,iterations=2))
    lab,n=ndi.label(white)
    out=[]
    H,W=white.shape
    for i,sl in enumerate(ndi.find_objects(lab),1):
        h=sl[0].stop-sl[0].start; w=sl[1].stop-sl[1].start
        if w<H*0.03 or h<H*0.03: continue
        area=(lab[sl]==i).sum()
        fill=area/(w*h)
        if not(0.62<fill<0.86 and 0.75<w/h<1.35): continue
        out.append(dict(x0=sl[1].start,x1=sl[1].stop,y0=sl[0].start,y1=sl[0].stop,fill=round(fill,2)))
    return out

def torso(a, hd, ink):
    HW=hd['x1']-hd['x0']; cx=(hd['x0']+hd['x1'])//2
    H,W=ink.shape
    non=~ink
    lab,n=ndi.label(non)
    best=None
    for dy in (0.35,0.5,0.65,0.8):
        sy=int(hd['y1']+dy*HW)
        if sy>=H: break
        l=lab[sy,cx]
        if l==0: continue
        reg=lab==l
        ys,xs=np.nonzero(reg)
        if ys.min()<hd['y1']-0.3*HW: continue  # leaked into bg
        if xs.max()-xs.min()>2.0*HW: continue
        if reg.sum()<0.15*HW*HW: continue
        best=reg;break
    if best is None: return None
    reg=ndi.binary_fill_holes(ndi.binary_closing(best,iterations=3))
    # add enclosed ink details within hull rows
    ys,xs=np.nonzero(reg)
    y0,y1=ys.min(),ys.max()
    rows=[]
    for y in range(y0,y1+1):
        r=np.nonzero(reg[y])[0]
        if len(r): rows.append((y,r.min(),r.max()))
    widths=np.array([r[2]-r[1] for r in rows])
    th=y1-y0
    wi=widths.max(); wy=rows[int(widths.argmax())][0]
    chest=widths[int(len(widths)*0.25)]
    # leg bottom: ink below torso within band
    band=ink[y1:, max(0,cx-HW):min(W,cx+HW)]
    # follow ink connected to torso outline downward
    il,_=ndi.label(ink)
    seeds=set(il[y1+2, max(0,cx-HW):min(W,cx+HW)].tolist())-{0}
    foot=None
    for s in seeds:
        yy=np.nonzero((il==s)[y1:, max(0,cx-HW):min(W,cx+HW)].any(1))[0]
        if len(yy):
            # contiguous run from top
            run=yy[0]; 
            for k in yy:
                if k-run>3: break
                run=k
            foot=max(foot or 0,y1+run)
    # colour stats over eroded torso
    er=ndi.binary_erosion(reg,iterations=max(2,HW//25))&~ink
    px=a[er]
    hsv=cv2.cvtColor(a.astype(np.uint8)[None] if False else a.astype(np.uint8),cv2.COLOR_RGB2HSV)[er]
    med=np.median(px,0).tolist()
    sat=float(np.median(hsv[:,1]))/255; val=float(np.median(hsv[:,2]))/255
    # shading: L across mid row band, left 20% vs right 20%
    ym=(y0+y1)//2; band_rows=reg[ym-5:ym+5]
    L=cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_RGB2LAB)[...,0].astype(float)
    xs_=np.nonzero(reg[ym])[0]; xl,xr=xs_.min(),xs_.max(); ww=xr-xl
    def mL(f0,f1):
        m=np.zeros_like(reg); m[ym-int(.15*th):ym+int(.15*th), int(xl+f0*ww):int(xl+f1*ww)]=1
        m&=er
        return float(np.median(L[m])) if m.sum()>10 else None
    prof=[mL(i/10,(i+1)/10) for i in range(10)]
    # details: components of pixels far from median colour inside er
    d=np.abs(a.astype(float)-np.array(med)).sum(2)
    det=er&(d>90)
    dl,dn=ndi.label(det)
    sizes=ndi.sum(det,dl,range(1,dn+1)) if dn else []
    ndet=int(sum(1 for s in sizes if s>0.002*HW*HW))
    detfrac=float(det.sum()/max(1,er.sum()))
    return dict(HW=int(HW),torsoTop=int(y0),torsoBot=int(y1),torsoH=int(th),wide=int(wi),chest=int(chest),foot=foot,
        wide_HW=round(wi/HW,3),chest_HW=round(chest/HW,3),torsoH_HW=round(th/HW,3),HW_over_wide=None,
        leg_HW=round((foot-y1)/HW,3) if foot else None, med=[int(v) for v in med],sat=round(sat,3),val=round(val,3),
        Lprof=[round(p,1) if p else None for p in prof], ndet=ndet, detfrac=round(detfrac,3),
        hy0=int(hd['y0']),hy1=int(hd['y1']),hx0=int(hd['x0']),hx1=int(hd['x1']),rows=rows[::max(1,len(rows)//40)]), reg

if __name__=='__main__':
    res={}
    for p in sys.argv[2:]:
        a=load(p); ink=ink_mask(a)
        hs=heads(a)
        vis=Image.fromarray(a.astype(np.uint8)); d=ImageDraw.Draw(vis)
        out=[]
        for k,hd in enumerate(hs):
            r=torso(a,hd,ink)
            d.rectangle([hd['x0'],hd['y0'],hd['x1'],hd['y1']],outline=(0,255,0),width=3)
            if r is None: continue
            m,reg=r
            ys,xs=np.nonzero(reg)
            edge=reg&~ndi.binary_erosion(reg,iterations=3)
            arr=np.asarray(vis).copy(); arr[edge]=(255,0,255); vis=Image.fromarray(arr); d=ImageDraw.Draw(vis)
            if m['foot']: d.line([(m['hx0'],m['foot']),(m['hx1'],m['foot'])],fill=(0,255,255),width=4)
            d.text((hd['x0'],hd['y0']-14),str(k),fill=(255,255,0))
            m['k']=k; out.append(m)
        res[p]=out
        vis.thumbnail((540,960)); vis.save(sys.argv[1]+'/'+p.split('/')[-1].replace('.png','_m.jpg').replace('.jpg','_m.jpg') if not p.endswith('.png') else sys.argv[1]+'/'+p.split('/')[-1].replace('.png','_m.jpg'))
    json.dump(res,open(sys.argv[1]+"/meas.json","w"),indent=0,default=lambda o: o.item() if hasattr(o,"item") else str(o))
