import sys,os;sys.path[:0]=['/home/user/r31/gap-audit/kit/face2','/root/cc/src','/root/cc/kits/c16b','/root/cc/kits/faces154'];os.chdir('/root/cc/src')
os.environ['HAIR16']='1';os.environ['GLASSES16']='1'
import cast,hair16,glasses16,faces152,face2
from PIL import Image
sys.path[:0]=['/home/user/c16/costumes16/hats','/home/user/c16/costumes16/fhair','/home/user/c16/costumes16/roles']
import hat3d_rick,turn16,role16
faces152.apply(cast,chars=tuple(cast.C)); hat3d_rick.strip(cast); role16.apply(cast); hair16.apply(cast);glasses16.apply(cast);face2.apply(cast); turn16.apply(cast)
ns=sys.argv[2].split(','); angs=sys.argv[3].split(','); W=260
rows=[]
for n in ns:
    ims=[cast.head(n,'neutral@'+a) for a in angs]
    rows.append([im.resize((W,int(W*im.size[1]/im.size[0]))) for im in ims])
H=[max(i.size[1] for i in r) for r in rows]; S=Image.new('RGB',(W*len(angs),sum(H)),'white'); y=0
for r,h in zip(rows,H):
    for j,im in enumerate(r): S.paste(im,(W*j,y+h-im.size[1]),im)
    y+=h
S.save(sys.argv[1])
