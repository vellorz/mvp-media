import sys,glob,numpy as np,librosa,soundfile as sf,os
def lagsim(y,sr):
    hop=int(sr*0.02); S=librosa.feature.melspectrogram(y=y,sr=sr,n_fft=2048,hop_length=hop,n_mels=64,fmin=40,fmax=8000)
    L=np.log1p(100*S); L=L-L.mean(1,keepdims=True); L/= (np.linalg.norm(L,axis=0,keepdims=True)+1e-9)
    n=L.shape[1]; out=[]
    lags=np.arange(int(2/0.02),int(26/0.02))
    for g in lags: out.append(float(np.mean(np.sum(L[:,:-g]*L[:,g:],0))))
    return lags*0.02,np.array(out)
for d in sorted(glob.glob('/root/work/v2/tempoA/cache/[12B]*')):
    fs=[f for f in glob.glob(d+'/**/*.wav',recursive=True) if os.path.basename(f).split('.')[0] in('drums','bass','other')]
    if len(fs)<3: continue
    y=sum(sf.read(f)[0].mean(1) for f in fs); sr=sf.read(fs[0])[1]
    y=librosa.resample(y,orig_sr=sr,target_sr=22050); 
    t,s=lagsim(y,22050); s2=s-np.convolve(s,np.ones(151)/151,'same')
    pk=[i for i in range(2,len(s2)-2) if s2[i]==s2[max(0,i-25):i+26].max()]
    pk=sorted(pk,key=lambda i:-s2[i])[:6]
    print(os.path.basename(d),[(round(float(t[i]),2),round(float(s2[i]),3)) for i in pk])
