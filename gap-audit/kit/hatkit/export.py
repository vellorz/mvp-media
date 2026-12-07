# export every kit hat as a separate RGBA card (own plane on the head pivot, so it can carry follow-through like Rick's hats)
# meta: w_D,h_D = card size in head-disc diameters; cx_D,cy_D = card centre relative to the disc centre (y up = +)
import sys, json; sys.path.insert(0,'/root/g61/hat/kit'); import hats
from PIL import Image
D=400; OUT='/root/g61/hat/cards'; meta={}
for n,fn in hats.HATS.items():
    c=hats.Cv(D=D,x0=-1.05,x1=1.05,y0=-1.40,y1=0.65); c.sc,c.dy=hats.FIT.get(n,(1,0)); fn(c); im=c.out()
    bb=im.split()[3].point(lambda v:255 if v>8 else 0).getbbox(); pad=6; bb=(max(0,bb[0]-pad),max(0,bb[1]-pad),min(im.size[0],bb[2]+pad),min(im.size[1],bb[3]+pad))
    im.crop(bb).save(f'{OUT}/{n}.png')
    x0,y0=c.x0+bb[0]/D, c.y0+bb[1]/D; x1,y1=c.x0+bb[2]/D, c.y0+bb[3]/D
    meta[n]=dict(w_D=round(x1-x0,4),h_D=round(y1-y0,4),cx_D=round((x0+x1)/2,4),cy_D=round(-(y0+y1)/2,4))
# cowboy (G70 hat_v2: card spans 1.80 D, image aspect 2.786, brim 0.15 D under the head top -> centre +0.5 D)
import shutil; shutil.copy('/root/g61/hat/hat_v2.png',f'{OUT}/cowboy.png'); meta['cowboy']=dict(w_D=1.80,h_D=round(1.80/2.786,4),cx_D=0.0,cy_D=0.5)
json.dump(meta,open(f'{OUT}/hats_meta.json','w'),indent=1); print(len(meta)); print(meta['police'],meta['tophat'])
