# Stockholm lookcheck shot list (fields per shared-rig/lookcheck/shotlist_template.json); boxes from boxdump_sth.py (projected rig cards).
import json, sys
sys.argv += []
exec(open('/root/cc/src/post_slz.py').read().split("def s18zoom")[0].replace("SRC,OUT=sys.argv[1],sys.argv[2]","SRC,OUT='/x','/x.mp4'"), g:={})
SH=g['SH']; CAPS=g['CAPS']
SCRJ=json.load(open('/root/cc/scrim.json')) if __import__('os').path.exists('/root/cc/scrim.json') else {}
SM=json.load(open('/root/cc/smear.json')) if __import__('os').path.exists('/root/cc/smear.json') else []
B=json.load(open('/root/cc/boxes.json')); MB=json.load(open('/root/cc/maskbox/maskbox.json')) if __import__('os').path.exists('/root/cc/maskbox/maskbox.json') else {}; MM=json.load(open('/root/cc/maskbox/maskmap.json')) if __import__('os').path.exists('/root/cc/maskbox/maskmap.json') else {}; STILL={k.split('_')[0]:(k,int(k.split('_')[1])) for k in B if not k.endswith('_fg')}
HERO={'priest':'tweed weave','teacher':'tweed weave','choirman':'knit yoke stars','gent':'tweed weave','archivist':'knit yoke stars','kidS':'knit yoke stars','womanS':'knit yoke stars'}
SPK={'S05':'choirman'}
ANN={  # beat, vignette, exterior, sky, shot, speaking, busy, light source visible, macro, fg_bokeh
 'S01':('lit','pool',False,None,'close',False,False,True,True,False),
 'S02':('lit','pool',False,None,'medium',False,True,True,False,False),
 'S03':('lit','pool',False,None,'close',False,False,True,False,False),
 'S04':('day','daylight',True,'SKY','wide',False,True,True,False,False),
 'S05':('lit','pool',False,None,'medium',True,True,True,False,False),
 'S06':('lit','pool',False,None,'medium',False,True,True,False,False),
 'S07':('lit','pool',False,None,'wide',False,True,True,False,False),
 'S08':('lit','pool',False,None,'medium',False,True,True,False,True),
 'S09':('lit','pool',False,None,'close',False,True,True,False,False),
 'S10':('day','daylight',True,'SKY','wide',False,True,False,False,False),
 'S11':('lit','pool',False,None,'wide',False,True,True,False,False),
 'S12':('day','daylight',True,'SKY','wide',False,False,False,False,False),
 'S13':('dark','pool',True,'SKY','medium',False,True,True,False,False),
 'S14':('lit','pool',False,None,'close',False,False,False,True,False),
 'S15':('lit','pool',False,None,'medium',False,True,True,False,False),
 'S16':('lit','pool',False,None,'medium',False,True,True,False,False),
 'S17':('dark','pool',True,'SKY','medium',False,True,True,False,False)}
SKY=json.load(open('/root/cc/skybands.json')) if __import__('os').path.exists('/root/cc/skybands.json') else {}
scenes=[]
for n,(a,b) in SH.items():
    be,vg,ex,sky,shot,spk,busy,vis,mac,fgb=ANN[n]; key,fr=STILL[n]; ch=B[key]
    hb=[]; cb=[]
    big=max(ch,key=lambda c:(c['head'][2]-c['head'][0])) if ch else None
    for c in ch:
        if c['head'][0]<=0.0 or c['head'][2]>=1.0 or c.get('back'): continue   # r9: back-of-head views are hair, not a face   # off-frame / edge walkers are not scored as faces
        hb.append(dict(name=c['name'],box=c['head'],speaking=bool(spk and c['name']==SPK.get(n)),focal=c is big,skin_ref=[0.92,0.86]))
        _mk=MB.get(key,{}).get(c['name'],{}); _hw=(c['head'][2]-c['head'][0])*720; _lr=_mk.get('legs_px',0)/max(_hw,1)**2 if _mk.get('legs_card') else None
        _hid=_lr is not None and _lr<0.05   # r22 (row 28): mask render shows the leg cards hidden behind furniture/frame (visible leg area < 0.05 x head width^2; free legs read 0.08-0.22): not measurable, the dark runs below the torso are the desk
        if c.get('torso'): cb.append(dict(name=c['name'],box=c['box'],torso=c['torso'],key_side=c['key_side'],hero=(c['name'] in HERO) and not _hid,costume_texture=HERO.get(c['name'],''),shading='cylinder',legs_hidden=_hid,legs_visible_ratio=None if _lr is None else round(_lr,3),**({'mask_id':MM[key][c['name']]} if c['name'] in MM.get(key,{}) else {})))
    s=dict(**({'mask_npy':MB[key]['_ids']} if MB.get(key,{}).get('_ids') else {}),id=n,start=a,end=b,beat=be,vignette=vg,exterior=ex,sky=(SKY.get(n) if sky=='SKY' else None),shot=shot,speaking=spk,head_boxes=hb,char_boxes=cb,
           fg_bokeh=fgb,fg_box=(B.get(key+'_fg') if fgb else None),fg_mask_id=(5 if fgb else None),focus_box=(big['head'] if (fgb and big) else None),macro=mac,busy_or_dark=busy,pale_rim=True,
           visible_light_source=vis,shadow='directional',organic=False,still=f'{key}.png',still_frame=fr,faces_in_frame=bool(hb))
    if __import__('os').path.exists(f'/root/cc/style_s2_g/{key}.png'): s['still_seed2']=f'/root/cc/style_s2_g/{key}.png'
    scenes.append(s)
