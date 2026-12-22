# in the quietest third of the voice: which stem carries each band? dB re whole-mix 200-4000 mean power
import glob,numpy as np,librosa,sys
BD=[(60,120),(120,250),(500,1000),(1000,2000),(2000,4000),(4000,8000),(8000,12000)]
db=lambda x:10*np.log10(x+1e-12)
def one(n):
    P={}
    for s in('speech','music','sfx'):
        y,_=librosa.load(f'ts/{n}_{s}.wav',sr=44100,mono=True); P[s]=abs(librosa.stft(y,n_fft=2048,hop_length=1024))**2
    m=min(p.shape[1] for p in P.values()); f=librosa.fft_frequencies(sr=44100,n_fft=2048); k=(f>200)&(f<4000)
    ref=sum(p[k,:m].sum(0) for p in P.values()).mean(); v=P['speech'][k,:m].sum(0); g=v<np.percentile(v,20)
    return [[db(np.median(P[s][(f>=a)&(f<b),:m][:,g].sum(0))/ref) for a,b in BD] for s in P]
R=[one('r%02d'%i) for i in range(1,36)]; R=np.array(R)
for n in sys.argv[1:]:
    o=np.array(one(n)); print(n,BD)
    for i,s in enumerate(('speech','music','sfx')): print(s,'Rick med',np.round(np.median(R[:,i],0),0),'| p10',np.round(np.percentile(R[:,i],10,axis=0)),'| ours',np.round(o[i],0))
