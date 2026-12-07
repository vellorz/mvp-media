import sys; sys.path.insert(0,'/root/g61/hat/kit')
from hk import *
NAVY=(38,72,168); BLACK=(34,32,40); GOLD=(246,196,52)
def police(c):   # Rick #13 17.8 s / #06 officer: tall navy peaked cap, flat top wider than the band, black band, black glossy peak, gold star
    crown=bez((-0.44,-0.30),(-0.47,-0.40),(-0.52,-0.52),(-0.50,-0.60))+bez((-0.50,-0.60),(-0.30,-0.70),(0.30,-0.70),(0.52,-0.60))+bez((0.52,-0.60),(0.54,-0.50),(0.48,-0.40),(0.45,-0.30))
    c.shaded(crown,NAVY,light=(70,112,214),shade=(26,48,126),lx=-0.25,ly=-0.35,sx=0.35,sy=0.35); c.outline(crown)
    top=arc(0.01,-0.615,0.51,0.07,180,360)+arc(0.01,-0.615,0.51,0.05,0,180); c.fill(top,(60,98,200)); c.outline(top,0.8)
    band=[(-0.45,-0.36),(0.46,-0.36),(0.45,-0.27),(-0.44,-0.27)]; c.fill(band,(30,30,40)); c.outline(band,0.8)
    peak=bez((-0.36,-0.28),(-0.20,-0.17),(0.30,-0.15),(0.50,-0.27))+bez((0.50,-0.27),(0.30,-0.25),(-0.10,-0.25),(-0.36,-0.28))
    c.shaded(peak,BLACK,light=(90,90,104),shade=(20,18,24),lx=0.1,ly=-0.2,sx=-0.3,sy=0.3,blur=0.04); c.outline(peak,0.9)
    c.fill(star(0.02,-0.48,0.065),GOLD); c.outline(star(0.02,-0.48,0.065),0.5)
def tophat(c,col=BLACK,band=(222,170,50),bandink=True):   # Rick #03 11.3 s (black, gold band) / #23 20.8 s (white, black band)
    lt=tuple(min(255,v+70) for v in col) if sum(col)<300 else (255,255,255); sh=tuple(int(v*0.7) for v in col)
    brim=bez((-0.52,-0.50),(-0.30,-0.40),(0.30,-0.40),(0.54,-0.52))+bez((0.54,-0.52),(0.50,-0.44),(0.30,-0.36),(0.0,-0.355))+bez((0.0,-0.355),(-0.30,-0.36),(-0.50,-0.44),(-0.52,-0.50))
    c.shaded(brim,col,light=lt,shade=sh,lx=0.0,ly=-0.4,sx=0,sy=0.4,blur=0.03); c.outline(brim)
    crown=[(-0.27,-0.44),(-0.30,-1.02),(0.30,-1.02),(0.28,-0.44)]
    c.shaded(crown,col,light=lt,shade=sh,lx=-0.25,ly=-0.1,sx=0.35,sy=0.1,blur=0.06); c.outline(crown)
    c.line([(-0.16,-0.95),(-0.17,-0.62)],lt,0.6)
    top=arc(0,-1.02,0.30,0.05,0,360); c.fill(top,lt if sum(col)<300 else (236,236,236)); c.outline(top,0.8)
    b=[(-0.275,-0.56),(0.283,-0.56),(0.28,-0.45),(-0.27,-0.45)]; c.fill(b,band); c.outline(b,0.7)
