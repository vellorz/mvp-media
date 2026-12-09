import json,numpy as np
from PIL import Image,ImageDraw
D=json.load(open('/home/user/fh_census/census.json'))['styles']
reg={}
tiles=[]
for s in D:
    b=s['best']; im=Image.open(b['frame_path']).convert('RGB')
    hx0,hy0,hx1,hy1=b['head_box_px']; fx0,fy0,fx1,fy1=b['fh_box_px']; hw=hx1-hx0
    m=int(0.15*hw); X0=max(0,fx0-m);Y0=max(0,fy0-m);X1=min(im.width,fx1+m);Y1=min(im.height,fy1+m)
    reg[s['style']]=[X0,Y0,X1,Y1]
    T=im.crop((X0,Y0,X1,Y1)); sc=380/max(T.size); T=T.resize((int(T.width*sc),int(T.height*sc)),Image.LANCZOS)
    t=Image.new('RGB',(400,420),(255,255,255)); t.paste(T,(0,0)); d=ImageDraw.Draw(t)
    for k in range(1,10):
        x=int(T.width*k/10); y=int(T.height*k/10)
        d.line([(x,0),(x,T.height)],fill=(255,0,0) if k==5 else (0,200,255),width=1); d.line([(0,y),(T.width,y)],fill=(255,0,0) if k==5 else (0,200,255),width=1)
        d.text((x+1,1),str(k),fill=(255,0,0)); d.text((1,y+1),str(k),fill=(255,0,0))
    d.text((4,398),s['style'],fill=(0,0,0)); tiles.append(t)
json.dump(reg,open('reg.json','w'))
for k in range(0,30,6):
    G=Image.new('RGB',(1200,840),(150,150,150))
    for j,t in enumerate(tiles[k:k+6]): G.paste(t,((j%3)*400,(j//3)*420))
    G.save(f't{k//6}.jpg',quality=90)
