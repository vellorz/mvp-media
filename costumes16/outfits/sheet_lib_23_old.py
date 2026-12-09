"""Sheet: per role Rick front torso crop | ours cast.body (temp cast.C entry, sil16+shade16+fabric16). Head = plain disc."""
import sys, os, json, copy
os.environ['FABRIC16']='1'; os.environ['SIL16CAP']='1'
sys.path[:0]=['/root/cc/src','/home/user/mm/costumes16/sil','/home/user/mm/costumes16/shade','/home/user/mm/costumes16/fabric','/home/user/c16/l3']
os.chdir('/root/cc/src')
import cast, expressions as X, sil16, shade16, fabric16
from l3crops import B
from PIL import Image, ImageDraw
LIB=json.load(open('/home/user/mm/costumes16/outfits/lib_23_old.json'))
RO=json.load(open('/root/cc/src/rick_outfits.json')); RO.update(LIB); X.RICKOF=RO
MAP={'prospector23':'prosp','buddy23':'buddy','bowlerexpert23':'bowler','wife10':'wife','nightshirt10':'night','woman10':'woman','redhenley10':'redhenley',
     'kyle11':'kyle','hawaiian08':'hawaii','waiter08':'waiter','burglar13':'burglar','dad13':'dad','mom13':'mom','inventor14':'inventor','emperor14':'emperor'}
sil16.apply(cast); shade16.apply(cast,force=True); fabric16.apply(cast,force=True)
H=420
def fig(rid):
    e=LIB[rid]; n='l3_'+rid; c=copy.deepcopy(cast.C['teacher']); c.update({'rick':rid,'coat':list(e['base']),'sil':e['c16']['sil'],'props':[]})
    cast.C[n]=c; b=cast.body(n); W,Hb=b.size
    im=Image.new('RGBA',(W,Hb+330),(236,232,226,255)); im.alpha_composite(b,(0,330)); d=ImageDraw.Draw(im)
    d.ellipse([W//2-222,330+150-430,W//2+222,330+150],fill=(250,246,242,255),outline=cast.K,width=15)
    im=im.convert('RGB'); return im.resize((int(im.width*H/im.height),H))
tiles=[]
for rid,cn in MAP.items():
    f,*bx=B[cn]; x0,y0,x1,y1=bx; pad=int(.15*(y1-y0))
    r=Image.open('/home/user/c16/l3/'+f).convert('RGB').crop((max(0,x0-pad),max(0,y0-2*pad),min(1080,x1+pad),min(1920,y1+pad)))
    r=r.resize((int(r.width*H/r.height),H))
    if r.width>300: r=r.crop(((r.width-300)//2,0,(r.width-300)//2+300,H))
    a=fig(rid)
    t=Image.new('RGB',(r.width+a.width+10,H+30),'white'); t.paste(r,(0,30)); t.paste(a,(r.width+10,30))
    dd=ImageDraw.Draw(t); dd.text((3,3),f"{rid} [{LIB[rid]['c16']['sil']}]",fill='black'); dd.text((3,15),LIB[rid]['src'][:70],fill=(90,90,90)); tiles.append(t)
cw=max(t.width for t in tiles); cols=5; rows=(len(tiles)+cols-1)//cols
S=Image.new('RGB',(cols*(cw+12),rows*(H+40)),'white')
for i,t in enumerate(tiles): S.paste(t,((i%cols)*(cw+12),(i//cols)*(H+40)))
S.save(sys.argv[1],quality=85); print(S.size)
