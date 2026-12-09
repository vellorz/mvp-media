"""L1: rick_outfits-format traces for the named roles of Rick #21 (insurance scam) and #24 (tree sign).
u,v over the torso box (v=0 collar, v=1 hem). Frames: /home/user/c16/l1/hi/v21_t*.png, v24_t*.png (1080x1920).
base = median of the lit middle 40% of the torso box (crops2.py); night-lit roles carry a day-corrected base (noted)."""
import json
G=(236,196,64); K=(30,22,28); W=(246,244,238)
def R(u0,v0,u1,v1,fill,ink=5): return {'poly':[[u0,v0],[u1,v0],[u1,v1],[u0,v1]],'fill':list(fill),'ink':ink}
def P(pts,fill,ink=5): return {'poly':[list(p) for p in pts],'fill':list(fill),'ink':ink}
def L(pts,w,col,ink=False): return {'line':[list(p) for p in pts],'w':w,'col':list(col),'ink':ink}
def D(u,v,r,fill,ink=4): return {'dot':[u,v],'r':r,'fill':list(fill),'ink':ink}
def C16(hat=None,hair='',face='',acc=(),sil='capsule_r'): return {'sil':sil,'hat':hat,'hair':hair,'face':face,'accessories':list(acc)}
O={}

# ---- #21 insurance scam ----
# scammer: yellow polo, dark placket with 2 white buttons, brown belt + gold buckle (t39.0 shows belt; t37.5 FRONT in pool)
c=(214,176,16); d=[R(0.45,0.0,0.55,0.30,(150,112,10),4)]
for v in(0.09,0.21): d.append(D(0.50,v,0.035,W,3))
d+= [R(0.0,0.84,1.0,0.92,(92,56,32),0),R(0.60,0.83,0.74,0.93,G,4)]
O['scammer21']={'src':'#21 t37.5 FRONT (pool) + t39.0 belt; t10.0 standing. MEASURED median (200,164,8)','base':list(c),'details':d,
 'c16':C16(None,'brown short, sunglasses pushed up on the hair (dark lenses, gold frame)','smug; phone at ear in t37.5',['sunglasses_on_head','smartphone'])}
O['scammer21@qR']={'src':'#21 t39.0 3/4-R body (placket u~0.62), belt buckle u~0.72','base':list(c),
 'details':[R(0.57,0.0,0.67,0.30,(150,112,10),4),D(0.62,0.09,0.035,W,3),D(0.62,0.21,0.035,W,3),R(0.0,0.84,1.0,0.92,(92,56,32),0),R(0.66,0.83,0.80,0.93,G,4)]}

# ranger investigator: khaki shirt (blue night light: measured (101,114,148)), dark collar V, gold badge, left chest pocket w/ flap,
# black radio strap down the wearer's right side, black duty belt
c=(160,156,138); d=[L([(0.30,0.0),(0.50,0.10),(0.70,0.0)],0.014,(70,70,66))]
d+= [R(0.28,0.12,0.46,0.30,(146,142,126),4),R(0.28,0.12,0.46,0.17,(132,128,114),4),R(0.50,0.12,0.70,0.30,(146,142,126),4),R(0.50,0.12,0.70,0.17,(132,128,114),4),D(0.60,0.145,0.025,(220,190,80),3),
     D(0.50,0.07,0.04,G,4),L([(0.20,0.02),(0.22,0.74)],0.05,(34,30,34),True),R(0.0,0.80,1.0,0.92,(30,26,30),0),R(0.44,0.79,0.56,0.93,(170,170,176),4)]
O['ranger21']={'src':'#21 t39.0 FRONT (night; also t43.0). base day-corrected khaki, MEASURED night (101,114,148) - INFERRED hue','base':list(c),'details':d,
 'c16':C16('ranger','dark brown, short','stern, heavy brows',['tan campaign hat (hats_brims.ranger recoloured tan-brown, gold band dots)','radio strap','ID card in hand'])}

