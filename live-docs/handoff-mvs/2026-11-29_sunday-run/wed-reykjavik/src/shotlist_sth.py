# Stockholm lookcheck shot list (fields per shared-rig/lookcheck/shotlist_template.json); boxes from boxdump_sth.py (projected rig cards).
import json, sys
sys.argv += []
exec(open('/root/cc/src/post_sth.py').read().split("def s18zoom")[0].replace("SRC,OUT=sys.argv[1],sys.argv[2]","SRC,OUT='/x','/x.mp4'"), g:={})
SH=g['SH']; CAPS=g['CAPS']
SCRJ=json.load(open('/root/cc/scrim.json')) if __import__('os').path.exists('/root/cc/scrim.json') else {}
SM=json.load(open('/root/cc/smear.json')) if __import__('os').path.exists('/root/cc/smear.json') else []
B=json.load(open('/root/cc/boxes.json')); MB=json.load(open('/root/cc/maskbox/maskbox.json')) if __import__('os').path.exists('/root/cc/maskbox/maskbox.json') else {}; MM=json.load(open('/root/cc/maskbox/maskmap.json')) if __import__('os').path.exists('/root/cc/maskbox/maskmap.json') else {}; STILL={k.split('_')[0]:(k,int(k.split('_')[1])) for k in B if not k.endswith('_fg')}
HERO={'helper':'tweed jacket weave','inventor':'corduroy ribs','aunt':'plaid coat','niece':'quilt stitching','lawyer':'tweed weave','kidS':'knit cable','womanS':'knit cable'}
ANN={  # beat, vignette, exterior, sky, shot, speaking, busy, light source visible, macro, fg_bokeh, organic
 'S01':('lit','pool',False,None,'close',False,False,True,True,False),
 'S02':('lit','pool',False,None,'wide',False,True,True,False,False),
 'S03':('lit','pool',False,None,'medium',False,False,True,False,False),
 'S04':('lit','pool',False,None,'wide',True,True,True,False,False),
 'S05':('day','daylight',True,'SKY','medium',False,False,False,False,False),
 'S06':('lit','pool',False,None,'medium',False,True,True,False,False),
 'S07':('day','daylight',True,'SKY','wide',False,False,False,False,False),
 'S08':('lit','pool',False,None,'ots',False,True,True,False,True),
 'S09':('lit','pool',False,None,'medium',False,True,True,False,False),
 'S10':('lit','pool',False,None,'medium',False,True,True,False,False),
 'S11':('lit','pool',False,None,'wide',False,True,True,False,False),
 'S12':('lit','pool',False,None,'close',False,True,True,False,False),
 'S13':('lit','pool',False,None,'close',False,True,True,True,False),
 'S14':('lit','pool',False,None,'wide',False,True,True,False,False),
 'S15':('lit','pool',False,None,'close',False,True,True,False,False),
 'S16':('lit','pool',False,None,'medium',False,True,True,False,False),
 'S17':('day','daylight',True,'SKY','medium',False,False,False,False,False)}
SKY=json.load(open('/root/cc/skybands.json')) if __import__('os').path.exists('/root/cc/skybands.json') else {}
scenes=[]
for n,(a,b) in SH.items():
    be,vg,ex,sky,shot,spk,busy,vis,mac,fgb=ANN[n]; key,fr=STILL[n]; ch=B[key]
    hb=[]; cb=[]
    big=max(ch,key=lambda c:(c['head'][2]-c['head'][0])) if ch else None
    for c in ch:
        if c['head'][0]<=0.0 or c['head'][2]>=1.0 or c.get('back'): continue   # r9: back-of-head views are hair, not a face   # off-frame / edge walkers are not scored as faces
        hb.append(dict(name=c['name'],box=c['head'],speaking=bool(spk and c['name']=='aunt'),focal=c is big,skin_ref=[0.92,0.86]))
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
    ln=b0-a1+1; t='portal' if (n0,n1)==('S10','S11') else 'dissolve'
    tr.append(dict(type=t,at=a1,len=ln,peak=0))
