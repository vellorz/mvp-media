import json,random,statistics as st,collections,sys
sys.argv=['x']
exec(open('/root/work/labels6/an/analyze_actions.py').read().split('# per action consensus table')[0].replace('print(','(lambda *a,**k:None)('))
items=[]
for k,(src,xs) in cons.items():
    s=st.median(x['start'] for x in xs);e=st.median(x['end'] for x in xs)
    L=set(l for x in xs for l in (x.get('limbs_moving') or []) )
    # limbs agreed by >=2 labels if 3 labels else union
    cnt=collections.Counter(l for x in xs for l in (x.get('limbs_moving') or []))
    Lm=set(l for l,c in cnt.items() if c>=2) or L
    items.append(dict(k=k,w=M[k]['vocab'],tr=e-s,ease=collections.Counter(x['easing'] for x in xs).most_common(1)[0][0],limbs=Lm))
# only v6-list words with >=4 items so there are "other" items to infer from
evid=[i for i in items if i['w'] not in('other',)]
random.seed(2026112102)
byw=collections.defaultdict(list)
for i in evid: byw[i['w']].append(i)
words=[w for w,v in byw.items() if len(v)>=3]
random.shuffle(words);hid=[random.choice(byw[w]) for w in words[:10]]
res=[]
for h in hid:
    pool=[i for i in items if i['w']!=h['w']]  # leave the whole action word out
    jac=lambda a,b:len(a&b)/max(1,len(a|b))
    pool.sort(key=lambda i:-jac(i['limbs'],h['limbs']))
    near=pool[:5]
    ptr=st.median(i['tr'] for i in near)
    pe=collections.Counter(i['ease'] for i in near).most_common(1)[0][0]
    cnt=collections.Counter(l for i in near for l in i['limbs']);pl=set(l for l,c in cnt.items() if c>=3)
    ok_t=abs(ptr-h['tr'])<=max(3,.3*h['tr']);ok_e=pe==h['ease'];ok_l=pl==h['limbs']
    res.append((h['k'],h['w'],h['tr'],ptr,ok_t,h['ease'],pe,ok_e,sorted(h['limbs']),sorted(pl),ok_l))
for r in res:print(r)
n=len(res);print('travel',sum(r[4] for r in res),'/',n,'easing',sum(r[7] for r in res),'/',n,'limbs exact',sum(r[10] for r in res),'/',n)
json.dump(res,open('inference_test.json','w'))
