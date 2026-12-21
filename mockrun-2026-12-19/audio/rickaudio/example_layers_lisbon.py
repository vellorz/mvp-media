import json,sys
D='/home/user/audio_work/rich/new/';F=lambda n:D+n+'.mp3'
def plan(music,**kw):
    p=json.load(open('/home/user/audio_work/lisbon/mp_q2.json'));p['sfx_edl']='/home/user/audio_work/lisbon/pkb/sfx_edl.json'
    L=[]
    def a(n,f,db,**k): L.append(dict(file=F(n),t=f/30 if isinstance(f,int) else f,db=db,**k))
    # S01 gate slam: sub boom + splinters + ring
    a('lay_boom_2',28,-5,max_s=.9); a('lay_debris_1',30,-13,max_s=.8); a('lay_iron_1',85,-15,max_s=.5,pan=.3)
    a('lay_cloth_0',150,-15,max_s=.5,align='peak'); a('lay_cloth_1',190,-15,max_s=.5,align='peak',pan=-.3)
    # S03 belly, S04 spoon on head
    a('lay_boom_1',310,-9,max_s=.6,lp=900); a('lay_cloth_2',306,-15,max_s=.4,align='peak'); a('lay_boom_3',374,-10,max_s=.5); a('lay_clatter_0',377,-14,max_s=.6,pan=.3)
    a('lay_cloth_1',497,-15,max_s=.4,align='peak')
    # knocks: wood body under each (keep knuckle on top)
    for f in (538,542,546): a('lay_boom_3',f,-9,max_s=.22,lp=700)
    a('lay_cloth_0',564,-14,max_s=.5,align='peak')
    # S10/11 bakery work
    a('lay_clatter_1',786,-12,max_s=.8,pan=-.3); a('lay_clatter_2',819,-14,max_s=.8,pan=.4); a('lay_clatter_0',909,-13,max_s=.7,pan=-.2)
    a('lay_cloth_1',966,-15,max_s=.4,align='peak',pan=.4)
    # bite
    a('lay_bite_0',1107,-3,max_s=.6); a('lay_debris_0',1112,-17,max_s=.6)
    a('lay_cloth_0',1171,-13,max_s=.5,align='peak',pan=-.4); a('lay_cloth_2',1177,-14,max_s=.5,align='peak',pan=.4); a('lay_cloth_1',1191,-15,max_s=.4,align='peak')
    a('lay_boom_1',1332,-10,max_s=.5); a('lay_cloth_0',1332,-8,max_s=.6,align='peak')
    # oven + iron door
    a('lay_iron_3',1371,-10,max_s=.9); a('lay_fire_1',1385,-7,max_s=1.2); a('lay_fire_0',1392,-10,max_s=1.0,pan=.3)
    a('lay_iron_0',1426,-2,max_s=1.4,fade=.6); a('lay_boom_0',1426,-5,max_s=1.0); a('lay_iron_2',1481,-5,max_s=1.2,fade=.5); a('lay_boom_3',1481,-8,max_s=.6)
    # turn: riser into the breath
    a('lay_riser_0',50.1,-9,align='peak',max_s=.1)
    a('lay_boom_2',50.45,-8,max_s=1.0)
    a('lay_iron_1',1748,-12,max_s=.7); a('lay_clatter_1',1853,-13,max_s=.7,pan=.3); a('lay_clatter_2',1909,-12,max_s=.7,pan=-.2); a('lay_cloth_1',1942,-15,max_s=.4,align='peak')
    # camera whips: bright air + swish layered over whoosh_pass, peak mid-whip
    for i,t in enumerate((15.56,19.44,31.02,38.38,46.62,56.58,59.98,62.54)): a('lay_whip_%d'%(i%4),t+.12,-13,align='peak',max_s=.35,pan=(-.2 if i%2 else .2))
    p['layers']=L
    A=lambda n,t0,t1,db,**k: dict(file=F(n),t0=t0,t1=t1,db=db,**k)
    p['ambience']=[A('amb_courtyard_0',0,15.6,-27),A('amb_river_1',15.5,24.98,-26),A('amb_bakery_1',24.9,31.1,-26),A('amb_river_1',31.0,38.45,-27,src_in=3),A('amb_queue_0',38.35,45.3,-24),A('amb_bakery_0',45.2,50.1,-25),A('amb_queue_1',52.7,56.65,-24),A('amb_bakery_1',56.55,62.6,-26,src_in=4),A('amb_queue_0',62.5,65.84,-28,src_in=5)]
    p['cues']=music; p.update(sfx_lp_hz=14000,sfx_tail_scale=1.8); p.update(kw); return p
