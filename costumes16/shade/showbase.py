import glob,json,sys,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as ndi
import measure as Mz
fs=sorted(glob.glob(sys.argv[1]+'/*.png')); tiles=[]
for f in fs:
    rgb=np.asarray(Image.open(f).convert('RGBA')); al=rgb[...,3]; rgb=rgb[...,:3].copy()
    L,a,b=Mz.lab(rgb); C=np.hypot(a,b); valid=al>200
    ink=(L<18)|((L<40)&(C<12)&(np.median(L[valid])>45)); ok=valid&~ink
    A,B=a[ok],b[ok]; Hh,xe,ye=np.histogram2d(A,B,bins=36,range=[[-90,90],[-90,90]]); i,j=np.unravel_index(Hh.argmax(),Hh.shape)
    a0,b0=(xe[i]+xe[i+1])/2,(ye[j]+ye[j+1])/2; base=ok&(np.hypot(a-a0,b-b0)<26)
    o=rgb.copy(); o[~base]=(o[~base]*0.25).astype(np.uint8)
    t=Image.fromarray(np.concatenate([rgb,o],1)); t=t.resize((int(t.width*220/t.height),220)); ImageDraw.Draw(t).text((2,2),f.split('/')[-1][:14],fill=(255,255,0)); tiles.append(t)
cols=int(sys.argv[3]) if len(sys.argv)>3 else 6; rows=(len(tiles)+cols-1)//cols; tw=max(t.width for t in tiles)
S=Image.new('RGB',(cols*(tw+4),rows*224),'white')
for n,t in enumerate(tiles): S.paste(t,((n%cols)*(tw+4),(n//cols)*224))
S.save(sys.argv[2],quality=85)
