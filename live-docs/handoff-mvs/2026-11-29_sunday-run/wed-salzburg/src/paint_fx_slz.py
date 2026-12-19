# slz (rules 402/422): flat stepped-colour FX cards with plum borders: music notes (song FX), question mark (no tune / nobody knew), sparkle
from PIL import Image, ImageDraw
import math
S=4; W=512; K=(50,28,42,255); s=lambda v:int(v*S)
def P(d,pts,fill,w=10):
    d.polygon([(s(x),s(y)) for x,y in pts],fill=fill); d.line([(s(x),s(y)) for x,y in pts+[pts[0]]],fill=K,width=s(w),joint='curve')
def note(d,cx,cy,sc,fill):
    d.ellipse([s(cx-34*sc),s(cy-24*sc),s(cx+34*sc),s(cy+24*sc)],fill=fill,outline=K,width=s(7))
    P(d,[(cx+24*sc,cy-6*sc),(cx+36*sc,cy-6*sc),(cx+36*sc,cy-170*sc),(cx+24*sc,cy-170*sc)],fill,5)
    P(d,[(cx+30*sc,cy-170*sc),(cx+100*sc,cy-130*sc),(cx+96*sc,cy-104*sc),(cx+36*sc,cy-136*sc)],fill,5)
im=Image.new('RGBA',(W*S,W*S),(0,0,0,0)); d=ImageDraw.Draw(im)
note(d,150,300,1.0,(255,214,90,255)); note(d,330,380,0.8,(255,252,236,255)); note(d,300,180,0.6,(255,180,80,255))
im.resize((W,W),Image.LANCZOS).save('/root/cc/tex/fx_notes.png')
im=Image.new('RGBA',(W*S,W*S),(0,0,0,0)); d=ImageDraw.Draw(im)
d.arc([s(150),s(60),s(362),s(272)],200,30,fill=K,width=s(70)); d.arc([s(150),s(60),s(362),s(272)],200,30,fill=(255,214,90,255),width=s(46))
P(d,[(236,260),(290,240),(290,330),(236,330)],(255,214,90,255),8); d.ellipse([s(228),s(370),s(298),s(440)],fill=(255,214,90,255),outline=K,width=s(8))
im.resize((W,W),Image.LANCZOS).save('/root/cc/tex/fx_q.png')
print('FX_SLZ_OK')
# r1 fix: the arc-built question mark read as a hook; replace with a bold glyph '?' (yellow, plum outline)
from PIL import ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',420*S)
im=Image.new('RGBA',(W*S,W*S),(0,0,0,0)); d=ImageDraw.Draw(im)
d.text((W*S//2,W*S//2),'?',font=F,anchor='mm',fill=(255,214,90,255),stroke_width=22*S,stroke_fill=K)
im.resize((W,W),Image.LANCZOS).save('/root/cc/tex/fx_q.png')
