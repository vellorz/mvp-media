"""C16 views sheet: Rick 3/4 crop | ours turn_top now | ours view16 | ours view16 + capsule_r + shade16"""
import sys, os
sys.path[:0]=['/root/cc/src','/home/user/mm/costumes16/views','/home/user/mm/costumes16/sil','/home/user/mm/costumes16/shade']; os.chdir('/root/cc/src')
import cast, view16
from PIL import Image, ImageDraw
RK='/home/user/c16/views/rk/'
ROWS=[('postman','qL','v02_t0.5.png',(560,720,900,1260),'police #02 0.5 3/4-L'),
      ('organbuilder','qR','v03_t20.0.png',(220,760,470,1350),'railman #03 20.0 3/4-R'),
      ('choirman','qL','v03_t20.0.png',(700,700,1080,1450),'oldrail #03 20.0 3/4-L'),
      ('teacher','qR','v12_t27.2.png',(40,480,330,1300),'office #12 27.2 3/4-R'),
      ('kidS','qR','v22_t12.0.png',(540,1050,860,1560),'headband #22 12.0 3/4-R'),
      ('guestM','qL','v23_t36.0.png',(300,250,720,1150),'tophat #23 36.0 3/4-L')]
TH={'qL':-45,'qR':45}
H=440
def fit(im): 
    bb=im.getbbox(); im=im.crop(bb) if bb else im; bg=Image.new('RGBA',im.size,(236,232,226,255)); bg.alpha_composite(im); im=bg.convert('RGB')
    return im.resize((int(im.width*H*0.8/im.height),int(H*0.8)))
cols=[[],[],[],[]]
for n,v,f,box,lab in ROWS:
    r=Image.open(RK+f).convert('RGB').crop(box); cols[0].append(r.resize((int(r.width*H/r.height),H)))
    cols[1].append(fit(cast.turn_top(n,TH[v]))); cols[2].append(fit(view16.q_top(cast,n,v)))
import sil16, shade16
sil16.apply(cast); shade16.apply(cast,force=True); os.environ['SIL16CAP']='1'
for n,v,f,box,lab in ROWS: cols[3].append(fit(view16.q_top(cast,n,v)))
W=[max(t.width for t in c)+20 for c in cols]
S=Image.new('RGB',(sum(W)+260,(H+30)*len(ROWS)),'white'); d=ImageDraw.Draw(S)
for i,(n,v,f,box,lab) in enumerate(ROWS):
    x=0; d.text((4,i*(H+30)+6),f'{n} {v} | Rick {lab}',fill='black')
    for j in range(4): S.paste(cols[j][i],(x+260 if j else 260,i*(H+30)+24+(0 if j==0 else int(H*0.1)))) if False else None
    x=260
    for j in range(4): S.paste(cols[j][i],(x,i*(H+30)+24)); x+=W[j]
d.text((4,S.height-14),'cols: Rick | turn_top now (cylinder warp) | view16 | view16+capsule_r+shade16',fill='black')
o='/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-16-costumes/views/'; os.makedirs(o,exist_ok=True)
S.save(o+sys.argv[1],quality=82); S.resize((S.width//2,S.height//2)).save('/home/user/c16/views/'+sys.argv[1]); print(S.size)
