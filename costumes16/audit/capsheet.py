"""C16 capsule sheet: Rick torso | ours (cast now) | ours capsule_r + shade16. Head = plain disc (outfit study only)."""
import sys, os
sys.path[:0]=['/root/cc/src','/home/user/mm/costumes16/sil','/home/user/mm/costumes16/shade']; os.chdir('/root/cc/src')
import importlib, cast, sil16, shade16
from PIL import Image, ImageDraw
V='/home/user/c16/cap/'
ROWS=[('teacher','v12_t2_a.png'),('teen','v24_t0_a.png'),('postman','v13_t17.8_a.png'),('girl','v21_t13_a.png'),('organbuilder','v23_t16_a.png'),('archivist','v12_t22_a.png')]
def fig(n):
    b=cast.body(n); W,H=b.size; im=Image.new('RGBA',(W,H+330),(236,232,226,255)); im.alpha_composite(b,(0,330)); d=ImageDraw.Draw(im)
    d.ellipse([400-222,330+150-430,400+222,330+150],fill=(250,246,242,255),outline=cast.K,width=15); return im.convert('RGB').resize((int(800*560/1380),560))
before=[fig(n) for n,_ in ROWS]
sil16.apply(cast); shade16.apply(cast,force=True); os.environ['SIL16CAP']='1'
after=[fig(n) for n,_ in ROWS]
tiles=[]
for (n,f),a,b in zip(ROWS,before,after):
    r=Image.open(V+f).convert('RGB'); r=r.resize((int(r.width*560/r.height),560))
    t=Image.new('RGB',(r.width+a.width+b.width+20,590),'white'); t.paste(r,(0,30)); t.paste(a,(r.width+10,30)); t.paste(b,(r.width+a.width+20,30))
    ImageDraw.Draw(t).text((4,6),f'{n}: Rick {f[:-6]} | ours now | ours capsule_r+shade16',fill='black'); tiles.append(t)
S=Image.new('RGB',(sum(t.width for t in tiles[:3])+40,1200),'white'); x=0
for t in tiles[:3]: S.paste(t,(x,0)); x+=t.width+20
x=0
for t in tiles[3:]: S.paste(t,(x,600)); x+=t.width+20
o='/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-16-costumes/audit/'; S.save(o+sys.argv[1],quality=86); print(S.size)
