import json,collections,statistics as st
A={d['id']:d for f in ('labels/A1.json','labels/A2.json') for d in json.load(open(f))}
B={d['id']:d for f in ('labels/B1.json','labels/B2.json') for d in json.load(open(f))}
ids=sorted(set(A)&set(B)); both=[i for i in ids if A[i].get('usable') and B[i].get('usable')]
R={'strips':len(ids),'usable_both':len(both)}
def moved(d,p):
    if p=='head': return d['head']['type'] not in ('none',None)
    if p=='arms': return bool(d.get('arms'))
    if p in('torso','legs'): return d[p]['type'] not in ('none','still',None)
def start(d,p):
    if p=='arms': return min(a['start_f'] for a in d['arms'] if a.get('start_f') is not None) if d['arms'] and any(a.get('start_f') is not None for a in d['arms']) else None
    return d[p].get('start_f')
for p in ('head','arms','torso','legs'):
    agree=sum(moved(A[i],p)==moved(B[i],p) for i in both)
    bm=[i for i in both if moved(A[i],p) and moved(B[i],p)]
    ds=[abs(start(A[i],p)-start(B[i],p)) for i in bm if start(A[i],p) is not None and start(B[i],p) is not None]
    R[p]=dict(presence_agree=f'{agree}/{len(both)}',pct=round(100*agree/len(both)),both_moved=len(bm),start_n=len(ds),
              start_pm1=round(100*sum(x<=1 for x in ds)/max(1,len(ds))),start_pm2=round(100*sum(x<=2 for x in ds)/max(1,len(ds))))
la=sum(A[i]['leader']==B[i]['leader'] for i in both); R['leader_agree']=f'{la}/{len(both)} = {round(100*la/len(both))}%'
ht=[i for i in both if moved(A[i],'head') and moved(B[i],'head')]
R['head_type_agree']=f"{sum(A[i]['head']['type']==B[i]['head']['type'] for i in ht)}/{len(ht)}"
# pose agreement
pa=[];
for i in both:
    pa_=set(a['to_pose'] for a in A[i]['arms']); pb_=set(a['to_pose'] for a in B[i]['arms'])
    if pa_ and pb_: pa.append(bool(pa_&pb_))
R['arm_pose_overlap']=f'{sum(pa)}/{len(pa)}'
mo=[a['motion'] for i in both for a in A[i]['arms']+B[i]['arms']]; R['arm_motion_counts']=collections.Counter(mo)
# coordination: offsets between part starts (pooled per measurer, then where both agree)
def offs(d):
    s={p:start(d,p) for p in ('head','arms','torso','legs') if moved(d,p) and start(d,p) is not None}
    return s
pairs=collections.defaultdict(list)
for i in both:
    for M in (A,B):
        s=offs(M[i])
        for a in s:
            for b in s:
                if a<b: pairs[a+'->'+b].append(s[b]-s[a])
R['offsets']={k:dict(n=len(v),median=st.median(v),within2=round(100*sum(abs(x)<=2 for x in v)/len(v))) for k,v in pairs.items()}
# frozen parts
fz=collections.Counter(); multi=0
for i in both:
    for M in (A,B):
        n=sum(moved(M[i],p) for p in ('head','arms','torso','legs')); multi+= n>=2
        for p in M[i].get('frozen_parts_while_moving',[]): fz[p]+=1
R['multi_part_events(of 2x usable)']=f'{multi}/{2*len(both)}'; R['frozen_counts']=fz
R['leaders']=collections.Counter(M[i]['leader'] for i in both for M in (A,B))
poses=collections.Counter(a['to_pose'] for i in both for M in (A,B) for a in M[i]['arms']); R['poses']=poses.most_common()
R['torso_types']=collections.Counter(M[i]['torso']['type'] for i in both for M in (A,B))
R['legs_types']=collections.Counter(M[i]['legs']['type'] for i in both for M in (A,B))
R['head_types']=collections.Counter(M[i]['head']['type'] for i in both for M in (A,B))
ant=[a['anticipation_f'] for i in both for M in (A,B) for a in M[i]['arms'] if a.get('anticipation_f')]; stl=[a['settle_f'] for i in both for M in (A,B) for a in M[i]['arms'] if a.get('settle_f')]
narm=sum(len(M[i]['arms']) for i in both for M in (A,B)); R['arm_anticip']=f'{len(ant)}/{narm}'; R['arm_settle']=f'{len(stl)}/{narm}'
dur=[a['end_f']-a['start_f'] for i in both for M in (A,B) for a in M[i]['arms'] if a.get('end_f') is not None and a.get('start_f') is not None]; R['arm_dur_median']=st.median(dur)
R['one_arm_share']=f"{sum(len(M[i]['arms'])==1 for i in both for M in (A,B))}/{sum(len(M[i]['arms'])>=1 for i in both for M in (A,B))}"
tl=[M[i]['torso']['deg'] for i in both for M in (A,B) if M[i]['torso'].get('deg')]; R['torso_deg']=sorted(tl)
json.dump(R,open('agreement.json','w'),indent=1,default=str); print(json.dumps(R,indent=1,default=str))
