import glob, os, numpy as np, sys
sys.path.insert(0,'/root/cam')
from moves import shots
def cls(far, near):
    if far*near < 0: return 'orbit'
    a, b = abs(far), abs(near)
    r = b/max(a,1e-6)
    return 'pan' if 0.67 <= r <= 1.5 else ('truck' if r > 1.5 else 'farfast')
W={'A':[], 'B':[], 'C':[]}; rows=[]
for p in sorted(glob.glob(sys.argv[1] if len(sys.argv)>1 else 'parC/[0-9]*.npy')):
    v = os.path.basename(p)[:-4]; z = np.load(f'npz/{v}.npz'); B=z['B']; A=z['A']; D=z['D']
    PA=np.load(f'parA/{v}.npy'); PC=np.load(f'parC/{v}.npy')
    sh,_ = shots(v, D, A, B)
    for s,e in sh:
        for w in range(s, e-14, 15):
            t=B[w:w+15,5:9]; c=B[w:w+15,2:4]; ok=~np.isnan(t).any(1)&~np.isnan(c).any(1)
            if ok.sum()<10: continue
            far=(t[ok,:2]+c[ok]).sum(0); near=(t[ok,2:]+c[ok]).sum(0); ax=int(np.argmax(np.abs(c[ok].sum(0))))
            if max(abs(far[ax]),abs(near[ax]))<4: continue
            r={'B':cls(far[ax],near[ax])}
            for nm,P in (('A',PA),('C',PC)):
                q=P[w:w+15]; okq=~np.isnan(q).any(1)
                if okq.sum()<10: r[nm]=None; continue
                f=q[okq,ax].sum(); n=q[okq,2+ax].sum()
                r[nm]=None if max(abs(f),abs(n))<4 else cls(f,n)
            rows.append(r)
print('windows',len(rows))
from collections import Counter
for nm in 'ABC': c=Counter(r[nm] for r in rows if r[nm]); t=sum(c.values()); print(nm,t,{k:round(100*x/t) for k,x in c.most_common()})
for a,b in (('A','B'),('C','B'),('C','A')):
    pr=[(r[a],r[b]) for r in rows if r[a] and r[b]]; print(a,'vs',b,len(pr),'agree %.1f'%(100*np.mean([x==y for x,y in pr])))
    pp=[(x=='pan',y=='pan') for x,y in pr]; print('   pan-vs-not agree %.1f'%(100*np.mean([x==y for x,y in pp])))
tri=[r for r in rows if all(r[k] for k in 'ABC')]
print('all3',len(tri),'all agree %.1f'%(100*np.mean([r['A']==r['B']==r['C'] for r in tri])))
c=Counter(r['A'] for r in tri if r['A']==r['C']); print('A=C classes',c)
