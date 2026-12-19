# Rick character tracer v2: hand-set ROI polygons a little OUTSIDE the ink outline; inside each ROI the character = ink-bounded
# regions that do not touch the ROI edge (background pockets always do). Vectors only (flat median colour per region + ink).
import sys, json, numpy as np, cv2
from scipy import ndimage
sys.path.insert(0,'/root/cc/chars'); from chartrace import detext, polys_of
from skimage.segmentation import felzenszwalb
def roi_mask(shape,poly):
    m=np.zeros(shape,np.uint8); cv2.fillPoly(m,[np.array(poly,np.int32)],1); return m.astype(bool)
def run(c):
    B=cv2.imread(c['frame']); B=detext(B) if c.get('detext',True) else B; TM=getattr(detext,'mask',None) if c.get('detext',True) else None
    if TM is None: TM=np.zeros(B.shape[:2],bool)
    F=B[:,:,::-1].astype(int); L=F.mean(2); sat=F.max(2)-F.min(2)
    ink=(L<c.get('inkL',52))&(sat<c.get('inkS',60)); ink=ink|((ndimage.grey_closing(L,size=(9,9))-L>c.get('bh',45))&(L<c.get('bhL',100))); ink=ink|(ndimage.binary_closing(ink,iterations=c.get('seal',1))&(L<c.get('sealL',110)))   # seal anti-aliased gaps in the outline
    # head (skin disc) from seed
    skin=(~ink)&(L>c.get('skinL',195))&(sat<45); skin=ndimage.binary_opening(skin,iterations=2)
    hx,hy=c['head']; yy,xx=np.ogrid[:L.shape[0],:L.shape[1]]; disc=(xx-hx)**2+(yy-hy)**2<c.get('hr',260)**2
    if not skin[hy,hx]:
        ys_,xs_=np.nonzero(skin&disc); j=np.argmin((xs_-hx)**2+(ys_-hy)**2); hx,hy=int(xs_[j]),int(ys_[j])
    lab,_=ndimage.label(skin&disc); head=ndimage.binary_fill_holes(ndimage.binary_closing(lab==lab[hy,hx],iterations=3))
    rows=np.nonzero(head.any(1))[0]; widths=head.sum(1); Wd=int(widths.max()); chin=rows[-1]
    r_w=int(np.argmax(widths)); cols=np.nonzero(head[r_w])[0]; hcx=(cols[0]+cols[-1])/2; sc=(796*0.932)/Wd
    top_=rows[0]; scy=(950-182)/max(1,(chin-top_))   # anisotropic: Rick's head width -> ours, his top..chin -> our egg top..chin
    th=(lambda px,py:[round(512+(px-hcx)*sc,1), round(950-(chin-py)*scy,1)]) if c.get('aniso') else (lambda px,py:[round(512+(px-hcx)*sc,1), round(950-(chin+Wd*0.034-py)*sc,1)])
    iw=max(3,int(Wd*0.022)); out=dict(id=c['id'],src=c['frame'].split('/')[-1],head_w_px=Wd); full=np.zeros(L.shape,bool)
    for part,poly in c['roi'].items():
        R=roi_mask(L.shape,poly); edge=R&~ndimage.binary_erosion(R,iterations=2)
        edge[:3,:]=False; edge[-3:,:]=False; edge[:,:3]=False; edge[:,-3:]=False   # the frame border is not background evidence
        # colour segmentation (catches regions whose outline has gaps and flat-colour details inside one ink cell, e.g. bowtie dots)
        ys_,xs_=np.nonzero(R); y0_,y1_,x0_,x1_=ys_.min(),ys_.max()+1,xs_.min(),xs_.max()+1
        sub=cv2.bilateralFilter(B[y0_:y1_,x0_:x1_],7,40,7)[:,:,::-1]
        seg=felzenszwalb(sub,scale=c.get('fz',150),sigma=0.6,min_size=40)+1
        lab=np.zeros(L.shape,int); lab[y0_:y1_,x0_:x1_]=seg; lab[~R|ink]=0; n=lab.max()
        bad=set(np.unique(lab[edge]))|{0}
        keep=[]; badm=np.isin(lab,list(bad-{0}))&R
        # iterate: segments mostly bordered by background are background too
        cand=[k for k in range(1,n+1) if k not in bad]
        for _ in range(4):
            drop=[]
            for k in cand:
                m=lab==k; ring=ndimage.binary_dilation(m,iterations=3)&~m
                if ring.sum() and (badm[ring]).mean()>c.get('ringmax',{}).get(part,0.25): drop.append(k)
            if not drop: break
            for k in drop: badm|=lab==k
            cand=[k for k in cand if k not in drop]; bad|=set(drop)
        for k in range(1,n+1):
            if k in bad: continue
            m=lab==k; a=m.sum()
            if a<25: continue
            if np.median(L[m])<70 and not ndimage.binary_erosion(m,iterations=max(4,int(0.012*1080))).any(): continue   # thin dark = outline ink; solid dark areas (black brims, hair) stay
            if TM[m].mean()>0.3: continue   # inpainted subtitle smudge: the base fill covers it
            if part!='fh' and (m&head).sum()>0.5*a: continue        # skin / face features belong to the face traces
            if part=='fh' and not (m&head).any() and False: continue
            keep.append((np.median(F[m],0).astype(int).tolist(),m))
        ex=[tuple(p) for p in c.get('drop',[])]; keep=[k for k in keep if not any(k[1][y,x] for x,y in ex)]
        if part=='fh': keep=[k for k in keep if max(k[0])-min(k[0])>30 and sum(k[0])/3<205]
        if not keep: out[part]=[]; continue
        U=np.zeros(L.shape,bool)
        for _,m in keep: U|=m
        sil=(ndimage.binary_dilation(U,iterations=iw)&(ink|U))&R
        sil=ndimage.binary_closing(sil,iterations=2); full|=sil
        keep.sort(key=lambda cm:-cm[1].sum())
        # flat-colour palette: merge regions of near-equal colour (Rick's fills are flat; shading/AA slivers fold into their parent)
        pal=[]
        for col,m in keep:
            for P_ in pal:
                if max(abs(a-b) for a,b in zip(col,P_[0]))<c.get('pald',34): P_[1]|=m; break
            else: pal.append([col,m.copy()])
        tot=sum(P_[1].sum() for P_ in pal); keep=[]
        for col,m in pal:
            m=ndimage.binary_opening(m,iterations=1); lab2,n2=ndimage.label(m)
            for j in range(1,n2+1):
                mm=lab2==j
                if mm.sum()>=c.get('minfrac',0.002)*tot: keep.append((col,mm))
        keep.sort(key=lambda cm:-cm[1].sum())
        if part!='torso' and keep:
            UU=np.zeros(L.shape,bool)
            for _,m in keep: UU|=m
            lab3,n3=ndimage.label(ndimage.binary_dilation(UU,iterations=iw*2))
            hd=ndimage.binary_dilation(head,iterations=iw*3); ok=set(np.unique(lab3[hd&(lab3>0)]))
            keep=[(col,m) for col,m in keep if lab3[m].max() in ok]
            if keep:
                U=np.zeros(L.shape,bool)
                for _,m in keep: U|=m
                sil=ndimage.binary_closing((ndimage.binary_dilation(U,iterations=iw)&(ink|U))&R,iterations=2)
        if part=='torso':
            ys,xs=np.nonzero(U); bx0,bx1,by0,by1=xs.min(),xs.max(),ys.min(),ys.max()
            tx=lambda px,py:[round((px-bx0)/(bx1-bx0),4), round((py-by0)/(by1-by0),4)]
            out['torso_box_px']=[int(bx0),int(by0),int(bx1),int(by1)]
            Bf=ndimage.binary_fill_holes(ndimage.binary_closing(U,iterations=iw*2))&ndimage.binary_erosion(sil,iterations=max(1,iw//2))
            P=[dict(fill='K',pts=p) for p in polys_of(ndimage.binary_fill_holes(sil),tx)]+[dict(fill=keep[0][0],pts=p) for p in polys_of(Bf,tx)]
        else:
            dy_=c.get('topdy',0); tx=(lambda px,py,_t=th:[_t(px,py)[0],_t(px,py)[1]+dy_]); P=[dict(fill='K',pts=p) for p in polys_of(ndimage.binary_fill_holes(sil),tx)]
        for col,m in keep: P+=[dict(fill=col,pts=p) for p in polys_of(m,tx)]
        out[part]=P
    return out,F,full|head
if __name__=='__main__':
    cfg=json.load(open(sys.argv[1])); R={}
    for c in cfg:
        o,F,full=run(c); R[c['id']]=o
        ys,xs=np.nonzero(full); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
        cv2.imwrite(f"/root/cc/chars/cut_{c['id']}.png",cv2.cvtColor(np.dstack([F,full*255]).astype(np.uint8)[y0:y1,x0:x1],cv2.COLOR_RGBA2BGRA))
        print(c['id'],{k:len(v) for k,v in o.items() if isinstance(v,list)})
    json.dump(R,open(sys.argv[2],'w'))
