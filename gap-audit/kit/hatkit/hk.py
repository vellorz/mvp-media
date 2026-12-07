# G70 Rick-style headwear kit: shared drawing language (flat base + soft lit side + shade side + ink line + glint), units = head-disc diameter D,
# origin = disc centre, y down. Head top = y -0.5. Every hat is our own vector drawing made by eye from Rick 1080p frames (ref crops in research outfits/ref).
import math
from PIL import Image, ImageDraw, ImageFilter, ImageChops
INK=(38,24,30)
class Cv:
    def __init__(s,D=300,x0=-1.05,x1=1.05,y0=-1.25,y1=0.65,SS=3):
        s.D,s.x0,s.y0,s.SS=D,x0,y0,SS; s.W=int((x1-x0)*D); s.H=int((y1-y0)*D)
        s.im=Image.new('RGBA',(s.W*SS,s.H*SS),(0,0,0,0)); s.lw=0.034*D*SS; s.sc=1.0; s.dy=0.0
    def P(s,x,y):
        x=x*s.sc; y=-0.5+(y+0.5)*s.sc+s.dy
        return ((x-s.x0)*s.D*s.SS,(y-s.y0)*s.D*s.SS)
    def pts(s,ps): return [s.P(*p) for p in ps]
    def mask(s,ps):
        m=Image.new('L',s.im.size,0); ImageDraw.Draw(m).polygon(s.pts(ps),fill=255); return m
    def shaded(s,ps,base,light=None,shade=None,lx=-0.35,ly=-0.3,sx=0.4,sy=0.25,blur=0.10,bounds=None):
        """flat fill + blurred light blob toward (lx,ly) and shade blob toward (sx,sy), both relative to the shape's box"""
        m=s.mask(ps); xs=[p[0] for p in ps]; ys=[p[1] for p in ps]; cx=(min(xs)+max(xs))/2; cy=(min(ys)+max(ys))/2; w=max(xs)-min(xs); h=max(ys)-min(ys)
        lay=Image.new('RGBA',s.im.size,tuple(base)+(255,)); d=ImageDraw.Draw(lay)
        light=light or tuple(min(255,int(c*1.18+18)) for c in base); shade=shade or tuple(int(c*0.72) for c in base)
        def blob(px,py,col,r):
            a=s.P(cx+px*w-r*w,cy+py*h-r*h); b=s.P(cx+px*w+r*w,cy+py*h+r*h); d.ellipse([a[0],a[1],b[0],b[1]],fill=tuple(col)+(255,))
        blob(sx,sy,shade,0.55); blob(lx,ly,light,0.32)
        lay=lay.filter(ImageFilter.GaussianBlur(blur*s.D*s.SS)); s.im.paste(lay,(0,0),m)
    def fill(s,ps,col): ImageDraw.Draw(s.im).polygon(s.pts(ps),fill=tuple(col)+(255,))
    def line(s,ps,col=INK,w=1.0,closed=False):
        q=s.pts(ps)+([s.P(*ps[0])] if closed else []); ImageDraw.Draw(s.im).line(q,fill=tuple(col)+(255,),width=max(1,int(s.lw*w)),joint='curve')
    def outline(s,ps,w=1.0): s.line(ps,INK,w,closed=True)
    def dot(s,x,y,r,col,ink=True):
        a=s.P(x-r,y-r); b=s.P(x+r,y+r); ImageDraw.Draw(s.im).ellipse([a,b],fill=tuple(col)+(255,),outline=INK+(255,) if ink else None,width=int(s.lw*0.6) if ink else 0)
    def clip_under(s,ps):
        """erase everything outside polygon (used to keep patterns inside a shape)"""
        pass
    def pattern(s,ps,draw_fn):
        lay=Image.new('RGBA',s.im.size,(0,0,0,0)); draw_fn(ImageDraw.Draw(lay)); s.im.paste(lay,(0,0),ImageChops.multiply(s.mask(ps),lay.split()[3]))
    def head(s,col=(252,246,242)):
        k=(s.sc,s.dy); s.sc,s.dy=1.0,0.0; a=s.P(-0.5,-0.5); b=s.P(0.5,0.5); s.sc,s.dy=k; d=ImageDraw.Draw(s.im); d.ellipse([a,b],fill=col+(255,),outline=INK+(255,),width=int(s.lw*1.15))
    def out(s,scale=1): return s.im.resize((s.W*scale,s.H*scale),Image.LANCZOS)
def bez(p0,p1,p2,p3,n=20):
    return [((1-t)**3*p0[0]+3*(1-t)**2*t*p1[0]+3*(1-t)*t*t*p2[0]+t**3*p3[0],(1-t)**3*p0[1]+3*(1-t)**2*t*p1[1]+3*(1-t)*t*t*p2[1]+t**3*p3[1]) for t in [i/n for i in range(n+1)]]
def arc(cx,cy,rx,ry,a0,a1,n=40):
    return [(cx+rx*math.cos(math.radians(a0+(a1-a0)*i/n)),cy+ry*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def star(cx,cy,r,n=5,ri=0.45):
    return [(cx+(r if i%2==0 else r*ri)*math.sin(math.pi*i/n),cy-(r if i%2==0 else r*ri)*math.cos(math.pi*i/n)) for i in range(2*n)]