def bowler(c,col=(36,34,40),band=(120,116,120)):   # Rick #03 14.3 s / #23 24.5 s: round glossy dome, curled brim, grey band
    brim=bez((-0.60,-0.40),(-0.40,-0.47),(0.40,-0.49),(0.60,-0.46))+bez((0.60,-0.46),(0.66,-0.40),(0.40,-0.33),(0.0,-0.33))+bez((0.0,-0.33),(-0.40,-0.32),(-0.66,-0.36),(-0.60,-0.40))
    c.shaded(brim,col,light=(90,88,98),shade=(18,16,22),lx=0,ly=-0.3,sx=0,sy=0.4,blur=0.03); c.outline(brim)
    dome=bez((-0.40,-0.44),(-0.44,-0.75),(-0.20,-0.88),(0.02,-0.88))+bez((0.02,-0.88),(0.26,-0.88),(0.46,-0.74),(0.42,-0.45))
    c.shaded(dome,col,light=(120,118,130),shade=(16,14,20),lx=-0.25,ly=-0.3,sx=0.35,sy=0.2,blur=0.07); c.outline(dome)
    c.line(bez((-0.26,-0.70),(-0.22,-0.80),(-0.10,-0.84),(0.02,-0.84),8),(170,170,182),0.7)
    b=bez((-0.41,-0.52),(-0.2,-0.47),(0.2,-0.47),(0.42,-0.53))+bez((0.42,-0.53),(0.43,-0.47),(0.2,-0.42),(0,-0.42))+bez((0,-0.42),(-0.2,-0.42),(-0.41,-0.45),(-0.41,-0.52))
    c.fill(b,band); c.outline(b,0.6)
def trucker(c,front=(244,240,236),side=(214,44,48),trim=(214,44,48)):   # Rick #24 0.3 s / #01: red cap with white foam front panel, red piping, peak hidden from the front
    crown=bez((-0.47,-0.22),(-0.50,-0.60),(-0.25,-0.75),(0.02,-0.75))+bez((0.02,-0.75),(0.30,-0.75),(0.52,-0.58),(0.48,-0.22))
    c.shaded(crown,side,shade=(150,26,30)); c.outline(crown)
    fr=bez((-0.38,-0.25),(-0.40,-0.58),(-0.20,-0.69),(0.02,-0.69))+bez((0.02,-0.69),(0.24,-0.69),(0.42,-0.56),(0.40,-0.25))
    c.shaded(fr,front,shade=(206,200,198),sx=0.3,sy=0.3); c.line(fr,trim,0.9)
    c.line([(0.02,-0.69),(0.03,-0.26)],(200,196,194),0.5)
    peak=bez((-0.42,-0.26),(-0.2,-0.20),(0.2,-0.20),(0.44,-0.26))+bez((0.44,-0.26),(0.2,-0.30),(-0.2,-0.30),(-0.42,-0.26))
    c.fill(peak,(176,30,34)); c.outline(peak,0.8); c.outline(crown)
def beanie(c,col=(226,164,48)):   # Rick #23 4.8 s mustard knit: dome with vertical ribs, folded cuff with ribs, sits on the brow
    dome=bez((-0.49,-0.30),(-0.52,-0.68),(-0.26,-0.80),(0.0,-0.80))+bez((0.0,-0.80),(0.26,-0.80),(0.52,-0.68),(0.49,-0.30))
    c.shaded(dome,col,shade=(178,120,30)); 
    def ribs(d):
        for i in range(-6,7):
            x=i*0.075; d.line([c.P(x*0.8,-0.80),c.P(x,-0.45)],fill=(190,130,36,255),width=int(c.lw*0.45))
    c.pattern(dome,ribs); c.outline(dome)
    cuff=bez((-0.52,-0.47),(-0.2,-0.53),(0.2,-0.53),(0.52,-0.47))+[(0.52,-0.30)]+bez((0.52,-0.30),(0.2,-0.24),(-0.2,-0.24),(-0.52,-0.30))
    c.shaded(cuff,col,shade=(176,118,30),sy=0.5)
    def cr(d):
        for i in range(-9,10):
            x=i*0.058; d.line([c.P(x,-0.53),c.P(x,-0.22)],fill=(186,126,34,255),width=int(c.lw*0.5))
    c.pattern(cuff,cr); c.outline(cuff)
