import sys
from PIL import Image, ImageDraw, ImageFont
H=260; names=sys.argv[2:]; out=sys.argv[1]
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20)
rows=[]
for n in names:
    ims=[Image.open(p).convert('RGB') for p in ('/home/user/c16/hats/rkc/%s.png'%n,'/home/user/c16/hats/per/%s_front.png'%n,'/home/user/c16/hats/per/%s_q.png'%n)]
    rows.append((n,[i.resize((int(i.width*H/i.height),H)) for i in ims]))
W=max(sum(i.width for i in r[1])+30 for r in rows)
S=Image.new('RGB',(W,len(rows)*(H+30)),'white'); d=ImageDraw.Draw(S); y=0
for n,ims in rows:
    d.text((8,y+3),n+'   (Rick | ours front | ours 3/4)',fill='black',font=f); x=8
    for i in ims: S.paste(i,(x,y+28)); x+=i.width+6
    y+=H+30
S.save(out,quality=88)
