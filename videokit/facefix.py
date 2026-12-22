"""facefix.py: takes the pale streak out of the drawn faces. The kit cards carry a slanted hair-shine streak that also crosses open mouths and brows
(invisible in small previews, clear at 1080x1920). clean(path) -> path of a repaired copy in cards/clean (made once); a streak = thin straight dark patch closed in by ink"""
import os, numpy as np; from PIL import Image; from scipy import ndimage as nd
H = os.path.dirname(os.path.abspath(__file__)) + '/cards/clean'; os.makedirs(H, exist_ok=True)


def clean(p):
    q = f'{H}/{os.path.basename(os.path.dirname(os.path.dirname(p)))}__{os.path.basename(p)}'
    if os.path.exists(q) and os.path.getmtime(q) > os.path.getmtime(p): return q
    a = np.asarray(Image.open(p).convert('RGBA')).copy(); x = a[..., :3].astype(int); op = a[..., 3] > 200; ink = op & (np.abs(x - (46, 27, 37)).max(2) < 22); mid = op & ~ink & (x.max(2) < 160); L, n = nd.label(mid); hit = 0; blk = op & (x.max(2) < 30) & ~ink; a[blk, :3] = (46, 27, 37); ink |= blk
    for i, s in enumerate(nd.find_objects(L), 1):
        m = L[s] == i; k = m.sum()
        if k < 40 or k > 9000: continue
        yy, xx = np.nonzero(m); e = np.sqrt(np.maximum(np.linalg.eigvalsh(np.cov(np.stack([xx, yy]).astype(float))), 0))
        if e[0] * 3.46 > 24 or e[1] < 1.6 * e[0]: continue                      # not thin: moustache, pupil, tongue
        t = tuple(slice(max(0, c.start - 3), c.stop + 3) for c in s); M = L[t] == i; ring = nd.binary_dilation(M, iterations=3) & ~nd.binary_dilation(M, iterations=1) & op[t]
        if ink[t][ring].mean() < .62: continue
        r = nd.binary_dilation(M, iterations=2) & (x[t].max(2) < 160); col = np.median(x[t][ring & ink[t]], axis=0); a[t][r, :3] = col; hit += 1
    t = f'{q}.{os.getpid()}.png'; Image.fromarray(a).save(t); os.replace(t, q); return q


# the bottom edge of the drawn bodies carries two leftover leg stubs that flicker beside the legs when a body sways; the edge becomes one clean round line (from the final render tools, hem_clean.py)
def hemfix(a):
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


def hem(p):
    q = f'{H}/hem_{os.path.basename(os.path.dirname(os.path.dirname(p)))}__{os.path.basename(p)}'
    if os.path.exists(q) and os.path.getmtime(q) > os.path.getmtime(p): return q
    a = np.asarray(Image.open(p).convert('RGBA')).astype(np.float64) / 255
    try: b, w, i = hemfix(a)
    except Exception as e: print('HEM FAIL', p, repr(e), flush=True); return p
    t = f'{q}.{os.getpid()}.png'; Image.fromarray((b.clip(0, 1) * 255 + .5).astype(np.uint8)).save(t); os.replace(t, q); return q


if __name__ == '__main__':
    import sys
    for p in sys.argv[1:]: print(clean(p))