def toque(c):   # Rick #04 48.3 s chef: tall pleated white band + puffy cloud top
    band=[(-0.36,-0.40),(-0.40,-0.82),(0.40,-0.82),(0.36,-0.40)]
    c.shaded(band,(250,250,250),shade=(214,214,222),sx=0.4,sy=0)
    for x in (-0.22,-0.08,0.08,0.22): c.line([(x*1.05,-0.80),(x,-0.48)],(200,200,210),0.6)
    c.outline(band)
    cuff=[(-0.37,-0.49),(0.37,-0.49),(0.36,-0.38),(-0.36,-0.38)]; c.fill(cuff,(244,244,246)); c.outline(cuff,0.8)
    puff=bez((-0.40,-0.80),(-0.62,-0.80),(-0.64,-1.02),(-0.42,-1.06))+bez((-0.42,-1.06),(-0.30,-1.22),(0.30,-1.22),(0.42,-1.06))+bez((0.42,-1.06),(0.64,-1.02),(0.62,-0.80),(0.40,-0.80))
    c.shaded(puff,(252,252,252),shade=(214,214,224),sx=0.3,sy=0.4)
    for a,b in (((-0.30,-0.84),(-0.26,-1.02)),((0.02,-0.84),(0.0,-1.06)),((0.30,-0.84),(0.28,-1.0))): c.line(bez(a,(a[0]-0.05,(a[1]+b[1])/2),(b[0]+0.04,b[1]+0.03),b,8),(206,206,216),0.6)
    c.outline(puff)
FIT=dict(police=(1.14,0.15),tophat=(1.38,0.14),tophatw=(1.38,0.14),bowler=(1.32,0.15),trucker=(1.14,0.2),beanie=(1.12,0.2),toque=(1.2,0.2))   # (scale, drop) fitted to Rick crops: his hats are wider than the head and sit lower
HATS=dict(police=police,tophat=tophat,tophatw=lambda c: tophat(c,(246,246,244),(30,28,32)),bowler=bowler,trucker=trucker,beanie=beanie,toque=toque)
BROWN=(120,84,52)
def ranger(c,col=(122,94,58),lamp=True,shades=False):   # Rick #23 1.8 s prospector / #21 ranger / #24 sheriff (shades=True): round dented crown, wide flat brim, badge
    lt=tuple(min(255,int(v*1.25)) for v in col); sh=tuple(int(v*0.68) for v in col)
    brim=bez((-0.78,-0.33),(-0.5,-0.48),(0.5,-0.48),(0.80,-0.33))+bez((0.80,-0.33),(0.84,-0.26),(0.5,-0.22),(0.0,-0.22))+bez((0.0,-0.22),(-0.5,-0.22),(-0.84,-0.26),(-0.78,-0.33))
    c.shaded(brim,col,light=lt,shade=sh,lx=0,ly=-0.4,sx=0,sy=0.45,blur=0.04); c.outline(brim)
    crown=bez((-0.40,-0.38),(-0.44,-0.62),(-0.34,-0.80),(-0.14,-0.80))+bez((-0.14,-0.80),(-0.04,-0.74),(0.04,-0.74),(0.14,-0.80))+bez((0.14,-0.80),(0.34,-0.80),(0.44,-0.62),(0.40,-0.38))
    c.shaded(crown,col,light=lt,shade=sh,lx=-0.3,ly=-0.2,sx=0.35,sy=0.2); c.outline(crown)
    b=bez((-0.41,-0.47),(-0.2,-0.43),(0.2,-0.43),(0.41,-0.47))+[(0.41,-0.38)]+bez((0.41,-0.38),(0.2,-0.34),(-0.2,-0.34),(-0.41,-0.38))
    c.fill(b,tuple(int(v*0.55) for v in col)); c.outline(b,0.6)
    if lamp: c.dot(0.0,-0.53,0.085,(214,170,70)); c.dot(0.0,-0.53,0.045,(252,236,170))
    if shades:
        for x in (-0.17,0.17): c.dot(x,-0.58,0.11,(222,170,60)); c.dot(x,-0.58,0.075,(250,214,120),ink=False)
        c.line([(-0.06,-0.60),(0.06,-0.60)],INK,0.7)
