import json,subprocess,re,numpy as np,soundfile as sf,pyloudnorm as pyln,sys
V=['03_7xS87iActkU','12_0m6G8pDtzNs','04_Mz72MuPgnGY','10_GM9UKnZ6JFw','14_VS1Z_Q-Klt8','22_i4hYq1oSXTg','24_aD73kaL_PtY']
def ebS(p):
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    r=r[:r.rfind('Summary:')]
    t=[float(x) for x in re.findall(r't:\s*([\d.]+)',r)]; s=[float(x) for x in re.findall(r'S:\s*(-?[\d.]+)',r)]
    return np.array(t),np.array(s)
def pyl(y,sr,win=3.0,hop=0.5,gated=True):
    m=pyln.Meter(sr,block_size=0.4);out=[];t=0.0
    while t+win<=len(y)/sr+1e-6:
        seg=y[int(t*sr):int((t+win)*sr)]
        v=m.integrated_loudness(seg)
        out.append((t+win/2,v if np.isfinite(v) else -70));t+=hop
    return np.array(out)
res={}
for v in V:
    st='/root/work/out/'+v+'/stems/'
    y,sr=sf.read(st+'nonvocal.wav',always_2d=True); vo,_=sf.read(st+'vocals.wav',always_2d=True)
    A=pyl(y,sr); Av=pyl(vo,sr)
    tb,sb=ebS(st+'nonvocal.wav'); tv,sv=ebS(st+'vocals.wav')
    # B as audio_second: indices 30.. step 5
    n=min(len(sb),len(sv)); idx=np.arange(30,n,5)
    Bm=[(tb[i]-1.5,sb[i]) for i in idx if sb[i]>-70]; Bm=np.array(Bm)
    Bg=np.array([(tb[i]-1.5,sv[i]-sb[i]) for i in idx if sv[i]>-40 and sb[i]>-70])
    am=A[A[:,1]>-69]; Ag=np.array([(t,a-b) for (t,a),(_,b) in zip(Av,A) if a>-50 and b>-69])
    r=dict(A_range=(am[:,1].max()-am[:,1].min()), A_min_at=am[np.argmin(am[:,1]),0], A_max_at=am[np.argmax(am[:,1]),0], A_min=am[:,1].min(),A_max=am[:,1].max(),
           B_range=Bm[:,1].max()-Bm[:,1].min(), B_min_at=Bm[np.argmin(Bm[:,1]),0], B_max_at=Bm[np.argmax(Bm[:,1]),0],B_min=Bm[:,1].min(),B_max=Bm[:,1].max(),
           A_gmin=Ag[:,1].min(),A_gmin_at=Ag[np.argmin(Ag[:,1]),0],B_gmin=Bg[:,1].min(),B_gmin_at=Bg[np.argmin(Bg[:,1]),0], dur=len(y)/sr,
           A_vo_at_gmin=float(Av[np.argmin(np.abs(Av[:,0]-Ag[np.argmin(Ag[:,1]),0])),1]),
           A_p95_p5=np.percentile(am[:,1],95)-np.percentile(am[:,1],5), B_p95_p5=np.percentile(Bm[:,1],95)-np.percentile(Bm[:,1],5))
    res[v]={k:round(float(x),2) for k,x in r.items()}; print(v,res[v],flush=True)
json.dump(res,open('/root/work/scratch_audio/diag/diag1.json','w'),indent=1)
