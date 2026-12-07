# grid.py DIR a b X0 Y0 X1 Y1 out : frames a..b cropped (absolute coords), grid every 20 px with labels, 6 per sheet row
import sys,glob
from PIL import Image, ImageDraw
d=sys.argv[1]; a,b,X0,Y0,X1,Y1=map(int,sys.argv[2:8]); out=sys.argv[8]
W,H=X1-X0,Y1-Y0; n=b-a+1; cols=min(n,6)
sh=Image.new('RGB',(W*cols,H*((n+cols-1)//cols)),'black')
for k,i in enumerate(range(a,b+1)):
    im=Image.open('%s/%03d.png'%(d,i+1)).convert('RGB').crop((X0,Y0,X1,Y1)); dr=ImageDraw.Draw(im)
    for x in range((X0//20+1)*20,X1,20): dr.line([(x-X0,0),(x-X0,H)],fill=(255,255,0) if x%100==0 else (90,90,90),width=1)
    for y in range((Y0//20+1)*20,Y1,20): dr.line([(0,y-Y0),(W,y-Y0)],fill=(255,255,0) if y%100==0 else (90,90,90),width=1)
    for x in range((X0//100+1)*100,X1,100): dr.text((x-X0+2,2),str(x),fill='yellow')
    for y in range((Y0//100+1)*100,Y1,100): dr.text((2,y-Y0+2),str(y),fill='yellow')
    dr.rectangle([0,H-14,30,H],fill=0); dr.text((2,H-13),'f%d'%i,fill='cyan')
    sh.paste(im,((k%cols)*W,(k//cols)*H))
sh.save(out,quality=90)
