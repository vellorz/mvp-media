import json,sys
from PIL import Image,ImageDraw
spec=json.load(open(sys.argv[1])); out=sys.argv[2]
def ruled(path,box,name):
    im=Image.open(path).convert('RGB'); W,H=im.size
    x0,x1,y0,y1=box; c=im.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H)))
    s=880/c.size[1]; c=c.resize((int(c.size[0]*s),880))
    cw,ch=c.size
    can=Image.new('RGB',(cw+60,ch+40),'white'); can.paste(c,(30,20)); d=ImageDraw.Draw(can)
    for i in range(0,101):
        y=20+ch*i/100; x=30+cw*i/100
        L=10 if i%5==0 else 4
        d.line([(30-L,y),(30,y)],fill='black'); d.line([(30+cw,y),(30+cw+L,y)],fill='black')
        d.line([(x,20-L),(x,20)],fill='black'); d.line([(x,20+ch),(x,20+ch+L)],fill='black')
        if i%10==0:
            d.text((2,y-5),str(i),fill='red'); d.text((32+cw+8,y-5),str(i),fill='red')
            d.text((x-5,0),str(i),fill='blue'); d.text((x-5,ch+26),str(i),fill='blue')
            d.line([(30,y),(30+cw,y)],fill=(255,0,0),width=1); d.line([(x,20),(x,20+ch)],fill=(0,0,255),width=1)
    d.text((34,22),name,fill='yellow')
    return can
items=list(spec.items())
for i in range(0,len(items),2):
    cs=[ruled(spec_k.split('|')[0],v,spec_k) for spec_k,v in items[i:i+2]]
    W=sum(c.size[0] for c in cs)+10; sh=Image.new('RGB',(W,940),'gray'); x=0
    for c in cs: sh.paste(c,(x,0)); x+=c.size[0]+10
    sh.save(f'{out}/c{i//2:02d}.jpg',quality=90)
