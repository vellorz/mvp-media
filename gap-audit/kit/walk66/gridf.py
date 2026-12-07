# gridf.py LABEL a b YA YB HALFW out : crops following the tracked head x, absolute-pixel grid every 10 px (labels every 50)
import sys,json
from PIL import Image, ImageDraw
lab=sys.argv[1]; a,b,YA,YB,HWD=map(int,sys.argv[2:7]); out=sys.argv[7]; Z=float(sys.argv[8]) if len(sys.argv)>8 else 1.6
T=json.load(open(f'/root/g61/heads/{lab}_hs.json'))['track']
fr=list(range(a,b+1)); cols=min(int(__import__("os").environ.get("COLS","6")),len(fr)); W=int(2*HWD*Z); H=int((YB-YA)*Z)
sh=Image.new('RGB',(W*cols,H*((len(fr)+cols-1)//cols)))
for k,i in enumerate(fr):
    X0=int(T[i]['x'])-HWD; im=Image.open(f'/root/g61/heads/{lab}/%03d.png'%(i+1)).convert('RGB').crop((X0,YA,X0+2*HWD,YB)).resize((W,H)); d=ImageDraw.Draw(im)
    for x in range((X0//10+1)*10,X0+2*HWD,10): d.line([((x-X0)*Z,0),((x-X0)*Z,H)],fill=(255,255,0) if x%50==0 else (0,170,170))
    for y in range((YA//10+1)*10,YB,10): d.line([(0,(y-YA)*Z),(W,(y-YA)*Z)],fill=(255,255,0) if y%50==0 else (0,170,170))
    for x in range((X0//50+1)*50,X0+2*HWD,50): d.text(((x-X0)*Z+2,2),str(x),fill='white')
    for y in range((YA//50+1)*50,YB,50): d.text((2,(y-YA)*Z+2),str(y),fill='white')
    d.rectangle([W-34,H-16,W,H],fill=0); d.text((W-32,H-14),'f%d'%i,fill='yellow'); sh.paste(im,((k%cols)*W,(k//cols)*H))
sh.save(out,quality=92)
