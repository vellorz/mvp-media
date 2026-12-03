# Amsterdam (Sat Dec 5 2026) cast builder: runs a base cast.py (bcn, or London's 411/412 shaded-tall cast via CAST_BASE)
# with text patches for this video's NEW items. Every patch is labelled; all NEW items are [INFERRED] from Rick refs and named NEW at Gate 2.
#   mitre3d  : bishop's mitre hat3d (red, gold orphrey band + cross), headroom 256 like the top hat
#   bishop   : torso cue: red cope over a white alb, gold orphrey bands down the front; with "long": ankle-length (ported from Strasbourg
#              f4gp4a long robe, rule 329 / 336 robe neck-to-hem 1.6-2.2 H; bodycore.png written for castcheck)
#   props    : crozier (gold shepherd's crook staff), baton (song-leader's stick), book (red picture book), gift (wrapped present)
#   hair     : bob / ponytail / topbun (owner-approved M1/M2/M3, ported from Strasbourg)
import os, sys
BASE = os.environ.get('CAST_BASE', '/root/cc/src/cast.py')
src = open(BASE).read()

def sub(anchor, new, before=True, count=1):
    global src
    assert src.count(anchor) >= 1, ('anchor missing', anchor[:60])
    i = src.index(anchor)
    src = src[:i] + new + src[i:] if before else src[:i + len(anchor)] + new + src[i + len(anchor):]

# ---- mitre + hairroom: patch the expressions module right after it is imported
sub("import expressions as X", r'''
import ams_ext as _AX; _AX.install(X)
''', before=False)

# ---- women's approved hair (M2 ponytail, M3 top bun; M1 bob is drawn by London's rig411_412 cast.py, else added here)
if "hs=='bob'" not in src:
    sub("    if hs=='perm':", "    if hs=='bob': d.rounded_rectangle([96,190,928,760],250,fill=hair,outline=K,width=OUT)   # ams<-sb: M1 chin-length bob\n")
sub("    if hs=='perm':", "    if hs=='ponytail': d.ellipse([800,330,1000,640],fill=hair,outline=K,width=OUT); d.ellipse([850,300,930,380],fill=dk(hair,0.7),outline=K,width=10)   # ams<-sb: M2\n")
sub("    if HD: X.hairdo(d,HD,hair,K,dx=TD//3)", """    if hs in('ponytail','topbun'):   # ams<-sb (owner-approved M2/M3)
        if hs=='topbun': d.ellipse([392,30,632,250],fill=hair,outline=K,width=OUT)
        d.chord([150,150,874,440],180,360,fill=hair,outline=K,width=OUT)
""")

# ---- bishop cue detail on the torso (clipped to the garment like every cue)
sub("    # clip detail to the garment, paste", '''    if cue=='bishop':   # ams NEW [INFERRED]: white alb shows down the centre between gold orphrey bands; red cope either side
        dd.polygon(_S([(400-70,y0-10),(400+70,y0-10),(400+80,y1+40),(400-80,y1+40)]),fill=(244,240,230,255))
        for sx in(-1,1):
            dd.polygon(_S([(400+sx*70,y0-10),(400+sx*112,y0-10),(400+sx*124,y1+40),(400+sx*80,y1+40)]),fill=(226,184,80,255))
            dd.line(_S([(400+sx*70,y0-10),(400+sx*80,y1+40)]),fill=K,width=s(6)); dd.line(_S([(400+sx*112,y0-10),(400+sx*124,y1+40)]),fill=K,width=s(6))
            for k in range(5): yy=y0+60+k*80; dd.ellipse([s(400+sx*92-9),s(yy-9),s(400+sx*92+9),s(yy+9)],fill=(176,40,40,255))
        for k in range(3): dd.line(_S([(400,y0+120+k*120),(400,y0+170+k*120)]),fill=(214,208,196,255),width=s(5))
''')

