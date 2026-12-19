import json
# times: estimates from 3.75 w/s; re-timed from VO words json after VO.
# loc codes: GATE monastery gate street (morning sun), RIVER street by river + sugar shop front (day), SHOP shop/bakery interior (window sun + oven glow),
# QUEUE shop front + street queue (late afternoon sun, lanterns), VAULT locked recipe room (lantern), NOW present-day bakery (warm interior, window), PAY payoff = SHOP with poster
S=[
# id, t0, t1, earning word, loc, framing, camera (follow rule), action (who, verb, prop), cast, closeup/rick-type, gag dir, contacts
("S01",0.0,1.6,"morning","GATE","wide low","push-in following gate swing (crash zoom on slam)","two soldiers swing the big gate shut, slam; dust burst","soldier x2 (rule 713 copies)","","slow swing / fast slam / dust settles",[("impact","gate","wood"),("step","boots","stone")]),
("S02",1.6,3.2,"locked","GATE","close","tilt down following key turn","soldier's hand turns big key in lock, pulls it out, pockets it","soldier","PROP CU: key in lock (Rick type: hand-operates-object insert)","",[("press","key","metal")]),
("S03",3.2,5.0,"monk","GATE","medium 3/4","slow pull back reveal","monk stands alone, blinks, holds a wooden spoon up, looks at it; brows up","monk","","hold / spoon lift / deadpan blink",[("grab","spoon","wood")]),
("S04",5.0,7.7,"closed","GATE","wide high","pan following soldiers marching off; leaves blow","soldiers walk away in profile (walk phase), notice nailed to gate flaps in wind","soldier x2, monk","","",[("step","boots","stone"),("paper","notice","paper")]),
("S05",7.7,9.5,"No home","GATE","close front","3 snap punch-ins on No/No/No","monk's face: hopeful->sad->stomach growl, pats belly","monk","","beat per No",[("impact","belly","cloth")]),
("S06",9.5,12.2,"But","GATE","medium","push-in to head","monk taps head with spoon, eyes light up; turn 3/4->front","monk","","slow / fast tap / grin",[("impact","spoon on head","wood")]),
("S07",12.2,14.6,"secret","GATE","close","dive into robe pocket","monk pats robe, pulls folded recipe paper halfway, glances both ways, tucks it back","monk","PROP CU: hand + paper (Rick type: secret object reveal)","",[("paper","recipe","paper"),("grab","recipe","paper")]),
("S08",14.6,17.2,"Next door","RIVER","wide","truck-follow side walk (HARDEST SHOT: turn front->profile + walk + camera follow)","monk turns from camera to profile, walks right along river street to shop; boats, gulls, sugar sacks","monk, extras x2","","",[("step","sandal","stone")]),
("S09",17.2,18.3,"knocked","RIVER","close","small push","monk's fist knocks 3 times on shop door","monk","PROP CU: knuckles on door","",[("door","knock","wood")]),
("S10",18.3,19.9,"bake","RIVER","medium two-shot","hold then pan to door opening","door opens, shop man (apron, moustache) leans out; monk holds up spoon: 'I can bake'","monk, shop man","","",[("door","open","wood")]),
("S11",19.9,21.2,"laughed","RIVER","close","crash zoom on laugh","shop man throws head back laughing, belly shakes, whole body rocks","shop man","","fast laugh / hold",[]),
("S12",21.2,23.6,"Sweets","RIVER","medium","pan across with pointing finger","shop man points at monk's robe, crossed arms on 'Nobody will buy that'","shop man, monk","","crossed-arms pose (fix 6)",[]),
("S13",23.6,25.1,"baked","SHOP","medium wide","push-in as monk rolls sleeves","monk rolls sleeves, cracks eggs into bowl, whisks; flour dust in window beam","monk","PROP CU: eggs crack (Rick type: hands-at-work insert)","",[("impact","egg crack","none"),("press","whisk","metal")]),
("S14",25.1,26.8,"Tiny cups","SHOP","close top-down","tilt following tray","monk presses dough into tiny tins with thumbs","monk","PROP CU: thumbs in tins","",[("press","dough","metal")]),
("S15",26.8,28.6,"Black spots","SHOP","close","dive into oven mouth then pull","monk slides tray out of glowing oven with paddle; tarts with black spots; steam","monk","PROP CU: tray out of oven, steam (Rick type: food reveal)","slow pull / steam puff",[("put_down","tray","metal")]),
("S16",28.6,31.0,"walked","QUEUE","wide","pan following passers-by","monk holds tray out at shop door; 3 people walk right past in profile, one sniffs","monk, extras x3","","",[("step","shoes","stone")]),
("S17",31.0,32.8,"Burnt","QUEUE","close two-shot","snap punch-in on 'Burnt'","shop man leans in, peers at a tart, deadpan: 'Burnt.' monk side-eye","shop man, monk","","hold / punch / side-eye",[]),
("S18",32.8,34.3,"second day","QUEUE","medium low","push following boy's approach","little boy walks up, stands on tiptoe, takes a tart","boy, monk","","",[("grab","tart","paper")]),
("S19",34.3,35.7,"bite","QUEUE","close","push to face","boy bites; crumbs fly","boy","PROP CU: bite (Rick type: eat reaction)","",[("impact","bite","none")]),
("S20",35.7,37.5,"chewed","QUEUE","close front","hold then crash zoom","boy freezes, chews slowly, eyes go huge","boy","","slow chew / snap eyes",[]),
("S21",37.5,39.7,"whole family","QUEUE","wide","whip-follow run left then right","boy runs off left, runs back pulling a family (mum, dad, grandma, 2 kids)","boy, family x5","","fast run / skid stop",[("step","run","stone"),("crowd","family","none")]),
("S22",39.7,43.7,"line","QUEUE","wide high","crane pull-back following the queue down the street (reveal)","queue goes out the door and down the street; lanterns; pigeons","shop man at door, crowd copies x10","","",[("crowd","queue","none")]),
("S23",43.7,45.3,"stopped laughing","QUEUE","close","slow push","shop man's laugh face drops to open-mouth shock; drops his cloth","shop man","","snap face",[("drop","cloth","cloth")]),
("S24",45.3,47.7,"ovens","SHOP","wide","push following new oven doors swinging open","shop man and helpers wheel in two big ovens; fire roars; steam","shop man, baker x2","","Big ones / Hot ones: two snaps",[("door","oven door","metal"),("whoosh","fire","none")]),
("S25",47.7,50.1,"locked room","VAULT","medium","tilt following key into lock","shop man puts recipe paper into small iron box, locks door of small room with key","shop man","PROP CU: lock + key","",[("door","iron door","metal"),("press","key","metal")]),
("S26",50.1,52.4,"few bakers","VAULT","medium 3/4","pan along bakers","two bakers enter one by one; shop man stops a third with a hand","baker x3, shop man","","",[("door","door","wood")]),
("S27",52.4,54.8,"You see","SHOP","close","slow push (turn beat, 6 f early cut)","monk at counter lifts one tart up to the window light, smiles","monk","PROP CU: tart in hand in light","",[]),
("S28",54.8,58.5,"Lisbon","NOW","wide","dissolve (time word) + push down a modern queue","present day: long queue outside the same shop front, tram passes, people holding tart boxes","crowd copies x12","","",[("crowd","queue","none")]),
("S29",58.5,61.7,"secret","NOW","close","dive toward a door marked private","baker's hands close a door; key turns","baker","PROP CU: key","",[("door","door","wood")]),
("S30",61.7,63.0,"by hand","NOW","close top-down","tilt along tins","hands press dough into tins, exactly like S10","baker","PROP CU: thumbs in tins (callback)","",[("press","dough","metal")]),
("S31",63.0,64.4,"burnt","NOW","close","snap punch-in","tray out of oven, black spots; a customer grins","baker, customer","","callback punch",[("put_down","tray","metal")]),
("S32",64.4,67.3,"never laughed","PAY","medium then poster","pull from the two men to the framed Lisbon poster on the bakery wall (whole poster + border in frame >= last 30 f)","old-days shop: monk walks in, shop man stands straight, hands him a tart on a plate and bows; poster framed behind counter","monk, shop man","","bow gag on 'again'",[("put_down","plate","wood"),("step","sandal","wood")]),
]
shots=[]
MERGE=[("S01","S02"),("S03","S04"),("S09","S10"),("S13","S14"),("S18","S19"),("S25","S26"),("S30","S31")]
for a,b in MERGE:
    ia=[x[0] for x in S].index(a); A=S[ia]; B=S[ia+1]; assert B[0]==b
    S[ia]=(a,A[1],B[2],A[3],A[4],A[5]+" -> "+B[5],A[6]+"; then "+B[6],A[7]+"; then "+B[7],A[8] if A[8]==B[8] else A[8]+", "+B[8],"; ".join(x for x in (A[9],B[9]) if x),"; ".join(x for x in (A[10],B[10]) if x),A[11]+B[11])
    del S[ia+1]
