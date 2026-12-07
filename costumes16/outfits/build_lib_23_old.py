"""L3 outfit library: #23 prospector/buddy/bowler-expert + older reusable roles (#10 #11 #08 #13 #14).
Rule 621: every entry traced from a Rick FRONT frame (src names video+time). u,v over torso box, v0=collar v1=hem."""
import json
G=(236,196,64); K=(30,22,28); W=(246,244,238)
def R(u0,v0,u1,v1,fill,ink=5): return {'poly':[[u0,v0],[u1,v0],[u1,v1],[u0,v1]],'fill':list(fill),'ink':ink}
def P(pts,fill,ink=5): return {'poly':[list(p) for p in pts],'fill':list(fill),'ink':ink}
def L(pts,w,col,ink=False): return {'line':[list(p) for p in pts],'w':w,'col':list(col),'ink':ink}
def D(u,v,r,fill,ink=4): return {'dot':[u,v],'r':r,'fill':list(fill),'ink':ink}
ALL=[[0,0],[1,0],[1,1],[0,1]]
O={}
# ---------- #23 ----------
O['prospector23']={'src':'#23 t0 front (also t14-17 behind paper): red-orange plaid shirt, brown suspenders w/ gold clips, ranger hat w/ lamp',
 'base':[176,52,30],
 'details':[L([[.5,0],[.5,.95]],.012,(120,30,20)),
   L([[.3,0],[.3,.92]],.07,(128,92,44),True),L([[.7,0],[.7,.92]],.07,(128,92,44),True),
   D(.3,.9,.035,G),D(.7,.9,.035,G)],
 'finish':{'vgrad':8,'add':[{'pattern':'check','region':'base','sp':.12,'r':.012,'on':[70,26,24]},
                           {'pattern':'check','region':'base','sp':.24,'r':.006,'on':[236,170,60]},
                           {'fold':[[.15,.6],[.2,.95]]},{'fold':[[.85,.6],[.8,.95]]}]},
 'c16':{'sil':'capsule_r','hat':'hats_brims.ranger + NEW: gold miner-lamp badge disc on crown front','hair':'none visible (hat)','face':'plain dot eyes',
        'accessories':['shotgun (t0) / pickaxe','newspaper prop (t14-17)']}}
O['buddy23']={'src':'#23 t5 front sitting (t4-8): teal henley, 2 cream placket buttons, brown trousers; mustard beanie',
 'base':[72,152,134],
 'details':[P([[.4,0],[.5,.08],[.6,0]],(50,110,98),4),L([[.5,.04],[.5,.26]],.012,(40,90,80),True),
   D(.5,.1,.02,(236,228,206)),D(.5,.19,.02,(236,228,206))],
 'finish':{'vgrad':6,'add':[{'fold':[[.25,.55],[.3,.9]]}]},
 'c16':{'sil':'capsule_r','hat':'hats_soft.beanie col (214,160,40) ribbed (knit)','hair':'dark brown fringe under beanie','face':'one brow raised',
        'accessories':['cracker/bread prop','coffee pot (set)']}}
O['bowlerexpert23']={'src':'#23 t35 front (t25-27,t36-39): plum long coat w/ pinstripe, dark placket + buttons; black bowler, round glasses, cane',
 'base':[122,58,82],
 'details':[R(.46,0,.54,1,(78,36,54),4),
   D(.5,.18,.018,(40,24,30)),D(.5,.38,.018,(40,24,30)),D(.5,.58,.018,(40,24,30)),D(.5,.78,.018,(40,24,30)),
   P([[.36,0],[.46,.22],[.46,0]],(92,42,62),4),P([[.64,0],[.54,.22],[.54,0]],(92,42,62),4)],
 'finish':{'vgrad':10,'add':[{'pattern':'rib','region':ALL,'sp':.07,'r':.004,'on':[150,82,108]},{'fold':[[.2,.5],[.22,.95]]},{'fold':[[.8,.5],[.78,.95]]}]},
 'c16':{'sil':'tunic_flare','hat':'hats_brims.bowler (black)','hair':'none visible','face':'round wire glasses, O mouth',
        'accessories':['cane with gold crook handle (held at hip)']}}
# ---------- #10 ----------
O['wife10']={'src':'#10 t56 full-length front (t42-44,t54-59): plum long dress, black button column, darker bodice seam',
 'base':[130,44,78],
 'details':[L([[.22,.3],[.5,.33],[.78,.3]],.014,(82,24,48),True)]+[D(.5,.05+i*.05,.014,(30,18,26),3) for i in range(6)],
 'finish':{'vgrad':8,'add':[{'fold':[[.3,.4],[.28,1]]},{'fold':[[.7,.4],[.72,1]]},{'fold':[[.5,.42],[.5,1]]}]},
 'c16':{'sil':'dress_long','hat':None,'hair':'dark brown top bun (hairbun) centre-parted','face':'lidstern, flat brows',
        'accessories':['shovel','IOU papers']}}
