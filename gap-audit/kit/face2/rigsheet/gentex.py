# python3 gentex.py kind angs  -> /root/cc/tex body/arm cards + face2 cards for every face key at the given angles
import sys,os;sys.path[:0]=['/home/user/r31/gap-audit/kit/face2','/root/cc/src','/root/cc/kits/c16b','/root/cc/kits/faces154'];os.chdir('/root/cc/src')
os.environ['HAIR16']='1';os.environ['GLASSES16']='1'
import cast,hair16,glasses16,faces152,face2
from PIL import ImageOps
faces152.apply(cast,chars=tuple(cast.C))
if os.environ.get('HAT3D')=='1':
    sys.path[:0]=['/home/user/r31/costumes16/hats','/home/user/r31/costumes16/roles','/home/user/r31/costumes16/fhair']; import hat3d_rick,role16; hat3d_rick.strip(cast); role16.apply(cast)
if os.environ.get('STYLE16')=='1':   # the same costume switches the Reykjavik build uses (rules 670/671/674, DETAIL16, LEGINK16)
    for k,v in dict(SIL16CAP='1',SIL16W='shoulder',RULE674='1',SHADE16='1',FABRIC16='1',DETAIL16='1',LEGINK16='1',BEAN16='1').items(): os.environ.setdefault(k,v)
    C16='/home/user/r31/costumes16/'; sys.path[:0]=[C16+'sil',C16+'shade',C16+'fabric',C16+'outfits',C16+'limbs']
    import sil16,shade16,fabric16,details16,legink16
    sil16.apply(cast); shade16.apply(cast); fabric16.apply(cast); details16.apply(cast.X); legink16.apply(cast)
    import bean16; bean16.apply(cast)   # Dec 10 Rick bean torso (round bottom, legs inside, wider, gloss)
    sys.path.insert(0,'/home/user/r31/costumes16/views'); import view16; os.environ.setdefault('VIEW16','1'); view16.apply(cast)   # rule 673 3/4 grammar (was missing from STYLE16)
sys.path.insert(0,'/home/user/r31/costumes16/roles'); import body16; body16.apply(cast)
hair16.apply(cast);glasses16.apply(cast);face2.apply(cast)
sys.path.insert(0,'/home/user/r31/costumes16/fhair'); import fh16; fh16.apply(cast, force=True)
sys.path.insert(0,'/home/user/r31/costumes16/depth'); import depth16; depth16.apply(cast)
T='/root/cc/tex/'; n=sys.argv[1]; angs=sys.argv[2].split(',')
if not os.path.exists(T+n+'_body.png') or os.environ.get('REBODY')=='1':
    cast.body(n).save(T+n+'_body.png')
    for k,im in (('arm',cast.arm(n)),('armS',cast.arm(n,straight=4))): im.save(T+f'{n}_{k}.png'); ImageOps.mirror(im).save(T+f'{n}_{k}_L.png')
keys=[k for k in cast.C[n]['faces'] if '@' in k and k.split('@')[1] in angs and k.split('@')[0] in face2.SPEC]
if os.environ.get('KEYS'): keys=[k for k in keys if k.split('@')[0] in os.environ['KEYS'].split(',')]
for k in keys:
    p=T+f'{n}_h_{k}.png'
    if not os.path.exists(p): cast.head(n,k).save(p)
if os.environ.get('HAT3D')=='1': pass
print('GENTEX',n,len(keys))
