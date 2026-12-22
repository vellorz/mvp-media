"""hem_clean.py: removes the two leftover leg stubs from the bottom edge of every body card (*_btop*).
The legs stay planted while the body sways, so the stubs slid out beside the legs for a few frames
(owner, 22 Dec 20:47Z: the sockets of the legs show and vanish). The edge becomes one clean round line.
Changes only packed images; no pose, key, mesh or material is touched.  Safe to run twice.
  python3.11 hem_clean.py --check IN.blend
  python3.11 hem_clean.py IN.blend OUT.blend        (or import and call run() with a file open)"""
import bpy,sys,numpy as np
MARK='hem_clean'
def clean(a):
    """a = H x W x 4 float, row 0 on top. Returns the repaired copy and the largest change in px."""
    H,W=a.shape[:2];al=a[...,3]>.5
    rows=np.where(al.any(1))[0];bot0=rows.max();h=bot0-rows.min()
    band=al[int(bot0-h*.45):int(bot0-h*.3)];cols=np.where(band.any(0))[0];x0,x1=cols.min(),cols.max();cx=(x0+x1)/2;hw=(x1-x0)/2
    outer=np.full(W,-1.)
    for x in range(x0,x1+1):
        r=np.where(al[:,x])[0]
        if len(r):outer[x]=r.max()+1
    lum=a[...,:3].max(-1);U0,U1=.47,.64
    ink=np.median(a[int(bot0-6):int(bot0-2),int(cx-hw*.1):int(cx+hw*.1),:3].reshape(-1,3),0);inkl=ink.max()
    dark=(np.abs(a[...,:3]-ink).max(-1)<.10)&al
    ends=[];tn=[]
    for s in(-1,1):
        xs=np.arange(int(cx+s*hw*U0),int(cx+s*hw*U1),s);ys=outer[xs]
        p=np.polyfit(xs-xs[0],ys,2);ends.append((xs[0],p[2],p[1]))
        for x in xs:
            y=int(outer[x])-2;n=0
            while dark[y-n,x] and n<h*.2:n+=1
            sl=np.polyval([2*p[0],p[1]],x-xs[0]);tn.append((n+2)*np.cos(np.arctan(sl)))
    t=np.median(tn);(xa,ya,sa),(xb,yb,sb)=ends;L=xb-xa
    b=a.copy();worst=0;X=np.arange(xa,xb+1);v=(X-xa)/L
    new=(2*v**3-3*v**2+1)*ya+(v**3-2*v**2+v)*L*sa+(-2*v**3+3*v**2)*yb+(v**3-v**2)*L*sb
    slope=np.gradient(new);inner=new-t/np.cos(np.arctan(slope))
    # keep the ends joined to the old edge: ease over 6 % of the span
    for x,n,i in zip(X,new,inner):
        r0=int(outer[x])-3;k=0
        while r0-k>0 and dark[r0-k,x] and k<t*2.1:k+=1
        top=r0-k                       # last coloured row above the old line
        src=max(0,min(top-2,int(i)-1))
        if int(i)>src:                 # carry the cloth down: mirrored pattern, a seam line runs straight on
            q=np.arange(src+1,int(i)+1);m=np.clip(2*src-q,0,H-1)
            b[q,x]=a[src,x] if dark[src,x] or dark[m,x].any() else a[m,x]
        r=np.arange(max(0,int(i)),min(H,int(max(n,outer[x]))+4))
        ci=np.clip(r+1-i,0,1)[:,None];co=np.clip(n-r,0,1)
        under=b[min(int(i),src) if int(i)<=src else int(i),x,:3] if 0<=int(i)<H else ink
        b[r,x,:3]=ink*ci+under*(1-ci);b[r,x,3]=co
        worst=max(worst,abs(n-outer[x]))
    return b,worst,(xa,xb,t)
def run():
    n=0
    for im in bpy.data.images:
        if '_btop' not in im.name or im.get(MARK) or im.size[0]<50:continue
        W,H=im.size;buf=np.empty(W*H*4,np.float32);im.pixels.foreach_get(buf);a=buf.reshape(H,W,4)[::-1].astype(np.float64)
        try:b,w,i=clean(a)
        except Exception as e:print('HEM FAIL',im.name,repr(e));continue
        im.pixels.foreach_set(b[::-1].astype(np.float32).ravel());im.update();im.pack();im[MARK]=1;n+=1
        print('HEM',im.name,'edge moved up to %.0f px, line %.0f px'%(w,i[2]))
    print('HEM_CLEAN done:',n,'cards')
    return n
def check():
    """Fails when a body card that is really drawn has a bottom edge more than 2.5 px off a clean round line."""
    bad=0;n=0
    for im in bpy.data.images:
        if '_btop' not in im.name or im.size[0]<50:continue
        W,H=im.size;buf=np.empty(W*H*4,np.float32);im.pixels.foreach_get(buf)
        try:_,w,_i=clean(buf.reshape(H,W,4)[::-1].astype(np.float64))
        except Exception as e:print('HEMCHECK ERROR',im.name,repr(e));bad+=1;continue
        n+=1
        if w>2.5:bad+=1;print('HEMCHECK LEG STUBS',im.name,'%.1f px'%w)
    print('HEMCHECK','FAIL %d of %d'%(bad,n) if bad else 'PASS %d cards'%n)
    return bad
if __name__=='__main__' and '--check' in sys.argv:
    bpy.ops.wm.open_mainfile(filepath=[x for x in sys.argv if x.endswith('.blend')][0]);check()
elif __name__=='__main__':
    A=[x for x in sys.argv if x.endswith('.blend')]
    bpy.ops.wm.open_mainfile(filepath=A[0]);run();bpy.ops.wm.save_as_mainfile(filepath=A[1],compress=True)
