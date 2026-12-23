import sys,os,json,numpy as np,soundfile as sf,scipy.signal as ss
SR=48000;db=lambda x:20*np.log10(np.asarray(x)+1e-9)
BB=[(40,120),(120,250),(250,500),(500,1000),(1000,2000),(2000,4000),(4000,8000),(8000,14000)]
def rms(x,b=480): n=len(x)//b;return np.sqrt((x[:n*b].reshape(n,b)**2).mean(1))
def an(nv,vo):
    N=min(len(nv),len(vo));nv=nv[:N];vo=vo[:N]
    v=vo.mean(1);m=nv.mean(1);s=(nv[:,0]-nv[:,1])/2
    ve=db(rms(v,960));vp=np.percentile(ve,90)
    e=db(rms(m)); es=db(rms(s))
    hp=ss.sosfilt(ss.butter(2,150,'hp',fs=SR,output='sos'),m)
    f,t,Z=ss.stft(m,SR,nperseg=1024,noverlap=1024-480);P=abs(Z)**2
    L=10*np.log10(P[(f>150)&(f<14000)]+1e-12);fl=np.maximum(L[:,3:]-L[:,:-3],0).mean(0)
    e2=db(rms(hp));from scipy.ndimage import median_filter as mf
    loc=mf(e2,151)
    pk,_=ss.find_peaks(e2,distance=9,prominence=6)
    r=dict(ev_s=round(len(pk)/(N/SR),2)); pop=e2[pk]-loc[pk]
    big=pk[(pop>8)];r['big_per_min']=round(len(big)/(N/SR)*60,1)
    r['big_vs_voice']=np.percentile(e2[big]-vp,[25,50,75,90]).round(1).tolist()
    dec=[];cen=[];sr_=[];hi=[]
    for k in big:
        w=e2[k:k+150];q=np.where(w<w[0]-10)[0];dec.append((q[0] if len(q) else 150)*10)
        a=k*480;sg=m[a:a+4800];ff,pp=ss.welch(sg,SR,nperseg=2048) if len(sg)>=2048 else (None,None)
        if pp is None: continue
        cen.append((ff*pp).sum()/pp.sum());hi.append(10*np.log10(pp[ff>6000].sum()/pp.sum()+1e-9));ss_=s[a:a+4800];sr_.append(10*np.log10((ss_**2).mean()/(sg**2).mean()+1e-9))
    r['decay10_ms']=np.percentile(dec,[25,50,75,90]).tolist();r['centroid']=np.percentile(cen,[25,50,75]).round(0).tolist();r['hi6k_db']=np.percentile(hi,[25,50,75]).round(1).tolist();r['side_mid']=np.percentile(sr_,[25,50,75]).round(1).tolist()
    # bed level rel voice, and floor spectrum (p20) & median spectrum
    B=[10*np.log10(P[(f>=a)&(f<b)].sum(0)+1e-12) for a,b in BB]
    fv,tv,Zv=ss.stft(v,SR,nperseg=1024,noverlap=1024-480);pv=10*np.log10((abs(Zv)**2).sum(0)+1e-12);vv=np.percentile(pv,90)
    r['bed_med']=[round(float(np.median(b)-vv),1) for b in B];r['bed_p10']=[round(float(np.percentile(b,10)-vv),1) for b in B];r['bed_p97']=[round(float(np.percentile(b,97)-vv),1) for b in B]
    n=len(e)//10;r['story']=[round(float(np.median(e[i*n:(i+1)*n])-vp),1) for i in range(10)]
    r['story_peak']=[round(float(np.percentile(e[i*n:(i+1)*n],97)-vp),1) for i in range(10)]
    r['big_t']=(big*0.01).round(2).tolist();return r
if __name__=='__main__':
    R={}
    import glob
    for p in sorted(glob.glob('stems/*_novocals.wav')): R[os.path.basename(p)[:10]]=an(sf.read(p)[0],sf.read(p.replace('novocals','vocals'))[0])
    for d in sys.argv[1:]:
        g=lambda n:sf.read(d+'/stem_'+n+'.wav')[0]
        R[os.path.basename(d)]=an(g('bed')+g('sfx'),g('vo'))
    json.dump(R,open('ev.json','w'))
    for k in ['ev_s','big_per_min','big_vs_voice','decay10_ms','centroid','hi6k_db','side_mid','bed_med','bed_p10','bed_p97','story','story_peak']:
        print(k)
        for o in R: print('  ',o.ljust(11),R[o][k])
