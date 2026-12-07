"""G120 Rick self-touch arm pose cards (G119): temple, eye_wipe, mouth_cover, forehead.
Hand targets in rig metres (head centre (0,1.177), R~0.215, HW 0.43; card shoulder (0.125, 0.9106); 0.000564 m per card px),
solved with 2-link IK (U 330 / F 372 px, elbow out). Mitten overlaps the head outline 0.1-0.15 HW (G119).
Writes <kind>_arm_pose_<name>{,_m,_m1,_m2,_o}{,_L}.png. Usage: python3 selftouch_cards.py teacher  (run from the rig src folder)
Builders: add the names to FRONT_POSES (hand drawn in front of the face)."""
import sys, math; kinds=sys.argv[1:]; sys.argv=['x']; sys.path.insert(0,'.')
import cast as C
from PIL import Image
SH=(0.125,0.9106); MPX=0.000564; U,F=330,372
ZFIX=-0.06   # v2: v1 stills landed ~0.06 m high (hair line instead of eye level)
TARGETS={'temple':(0.188,1.205),      # #02 53.9: side of the head at eye level, mitten over the outline
         'eye_wipe':(0.085,1.205),    # #05 40.2: on the near eye
         'mouth_cover':(0.030,1.100), # #01 27.3: just under / over the mouth (use on both arms)
         'forehead':(0.060,1.315)}    # #05 40.8: on the forehead under the hat brim
DOWN={'mouth_cover','temple','eye_wipe','forehead'}   # v3: Rick self-touch elbows sit LOW (at/below the shoulder), forearm rises along the head (#02 54.0, #05 40.3/40.8)
def ik(tx,tz,name=''):
    tz+=ZFIX; hx=(tx-SH[0])/MPX; hy=-(tz-SH[1])/MPX; d=math.hypot(hx,hy); d=min(d,U+F-1)
    base=math.atan2(hy,hx); cosA=(U*U+d*d-F*F)/(2*U*d); A=math.acos(max(-1,min(1,cosA)))
    sols=[]
    for s in (1,-1):
        ex=U*math.cos(base+s*A); ey=U*math.sin(base+s*A); sols.append((ex,ey))
    ex,ey=max(sols,key=(lambda e:e[1]) if name in DOWN else (lambda e:e[0]))     # elbow out (or down), away from the body
    a=math.degrees(math.atan2(ex,ey)); cc=math.degrees(math.atan2(hx-ex,hy-ey))
    return (round(a,2),round(cc,2),U,F)
# v4: Rick self-touch elbows sit OUT beside the body at/below the shoulder and the forearm rises along the OUTSIDE of the head
# (#02 54.0 temple, #05 40.3 eye wipe, #05 40.8 forehead): fixed elbow points (rig metres), U/F lengths follow from them.
ELBOW={'temple':(0.285,0.90),'eye_wipe':(0.30,0.96),'forehead':(0.30,0.93)}
def via(tx,tz,e):
    tz+=ZFIX; hx=(tx-SH[0])/MPX; hy=-(tz-SH[1])/MPX; ex=(e[0]-SH[0])/MPX; ey=-(e[1]-SH[1])/MPX
    return (round(math.degrees(math.atan2(ex,ey)),2),round(math.degrees(math.atan2(hx-ex,hy-ey)),2),round(math.hypot(ex,ey)),round(math.hypot(hx-ex,hy-ey)))
if __name__=='__main__':
    for n,t in TARGETS.items(): C.POSES[n]=via(*t,ELBOW[n]) if n in ELBOW else ik(*t,name=n); print(n,C.POSES[n])
    for k in kinds:
        for n in TARGETS:
            for suf,kw in (('',{}),('_m',{'mix':0.5}),('_m1',{'mix':0.33}),('_m2',{'mix':0.67}),('_o',{'over':6})):
                im=C.pose_arm(k,n,**kw); im.save(f'{C.T}{k}_arm_pose_{n}{suf}.png'); im.transpose(Image.FLIP_LEFT_RIGHT).save(f'{C.T}{k}_arm_pose_{n}{suf}_L.png')
    print('ok',kinds)