def bucket(c,col=(118,128,58)):   # Rick #11 7.3 s: olive bucket hat, sloping brim, fishing lures on the band
    brim=[(-0.62,-0.22),(-0.42,-0.46),(0.42,-0.46),(0.62,-0.22)]+bez((0.62,-0.22),(0.3,-0.16),(-0.3,-0.16),(-0.62,-0.22))
    c.shaded(brim,col,shade=(78,86,36),sy=0.4); c.outline(brim)
    crown=bez((-0.42,-0.44),(-0.44,-0.66),(-0.30,-0.76),(0,-0.76))+bez((0,-0.76),(0.30,-0.76),(0.44,-0.66),(0.42,-0.44))
    c.shaded(crown,col,shade=(84,92,40)); c.outline(crown)
    b=[(-0.43,-0.52),(0.43,-0.52),(0.43,-0.44),(-0.43,-0.44)]; c.fill(b,(94,102,46)); c.outline(b,0.6)
    for x,y,cl in ((-0.30,-0.60,(60,150,220)),(0.12,-0.66,(230,130,60)),(0.32,-0.56,(90,190,80)),(-0.05,-0.47,(240,140,170)),(-0.42,-0.36,(90,190,200))):
        e=arc(x,y,0.09,0.045,0,360,16); c.fill(e,cl); c.outline(e,0.5); c.line([(x+0.06,y+0.01),(x+0.08,y+0.06),(x+0.05,y+0.07)],(200,200,200),0.35)
def nightcap(c):   # Rick #10 13.8 s: red/white striped cone flopping to the side, white cuff, red pompom
    cone=bez((-0.46,-0.42),(-0.50,-0.70),(-0.10,-0.86),(0.30,-0.78))+bez((0.30,-0.78),(0.56,-0.70),(0.66,-0.50),(0.70,-0.20))+[(0.64,-0.20)]+bez((0.64,-0.20),(0.56,-0.40),(0.50,-0.44),(0.46,-0.42))
    c.shaded(cone,(250,246,244),shade=(214,206,206))
    def stripes(d):
        for i in range(-8,10):
            x=i*0.13; d.polygon([c.P(x-0.20,-0.95),c.P(x-0.14,-0.95),c.P(x+0.36,-0.1),c.P(x+0.30,-0.1)],fill=(206,64,70,255))
    c.pattern(cone,stripes); c.outline(cone)
    cuff=bez((-0.50,-0.48),(-0.2,-0.56),(0.2,-0.56),(0.50,-0.48))+[(0.50,-0.36)]+bez((0.50,-0.36),(0.2,-0.42),(-0.2,-0.42),(-0.50,-0.36))
    c.shaded(cuff,(246,244,240),shade=(210,206,204),sy=0.5); c.outline(cuff)
    c.dot(0.68,-0.16,0.075,(206,52,60))
def crown(c,col=(234,184,52),jewel=((214,60,60),(60,120,214),(214,60,60))):   # Rick #17 1.3 s: gold band, 5 spikes with ball tips, jewels
    sp=[(-0.40,-0.40),(-0.44,-0.78),(-0.28,-0.56),(-0.20,-0.84),(-0.08,-0.58),(0.0,-0.88),(0.08,-0.58),(0.20,-0.84),(0.28,-0.56),(0.44,-0.78),(0.40,-0.40)]
    c.shaded(sp,col,light=(252,226,120),shade=(180,130,30)); c.outline(sp)
    for x,y in ((-0.44,-0.80),(-0.20,-0.86),(0.0,-0.90),(0.20,-0.86),(0.44,-0.80)): c.dot(x,y,0.04,(250,236,200))
    b=[(-0.42,-0.52),(0.42,-0.52),(0.41,-0.38),(-0.41,-0.38)]; c.shaded(b,col,shade=(180,130,30)); c.outline(b,0.8)
    for x,j in zip((-0.24,0.0,0.24),jewel): c.dot(x,-0.45,0.035,j)
