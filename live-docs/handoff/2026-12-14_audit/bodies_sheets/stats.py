import sys,json,numpy as np,cv2
sys.path.insert(0,'/tmp/audit_bodies'); 
exec(open('/tmp/audit_bodies/landmarks.py').read())
from PIL import Image
rows=[]
cache={}
for (n,f,cb,hx0,hx1,tx0,tx1,top,hem,foot,g,role) in R:
    if f not in cache: cache[f]=np.asarray(Image.open(f).convert('RGB'))
    a=cache[f]; H,W,_=a.shape
    cx0,cx1,cy0,cy1=cb; cw=(cx1-cx0)*W; ch=(cy1-cy0)*H
    X=lambda p: cx0*W+p/100*cw; Y=lambda p: cy0*H+p/100*ch
    HW=(hx1-hx0)/100*cw; wide=(tx1-tx0)/100*cw; th=(hem-top)/100*ch
    legs=(foot-hem)/100*ch if foot else None
    # inner box
    bx0,bx1=X(tx0+0.2*(tx1-tx0)),X(tx1-0.2*(tx1-tx0)); by0,by1=Y(top+0.2*(hem-top)),Y(hem-0.2*(hem-top))
    p=a[int(by0):int(by1),int(bx0):int(bx1)].reshape(-1,3)
    hsv=cv2.cvtColor(p[None].astype(np.uint8),cv2.COLOR_RGB2HSV)[0]
    lab=cv2.cvtColor(p[None].astype(np.uint8),cv2.COLOR_RGB2LAB)[0].astype(float)
    # main colour = median; detail fraction = px with deltaE>25 from median lab
    med=np.median(lab,0); dE=np.sqrt(((lab-med)**2).sum(1))
    detfrac=float((dE>25).mean())
    S=float(np.median(hsv[:,1]))/255; V=float(np.median(hsv[:,2]))/255
    # chroma
    C=float(np.median(np.sqrt((lab[:,1]-128)**2+(lab[:,2]-128)**2)))
    # horizontal L profile across full torso width at 45% height, 7 bins, main-colour px only
    yy0,yy1=int(Y(top+0.35*(hem-top))),int(Y(top+0.55*(hem-top)))
    xs=np.linspace(X(tx0+0.03*(tx1-tx0)),X(tx1-0.03*(tx1-tx0)),8)
    prof=[]
    for i in range(7):
        q=a[yy0:yy1,int(xs[i]):int(xs[i+1])].reshape(-1,3)
        ql=cv2.cvtColor(q[None].astype(np.uint8),cv2.COLOR_RGB2LAB)[0].astype(float)
        d=np.sqrt(((ql-med)**2).sum(1)); 
        m=(d<40)|(ql[:,0]>med[0]+10)  # keep main colour & highlights, drop ink/details
        prof.append(round(float(np.median(ql[m][:,0]))*100/255,1) if m.sum()>10 else None)
    # vertical L profile (top->bottom) through centre
    vprof=[]
    ys=np.linspace(Y(top+0.05*(hem-top)),Y(hem-0.05*(hem-top)),6)
    xc0,xc1=int(X(tx0+0.35*(tx1-tx0))),int(X(tx1-0.35*(tx1-tx0)))
    for i in range(5):
        q=a[int(ys[i]):int(ys[i+1]),xc0:xc1].reshape(-1,3)
        ql=cv2.cvtColor(q[None].astype(np.uint8),cv2.COLOR_RGB2LAB)[0].astype(float)
        d=np.sqrt(((ql-med)**2).sum(1)); m=d<40
        vprof.append(round(float(np.median(ql[m][:,0]))*100/255,1) if m.sum()>10 else None)
    # edge density inside inner box (Canny) = detail/texture proxy, per HW^2 normalised
    gray=cv2.cvtColor(a[int(by0):int(by1),int(bx0):int(bx1)],cv2.COLOR_RGB2GRAY)
    s=300/HW; g2=cv2.resize(gray,None,fx=s,fy=s)
    e=cv2.Canny(g2,40,120); edens=float((e>0).mean())
    # fine texture: std of L after removing low-freq (gauss 15) on main-colour px
    Lc=cv2.cvtColor(cv2.resize(a[int(by0):int(by1),int(bx0):int(bx1)],None,fx=s,fy=s),cv2.COLOR_RGB2LAB)[...,0].astype(float)
    hp=Lc-cv2.GaussianBlur(Lc,(0,0),6); tex=float(np.median(np.abs(hp)))
    rows.append(dict(name=n,g=g,role=role,HW=round(HW),wide=round(wide/HW,2),tH=round(th/HW,2),HoW=round(th/wide,2),
        legs=round(legs/HW,2) if legs else None,S=round(S,2),V=round(V,2),C=round(C,1),medRGB=[int(v) for v in cv2.cvtColor(np.uint8([[med]]),cv2.COLOR_LAB2RGB)[0,0]],
        detfrac=round(detfrac,2),edens=round(edens,3),tex=round(tex,2),hprof=prof,vprof=vprof))
json.dump(rows,open('/tmp/audit_bodies/stats.json','w'),indent=1)
for r in rows: print(r['g'],r['name'].ljust(13),r['HW'],r['wide'],r['tH'],r['HoW'],r['legs'],'S',r['S'],'V',r['V'],'C',r['C'],r['medRGB'],'det',r['detfrac'],'ed',r['edens'],'tx',r['tex'],r['hprof'],r['vprof'])
import statistics as st
for g in 'RO':
    sel=[r for r in rows if r['g']==g]
    def md(k): 
        v=[r[k] for r in sel if r[k] is not None]; return (round(st.median(v),2), round(np.percentile(v,25),2), round(np.percentile(v,75),2), len(v))
    print(g,{k:md(k) for k in ['wide','tH','HoW','legs','S','V','C','detfrac','edens','tex']})