# insurance woman: navy pinstripe suit, white shirt V, red tie with gold stripes, gold lapel pin; desk hides v>0.5
c=(38,54,104); d=[P([(0.38,0.0),(0.62,0.0),(0.50,0.50)],W,4),P([(0.47,0.02),(0.53,0.02),(0.545,0.44),(0.50,0.50),(0.455,0.44)],(200,30,40),3)]
for v in(0.10,0.20,0.30): d.append(L([(0.465,v),(0.535,v-0.03)],0.012,G))
d+= [L([(0.30,0.0),(0.47,0.52)],0.012,(20,28,60)),L([(0.70,0.0),(0.53,0.52)],0.012,(20,28,60)),D(0.66,0.10,0.025,G,3),D(0.50,0.62,0.03,(20,28,60),3)]
O['insurer21']={'src':'#21 t34.0 FRONT (desk cuts torso at v~0.5; lower half INFERRED). MEASURED (38,54,100)','base':list(c),'details':d,
 'finish':{'vgrad':6,'add':[{'pattern':'rib','region':[[0,0],[1,0],[1,1],[0,1]],'sp':0.07,'r':0.004,'on':[150,160,190]}]},
 'c16':C16(None,'black bob with straight fringe, chin length','smirk',['desk phone'])}

# green-shirt driver: green work shirt, lime reflective chest band + thin lower band, one collar button off-centre
c=(44,120,80); d=[R(0.0,0.36,1.0,0.46,(176,206,44),4),L([(0.0,0.12),(1.0,0.12)],0.02,(150,180,60)),D(0.26,0.05,0.03,W,3),
   L([(0.35,0.0),(0.50,0.06),(0.65,0.0)],0.012,(176,206,44)),R(0.0,0.78,1.0,1.0,(34,96,64),0)]  # v2: band moved to mid-chest, darker hem panel
O['driver21']={'src':'#21 t43.0 near-FRONT (night; t41.0, day t7.5 3/4). day-corrected; MEASURED night (27,87,65)','base':list(c),'details':d,
 'c16':C16(None,'dark brown curly mop','round black glasses, sweat drop, worried',['round_glasses'])}

# quiet driver: maroon hoodie, white drawstrings with aglets, dark zip line, hood rim at the collar
c=(140,54,76); d=[L([(0.20,0.02),(0.50,0.07),(0.80,0.02)],0.03,(110,38,58)),L([(0.56,0.05),(0.56,1.0)],0.012,(60,24,36))]
for u in(0.47,0.64): d+= [L([(u,0.04),(u,0.24)],0.022,W),R(u-0.015,0.24,u+0.015,0.29,(200,200,200),2)]
O['quietdriver21']={'src':'#21 t60.5 FRONT seated (seat belt across; lower torso INFERRED), t45.0. MEASURED (132,71,97) rain-lit','base':list(c),'details':d,
 'finish':{'vgrad':8,'add':[{'pattern':'dots','region':[[0,0.05],[1,0.05],[1,1],[0,1]],'sp':0.06,'r':0.006,'on':[176,90,120]}]},
 'c16':C16(None,'dark brown thick mop with fringe','flat, half-lidded',['seat belt (scene)'])}

# doctor: white coat, grey opening line, breast pocket with pen, lower right pocket
c=(244,244,240); d=[L([(0.40,0.0),(0.52,0.18),(0.52,1.0)],0.012,(170,170,176)),R(0.70,0.16,0.88,0.28,(232,232,230),4),
   L([(0.76,0.10),(0.76,0.20)],0.02,(60,80,160)),R(0.74,0.78,0.92,0.92,(232,232,230),4)]
O['doctor21']={'src':'#21 t13.0 near-FRONT, small (~160px torso); pockets MEASURED, opening INFERRED','base':list(c),'details':d,
 'c16':C16(None,'white/grey swept-back','tired, half-lidded',['pen in pocket'])}