def kettle(c,col=(170,174,182),plume=(212,48,48)):   # Rick #22 9.8 s commander: steel dome, gold rim band, rivets, red fan crest
    fan=[]
    for i in range(13): a=math.radians(195+i*150/12); fan.append((0.0+0.26*math.cos(a),-0.80+0.40*math.sin(a)))
    fan=[(-0.05,-0.78)]+fan+[(0.05,-0.78)]
    c.shaded(fan,plume,shade=(150,26,30),sy=0.4)
    for i in range(1,12): a=math.radians(200+i*140/12); c.line([(0,-0.80),(0.23*math.cos(a),-0.80+0.36*math.sin(a))],(150,30,34),0.4)
    c.outline(fan); c.fill([(-0.04,-0.84),(0.04,-0.84),(0.04,-0.74),(-0.04,-0.74)],(214,170,60))
    dome=bez((-0.52,-0.36),(-0.54,-0.70),(-0.26,-0.80),(0,-0.80))+bez((0,-0.80),(0.26,-0.80),(0.54,-0.70),(0.52,-0.36))
    c.shaded(dome,col,light=(236,238,244),shade=(118,122,132)); c.outline(dome)
    rim=bez((-0.58,-0.42),(-0.2,-0.48),(0.2,-0.48),(0.58,-0.42))+[(0.58,-0.33)]+bez((0.58,-0.33),(0.2,-0.38),(-0.2,-0.38),(-0.58,-0.33))
    c.shaded(rim,(210,168,64),shade=(160,120,40),sy=0.5); c.outline(rim,0.8)
    for x in (-0.42,-0.21,0.0,0.21,0.42): c.dot(x,-0.40,0.018,(240,220,150),ink=False)
def conductor(c):   # Rick #03 23.3 s: navy peaked cap, gold band stripe, gold winged badge, glossy black peak
    police(c)
    c.line(bez((-0.45,-0.33),(-0.2,-0.31),(0.2,-0.31),(0.46,-0.33),10),(232,186,60),0.7)
    for s_ in (-1,1): c.fill([(0.02,-0.50),(0.02+s_*0.16,-0.54),(0.02+s_*0.12,-0.48)],(232,186,60))
    c.dot(0.02,-0.50,0.03,(232,186,60))
def bicorne(c,col=(36,56,140),trim=(236,190,60)):   # Rick #04 8.3 s navy captain: wide bicorne worn across, gold edging, red-white-blue cockade
    b=bez((-0.66,-0.30),(-0.52,-0.62),(-0.20,-0.86),(0.06,-0.88))+bez((0.06,-0.88),(0.32,-0.86),(0.58,-0.62),(0.68,-0.30))+bez((0.68,-0.30),(0.3,-0.42),(-0.3,-0.42),(-0.66,-0.30))
    c.shaded(b,col,shade=(20,32,90)); c.line(bez((-0.62,-0.33),(-0.3,-0.45),(0.3,-0.45),(0.64,-0.33),12),trim,0.8); c.outline(b)
    c.dot(0.10,-0.64,0.11,(230,232,240)); c.dot(0.10,-0.64,0.075,(206,48,52),ink=False); c.dot(0.10,-0.64,0.035,(40,70,170),ink=False)
def tricorn(c,col=(40,36,40),trim=(232,184,60)):   # Rick #15 13.3 s pirate captain: black tricorn, gold edge, white skull
    b=bez((-0.66,-0.36),(-0.46,-0.52),(-0.36,-0.80),(0.0,-0.80))+bez((0.0,-0.80),(0.36,-0.80),(0.46,-0.52),(0.66,-0.36))+bez((0.66,-0.36),(0.3,-0.48),(-0.3,-0.48),(-0.66,-0.36))
    c.shaded(b,col,light=(96,92,100),shade=(20,18,22)); c.outline(b)
    c.line(bez((-0.64,-0.38),(-0.3,-0.50),(0.3,-0.50),(0.64,-0.38),12),trim,0.8)
    c.dot(0.0,-0.64,0.07,(246,244,240)); c.dot(-0.025,-0.645,0.015,INK,ink=False); c.dot(0.025,-0.645,0.015,INK,ink=False)