caps=[]
for n,(a,b) in SH.items():
    key,fr=STILL[n]; c=[c for c in CAPS if c[0]<=fr<c[2]] or [min(CAPS,key=lambda c:abs(c[0]-fr))]
    caps.append(dict(start=fr,end=fr+1,text=c[0][1],box=(SCRJ.get(key) or {}).get('box') or [0.05,0.665,0.95,0.735],stroke_px=6,scrim=(0.30 if (SCRJ.get(key) or {}).get('scrim') else 0.0)))
tr=[]
L=list(SH.items())
for (n0,(a0,b0)),(n1,(a1,b1)) in zip(L,L[1:]):
    tr.append(dict(type='dissolve',at=a1,len=b0-a1+1,peak=0))
for n_ in ('S02','S04','S05','S06','S07','S08','S10','S11','S13','S15','S16','S17'): tr.append(dict(type='whip',at=SH[n_][0],len=12,peak=0))
tr+=[dict(type='dive',at=900,len=46,peak=0)]
shot=dict(video='salzburg',genre='daylight',tier='heavy',fps=30,
 looks={'410':'used','411':'used','412':'used','429':'used','430':'used','433':'used'},
 scenes=scenes,
 relights=[dict(name='church warms up as the first chord lands (S07)',start=626,end=644),dict(name='market lights pop on at Today (S17)',start=1606,end=1620)],
 fx_cards=[dict(name='candle flare',start=1,end=15,border_px=3),dict(name='question mark pop',start=214,end=244,border_px=3),dict(name='music notes',start=558,end=594,border_px=3),
           dict(name='music notes',start=630,end=680,border_px=3),dict(name='question mark',start=1270,end=1304,border_px=3),dict(name='POP on Mozart',start=1418,end=1436,border_px=3),dict(name='language bubbles',start=1600,end=1690,border_px=3)],
 gags=[dict(name='question mark pops out of the blank music staff (S03)',start=214,end=244),dict(name='choir man noodle arms: both arms stretch up into a rubber cheer and snap back as he sings along (S09, gags.noodle)',start=788,end=850)],
 text_margin='PENDING (textmargin run in the render chain)', clipcheck='PENDING (clipcheck run before packing)',
 limbs=dict(noodle='every arm and leg is one curved tube, no elbow or knee joint (cast.py noodle())',mitten_hands='round mitten, no fingers or thumb (cast.py mitt())',
            smear=('ghost smear: outgoing arm drawing lingers 2 f on every pose landing, frames '+','.join(map(str,SM[:20]))) if SM else ''),
 reflective_surface=dict(name='polished marble palace floor',roughness=0.1,scene='S11'),
 roughness_range=[0.1,0.3],
 captions=caps,
 acts=[dict(name='act 1 (S01-S06)',easter_eggs=['1818 calendar on the study wall (S02)']),
       dict(name='act 2 (S07-S13)',easter_eggs=['the same guitar comes back in the payoff (S17)']),
       dict(name='act 3 (S14-S17)',easter_eggs=['the poem page framed at the market stall (S17)'])],
 prop_state=[dict(prop='the poem',act=1,state='on the study desk, no tune',shot='S01'),dict(prop='the guitar',act=2,state='played at midnight Mass',shot='S07'),
             dict(prop='the song sheet',act=3,state='printed: Words ? Music ?',shot='S14'),dict(prop='the manuscript',act=3,state="found in a box, the priest's handwriting",shot='S16'),
             dict(prop='the guitar',act=3,state='a kid strums it by the poster',shot='S17')],
 origin_props=[dict(prop='the guitar',left_at='S07')],
 opener_transient_f=2, hook=dict(type='flip',speed=120.0,t=1.0),
 transitions=tr, holds=[], edit_mode='classic', new_archetype='guitar strum (NEW INFERRED move, S07/S17)',
 number_beats=[dict(text='two miles',prop=True),dict(text='1818 calendar',prop=True),dict(text='NEW YORK 1839 sign',prop=True),dict(text='1995 calendar',prop=True),dict(text='~300 LANGUAGES sign',prop=True)],
 state_changes_per_s=0.6)
json.dump(shot,open('/root/cc/shotlist_slz.json','w'),indent=1); print('SHOTLIST', len(scenes), 'scenes', sum(len(s['head_boxes']) for s in scenes),'heads')
