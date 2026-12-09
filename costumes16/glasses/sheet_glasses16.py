"""C16 glasses sheet: rows = characters (Rick crop | ours before x N faces | ours after x N faces)."""
import sys, os
sys.path[:0]=['/root/cc/src','/home/user/mm/costumes16/glasses','/home/user/mm/costumes16/hair']; os.chdir('/root/cc/src')
import cast, glasses16, hair16
from PIL import Image, ImageDraw, ImageFont
RK='/home/user/c16/gl/rk/'
FK=sys.argv[2].split(',') if len(sys.argv)>2 else ['deadpan@F','angry@F','surprise@F','whistle@F','side_eye@F','deadpan@R2']
ROWS=[('teen','c_round13.png','glassesguy #13 49.5 (3/4, temple arm)'),('grandma','c_grey06.png','greyglasses #06 62.5'),
      ('archivist','g_c_rect12.png','blackglasses #12 47.8'),('fishwife','c_cat06.png','cateye #06 62.5')]
S_=150
def card(n,fk):
    c=cast.C[n]; ks=c['faces']
    if fk not in ks:
        b=fk.split('@')[0]; alt=[k for k in ks if k.startswith(b)] or [k for k in ks if k.split('@')[0] in ('neutral','skeptical','shock','smug','look_up')]
        fk=alt[0] if alt else list(ks)[0]
    im=cast.head(n,fk); bg=Image.new('RGBA',im.size,(205,214,228,255)); bg.alpha_composite(im)
    return bg.convert('RGB').resize((S_,int(S_*im.height/im.width))),fk
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15); f2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11)
before={(n,fk):card(n,fk) for n,_,_ in ROWS for fk in FK}
os.environ['GLASSES16']='1'; os.environ['HAIR16']='1'; glasses16.apply(cast); hair16.apply(cast)
after={(n,fk):card(n,fk) for n,_,_ in ROWS for fk in FK}
RH=S_*1.1+40
W=200+S_*len(FK)+20
S=Image.new('RGB',(W,int(len(ROWS)*2*RH)+40),'white'); d=ImageDraw.Draw(S); y=6
d.text((6,y),'C16 glasses: Rick | ours BEFORE (fixed rings) | ours AFTER v2 (glasses fixed to the head, lid in the upper third, bridge always shows, arm on the ear side; HAIR16 keeps hair on the skull at 3/4)',fill='black',font=f); y+=26
for n,rk,lab in ROWS:
    r=Image.open(RK+rk).convert('RGB'); r=r.resize((190,190)); S.paste(r,(4,y+20)); d.text((4,y+212),lab,fill='black',font=f2)
    for k,(tag,D) in enumerate((('BEFORE',before),('AFTER',after))):
        yy=y+k*int(RH); d.text((200,yy),f'{n} {tag}',fill=(150,0,0) if tag=='BEFORE' else (0,110,0),font=f)
        for j,fk in enumerate(FK):
            im,fk2=D[(n,fk)]; S.paste(im,(200+j*S_,yy+18)); d.text((200+j*S_+4,yy+18+S_*1.05-14),fk2,fill='black',font=f2)
    y+=int(2*RH)
S=S.crop((0,0,W,y+4)); S.save(sys.argv[1],quality=88); print(S.size)