def bandana(c,col=(206,44,40)):   # Rick #15 9.3 s / #04: polka-dot bandana tight on the skull, knot + tails at the side
    cap=bez((-0.50,-0.20),(-0.54,-0.62),(-0.26,-0.80),(0,-0.80))+bez((0,-0.80),(0.26,-0.80),(0.54,-0.62),(0.50,-0.20))+bez((0.50,-0.20),(0.2,-0.30),(-0.2,-0.30),(-0.50,-0.20))
    c.shaded(cap,col,shade=tuple(int(v*0.7) for v in col))
    def dots(d):
        for i in range(-5,6):
            for j in range(0,6):
                x=i*0.17+(0.085 if j%2 else 0); y=-0.82+j*0.12; a=c.P(x-0.03,y-0.025); b_=c.P(x+0.03,y+0.025); d.ellipse([a,b_],fill=(250,250,250,255))
    c.pattern(cap,dots); c.outline(cap)
    for t in ([(0.48,-0.30),(0.66,-0.40),(0.70,-0.30),(0.52,-0.24)],[(0.48,-0.26),(0.62,-0.16),(0.56,-0.08),(0.46,-0.20)]): c.fill(t,col); c.outline(t,0.7)
    c.dot(0.49,-0.27,0.05,tuple(int(v*0.8) for v in col))
HATS.update(ranger=ranger,bucket=bucket,nightcap=nightcap,crown=crown,kettle=kettle,conductor=conductor,bicorne=bicorne,tricorn=tricorn,bandana=bandana,sheriff=lambda c: ranger(c,(104,70,44),lamp=False,shades=True))
FIT.update(ranger=(1.2,0.18),bucket=(1.3,0.24),nightcap=(1.2,0.26),crown=(1.1,0.2),kettle=(1.2,0.26),conductor=(1.14,0.18),bicorne=(1.3,0.2),tricorn=(1.35,0.2),bandana=(1.12,0.22),sheriff=(1.2,0.2))

def straw(c,col=(228,190,90),band=(50,110,190)):   # Rick #05 17.8 s farmer: wide woven straw hat, blue band, straw sprigs on top
    brim=bez((-0.80,-0.34),(-0.5,-0.50),(0.5,-0.50),(0.80,-0.34))+bez((0.80,-0.34),(0.84,-0.27),(0.5,-0.24),(0,-0.24))+bez((0,-0.24),(-0.5,-0.24),(-0.84,-0.27),(-0.80,-0.34))
    c.shaded(brim,col,shade=(180,140,60),sy=0.45)
    crown=bez((-0.36,-0.40),(-0.38,-0.62),(-0.22,-0.72),(0,-0.72))+bez((0,-0.72),(0.22,-0.72),(0.38,-0.62),(0.36,-0.40))
    c.shaded(crown,col,shade=(180,140,60))
    def weave(d):
        for i in range(-14,15):
            for j in range(0,9):
                x=i*0.06+(0.03 if j%2 else 0); y=-0.74+j*0.06; a=c.P(x-0.012,y-0.008); b_=c.P(x+0.012,y+0.008); d.ellipse([a,b_],fill=(196,152,64,255))
    c.pattern(brim,weave); c.pattern(crown,weave); c.outline(brim); c.outline(crown)
    b=[(-0.37,-0.52),(0.37,-0.52),(0.37,-0.42),(-0.37,-0.42)]; c.fill(b,band); c.outline(b,0.6)
    for x0,x1 in ((-0.04,-0.12),(0.0,0.02),(0.05,0.14)): c.line([(x0,-0.72),(x1,-0.92)],(214,176,80),0.6)
def visor(c,col=(70,180,90)):   # Rick #05 40.3 s clerk: green translucent eyeshade on a band
    band=bez((-0.50,-0.30),(-0.3,-0.40),(0.3,-0.40),(0.50,-0.30))+bez((0.50,-0.30),(0.3,-0.34),(-0.3,-0.34),(-0.50,-0.30)); c.fill(band,(40,120,60)); c.outline(band,0.6)
    v=bez((-0.52,-0.30),(-0.30,-0.40),(0.30,-0.40),(0.54,-0.30))+bez((0.54,-0.30),(0.40,-0.14),(-0.40,-0.14),(-0.52,-0.30))
    c.shaded(v,col,light=(170,236,170),shade=(40,140,70),sy=0.4); c.outline(v)
    c.line(bez((-0.40,-0.24),(-0.2,-0.30),(0.2,-0.30),(0.40,-0.24),10),(200,246,200),0.5)
