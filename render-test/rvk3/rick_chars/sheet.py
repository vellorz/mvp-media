# Rick character (his frame) beside our cast entry rebuilt from it
import sys, json, os
sys.path.insert(0,'/root/cc/chars'); import preview
from PIL import Image, ImageDraw, ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',22)
L=json.load(open(sys.argv[1])); cells=[]
for e in L:
    a=Image.open(e['frame']).convert('RGB').crop(tuple(e['box'])); a.thumbnail((330,560))
    f=preview.figure(e['role'],fk=e.get('face','neutral'),over=e['over']); bg=Image.new('RGBA',f.size,(222,230,222,255)); bg.alpha_composite(f); b=bg.convert('RGB'); b.thumbnail((330,560))
    cells.append((e,a,b))
cols=3; cw=680; ch=610
S=Image.new('RGB',(cols*cw,((len(cells)+cols-1)//cols)*ch),'white'); d=ImageDraw.Draw(S)
for i,(e,a,b) in enumerate(cells):
    x=(i%cols)*cw; y=(i//cols)*ch
    S.paste(a,(x+5,y+30)); S.paste(b,(x+345,y+30)); d.text((x+5,y+2),f"{e['role']}  <-  Rick {e['rick']} ({e['src']})",fill='black',font=F)
S.save(sys.argv[2],quality=86); print(S.size)
