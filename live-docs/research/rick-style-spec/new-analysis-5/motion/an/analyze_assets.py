import json,glob,statistics as st,collections
O='/root/work/labels6/out/'
def load(prefix):
    d={}
    for f in sorted(glob.glob(O+prefix+'_s*.jsonl')):
        for l in open(f):
            l=l.strip()
            if l:
                try: w=json.loads(l);d[w['item']]=w
                except: pass
    return d
A=load('A');B=load('B')
M={m['item']:m for m in json.load(open('/root/work/labels6/MANIFEST.json'))['items'] if m['kind']=='asset'}
num=lambda x:isinstance(x,(int,float))
c=[k for k in M if k in A and k in B]
cons=[k for k in c if abs(A[k]['start']-B[k]['start'])<=2 and abs(A[k]['end']-B[k]['end'])<=2]
print('assets',len(c),'A&B start&end within 2 f',len(cons),round(100*len(cons)/len(c),1))
for t in (3,4):
    print('start&end within',t,round(100*sum(abs(A[k]['start']-B[k]['start'])<=t and abs(A[k]['end']-B[k]['end'])<=t for k in c)/len(c),1))
tab=collections.defaultdict(list)
for k in cons:
    tr=(A[k]['end']-A[k]['start']+B[k]['end']-B[k]['start'])/2
    for b in set(A[k]['behaviours'])&set(B[k]['behaviours']): tab[b].append((tr,k))
rows={}
for b,v in sorted(tab.items(),key=lambda z:-len(z[1])):
    tr=sorted(t for t,_ in v);q=lambda p:tr[min(len(tr)-1,int(p*len(tr)))]
    eas=collections.Counter(A[k]['easing'] for _,k in v).most_common(2)
    rows[b]={'n':len(v),'dur_f_median':st.median(tr),'p10':q(.1),'p90':q(.9),'ms_median':round(st.median(tr)*1000/30),'easing_A_top2':eas}
    print(b,rows[b])
# bounces
bz=[k for k in c if (A[k].get('bounce_count') or 0)>=1 or (B[k].get('bounce_count') or 0)>=1]
print('bounce items (either>=1)',len(bz),[(k,A[k].get('bounce_count'),B[k].get('bounce_count'),M[k]['video'][:2]) for k in bz])
g=[(A[k]['gravity_screen_heights_per_s2'],B[k]['gravity_screen_heights_per_s2']) for k in c if num(A[k].get('gravity_screen_heights_per_s2')) and num(B[k].get('gravity_screen_heights_per_s2'))]
print('gravity pairs',g)
json.dump(rows,open('asset_table.json','w'),indent=1)