O['nightshirt10']={'src':'#10 t15 front (t14-16): cream nightshirt, grey-blue vertical stripes, 2-button placket; red/white striped nightcap',
 'base':[240,230,212],
 'details':[R(.45,0,.55,.3,(226,214,196),3),D(.5,.07,.025,W),D(.5,.2,.025,W)],
 'finish':{'vgrad':6,'add':[{'pattern':'rib','region':'base','sp':.09,'r':.012,'on':[160,166,196]}]},
 'c16':{'sil':'tunic_flare','hat':'hats_soft.nightcap + NEW: red/white horizontal stripes (worn as headband-roll)','hair':'none visible','face':'closed happy eyes',
        'accessories':['candle (set)','patchwork quilt (set)']}}
O['woman10']={'src':'#10 t21 front (t19-21): teal striped blouse top + dark straps, salmon long pinafore skirt w/ seam lines',
 'base':[236,118,90],
 'details':[R(0,0,1,.16,(38,111,118),5),L([[.3,0],[.34,.22]],.035,(40,28,34)),L([[.7,0],[.66,.22]],.035,(40,28,34)),
   L([[.32,.25],[.3,1]],.008,(196,88,66)),L([[.5,.25],[.5,1]],.008,(196,88,66)),L([[.68,.25],[.7,1]],.008,(196,88,66))],
 'finish':{'vgrad':8,'add':[{'pattern':'rib','region':[[0,0],[1,0],[1,.16],[0,.16]],'sp':.06,'r':.006,'on':[24,80,86],'over':0}]},
 'c16':{'sil':'dress_long','hat':None,'hair':'brown wavy w/ braided crown band (NEW: braid crown)','face':'lidstern, O mouth',
        'accessories':['oil lantern']}}
O['redhenley10']={'src':'#10 t21 front: red henley w/ faint vertical stripes, 5 cream buttons; black moustache',
 'base':[206,46,40],
 'details':[L([[.5,0],[.5,.72]],.012,(150,28,26),True)]+[D(.5,.08+i*.14,.018,(240,226,196),3) for i in range(5)],
 'finish':{'vgrad':8,'add':[{'pattern':'rib','region':'base','sp':.08,'r':.003,'on':[170,34,32]}]},
 'c16':{'sil':'capsule_r','hat':None,'hair':'dark brown side part, black handlebar moustache','face':'ring eyes, sweat drop',
        'accessories':['shovel']}}
# ---------- #11 ----------
O['kyle11']={'src':'#11 t4 front (t3-5,t16): red polo, collar placket, fish badge L, KYLE name badge R',
 'base':[243,56,40],
 'details':[R(.45,0,.55,.2,(206,40,30),4),D(.5,.06,.018,W,3),
   D(.27,.4,.1,(240,214,120),5),P([[.2,.4],[.3,.36],[.34,.4],[.3,.44]],(40,120,200),2),
   R(.5,.27,.94,.52,W,7),R(.5,.27,.94,.34,(220,40,36),0),L([[.56,.44],[.88,.44]],.04,K)],
 'finish':{'vgrad':6,'add':[{'fold':[[.2,.6],[.25,.95]]}]},
 'c16':{'sil':'capsule_r','hat':None,'hair':'brown bowl cut + NEW: single curled quiff spike','face':'lid deadpan',
        'accessories':['till/scratch cards (set)']}}
# ---------- #08 ----------
O['hawaiian08']={'src':'#08 t20 front (t19-22): cream Hawaiian shirt, red flowers + green leaves; dive goggles on head',
 'base':[246,224,176],
 'details':[P([[.38,0],[.5,.14],[.62,0]],(226,200,150),4)]+
   [D(u,v,.085,(236,66,52),4) for u,v in [(.22,.2),(.7,.12),(.8,.42),(.35,.5),(.6,.7),(.2,.82),(.85,.85)]]+
   [D(u,v,.045,(70,150,70),3) for u,v in [(.3,.26),(.62,.18),(.74,.5),(.42,.58),(.68,.78),(.28,.9)]]+
   [D(u,v,.025,(250,200,60),0) for u,v in [(.22,.2),(.7,.12),(.8,.42),(.35,.5),(.6,.7),(.2,.82),(.85,.85)]],
 'finish':{'vgrad':4,'add':[]},
 'c16':{'sil':'capsule_r','hat':'NEW: diving goggles pushed up on head','hair':'none','face':'closed happy eyes, smile',
        'accessories':['coconut drink','cocktail umbrella']}}
