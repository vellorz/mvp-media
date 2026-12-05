# scan all Rick videos at 3 fps for faces: head blob -> square crop + 48x48 ink-feature descriptor
import glob, json, os, subprocess, numpy as np, sys
from PIL import Image
from scipy import ndimage
V=sorted(glob.glob('/mnt/project-files/modern-vista-social/research/rick-style-spec/videos/*.mp4'))
O='/root/cc/faces'; os.makedirs(O+'/fr',exist_ok=True); os.makedirs(O+'/crop',exist_ok=True)
rows=[]
for v in V:
    vid=os.path.basename(v)[:2]; d=f'{O}/fr/{vid}'
    if not os.path.isdir(d):
        os.makedirs(d); subprocess.run(f'ffmpeg -loglevel error -i {v} -vf fps=3,scale=540:960 {d}/%04d.jpg',shell=True)
    for f in sorted(glob.glob(d+'/*.jpg')):
        a=np.asarray(Image.open(f).convert('RGB')).astype(int); mn=a.min(2); mx=a.max(2)
        m=(mn>195)&(mx-mn<45); m=ndimage.binary_opening(m,iterations=2)
        lab,n=ndimage.label(m)
        for i,sl in enumerate(ndimage.find_objects(lab)):
            h=sl[0].stop-sl[0].start; w=sl[1].stop-sl[1].start
            if not (55<w<360 and 0.7<h/w<1.4): continue
            reg=ndimage.binary_fill_holes(lab[sl]==i+1); area=reg.sum()
            if area<0.62*np.pi*(w/2)*(h/2): continue
            sub=a[sl]; L=sub.mean(2); ink=(L<110)&reg
            fr_=ink.mean()
            if fr_<0.015 or fr_>0.25: continue     # blank back-of-head or not a face
            d48=np.asarray(Image.fromarray((ink*255).astype(np.uint8)).resize((48,48)))>60
            k=len(rows); y0,x0=sl[0].start,sl[1].start
            Image.fromarray(a[max(0,y0-8):y0+h+8,max(0,x0-8):x0+w+8].astype(np.uint8)).resize((160,160)).save(f'{O}/crop/{k:05d}.jpg',quality=88)
            rows.append(dict(k=k,f=f,x=int(x0),y=int(y0),w=int(w),h=int(h),d=np.packbits(d48).tolist()))
    print(vid,len(rows),flush=True)
json.dump(rows,open(O+'/faces.json','w'))
print('DONE',len(rows))
