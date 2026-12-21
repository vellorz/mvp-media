import sys,glob,os,json,numpy as np,soundfile as sf,scipy.signal as ss
SR=48000
def an(p):
    y,_=sf.read(p);y=y[:int(len(y))]; y=y/np.sqrt((y**2).mean())*0.1
    M=y.mean(1);S=(y[:,0]-y[:,1])/2
    f,t,Zm=ss.stft(M,SR,nperseg=2048,noverlap=2048-480);_,_,Zs=ss.stft(S,SR,nperseg=2048,noverlap=2048-480)
    Pm=abs(Zm)**2;Ps=abs(Zs)**2
    db=lambda x:10*np.log10(x+1e-14)
    lev=db(Pm[(f>100)&(f<5000)].sum(0));hi=np.percentile(lev,95)
    sp=lev>hi-10
    # gap frames = lowest 8% with no voice
    gp=lev<np.percentile(lev,8)
    bands=[(40,120),(120,250),(250,500),(500,1000),(1000,2000),(2000,4000),(4000,8000),(8000,14000),(14000,18000)]
    r={}
    r['gapspec']=[round(float(db(np.median(Pm[(f>=a)&(f<b)].sum(0)[gp]))-hi),1) for a,b in bands]
    r['sidespec']=[round(float(db(np.median(Ps[(f>=a)&(f<b)].sum(0)))-hi),1) for a,b in bands]
    r['side_p95']=[round(float(db(np.percentile(Ps[(f>=a)&(f<b)].sum(0),95))-hi),1) for a,b in bands]
    r['side_p99.5']=[round(float(db(np.percentile(Ps[(f>=a)&(f<b)].sum(0),99.5))-hi),1) for a,b in bands]
    # onsets in side (whitened flux)
    L=np.log(Ps[(f>200)&(f<14000)]+1e-9*Ps.max());fl=np.maximum(L[:,2:]-L[:,:-2],0).mean(0);
    pk,_=ss.find_peaks(fl,height=np.median(fl)+4*np.median(abs(fl-np.median(fl))),distance=8)
    r['side_onsets_s']=round(len(pk)/(len(M)/SR),2)
    # tails: decay of side level after each onset top25% to -10 dB
    e=db(Ps[(f>200)].sum(0));top=pk[np.argsort(fl[pk])[-25:]];d=[]
    for k in top:
        w=e[k:k+100]; a=int(np.argmax(w[:10])); q=np.where(w[a:]<w[a]-10)[0]; d.append((q[0] if len(q) else 100)*10)
    r['tail10_ms']=int(np.median(d))
    # side level over story: 10 slices
    n=e.size//10; r['side_story']=[round(float(np.median(e[i*n:(i+1)*n])-hi),1) for i in range(10)]
    r['side_range']=round(float(np.percentile(e,95)-np.percentile(e,5)),1)
    return r
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor as P
    fs=sys.argv[1:]
    with P(4) as ex: R=dict(zip([os.path.basename(x)[:-4] for x in fs],ex.map(an,fs)))
    json.dump(R,open('study.json','w'))
    rk=[v for k,v in R.items() if k[0]=='r' and k[1:].isdigit()]
    for k in rk[0]:
        A=np.array([v[k] for v in rk]);print(k,'\n  RICK p10',np.percentile(A,10,0).round(1),'\n  med',np.median(A,0).round(1),'\n  p90',np.percentile(A,90,0).round(1))
        for o in R:
            if o.startswith('our') or o[0]=='m': print('  ',o,R[o][k])
