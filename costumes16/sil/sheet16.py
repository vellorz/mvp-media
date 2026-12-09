import sys, os, json
sys.path.insert(0,'/root/cc/src'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
os.chdir('/root/cc/src')
import cast, sil16
from PIL import Image, ImageDraw
sil16.apply(cast)
RK='/home/user/c16/sil/hi/'
# class, rick frame, crop box (1080 px), coat rgb, extra
ROWS=[('tunic_flare','v22_t7.png',(0,700,560,1620),(70,120,190),{}),
      ('skirt_flare','v22_t10.png',(140,560,700,1780),(170,40,50),{}),
      ('robe_ankle','v16_t14.5.png',(200,740,660,1680),(214,52,52),{}),
      ('robe_floor','v14_t44.5.png',(300,820,760,1700),(56,96,190),{}),
      ('dress_long','v10_t56.png',(450,300,940,1620),(120,32,64),{}),
      ('cape','v17_t2.png',(0,560,520,1600),(200,46,46),{'cape':[150,30,40]})]
V=sys.argv[1] if len(sys.argv)>1 else 'v1'
base=dict(cast.C['priest']); base.update(cue=None,tex=None,rick=None,legs=[40,36,40])
def char(cls,coat,ex):
    n='_s16_'+cls; c=dict(base); c.update(coat=list(coat),sil=cls); c.update(ex); cast.C[n]=c; return n
def fig(n):
    b=cast.body(n); W,H=b.size; im=Image.new('RGBA',(W,H+330),(236,232,226,255))
    im.alpha_composite(b,(0,330)); d=ImageDraw.Draw(im)
    d.ellipse([400-222,330+150-430,400+222,330+150],fill=(250,246,242,255),outline=cast.K,width=15)
    return im.convert('RGB')
tiles=[]
for cls,f,box,coat,ex in ROWS:
    r=Image.open(RK+f).convert('RGB').crop(box); r=r.resize((int(r.width*620/r.height),620))
    cap=dict(base); cap.update(coat=list(coat)); cast.C['_cap']=cap
    a=fig('_cap').resize((int(800*620/1380),620)); b=fig(char(cls,coat,ex)).resize((int(800*620/1380),620))
    t=Image.new('RGB',(r.width+a.width+b.width+20,660),'white'); t.paste(r,(0,40)); t.paste(a,(r.width+10,40)); t.paste(b,(r.width+a.width+20,40))
    ImageDraw.Draw(t).text((6,8),f'{cls}: Rick {f[:-4]} | ours capsule | ours sil16',fill='black'); tiles.append(t)
W=max(t.width for t in tiles[:3])+max(t.width for t in tiles[3:])+30
S=Image.new('RGB',(sum(t.width for t in tiles[:3])+40,1330),'white')
x=0
for i,t in enumerate(tiles[:3]): S.paste(t,(x,0)); x+=t.width+20
x=0
for t in tiles[3:]: S.paste(t,(x,670)); x+=t.width+20
out='/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-16-costumes/silhouette/'
os.makedirs(out,exist_ok=True); S.save(out+f'c16_sil_{V}_vs_rick.jpg',quality=88); S.save(f'/home/user/c16/sil/c16_sil_{V}.jpg',quality=80); print(S.size)
