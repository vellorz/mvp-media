from PIL import Image,ImageDraw
D='/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-14-gap-audit/faces/'
ROWS=[(80,'04@6.8','deadpan','deadpan_tick'),(64,'03@45.8','deadpan','talk_lens'),(101,'04@13.2','oh','talk_D'),(66,'03@46.8','oh','talk_o'),
 (369,'22@34.2','deadpan','talk_teeth'),(352,'22@0.2','oh','talk_pursed'),(105,'04@14.8','blink','blink'),(410,'23@37.8','happy','happy'),
 (59,'03@35.2','cheesy_grin','grin_closed_teeth'),(399,'23@22.8','skeptical','hmm_curly'),(329,'21@8.8','wince','laugh_squeeze'),(459,'25@37.8','eager','fired_up'),
 (439,'25@13.8','nervous','dot_sweat'),(374,'22@38.2','surprise','surprise'),(1,'01@4.2','grin','grin'),(140,'05@9.8','smug','smug'),(432,'25@8.2','stern','stern'),('g151_11_3.333','11@3.33 half (G151)','neutral','blink_half')]
T=180; H=16; PER=2; BG=(120,140,160)
rows=(len(ROWS)+PER-1)//PER
sh=Image.new('RGB',(PER*3*T+(PER-1)*12,rows*(T+H)),(20,20,20)); d=ImageDraw.Draw(sh)
def card(p):
    im=Image.open(p).convert('RGBA'); bg=Image.new('RGBA',im.size,BG+(255,)); bg.alpha_composite(im); return bg.convert('RGB').resize((T,T),Image.LANCZOS)
for k,(i,ts,old,new) in enumerate(ROWS):
    X=(k%PER)*(3*T+12); Y=(k//PER)*(T+H)
    r=Image.open(f'/root/g154/rick/{i:03d}.png' if isinstance(i,int) else f'/root/g154/rick/{i}.png').convert('RGB').resize((T,T),Image.LANCZOS)
    for j,im in enumerate([r,card(f'/root/cc/tex/teacher_h_{old}@F.png'),card(f'/root/g154/tex/teacher_h_{new}@F.png')]): sh.paste(im,(X+j*T,Y+H))
    d.text((X+2,Y+2),f'Rick {ts}',fill=(255,230,90)); d.text((X+T+2,Y+2),f'old {old}',fill=(200,200,200)); d.text((X+2*T+2,Y+2),f'NEW {new}',fill=(140,255,140))
sh.save(D+'g154_faces_v1_vs_rick.jpg',quality=80,optimize=True)
sh.save('/root/g154/scratch/sheet.jpg',quality=80)
print(sh.size)
