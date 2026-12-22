import json,os
DOOR=int(os.environ.get('DOOR','550')); SD=int(os.environ.get('SD','1722'))   # shop door open, S23 private door shut
e=json.load(open('../lisbon/contacts_knock_b.json'))
def mv(f,to,**k):
    x=next(x for x in e if x['f']==f);x['f_plan']=f;x['f']=to;x.update(k);return x
def add(f,kind,what,shot,key,surf='',**k): e.append(dict(f=f,kind=kind,what=what,surface=surf,char='',pan=0.0,shot=shot,bank_key=key,**k))
mv(28,46); e.remove(next(x for x in e if x['f']==56)); KEYTURN=85
mv(310,332); add(344,'contact','belly pat 2','S03','impact_belly_cloth','cloth',gain_db=-6)
mv(374,374); pass  # f380 second tap: layer
mv(423,415)
# J3
mv(784,778); add(769,'contact','egg tap','S10','put_down_wood','wood',gain_db=-6); pass  # f774 second tap: layer put_down_wood_3
mv(819,844); mv(853,811); add(821,'press','dough 2','S10','press_dough_metal','metal',gain_db=-4); add(831,'press','dough 3','S10','press_dough_metal','metal',gain_db=-4)
mv(909,925)      # tray lands on the sill
# J5
mv(1371,1371); mv(1385,1381,kind='door',what='oven door 2',surface='metal',bank_key='door_door_metal')
mv(1426,1428,what='iron box lid',hero=True,bank_key='door_door_metal'); mv(1453,1439); e.remove(next(x for x in e if x['f']==1481))  # vault swing f1430-1437: layer lay_iron_2
# J7 / J8
mv(1748,1726,what='private door',hero=False,surface='metal',bank_key='door_door_metal'); add(1782,'press','key','S23','press_key_metal','metal',gain_db=-2)
mv(1825,1803); [add(f,'press','dough','S24','press_dough_metal','metal',gain_db=-5) for f in (1811,1819)]   # f1807/1815/1823 pats: too close for their own event
mv(1851,1846); mv(1909,1917)
# v5 (Dec 21 23:25Z): J4 v3/v1, J5 v3, S23 door by the baker's hand
add(1046,'grab','tart shop man','S13','grab')
mv(1092,1109); mv(1107,1116)          # boy takes the tart, bites
mv(1332,1341)                         # cloth lands
next(x for x in e if x['f']==1428)['f']=1427; next(x for x in e if x['f']==1439).update(f=1438,gain_db=2.0)   # box lid shuts, key in the lock (f1437, turns f1439)
next(x for x in e if x['f']==1726)['f']=SD
e=[x for x in e if x['f']!=1509]; add(1509,'grab','tart','S21','grab')
next(x for x in e if x['f']==542)['gain_db']=2.0; next(x for x in e if x['f']==546)['gain_db']=4.3   # second and third knock a little louder
# full-cut check Dec 22 00:50Z: the shop door swings open f541-547 (sound was f564); no footstep over the poster at the end
next(x for x in e if x['f']==564).update(f=DOOR,gain_db=-2)
e=[x for x in e if x['f'] not in (1942,152,232,344)]   # J1 v2: no spoon grab, no paper and no second pat in the picture
e.sort(key=lambda x:x['f']); json.dump(e,open('../lisbon/contacts_v3.json','w'),indent=0); print(len(e))
