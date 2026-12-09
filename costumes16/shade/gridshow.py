import sys,glob
from PIL import Image,ImageDraw
fs=sys.argv[2:]; W,H=400,711
im=Image.new('RGB',(W*len(fs),H),'white')
for i,f in enumerate(fs):
    a=Image.open('rk/%s.png'%f).convert('RGB').resize((W,H)); d=ImageDraw.Draw(a)
    for k in range(1,20):
        col=(255,0,255) if k%2==0 else (0,255,255)
        d.line([(k*W/20,0),(k*W/20,H)],fill=col,width=1); d.line([(0,k*H/20),(W,k*H/20)],fill=col,width=1)
        if k%2==0: d.text((k*W/20+1,1),str(k*5),fill='yellow'); d.text((1,k*H/20+1),str(k*5),fill='yellow')
    d.text((150,H-14),f,fill='yellow'); im.paste(a,(i*W,0))
im.save(sys.argv[1],quality=85)
