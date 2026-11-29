# ldn cast gate sheet (rules 329/330/411/412): every kind WHOLE from the real rig (castcheck_ldn renders) beside Rick #21-#25 frames
from PIL import Image, ImageDraw, ImageFont
import glob, os, sys
FB=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30); FR=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',22)
SRC=sys.argv[1]; OUT=sys.argv[2]; TITLE=sys.argv[3] if len(sys.argv)>3 else ''
fs=sorted(glob.glob(SRC+'/*.png')); tiles=[]
for f in fs:
    im=Image.open(f).convert('RGB'); bb=Image.eval(im.convert('L'),lambda v:255 if v<170 else 0).getbbox()
    im=im.crop((max(0,bb[0]-20),max(0,bb[1]-20),min(im.width,bb[2]+20),min(im.height,bb[3]+20)))
    s=560/im.height; tiles.append((im.resize((int(im.width*s),560)),os.path.basename(f)[3:-4]))
rk=['r21_f210','r22_f400','r23_f660','r24_f750','r25_f300']
rt=[Image.open(f'/root/ldn/rick/{r}.png').convert('RGB') for r in rk]; rt=[r.resize((int(r.width*620/r.height),620)) for r in rt]
half=(len(tiles)+1)//2
W=max(sum(t.width+10 for t,_ in tiles[:half]),sum(t.width+10 for t,_ in tiles[half:]),sum(r.width+10 for r in rt))+40
H=60+2*(560+40)+40+620+40
S=Image.new('RGB',(W,H),(246,243,238)); d=ImageDraw.Draw(S)
d.text((20,14),TITLE,font=FB,fill=(20,20,20)); y=60
for row in (tiles[:half],tiles[half:]):
    x=20
    for t,n in row: S.paste(t,(x,y)); d.text((x+4,y+562),n,font=FR,fill=(50,50,50)); x+=t.width+10
    y+=600
d.text((20,y),'Rick reference frames (tall, shaded build): '+', '.join(rk),font=FB,fill=(20,20,20)); y+=40; x=20
for r in rt: S.paste(r,(x,y)); x+=r.width+10
S.save(OUT,quality=88); print(S.size)
