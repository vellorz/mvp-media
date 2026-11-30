# sth (rules 402/422, mandated by 432): flat stepped-colour FX cards with dark plum borders (Rick #04/#15/#22 style), 512 px.
from PIL import Image, ImageDraw
import math
S=4; W=512; K=(50,28,42,255); s=lambda v:int(v*S)
def star(n,r0,r1,cx=256,cy=256,rot=0):
    return [(cx+(r1 if i%2==0 else r0)*math.cos(rot+i*math.pi/n),cy+(r1 if i%2==0 else r0)*math.sin(rot+i*math.pi/n)) for i in range(2*n)]
def P(d,pts,fill,w=10):
    d.polygon([(s(x),s(y)) for x,y in pts],fill=fill); d.line([(s(x),s(y)) for x,y in pts+[pts[0]]],fill=K,width=s(w),joint='curve')
# fuse spark: 8-point burst, orange outer, yellow inner, white core (three flat steps)
im=Image.new('RGBA',(W*S,W*S),(0,0,0,0)); d=ImageDraw.Draw(im)
P(d,star(8,95,230,rot=0.2),(255,140,40,255),5); P(d,star(8,60,150,rot=0.2),(255,214,70,255),4); d.ellipse([s(220),s(220),s(292),s(292)],fill=(255,252,236,255),outline=K,width=s(6))
im.resize((W,W),Image.LANCZOS).save('/root/cc/tex/fx_fuse.png')
# POP puff: lumpy white cloud ring with a grey step and short shock ticks
im=Image.new('RGBA',(W*S,W*S),(0,0,0,0)); d=ImageDraw.Draw(im)
for a in range(4):
    t=a*math.pi/2+math.pi/4; x0,y0=256+215*math.cos(t),256+215*math.sin(t); x1,y1=256+250*math.cos(t),256+250*math.sin(t)
    d.line([(s(x0),s(y0)),(s(x1),s(y1))],fill=K,width=s(12))
for cx,cy,r in ((256,256,120),(170,210,80),(340,205,85),(180,320,78),(335,320,82),(256,150,70),(256,360,70)):
    d.ellipse([s(cx-r),s(cy-r),s(cx+r),s(cy+r)],fill=K)
for cx,cy,r in ((256,256,113),(170,210,73),(340,205,78),(180,320,71),(335,320,75),(256,150,63),(256,360,63)):   # r16: 7 px border (verifier: 2-3 px at 1080)
    d.ellipse([s(cx-r),s(cy-r),s(cx+r),s(cy+r)],fill=(186,176,198,255))
for cx,cy,r in ((246,240,92),(165,200,52),(330,195,58),(175,305,50),(325,305,54),(250,145,44),(250,345,44)):
    d.ellipse([s(cx-r),s(cy-r),s(cx+r),s(cy+r)],fill=(226,214,196,255))
im.resize((W,W),Image.LANCZOS).save('/root/cc/tex/fx_pop.png'); print('FX_OK')
# steam puffs (S09 rage gag, FX4): three small stepped puffs rising in an arc, plum border
im=Image.new('RGBA',(W*S,W*S),(0,0,0,0)); d=ImageDraw.Draw(im)
for cx,cy,r in ((170,400,70),(250,280,85),(350,150,100)):
    d.ellipse([s(cx-r),s(cy-r),s(cx+r),s(cy+r)],fill=K)
    d.ellipse([s(cx-r+7),s(cy-r+7),s(cx+r-7),s(cy+r-7)],fill=(176,180,200,255))
    d.ellipse([s(cx-r+7),s(cy-r+7),s(cx+r-26),s(cy+r-30)],fill=(236,232,224,255))   # r15: 22 px plum border, two clear steps
im.resize((W,W),Image.LANCZOS).save('/root/cc/tex/fx_steam.png'); print('STEAM_OK')
