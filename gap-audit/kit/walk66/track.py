# usage: track.py DIR x y w h [n]   head template track (NCC), prints per-frame centre; writes DIR_track.json + DIR_legs.jpg (crop follows head)
import sys,glob,json,numpy as np
from PIL import Image, ImageDraw
d=sys.argv[1]; x,y,w,h=map(int,sys.argv[2:6]); fs=sorted(glob.glob(d+'/*.png'))
if len(sys.argv)>6: fs=fs[:int(sys.argv[6])]
G=lambda f: np.asarray(Image.open(f).convert('L'),dtype=np.float32)
a=G(fs[0]); T=a[y:y+h,x:x+w]; T=(T-T.mean())/(T.std()+1e-6)
pos=[(x,y)]; R=18
for f in fs[1:]:
    b=G(f); px,py=pos[-1]; best=(-9,px,py)
    for yy in range(max(0,py-R),min(b.shape[0]-h,py+R)+1,1):
        for xx in range(max(0,px-R),min(b.shape[1]-w,px+R)+1,1):
            P=b[yy:yy+h,xx:xx+w]; s=float(((P-P.mean())/(P.std()+1e-6)*T).mean())
            if s>best[0]: best=(s,xx,yy)
    pos.append((best[1],best[2]))
    # slowly refresh template
    P=b[best[2]:best[2]+h,best[1]:best[1]+w]; P=(P-P.mean())/(P.std()+1e-6); T=0.8*T+0.2*P
cx=[p[0]+w/2 for p in pos]; cy=[p[1]+h/2 for p in pos]
json.dump({'w':w,'h':h,'cx':cx,'cy':cy},open(d+'_track.json','w'))
print('cy',' '.join('%d'%v for v in cy)); print('cx',' '.join('%d'%v for v in cx))
# leg crops: from head bottom to +5.5 head heights, width 4 heads, centred on head x
CW,CH=int(w*3.2),int(h*5.2); TW,TH=110,int(110*CH/CW); n=len(fs); cols=12
sh=Image.new('RGB',(TW*cols,TH*((n+cols-1)//cols)),'black'); dr=ImageDraw.Draw(sh)
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB'); X0=int(cx[i]-CW/2); Y0=int(cy[i]-h*0.6)
    c=im.crop((X0,Y0,X0+CW,Y0+CH)).resize((TW,TH)); xx,yy=(i%cols)*TW,(i//cols)*TH; sh.paste(c,(xx,yy)); dr.text((xx+2,yy+2),str(i),fill='yellow')
sh.save(d+'_legs.jpg',quality=85)
