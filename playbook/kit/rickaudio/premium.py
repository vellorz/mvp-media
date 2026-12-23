"""What makes a finished mix feel expensive: tone, width per band, punch and density, against Rick's finished mixes.
premium.py RICKDIR mix.wav ...   (RICKDIR = his 35 audio files, measurement only)"""
import sys,glob,os,json,subprocess,numpy as np,scipy.signal as ss,pyloudnorm as pyln
from concurrent.futures import ProcessPoolExecutor
SR=48000; BD=[(30,60),(60,120),(120,250),(250,500),(500,1000),(1000,2000),(2000,4000),(4000,8000),(8000,12000),(12000,16000)]
def load(p): 
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(r,np.float32).reshape(-1,2).T.astype(float)
db=lambda x:10*np.log10(x+1e-12)
def feat(p):
    x=load(p); m=pyln.Meter(SR); I=m.integrated_loudness(x.T); x=x*10**((-14-I)/20); M=x.mean(0); S=(x[0]-x[1])/2; r={}
    f,t,Zm=ss.stft(M,SR,nperseg=4096,noverlap=2048); _,_,Zs=ss.stft(S,SR,nperseg=4096,noverlap=2048); Pm,Ps=abs(Zm)**2,abs(Zs)**2
    tot=Pm[(f>200)&(f<4000)].sum(0).mean()
    for a,b in BD:
        k=(f>=a)&(f<b); r[f'tone_{a}']=float(db(Pm[k].sum(0).mean()/tot)); r[f'width_{a}']=float(np.median(db(Ps[k].sum(0))-db(Pm[k].sum(0))))
        e=db(Pm[k].sum(0)); r[f'move_{a}']=float(np.percentile(e,95)-np.percentile(e,50)); r[f'depth_{a}']=float(np.percentile(e,50)-np.percentile(e,10))
    n=int(.4*SR); st=[m2 for i in range(0,x.shape[1]-3*SR,SR) for m2 in [m.integrated_loudness(x[:,i:i+3*SR].T)] if np.isfinite(m2)]
    r['st_spread']=float(np.percentile(st,95)-np.percentile(st,10)); pk=20*np.log10(np.abs(ss.resample_poly(x,2,1,axis=1)).max()); r['PLR']=float(pk+14)
    b=np.sqrt(np.mean(x[:,:x.shape[1]//480*480].reshape(2,-1,480)**2,axis=(0,2))); r['crest10ms']=float(np.median([20*np.log10(np.abs(x[:,i:i+n]).max()/np.sqrt((x[:,i:i+n]**2).mean()+1e-12)) for i in range(0,x.shape[1]-n,n)]))
    r['lr_corr']=float(np.corrcoef(x)[0,1]); d=db(b**2); fl=np.diff(d); r['onset_edge']=float(np.percentile(fl,99)); return r
GATE=['PLR','move_60','depth_2000','depth_4000','depth_8000','tone_60','tone_2000','tone_8000']   # the points that separated ours from his (Dec 22)
if __name__=='__main__':
    R=sorted(glob.glob(sys.argv[1]+'/*.m4a')); C='rick_premium.json'
    with ProcessPoolExecutor(4) as ex:
        if not os.path.exists(C): json.dump(list(ex.map(feat,R)),open(C,'w'))
        O=list(ex.map(feat,sys.argv[2:]))
    A=json.load(open(C)); G=[k for k in GATE if k in A[0]]; print('n Rick',len(A)); print('%-12s %7s %7s %7s  '%('','p10','med','p90')+' '.join('%8s'%os.path.basename(os.path.dirname(os.path.abspath(p)))[-8:] for p in sys.argv[2:]))
    for k in A[0]:
        q=np.percentile([a[k] for a in A],[10,50,90]); print('%-12s %7.1f %7.1f %7.1f  '%(k,*q)+' '.join('%7.1f%s'%(o[k],' ' if q[0]<=o[k]<=q[2] else '*') for o in O))
    bad=0
    for p,o in zip(sys.argv[2:],O):   # PREMIUM GATE: inside his 10-90 % band, one tenth of the band allowed at the edge
        f=[]
        for k in G:
            a,b=np.percentile([z[k] for z in A],[10,90]); w=.1*(b-a)
            if not a-w<=o[k]<=b+w: f.append(f'{k} {o[k]:.1f} (his {a:.1f} to {b:.1f})')
        bad|=bool(f); print('PREMIUM',('FAIL: '+'; '.join(f)) if f else 'PASS',p)
    sys.exit(bad)