def flatcap(c,col=(150,112,80)):   # Rick #05 5.8 s: tweed flat cap, sloping crown overhanging a short peak, speckles
    cap=bez((-0.52,-0.30),(-0.56,-0.66),(-0.20,-0.76),(0.20,-0.70))+bez((0.20,-0.70),(0.50,-0.66),(0.66,-0.46),(0.60,-0.30))+bez((0.60,-0.30),(0.2,-0.34),(-0.2,-0.34),(-0.52,-0.30))
    c.shaded(cap,col,shade=tuple(int(v*0.7) for v in col))
    import random; random.seed(3)
    def tw(d):
        for _ in range(260):
            x=random.uniform(-0.6,0.66); y=random.uniform(-0.78,-0.28); a=c.P(x-0.008,y-0.008); b_=c.P(x+0.008,y+0.008); d.ellipse([a,b_],fill=(110,80,56,255) if random.random()<0.6 else (190,150,110,255))
    c.pattern(cap,tw); c.outline(cap)
    pk=bez((-0.40,-0.30),(-0.1,-0.22),(0.30,-0.22),(0.58,-0.30))+bez((0.58,-0.30),(0.2,-0.33),(-0.2,-0.33),(-0.40,-0.30)); c.fill(pk,tuple(int(v*0.62) for v in col)); c.outline(pk,0.8)
def kepi(c,col=(36,60,150)):   # Rick #15 53.8 s US soldier: kepi, flat top tipped forward, gold crossed emblem, black peak
    k=[(-0.48,-0.28)]+bez((-0.48,-0.28),(-0.52,-0.50),(-0.50,-0.70),(-0.40,-0.76))+bez((-0.40,-0.76),(-0.1,-0.80),(0.3,-0.80),(0.40,-0.74))+bez((0.40,-0.74),(0.50,-0.66),(0.52,-0.45),(0.50,-0.28))
    c.shaded(k,col,light=(70,100,200),shade=(20,34,96)); c.outline(k)
    c.line([(-0.10,-0.60),(0.12,-0.48)],(236,188,60),0.9); c.line([(0.10,-0.60),(-0.12,-0.48)],(236,188,60),0.9)
    pk=bez((-0.40,-0.29),(-0.2,-0.20),(0.2,-0.20),(0.42,-0.29))+bez((0.42,-0.29),(0.2,-0.31),(-0.2,-0.31),(-0.40,-0.29)); c.fill(pk,(28,26,34)); c.outline(pk,0.8)
def hardhat(c,col=(246,186,40)):   # Rick #09 19.8 s: yellow hard hat, centre ridge, brim, orange round logo
    brim=bez((-0.60,-0.34),(-0.3,-0.42),(0.3,-0.42),(0.60,-0.34))+bez((0.60,-0.34),(0.62,-0.28),(-0.62,-0.28),(-0.60,-0.34))
    c.shaded(brim,col,shade=(200,140,20),sy=0.4); c.outline(brim)
    d_=bez((-0.48,-0.38),(-0.50,-0.74),(-0.24,-0.84),(0,-0.84))+bez((0,-0.84),(0.24,-0.84),(0.50,-0.74),(0.48,-0.38))
    c.shaded(d_,col,light=(255,226,120),shade=(206,140,20)); c.outline(d_)
    rg=[(-0.07,-0.84),(0.07,-0.84),(0.06,-0.40),(-0.06,-0.40)]; c.fill(rg,(252,206,70)); c.outline(rg,0.5)
    c.dot(0.24,-0.58,0.08,(240,110,40))
