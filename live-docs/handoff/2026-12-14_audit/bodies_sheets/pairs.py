from PIL import Image,ImageDraw
exec(open('/tmp/audit_bodies/landmarks.py').read())
D={r[0]:r for r in R}
# extra: gent_840 from s_f840 crop read approx
def crop(n,scaleHW=260,extra=None):
    (n,f,cb,hx0,hx1,tx0,tx1,top,hem,foot,g,role)=D[n] if extra is None else extra
    im=Image.open(f).convert('RGB'); W,H=im.size
    cx0,cx1,cy0,cy1=cb; cw=(cx1-cx0)*W; ch=(cy1-cy0)*H
    X=lambda p: cx0*W+p/100*cw; Y=lambda p: cy0*H+p/100*ch
    HW=(hx1-hx0)/100*cw; cx=(X(hx0)+X(hx1))/2
    box=(int(cx-0.75*HW),int(Y(top)-0.9*HW),int(cx+0.75*HW),int(Y(hem)+0.25*HW))
    c=im.crop(box); s=scaleHW/HW; c=c.resize((int(c.size[0]*s),int(c.size[1]*s)),Image.LANCZOS)
    d=ImageDraw.Draw(c); d.rectangle([0,0,170,14],fill='black'); d.text((2,1),f"{n} {g}",fill='yellow')
    return c
pairs=[("waistcoat03","choir_m09"),("captain04","customs_m03"),("whitesuit23","gent_800"),("blueshirt12","teacher_m11"),("tieman02","teacher_340"),("redshirt07","postman_m19"),("purplekid06","guestW_800"),("cowboy07","grandma_800")]
tiles=[[crop(a),crop(b)] for a,b in pairs]
cw=max(t.size[0] for p in tiles for t in p); chh=max(t.size[1] for p in tiles for t in p)
sh=Image.new('RGB',(4*(2*cw+20),2*chh),'gray')
for i,(a,b) in enumerate(tiles):
    x=(i%4)*(2*cw+20); y=(i//4)*chh
    sh.paste(a,(x,y)); sh.paste(b,(x+cw,y))
sh.save('/tmp/audit_bodies/pairs_rick_vs_ours.jpg',quality=90)
print(sh.size)