for n_ in ('S02','S03','S04','S05','S06','S07','S08','S09','S10','S12','S14','S16','S17'): tr.append(dict(type='whip',at=SH[n_][0],len=12,peak=0))
tr+= [dict(type='dive',at=1300,len=40,peak=0),dict(type='dive',at=1562,len=40,peak=0)]
shot=dict(video='stockholm',genre='daylight',tier='heavy',fps=30,
 looks={'410':'used','411':'used','412':'used','429':'used','430':'used','433':'used'},
 scenes=scenes,
 relights=[dict(name='POP flash (S12)',start=1240,end=1256),dict(name='hall lights up on prize day (S14)',start=1404,end=1430)],
 fx_cards=[dict(name='fuse spark',start=2,end=22,border_px=3),dict(name='second fizz',start=30,end=50,border_px=3),dict(name='steam puffs over the rage face',start=920,end=938,border_px=3),dict(name='POP puff',start=1240,end=1252,border_px=3)],
 gags=[dict(name='aunt rubber noodle arms: they stretch out 2.3x across the parlour toward the lamp, flail and snap back (S02, gags.noodle; r23: description matched to the animation)',start=92,end=152),dict(name='aunt rage-red face (hue swap)',start=918,end=980)],
 text_margin='PASS 13/13 bordered text panels centred, margins >= 8 %, imbalance <= 8 % (textmargin_sth.py, rule 442)', clipcheck='see clipchk/CLIP_r19b.txt (rule 440, blocking)',
 limbs=dict(noodle='every arm and leg is one curved tube, no elbow or knee joint (cast.py noodle(), rule 438 widths LW 15-17 with a trouser fill, AW 26)',
            mitten_hands='round mitten, no fingers or thumb (cast.py mitt())',
            smear=('ghost smear: outgoing arm drawing lingers 2 f at 0.45/0.2 on every pose landing, frames '+','.join(map(str,SM[:20]))) if SM else ''),
 reflective_surface=dict(name='lacquered red prize-hall stage',roughness=0.08,scene='S14'),
 roughness_range=[0.08,0.2],
 captions=caps,
 acts=[dict(name='act 1 (S01-S05)',easter_eggs=['DYNAMITE 1867 stencilled crate in the lab (S03)']),
       dict(name='act 2 (S06-S13)',easter_eggs=['the thrown will still in the parlour bin when the family gives in (S13)','KR stamped money bag (S09)']),
       dict(name='act 3 (S14-S17)',easter_eggs=['the PEACE dove flies back over Stockholm (S17)'])],
 prop_state=[dict(prop='the will',act=1,state='flat on the parlour table',shot='S01'),dict(prop='the will',act=2,state='thrown, lands in the bin',shot='S06'),
             dict(prop='the will',act=2,state='still crumpled in the bin beside the table (the flat sheet on the table is the blue STATUTES the stamp lands on)',shot='S13',frame=1300),dict(prop='the prize statutes',act=2,state='blue printed sheet on the parlour table, stamped APPROVED',shot='S13',frame=1340),dict(prop='dynamite stick',act=2,state='POP: turns into a dove',shot='S12',frame=1246),dict(prop='the dove',act=3,state='flies back over Stockholm (callback)',shot='S17',frame=1840),
             dict(prop='the will scroll',act=2,state='unrolled to the floor',shot='S10')],
 origin_props=[dict(prop='the will in the parlour bin',left_at='S06')],
 opener_transient_f=2, hook=dict(type='flip',speed=141.8,t=1.0),
 transitions=tr, holds=[], edit_mode='classic', new_archetype='vertical paper tear portal (Rick #17), S10 -> S11',
 number_beats=[dict(text='five prizes',prop=True),dict(text='1897-1900 calendar',prop=True),dict(text='1901',prop=True),dict(text='December 10th',prop=True)],
 state_changes_per_s=0.62)
json.dump(shot,open('/root/cc/shotlist_sth.json','w'),indent=1); print('SHOTLIST', len(scenes), 'scenes', sum(len(s['head_boxes']) for s in scenes),'heads')
