import csv,statistics as st
rows=[r for r in csv.DictReader(open(r'D:\AI\MVP-render\v22\qa_scan.csv'))]
# global frame index -> preview time (clips joined in shot order)
order=[]; 
for r in rows: order.append(r)
shots={}
for i,r in enumerate(order): r['g']=i; shots.setdefault(r['shot'],[]).append(r)
def t(r): return r['g']/30
print('TOTAL',len(order),'frames = %.1f s'%(len(order)/30))
# per-shot start times
print('SHOT_START',[(s,round(t(v[0]),1),round(t(v[-1]),1)) for s,v in shots.items()])
# brightness jump (flash) detector inside a shot: |lum - median of +-3 neighbours| large
flags=[]
for s,v in shots.items():
    L=[float(r['meanlum']) for r in v]
    for i in range(3,len(v)-3):
        nb=sorted(L[i-3:i]+L[i+1:i+4]); med=(nb[2]+nb[3])/2
        if abs(L[i]-med)>0.08*max(med,10): flags.append(('LUM',s,v[i]['frame'],round(t(v[i]),2),round(L[i],1),round(med,1)))
print('LUM_SPIKES',len(flags),flags[:30])
# motion spike: diff_prev much higher than neighbours
sp=[]
for s,v in shots.items():
    D=[float(r['diff_prev']) if r['diff_prev'] else 0 for r in v]
    for i in range(3,len(v)-3):
        nb=sorted(D[i-3:i]+D[i+1:i+4]); med=(nb[2]+nb[3])/2
        if D[i]>3*max(med,0.5) and D[i]>2.0: sp.append((s,v[i]['frame'],round(t(v[i]),2),round(D[i],2),round(med,2)))
print('DIFF_SPIKES',len(sp),sp[:40])
# windows requested by the owner
def win(a,b): return [(r['shot'],r['frame'],round(t(r),2),r['meanlum'],r['diff_prev']) for r in order if a<=t(r)<=b]
for a,b in ((26,32),(33,34),(41,42),(50,51),(53,54.3)):
    w=win(a,b); dv=[float(x[4]) for x in w if x[4]!='']; lv=[float(x[3]) for x in w]
    print('WINDOW',a,b,'shots',sorted(set(x[0] for x in w)),'diff mean %.2f max %.2f'%(sum(dv)/max(len(dv),1),max(dv or [0])),'lum min %.1f max %.1f'%(min(lv),max(lv)))
