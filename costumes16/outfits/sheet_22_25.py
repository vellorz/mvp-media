"""Sheet for lib_22_25.json: per role Rick FRONT crop | our cast.body (SHADE16 + SIL16CAP + FABRIC16, temp cast.C entry).
python3 sheet_22_25.py OUT.jpg"""
import sys, os, json, copy
os.environ.update(SHADE16='1', SIL16CAP='1', FABRIC16='1')
sys.path[:0]=['/root/cc/src','/home/user/mm/costumes16/sil','/home/user/mm/costumes16/shade','/home/user/mm/costumes16/fabric','/home/user/mm/costumes16/views']
os.chdir('/root/cc/src')
import cast, expressions as X, sil16, fabric16, view16
from PIL import Image, ImageDraw
sil16.apply(cast); view16.apply(cast, force=True); fabric16.apply(cast)
F='/home/user/c16/l2/'
LIB=json.load(open('/home/user/mm/costumes16/outfits/lib_22_25.json'))
X.rick_outfit({'rick':'_'}) if hasattr(X,'rick_outfit') else None
base=dict(X.RICKOF or {}); base.update(LIB); X.RICKOF=base
ROWS=[('commander22','f_22_10.3.png',(150,450,700,1560),'F'),('commander22','f_22_49.3.png',(40,580,360,1450),'qL'),
 ('inventor22','f_22_30.3.png',(330,520,760,1760),'F'),('soldier22_green','f_22_7.3.png',(0,600,380,1700),'F'),
 ('soldier22_blue','f_22_7.3.png',(200,560,620,1700),'F'),('gambeson22','f_22_49.3.png',(300,700,600,1450),'F'),
 ('enemy22_yellow','f_22_40.3.png',(700,700,1080,1600),'F'),('warlord22','f_22_40.3.png',(780,0,1080,900),'F'),
 ('captain25','f_25_16.3.png',(280,380,760,1600),'F'),('samurai25_lamellar','f_25_30.3.png',(300,400,820,1650),'F'),
 ('whitehat25','f_25_42.3.png',(420,0,860,1250),'F'),('general25_antler','f_25_57.3.png',(260,400,900,1800),'F'),
 ('bombmaker25','f_25_7.3.png',(200,300,700,1500),'F'),('headband25','f_25_36.3.png',(0,600,420,1450),'F')]
H=440
def ours(rid,view):
    e=LIB[rid]; c=copy.deepcopy(cast.C['gent']); c.update(rick=rid, coat=list(e['base']), sil=e['c16']['sil'], hatcard=None)
    for k in ('hat','hatcol'): c.pop(k,None)
    cast.C['_l2']=c
    if view=='F': b=cast.body('_l2')
    else: b=view16.q_top(cast,'_l2',view)
    W,Hb=b.size; im=Image.new('RGBA',(W,Hb),(236,232,226,255)); im.alpha_composite(b); im=im.convert('RGB')
    return im.resize((int(W*H/Hb),H))
tiles=[]
for rid,f,box,view in ROWS:
    r=Image.open(F+f).convert('RGB').crop(box); r=r.resize((int(r.width*H/r.height),H))
    o=ours(rid,view)
    t=Image.new('RGB',(r.width+o.width+10,H+34),'white'); t.paste(r,(0,34)); t.paste(o,(r.width+10,34)); d=ImageDraw.Draw(t)
    tag='INFERRED' if 'INFERRED' in LIB[rid]['src'] else 'traced'
    d.text((4,3),f'{rid} [{view}] [{tag}] sil={LIB[rid]["c16"]["sil"]}',fill='black'); d.text((4,18),LIB[rid]['src'][:70],fill=(90,90,90)); tiles.append(t)
cols=4; cw=max(t.width for t in tiles); rows=(len(tiles)+cols-1)//cols
S=Image.new('RGB',(cw*cols+10*(cols-1),rows*(H+44)),'white')
for i,t in enumerate(tiles): S.paste(t,((i%cols)*(cw+10),(i//cols)*(H+44)))
S.save(sys.argv[1],quality=82); print(S.size)