# ---- long garment over the legs (Strasbourg port) + bishop bands on the skirt; drawn after the outline of the torso
LONG = '''    if c.get('long'):   # ams<-sb (rule 329, Rick 10#0757 robe / 10#0587 dress): ankle-length garment over the legs, only the shoes show
        gma=np.asarray(gm)>0; ys_=y1-90; row=np.where(gma[s(ys_)])[0]; xl,xr=row[0]/SS,row[-1]/SS
        yb_=_my(950) if '_my' in globals() else 950; yb_=ys_+(yb_-ys_)*0.86; fl=46   # ams r4: LEGX 200 made the robe 2.41 H, 0.86 brings it inside 1.6-2.2 H (shoes + lower shins show)   # ams: hem follows London's leg stretch (rule 412)
        col_=tuple(c.get('skirt',c['coat']))+(255,)
        SKP=[(xl,ys_)]+[(xl-fl*t**1.6,ys_+(yb_-ys_)*t) for t in [i/12 for i in range(1,13)]]+[(xr+fl*t**1.6,ys_+(yb_-ys_)*t) for t in [i/12 for i in range(12,0,-1)]]+[(xr,ys_)]
        d.polygon(_S(SKP),fill=col_)
        d.polygon(_S([(xl,ys_),(xl-fl*0.6,yb_),(xl+(xr-xl)*0.3,yb_),(xl+(xr-xl)*0.24,ys_)]),fill=dk(col_,0.74))
        for k in range(5):
            t=(k+0.5)/5; xt=xl+(xr-xl)*t; xb=xl-fl+(xr-xl+2*fl)*t; d.line(_S([(xt,ys_+30),(xb,yb_-12)]),fill=dk(col_,0.55),width=s(6))
        if cue=='bishop':   # white alb in the middle, gold bands, red cope at the sides falling to the hem
            d.polygon(_S([(400-80,ys_),(400+80,ys_),(400+96,yb_),(400-96,yb_)]),fill=(244,240,230,255))
            for k in range(3): d.line(_S([(400-40+k*40,ys_+40),(400-48+k*48,yb_-14)]),fill=(214,208,196,255),width=s(5))
            for sx in(-1,1):
                d.polygon(_S([(400+sx*80,ys_),(400+sx*124,ys_),(400+sx*142,yb_),(400+sx*96,yb_)]),fill=(226,184,80,255))
                d.line(_S([(400+sx*80,ys_),(400+sx*96,yb_)]),fill=K,width=s(6)); d.line(_S([(400+sx*124,ys_),(400+sx*142,yb_)]),fill=K,width=s(6))
        if '_shade411' in globals():   # rule 411: the skirt gets the same cylinder falloff + rim as the torso
            skm=Image.new('L',im.size,0); ImageDraw.Draw(skm).polygon(_S(SKP),fill=255); im=_shade411(im,skm,c,ys_,0,0,yb_); d=ImageDraw.Draw(im)
        d.line(_S(SKP+[SKP[0]]),fill=K,width=s(BOUT),joint='curve')
    if cue=='bishop':   # ams NEW: small gold clasp (morse) at the neck, plain (no emblem)
        d.ellipse([s(400-34),s(y0+14),s(400+34),s(y0+82)],fill=(226,184,80,255),outline=K,width=s(6))
'''
i = src.index("    d.line(_S(pts+[pts[0]]),fill=K,width=s(BOUT),joint='curve')\n    return im.resize((800,")
j = i + len("    d.line(_S(pts+[pts[0]]),fill=K,width=s(BOUT),joint='curve')\n")
src = src[:j] + LONG + src[j:]

