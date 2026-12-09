import json,sys
from PIL import Image,ImageDraw
S=json.load(open('seeds.json')); WN=json.load(open('win.json')) if __import__('os').path.exists('win.json') else {}
keys=list(S)[int(sys.argv[1]):int(sys.argv[2])]; tiles=[]
for k in keys:
    f=k.split(':')[0]; a=Image.open('rk/%s.png'%f).convert('RGB'); W,H=a.size
    hw,hh=WN.get(k,[0.22,0.16]); x0=max(0,int((S[k][0]-hw)*W)); x1=min(W,int((S[k][0]+hw)*W)); y0=max(0,int((S[k][1]-hh)*H)); y1=min(H,int((S[k][1]+hh)*H))
    c=a.crop((x0,y0,x1,y1)); c=c.resize((int(c.width*340/c.height),340)); d=ImageDraw.Draw(c)
    for i in range(1,10):
        col=(0,255,0) if i!=5 else (255,0,0)
        d.line([(i*c.width/10,0),(i*c.width/10,340)],fill=col); d.line([(0,i*34),(c.width,i*34)],fill=col)
    d.rectangle([0,0,c.width,12],fill='black'); d.text((2,0),k,fill='yellow'); tiles.append(c)
Sh=Image.new('RGB',(sum(t.width+6 for t in tiles),340),'white'); x=0
for t in tiles: Sh.paste(t,(x,0)); x+=t.width+6
Sh.save(sys.argv[3],quality=88); print(Sh.size)