S=[("S%02d"%(i+1),)+tuple(s[1:]) for i,s in enumerate(S)]
for s in S:
    shots.append(dict(id=s[0],t0=s[1],t1=s[2],f0=round(s[1]*30),f1=round(s[2]*30),earning_word=s[3],loc=s[4],framing=s[5],camera=s[6],action=s[7],cast=s[8],closeup=s[9],gag=s[10]))
RREF={"S01":("#35 0:20-0:23","operate_machine"),"S05":("#12 0:14-0:15","hold_present"),"S07":("#12 0:07","push_pull_carry"),
"S10":("#04 0:33-0:34; #22 0:16-0:18","tool_stroke"),"S11":("#04 0:50-0:51","push_pull_carry"),"S14":("INFERRED (nearest #12 0:41-0:42)","hold_present"),
"S19":("34/f_009","push_pull_carry"),"S20":("#34 0:29-0:30","operate_machine"),"S21":("#04 0:45-0:46; #34 0:58","hold_present"),
"S23":("#12 0:48-0:49","operate_machine"),"S24":("#22 0:16-0:18","tool_stroke"),"S25":("34/f_019","hand_over_paper")}
for sh in shots:
    if sh['id'] in RREF: sh['rick_ref'],sh['rick_class']=RREF[sh['id']]
json.dump(shots,open('shotplan.json','w'),indent=1)
cont=[]
for s in S:
    f0=round(s[1]*30);f1=round(s[2]*30)
    for i,(k,w,surf) in enumerate(s[11]):
        cont.append(dict(f=f0+int((f1-f0)*(i+1)/(len(s[11])+1)),kind=k,what=w,surface=surf,char=s[8].split(',')[0].split(' ')[0],pan=0.0,shot=s[0]))
json.dump(cont,open('/mnt/project-files/mock-run-2026-12-19/audio/contacts.json','w'),indent=1)
with open('SHOTPLAN.md','w') as f:
    f.write("# SHOTPLAN Lisbon custard tart (estimates at 3.75 w/s; re-timed from the VO words json)\n| id | s | earn | loc | framing | camera | action | cast | prop close-up (Rick type) | gag |\n|---|---|---|---|---|---|---|---|---|---|\n")
    for s in S: f.write(f"| {s[0]} | {s[1]}-{s[2]} | {s[3]} | {s[4]} | {s[5]} | {s[6]} | {s[7]} | {s[8]} | {s[9]} | {s[10]} |\n")
print(len(S),"shots",len(cont),"contacts")
