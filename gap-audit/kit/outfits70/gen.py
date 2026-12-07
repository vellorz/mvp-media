"""G70 uniform traces (front view) in rick_outfits.json format. u,v over Rick's torso box (v=0 collar, v=1 hem)."""
import json
G=(236,196,64); K=(30,22,28); W=(246,244,238)
def R(u0,v0,u1,v1,fill,ink=5): return {'poly':[[u0,v0],[u1,v0],[u1,v1],[u0,v1]],'fill':list(fill),'ink':ink}
def P(pts,fill,ink=5): return {'poly':[list(p) for p in pts],'fill':list(fill),'ink':ink}
def L(pts,w,col,ink=False): return {'line':[list(p) for p in pts],'w':w,'col':list(col),'ink':ink}
def D(u,v,r,fill,ink=4): return {'dot':[u,v],'r':r,'fill':list(fill),'ink':ink}
O={}
# cowboy duster #07 t10.0: open tan coat, teal shirt, dashed stitches on both fronts, brass buttons on the right front
c=(150,104,60); sh=(40,170,160)
d=[P([(0.30,0.0),(0.70,0.0),(0.66,1.0),(0.34,1.0)],sh,6)]
for x0,x1 in((0.24,0.27),(0.73,0.76)):
    for k in range(7): v=0.08+k*0.13; d.append(L([((x0+x1)/2,v),((x0+x1)/2,v+0.06)],0.012,(214,170,110)))
for v in(0.42,0.62,0.82): d.append(D(0.80,v,0.045,G))
O['cowboy']={'src':'#07 t10.0 FRONT (G70 trace)','base':list(c),'details':d}
# gunslinger #07 t0.3: red shirt, white fringe ticks on a curved yoke + a second row, black belt with yellow bullet loops
c=(214,40,40); d=[]
for k in range(9):
    u=0.12+k*0.095; v=0.30+0.06*abs(u-0.5)*-1+0.03
    d.append(L([(u,v),(u,v+0.09)],0.026,W))
for k in range(8):
    u=0.16+k*0.1; d.append(L([(u,0.55),(u,0.63)],0.026,W))
d.append(R(0.0,0.84,1.0,0.95,(24,20,24),0))
for k in range(7): d.append(R(0.12+k*0.11,0.86,0.16+k*0.11,0.93,(230,190,60),3))
O['gunslinger']={'src':'#07 t0.3 FRONT (G70 trace)','base':list(c),'details':d}
# conductor #03 t23.3: navy coat, round collar seam, single gold button column, dark placket line, pocket flap, black belt + gold box buckle
c=(40,66,140); d=[L([(0.50,0.05),(0.50,0.78)],0.01,(28,40,90)),L([(0.18,0.06),(0.5,0.14),(0.82,0.06)],0.012,(28,40,90))]
for v in(0.16,0.32,0.48,0.64): d.append(D(0.50,v,0.045,G))
d.append(R(0.70,0.40,0.86,0.56,(36,58,128),4))
d.append(R(0.0,0.80,1.0,0.90,(24,20,24),0)); d.append(R(0.42,0.78,0.58,0.92,G,5))
O['conductor']={'src':'#03 t23.3 FRONT (G70 trace)','base':list(c),'details':d}
# pirate captain #15 t13.3: maroon coat, white shirt sliver in a narrow V, gold sash band at the hem
c=(132,30,52); d=[P([(0.36,0.0),(0.58,0.0),(0.50,0.42)],W,5),L([(0.48,0.0),(0.52,0.40)],0.01,(90,18,36)),R(0.0,0.80,1.0,0.94,(240,180,40),5)]
O['pirate_capt']={'src':'#15 t13.3 FRONT (G70 trace)','base':list(c),'details':d}
# navy captain #04 t8.3: navy coat, white collar, gold epaulettes, two gold button columns, red band near the hem
c=(36,64,170); d=[P([(0.30,0.0),(0.70,0.0),(0.62,0.08),(0.38,0.08)],W,5)]
for su in(0.0,0.78): d.append(R(su,0.02,su+0.22,0.12,G,5))
for su in(0.02,0.80):
    for k in range(5): d.append(L([(su+0.02+k*0.04,0.12),(su+0.02+k*0.04,0.20)],0.012,G))
for u in(0.36,0.64):
    for k in range(5): d.append(D(u,0.22+k*0.12,0.036,G))
