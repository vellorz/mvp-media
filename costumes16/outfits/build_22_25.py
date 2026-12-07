"""C16 outfit library, fork L2: named roles of Rick #22 (fort) and #25 (samurai camp), traced by eye off FRONT 1080 frames
(gridded crops in /home/user/c16/l2/crops). rick_outfits format: u,v over the torso box (v=0 collar, v=1 hem).
'c16' = costume notes for cast.json (sil16 class, hat fn from costumes16/hats or 'NEW: ...', hair/face, accessories).
Run: python3 build_22_25.py  -> lib_22_25.json"""
import json, os
G=(236,196,64); K=(30,22,28); W=(246,244,238); SILV=(206,208,214)
def R(u0,v0,u1,v1,fill,ink=5): return {'poly':[[u0,v0],[u1,v0],[u1,v1],[u0,v1]],'fill':list(fill),'ink':ink}
def P(pts,fill,ink=5): return {'poly':[list(p) for p in pts],'fill':list(fill),'ink':ink}
def L(pts,w,col,ink=False): return {'line':[list(p) for p in pts],'w':w,'col':list(col),'ink':ink}
def D(u,v,r,fill,ink=4): return {'dot':[u,v],'r':r,'fill':list(fill),'ink':ink}
def belt(v0,v1,col,buck,u=0.5,bw=0.12,ink=4):
    return [R(-0.02,v0,1.02,v1,col,ink), R(u-bw/2,v0-0.012,u+bw/2,v1+0.012,buck,ink), R(u-bw/4,v0+0.012,u+bw/4,v1-0.012,K,0)]
def dash(a,b,n,w,col):   # dashed stitch line a->b
    out=[]
    for k in range(n):
        t0=k/n; t1=t0+0.55/n; out.append(L([(a[0]+(b[0]-a[0])*t0,a[1]+(b[1]-a[1])*t0),(a[0]+(b[0]-a[0])*t1,a[1]+(b[1]-a[1])*t1)],w,col))
    return out
def quilt(col,sp=0.14,w=0.006,u0=0.0,u1=1.0,v0=0.0,v1=1.0):   # diamond quilting = two diagonal families, clipped by the garment mask
    out=[]; k=-2.0
    while k<2.0:
        out.append(L([(u0+k,v0),(u0+k+(v1-v0),v1)],w,col)); out.append(L([(u0+k,v1),(u0+k+(v1-v0),v0)],w,col)); k+=sp
    return out
O={}
BRN=(118,74,42); DBRN=(84,52,32)

# ---------------- #22 fort ----------------
# commander #22 t10.3 FRONT (also t49.3 3/4): navy brigandine with a gold stud grid, three brown buckled straps on his left (viewer right),
# brown belt + gold buckle at ~56 %, studded navy below, red pleated skirt from 82 % with a dark-red top band; full brown beard over the collar
c=(52,68,118); d=[]
for j in range(10):
    v=0.06+j*0.075
    if 0.53<v<0.62: continue
    for i in range(9):
        u=0.08+i*0.105+(0.05 if j%2 else 0)
        if u<0.96 and not (0.66<u<0.86 and any(abs(v-sv)<0.04 for sv in (0.18,0.33,0.48))): d.append(D(u,v,0.016,G,2))
for sv in (0.18,0.33,0.48): d+= [R(0.64,sv-0.018,0.90,sv+0.018,BRN,3), R(0.72,sv-0.026,0.78,sv+0.026,G,3)]
d+= belt(0.545,0.595,BRN,G,u=0.75,bw=0.08)
d+= [R(-0.02,0.82,1.02,1.02,(182,50,52),5), R(-0.02,0.82,1.02,0.85,(112,30,36),0)]
for u in (0.12,0.24,0.36,0.48,0.60,0.72,0.84): d.append(L([(u,0.86),(u+0.01,1.0)],0.008,(140,36,42)))
O['commander22']={'src':'#22 t10.3 FRONT (L2 trace; t49.3 3/4 agrees)','base':list(c),'details':d,
  'finish':{'vgrad':8,'add':[{'fold':[[0.30,0.86],[0.28,1.0]],'col':[140,36,42]},{'fold':[[0.68,0.86],[0.70,1.0]],'col':[140,36,42]}]},
  'c16':{'sil':'skirt_flare','hat':'hats_soft.kettle (steel dome, gold rivet band, red fan crest) - exact role of kettle',
         'hair':'brown hair under the helmet','face':'full brown beard, bushy, covers the collar and the top 12 % of the torso',
         'accessories':['torch (t49.3)']}}
