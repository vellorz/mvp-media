"""FINAL version layers (Dec 22): version 2 plus the new details, frames from assembly/SOUND_CUES_V3.md.
Version 2 layers: plan3 for shots not re-released, new sounds for the V2 shots, sharper big hits.
env V2 = comma list of shots built as version 2 (default: all known here)."""
import os,glob,subprocess,numpy as np,librosa,soundfile as sf
import plan3 as P3
D,K=P3.D,P3.K; F=P3.F; STEP,CL,SW=P3.STEP,P3.CL,P3.SW
RANGE=dict(S01=(0,108),S02=(108,261),S03=(261,348),S04=(348,401),S05=(401,467),J2=(0,0),S10=(749,888),S11=(888,931),S12=(931,1002),S13=(1002,1078),S14=(1078,1121),S15=(1121,1151),S16=(1151,1211),S17=(1211,1307),S18=(1307,1357),S19=(1357,1399),S20=(1399,1509),S21=(1509,1585),S22=(1585,1697),S23=(1697,1799),S24=(1799,1876),S25=(1876,1975))
V2=[s for s in os.environ.get('V2',','.join(RANGE)).split(',') if s]
def cut(f,name,t0,t1):   # a piece of a take as its own file
    o=f'sharp/{name}.wav'
    if not os.path.exists(o):
        y,_=librosa.load(F(f),sr=48000,mono=False); y=np.atleast_2d(y); sf.write(o,y[:,int(t0*48000):int(t1*48000)].T,48000)
    return os.path.abspath(o)
def sharp(f,rise=.022,floor=-16):
    """hold back what comes before the loudest moment, so the hit arrives in ~20-40 ms (Rick 20-60) instead of swelling up"""
    o='sharp/'+os.path.basename(f)[:-4]+'_sh.wav'
    if not os.path.exists(o):
        y,_=librosa.load(f,sr=48000,mono=False); y=np.atleast_2d(y); m=(y**2).mean(0); e=np.convolve(m,np.ones(480)/480,'same'); k=int(e.argmax())
        t=(np.arange(y.shape[1])-k)/48000; g=np.interp(t,[-rise-.012,-.012],[floor,0]); sf.write(o,(y*10**(g/20)).T,48000)
    return os.path.abspath(o)
