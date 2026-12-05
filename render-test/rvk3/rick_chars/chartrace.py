# Trace a Rick character from one frame: ink-bounded colour regions containing the given seeds, plus every region they enclose,
# plus the ink around them. Output: RGBA cut-out preview + vector polys (frame px) per part.
import sys, json, numpy as np, cv2
from scipy import ndimage
def detext(B):
    # Rick's burned-in subtitle words: white glyphs with a black rim, several on one baseline -> inpaint them away
    L=B.mean(2); sat=B.max(2).astype(int)-B.min(2)
    w=(L>222)&(sat<30); lab,n=ndimage.label(w); C=[]
    for i,sl in enumerate(ndimage.find_objects(lab)):
        h=sl[0].stop-sl[0].start; ww=sl[1].stop-sl[1].start
        if 22<=h<=90 and 6<=ww<=90:
            ring=ndimage.binary_dilation(lab[sl]==i+1,iterations=5)&~(lab[sl]==i+1)
            sub=L[sl]
            if (sub[ring]<70).mean()>0.6: C.append((i+1,(sl[0].start+sl[0].stop)/2))
    M=np.zeros(L.shape,bool)
    for k,cy in C:
        if sum(1 for _,c2 in C if abs(c2-cy)<30)>=3: M|=lab==k
    M=ndimage.binary_dilation(M,iterations=13)
    detext.mask=M
    return cv2.inpaint(B,M.astype(np.uint8)*255,7,cv2.INPAINT_TELEA) if M.any() else B
def trace(frame, seeds, inkL=85, grow=None):
    F=detext(cv2.imread(frame))[:,:,::-1].astype(int); L=F.mean(2); sat=F.max(2)-F.min(2)
    ink=(L<inkL)&(sat<70)
    lab,n=ndimage.label(~ink)
    parts={}; U=np.zeros(L.shape,bool)
    for name,(x,y) in seeds.items():
        k=lab[y,x]
        if k==0: print('seed on ink',name); continue
        m=lab==k; parts[name]=m; U|=m
    seedcol=[np.median(F[m],0) for m in parts.values()]
    sizes=ndimage.sum(np.ones_like(L),lab,range(n+1))
    for _ in range(4):
        near=ndimage.binary_dilation(U,iterations=16)&~U&~ink
        ks=np.unique(lab[near]); added=False
        for k in ks:
            if k==0: continue
            m=lab==k
            if m[0].any() or m[-1].any() or m[:,0].any() or m[:,-1].any(): continue
            if sizes[k]>2.5*max(p.sum() for p in parts.values()): continue
            mc=np.median(F[m],0)
            if min(np.abs(mc-sc_).max() for sc_ in seedcol)<26: U|=m; added=True
        if not added: break
    # close over thin ink lines between parts, fill holes = enclosed details (buttons, bowtie dots, plaid)
    Uc=ndimage.binary_closing(U|(ink&ndimage.binary_dilation(U,iterations=14)),iterations=3)
    Uf=ndimage.binary_fill_holes(Uc)
    # ink belonging to the character = ink within 14 px of a part, inside the filled outline
    inkc=ink&ndimage.binary_dilation(U,iterations=14)
    full=(Uf|inkc)
    full=ndimage.binary_fill_holes(full)
    return F,full,parts,ink

def polys_of(m,tx,eps=1.0,minA=30):
    cs,_=cv2.findContours(m.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); P=[]
    for c in cs:
        if cv2.contourArea(c)<minA: continue
        c=cv2.approxPolyDP(c,eps,True)[:,0]
        if len(c)>=3: P.append([tx(*p) for p in c])
    return P
def vector(c):
    F,full,parts,ink=trace(c['frame'],{k:tuple(v) for k,v in c['seeds'].items()},c.get('inkL',70))
    head=parts['head']; head=ndimage.binary_fill_holes(head)
    rows=np.nonzero(head.any(1))[0]; widths=head.sum(1); Wd=int(widths.max()); hy0,chin=rows[0],rows[-1]
    r_w=int(np.argmax(widths)); cols=np.nonzero(head[r_w])[0]; hcx=(cols[0]+cols[-1])/2
    sc=(796*0.932)/Wd
    def th(px,py): return [round(512+(px-hcx)*sc,1), round(950-(chin+Wd*0.034-py)*sc,1)]
    lab,n=ndimage.label(full&~ink); top=[]; fh=[]; tor=[]
    Hh=chin-hy0; neck=chin+int(0.02*Hh)
    for i,sl in enumerate(ndimage.find_objects(lab)):
        m=lab==i+1; a=m.sum()
        if a<40: continue
        ys,xs=np.nonzero(m); cy=ys.mean(); col=np.median(F[m],0).astype(int).tolist()
        sat=max(col)-min(col); L=sum(col)/3
        if (m&head).sum()>0.8*a:
            if m.sum()>0.5*head.sum(): continue          # the skin itself
            if sat>35 and L<200: fh.append((col,m))       # coloured shape on the face = facial hair
            continue
        if cy<hy0+0.45*Hh: top.append((col,m))
        elif cy>chin-0.05*Hh: tor.append((col,m))
    out=dict(id=c['id'],src=c['frame'].split('/')[-1],head_w_px=Wd)
    def layer(items,tx,inkw,base=False):
        if not items: return []
        U=np.zeros(full.shape,bool)
        for _,m in items: U|=m
        sil=ndimage.binary_dilation(U,iterations=inkw)&full
        P=[dict(fill='K',pts=p) for p in polys_of(sil,tx)]
        items=sorted(items,key=lambda cm:-cm[1].sum())
        if base:
            dom=items[0][0]; B=ndimage.binary_fill_holes(ndimage.binary_closing(U,iterations=inkw*2))&ndimage.binary_erosion(sil,iterations=inkw)
            P+=[dict(fill=dom,pts=p) for p in polys_of(B,tx)]
            items=[cm for cm in items if not (sum(cm[0])/3>222 and max(cm[0])-min(cm[0])<22 and cm[1].sum()<0.08*U.sum())]
        for col,m in items: P+= [dict(fill=col,pts=p) for p in polys_of(m,tx)]
        return P
    iw=max(3,int(Wd*0.022))
    out['top']=layer(top,th,iw); out['fh']=layer(fh,th,iw)
    if tor:
        U=np.zeros(full.shape,bool)
        for _,m in tor: U|=m
        ys,xs=np.nonzero(U); bx0,bx1,by0,by1=xs.min(),xs.max(),ys.min(),ys.max()
        def tt(px,py): return [round((px-bx0)/(bx1-bx0),4), round((py-by0)/(by1-by0),4)]
        out['torso']=layer(tor,tt,iw,base=True); out['torso_box_px']=[int(bx0),int(by0),int(bx1),int(by1)]
    return out,F,full
if __name__=='__main__':
    cfg=json.load(open(sys.argv[1])); R={}
    for c in cfg:
        o,F,full=vector(c); R[c['id']]=o
        ys,xs=np.nonzero(full); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
        rgba=np.dstack([F,full*255]).astype(np.uint8)[y0:y1,x0:x1]
        cv2.imwrite(f"/root/cc/chars/cut_{c['id']}.png",cv2.cvtColor(rgba,cv2.COLOR_RGBA2BGRA))
        print(c['id'],len(o['top']),len(o['fh']),len(o.get('torso',[])))
    json.dump(R,open(sys.argv[2],'w'))
