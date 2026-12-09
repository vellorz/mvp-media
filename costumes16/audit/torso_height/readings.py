"""C16 torso height, one method (Dec 7 2026 ~21:45Z, costume thread). By-eye readings on labelled full-res grids (grid.py), full-frame px.
collar = bottom of the head disc ink where it meets the torso (chin); hem = lowest torso-outline point where the legs start;
sole = bottom of the feet; HW = head disc width outer ink to outer ink (below any hat); HH = HW/1.04 (T019).
row: name, src, x_left, x_right, y_chin, y_hem, y_sole(None = cut/raised/unreliable), class, note"""
import numpy as np, json
CAP='/home/user/c16/cap/'; RVKV='/home/user/c16/chroma/rvk6v_sheet.jpg'
RVKS='/mnt/project-files/modern-vista-social/handoff/2026-11-29_sunday-run/wed-reykjavik/stills/rvk6s_customs_uniform_sheet.jpg'
RICK=[('redshirt07','v07_t32_a',263,535,972,1263,1618,'regular',''),('woman09','v09_t61_a',34,493,895,1365,1730,'regular','low camera'),
('cowboy07','v07_t10_a',288,768,1018,1467,None,'regular','long vest; feet cut'),('police13','v13_t17.8_a',315,823,870,1260,None,'round','close low angle; legs perspective'),
('glasses13','v13_t17.8_a',96,223,880,986,1166,'regular','small figure'),('yellow21','v21_t13_a',787,970,999,1142,1342,'regular','walking, knees bent'),
('small23','v23_t37_a',36,221,988,1161,1390,'slim',''),('farmer05','v05_t17.5_a',308,592,1035,1291,1653,'regular',''),
('tophat23','v23_t37_a',318,696,862,1208,1668,'regular',''),('ranger24','v24_t30_a',385,691,1014,1263,1554,'regular',''),
('whitehat25','v25_t40_a',715,940,787,980,1217,'slim',''),('police02','v02_t32_a',52,346,946,1182,1439,'regular','near camera'),
('greenR22','v22_t41_a',740,964,940,1188,None,'round','beard covers the torso top; one leg raised'),
('purple25','v25_t14_a',484,837,791,1217,1435,'robe','long official robe'),('white22','v22_t41_a',494,678,956,1192,1416,'tunic',''),
('blue22','v22_t7_a',0,234,974,1286,None,'tunic','feet cut')]
OURS=[('customsA_6v',RVKV,313,415,434,547,659,'customs',''),('police_6v',RVKV,570,688,549,673,797,'police','walking 3/4-ish'),
('customsB_6v',RVKV,1138,1251,411,533,665,'customs',''),('sailor_6v',RVKV,1432,1540,409,524,654,'sailor',''),
('flatcap_6v',RVKV,1653,1778,423,544,683,'flatcap',''),('customs_6s',RVKS,436,530,299,392,490,'customs',''),
('sailor_6s',RVKS,659,745,300,393,486,'sailor',''),('vestA_6s',RVKS,1321,1450,291,413,None,'vest','low angle; feet cut'),
('vestB_6s',RVKS,1726,1859,292,422,None,'vest','feet cut')]
def ratios(r):
    n,s,xl,xr,yc,yh,ys,c,note=r; hw=xr-xl; hh=hw/1.04
    return dict(name=n,cls=c,HW=hw,torso_HW=round((yh-yc)/hw,3),torso_HH=round((yh-yc)/hh,3),legs_HH=None if ys is None else round((ys-yh)/hh,3),note=note)
def st(v):
    v=[x for x in v if x is not None]; q=np.percentile(v,[25,50,75]); return dict(n=len(v),med=round(float(q[1]),3),iqr=[round(float(q[0]),3),round(float(q[2]),3)])
R=[ratios(r) for r in RICK]; O=[ratios(r) for r in OURS]
cap=[r for r in R if r['cls'] in ('regular','slim','round')]
legok=[r for r in cap if r['legs_HH'] is not None and 'close' not in r['note']]
out=dict(rick_capsule_torso_HW=st([r['torso_HW'] for r in cap]),rick_capsule_torso_HH=st([r['torso_HH'] for r in cap]),
 rick_capsule_legs_HH=st([r['legs_HH'] for r in legok]),rick_tunic_robe_torso_HW=st([r['torso_HW'] for r in R if r['cls'] in('tunic','robe')]),
 ours_torso_HW=st([r['torso_HW'] for r in O]),ours_torso_HH=st([r['torso_HH'] for r in O]),ours_legs_HH=st([r['legs_HH'] for r in O]),
 rick_videos=sorted(set(r[1][:3] for r in RICK)))
if __name__=='__main__':
    for r in R+O: print(r)
    for k,v in out.items(): print(k,v)
    json.dump(dict(rick=R,ours=O,stats=out),open('torso_height.json','w'),indent=1)