def porkpie(c,col=(120,80,46),band=(240,220,180)):   # Rick #05 0.3 s: small brown pork-pie, flat top, cream band, narrow brim
    brim=arc(0,-0.48,0.46,0.07,0,360); c.shaded(brim,col,shade=tuple(int(v*0.7) for v in col),sy=0.5); c.outline(brim)
    cr=[(-0.26,-0.50),(-0.27,-0.74),(0.27,-0.74),(0.26,-0.50)]; c.shaded(cr,col,shade=tuple(int(v*0.7) for v in col)); c.outline(cr)
    b=[(-0.265,-0.60),(0.265,-0.60),(0.262,-0.52),(-0.262,-0.52)]; c.fill(b,band); c.outline(b,0.6)
    t=arc(0,-0.74,0.27,0.035,0,360); c.fill(t,tuple(min(255,int(v*1.3)) for v in col)); c.outline(t,0.6)
def newsboy(c,a=(64,100,170),b=(236,240,248)):   # Rick #03 0.3 s: puffy striped newsboy cap, button, short peak
    cap=bez((-0.52,-0.30),(-0.58,-0.66),(-0.24,-0.80),(0.10,-0.78))+bez((0.10,-0.78),(0.46,-0.74),(0.64,-0.52),(0.58,-0.30))+bez((0.58,-0.30),(0.2,-0.36),(-0.2,-0.36),(-0.52,-0.30))
    c.fill(cap,b)
    def st(d):
        for i in range(-9,10):
            x=i*0.08; d.polygon([c.P(0.04+x*0.2,-0.84),c.P(0.06+x*0.2,-0.84),c.P(x*1.6+0.06,-0.2),c.P(x*1.6+0.02,-0.2)],fill=tuple(a)+(255,))
    c.pattern(cap,st)
    sh=Image.new('RGBA',c.im.size,(0,0,0,0)); ImageDraw.Draw(sh).ellipse([*c.P(0.10,-0.70),*c.P(0.80,-0.10)],fill=(0,0,40,70)); sh=sh.filter(ImageFilter.GaussianBlur(0.1*c.D*c.SS)); c.im.paste(sh,(0,0),ImageChops.multiply(c.mask(cap),sh.split()[3]))
    c.outline(cap); c.dot(0.08,-0.78,0.04,a)
    pk=bez((-0.38,-0.31),(-0.1,-0.22),(0.3,-0.22),(0.56,-0.31))+bez((0.56,-0.31),(0.2,-0.34),(-0.2,-0.34),(-0.38,-0.31)); c.fill(pk,(40,50,90)); c.outline(pk,0.8)
def cowboy(c):   # Rick #07 10.0 s: the G70 hat_v2 drawing re-expressed in kit units
    import importlib.util; pass
HATS.update(straw=straw,visor=visor,flatcap=flatcap,kepi=kepi,hardhat=hardhat,porkpie=porkpie,newsboy=newsboy)
FIT.update(straw=(1.2,0.2),visor=(1.1,0.18),flatcap=(1.15,0.2),kepi=(1.15,0.2),hardhat=(1.1,0.2),porkpie=(1.1,0.1),newsboy=(1.15,0.22))

if __name__=='__main__':
    names=sys.argv[1].split(','); tiles=[]
    for n in names:
        c=Cv(); c.head(); c.sc,c.dy=FIT.get(n,(1,0)); HATS[n](c); im=c.out(); bg=Image.new('RGB',im.size,(150,190,230)); bg.paste(im,(0,0),im)
        ref=Image.open(f'/root/g61/hat/ref/c_{n}.png').resize((im.size[1],im.size[1])); t=Image.new('RGB',(im.size[1]+im.size[0],im.size[1]),'white'); t.paste(ref,(0,0)); t.paste(bg,(im.size[1],0)); tiles.append(t)
    W=max(t.size[0] for t in tiles); H=sum(t.size[1] for t in tiles); sh=Image.new('RGB',(W*2,(H+1)//2+tiles[0].size[1]),'white')
    for i,t in enumerate(tiles): sh.paste(t,((i%2)*W,(i//2)*t.size[1]))
    sh.save(sys.argv[2])
