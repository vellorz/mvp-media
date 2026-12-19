import json,sys,os,shutil
sys.path.insert(0,'/root/work/strict'); sys.path.insert(0,'/root/work/strict/build')
from shots2 import R
from old import OLD
v=sys.argv[1]; texts=json.load(open(sys.argv[2])); disputes=json.load(open(sys.argv[3])) if len(sys.argv)>3 else []
summary_extra=open(sys.argv[4]).read() if len(sys.argv)>4 else ''
auto=json.load(open('/root/work/strict/%s_auto.json'%v)); heads=json.load(open('/root/work/strict/%s_heads.json'%v))
O=OLD[v]
size=lambda p:'CU' if p>=35 else ('MS' if p>=15 else 'WS')
shots=[];diffs=[]
for a in auto:
    k=a['shot']; h=heads.get(str(k)); cap=a['cap']; T=texts[str(k)]
    text=T['mid']; notes=[]
    if T.get('cap'): notes.append("cap height from f%d caption '%s' (mid-frame caption '%s' has no capital/h,t,l,k,b,d, or only 'f')"%(a['cap_frame'],T['cap'],text))
    if T.get('capnote'): notes.append(T['capnote'])
    notes.append('cap glyphs: tallest-third heights %s, x-height ref %s px, %d glyphs'%(cap.get('tallest_third_heights'),cap.get('x_height_ref_px'),cap['glyph_count']))
    rec=dict(shot=k,start_f=a['start_f'],end_f=a['end_f'],frame=a['frame'],cap_frame=a['cap_frame'],
        cap_height_px=cap['cap_height_px'],baseline_pct=cap['baseline_pct'],caption_text=text,caption_words=len(text.split()))
    if h is None:
        rec.update(head_outer_px='no character',head_outer_pctW='no character',head_fill_pctW='no character',outline_scans_px=[],outline_px='no character',shot_size=None)
        if T.get('headnote'): notes.append(T['headnote'])
    else:
        r=h['res']
        rec.update(head_outer_px=r['outer_px'],head_outer_pctW=r['outer_pctW'],head_fill_pctW=r['fill_pctW'],
           outline_scans_px=[sc['px'] if sc['clean'] else 'x' for sc in r['scans'].values()],
           outline_px=r['outline_px'],shot_size=size(r['outer_pctW']))
        if h['frame']!=a['frame']: rec['frame_head']=h['frame']
        raw='; '.join('%s %s%s'%(kk,sc['px'],'' if sc['clean'] else ' rejected: '+sc['why']) for kk,sc in r['scans'].items())
        notes.append('head bbox %s at f%d: %s. Scans (left, right, top) raw: %s. Outer width method: %s'%(h['bbox'],h['frame'],h['note'],raw,r['outer_method']))
        if r['outer_method'].startswith('fill only'): notes.append('outer width = fill width (lower bound; outline unreadable)')
        if r.get('leak'): notes.append('tool flag: fill touches the grown search box (leak) [uncertain]')
    c=a['cam']
    short = c is None or a['end_f']-a['start_f']+1<3
    rec['mean_luma']=round(a['mean_luma'],3)
    if short:
        rec.update(cam_fast_moves='too short',cam_all_moves='too short',cam_longest_static_f='too short',cam_static_gt45='too short')
        notes.append('shot is %d frames long: camera fields too short to measure (1 frame pair)'%(a['end_f']-a['start_f']+1))
    else:
        rec.update(cam_fast_moves=c['fast_moves'],cam_all_moves=c['all_moves'],cam_longest_static_f=c['longest_static_f'],cam_static_gt45=c['static_gt45'])
        notes.append('camera fast runs %s; all moves %s; median bg speed %.2f px/f (top-third %s, side strips %s)'%(c['fast_runs'],[tuple(x) for x in c['all_runs']],c['median_speed'],c['median_top'],c['median_sides']))
    if T.get('note'): notes.append(T['note'])
    rec['notes']=' | '.join(notes)
    shots.append(rec)
    # differences vs the earlier record
    oh=O['head'].get(k); nh=rec['head_outer_pctW']
    if oh is not None:
        if isinstance(nh,(int,float)):
            if abs(nh-oh)>3: diffs.append((k,'largest head % W',oh,nh,'strict outer width (= fill when outline unreadable) of the largest head at f%d; earlier value was a blob / grid estimate, or another moment of the shot'%(h['frame'])))
        else: diffs.append((k,'largest head % W',oh,nh,'no measurable character head at the strict frame'))
    elif isinstance(nh,(int,float)):
        diffs.append((k,'largest head % W','none recorded',nh,'earlier record gave no head value for this shot'))
    oo=O['outline'].get(k); no=rec['outline_px']
    if oo is not None and (not isinstance(no,(int,float)) or abs(no-oo)>3):
        diffs.append((k,'outline px',oo,no,'3-scan strict median; scans %s'%rec['outline_scans_px']))
    elif oo is None and isinstance(no,(int,float)):
        diffs.append((k,'outline px','none recorded',no,'scans %s'%rec['outline_scans_px']))
    ch=rec['cap_height_px']; oc=O['capnum'].get(k)
    if ch is not None and oc and any(abs(x-ch)>2 for x in oc):
        diffs.append((k,'cap height px',O['cap'][k],ch,'tallest-third capital/ascender (white fill rows) at f%d; earlier values below ~45 px are x-heights or clipped masks'%a['cap_frame']))
    os_=O['still'].get(k)
    if os_ is not None and not short and (os_>45)!=c['static_gt45']:
        diffs.append((k,'camera static > 45 f','yes (%d still frames)'%os_,'no (longest %d f)'%c['longest_static_f'],'background flow (foreground blob and caption band excluded) < 0.3 px/f; the earlier still-frame count was a global/subject-locked measure'))
    evs=json.load(open(R+v+'/pacing.json'))['events']['camera_event_frames']
    ne=sum(1 for e in evs if a['start_f']<=e<=a['end_f'])
    if not short and not (c['fast_moves']-1<=ne<=c['all_moves']+1):
        diffs.append((k,'camera moves','%d camera events (pacing.json)'%ne,'fast %d / all %d'%(c['fast_moves'],c['all_moves']),'earlier figure counts motion onsets/bursts ("events"); strict counts background-flow moves'))
    sn=O['static_note'].get(k)
    if sn and not short and not c['static_gt45']:
        diffs.append((k,'camera',sn,'fast %d / all %d, longest static %d f'%(c['fast_moves'],c['all_moves'],c['longest_static_f']),'strict background flow'))
