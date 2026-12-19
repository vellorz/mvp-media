# sth: flat 2D dove FX card (S12 gag result, S17 flyover). White bird, plum ink, olive sprig; wings up.
from PIL import Image, ImageDraw
S=4; W=512; im=Image.new('RGBA',(W*S,W*S),(0,0,0,0)); d=ImageDraw.Draw(im); K=(50,28,42,255); Wt=(252,250,246,255); s=lambda v:int(v*S)
def P(pts,fill): d.polygon([(s(x),s(y)) for x,y in pts],fill=fill,outline=K); d.line([(s(x),s(y)) for x,y in pts+[pts[0]]],fill=K,width=s(9),joint='curve')
P([(200,250),(130,90),(110,150),(150,240),(205,285)],Wt)              # far wing up
P([(150,300),(250,250),(340,250),(400,215),(430,240),(390,280),(330,320),(230,345),(150,340),(90,360),(110,320)],Wt)   # body + tail
d.ellipse([s(380),s(200),s(445),s(262)],fill=Wt,outline=K,width=s(9))                # head
d.polygon([(s(442),s(228)),(s(478),s(238)),(s(442),s(248))],fill=(240,170,60,255),outline=K)   # beak
d.ellipse([s(412),s(220),s(426),s(234)],fill=K)                                      # eye
P([(250,265),(230,60),(300,90),(330,190),(310,275)],Wt)               # near wing up
for k in range(3): d.line([(s(240+k*25),s(120+k*30)),(s(300+k*8),s(150+k*28))],fill=(200,196,200,255),width=s(5))   # feather lines
d.line([(s(470),s(240)),(s(500),s(275))],fill=(90,120,50,255),width=s(7))           # olive sprig in the beak
for x,y in((482,252),(495,268)): d.ellipse([s(x-10),s(y-6),s(x+10),s(y+6)],fill=(120,160,70,255),outline=K,width=s(3))
im.resize((W,W),Image.LANCZOS).save('/root/cc/tex/fx_dove.png'); print('DOVE_OK')
