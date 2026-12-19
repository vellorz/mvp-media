from PIL import Image,ImageDraw
exec(open('/tmp/audit_bodies/landmarks.py').read())
D={r[0]:r for r in R}
names=["tieman02","captain04","redshirt07","purplekid06","yellowtee21","whitesuit23","customs_m03","postman_m19","teacher_m11","choir_m09"]
tiles=[]
for n in names:
    (n,f,cb,hx0,hx1,tx0,tx1,top,hem,foot,g,role)=D[n]
    im=Image.open(f).convert('RGB'); W,H=im.size
    cx0,cx1,cy0,cy1=cb; cw=(cx1-cx0)*W; ch=(cy1-cy0)*H
    X=lambda p: cx0*W+p/100*cw; Y=lambda p: cy0*H+p/100*ch
    HW=(hx1-hx0)/100*cw; cx=(X(tx0)+X(tx1))/2
    box=(int(cx-0.6*HW),int(Y(top)),int(cx+0.6*HW),int(Y(hem)))
    c=im.crop(box); s=300/HW; c=c.resize((int(c.size[0]*s),int(c.size[1]*s)))
    d=ImageDraw.Draw(c); w,h=c.size
    for fr,col in ((0.2,(255,0,0)),(0.5,(0,255,0)),(0.8,(0,128,255))):
        d.line([(0,h*fr),(w,h*fr)],fill=col,width=1)
    for i in range(0,w,10):
        d.line([(i,0),(i,6 if i%50 else 14)],fill='white')
        if i%50==0: d.text((i+1,14),str(i),fill='white')
    d.text((2,h-12),n,fill='yellow')
    tiles.append(c)
cw=max(t.size[0] for t in tiles); chh=max(t.size[1] for t in tiles)
sh=Image.new('RGB',(5*(cw+8),2*chh),'gray')
for i,t in enumerate(tiles): sh.paste(t,((i%5)*(cw+8),(i//5)*chh))
sh.save('/tmp/audit_bodies/taper.jpg',quality=92); print(sh.size)