out=dict(video=v,method='strict_design.py + verify-definitions.md',tool='/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis/_tools/strict_design.py (unchanged)',
  conventions='mid-shot frame of the clean range (joins.verified.csv); alternative frame only when the mid frame has no character / the head is occluded; head = largest real head chosen by eye (all candidates measured, largest fill kept), bbox given to the tool, every scan checked on a 4x zoom crop, scans on headwear/hair/adjacent objects/neighbouring heads excluded with --exclude (never typed in); captions whose only tall letter is f are swapped for the nearest caption in the shot with a capital or h,t,l,k,b,d; shot size by strict outer head width: CU >= 35 % W, MS 15-35 % W, WS < 15 % W',
  shots=shots,disputes=disputes,differences=[dict(shot=d[0],field=d[1],old=d[2],new=d[3],why=d[4]) for d in diffs])
json.dump(out,open(R+v+'/design_fields_strict.json','w'),indent=1)
L=['# Strict design fields: %s'%v,'','Method: `_tools/strict_design.py` (unchanged) + `_agent-prompts/verify-definitions.md`. These values supersede the earlier per-shot values for these fields. Frame numbers are 1-based. Shot ranges are the clean (unblended) frames from joins.verified.csv.','',
   'Conventions: '+out['conventions']+'.','',
   '| shot | frames | frame | cap px (frame) | base %H | caption (words) | head outer px / %W (frame) | fill %W | size | outline scans L,R,T | outline px | luma | cam fast / all | longest static f | static>45 |','|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
yn=lambda x: x if isinstance(x,str) else ('yes' if x else 'no')
for r in shots:
    capf='' if r['cap_frame']==r['frame'] else ' (f%d)'%r['cap_frame']
    hf='' if 'frame_head' not in r else ' (f%d)'%r['frame_head']
    L.append('| %d | %d-%d | %d | %s%s | %s | %s (%d) | %s / %s%s | %s | %s | %s | %s | %.3f | %s / %s | %s | %s |'%(r['shot'],r['start_f'],r['end_f'],r['frame'],r['cap_height_px'],capf,r['baseline_pct'],r['caption_text'],r['caption_words'],
      r['head_outer_px'],r['head_outer_pctW'],hf,r['head_fill_pctW'],r['shot_size'] or '-',','.join(str(x) for x in r['outline_scans_px']) or '-',r['outline_px'],r['mean_luma'],r['cam_fast_moves'],r['cam_all_moves'],r['cam_longest_static_f'],yn(r['cam_static_gt45'])))
L+=['','Scan values: x = scan not clean (reason in the notes). Outline px = median of clean scans; fewer than 2 clean scans = unreadable. When the outline is unreadable the outer width equals the fill width (a lower bound).','',summary_extra,'','## Values that differ from the earlier analysis (analysis.md section 5 / pacing.json)','','| shot | field | old | new | why |','|---|---|---|---|---|']
for d in diffs: L.append('| %s | %s | %s | %s | %s |'%d)
L+=['','## Disputed items','']
for d in disputes: L+=['### '+d['item'],'','**Result:** '+d['result'],'','**Evidence:** '+d['evidence'],'']
L+=['## Per-shot notes','']
for r in shots: L.append('- **Shot %d**: %s'%(r['shot'],r['notes']))
open(R+v+'/design_fields_strict.md','w').write('\n'.join(L)+'\n')
# evidence
ev=R+v+'/strict_evidence/'; os.makedirs(ev,exist_ok=True)
for f in ['/root/work/strict/%s_heads.json'%v,'/root/work/strict/heads%s.json'%v[:2],'/root/work/strict/%s_auto.json'%v,'/root/work/strict/run_auto2.py','/root/work/strict/run_heads2.py','/root/work/strict/shots2.py','/root/work/strict/review.py','/root/work/strict/build/build2.py','/root/work/strict/build/old.py']:
    shutil.copy(f,ev)
for k in heads: 
    p='/root/work/strict/dbg/%s_H%s.png'%(v[:2],k)
    if os.path.exists(p): shutil.copy(p,ev)
for p in sys.argv[5:]: shutil.copy(p,ev)
print(len(diffs),'diffs')
for d in diffs: print(d)