d.append(R(0.0,0.84,1.0,0.88,(214,40,40),0))
O['captain_navy']={'src':'#04 t8.3 FRONT (G70 trace)','base':list(c),'details':d}
# chef #04 t48.3: white jacket, red neckerchief tip at the collar, bib apron with black shoulder straps
c=(244,242,236); d=[P([(0.40,0.0),(0.60,0.0),(0.50,0.10)],(214,40,40),4)]
d.append(P([(0.22,0.20),(0.78,0.20),(0.82,1.0),(0.18,1.0)],(250,250,248),5))
d.append(L([(0.15,0.0),(0.24,0.21)],0.03,(24,20,24))); d.append(L([(0.85,0.0),(0.76,0.21)],0.03,(24,20,24)))
d.append(L([(0.19,0.88),(0.81,0.88)],0.01,(200,196,188)))
O['chef']={'src':'#04 t48.3 FRONT (G70 trace)','base':list(c),'details':d}
json.dump(O,open('/root/g61/outfit/u70/outfits_g70.json','w'),indent=1); print(list(O))
# ---- batch 2 (09:45Z) ----
O=json.load(open('/root/g61/outfit/u70/outfits_g70.json'))
# farmer #05 t17.5: green shirt, blue denim bib overalls with a dashed-stitch pocket, straps with gold buttons
d=[P([(0.12,0.30),(0.88,0.30),(0.95,1.0),(0.05,1.0)],(44,104,200),5),
   L([(0.16,0.0),(0.20,0.31)],0.07,(44,104,200),True),L([(0.84,0.0),(0.80,0.31)],0.07,(44,104,200),True)]
for u in(0.20,0.80): d.append(D(u,0.32,0.035,G))
for a,b in(((0.32,0.42),(0.68,0.42)),((0.68,0.42),(0.68,0.66)),((0.68,0.66),(0.32,0.66)),((0.32,0.66),(0.32,0.42))):
    n=5
    for k in range(n):
        t0=k/n; t1=t0+0.55/n; d.append(L([(a[0]+(b[0]-a[0])*t0,a[1]+(b[1]-a[1])*t0),(a[0]+(b[0]-a[0])*t1,a[1]+(b[1]-a[1])*t1)],0.012,(230,226,214)))
O['farmer']={'src':'#05 t17.5 FRONT (G70 trace)','base':[84,186,64],'details':d}
# striped sailor #15 t21.5: white shirt with broad red horizontal stripes
d=[R(0.0,v,1.0,v+0.09,(214,62,48),0) for v in (0.04,0.22,0.40,0.58,0.76,0.94)]
O['sailor_stripe']={'src':'#15 t21.5 FRONT (G70 trace)','base':[246,240,234],'details':d}
# priest #16 t0.5: red robe, gold stole down the centre with red crosses, gold yoke band and hem band
d=[R(0.34,0.0,0.66,1.0,(238,206,120),5),R(0.0,0.44,1.0,0.50,(238,206,120),4),R(0.0,0.92,1.0,0.98,(238,206,120),4)]
for v in(0.12,0.30,0.64):
    d.append(L([(0.50,v-0.05),(0.50,v+0.05)],0.03,(200,40,40))); d.append(L([(0.45,v-0.015),(0.55,v-0.015)],0.03,(200,40,40)))
O['priest']={'src':'#16 t0.5 FRONT (G70 trace)','base':[214,48,48],'details':d}
# knight #16 t0.5: silver plate with ink plate seams, gold rivets, blue tabard skirt below the belt
S_=(208,212,222); d=[L([(0.0,0.30),(1.0,0.30)],0.012,K),L([(0.0,0.50),(1.0,0.50)],0.012,K),L([(0.50,0.0),(0.50,0.50)],0.012,K),
   R(0.0,0.64,1.0,0.70,(110,70,40),3),R(0.0,0.70,1.0,1.0,(40,80,200),5),L([(0.04,0.95),(0.96,0.95)],0.03,(236,196,64))]
for u in(0.12,0.88): d.append(D(u,0.22,0.03,G))
O['knight']={'src':'#16 t0.5 FRONT (G70 trace)','base':list(S_),'details':d}
# kings #17: plain robes (red / teal); red king has a darker cape panel on the left
O['king_red']={'src':'#17 t1.0 FRONT (G70 trace)','base':[214,52,50],'details':[P([(0.0,0.0),(0.22,0.0),(0.30,1.0),(0.0,1.0)],(170,36,40),5)]}
O['king_teal']={'src':'#17 t3.0 FRONT (G70 trace)','base':[44,140,140],'details':[L([(0.50,0.0),(0.50,1.0)],0.01,(30,100,100))]}
# blacksmith #17: brown shirt, orange leather apron with neck strap
d=[P([(0.18,0.18),(0.82,0.18),(0.90,1.0),(0.10,1.0)],(196,122,52),5),L([(0.22,0.19),(0.40,0.0)],0.03,(120,70,30),True),L([(0.78,0.19),(0.60,0.0)],0.03,(120,70,30),True),R(0.0,0.56,1.0,0.60,(120,70,30),0)]
O['blacksmith']={'src':'#17 t0.3 FRONT (G70 trace)','base':[120,82,52],'details':d}
json.dump(O,open('/root/g61/outfit/u70/outfits_g70.json','w'),indent=1); print('batch2',len(O))