# ---- props (arm canvas 400 x 900, mitten centre (200, 712))
sub("    if prop in ('box','bag','paper','megaphone','camera'): mitt()", '''    if prop=='crozier':   # ams NEW [INFERRED]: gold shepherd's crook taller than the saint, held upright; crook curls outward at the top
        G_=(226,184,80,255); d.line([200,900,200,150],fill=K,width=30); d.line([200,900,200,150],fill=G_,width=18)
        d.arc([200,40,340,180],180,90,fill=K,width=30); d.arc([200,40,340,180],180,90,fill=G_,width=18)
        d.ellipse([300,150,340,190],fill=G_,outline=K,width=6); d.ellipse([182,300,218,336],fill=G_,outline=K,width=6); mitt()
    if prop=='baton':   # ams NEW: thin white stick for leading the song, pointing up and out
        d.line([186,690,385,885],fill=K,width=20); d.line([186,690,385,885],fill=(246,242,232,255),width=10); mitt()   # owner Nov 30 (props held the way they work): the stick leaves the fist and points AWAY from the forearm, butt end just showing behind the mitten
    if prop=='book':   # ams: the 1850 picture book: red cover, gold title band, cream page edge (no lettering: legible at a glance as a book)
        d.rectangle([110,690,300,880],fill=(176,40,40,255),outline=K,width=10); d.rectangle([290,702,312,868],fill=(246,236,210,255),outline=K,width=5)
        d.rectangle([130,740,280,770],fill=(226,184,80,255),outline=K,width=4); d.rectangle([150,790,260,850],fill=(150,190,220,255),outline=K,width=4); mitt()
    if prop=='gift':   # ams<-sb: wrapped present with ribbon and bow
        d.rectangle([100,730,300,890],fill=(40,110,190,255),outline=K,width=10); d.rectangle([186,730,214,890],fill=(240,200,60,255)); d.rectangle([100,796,300,824],fill=(240,200,60,255))
        d.ellipse([140,690,200,740],fill=(240,200,60,255),outline=K,width=6); d.ellipse([200,690,260,740],fill=(240,200,60,255),outline=K,width=6); mitt()
''')
# BEND for long staff props: keep the crozier near upright like the musket/oar
_b=src.index("BEND={"); _e=src.index("\n",_b)+1; src=src[:_e]+"BEND.update({'crozier':0,'baton':14,'book':22,'gift':25})\n"+src[_e:]

# ---- castcheck core body for long garments
sub("        body(n).save(f'{T}{n}_body.png'); body(n,1).save(f'{T}{n}_bodyw1.png'); body(n,2).save(f'{T}{n}_bodyw2.png')", '''
        if c.get('long'):   # castcheck: same rig without the ankle-length skirt, to measure torso/legs under the garment
            c['long']=False; body(n).save(f'{T}{n}_bodycore.png'); c['long']=True''', before=False)

# ---- r14 (owner Dec 1, lookcheck row 28 legs 12-15 px per 200 px head = rule 331 6-7.5 % of head width): every leg tube was drawn
# 54-61 px on the 800 px card, which measured 26-33 per 200 px head on the mask (about twice Rick's). All leg tubes scale by 0.48:
# body/split 54/34 -> 26, walk/run/turn 61 -> 29; the trouser fill keeps a 6 px ink edge each side. Feet unchanged.
for _a, _b in (("    LW=54   # rule 336a", "    LW=26   # r14 row 28 (was 54)   # rule 336a"),
               ("y1=_sil(kind)[4]; LW=34", "y1=_sil(kind)[4]; LW=26"),
               ("width=s(LW-14),joint='curve')   # r6det", "width=s(LW-12),joint='curve')   # r6det"),
               ("width=s_(LW-16),joint='curve')", "width=s_(LW-12),joint='curve')")):
    assert _a in src, ('r14 anchor', _a); src = src.replace(_a, _b)
