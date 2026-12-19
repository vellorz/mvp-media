import sys
from PIL import Image, ImageDraw
fr=sys.argv[1]; x0,y0,x1,y1=map(int,sys.argv[2:6]); sc=float(sys.argv[6]) if len(sys.argv)>6 else 1
im=Image.open(fr).convert('RGB'); d=ImageDraw.Draw(im)
for X in range(0,im.width,50): d.line([(X,0),(X,im.height)],fill=(255,0,0) if X%250==0 else (255,170,170),width=1)
for Y in range(0,im.height,50): d.line([(0,Y),(im.width,Y)],fill=(255,0,0) if Y%250==0 else (255,170,170),width=1)
c=im.crop((x0,y0,x1,y1)); c=c.resize((int(c.width*sc),int(c.height*sc))); c.save('/root/cc/chars/g.jpg',quality=85); print('origin',x0,y0,'scale',sc)
