import json,glob
D='/home/user/audio_work/rich/new/';K='/home/user/audio_work/bank/'
def F(n):
    g=glob.glob(D+n+'.mp3') or glob.glob(K+n+'.mp3') or sorted(glob.glob(K+n.rsplit('_',1)[0]+'_[0-9]*.mp3')) or sorted(glob.glob(D+n.rsplit('_',1)[0]+'_[0-9]*.mp3')); assert g,n; return g[0]
STEP=['step_stone_%d'%i for i in range(4)];SW=['det_swipe_%d'%i for i in range(4)];CL=['lay_cloth_%d'%i for i in range(3)]
def plan2(music,hero=0.0,det=0.0,space=0.0,crack=0.0,**kw):
    p=json.load(open('/home/user/audio_work/lisbon/mp_q2.json'));p['sfx_edl']='/home/user/audio_work/lisbon/pkb/sfx_edl.json';L=[];c={}
    def a(n,t,db,**k):
        if isinstance(n,list): c[id(n)]=c.get(id(n),-1)+1;n=n[c[id(n)]%len(n)]
        k.setdefault('align','peak');L.append(dict(file=F(n),t=t,db=db,**k))
    H=lambda n,t,db,**k:a(n,t,db+hero,**k)      # big composite hits: low body peaks ~45 ms before the crack on the contact frame
    d=lambda n,t,db=-17,**k:a(n,t,db+det,**{'max_s':.35,'det':1,**k})   # small detail sounds
    steps=lambda ts,db=-19:[d(STEP,t,db,pan=(-.25 if i%2 else .25),max_s=.2) for i,t in enumerate(ts)]
    # S01
    d('big_whoosh_1',.72,-13,max_s=.15); H('big_gate_3',.89,-3,max_s=1.3,fade=.6); d('lay_debris_1',1.02,-15,max_s=.7); d('det_rattle_2',1.32,-15,max_s=.6)
    steps((1.87,2.12,2.38)); d('det_lock_1',2.80,-12,max_s=.4); d('door_latch_2',3.12,-13); d(CL,3.45,-18)
    # S02
    d(CL,3.95); steps((4.3,4.62)); d('det_rattle_0',5.12,-13,max_s=.6); d('click_2',5.98,-15); d('det_rattle_1',6.2,-17); steps((6.4,6.72)); d('thud_book_3',7.34,-13,max_s=.5); d('paper_3',7.73,-13); d('paper_1',8.1,-17); d(SW,8.62,-15)
    # S03
    d('det_wobble_3',9.5,-15,max_s=.3); d('det_wobble_0',10.12,-15,max_s=.35); H('big_belly_2',10.30,-5,max_s=.8); d('det_wobble_2',11.15,-14,max_s=.4); d(CL,10.8,-19)
    # S04
    steps((11.72,)); d(SW,12.2,-13); H('big_bonk_2',12.44,-5,max_s=.7); d('det_rattle_2',12.75,-14,max_s=.5); d('det_chime_3',13.02,-17,max_s=.8); d('pop_bubbly_1',12.98,-16)
    # S05
    H('big_scroll_3',14.10,-12,max_s=.6); d('paper_slide_3',14.83,-15); d('page_1',14.5,-17); d('det_chime_0',15.22,-20,max_s=.6)
    # S06
    steps((15.92,16.24,16.57,16.9,17.22),-17); d(CL,16.4,-19); d(SW,17.55,-16)
    # S07 knocks: body under each fist, then latch, door
    for t in (17.905,18.04,18.17): a('lay_boom_3',t,-7+hero,max_s=.25,lp=700)
    d('door_latch_1',18.62,-14); H('big_door_1',18.80,-9,max_s=.8); d('pop_expression_4',18.98,-17); steps((19.2,),-19)
    # S08 laugh
    d('det_wobble_1',20.2,-15,max_s=.5); d('drop_cloth_cloth_1',20.75,-13); H('big_belly_1',21.32,-6,max_s=.7); d('det_wobble_2',21.72,-14,max_s=.5); d('det_rattle_3',21.9,-16,max_s=.5)
    # S09
    d('pop_expression_2',22.52,-15); d(SW,23.05,-15); d('pop_bubbly_2',23.5,-16); d(SW,24.12,-13); d('det_coins_1',24.72,-17,max_s=.6)
    # S10 bakery
    steps((25.2,25.45)); d(CL,25.7,-17); d('put_down_wood_7',25.95,-14); H('big_egg_2',26.12,-9,max_s=.6); d('det_bubble_2',26.32,-13); d('put_down_plate_wood_0',26.82,-15); d('lay_clatter_1',27.0,-16,max_s=.4); d('big_egg_3',27.34,-15,max_s=.5); d('tear_1',27.62,-18); d('press_whisk_metal_3',27.9,-16)
    H('big_dough_1',28.40,-7,max_s=.4); d('det_bubble_3',28.78,-12); d('det_bubble_0',29.12,-14); d('det_bubble_2',29.4,-14)
    # S11
    d('lay_fire_1',29.85,-15,max_s=.7); H('put_down_tray_metal_2',30.28,-8,max_s=.6); d('lay_clatter_0',30.36,-14,max_s=.5); d('det_chime_2',30.62,-20,max_s=.6)
    # S12
    steps((31.35,31.62,31.9,32.2,32.48,32.76),-17); d(SW,32.3,-17); d(CL,32.95,-18)
    # S13
    d(SW,33.6,-16); d('grab_0',34.05,-14); d('pop_expression_4',34.56,-15); d(CL,34.95,-18); H('det_wobble_1',35.62,-9,max_s=.6); d('big_burnt_0',35.70,-19,max_s=.7)
    # S14, S15
    d(SW,36.15,-16); d('grab_1',36.4,-14); H('big_bite_1',36.92,-8,max_s=.7,hp=90); a('drop_cloth_cloth_2',36.88,-9+hero,max_s=.3); d('lay_debris_0',37.2,-17,max_s=.5); d('pop_bubbly_3',37.55,-14); d('det_chime_1',37.72,-22,max_s=.6)
    # S16
    d('det_run_3',38.95,-12,max_s=.9); d('det_run_0',39.6,-13,max_s=.8); d(CL,39.05,-16); d('pop_expression_1',39.72,-16); d(SW,40.0,-15)
    # S17
    d('det_run_0',41.05,-15,max_s=.7); steps((41.5,41.75,42.0),-17); d('door_latch_3',42.32,-14); d('door_open_wood_2',42.45,-14); steps((42.85,43.1,43.35),-18); d('det_coins_0',43.5,-17,max_s=.6)
    # S18
    d('big_whoosh_3',44.2,-14,max_s=.15); H('big_cloth_2',44.38,-5,max_s=.6); d('pop_expression_3',44.78,-15); d('det_wobble_3',44.98,-15)
    # S19
    d('thud_crate_1',45.48,-12,max_s=.4); H('door_door_metal_2',45.68,-8,max_s=.6); d('big_oven_1',45.75,-13,max_s=.5); d('big_whoosh_2',46.05,-12,max_s=.2); H('big_fire_3',46.14,-4,max_s=1.0,fade=.5); d('lay_fire_0',46.35,-14,max_s=.9)
    # S20
    steps((46.85,47.1),-17); H('big_vault_1',47.49,-3,max_s=1.4,fade=.6); d('lay_iron_2',47.65,-14,max_s=.9); d('det_lock_0',48.40,-11,max_s=.5); d('det_lock_2',48.72,-13,max_s=.4); H('big_vault_2',49.33,-5,max_s=1.2,fade=.5); d('door_latch_0',49.95,-13)
    # S21 turn
    H('big_reveal_3',50.60,-4,max_s=1.5,fade=.7); d(CL,51.1,-17); d('paper_slide_1',51.75,-16); d(SW,52.0,-17); d('det_chime_3',52.34,-18,max_s=.8)
    # S22
    steps((53.0,53.28,53.55),-18); d('det_coins_3',53.75,-18,max_s=.6); d('put_down_plate_wood_1',54.08,-13); d('det_chime_0',54.3,-19,max_s=.6); d('pop_bubbly_0',54.66,-17); steps((55.0,55.3,55.6),-18); d(CL,55.75,-18)
    # S23
    d(SW,57.3,-16); H('big_door_2',58.24,-8,max_s=.7); d('paper_2',58.5,-15); d('det_lock_3',59.32,-12,max_s=.4); d('page_2',59.02,-17)
    # S24
    H('big_dough_0',60.80,-8,max_s=.4); d('det_bubble_3',61.08,-13); d('det_bubble_2',61.32,-14); d('big_burnt_1',61.55,-20,max_s=.6); H('put_down_tray_metal_1',61.67,-9,max_s=.6); d('lay_clatter_2',61.78,-14,max_s=.5)
    # S25
    d(CL,62.95,-17); H('put_down_plate_wood_2',63.60,-9,max_s=.5); d('det_chime_2',63.75,-19,max_s=.8); d('det_wobble_0',64.12,-15); steps((64.45,64.73,65.0),-17); d('pop_expression_4',65.12,-16)
    for i,t in enumerate((15.56,19.44,31.02,38.38,46.62,56.58,59.98,62.54)):
        a('big_whoosh_%d'%(1+i%3),t+.1,-12+det,max_s=.25); a('big_cam_%d'%(i%3),t+.12,-15+det,max_s=.25,pan=(-.2 if i%2 else .2))
    # the bright crack lands ~50 ms after the low thump (Rick: 58 ms median, in 68 % of his big hits), not together with it
    for n,t,db in (('lay_debris_0',.99,-13),('lay_clatter_1',12.50,-14),('lay_whip_1',10.36,-17),('door_latch_1',18.86,-14),('lay_whip_2',21.38,-17),('lay_whip_0',44.44,-14),('lay_iron_1',47.60,-13),('lay_iron_3',49.42,-13),('lay_fire_1',46.2,-14),('lay_debris_1',50.7,-17)): a(n,t-.01,db+hero+crack,max_s=.45,hp=900)
    if space:   # keep the strongest small sounds, at least `space` s apart (Rick: ~38 clear effects/min, p90 52)
        keep=[]
        for l in sorted([l for l in L if l.get('det')],key=lambda l:-l['db']):
            if all(abs(l['t']-m['t'])>=space for m in keep): keep.append(l)
        L=[l for l in L if not l.get('det') or l in keep]
    p['layers']=L;p['ambience']=[];p['dropouts']=[];p['cues']=music
    p.update(sfx_lp_hz=12000,sfx_tail_scale=1.0,hero_boost_db=0,sfx_peak_db=-10,vo_over_bed_db=15.0,duck_db=.5,duck_fast_db=1.5,gap_swell_db=.5,bed_bright_db=0,
      sfx_eq=[[60,2],[150,1],[300,0],[1200,0],[2000,-4],[4000,-4],[6000,0],[14000,2]]); p.update(kw); return p
