"""sheet: figures scaled to equal head width, aligned at the chin; lines chin (green) / hem (magenta) / sole (blue)"""
from PIL import Image, ImageDraw, ImageFont
from readings import RICK, OURS, CAP, out
HWT=140; TOP=150; H=TOP+int(3.0*HWT)+20
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15); fb=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20)
def tile(r):
    n,s,xl,xr,yc,yh,ys,c,note=r; src=s if s.startswith('/') else CAP+s+'.png'; im=Image.open(src).convert('RGB')
    k=HWT/(xr-xl); cx=(xl+xr)/2; w=int(HWT*1.5)
    box=(int(cx-w/2/k),int(yc-TOP/k),int(cx+w/2/k),int(yc+(H-TOP)/k))
    t=Image.new('RGB',(w,H),(235,235,235)); cr=im.crop((max(0,box[0]),max(0,box[1]),min(im.width,box[2]),min(im.height,box[3])))
    cr=cr.resize((int(cr.width*k),int(cr.height*k))); t.paste(cr,(int((max(0,box[0])-box[0])*k),int((max(0,box[1])-box[1])*k)))
    d=ImageDraw.Draw(t); hh=(xr-xl)/1.04
    for y,col in ((yc,(0,200,0)),(yh,(255,0,200)),(ys,(0,120,255))):
        if y is None: continue
        Y=int(TOP+(y-yc)*k); d.line([(0,Y),(w,Y)],fill=col,width=3)
    d.rectangle([0,0,w,38],fill='white'); d.text((3,2),n,fill='black',font=f)
    d.text((3,19),f"T {(yh-yc)/(xr-xl):.2f}HW  L {'-' if ys is None else f'{(ys-yh)/hh:.2f}'}HH",fill=(120,0,0),font=f)
    return t
pick_r=['redshirt07','farmer05','tophat23','small23','ranger24','whitehat25','glasses13']; pick_o=['customsA_6v','customsB_6v','sailor_6v','flatcap_6v','customs_6s','sailor_6s','police_6v']
tr=[tile(r) for r in RICK if r[0] in pick_r]; to=[tile(r) for r in OURS if r[0] in pick_o]
W=max(sum(t.width for t in tr),sum(t.width for t in to))
S=Image.new('RGB',(W,2*(H+30)+90),'white'); d=ImageDraw.Draw(S)
d.text((6,4),"RICK front adults (equal head width, aligned at the chin): green chin, magenta hem, blue sole",fill='black',font=fb)
x=0
for t in tr: S.paste(t,(x,30)); x+=t.width
d.text((6,H+36),"OURS rvk6v / rvk6s renders, same method",fill='black',font=fb); x=0
for t in to: S.paste(t,(x,H+62)); x+=t.width
st=out; y=2*H+70
d.text((6,y),f"torso chin-hem / HW: Rick capsule {st['rick_capsule_torso_HW']['med']} (n={st['rick_capsule_torso_HW']['n']}) vs ours {st['ours_torso_HW']['med']} (n={st['ours_torso_HW']['n']})   legs / HH: Rick {st['rick_capsule_legs_HH']['med']} vs ours {st['ours_legs_HH']['med']}",fill=(120,0,0),font=fb)
S.save('/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-16-costumes/audit/c16_torso_height_v1.jpg',quality=88)