# commander 3/4-L (t49.3): front stud grid compressed to the viewer-left 70 %, straps + belt buckle move to the near edge
d=[]
for j in range(10):
    v=0.06+j*0.075
    if 0.53<v<0.62: continue
    for i in range(8):
        u=0.05+i*0.085+(0.04 if j%2 else 0)
        if u<0.68: d.append(D(u,v,0.015,G,2))
for sv in (0.18,0.33,0.48): d+= [R(0.66,sv-0.018,0.82,sv+0.018,BRN,3), R(0.70,sv-0.026,0.75,sv+0.026,G,3)]
d+= belt(0.545,0.595,BRN,G,u=0.50,bw=0.08)
d+= [R(-0.02,0.82,1.02,1.02,(182,50,52),5), R(-0.02,0.82,1.02,0.85,(112,30,36),0)]
for u in (0.10,0.20,0.30,0.40,0.50,0.60): d.append(L([(u,0.86),(u+0.01,1.0)],0.008,(140,36,42)))
O['commander22@qL']={'src':'#22 t49.3 3/4-L (L2 trace)','base':list(c),'details':d}

# inventor #22 t30.3 near-front (3/4-L; t10.3 agrees): crimson quilted tunic (diamond quilting), cross-over front edge from his right
# shoulder curving to a vertical closure left of centre, white dashed stitching along it, brown belt + brass buckle, mallet on the belt
c=(184,50,76); qc=(140,34,58)
d=quilt(qc,0.13,0.005)
d+= [P([(0.22,0.0),(0.40,0.0),(0.44,0.16),(0.44,1.02),(0.36,1.02),(0.36,0.18)],(160,40,64),5)]
d+= dash((0.47,0.06),(0.47,0.98),12,0.012,W)
d+= belt(0.66,0.71,BRN,(214,170,90),u=0.60,bw=0.10)
O['inventor22']={'src':'#22 t30.3 near-FRONT 3/4-L (L2 trace; t10.3 agrees)','base':list(c),'details':d,
  'finish':{'vgrad':8,'add':[{'fold':[[0.18,0.75],[0.16,1.0]]},{'fold':[[0.80,0.75],[0.84,1.0]]}]},
  'c16':{'sil':'tunic_flare','hat':None,'hair':'curly brown mop','face':'clean, heavy-lidded',
         'accessories':['white cloth headband (flat, cream, slight wear marks) - 2D band, not a 3D hat','wooden mallet hung on the belt']}}
d=quilt(qc,0.12,0.005)
d+= [P([(0.10,0.0),(0.26,0.0),(0.30,0.16),(0.30,1.02),(0.22,1.02),(0.22,0.18)],(160,40,64),5)]
d+= dash((0.33,0.06),(0.33,0.98),12,0.012,W)
d+= belt(0.66,0.71,BRN,(214,170,90),u=0.45,bw=0.09)
O['inventor22@qL']={'src':'#22 t30.3 3/4-L (L2 trace)','base':list(c),'details':d}

# green soldier #22 t7.3 FRONT (t34.3 same kit, kettle hat): sage tunic, dark placket slit with 3 small buttons, belt + silver square buckle
# at 42 %, flares below the belt with vertical pleat lines
c=(130,152,112); pl=(96,116,80)
d=[L([(0.50,0.0),(0.50,0.24)],0.012,K,True)]+[D(0.50,v,0.018,(60,70,50),2) for v in (0.07,0.13,0.19)]
for u in (0.18,0.34,0.66,0.82): d.append(L([(u,0.05),(u-0.03 if u<0.5 else u+0.03,1.0)],0.008,pl))
d+= belt(0.40,0.45,BRN,SILV,u=0.50,bw=0.10)
O['soldier22_green']={'src':'#22 t7.3 FRONT (L2 trace; t34.3 = darker green variant)','base':list(c),'details':d,
  'finish':{'vgrad':8,'add':[{'pattern':'rib','region':[[0,0.46],[1,0.46],[1,1],[0,1]],'sp':0.07,'r':0.006}]},
  'c16':{'sil':'tunic_flare','hat':'hats_soft.kettle WITHOUT crest, brim widened to ~1.5 D, rivet band steel not gold (t34.3) - param variant',
         'hair':'brown, short','face':'plain','accessories':['short sword']}}
