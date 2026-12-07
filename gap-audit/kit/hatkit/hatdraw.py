# G70 cowboy hat, redrawn by hand from Rick #07 front frames (10.0 s, 21.55 s) - our own drawing, proportions in head-disc diameters D
import math, sys
from PIL import Image, ImageDraw, ImageFilter
D=400; SS=4; W=int(1.95*D); H=int(0.70*D); OX=W/2; OY=0.50*D   # OY = brim-top centre line
INK=(38,24,30)
def P(x,y): return ((OX+x*D)*SS,(OY+y*D)*SS)
def bez(p0,p1,p2,p3,n=24):
    return [((1-t)**3*p0[0]+3*(1-t)**2*t*p1[0]+3*(1-t)*t*t*p2[0]+t**3*p3[0],(1-t)**3*p0[1]+3*(1-t)**2*t*p1[1]+3*(1-t)*t*t*p2[1]+t**3*p3[1]) for t in [i/n for i in range(n+1)]]
crown=[]
crown+=bez((-0.27,0.01),(-0.27,-0.12),(-0.27,-0.30),(-0.22,-0.38))
crown+=bez((-0.22,-0.38),(-0.18,-0.44),(-0.10,-0.45),(-0.05,-0.41))
crown+=bez((-0.05,-0.41),(-0.02,-0.39),(0.02,-0.39),(0.05,-0.415))
crown+=bez((0.05,-0.415),(0.11,-0.455),(0.19,-0.445),(0.225,-0.38))
crown+=bez((0.225,-0.38),(0.27,-0.30),(0.275,-0.12),(0.275,0.01))
TIP=0.93
def btop(x): return -0.10*(abs(x)/TIP)**2.0+0.0
def bbot(x): return 0.075-0.15*(abs(x)/TIP)**1.7
xs=[-TIP+i*(2*TIP)/80 for i in range(81)]
brim=[(x,btop(x)) for x in xs]+[(x,bbot(x)) for x in reversed(xs)]
def main(out):
    im=Image.new('RGBA',(W*SS,H*SS),(0,0,0,0)); d=ImageDraw.Draw(im)
    lw=int(0.024*D*SS)
    # brim: underside cream with darker lip toward the front edge, light top strip
    d.polygon([P(*p) for p in brim],fill=(222,196,140,255))
    for i in range(14):   # underside shade band near the front edge
        t=i/14; c=(int(222-30*t),int(196-34*t),int(140-30*t),255)
        d.polygon([P(x,btop(x)+(bbot(x)-btop(x))*(0.45+0.55*t)) for x in xs]+[P(x,bbot(x)) for x in reversed(xs)],fill=c)
    d.polygon([P(x,btop(x)) for x in xs]+[P(x,btop(x)+(bbot(x)-btop(x))*0.30) for x in reversed(xs)],fill=(238,218,170,255))
    # crown with left highlight and right shade
    cp=[P(*p) for p in crown]; d.polygon(cp,fill=(230,203,148,255))
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).polygon(cp,fill=255)
    sh=Image.new('RGBA',im.size,(230,203,148,255)); sd=ImageDraw.Draw(sh)
    sd.ellipse([P(0.05,-0.50)[0],P(0.05,-0.50)[1],P(0.42,0.10)[0],P(0.42,0.10)[1]],fill=(196,160,105,255))
    sd.ellipse([P(-0.22,-0.40)[0],P(-0.22,-0.40)[1],P(-0.08,-0.05)[0],P(-0.08,-0.05)[1]],fill=(246,230,190,255))
    sh=sh.filter(ImageFilter.GaussianBlur(0.05*D*SS)); im.paste(sh,(0,0),m)
    d=ImageDraw.Draw(im)
    d.line([P(0.0,-0.385),P(0.01,-0.20),P(0.005,-0.10)],fill=(205,175,120,255),width=int(lw*0.5))   # crown crease
    # band
    band=[P(x,y) for x,y in [(-0.272,-0.005),(-0.268,-0.095),(0.272,-0.095),(0.276,-0.005)]]
    d.polygon(band,fill=(128,80,42,255)); d.line([P(0.02,-0.045),P(0.22,-0.045)],fill=(214,160,110,255),width=int(lw*0.8))
    # ink
    d.line(cp+[cp[0]],fill=INK+(255,),width=lw,joint='curve')
    d.line([P(-0.272,-0.095),P(0.272,-0.095)],fill=INK+(255,),width=int(lw*0.8))
    bp=[P(*p) for p in brim]; d.line(bp+[bp[0]],fill=INK+(255,),width=lw,joint='curve')
    d.line([P(x,btop(x)) for x in xs if abs(x)>0.27],fill=INK+(255,),width=int(lw*0.7))
    # brim edge highlight on the right (Rick: white glint along the brim tip)
    d.line([P(x,btop(x)+0.012) for x in xs if 0.35<x<0.85],fill=(255,248,228,255),width=int(lw*0.6))
    im=im.resize((W,H),Image.LANCZOS); im.save(out)
main(sys.argv[1] if len(sys.argv)>1 else 'hat_v2.png')
