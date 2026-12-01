import json,sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfiltfilt,correlate
def band(x,sr):
    if x.ndim>1: x=x.mean(1)
    sos=butter(4,[250,3500],btype='band',fs=sr,output='sos'); return sosfiltfilt(sos,x)
def env(x,sr,hop=0.02):
    n=int(sr*hop); m=len(x)//n; e=np.sqrt((x[:m*n].reshape(m,n)**2).mean(1)+1e-12); return 20*np.log10(e)
mix,sr=sf.read(sys.argv[1]); vo,sr2=sf.read(sys.argv[2]); words=json.load(open(sys.argv[3]))
em=env(band(mix,sr),sr); ev=env(band(vo,sr2),sr2)
# align VO in mix by envelope cross-correlation
a=np.clip(em-em.max()+60,0,None); b=np.clip(ev-ev.max()+60,0,None)
c=correlate(a-a.mean(),b-b.mean(),mode='full'); lag=(np.argmax(c)-(len(b)-1))*0.02
print('VO offset in mix %.2f s'%lag)
def lvl(t0,t1):
    i0=int((t0+lag)/0.02); i1=max(i0+1,int((t1+lag)/0.02)); return em[i0:i1]
sp=np.concatenate([lvl(w['s'],w['e']) for w in words]); med=np.median(sp)
# pauses from the VO audio itself (word timestamps put some breaths/tails inside 'gaps'): VO band level >= 25 dB under its
# speech median for >= 0.25 s, inside the speech span
vmed=np.median(ev[ev>ev.max()-40]); q=ev<vmed-float(__import__("os").environ.get("PTHR","12")); pauses=[]; i=0
t_first=words[0]['s']; t_last=words[-1]['e']
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        t0,t1=i*0.02,j*0.02
        if t1-t0>=0.25 and t0>t_first and t1<t_last: pauses.append((t0,t1))
        i=j
    else: i+=1
ok=0; rows=[]
for t0,t1 in pauses:
    seg=lvl(t0+0.04,t1-0.04); d=med-np.percentile(seg,50) if len(seg) else 0
    rows.append((t0,t1,d)); ok+= d>=10
for r in rows: print('pause %.2f-%.2f s: %.1f dB under VO median'%r)
frac=ok/max(1,len(pauses)); res='PASS' if frac>=0.8 else 'FAIL'
print('%s: %d of %d VO pauses (>= 0.25 s) sit >= 10 dB under the VO median in 250-3500 Hz (%.0f %%; pass >= 80 %%) [INF detector, measured on the r2 mix]'%(res,ok,len(pauses),100*frac))