# blue soldier #22 t7.3 FRONT: blue tunic, darker cross-over front panel from his right shoulder to a centre closure, belt + silver buckle
c=(64,100,146); dp=(46,74,112)
d=[P([(0.18,0.0),(0.40,0.0),(0.54,0.18),(0.54,1.02),(0.44,1.02),(0.44,0.22)],dp,5)]
d+= belt(0.44,0.49,BRN,SILV,u=0.52,bw=0.10)
O['soldier22_blue']={'src':'#22 t7.3 FRONT (L2 trace)','base':list(c),'details':d,
  'finish':{'vgrad':8,'add':[{'fold':[[0.22,0.52],[0.18,1.0]]},{'fold':[[0.80,0.52],[0.84,1.0]]}]},
  'c16':{'sil':'tunic_flare','hat':'NEW: white cloth coif / skullcap (round, hugs the skull, brown hair fringe below)',
         'hair':'light brown fringe','face':'plain','accessories':['short sword']}}
# gambeson #22 t49.3 FRONT: cream quilted gambeson, vertical channel quilting, belt + silver buckle, leather pouch on his left hip
c=(240,230,212); qq=(204,192,170)
d=[L([(u,0.0),(u+(0.02 if u>0.5 else -0.02),1.0)],0.007,qq) for u in (0.14,0.28,0.42,0.58,0.72,0.86)]
d+= [L([(0.30,0.0),(0.50,0.07),(0.70,0.0)],0.008,qq)]
d+= belt(0.44,0.49,BRN,SILV,u=0.50,bw=0.10)+[R(0.06,0.50,0.20,0.66,(150,104,60),4)]
O['gambeson22']={'src':'#22 t49.3 FRONT (L2 trace)','base':list(c),'details':d,'finish':{'vgrad':6},
  'c16':{'sil':'capsule_r','hat':None,'hair':'curly dark brown','face':'plain, flat mouth',
         'accessories':['white cloth headband (as inventor22)','leather pouch']}}
# enemy army #22 t40.3 close + t45.3 crowd: mustard-yellow tunic, small black double chevron on the chest, brown belt + silver buckle,
# matching kite shield (yellow, black double chevron, white boss)
c=(222,164,40); ch=(30,24,22)
d=[P([(0.40,0.20),(0.50,0.28),(0.60,0.20),(0.60,0.25),(0.50,0.33),(0.40,0.25)],ch,0),
   P([(0.40,0.29),(0.50,0.37),(0.60,0.29),(0.60,0.34),(0.50,0.42),(0.40,0.34)],ch,0),
   L([(0.10,0.02),(0.08,1.0)],0.010,(176,124,30)),L([(0.90,0.02),(0.92,1.0)],0.010,(176,124,30))]
d+= belt(0.60,0.65,BRN,SILV,u=0.50,bw=0.09)
O['enemy22_yellow']={'src':'#22 t40.3 FRONT close + t45.3 crowd (L2 trace)','base':list(c),'details':d,'finish':{'vgrad':8},
  'c16':{'sil':'tunic_flare','hat':'NEW: steel conical helmet, short top spike, gold rivet band, steel neck/ear guard flaps',
         'hair':'black, short','face':'plain; some bearded','accessories':['yellow kite shield, black double chevron, white boss','spear']}}
# warlord #22 t40.3 (small, on the palanquin under a yellow parasol) INFERRED: black lamellar with grey cord rows (brick ticks),
# red cord band at ~70 %
c=(52,48,52); cd=(104,96,100)
d=[]
for k in range(12):
    v=0.06+k*0.08; d.append(L([(0.0,v),(1.0,v)],0.008,cd))
    for i in range(7): u=0.07+i*0.14+(0.07 if k%2 else 0); d.append(L([(u,v),(u,v+0.08)],0.006,cd))
