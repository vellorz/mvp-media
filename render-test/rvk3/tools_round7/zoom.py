import json, sys
from PIL import Image, ImageDraw, ImageFont
T=json.load(open(sys.argv[1])); keys=sys.argv[3].split(',')
S=0.5; C=4; X0,Y0,X1,Y1=200,250,850,800; W=int((X1-X0)*S); H=int((Y1-Y0)*S)+20
o=Image.new('RGB',(C*W,((len(keys)+C-1)//C)*H),'white'); d=ImageDraw.Draw(o)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
for i,k in enumerate(keys):
    x0=(i%C)*W; y0=(i//C)*H; m=lambda x,y:(x0+(x-X0)*S,y0+(y-Y0)*S)
    for v in range(X0,X1+1,50): d.line([m(v,Y0),m(v,Y1)],fill=(255,180,180) if v%100 else (230,60,60))
    for v in range(Y0,Y1+1,50): d.line([m(X0,v),m(X1,v)],fill=(255,180,180) if v%100 else (230,60,60))
    for p in sorted(T[k]['polys'],key=lambda p:p.get('z',0)):
        f=(20,20,20) if p['fill']=='K' else tuple(p['fill'])
        d.polygon([m(*q) for q in p['pts']],fill=f)
    d.text((x0+4,y0+H-18),k+'  (red lines every 100: x 200..800, y 300..800)',fill=(0,0,200),font=F)
o.save(sys.argv[2])