O['waiter08']={'src':'#08 t18 front (t17-18): white waiter jacket, dark V lapel edge, gold buttons; slick black hair',
 'base':[246,238,222],
 'details':[L([[.3,0],[.5,.36],[.7,0]],.014,K),D(.5,.46,.03,G),D(.5,.64,.03,G)],
 'finish':{'vgrad':6,'add':[{'fold':[[.2,.5],[.22,.95]]}]},
 'c16':{'sil':'capsule_r','hat':None,'hair':'black slicked side part','face':'lid smug',
        'accessories':['silver serving tray']}}
# ---------- #13 ----------
O['burglar13']={'src':'#13 t51 front (t50-53): dark plum top, open mustard vest, black belt w/ gold buckle; black knit balaclava/beard',
 'base':[88,52,64],
 'details':[P([[0,.02],[.3,0],[.32,.86],[0,.86]],(204,150,30),5),P([[1,.02],[.7,0],[.68,.86],[1,.86]],(204,150,30),5),
   R(0,.76,1,.86,(34,24,30),4),R(.44,.74,.56,.88,G,5),R(.47,.77,.53,.85,(34,24,30),0)],
 'finish':{'vgrad':8,'add':[{'pattern':'rib','region':[[.32,0],[.68,0],[.68,.76],[.32,.76]],'sp':.05,'r':.004,'on':[70,40,52]}]},
 'c16':{'sil':'capsule_r','hat':'NEW: black ribbed balaclava (face slot) + bushy black beard','hair':'none','face':'eye slot only',
        'accessories':['loot sack (other shots)']}}
O['dad13']={'src':'#13 t7 front (t6-8,t13): plain teal top, white top button; round glasses',
 'base':[16,150,164],
 'details':[D(.5,.05,.022,W,3)],
 'finish':{'vgrad':6,'add':[{'fold':[[.3,.6],[.32,.95]]}]},
 'c16':{'sil':'capsule_r','hat':None,'hair':'brown short side part','face':'round glasses, smile',
        'accessories':['mug (t13)']}}
O['mom13']={'src':'#13 t24 front (t24,t52): plain pink top; brown top bun',
 'base':[238,129,198],
 'details':[],
 'finish':{'vgrad':6,'add':[]},
 'c16':{'sil':'capsule_r','hat':None,'hair':'brown top bun','face':'dot eyes',
        'accessories':['broom/duster (t24)']}}
# ---------- #14 ----------
O['inventor14']={'src':'#14 t4 front (t0,t3-4,t18,t44): blue floor robe, white crossed collar, gold waist sash; topknot w/ hairpin',
 'base':[62,104,178],
 'details':[L([[.34,0],[.56,.15]],.05,W,True),L([[.66,0],[.44,.15]],.05,W,True),R(0,.19,1,.25,(226,163,72),5)],
 'finish':{'vgrad':10,'add':[{'fold':[[.3,.3],[.28,1]]},{'fold':[[.7,.3],[.72,1]]}]},
 'c16':{'sil':'robe_floor','hat':'NEW: black topknot + gold hairpin w/ jade bead','hair':'black topknot','face':'lidstern',
        'accessories':['none (bronze bell set piece)']}}
O['emperor14']={'src':'#14 t22 front on throne (t21-26): dark navy floor robe, red chevron w/ gold edging, gold collar band; jewelled officer cap',
 'base':[58,46,74],
 'details':[P([[.28,0],[.5,.2],[.72,0],[.6,0],[.5,.1],[.4,0]],(216,64,36),5),
   L([[.28,0],[.5,.2],[.72,0]],.025,G),L([[.4,0],[.5,.1],[.6,0]],.02,G),
   L([[.5,.2],[.5,1]],.012,(38,30,50),True)],
 'finish':{'vgrad':12,'add':[{'fold':[[.25,.4],[.22,1]]},{'fold':[[.75,.4],[.78,1]]}]},
 'c16':{'sil':'robe_floor','hat':'hats_caps.guardcap + NEW: gold band with jewel beads + side pendants','hair':'none visible','face':'lidstern, moustache, frown',
        'accessories':['gold goblet']}}
json.dump(O,open('/home/user/mm/costumes16/outfits/lib_23_old.json','w'),indent=1)
print(len(O),'entries')