d+= [R(-0.02,0.70,1.02,0.75,(190,52,56),0)]
O['warlord22']={'src':'#22 t40.3 small FRONT (L2 trace, INFERRED - only seen small)','base':list(c),'details':d,'finish':{'vgrad':6},
  'c16':{'sil':'capsule_r','hat':'NEW: black kabuto (domed, wide flared neck guard) with gold crescent horns (kuwagata) and gold mon',
         'hair':'black','face':'shouting','accessories':['yellow parasol with red tassels (attendant held)','palanquin']}}

# ---------------- #25 samurai camp ----------------
# captain #25 t16.3 FRONT: purple robe, cream inner panel (cross collar) left of centre, red sash with a bow at his right (viewer left)
c=(132,44,96); cr=(244,216,160); sa=(208,42,40)
d=[P([(0.22,0.0),(0.56,0.0),(0.52,1.02),(0.26,1.02)],cr,5), L([(0.26,0.0),(0.40,0.20)],0.010,(200,170,120)),L([(0.52,0.0),(0.40,0.20)],0.010,(200,170,120))]
d+= [R(-0.02,0.38,1.02,0.47,sa,5), P([(0.16,0.42),(0.02,0.36),(0.02,0.50)],sa,4), P([(0.16,0.42),(0.30,0.36),(0.30,0.50)],sa,4),
     D(0.16,0.42,0.03,(176,30,30),4), P([(0.14,0.44),(0.10,0.66),(0.16,0.63)],sa,4), P([(0.18,0.44),(0.24,0.64),(0.19,0.66)],sa,4)]
O['captain25']={'src':'#25 t16.3 FRONT (L2 trace)','base':list(c),'details':d,
  'finish':{'vgrad':8,'add':[{'fold':[[0.70,0.52],[0.72,1.0]]},{'fold':[[0.86,0.10],[0.88,0.36]]}]},
  'c16':{'sil':'capsule_r','hat':'NEW: red domed official hat, black flat brim, red fringe band, teal-green feather plume on a gold knob',
         'hair':'black','face':'heavy-lidded, thin black moustache + small goatee','accessories':[]}}
# samurai (lamellar) #25 t30.3 FRONT (t48.3 close agrees): orange-red lamellar rows with thin black lacing lines and vertical plate ticks,
# two black cord bands of white dots + one at the hem, black collar with slate-blue shoulder cords
c=(220,74,40); bl=(36,30,36)
d=[R(-0.02,-0.02,1.02,0.10,bl,0), L([(0.26,0.0),(0.30,0.14)],0.04,(74,89,128),True), L([(0.74,0.0),(0.70,0.14)],0.04,(74,89,128),True)]
for v in (0.17,0.23,0.43,0.49,0.63,0.69,0.83): d.append(L([(0.0,v),(1.0,v)],0.006,(130,36,22)))
for v0,v1 in ((0.27,0.34),(0.53,0.60),(0.73,0.80),(0.92,1.02)):
    d.append(R(-0.02,v0,1.02,v1,bl,0))
    for i in range(7): d.append(D(0.08+i*0.14,(v0+min(v1,0.98))/2,0.022,W,0))
O['samurai25_lamellar']={'src':'#25 t30.3 FRONT (L2 trace; t48.3 close agrees)','base':list(c),'details':d,
  'finish':{'vgrad':6,'add':[{'pattern':'rib','region':[[0,0.10],[1,0.10],[1,1.0],[0,1.0]],'sp':0.07,'r':0.006,'over':0}]},
  'c16':{'sil':'capsule_r','hat':None,'hair':'chonmage: shaved pate, black side hair, small black topknot','face':'sleepy/content',
         'accessories':['black bomb','fuse coil']}}
# tall white hat #25 t42.3 FRONT: off-white robe, black cross collar, centre panel = orange lamellar strip with black dotted bands
c=(240,234,222); pn=(224,80,36)
d=[L([(0.30,0.0),(0.50,0.14),(0.70,0.0)],0.03,bl,True), R(0.38,0.14,0.62,1.02,pn,5)]
for v0,v1 in ((0.30,0.36),(0.52,0.58),(0.76,0.82)):
    d.append(R(0.38,v0,0.62,v1,bl,0)); d+= [D(u,(v0+v1)/2,0.016,W,0) for u in (0.43,0.50,0.57)]
