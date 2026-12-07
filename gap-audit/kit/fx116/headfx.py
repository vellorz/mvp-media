# G116 Rick startle head FX cards (traced by eye from #14 36.2, #03 54.15, #16 33.4): 
#  spikes = 8 thick ink strands ROOTED on the head outline (top half, -80..+80 deg from up), length 0.35-0.45 HW, width ~0.05 HW, round caps, slight curve
#  spring = ONE thin, slightly curved strand from the head top, ~0.5 HW tall (after a hat pops)
#  sweat  = pale-blue filled drop, ink outline, white highlight, sitting ON the head edge upper right, ~0.22 HW tall
# Card: 800x800 RGBA, head centre (400,440), head radius R=200 (HW = 400 px). Usage: python3 headfx.py outdir [--preview]
import sys, math
from PIL import Image, ImageDraw
INK=(36,25,30,255); BLUE=(150,205,240,255); C=(400,440); R=200; HW=2*R
def strand(d, a_deg, L, w, bend=0.12, waves=0):
    pts=[]
    for i in range(21):
        t=i/20; a=math.radians(a_deg)+bend*t*t; r=R-6+L*t
        off=(math.sin(t*math.pi*waves)*0.04*HW) if waves else 0
        x=C[0]+r*math.sin(a)+off*math.cos(a); y=C[1]-r*math.cos(a)+off*math.sin(a); pts.append((x,y))
    d.line(pts,fill=INK,width=int(w),joint='curve')
    for p in (pts[-1],): d.ellipse((p[0]-w/2,p[1]-w/2,p[0]+w/2,p[1]+w/2),fill=INK)
def spikes():
    im=Image.new('RGBA',(800,800)); d=ImageDraw.Draw(im)
    for i,a in enumerate(range(-80,81,23)):
        strand(d,a,HW*(0.35+0.1*((i*37)%3)/2),0.05*HW,bend=0.05*(1 if a>0 else -1))
    return im
def spring():
    im=Image.new('RGBA',(800,800)); d=ImageDraw.Draw(im); strand(d,-15,0.42*HW,0.025*HW,bend=-0.2); return im
def sweat():
    im=Image.new('RGBA',(800,800)); d=ImageDraw.Draw(im)
    a=math.radians(48); cx=C[0]+(R-0.04*HW)*math.sin(a); cy=C[1]-(R-0.04*HW)*math.cos(a)
    h=0.26*HW; rr=h*0.36; tip=(cx,cy-h*0.62); base=(cx,cy+h*0.12)
    poly=[tip]+[(base[0]+rr*math.cos(t),base[1]+rr*math.sin(t)) for t in [math.radians(x) for x in range(-30,211,10)]]
    d.polygon(poly,fill=BLUE,outline=INK,width=int(0.018*HW))
    d.ellipse((base[0]+rr*0.15,base[1]-rr*0.2,base[0]+rr*0.45,base[1]+rr*0.25),fill=(255,255,255,255))
    return im
if __name__=='__main__':
    out=sys.argv[1]; cards=dict(fx_spikes=spikes(),fx_spring=spring(),fx_sweatblue=sweat())
    for k,v in cards.items(): v.save(f'{out}/{k}.png')
    if '--preview' in sys.argv:
        pv=Image.new('RGBA',(2400,800),(120,140,200,255))
        for i,(k,v) in enumerate(cards.items()):
            dd=ImageDraw.Draw(pv); x0=i*800; dd.ellipse((x0+C[0]-R,C[1]-R,x0+C[0]+R,C[1]+R),fill=(250,248,240,255),outline=INK,width=12)
            pv.alpha_composite(v,(x0,0))
        pv.convert('RGB').resize((1200,400)).save(f'{out}/preview.jpg')
