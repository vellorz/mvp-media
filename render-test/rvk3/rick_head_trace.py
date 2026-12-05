import bpy, sys, json, numpy as np, collections
a=sys.argv[sys.argv.index('--')+1:]
png,sx,sy,tol,out=a[0],int(a[1]),int(a[2]),float(a[3]),a[4]
im=bpy.data.images.load(png); W,H=im.size
px=np.array(im.pixels[:],dtype=np.float32).reshape(H,W,4)[::-1,:,:3]*255  # top-down rows
seed=px[sy,sx]; print('seed colour',seed)
d=np.abs(px-seed).sum(axis=2)
ok=d<tol
mask=np.zeros((H,W),bool); q=collections.deque([(sy,sx)]); mask[sy,sx]=True
while q:
    y,x=q.popleft()
    for ny,nx in((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
        if 0<=ny<H and 0<=nx<W and ok[ny,nx] and not mask[ny,nx]:
            mask[ny,nx]=True; q.append((ny,nx))
ys=np.where(mask.any(axis=1))[0]; y0,y1=ys.min(),ys.max()
rows=[]
for y in range(y0,y1+1):
    xs=np.where(mask[y])[0]; rows.append((int(y),int(xs.min()),int(xs.max())))
area=int(mask.sum()); print('area',area,'rows',y0,y1)
hh=y1-y0+1; wmax=max(r[2]-r[1]+1 for r in rows); wy=[r for r in rows if r[2]-r[1]+1==wmax][0][0]
print('inner H/W',hh/wmax,'widest at',(wy-y0)/hh)
prof=[]
for f in [0.05,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,0.95]:
    r=rows[min(len(rows)-1,int(f*hh))]; prof.append((f,(r[2]-r[1]+1)/wmax,((r[1]+r[2])/2-(rows[int(.5*hh)][1]+rows[int(.5*hh)][2])/2)/wmax))
print('profile (frac height, width/maxw, centre offset/maxw)'); [print(' %.2f %.3f %+.3f'%p) for p in prof]
json.dump({'rows':rows,'hh':hh,'wmax':wmax},open(out,'w'))
# overlay
o=px.copy()/255
for y,l,r in rows: o[y,l]=[1,0,0]; o[y,r]=[1,0,0]
b=np.concatenate([o[::-1],np.ones((H,W,1),np.float32)],axis=2)
im2=bpy.data.images.new('ov',W,H); im2.pixels=b.ravel().tolist(); im2.filepath_raw=out+'.png'; im2.file_format='PNG'; im2.save()

