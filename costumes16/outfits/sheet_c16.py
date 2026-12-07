import sys, os, json
sys.path[:0]=['/root/cc/src']; os.chdir('/root/cc/src')
import cast, expressions as X
from PIL import Image, ImageDraw
R='/home/user/c16/rt/'
from PIL import Image as I
fam=I.open(R+'fam.jpg').crop((430,330,620,600)); fam.save('/home/user/c16/rt/g_pig.png')
ROWS=[('fishwife','cateye','g_cateye2.png'),('grandma','greyglasses','g_grey.png'),('girlF','lavkid','g_lav.png'),('singerW','bunmum','g_mum.png'),
      ('girl','pigtails','g_pig.png'),('guestW','blondbun','g_bb.png'),('kidS','headband','g_hb2.png'),('teen','glassesguy','g_gg.png')]
OLD=json.load(open('/home/user/rvksrc/rick_outfits.json')); NEW=json.load(open('/home/user/mm/costumes16/outfits/rick_outfits_c16.json'))
def fig(n,rid,D):
    X.RICKOF=D; cast.C[n]['coat']=list(D[rid]['base']); b=cast.body(n); W,H=b.size
    im=Image.new('RGBA',(W,H+330),(236,232,226,255)); im.alpha_composite(b,(0,330)); d=ImageDraw.Draw(im)
    d.ellipse([400-222,330+150-430,400+222,330+150],fill=(250,246,242,255),outline=cast.K,width=15); return im.convert('RGB').resize((int(800*440/1380),440))
tiles=[]
for n,rid,f in ROWS:
    assert cast.C[n].get('rick')==rid,(n,cast.C[n].get('rick'))
    coat=list(cast.C[n]['coat'])
    a=fig(n,rid,OLD); b=fig(n,rid,NEW); cast.C[n]['coat']=coat
    r=Image.open(R+f).convert('RGB'); r=r.resize((int(r.width*440/r.height),440))
    if r.width>380: r=r.crop(((r.width-380)//2,0,(r.width-380)//2+380,440))
    t=Image.new('RGB',(r.width+a.width+b.width+20,470),'white'); t.paste(r,(0,30)); t.paste(a,(r.width+10,30)); t.paste(b,(r.width+a.width+20,30))
    tag='INFERRED' if 'INFERRED' in NEW[rid]['src'] else 'traced'
    ImageDraw.Draw(t).text((4,4),f'{n}/{rid} [{tag}]: Rick crop | current | re-traced c16',fill='black'); ImageDraw.Draw(t).text((4,16),NEW[rid]['src'][:90],fill=(90,90,90)); tiles.append(t)
cw=max(t.width for t in tiles); S=Image.new('RGB',(cw*2+20,4*480),'white')
for i,t in enumerate(tiles): S.paste(t,((i%2)*(cw+20),(i//2)*480))
o=sys.argv[1]; S.save(o,quality=85); print(S.size)
