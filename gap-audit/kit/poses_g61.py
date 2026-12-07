# G61 prototype: Rick full-body pose legs (crouch, lunge, sneak, wide, kneel) drawn like cast.run_legs (one noodle per leg).
# Feet row = 1056 - D (D px of the 1100-row space); the rig lowers the whole body by D so the feet stay on the floor.
import sys; sys.path.insert(0,'/root/cc/src')
import cast as CA
from PIL import Image, ImageDraw
POSE_D={'crouch':170,'lunge':110,'sneak':120,'wide':20,'kneel':230,'squat':260,'sit':300,'sitside':300}
def pose_legs(name,pose,side=1):
    c=CA.C[name]; kind=c.get('body','tall'); pts,y0,w0,w1,y1=CA._sil(kind)
    legc=CA.dk(tuple(c.get('legs',(40,36,40))),0.8); LW=32; SS=CA.SS; s_=lambda v:int(v*SS)
    W,H=800*SS,CA.H1*SS; im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); K=CA.K
    D=POSE_D[pose]; FY=1056-D
    def leg(x,knee,foot,lift_toe=0,col=None):
        h0=(x,y1-120); cpt=(2*knee[0]-(h0[0]+foot[0])/2,2*knee[1]-(h0[1]+foot[1])/2)
        P=[((1-t)**2*h0[0]+2*(1-t)*t*cpt[0]+t*t*foot[0],(1-t)**2*h0[1]+2*(1-t)*t*cpt[1]+t*t*foot[1]) for t in [i/28 for i in range(29)]]
        P=CA._LP(P)
        d.line(CA._S(P),fill=K,width=s_(LW),joint='curve'); d.line(CA._S(P),fill=col or legc,width=s_(LW-12),joint='curve')
        for p_ in (P[0],P[-1]): d.ellipse([s_(p_[0]-LW/2),s_(p_[1]-LW/2),s_(p_[0]+LW/2),s_(p_[1]+LW/2)],fill=K)
        fx,fy=foot; fy=CA._my(fy); sd=1 if fx>=400 else -1
        d.ellipse([s_(fx-30+sd*16),s_(fy-14-lift_toe),s_(fx+34+sd*16),s_(fy+18-lift_toe)],fill=K)
    far=CA.dk(legc,0.7)
    if pose=='crouch':   # knees out, feet apart (Rick #13 3.0 pushing, #25 17.5 sneaking low)
        leg(360,(250,y1+60),(300,FY),col=far); leg(440,(550,y1+60),(500,FY))
    elif pose=='squat':
        leg(360,(230,y1+10),(320,FY),col=far); leg(440,(570,y1+10),(480,FY))
    elif pose=='lunge':  # front knee bent over the foot, back leg long and straight (Rick #25 0.0 'rolled', 40.5 swing)
        leg(400-side*40,(400-side*150,y1+190),(400-side*270,FY),col=far); leg(400+side*40,(400+side*200,y1+120),(400+side*230,FY))
    elif pose=='sneak':  # tiptoe: one knee lifted forward, toe of the back foot down (Rick #13 2.0, #25 26.0 creeps)
        leg(400-side*40,(400-side*80,y1+230),(400-side*150,FY),col=far); leg(400+side*40,(400+side*170,y1+90),(400+side*180,FY-120),lift_toe=0)
    elif pose=='wide':   # planted wide stance for a bend / heavy lift (Rick #25 27.0 picks it up, 57.0 hammer)
        leg(380,(310,y1+250),(250,FY),col=far); leg(420,(490,y1+250),(550,FY))
    elif pose=='kneel':  # back knee on the floor (two strokes: thigh down, shin back along the floor), front knee up, foot planted
        kn=(400-side*30,FY-10); ft=(400-side*210,FY-6)
        leg(400-side*40,(400-side*70,(y1-120+kn[1])/2),kn,col=far)
        P=CA._LP([kn,ft]); d.line(CA._S(P),fill=K,width=s_(LW)); d.line(CA._S(P),fill=far,width=s_(LW-12))
        fx,fy=P[-1]; d.ellipse([s_(fx-34),s_(fy-14),s_(fx+30),s_(fy+18)],fill=K)
        leg(400+side*40,(400+side*190,y1+40),(400+side*200,FY))
    elif pose=='sit':    # seated, front: short thighs toward the lens, shins hang from the seat edge (Rick #13 36-39 couch)
        leg(370,(330,y1+40),(330,FY),col=far); leg(430,(470,y1+40),(470,FY))
    elif pose=='sitside': # seated in profile: thigh forward, shin down
        leg(400-side*20,(400+side*150,y1-60),(400+side*190,FY),col=far); leg(400+side*20,(400+side*200,y1-50),(400+side*240,FY))
    return im.resize((800,CA.H1),Image.LANCZOS)
if __name__=='__main__':
    for n in sys.argv[1:]:
        for p in POSE_D:
            for sd,t in ((1,'R'),(-1,'L')): pose_legs(n,p,sd).save(f'{CA.T}{n}_blegsP{p}{t}.png')
    print('ok')
