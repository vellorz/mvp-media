from PIL import Image, ImageDraw, ImageFont
import sys
H=400; f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17); fs=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def card(p, crop_top=True):
    a=Image.open(p).convert('RGBA'); bb=a.getbbox(); a=a.crop((bb[0]-10,bb[1]-10,bb[2]+10,min(a.height,bb[1]+(560 if crop_top else 2000))))
    bg=Image.new('RGBA',a.size,(232,228,222,255)); bg.alpha_composite(a); bg=bg.convert('RGB'); return bg.resize((int(bg.width*H/bg.height),H))
def rk(p):
    r=Image.open(p).convert('RGB'); return r.resize((int(r.width*H/r.height),H))
rows=[('(1) wife10 dress_long 3/4: Rick #10 t43 | before qL | after qL | before sL | after sL',
       [rk('/home/user/c16/dress/v10_t43_c.png'),card('before-wife10-qL.png',False),card('after-wife10-qL.png',False),card('before-wife10-sL.png',False),card('after-wife10-sL.png',False)]),
      ('(2) prospector23 plaid (check): Rick #23 t0 front | before front | before qL | after qL',
       [rk('rk_prosp.png'),card('before-prospector23-front.png'),card('before-prospector23-qL.png'),card('after-prospector23-qL.png')]),
      ('(3) insurer21 lapel stitch: Rick #21 t34 | before front | after front | after qL',
       [rk('rk_ins.png'),card('before-insurer21-front.png'),card('after-insurer21-front.png'),card('after-insurer21-qL.png')])]
W=max(sum(i.width+8 for i in r[1]) for r in rows)+10
S=Image.new('RGB',(W,len(rows)*(H+34)+40),'white'); d=ImageDraw.Draw(S); y=0
for t,ims in rows:
    d.text((8,y+8),t,fill='black',font=f); x=8
    for i in ims: S.paste(i,(x,y+30)); x+=i.width+8
    y+=H+34
d.text((8,y+8),'C16 details_34 v1 (Dec 7): bodice arc dropped on 3/4, remapped+far half faded on slight; G76 patterns follow the 3/4 u-map; dashed lapel stitch (stitch16)',fill='black',font=fs)
S.save(sys.argv[1],quality=88); print(S.size)
