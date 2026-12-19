# grab full-res frame for scan face k (+dt seconds) and save a gridded crop around the character for ROI picking
import json, sys, os, subprocess, glob
from PIL import Image, ImageDraw
rows=json.load(open('/root/cc/faces/faces.json')); V={os.path.basename(v)[:2]:v for v in glob.glob('/mnt/project-files/modern-vista-social/research/rick-style-spec/videos/*.mp4')}
k=int(sys.argv[1]); dt=float(sys.argv[2]) if len(sys.argv)>2 else 0
r=rows[k]; vid=r['f'].split('/')[-2]; n=int(os.path.basename(r['f'])[:4]); t=(n-1)/3+1/6+dt
fr=f'/root/cc/chars/fr/{vid}_{n}{"_%+.2f"%dt if dt else ""}.png'
if not os.path.exists(fr): subprocess.run(f'ffmpeg -loglevel error -y -ss {t:.3f} -i {V[vid]} -frames:v 1 {fr}',shell=True)
im=Image.open(fr).convert('RGB'); d=ImageDraw.Draw(im)
x,y,w,h=[2*v for v in (r['x'],r['y'],r['w'],r['h'])]
box=(max(0,x-int(0.9*w)),max(0,y-int(0.5*h)),min(1080,x+int(1.9*w)),min(1920,y+int(3.8*h)))
for X in range(0,1080,50): d.line([(X,0),(X,1920)],fill=(255,0,0) if X%250==0 else (255,170,170),width=1)
for Y in range(0,1920,50): d.line([(0,Y),(1080,Y)],fill=(255,0,0) if Y%250==0 else (255,170,170),width=1)
c=im.crop(box); print(fr, 'crop origin',box[:2],'size',c.size, 'head',(x+w//2,y+h//2),'hr',int(0.62*max(w,h)))
c.save('/root/cc/chars/g.jpg',quality=85)