assert src.count("LW=61") == 4, src.count("LW=61"); src = src.replace("LW=61", "LW=29")
# ---- r14b (row 10): the vest's white shirt V was ~40 % of the torso, so the measurer's dominant colour was a shirt the grade clips flat;
# Rick's vests show a narrow shirt strip. V narrowed (top 400+-100 -> +-58, waist +-20 -> +-12) so the vest cloth dominates.
for _a, _b in (("dd.polygon(_S([(400-100,y0),(400+100,y0),(400+80,y1),(400-80,y1)]),fill=(240,238,232,255))",
                "dd.polygon(_S([(400-58,y0),(400+58,y0),(400+40,y1),(400-40,y1)]),fill=(240,238,232,255))"),
               ("dd.polygon(_S([(400+sx*100,y0-10),(400+sx*20,y0+260),(400+sx*20,y1),(400+sx*260,y1),(400+sx*260,y0-10)]),fill=dk(R,0.8),outline=K,width=s(7))",
                "dd.polygon(_S([(400+sx*58,y0-10),(400+sx*12,y0+220),(400+sx*12,y1),(400+sx*260,y1),(400+sx*260,y0-10)]),fill=dk(R,0.8),outline=K,width=s(7))")):
    assert _a in src, ('r14b anchor', _a[:50]); src = src.replace(_a, _b)
# ---- r14b (row 28): per-character leg scale; the teacher's head card is smaller than the others', his 26 px legs read 15-17 per 200 px head
_LEGK = {'teach': 0.92}   # r15 0.82 read 11.2-11.7 (target 12-15)
src = src.replace("LW=26   # r14 row 28", "LW=round(26*%r.get(name,1.0))   # r14b per-cast; r14 row 28" % _LEGK)
src = src.replace("y1=_sil(kind)[4]; LW=26", "y1=_sil(kind)[4]; LW=round(26*%r.get(name,1.0))" % _LEGK)
src = src.replace("LW=29", "LW=round(29*%r.get(name,1.0))" % _LEGK)
# ---- r18 (row 10, real lighting fault): the cards were shaded for light from the upper RIGHT (left cel crescent, left 12 % falloff, right
# rim) while every Amsterdam setup keys from the LEFT (compositor rim/ink rule 434f, lamps), so torsos were dark on both sides and the
# measured falloff swung 2-30 %. Mirrored to one consistent key-left model: crescent + falloff on the right, rim on the left.
for _a, _b in (("xl,xr=cols[0],cols[-1]; u=(np.arange(W)-(xl+xr)/2)/max(1,(xr-xl)/2)",
                "xl,xr=cols[0],cols[-1]; u=-(np.arange(W)-(xl+xr)/2)/max(1,(xr-xl)/2)   # r18 key-left: -1 right (shadow) .. +1 left (lit)"),
               ("sh=[(400-260,0)]+[(400-60-int(40*math.sin(math.pi*t)), int(H1*t)) for t in [i/20 for i in range(21)]]+[(400-260,H1)]",
                "sh=[(400+260,0)]+[(400+60+int(40*math.sin(math.pi*t)), int(H1*t)) for t in [i/20 for i in range(21)]]+[(400+260,H1)]   # r18 key-left"),
               ("dd.polygon(_S([(400+w0-16,y0+40),(400+w0+30,y0+40),(400+w0+30+(w1-w0)*0.5+40,(y0+y1)/2),(400+w1+40,y1),(400+w1-22,y1),(400+(w0+w1)/2+24-19,(y0+y1)/2)]),fill=rim)",
                "dd.polygon(_S([(400-w0+16,y0+40),(400-w0-30,y0+40),(400-w0-30-(w1-w0)*0.5-40,(y0+y1)/2),(400-w1-40,y1),(400-w1+22,y1),(400-(w0+w1)/2-24+19,(y0+y1)/2)]),fill=rim)   # r18 key-left")):
    assert _a in src, ('r18 anchor', _a[:50]); src = src.replace(_a, _b)
open('/root/cc/src/_cast_ams_built.py', 'w').write(src)
sys.path.insert(0, '/root/cc/src')
g = {'__name__': '__main__', '__file__': '/root/cc/src/_cast_ams_built.py'}
exec(compile(src, '/root/cc/src/_cast_ams_built.py', 'exec'), g)
