# python3 gentex.py kind angs  -> /root/cc/tex body/arm cards + face2 cards for every face key at the given angles
import sys,os;sys.path[:0]=['/home/user/r31/gap-audit/kit/face2','/root/cc/src','/root/cc/kits/c16b','/root/cc/kits/faces154'];os.chdir('/root/cc/src')
os.environ['HAIR16']='1';os.environ['GLASSES16']='1'
import cast,hair16,glasses16,faces152,face2
from PIL import ImageOps
faces152.apply(cast,chars=tuple(cast.C))
if os.environ.get('HAT3D')=='1':
    sys.path[:0]=['/home/user/c16/costumes16/hats','/home/user/c16/costumes16/roles','/home/user/c16/costumes16/fhair']; import hat3d_rick,role16; hat3d_rick.strip(cast); role16.apply(cast)
hair16.apply(cast);glasses16.apply(cast);face2.apply(cast)
T='/root/cc/tex/'; n=sys.argv[1]; angs=sys.argv[2].split(',')
if not os.path.exists(T+n+'_body.png'):
    cast.body(n).save(T+n+'_body.png')
    for k,im in (('arm',cast.arm(n)),('armS',cast.arm(n,straight=4))): im.save(T+f'{n}_{k}.png'); ImageOps.mirror(im).save(T+f'{n}_{k}_L.png')
keys=[k for k in cast.C[n]['faces'] if '@' in k and k.split('@')[1] in angs and k.split('@')[0] in face2.SPEC]
if os.environ.get('KEYS'): keys=[k for k in keys if k.split('@')[0] in os.environ['KEYS'].split(',')]
for k in keys:
    p=T+f'{n}_h_{k}.png'
    if not os.path.exists(p): cast.head(n,k).save(p)
if os.environ.get('HAT3D')=='1': pass
print('GENTEX',n,len(keys))
