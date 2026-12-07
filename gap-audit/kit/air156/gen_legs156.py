# G156: two extra full-body leg cards for the airborne test, drawn exactly like poses_g61.pose_legs (one noodle per leg)
#  dangle: flight card (Rick #09 7.4-7.8: legs hang, one knee bent back, feet apart)
#  splay : seated on the floor after the landing (Rick #09 7.9: legs splayed wide along the floor, toes up)
import sys; sys.path.insert(0,'/root/cc/src')
import cast as CA
from PIL import Image, ImageDraw
OUT=sys.argv[1] if len(sys.argv)>1 else '/root/g156/tex/'
def legs(name,pose):
    c=CA.C[name]; kind=c.get('body','tall'); pts,y0,w0,w1,y1=CA._sil(kind)
    legc=CA.dk(tuple(c.get('legs',(40,36,40))),0.8); LW=32; SS=CA.SS; s_=lambda v:int(v*SS)
    W,H=800*SS,CA.H1*SS; im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); K=CA.K
    def leg(x,knee,foot,col=None,toe_up=False):
        h0=(x,y1-120); cpt=(2*knee[0]-(h0[0]+foot[0])/2,2*knee[1]-(h0[1]+foot[1])/2)
        P=[((1-t)**2*h0[0]+2*(1-t)*t*cpt[0]+t*t*foot[0],(1-t)**2*h0[1]+2*(1-t)*t*cpt[1]+t*t*foot[1]) for t in [i/28 for i in range(29)]]
        P=CA._LP(P)
        d.line(CA._S(P),fill=K,width=s_(LW),joint='curve'); d.line(CA._S(P),fill=col or legc,width=s_(LW-12),joint='curve')
        for p_ in (P[0],P[-1]): d.ellipse([s_(p_[0]-LW/2),s_(p_[1]-LW/2),s_(p_[0]+LW/2),s_(p_[1]+LW/2)],fill=K)
        fx,fy=P[-1]; sd=1 if fx>=400 else -1
        if toe_up: d.ellipse([s_(fx-16+sd*6),s_(fy-40),s_(fx+16+sd*6),s_(fy+12)],fill=K)   # sole toward the lens: an upright oval
        else: d.ellipse([s_(fx-30+sd*16),s_(fy-14),s_(fx+34+sd*16),s_(fy+18)],fill=K)
    far=CA.dk(legc,0.7)
    if pose=='dangle':
        leg(370,(340,y1+250),(330,1030),col=far); leg(430,(540,y1+170),(470,900))
    elif pose=='splay':
        leg(370,(240,y1-40),(95,y1+5),col=far,toe_up=True); leg(430,(560,y1-40),(705,y1+5),toe_up=True)
    print(pose,'y1',y1)
    return im.resize((800,CA.H1),Image.LANCZOS)
for p in ('dangle','splay'): legs('teacher',p).save(f'{OUT}teacher_blegsX{p}.png')