# ---- #24 tree sign ----
# hard-hat worker hi-vis: lime vest, two grey reflective hoops + vertical braces, blue shirt V with zip line, chest pocket
c=(184,206,58); d=[P([(0.40,0.0),(0.60,0.0),(0.50,0.16)],(110,140,200),4),L([(0.50,0.16),(0.50,1.0)],0.012,(90,110,40)),
   R(0.20,0.0,0.30,0.45,(196,200,196),3),R(0.70,0.0,0.80,0.45,(196,200,196),3),R(0.0,0.45,1.0,0.53,(196,200,196),3),R(0.0,0.68,1.0,0.76,(196,200,196),3),
   R(0.60,0.14,0.76,0.30,(170,192,52),4)]
O['hivis24']={'src':'#24 t13.0 near-FRONT small (also t16.0). MEASURED (174,193,60). Not capboy: wears a white hard hat','base':list(c),'details':d,
 'c16':C16('hardhat','not visible (hat)','calm smile',['hi-vis vest'])}

# visor walker: lavender track jacket, zip off-centre with pull, two white side stripes
c=(150,130,206); d=[L([(0.30,0.0),(0.30,1.0)],0.012,(100,86,150)),D(0.30,0.12,0.025,(210,210,220),3),
   L([(0.80,0.10),(0.80,1.0)],0.025,W),L([(0.88,0.10),(0.88,1.0)],0.025,W)]
O['visorwalker24']={'src':'#24 t25.0 FRONT walking (t24.5). MEASURED (129,109,181)','base':list(c),'details':d,
 'c16':C16('visor','curly grey, side tuft','unimpressed',['white visor with teal band'])}

# sheriff: tan uniform, collar points, gold nameplate, star badge, two flap pockets with buttons, button placket, brown belt + square buckle
c=(194,170,119); bk=(150,126,84)
d=[P([(0.30,0.0),(0.42,0.10),(0.50,0.02)],bk,4),P([(0.70,0.0),(0.58,0.10),(0.50,0.02)],bk,4),R(0.20,0.12,0.36,0.16,G,4)]
d.append(P([(0.74,0.04),(0.765,0.10),(0.82,0.10),(0.775,0.14),(0.79,0.20),(0.74,0.165),(0.69,0.20),(0.705,0.14),(0.66,0.10),(0.715,0.10)],G,4))
for u0 in(0.18,0.62):
    d+= [R(u0,0.24,u0+0.20,0.42,c,5),R(u0,0.24,u0+0.20,0.30,bk,4),D(u0+0.10,0.27,0.025,(60,50,40),3)]
for v in(0.30,0.52,0.74): d.append(D(0.50,v,0.03,(60,50,40),3))
d+= [R(0.0,0.86,1.0,0.94,(80,56,36),0),R(0.44,0.84,0.56,0.96,(200,200,206),5)]
O['sheriff24']={'src':'#24 t30.0 FRONT full body. MEASURED (194,170,119)','base':list(c),'details':d,
 'finish':{'vgrad':8,'add':[{'fold':[[0.30,0.45],[0.32,0.82]]},{'fold':[[0.70,0.45],[0.68,0.82]]}]},
 'c16':C16('sheriff','dark, hidden by hat','thick black moustache, red glowing angry eyes',['brown cowboy hat with sunglasses on the crown (hats_brims.sheriff + sunglasses prop)','star badge'])}
O['sheriff24@qL']={'src':'#24 t29.0 3/4 body (badge u~0.45, pocket u~0.50-0.66)','base':list(c),
 'details':[P([(0.42,0.12),(0.45,0.17),(0.50,0.18),(0.46,0.21),(0.47,0.26),(0.42,0.23),(0.37,0.26),(0.38,0.21),(0.34,0.18),(0.39,0.17)],G,4),
   R(0.48,0.30,0.66,0.46,c,5),R(0.48,0.30,0.66,0.35,bk,4),L([(0.30,0.05),(0.30,0.84)],0.012,bk),R(0.0,0.86,1.0,0.94,(80,56,36),0),R(0.24,0.84,0.36,0.96,(200,200,206),5)]}

json.dump(O,open('/home/user/mm/costumes16/outfits/lib_21_24.json','w'),indent=1); print(list(O))