O['whitehat25']={'src':'#25 t42.3 FRONT (L2 trace)','base':list(c),'details':d,
  'finish':{'vgrad':6,'add':[{'fold':[[0.18,0.30],[0.16,1.0]]},{'fold':[[0.82,0.30],[0.84,1.0]]}]},
  'c16':{'sil':'capsule_r','hat':'NEW: tall white cone (eboshi-like, ~2.2 D tall, rounded tip) on a small flat white brim with a thin dark band',
         'hair':'black, short at the sides','face':'serious','accessories':['silver crook cane']}}
# antler general #25 t57.3 FRONT: black lamellar, gold cord rows with gold rivet dots, big gold hexagon mon on the chest
c=(48,40,44); gd=(210,162,68)
d=[]
for k,v in enumerate((0.10,0.20,0.48,0.58,0.68,0.78,0.88)):
    d.append(L([(0.0,v),(1.0,v)],0.010,gd))
    for i in range(6): d.append(D(0.10+i*0.16+(0.08 if k%2 else 0),v+0.045,0.016,gd,0))
d+= [P([(0.50,0.24),(0.60,0.29),(0.60,0.40),(0.50,0.45),(0.40,0.40),(0.40,0.29)],gd,4),
     P([(0.50,0.29),(0.55,0.315),(0.55,0.375),(0.50,0.40),(0.45,0.375),(0.45,0.315)],c,3)]
O['general25_antler']={'src':'#25 t57.3 FRONT (L2 trace)','base':list(c),'details':d,'finish':{'vgrad':4},
  'c16':{'sil':'capsule_r','hat':'NEW: black kabuto, gold-edged brim, gold hex crest plate, tall branching gold antlers (2 x 4 tines, ~1.4 D tall)',
         'hair':'black, under the helmet','face':'black moustache + chin beard, worried brows, sweat drop',
         'accessories':['wooden mallet (raised)']}}
# bomb maker #25 t7.3 FRONT: mint kimono with darker teal vertical stripes, white under-collar V, brown cord strap down his left side
c=(104,196,176); st=(62,146,130)
d=[L([(u,0.0),(u,1.0)],0.020,st) for u in (0.08,0.20,0.32,0.44,0.56,0.68,0.80,0.92)]
d+= [P([(0.40,0.0),(0.60,0.0),(0.50,0.10)],W,4), L([(0.40,0.0),(0.50,0.10),(0.62,0.0)],0.008,(40,100,90))]
d+= [L([(0.86,0.06),(0.80,0.50),(0.70,0.94)],0.025,(150,104,50),True)]
O['bombmaker25']={'src':'#25 t7.3 FRONT (L2 trace; obi not visible in this frame - not drawn)','base':list(c),'details':d,'finish':{'vgrad':6},
  'c16':{'sil':'capsule_r','hat':None,'hair':'chonmage: black side hair, small topknot with a gold pin/comb','face':'bored, heavy-lidded',
         'accessories':['black round bomb on the cord']}}
# headband samurai #25 t36.3 crowd FRONT-ish: brown lacquer lamellar, darker lacing rows, rows of black studs
c=(132,80,52); lc=(92,54,34)
d=[]
for v in (0.12,0.26,0.40,0.54,0.68,0.82): d.append(L([(0.0,v),(1.0,v)],0.010,lc))
for v in (0.19,0.47,0.75): d+= [D(0.10+i*0.13,v,0.02,(40,28,24),0) for i in range(7)]
O['headband25']={'src':'#25 t36.3 crowd FRONT (L2 trace, INFERRED - small, half-hidden)','base':list(c),'details':d,'finish':{'vgrad':6},
  'c16':{'sil':'capsule_r','hat':'NEW: hachimaki - white cloth band with a red front patch, knot + short tails at the side (2D band OK)',
         'hair':'black','face':'grinning, scheming brows','accessories':[]}}

out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib_22_25.json')
json.dump(O,open(out,'w'),indent=1); print(out,len(O),list(O))
