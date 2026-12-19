# sth r4 easter-egg label (rule 405/423/403 stencil type class): DYNAMITE / 1867 on crate wood, 1024x548
from PIL import Image, ImageDraw, ImageFont
W,H=1024,548; im=Image.new('RGB',(W,H),(176,128,78)); d=ImageDraw.Draw(im)
for y in range(0,H,68): d.line([(0,y),(W,y)],fill=(120,82,48),width=6)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',170); g=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',150)
def stencil(txt,font,y):
    # r29 (verifier text_margin: DYNAMITE ran border to border): shrink until the glyph box is <= 72 % of the crate width, centred
    sz=font.size
    while True:
        font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',sz); l,t,r,b=d.textbbox((0,0),txt,font=font)
        if r-l<=0.72*W or sz<40: break
        sz-=6
    x=(W-(r-l))//2-l; d.text((x,y),txt,font=font,fill=(150,30,28))
    for k in range(1,len(txt)): pass
stencil('DYNAMITE',f,70); stencil('1867',g,300)
for x in range(140,W-100,130): d.line([(x,40),(x,500)],fill=(176,128,78),width=10)   # stencil bridges
d.rectangle([8,8,W-9,H-9],outline=(46,28,40),width=14)
im.save('/root/cc/tex/egg_crate.png'); print('EGG_OK')
