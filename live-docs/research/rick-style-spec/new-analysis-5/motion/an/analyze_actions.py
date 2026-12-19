import json,glob,statistics as st,collections,sys,os
O='/root/work/labels6/out/'
def load(prefix,kind='a'):
    d={}
    for f in sorted(glob.glob(O+prefix+'_'+kind+'*.jsonl')):
        for l in open(f):
            l=l.strip()
            if l:
                try: w=json.loads(l);d[w['item']]=w
                except: pass
    return d
A=load('A');B=load('B')
C={}
f=O+'C_disputed_actions.jsonl'
if os.path.exists(f):
    for l in open(f):
        l=l.strip()
        if l:
            try: w=json.loads(l);C[w['item']]=w
            except: pass
M={m['item']:m for m in json.load(open('/root/work/labels6/MANIFEST.json'))['items'] if m['kind']=='action'}
num=lambda x:isinstance(x,(int,float))
def timed(x): return num(x.get('start')) and num(x.get('end'))
res={}
cons={}
for k in M:
    a,b=A[k],B[k]
    if timed(a) and timed(b) and abs(a['start']-b['start'])<=2 and abs(a['end']-b['end'])<=2:
        cons[k]=('AB',[a,b])
    elif k in C and timed(C[k]):
        c=C[k];ps=[x for x in (a,b) if timed(x) and abs(x['start']-c['start'])<=2 and abs(x['end']-c['end'])<=2]
        if ps: cons[k]=('C+'+str(len(ps)),ps+[c])
print('items',len(M),'with consensus (2 of 3 within 2 f)',len(cons),'of which via C',sum(1 for v in cons.values() if v[0]!='AB'))
# per-item agreement stats A vs B
fields={'easing':lambda x:x.get('easing'),'construction':lambda x:x.get('construction'),'squash':lambda x:x.get('squash_stretch'),'anticipation':lambda x:x.get('anticipation'),'overshoot':lambda x:x.get('overshoot'),'feet_move':lambda x:x.get('feet_move'),'hair':lambda x:x.get('hair_moves'),'clothing':lambda x:x.get('clothing_moves'),'action_word':lambda x:x.get('action')}
n=len(M)
print('A vs B agree (all items):',{f:round(100*sum(fn(A[k])==fn(B[k]) for k in M)/n,1) for f,fn in fields.items()})
lim=lambda x:set(x.get('limbs_moving') or [])
print('limb set exact',round(100*sum(lim(A[k])==lim(B[k]) for k in M)/n,1),'limb Jaccard>=0.5',round(100*sum((len(lim(A[k])&lim(B[k]))/max(1,len(lim(A[k])|lim(B[k]))))>=0.5 for k in M)/n,1))
# joint angles
for j in ('neck','hip','knee','ankle'):
    p=[k for k in M if num((A[k].get('joint_angles') or {}).get(j)) and num((B[k].get('joint_angles') or {}).get(j))]
    print('joint',j,'both',len(p),'within 15 deg',sum(abs(A[k]['joint_angles'][j]-B[k]['joint_angles'][j])<=15 for k in p))
p=[k for k in M if num((A[k].get('joint_angles') or {}).get('arm_curvature_chord_over_arc')) and num((B[k].get('joint_angles') or {}).get('arm_curvature_chord_over_arc'))]
print('arm curvature both',len(p),'within 0.1',sum(abs(A[k]['joint_angles']['arm_curvature_chord_over_arc']-B[k]['joint_angles']['arm_curvature_chord_over_arc'])<=.1 for k in p))
for fld,tol in (('stride_head_widths',.25),('cadence_frames_per_step',1),('settle_frames',3),('loop_len',2),('hold_after',3)):
    p=[k for k in M if num(A[k].get(fld)) and num(B[k].get(fld))]
    print(fld,'both',len(p),'within',tol,sum(abs(A[k][fld]-B[k][fld])<=tol for k in p))
# per action consensus table by logged vocabulary (first-measurer word) and by labeller word majority
tab=collections.defaultdict(list)
for k,(src,xs) in cons.items():
    word=M[k]['vocab']
    s=st.median(x['start'] for x in xs);e=st.median(x['end'] for x in xs)
    tab[word].append((e-s,xs,k))
rows={}
for w,v in sorted(tab.items(),key=lambda z:-len(z[1])):
    tr=sorted(t for t,_,_ in v)
    easing=collections.Counter(x['easing'] for _,xs,_ in v for x in xs).most_common(1)[0][0]
    cons_=collections.Counter(x['construction'] for _,xs,_ in v for x in xs).most_common(1)[0][0]
    limbs=collections.Counter(l for _,xs,_ in v for x in xs for l in (x.get('limbs_moving') or []))
    q=lambda p:tr[min(len(tr)-1,int(p*len(tr)))]
    rows[w]={'n':len(v),'travel_f_median':st.median(tr),'p10':q(.1),'p90':q(.9),'ms_median':round(st.median(tr)*1000/30),'easing':easing,'construction':cons_,'top_limbs':[l for l,_ in limbs.most_common(3)],'squash_yes':sum(x.get('squash_stretch')=='yes' for _,xs,_ in v for x in xs),'anticip_yes':sum(x.get('anticipation')=='yes' for _,xs,_ in v for x in xs),'overshoot_yes':sum(x.get('overshoot')=='yes' for _,xs,_ in v for x in xs),'n_labels':sum(len(xs) for _,xs,_ in v)}
    print(w,rows[w])
json.dump(rows,open('/root/work/labels6/an/action_table.json','w'),indent=1)
