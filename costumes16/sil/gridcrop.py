import sys
from PIL import Image,ImageDraw
# args: out  then triples file x0 y0 x1 y1
out=sys.argv[1]; a=sys.argv[2:]; tiles=[]
for i in range(0,len(a),5):
    f,x0,y0,x1,y1=a[i],*map(int,a[i+1:i+5]); im=Image.open(f).convert('RGB').crop((x0,y0,x1,y1))
    s=900/im.height; im=im.resize((int(im.width*s),900)); d=ImageDraw.Draw(im)
    for X in range((x0//50+1)*50,x1,50):
        xx=(X-x0)*s; d.line([xx,0,xx,900],fill=(255,255,0) if X%100==0 else (0,255,255),width=1)
        if X%100==0: d.text((xx+2,2),str(X),fill='yellow')
    for Y in range((y0//50+1)*50,y1,50):
        yy=(Y-y0)*s; d.line([0,yy,im.width,yy],fill=(255,255,0) if Y%100==0 else (0,255,255),width=1)
        if Y%100==0: d.text((2,yy+2),str(Y),fill='yellow')
    tiles.append(im)
S=Image.new('RGB',(sum(t.width+10 for t in tiles),900),'black');x=0
for t in tiles: S.paste(t,(x,0)); x+=t.width+10
S.save(out,quality=88); print(S.size)
