import json, sys
from PIL import Image, ImageDraw, ImageFont
T=json.load(open(sys.argv[1])); keys=sys.argv[3].split(',') if len(sys.argv)>3 else list(T)
S=0.25; C=10; W=int(1024*S); H=int(1024*S)+18
o=Image.new('RGB',(C*W,((len(keys)+C-1)//C)*H),'white'); d=ImageDraw.Draw(o)
try: F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
except: F=None
for i,k in enumerate(keys):
    x0=(i%C)*W; y0=(i//C)*H
    d.ellipse([x0+114*S,y0+182*S,x0+910*S,y0+950*S],outline=(120,120,120),width=2)
    for yy in range(300,900,100): d.line([x0,y0+yy*S,x0+W,y0+yy*S],fill=(235,235,255))
    for p in sorted(T[k]['polys'],key=lambda p:p.get('z',0)):
        f=(20,20,20) if p['fill']=='K' else tuple(p['fill'])
        d.polygon([(x0+q[0]*S,y0+q[1]*S) for q in p['pts']],fill=f)
    d.text((x0+4,y0+H-17),k,fill=(200,0,0),font=F)
o.save(sys.argv[2])