def plan5(music,hero=0.,det=0.,space=0.,crack=0.,sh=1,midcut=0.,**kw):
    p=P3.plan3(music,hero=hero,det=det,space=0,crack=crack,**kw); p['vo']=os.environ.get('VO',p['vo']); inside=lambda t:any(RANGE[s][0]<=t*30+.5<RANGE[s][1] for s in V2)
    L=[l for l in p['layers'] if not inside(l['t'])]; c={}
    def a(n,f,db,**k):
        if isinstance(n,list): c[id(n)]=c.get(id(n),-1)+1;n=n[c[id(n)]%len(n)]
        k.setdefault('align','peak'); L.append(dict(file=n if '/' in n else F(n),t=f/30,db=db,**k))
    H=lambda n,f,db,**k:a(n,f,db+hero,**k)
    d=lambda n,f,db=-17,**k:a(n,f,db+det,**{'max_s':.35,'det':1,**k})
    C=lambda n,f,db,**k:a(n,f+1.2,db+hero+crack,**{'max_s':.45,'hp':900,**k})   # bright crack after the thump
    def steps(fs,db=-17):
        for i,f in enumerate(fs): d(STEP,f,db,pan=(-.25 if i%2 else .25),max_s=.2)
    if 'S01' in V2:
        d('door_open_wood_1',38,-16,max_s=.5); steps((44,52),-18); d('big_whoosh_1',55,-13,max_s=.15)
        H('big_gate_3',60,-3,max_s=1.3,fade=.6); C('lay_debris_0',61.5,-13); d(CL,68,-15)
        d('det_lock_1',83,-12,max_s=.3); d('click_switch_1',88,-13); d('door_latch_2',91,-13); d('det_rattle_2',98,-17)
        a(cut('v2_ring_3','ring_drop',3.98,4.45),71,-11+det,max_s=.35,keep=1); a('lay_iron_2',75,-17+det,max_s=.1,keep=1); a('lay_iron_3',78.5,-21+det,max_s=.08,keep=1)   # door ring falls on the step
        a('lay_debris_1',64,-19+det,align='start',max_s=.4,fade=.25,keep=1); a('lay_cloth_1',74,-18+det,max_s=.25,keep=1)   # grit from the arch, soldier shakes it off
    if 'S02' in V2:
        a(cut('v2_ring_3','ring_roll',.3,1.65),111,-13+det,align='start',max_s=1.3,fade=.4,keep=1)
        a(cut('v2_ring_0','ring_fall',3.1,4.4),150,-11+det,max_s=.9,fade=.4,keep=1)
        d(CL,131,-18); steps((183,189,195,201,207),-16); steps((201,210),-19)
        for i,f in enumerate((223,232,241,249)):
            H('v2_hammer_%d'%i,f,(-6,-9,-8,-5)[i],max_s=.35); d('lay_boom_3',f-.8,-17,max_s=.2,lp=700)
        a('det_coins_1',185,-17+det,max_s=.1,keep=1); a('det_coins_2',188,-18+det,max_s=.1,keep=1); a('det_coins_3',191,-19+det,max_s=.15,keep=1)   # soldier dangles the key
    if 'S03' in V2:
        for i,(f0,f1) in enumerate(((281,297),(305,322),(328,340))):
            a('pop_bubbly_%d'%(1+i),f0+1,(-4,-4,-9)[i]+det,max_s=.3,pan=(-.15,0,.15)[i],keep=1); a('det_bubble_%d'%i,f1,-7+det,max_s=.3,pan=(-.15,0,.15)[i],keep=1)
        d('det_wobble_2',344,-13,max_s=.4)
        a('lay_cloth_0',320,-19+det,max_s=.3,keep=1)
    if 'S04' in V2:
        d(SW,366,-13); H('big_bonk_2',392,-5,max_s=.7); C('lay_clatter_1',393.5,-15); d('impact_head_wood_1',398,-9,max_s=.3); d('det_chime_3',388,-19,max_s=.6)
    if 'S05' in V2:
        steps((404,410),-19); d(CL,414,-15); d('det_swipe_1',420,-17); H('big_scroll_3',425,-11,max_s=.5); d('page_1',429.5,-14); d('det_chime_0',436,-20,max_s=.6); d(CL,459,-15); steps((462,466),-18)
    if 'J2' in V2:   # S06-S09 version 2: plan3 stays, the new hits replace what sat near them
        L[:]=[l for l in L if not (l.get('det') and any(a0<=l['t']*30<=b0 for a0,b0 in ((556,569),(648,684),(738,749))))]
        a(SW,563,-14+det,max_s=.3,keep=1); H('thud_deep_1',653,-9,max_s=.3); C('lay_whip_1',652.3,-16); H('thud_deep_2',660,-6,max_s=.35); C('lay_whip_2',659.3,-13)
        a(CL,677,-15+det,max_s=.3,keep=1); a('det_swipe_1',744,-15+det,max_s=.25,keep=1)
        for i,f in enumerate((601,606,610)): a('lay_cloth_%d'%i,f,-21+i+det,max_s=.08,keep=1)   # thread strains
        a('v3_pop',612,-6+det,max_s=.13,keep=1); a('pop_bubbly_1',612,-10+det,max_s=.12,keep=1); a('det_swipe_1',614,-17+det,max_s=.1,keep=1); a('v3_ping',615,-7+det,max_s=.85,fade=.45,pan=.2,keep=1)
        a('det_coins_2',628,-18+det,max_s=.08,keep=1); a('det_coins_3',636,-21+det,max_s=.07,keep=1); a(cut('v3_coin_0','coinend',.95,1.36),646,-20+det,max_s=.4,keep=1)
        a('v3_sleeve_1',562,-19+det,max_s=.3,keep=1); a('lay_cloth_1',747,-16+det,max_s=.2,keep=1)
    if 'S10' in V2:
        a('v3_sleeve_0',754,-11+det,max_s=.4,pan=-.15,keep=1); a('v3_sleeve_3',763,-12+det,max_s=.4,pan=.15,keep=1); d('put_down_wood_7',778,-13); d('put_down_wood_3',783,-11); H('big_egg_2',787,-9,max_s=.6); d('det_bubble_2',795,-13); d('put_down_plate_wood_0',798,-16); steps((770,803,841,877),-18)
        H('big_dough_1',809,-8,max_s=.4); H('big_dough_0',817,-9,max_s=.4); H('big_dough_2',825,-9,max_s=.4)
        d('press_whisk_metal_3',849,-13); d('lay_clatter_1',858,-16,max_s=.3); a('det_bubble_3',864,-13+det,max_s=.15,keep=1); a('lay_cloth_0',830,-18+det,max_s=.12,keep=1); a('lay_cloth_1',833,-19+det,max_s=.12,keep=1); a('det_bubble_1',869,-15+det,max_s=.12,keep=1); a('det_bubble_2',874,-14+det,max_s=.15,keep=1); d(SW,881,-15)
    if 'S11' in V2:
        d('lay_fire_1',891,-15,max_s=.6); d('paper_slide_3',899,-15,max_s=.5); d('pop_expression_2',907.5,-19,max_s=.15); H('put_down_tray_metal_2',904,-9,max_s=.5); d('pop_boing_1',911,-14,max_s=.3); d(CL,925,-17)
    if 'S19' in V2:
        steps((1359,1363),-17); d('grab_1',1366,-13); a('door_open_wood_1',1375,-15+det,max_s=.5,keep=1); H('big_oven_1',1382,-8,max_s=.5); H('big_fire_3',1383,-3,max_s=1.,fade=.5); C('lay_fire_1',1384,-14); steps((1391,),-17); d(SW,1395,-17)
    if 'S20' in V2:
        a('paper_slide_3',1415,-13+det,max_s=.5,keep=1); H('big_door_2',1425,-4,max_s=.7,fade=.4); a('lay_boom_3',1425.3,-11+hero,max_s=.25,lp=700); C('lay_iron_1',1426,-13)
        d('door_latch_2',1429,-11); d('det_rattle_0',1432,-14,max_s=.2); H('v2_padlock_3',1434,-6,max_s=.4); d('det_lock_3',1441,-11,max_s=.12); a('det_lock_2',1444,-9+det,max_s=.3,keep=1); a('det_rattle_1',1448,-17+det,max_s=.1,keep=1); a('put_down_wood_7',1453,-14+det,max_s=.15,keep=1); a('det_rattle_2',1455,-13+det,max_s=.07,keep=1); a('det_rattle_0',1458,-12+det,max_s=.1,keep=1); a('put_down_wood_3',1460,-14+det,max_s=.15,keep=1); a('lay_cloth_2',1464,-20+det,max_s=.2,keep=1); a('det_coins_1',1468,-17+det,max_s=.25,keep=1); a(SW,1385,-15+det,max_s=.25,lp=3000,keep=1)
        steps((1459,1466,1473,1480),-17); steps((1470,1477,1484,1492),-18); steps((1483,1494),-20); 
        for i,f in enumerate((1478,1490,1501)): d('pop_expression_%d'%(1+i),f,-16,max_s=.2)
    if 'S21' in V2:
        d(CL,1511,-17); H('big_reveal_3',1518,-2,max_s=1.3,fade=.7); d(SW,1516,-15); d(CL,1524,-13,max_s=.15); d(SW,1529,-14); d(CL,1538,-13,max_s=.15); d('det_chime_3',1552,-17,max_s=.8); d(CL,1572,-18)
        a('v3_blow_a',1541,-9+det,max_s=.2,keep=1); a('v3_blow_b',1545,-10+det,max_s=.25,keep=1)
    if 'S12' in V2:   # frames read from the version 2 previews; nobody walks before f955
        a(os.path.abspath('sharp/sugar_trickle.wav'),931,-27+det,align='start',max_s=.9,fade=.2,pan=.1,keep=1); steps((937,945,953,961,969,977,985,993),-17); steps((967,983,999),-18); d(SW,974,-17); d(CL,945,-18)
    if 'S13' in V2:
        steps((1009,1015,1021),-16); d(CL,1041,-18); d('lay_bite_0',1059,-15,max_s=.25); H('det_wobble_1',1068.6,-13,max_s=.5); d('big_burnt_0',1071,-19,max_s=.7); d('pop_expression_4',1074,-15,max_s=.2); a('put_down_wood_3',1071.5,-18+det,max_s=.1,keep=1); a('grab_1',1047,-17+det,max_s=.12,keep=1)
    if 'S14' in V2:
        steps((1093,1098,1103),-15); d(CL,1106,-15); a('grab_1',1110,-15+det,max_s=.15,keep=1); H('big_bite_1',1117,-8,max_s=.7,hp=90); a('drop_cloth_cloth_2',1115.8,-9+hero,max_s=.3)
    if 'S15' in V2:
        d('lay_debris_0',1124,-17,max_s=.5); d('pop_bubbly_3',1135,-14); d('det_chime_1',1141,-21,max_s=.6)
    if 'S16' in V2:
        a('det_run_3',1157,-13+det,align='start',max_s=.9,keep=1); a('det_run_0',1181,-12+det,align='start',max_s=.95,keep=1); d(CL,1166,-16); d('pop_expression_1',1186,-16); d(SW,1196,-15)
    if 'S17' in V2:   # the queue stands: cloth, pointing and coins, no footsteps
        a('pop_bubbly_2',1229,-19+det,max_s=.12,keep=1); d(CL,1239,-16); steps((1256,1262,1268,1274,1280),-22); d('pop_expression_2',1252,-17,max_s=.2); d(CL,1266,-17); d('det_coins_0',1283,-16,max_s=.6)
    if 'S22' in V2:   # nobody walks: phone up, photo, phone down, tram comes in from the back
        d(SW,1591,-16); d('put_down_plate_wood_1',1600,-17,max_s=.3); d('det_chime_0',1613,-20,max_s=.5); d(SW,1631,-17); a('det_tram_0',1640,-9+det,max_s=1.9,align='start',fade=.7,keep=1); d('det_chime_2',1652,-18,max_s=.6); d(CL,1626,-18)
    if 'S18' in V2:
        a('big_whoosh_1',1306,-15+det,max_s=.3,keep=1); a('lay_cloth_0',1317,-17+det,max_s=.25,keep=1); a('lay_cloth_1',1323,-18+det,max_s=.25,keep=1); d(CL,1344,-15); H('big_cloth_2',1354,-9,max_s=.35); d('pop_expression_3',1346,-16)
    if 'S23' in V2:
        a('door_open_wood_1',1714,-14+det,max_s=.6,keep=1); steps((1710,1717,1723),-18); H('big_door_2',1729,-6,max_s=.7); C('lay_iron_1',1730,-15); d('det_rattle_2',1734,-15,max_s=.2)
        steps((1737,1746),-17); d('grab_1',1762,-15); a('det_lock_2',1766,-12+det,max_s=.15,keep=1); H('v2_padlock_3',1772,-8,max_s=.4); a('det_lock_1',1779,-15+det,max_s=.12,keep=1); a('det_rattle_1',1782,-15+det,max_s=.12,keep=1); a('det_lock_3',1788,-14+det,max_s=.12,keep=1); a('det_coins_1',1791,-17+det,max_s=.3,keep=1)
    if 'S24' in V2:   # final: tray leaves the oven and never touches the table
        for i,f in enumerate((1803,1811,1819,1831,1839)): a('big_dough_%d'%(i%3),f,(-9,-11,-10,-12,-13)[i]+(hero if i==0 else det),max_s=.22,**({} if i==0 else dict(det=1,keep=1)))
        d('press_whisk_metal_3',1825,-17,max_s=.4); H('put_down_tray_metal_1',1838,-10,max_s=.4); a('paper_slide_3',1843,-15+det,max_s=.35,keep=1); d('big_burnt_1',1849,-20,max_s=.6); d('det_chime_1',1854,-19,max_s=.6)
    if 'S25' in V2:
        steps((1882,1890,1898,1906),-17); d('det_wobble_1',1909,-14,max_s=.4); d(CL,1918,-14); d('thud_book_1',1922,-10,max_s=.3); d(SW,1920,-15)
        d('det_chime_2',1938,-19,max_s=.8); d(CL,1933,-17); d('big_whoosh_2',1933,-15,max_s=.25)
        a(cut('v2_cough_3','cough_a',.5,.72),1925,-9+det,max_s=.25,keep=1); a(cut('v2_cough_3','cough_b',.70,1.0),1929,-11+det,max_s=.3,keep=1)
    # whooshes only where the camera really whips (read from the joined version 2 cut); soft blends get none
    for i,(sh_,f0) in enumerate((('S20',1399),('S23',1697),('S24',1799),('S25',1876))):
        if sh_ in V2: a('big_whoosh_%d'%(1+i%3),f0+1.5,-13+det,max_s=.25)
    if space:
        keep=[]
        for l in sorted([l for l in L if l.get('det') and not l.get('keep')],key=lambda l:-l['db']):
            if all(abs(l['t']-m['t'])>=space for m in keep): keep.append(l)
        L=[l for l in L if not l.get('det') or l.get('keep') or l in keep]
    for l in L:
        l.pop('keep',None); n=os.path.basename(l['file'])
        if sh and n.startswith('big_') and not l.get('det') and not n.startswith('big_whoosh'): l['file']=sharp(l['file'])
    p['layers']=sorted(L,key=lambda l:l['t']); return p
