import json,glob,os
SD=int(os.environ.get('SD','1722')); DOOR=int(os.environ.get('DOOR','550'))   # frame the shop door is open
D='/home/user/audio_work/rich/new/';K='/home/user/audio_work/bank/'
def F(n):
    g=glob.glob(D+n+'.mp3') or glob.glob(K+n+'.mp3') or sorted(glob.glob(K+n.rsplit('_',1)[0]+'_[0-9]*.mp3')) or sorted(glob.glob(D+n.rsplit('_',1)[0]+'_[0-9]*.mp3')); assert g,n; return g[0]
STEP=['step_stone_%d'%i for i in range(4)];SW=['det_swipe_%d'%i for i in range(4)];CL=['lay_cloth_%d'%i for i in range(3)]
def plan3(music,hero=0.0,det=0.0,space=0.0,TRAM=0,crack=0.0,**kw):
    p=json.load(open('/home/user/audio_work/lisbon/mp_q2.json'));p['sfx_edl']='/home/user/audio_work/lisbon/pkv3/sfx_edl.json';L=[];c={}
    def a(n,t,db,**k):
        if isinstance(n,list): c[id(n)]=c.get(id(n),-1)+1;n=n[c[id(n)]%len(n)]
        k.setdefault('align','peak');L.append(dict(file=F(n),t=t,db=db,**k))
    H=lambda n,t,db,**k:a(n,t,db+hero,**k)      # big composite hits: low body peaks ~45 ms before the crack on the contact frame
    d=lambda n,t,db=-17,**k:a(n,t,db+det,**{'max_s':.35,'det':1,**k})   # small detail sounds
    steps=lambda ts,db=-19:[d(STEP,t,db,pan=(-.25 if i%2 else .25),max_s=.2) for i,t in enumerate(ts)]
    # S01
    d('door_open_wood_1',.75,-16,max_s=.5); steps((.25,.6,.95),-19); d('big_whoosh_1',1.33,-13,max_s=.15); H('big_gate_3',1.49,-3,max_s=1.3,fade=.6); d('lay_debris_1',1.63,-15,max_s=.7); d('det_rattle_2',1.95,-15,max_s=.6)
    steps((1.82,2.02),-14); d('click_switch_1',2.36,-14); d('det_lock_1',2.80,-11,max_s=.4); d('door_latch_2',3.12,-14); d(CL,3.45,-18)
    # S02
    d(CL,3.95); steps((4.3,4.62)); d('det_rattle_0',5.12,-13,max_s=.6); d('click_2',5.98,-15); d('det_rattle_1',6.2,-17); steps((6.4,6.72)); steps((7.04,7.36,7.68,8.0,8.32),-16); d('det_rattle_2',7.7,-17); d(SW,8.7,-15)   # soldiers march off
    # S03
    d('det_wobble_3',9.5,-15,max_s=.3); d('det_wobble_0',10.12,-15,max_s=.35); H('big_belly_2',11.03,-5,max_s=.8); d('det_wobble_2',11.47,-13,max_s=.4); d(CL,10.6,-19)
    for i,(f0,f1) in enumerate(((283,297),(306,324),(333,347))):   # house, bed, soup: soft pop in, softer burst
        a('pop_bubbly_%d'%(1+i),f0/30,(-4,-4,-9)[i]+det,max_s=.3,pan=(-.15,0,.15)[i]); a('det_bubble_%d'%i,f1/30,-7+det,max_s=.3,pan=(-.15,0,.15)[i])
    # S04
    steps((11.72,)); d(SW,12.2,-13); H('big_bonk_2',12.44,-5,max_s=.7); d('impact_head_wood_1',12.68,-10,max_s=.3); d('det_rattle_2',12.8,-15,max_s=.4); d('det_chime_3',13.02,-17,max_s=.8); d('pop_bubbly_1',12.98,-16)
    # S05
    H('big_scroll_3',13.95,-12,max_s=.6); d('paper_slide_3',14.83,-15); d('page_1',14.5,-17); d('det_chime_0',15.22,-20,max_s=.6)
    # S06
    steps((15.92,16.24,16.57,16.9,17.22),-17); d(CL,16.4,-19); d(SW,17.55,-16)
    # S07 knocks: body under each fist, then latch, door
    for t in (17.905,18.04,18.17): a('lay_boom_3',t,-7+hero,max_s=.25,lp=700)
    DT=DOOR/30; d('door_latch_1',18.22,-14); H('big_door_1',DT+.05,-9,max_s=.8); d('pop_expression_4',18.75,-17); steps((18.9,),-19)
    # S08 laugh
    d('det_wobble_1',20.2,-15,max_s=.5); d('drop_cloth_cloth_1',20.75,-13); H('big_belly_1',21.32,-6,max_s=.7); d('det_wobble_2',21.72,-14,max_s=.5); d('det_rattle_3',21.9,-16,max_s=.5)
    for i in range(10): a('det_wobble_%d'%(i%4),(605+6.5*i)/30,-15-.5*abs(i-3)+det,max_s=.2)   # belly bounces, every 6.5 frames
    # S09
    d('pop_expression_2',22.52,-15); d(SW,23.05,-15); d('pop_bubbly_2',23.5,-16); d(SW,24.12,-13); d('det_coins_1',24.72,-17,max_s=.6)
    # S10 bakery
    d('grab_0',25.27,-16); d('put_down_wood_7',25.63,-13); d('put_down_wood_3',25.80,-11); H('big_egg_2',25.94,-9,max_s=.6); d('det_bubble_2',26.23,-12); d(CL,26.45,-18); d('put_down_plate_wood_0',26.6,-15)
    H('big_dough_1',27.02,-8,max_s=.4); H('big_dough_0',27.36,-9,max_s=.4); H('big_dough_2',27.69,-9,max_s=.4); d('press_whisk_metal_3',28.15,-13); d('lay_clatter_1',28.33,-15,max_s=.4); d('det_bubble_3',28.67,-14); d('det_bubble_0',29.0,-14); d('det_bubble_2',29.33,-14)
    # S11
    d('lay_fire_1',29.85,-15,max_s=.7); d('paper_slide_3',30.35,-15,max_s=.5); H('put_down_tray_metal_2',30.80,-8,max_s=.5); d('lay_clatter_0',30.88,-15,max_s=.4); d('det_chime_2',30.55,-20,max_s=.5)
    # S12
    steps((31.35,31.62,31.9,32.2,32.48,32.76),-17); d(SW,32.3,-17); d(CL,32.95,-18)
    # S13
    d(SW,33.6,-16); d('pop_expression_4',34.56,-15); d(CL,34.95,-16); H('det_wobble_1',35.62,-13,max_s=.5); d('big_burnt_0',35.70,-19,max_s=.7)
    # S14, S15
    d(SW,36.15,-16); H('big_bite_1',37.22,-8,max_s=.7,hp=90); a('drop_cloth_cloth_2',37.18,-9+hero,max_s=.3); d('lay_debris_0',37.45,-17,max_s=.5); d('pop_bubbly_3',37.8,-14); d('det_chime_1',38.0,-22,max_s=.6)
    # S16
    d('det_run_3',38.95,-12,max_s=.9); d('det_run_0',39.6,-13,max_s=.8); d(CL,39.05,-16); d('pop_expression_1',39.72,-16); d(SW,40.0,-15)
    # S17
    d('det_run_0',41.05,-15,max_s=.7); steps((41.5,41.75,42.0),-17); steps((42.85,43.1,43.35),-18); d('det_coins_0',43.5,-17,max_s=.6)
    # S18
    d('big_whoosh_3',44.5,-14,max_s=.15); H('big_cloth_2',44.70,-5,max_s=.6); d('pop_expression_3',44.95,-15); d('det_wobble_3',45.1,-15)
    # S19
    d('det_rattle_1',45.3,-14,max_s=.5); H('door_door_metal_2',45.68,-9,max_s=.5); d('big_oven_1',45.75,-14,max_s=.4); d('big_whoosh_2',45.95,-13,max_s=.2); H('big_fire_3',46.06,-4,max_s=1.0,fade=.5); d('lay_fire_0',46.3,-14,max_s=.7)
    # S20
    d('door_latch_2',46.84,-14); d('paper_1',47.13,-13); H('big_vault_1',47.56,-3,max_s=1.4,fade=.6); d('det_lock_2',48.02,-10,max_s=.4); steps((48.55,48.75,48.95,49.15,49.35),-17); d(SW,49.85,-13); d('pop_expression_2',49.98,-15)
    # S21 turn
    H('big_reveal_3',50.60,-4,max_s=1.5,fade=.7); d('grab_1',50.34,-15); d(CL,51.1,-17); d('paper_slide_1',51.75,-18); d(SW,52.0,-17); d('det_chime_3',52.34,-18,max_s=.8)
    # S22
    steps((53.0,53.3),-18); d('det_tram_%d'%TRAM,53.57,-9,max_s=2.2,align='start',fade=.7); d('put_down_plate_wood_1',54.08,-14); d('det_chime_0',54.3,-20,max_s=.6); steps((55.75,),-18); d(CL,56.1,-18)
    # S23
    H('big_door_2',SD/30-.017,-7,max_s=.7); d('lay_iron_2',SD/30+.113,-15,max_s=.6); d(CL,58.3,-18); d('page_2',58.7,-18); d('det_lock_3',59.38,-10,max_s=.4)
    # S24
    H('big_dough_0',60.06,-9,max_s=.3); d('big_dough_1',60.33,-11,max_s=.25); d('big_dough_2',60.6,-11,max_s=.25); d('det_bubble_2',60.9,-16); d('det_swipe_1',61.25,-15); d('big_burnt_1',61.6,-20,max_s=.6); H('put_down_tray_metal_1',61.5,-9,max_s=.5); d('lay_clatter_2',61.62,-14,max_s=.4)
    # S25
    steps((62.75,63.0,63.25,63.5),-17); H('put_down_plate_wood_2',63.87,-9,max_s=.5); d('det_chime_2',64.0,-19,max_s=.8); d(CL,64.2,-17); d('det_wobble_0',64.45,-16); d('pop_expression_4',65.0,-17)
    for i,t in enumerate((15.56,19.44,31.02,38.38,46.62,56.58,59.98,62.54)):
        a('big_whoosh_%d'%(1+i%3),t+.05,-13+det,max_s=.25)
    # the bright crack lands ~50 ms after the low thump (Rick: 58 ms median, in 68 % of his big hits), not together with it
    for n,t,db in (('lay_debris_0',1.59,-13),('lay_clatter_1',12.50,-14),('lay_whip_1',11.09,-17),('door_latch_1',DT+.11,-14),('lay_whip_2',21.38,-17),('lay_whip_0',44.76,-14),('lay_iron_1',47.65,-13),('lay_fire_1',46.12,-14),('lay_debris_1',50.7,-17)): a(n,t-.01,db+hero+crack,max_s=.45,hp=900)
    if space:   # keep the strongest small sounds, at least `space` s apart (Rick: ~38 clear effects/min, p90 52)
        keep=[]
        for l in sorted([l for l in L if l.get('det')],key=lambda l:-l['db']):
            if all(abs(l['t']-m['t'])>=space for m in keep): keep.append(l)
        L=[l for l in L if not l.get('det') or l in keep]
    p['layers']=L;p['ambience']=[];p['dropouts']=[];p['cues']=music
    p.update(sfx_lp_hz=12000,sfx_tail_scale=1.0,hero_boost_db=0,sfx_peak_db=-10,vo_over_bed_db=15.0,duck_db=.5,duck_fast_db=1.5,gap_swell_db=.5,bed_bright_db=0,
      sfx_eq=[[60,2],[150,1],[300,0],[1200,0],[2000,-4],[4000,-4],[6000,0],[14000,2]]); p.update(kw); return p
