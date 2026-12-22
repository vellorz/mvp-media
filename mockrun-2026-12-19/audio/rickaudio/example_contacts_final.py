import json,os
import subprocess,sys
subprocess.run([sys.executable,'mkc.py'],check=True)
from plan5 import V2,RANGE
P='../lisbon/contacts_v3.json'; e=json.load(open(P))
N=dict(S01=[(60,'impact','gate','impact_gate_wood','wood',dict(hero=True)),(88,'press','key','press_key_metal','metal',{})],
 S02=[(183,'step','boots','step_stone','stone',{}),(249,'impact','hammer','put_down_wood','wood',dict(gain_db=-3))],
 S03=[(340,'impact','soup bubble','pop_bubbly','',dict(gain_db=-4))],
 S04=[(392,'impact','spoon on head','impact_head_wood','wood',dict(hero=True))],
 S05=[(425,'paper','recipe out','paper','paper',{}),(458,'grab','recipe away','grab','',{})],
 J2=[(653,'impact','palm on door frame','thud_book','wood',dict(gain_db=-4)),(660,'impact','palm on door frame 2','thud_book','wood',{})],
 S10=[(778,'contact','egg tap','put_down_wood','wood',dict(gain_db=-6)),(787,'impact','egg crack','impact_crack','',dict(hero=True)),(809,'press','dough','press_dough_metal','metal',{}),(817,'press','dough 2','press_dough_metal','metal',dict(gain_db=-4)),(825,'press','dough 3','press_dough_metal','metal',dict(gain_db=-4)),(845,'press','whisk','press_whisk_metal','metal',{})],
 S11=[(904,'put_down','tray','put_down_tray_metal','metal',{})],
 S12=[(971,'step','shoes','step_stone','stone',{})],
 S13=[(1010,'step','shop man','step_stone','stone',{}),(1046,'grab','tart shop man','grab','',{})],
 S14=[(1094,'step','boy','step_stone','stone',{}),(1110,'grab','tart','grab','',{}),(1117,'impact','bite','impact_bite','',dict(hero=True))],
 S15=[], S17=[],
 S16=[(1159,'step','run','step_stone','stone',{}),(1191,'step','family','step_stone','stone',{})],
 S22=[(1612,'press','photo','click_switch','metal',{})],
 S18=[(1350,'drop','cloth','drop_cloth_cloth','cloth',dict(hero=True))],
 S19=[(1366,'grab','oven bar','grab','',{}),(1382,'door','oven door','door_door_metal','metal',{})],
 S20=[(1425,'door','box lid','thud_crate','wood',dict(hero=True)),(1434,'press','lock snaps','press_key_metal','metal',dict(gain_db=2.)),(1444,'press','key turns','press_key_metal','metal',{})],
 S21=[(1516,'grab','tart','grab','',{})],
 S23=[(1729,'door','private door','door_door_metal','metal',{}),(1772,'press','bolt','press_key_metal','metal',dict(gain_db=-2))],
 S24=[(1803,'press','dough','press_dough_metal','metal',{}),(1819,'press','dough','press_dough_metal','metal',dict(gain_db=-5)),(1831,'press','dough','press_dough_metal','metal',dict(gain_db=-5)),(1838,'put_down','tray','put_down_tray_metal','metal',{})],
 S25=[(1922,'impact','landing','thud_book','wood',dict(gain_db=-5))])
e=[x for x in e if x['shot'] not in V2]
for s in V2:
    for f,k,w,b,su,kw in N[s]: e.append(dict(f=f,kind=k,what=w,surface=su,char='',pan=0.,shot=s,bank_key=b,**kw))
e.sort(key=lambda x:x['f']); json.dump(e,open(P,'w'),indent=0); print(len(e))
