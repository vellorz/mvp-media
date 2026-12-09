"""grid crops for by-eye reading: full-frame pixel coords, 50 px labelled lines, 10 px ticks. usage: grid.py out.jpg name:frame:x0,y0,x1,y1 ..."""
import sys
from PIL import Image, ImageDraw
out=sys.argv[1]; tiles=[]; TH=1000
for a in sys.argv[2:]:
    n,f,b=a.split(':'); x0,y0,x1,y1=map(int,b.split(','))
    src=f if f.startswith('/') else '/home/user/c16/cap/'+f+'.png'
    im=Image.open(src).convert('RGB').crop((x0,y0,x1,y1)); s=TH/(y1-y0); im=im.resize((int((x1-x0)*s),TH)); g=ImageDraw.Draw(im)
    for u in range((x0//25+1)*25,x1,25):
        X=(u-x0)*s; c=(255,0,255) if u%50==0 else (0,200,200); g.line([(X,0),(X,TH)],fill=c,width=1)
        if u%50==0: g.text((X+1,2),str(u),fill=(255,0,255))
    for v in range((y0//25+1)*25,y1,25):
        Y=(v-y0)*s; c=(255,220,0) if v%50==0 else (120,120,255); g.line([(0,Y),(im.width,Y)],fill=c,width=1)
        if v%50==0: g.text((2,Y+1),str(v),fill=(255,0,0))
    tiles.append((n,im))
S=Image.new('RGB',(sum(t.width+6 for _,t in tiles),TH+18),'white'); d=ImageDraw.Draw(S); x=0
for n,t in tiles: S.paste(t,(x,18)); d.text((x+2,3),n,fill='black'); x+=t.width+6
S.save(out,quality=88)
