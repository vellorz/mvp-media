# squash.py DIR : uses DIR_headphys.json face (mustache) track; measures per frame the cream head disc:
# width W at eye level, chin (mustache->disc bottom), brim (mustache->hat underside), so head squash/stretch and hat sink read directly.
import sys,json,numpy as np
from PIL import Image
d=sys.argv[1]; T=json.load(open(d+'_headphys.json'))
def cream(p): return p[0]>215 and p[1]>205 and p[2]>185 and abs(int(p[0])-int(p[1]))<30
out=[]
for t in T:
    a=np.asarray(Image.open('%s/%03d.png'%(d,t['f']+1)).convert('RGB'))
    x,y=int(t['fx']),int(t['fy']); H,W,_=a.shape
    def run(y0):
        xl=x;
        while xl>0 and (cream(a[y0,xl-1]) or not cream(a[y0,xl])) and x-xl<200: xl-=1
        xr=x
        while xr<W-1 and (cream(a[y0,xr+1]) or not cream(a[y0,xr])) and xr-x<200: xr+=1
        return xl,xr
    # width at eye level (35 px above mustache centre at this scale); start from a cream pixel
    ye=y-30; xs=[i for i in range(x-40,x+40) if cream(a[ye,i])]
    if xs:
        xc=xs[len(xs)//2]; xl=xc
        while xl>0 and cream(a[ye,xl-1]): xl-=1
        xr=xc
        while xr<W-1 and cream(a[ye,xr+1]): xr+=1
        wid=xr-xl
    else: wid=0
    # chin: go down from below the mustache
    yy=y+12
    while yy<H-1 and not cream(a[yy,x]) and yy<y+30: yy+=1
    while yy<H-1 and cream(a[yy,x]): yy+=1
    chin=yy-y
    # brim: go up from the eyes
    yy=y-30
    while yy>0 and not cream(a[yy,x]) and yy>y-60: yy-=1
    while yy>0 and cream(a[yy,x]): yy-=1
    brim=y-yy
    out.append((t['f'],wid,chin,brim))
for f,w,c,b in out: print('%2d width %3d chin %3d brim %3d  height(brim->chin) %3d  w/h %.2f'%(f,w,c,b,b+c,w/max(1,b+c)))
json.dump(out,open(d+'_squash.json','w'))
