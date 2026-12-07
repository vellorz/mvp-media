# Rick #25 25.8 s pick-up: keys traced by hand from 30 fps frames, zoomed leg crops (540x960 px).
# Character space: HW units, origin on the floor under the root. Leg geometry is scaled by K about the hip so Rick's
# leg shape keeps its angles on our longer legs; hands are placed relative to the hip without K (arms are the same length).
RHW=185.0; X0=320.0; K=1.41
def mk(f, hip, L, R, hL, hR, floor, **kw):
    hx=(hip[0]-X0)/RHW*1.0; hz=(floor-hip[1])/RHW*K
    def leg(p): return [round(hx+(p[0]-hip[0])/RHW*K,3), round(hz+(hip[1]-p[1])/RHW*K,3)]
    def hand(p):   # above the hip: arm-length units (unscaled); below the hip: mapped hip->floor so a hand on the ground stays on the ground
        z=hz+(hip[1]-p[1])/RHW if p[1]<=hip[1] else hz*(floor-p[1])/max(1.0,floor-hip[1])
        return [round(hx+(p[0]-hip[0])/RHW,3), round(z,3)]
    d=dict(hip=[round(hx,3),round(hz,3)], L=(leg(L[0]),leg(L[1])), R=(leg(R[0]),leg(R[1])), hL=hand(hL), hR=hand(hR)); d.update(kw); return d
KEYS={
 30:mk(30,(325,475),((300,570),(315,665)),((330,580),(325,662)),(285,480),(352,470),665,lean=0, top='F', face='skeptical'),
 31:mk(31,(320,495),((300,590),(330,665)),((310,570),(335,650)),(295,500),(352,480),665,lean=4, top='F', face='skeptical'),
 32:mk(32,(355,525),((330,610),(355,688)),((410,600),(395,660)),(345,560),(405,558),688,lean=15,top='qR',face='skeptical@R2'),
 33:mk(33,(350,560),((360,630),(322,688)),((410,640),(385,690)),(400,600),(450,592),688,lean=21,top='qR',face='sleepy@R2'),
 34:mk(34,(305,580),((322,650),(282,690)),((382,652),(402,690)),(400,600),(425,625),690,lean=24,top='qR',face='sleepy@R2'),
 35:mk(35,(310,592),((302,675),(262,692)),((388,655),(425,692)),(430,622),(458,628),692,lean=25,top='qR',face='squeeze@R2'),
 36:mk(36,(315,602),((292,684),(255,690)),((395,652),(432,692)),(440,642),(470,640),692,lean=25,top='qR',face='squeeze@R2',ball='R'),
 38:mk(38,(320,610),((298,690),(250,692)),((405,652),(440,692)),(442,644),(472,642),692,lean=26,top='qR',face='squeeze@R2',ball='R'),
 40:mk(40,(320,612),((300,690),(250,692)),((408,654),(440,692)),(444,644),(474,642),692,lean=26,top='qR',face='squeeze@R2',ball='R'),
 42:mk(42,(325,608),((305,688),(255,692)),((408,652),(440,692)),(440,640),(470,638),692,lean=25,top='qR',face='squeeze@R2',ball='R'),
 44:mk(44,(370,600),((345,650),(320,700)),((430,655),(465,700)),(380,620),(430,600),700,lean=13,top='qR',face='squeeze@R2',ball='R'),
 46:mk(46,(380,560),((340,640),(350,712)),((420,640),(460,718)),(360,590),(470,560),715,lean=5, top='qR',face='squeeze@R1',ball='R'),
}
# front stand and lift (full-frame grid, f48+): Rick's camera re-frames here, so these keys are re-anchored to keep the hip continuous with f46
def mkb(hip, L, R, hL, hR, floor, **kw):
    global X0; s_=X0; X0=300-0.33*RHW; d=mk(0,hip,L,R,hL,hR,floor,**kw); X0=s_; return d
KEYS.update({
 48:mkb((300,520),((240,612),(262,712)),((362,618),(335,712)),(282,505),(322,503),715,lean=0,top='F',face='squeeze',ball='C'),
 50:mkb((300,528),((236,622),(255,714)),((366,624),(342,716)),(282,508),(320,506),716,lean=0,top='F',face='squeeze',ball='C'),
 52:mkb((295,520),((262,620),(258,722)),((318,620),(322,722)),(284,506),(318,504),722,lean=0,top='F',face='deadpan',ball='C'),
 54:mkb((292,520),((262,620),(258,722)),((318,620),(322,722)),(270,440),(335,505),722,lean=0,top='F',face='skeptical',ball='L'),
 56:mkb((290,520),((262,620),(256,722)),((318,620),(324,722)),(210,420),(338,520),722,lean=0,top='F',face='skeptical',ball='L'),
 60:mkb((290,520),((262,620),(256,722)),((318,620),(324,722)),(140,345),(340,525),722,lean=0,top='F',face='skeptical',ball='L'),
 63:mkb((290,520),((262,620),(256,722)),((318,620),(324,722)),(128,326),(340,525),722,lean=0,top='F',face='skeptical',ball='L'),
 66:mkb((290,520),((262,620),(256,722)),((318,620),(324,722)),(140,342),(340,525),722,lean=0,top='F',face='skeptical',ball='L'),
 69:mkb((290,520),((262,620),(256,722)),((318,620),(324,722)),(126,328),(340,525),722,lean=0,top='F',face='skeptical',ball='L'),
 72:mkb((290,520),((262,620),(256,722)),((318,620),(324,722)),(138,338),(340,525),722,lean=0,top='F',face='skeptical',ball='L'),
})
WALK_FACES={0:'panic_rings',7:'side_eye',14:'skeptical'}
if __name__=='__main__':
    for k in sorted(KEYS): print(k,KEYS[k]['hip'],KEYS[k]['L'],KEYS[k]['R'])
