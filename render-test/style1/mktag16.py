# Round 16 (owner Nov 30 22:34Z, text in borders centred with balanced margins): the TIL KONGEN tag redrawn with the ink
# bboxes centred in the panel right of the string hole, margins >= 12 % each side, both lines on one centre line.
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
W,H=1024,640; bg=(236,222,186)
rng=np.random.default_rng(11)
im=Image.fromarray(np.clip(np.array(bg)[None,None,:]*(1+0.06*rng.standard_normal((H,W,1))),0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(3)).convert('RGBA')
d=ImageDraw.Draw(im); INK=(40,24,30)
d.ellipse([60,H/2-40,140,H/2+40],fill=(120,100,80),outline=INK,width=6)
PX0,PX1=180,W-30          # panel right of the hole (the hole sits in the tag's tapered end)
PW=PX1-PX0
def fit(txt,fp,maxw):
    from PIL import ImageFont
    sz=200
    while True:
        f=ImageFont.truetype(fp,sz); b=d.textbbox((0,0),txt,font=f,stroke_width=3)
        if b[2]-b[0]<=maxw: return f,b
        sz-=2
def put(txt,fp,cy,col,maxw,stroke=0,sf=None):
    f,b=fit(txt,fp,maxw); w,h=b[2]-b[0],b[3]-b[1]
    x=PX0+(PW-w)/2-b[0]; y=cy-h/2-b[1]
    d.text((x,y),txt,font=f,fill=col,stroke_width=stroke,stroke_fill=sf)
    return (x+b[0],y+b[1],x+b[2],y+b[3])
b1=put('TIL KONGEN','/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',H*0.335,(150,30,40),PW*0.74,3,(80,10,20))
b2=put('God Jul!','/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf',H*0.645,(40,60,50),PW*0.56)
m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon([(0,H*0.22),(W*0.12,0),(W,0),(W,H),(W*0.12,H),(0,H*0.78)],fill=255)
im.putalpha(m); im.save('/root/ldn/style/tag_king_c.png')
for b in (b1,b2): print('margins L %.1f%% R %.1f%%'%(100*(b[0]-PX0)/PW,100*(PX1-b[2])/PW), 'T %.1f%% B %.1f%%'%(100*b[1]/H,100*(H-b[3])/H))
