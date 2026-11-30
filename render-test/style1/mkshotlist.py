import json, sys
B=json.load(open('/root/ldn/style/boxes.json'))
SH={'S01':(0,166),'S02':(156,266),'S03':(258,306),'S04':(298,430),'S05':(420,506),'S06':(496,642),'S07':(632,708),'S08':(698,800),
    'S09':(800,916),'S10':(906,1066),'S11':(1056,1150),'S12':(1150,1258),'S13':(1248,1322),'S14':(1322,1395),'S15':(1395,1490),'S16':(1480,1665),'S17':(1665,1735),'S18':(1735,1866)}
STILL={'S01':60,'S02':200,'S03':280,'S04':380,'S05':470,'S06':560,'S07':680,'S08':760,'S09':805,'S10':996,'S11':1100,'S12':1200,'S13':1290,'S14':1360,'S15':1440,'S16':1630,'S17':1732,'S18':1790}
BEAT={**{n:'dark' for n in ('S01','S02','S03','S04','S05','S06','S07')},**{n:'day' for n in ('S08','S09','S10','S11','S12','S13','S15','S16')},'S14':'lit','S17':'lit','S18':'lit'}
VIGC={**{n:'pool' for n in ('S01','S02','S03','S04','S05','S06','S07','S14','S17','S18')},**{n:'daylight' for n in ('S08','S09','S10','S11','S13','S15','S16')},'S12':'open'}
EXT={n:(n!='S14') for n in SH}
SKY=json.load(open('/root/ldn/style/sky.json')) if len(sys.argv)<2 else json.load(open(sys.argv[1]))
SHOT={'S01':'medium','S02':'medium','S03':'close','S04':'wide','S05':'medium','S06':'medium','S07':'close','S08':'wide','S09':'wide','S10':'wide','S11':'medium','S12':'wide','S13':'wide','S14':'close','S15':'close','S16':'medium','S17':'close','S18':'medium'}
COSTUME={'cmdo':'Norwegian knit snowflake yoke','offA':'navy pinstripe tunic','offB':'navy pinstripe tunic','dockA':'corduroy work jacket','dockB':'quilted waistcoat',
 'kidA':'knit sweater pattern','kidB':'plaid coat','visW':'quilted jacket','visM':'leather vest rivets','mayor':'red plaid coat + chain','lordm':'navy coat rivets','vendor':'striped apron'}
SPEAK={'S01':'cmdo','S02':'cmdo','S04':'dockA','S05':'offB','S06':'offA','S07':'offB','S08':'kidA','S10':'mayor','S11':'kidA','S18':'vendor'}
scenes=[]
for n,(a,b) in SH.items():
    f=STILL[n]; chars=B.get(f'{n}:{f}',[])
    hb=[dict(name=c['name'],box=c['head'],speaking=(SPEAK.get(n)==c['name']),focal=(SPEAK.get(n)==c['name'] or i==0),skin_ref=[0.92,0.86]) for i,c in enumerate(chars)]
    cb=[dict(name=c['name'],box=c['box'],torso=c['torso'] or c['box'],key_side=c['key_side'],hero=(i==0 or SPEAK.get(n)==c['name']),costume_texture=COSTUME.get(c['name'],'pattern'),shading='cylinder') for i,c in enumerate(chars)]
    s=dict(id=n,start=a,end=b,beat=BEAT[n],vignette=VIGC[n],exterior=EXT[n],sky=SKY.get(n),shot=SHOT[n],speaking=bool(SPEAK.get(n)) and bool(chars),faces_in_frame=bool(chars),
        head_boxes=hb,char_boxes=cb,fg_bokeh=(n in ('S18','S07')),fg_box={'S18':[0.0,0.0,1.0,0.085],'S07':[0.0,0.88,1.0,1.0]}.get(n),focus_box=(chars[0]['head'] if n in ('S18','S07') and chars else None),
        macro=(n in ('S03','S17')),busy_or_dark=(BEAT[n] in ('dark','lit')),pale_rim=(BEAT[n] in ('dark','lit')),
        visible_light_source=(n in ('S02','S05','S14','S17','S18')),shadow='directional',organic=False,still=f'g_{n}_{f:04d}.png',still_frame=f)
    import os as _os
    _s2=f'/root/ldn/style/out/pc6s2_gr/g_{n}_{f:04d}.png'
    if _os.path.exists(_s2): s['still_seed2']=_s2
    scenes.append(s)
SL=dict(video='london_style1',genre='mixed',tier='hybrid',fps=30,
 looks={'410':'used','411':'used','412':'used','429':'used','430':'used','433':'used'},
 scenes=scenes,
 relights=[dict(name='Savoy door opens, warm flood on the wet street',start=440,end=462),dict(name='Trafalgar tree lights on at 6 PM (ambient dims, bulbs hot)',start=1716,end=1734)],
 fx_cards=[dict(name='sawdust spray',start=986,end=1004,border_px=3),dict(name='tree lights spark burst',start=1718,end=1730,border_px=3),
           dict(name='snow burst when the tree lands',start=1049,end=1062,border_px=3),dict(name='funnel smoke puffs',start=1188,end=1208,border_px=3)],
 gags=[dict(name='noodle arm stretch (430 rubber limb)',start=1610,end=1662)],
 reflective_surface=dict(name='rain-wet paving and deck puddles',roughness=0.08,scene='S05'),roughness_range=[0.08,0.22],
 captions=[],acts=[dict(name='act 1 (1942 night)',easter_eggs=['SPY NOVEL paperback on the Savoy step','TIL KONGEN tag reused on the market stall']),
   dict(name='act 2 (Oslo snow)',easter_eggs=['1947 numeral is the first one in the year field']),dict(name='act 3 (today)',easter_eggs=['TIL KONGEN gift tag hanging on the stall'])],
 prop_state=[dict(prop='TIL KONGEN gift tag',act=1,state='tied to the tree',shot='S03'),dict(prop='TIL KONGEN gift tag',act=3,state='hanging on the market stall',shot='S18'),
   dict(prop='Oslo tree',act=2,state='standing -> sawn -> on the ship',shot='S10')],
 origin_props=[dict(prop='crosscut saw',left_at='S10'),dict(prop='gift tag',left_at='S03')],
 opener_transient_f=1,hook=dict(type='shock',speed=0,t=0.6),
 transitions=[dict(type='portal',at=800,len=8,peak=300),dict(type='whip',at=1150,len=11,peak=60),dict(type='dive',at=1665,len=8,peak=250)]+[dict(type='cut',at=x,len=1,peak=0) for x in (906,1056,1248,1322,1395,1480,1735,1790)],
 holds=[dict(start=1430,end=1488,reason='data')],edit_mode='escalation',new_archetype='number portal: camera flies through the 0 of a 4 m tall year numeral',
 limbs=dict(noodle='arm cards bend 72 deg along the drawn arm (no elbow), legs eroded to 12-15 px incl. ink ring',mitten_hands='round mittens, zero fingers (cast)',smear='2 lagged ghost copies (50 %, 28 %) on the saw stroke 1008-1014 and the noodle stretch 1614-1620 (arm on screen from 1612; still 1618), comic flood 1614-1621, saw ghosts trail 0.16/0.32 m'),
 number_beats=[dict(text='1947',prop=True),dict(text='21 m',prop=True),dict(text='6 PM',prop=True)],state_changes_per_s=0.62)
json.dump(SL,open('/root/ldn/style/out/pc/shotlist.json','w'),indent=1); print('ok',len(scenes))
