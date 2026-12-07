import json,sys
from PIL import Image,ImageDraw
R=json.load(open(sys.argv[1])); keys=list(R)[int(sys.argv[2]):int(sys.argv[3])]
TH=360; tiles=[]
for k in keys:
    f,_=k.split(':'); a=Image.open('rk/%s.png'%f).convert('RGB'); W,H=a.size
    x0,y0,x1,y1=R[k]; c=a.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H)))
    c=c.resize((max(1,int(c.width*TH/c.height)),TH)); d=ImageDraw.Draw(c)
    for i in range(1,10):
        d.line([(i*c.width/10,0),(i*c.width/10,TH)],fill=(0,255,0)); d.line([(0,i*TH/10),(c.width,i*TH/10)],fill=(0,255,0))
    d.rectangle([0,0,c.width,14],fill='black'); d.text((2,1),k,fill='yellow'); tiles.append(c)
S=Image.new('RGB',(sum(t.width+8 for t in tiles),TH),'white'); x=0
for t in tiles: S.paste(t,(x,0)); x+=t.width+8
S.save(sys.argv[4],quality=88); print(S.size)
