# Reykjavik lookcheck shot list (from shotlist_slz.py). Stockholm lookcheck shot list (fields per shared-rig/lookcheck/shotlist_template.json); boxes from boxdump_sth.py (projected rig cards).
import json, sys
sys.argv += []
exec(open('/root/cc/src/post_rvk.py').read().split("def s18zoom")[0].replace("SRC,OUT=sys.argv[1],sys.argv[2]","SRC,OUT='/x','/x.mp4'"), g:={})
SH=g['SH']; CAPS=g['CAPS']
SCRJ=json.load(open('/root/cc/scrim.json')) if __import__('os').path.exists('/root/cc/scrim.json') else {}
SM=json.load(open('/root/cc/smear.json')) if __import__('os').path.exists('/root/cc/smear.json') else []
B=json.load(open('/root/cc/boxes.json')); MB=json.load(open('/root/cc/maskbox/maskbox.json')) if __import__('os').path.exists('/root/cc/maskbox/maskbox.json') else {}; MM=json.load(open('/root/cc/maskbox/maskmap.json')) if __import__('os').path.exists('/root/cc/maskbox/maskmap.json') else {}; STILL={k.split('_')[0]:(k,int(k.split('_')[1])) for k in B if not k.endswith('_fg')}
HERO={'teacher':'tweed weave','choirman':'knit yoke stars','gent':'tweed weave','archivist':'knit yoke stars','kidS':'knit yoke stars','womanS':'knit yoke stars'}
SPK={'S05':'choirman'}
ANN={  # beat, vignette, exterior, sky, shot, speaking, busy, light source visible, macro, fg_bokeh
 'S01':('lit','pool',False,None,'close',False,False,True,True,False),
 'S02':('lit','pool',False,None,'medium',False,True,True,False,False),
 'S03':('day','daylight',True,'SKY','wide',False,True,False,False,False),
 'S04':('day','daylight',True,'SKY','wide',False,True,True,False,False),
 'S05':('day','daylight',True,'SKY','close',True,False,False,False,False),
 'S06':('day','daylight',True,'SKY','close',False,False,False,False,False),
 'S07':('lit','pool',False,None,'close',False,False,True,True,False),   # push into the Journal cover: prop macro f/1.8
 'S08':('dark','pool',True,'SKY','wide',False,True,True,False,False),
 'S09':('lit','pool',False,None,'medium',False,True,True,False,True),
 'S10':('lit','pool',False,None,'medium',False,True,True,False,False),
 'S11':('lit','pool',False,None,'close',False,False,True,False,False),
 'S12':('lit','pool',False,None,'medium',False,True,True,False,False),
 'S13':('day','daylight',True,'SKY','medium',False,True,False,False,False),
 'S14':('lit','pool',False,None,'medium',False,False,True,False,False),
 'S15':('day','daylight',True,'SKY','wide',False,True,False,False,False),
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
for n_ in ('S02','S03','S04','S07','S08','S09','S12','S13','S14','S15','S16','S17'): tr.append(dict(type='whip',at=SH[n_][0],len=12,peak=0))
tr+=[dict(type='crane',at=720,len=45,peak=0),dict(type='dive',at=1450,len=50,peak=0)]
shot=dict(video='reykjavik',genre='daylight',tier='heavy',fps=30,
 looks={'410':'used','411':'used','412':'used','429':'used','430':'used','433':'used'},
 scenes=scenes,
 relights=[dict(name='tree lights pop on as the wrap tears (S10)',start=944,end=962),dict(name='market lights pop on at Today (S17)',start=1500,end=1520)],
 fx_cards=[dict(name='shop lamp flare',start=1,end=15,border_px=3),dict(name='red X on the toy crates',start=210,end=232,border_px=3),
           dict(name='question mark',start=1200,end=1222,border_px=3),dict(name='green check on the paper rolls',start=1346,end=1368,border_px=3)],
 gags=[dict(name='stamped toy crates hop back toward the ship one by one (S03)',start=220,end=288),dict(name='bookseller noodle arms wrap twice round his book stack (S06, gags.noodle)',start=493,end=556)],
 text_margin='PENDING (textmargin run in the render chain)', clipcheck='PENDING (clipcheck run before packing)',
 limbs=dict(noodle='every arm and leg is one curved tube, no elbow or knee joint (cast.py noodle())',mitten_hands='round mitten, no fingers or thumb (cast.py mitt())',
            smear=('ghost smear: outgoing arm drawing lingers 2 f on every pose landing, frames '+','.join(map(str,SM[:20]))) if SM else ''),
 reflective_surface=dict(name='wet harbour quay stones',roughness=0.1,scene='S04'),
 roughness_range=[0.1,0.2],
 captions=caps,
 acts=[dict(name='act 1 (S01-S06)',easter_eggs=['UPPSELT card on the bare gift shelf (S01/S02)','1943 calendar (S01)']),
       dict(name='act 2 (S07-S13)',easter_eggs=['the same Journal of Books cover from the press lies on the family sofa (S09)']),
       dict(name='act 3 (S14-S17)',easter_eggs=['the 1944 catalogue cover framed on the book stall (S17)'])],
 prop_state=[dict(prop='the gift shelf',act=1,state='bare, UPPSELT',shot='S01'),dict(prop='the Journal of Books',act=2,state='pulled off the press',shot='S07'),
             dict(prop='the Journal of Books',act=2,state='read on the family sofa',shot='S09'),dict(prop='the paper rolls',act=3,state='waved through customs with a check',shot='S15'),
             dict(prop='the Journal of Books',act=3,state='framed on the stall today',shot='S17')],
 origin_props=[dict(prop='the Journal of Books',left_at='S07')],
 opener_transient_f=2, hook=dict(type='flip',speed=120.0,t=1.0),
 transitions=tr, holds=[], edit_mode='classic', new_archetype='none (approved library moves only)',
 number_beats=[dict(text='1940s: 1943 calendar',prop=True),dict(text='1944 calendar + catalogue cover',prop=True),dict(text='number one: year calendars 1946-1963',prop=True)],
 state_changes_per_s=0.6)
json.dump(shot,open('/root/cc/shotlist_rvk.json','w'),indent=1); print('SHOTLIST', len(scenes), 'scenes', sum(len(s['head_boxes']) for s in scenes),'heads')
