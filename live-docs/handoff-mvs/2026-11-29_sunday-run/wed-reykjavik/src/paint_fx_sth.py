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
for cx,cy,r in ((256,256,116),(170,210,76),(340,205,81),(180,320,74),(335,320,78),(256,150,66),(256,360,66)):   # r29b: 4 px border (verifier: 5-6 px at 1080, spec 2-3)   # r16: 7 px border (verifier: 2-3 px at 1080)
    d.ellipse([s(cx-r),s(cy-r),s(cx+r),s(cy+r)],fill=(186,176,198,255))
for cx,cy,r in ((246,240,92),(165,200,52),(330,195,58),(175,305,50),(325,305,54),(250,145,44),(250,345,44)):
    d.ellipse([s(cx-r),s(cy-r),s(cx+r),s(cy+r)],fill=(226,214,196,255))
im.resize((W,W),Image.LANCZOS).save('/root/cc/tex/fx_pop.png'); print('FX_OK')
# steam puffs (S09 rage gag, FX4), r29 (verifier row 17: three soft-shaded spheres with gradient highlights, like a thought bubble):
# three LUMPY cloud puffs rising in an arc, one flat white fill, one hard-edged flat grey step along the bottom, 9 px plum border; no crescents
im=Image.new('RGBA',(W*S,W*S),(0,0,0,0)); d=ImageDraw.Draw(im)
PUFFS=((165,405,62),(255,285,78),(355,150,92))
def lobes(cx,cy,r): return [(cx,cy,r*0.62),(cx-r*0.45,cy+r*0.12,r*0.45),(cx+r*0.45,cy+r*0.1,r*0.48),(cx-r*0.18,cy-r*0.38,r*0.42),(cx+r*0.25,cy-r*0.34,r*0.4)]
for cx,cy,r in PUFFS:
    for x,y,rr in lobes(cx,cy,r): d.ellipse([s(x-rr-4),s(y-rr-4),s(x+rr+4),s(y+rr+4)],fill=K)   # r29b (verifier row 17: border 6 px at 1080, spec 2-3): 4 px
for cx,cy,r in PUFFS:
    lay=Image.new('RGBA',im.size,(0,0,0,0)); ld=ImageDraw.Draw(lay)
    for x,y,rr in lobes(cx,cy,r): ld.ellipse([s(x-rr),s(y-rr),s(x+rr),s(y+rr)],fill=(246,244,238,255))
    ld.rectangle([0,s(cy+r*0.28),W*S,W*S],fill=(0,0,0,0))   # clip region below: grey step
    gl=Image.new('RGBA',im.size,(0,0,0,0)); gd=ImageDraw.Draw(gl)
    for x,y,rr in lobes(cx,cy,r): gd.ellipse([s(x-rr),s(y-rr),s(x+rr),s(y+rr)],fill=(196,198,214,255))
    gd.rectangle([0,0,W*S,s(cy+r*0.28)],fill=(0,0,0,0))
    im.alpha_composite(gl); im.alpha_composite(lay)
im.resize((W,W),Image.LANCZOS).save('/root/cc/tex/fx_steam.png'); print('STEAM_OK')
