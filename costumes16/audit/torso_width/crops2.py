import sys
from PIL import Image, ImageDraw
from figs import F
names=sys.argv[2:]; out=sys.argv[1]; TW=620; TH=900; tiles=[]
for n in names:
    f,(x0,y0,x1,y1)=F[n]; im=Image.open('/home/user/c16/cap/'+f+'.png').convert('RGB').crop((x0,y0,x1,y1))
    s=min(TW/(x1-x0),TH/(y1-y0)); im=im.resize((int((x1-x0)*s),int((y1-y0)*s))); g=ImageDraw.Draw(im)
    for u in range((x0//50+1)*50,x1,50):
        X=(u-x0)*s; c=(255,0,255) if u%50==0 else (0,255,255)
        g.line([(X,0),(X,im.height)],fill=c,width=1)
        if u%50==0: g.text((X+1,2),str(u),fill=(255,0,255)); g.text((X+1,im.height-12),str(u),fill=(255,0,255))
    for v in range((y0//50+1)*50,y1,50):
        Y=(v-y0)*s; g.line([(0,Y),(im.width,Y)],fill=(255,255,0),width=1); g.text((2,Y+1),str(v),fill=(255,255,0))
    tiles.append((n,im))
S=Image.new('RGB',(sum(t.width+6 for _,t in tiles),TH+18),'white'); d=ImageDraw.Draw(S); x=0
for n,t in tiles: S.paste(t,(x,18)); d.text((x+2,3),n,fill='black'); x+=t.width+6
S.save(out)
