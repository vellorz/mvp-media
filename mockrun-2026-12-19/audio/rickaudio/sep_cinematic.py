import torch,sys,time,fractions,os,glob,soundfile as sf,numpy as np
torch.set_num_threads(int(os.environ.get('T','4')))
from demucs.htdemucs import HTDemucs
from demucs.apply import apply_model
def L(p):
    with torch.serialization.safe_globals([HTDemucs,fractions.Fraction]): k=torch.load(p,map_location='cpu',weights_only=True)
    m=HTDemucs(*k['args'],**k['kwargs']);s=k['state'];m.load_state_dict({a:b.float() if b.is_floating_point() else b for a,b in s.items()} if '__quantized' not in s else s);m.eval();return m
if __name__=='__main__':
    m=L('w/97d170e1-dbb4db15.th');m2=L('w/97d170e1-a778de4a.th');print(m.sources,m.samplerate,float(m.segment),flush=True)
    import scipy.signal as ss
    for p in sys.argv[2:]:
        o=sys.argv[1]+'/'+os.path.basename(p)[:-4]
        if os.path.exists(o+'_speech.wav'): continue
        t=time.time();y,sr=sf.read(p,dtype='float32');y=ss.resample_poly(y,147,160,axis=0) if sr==48000 else y
        x=torch.tensor(y.T.copy(),dtype=torch.float32);r=x.mean(0);x=(x-r.mean())/r.std()
        with torch.no_grad(): z=sum(apply_model(k,x[None],shifts=0,overlap=.25,split=True)[0] for k in (m,m2))/2
        z=(z*r.std()+r.mean()).numpy()
        for n,s in zip(m.sources,z): sf.write(f'{o}_{n}.wav',s.T,44100,subtype='PCM_16')
        print(p,round(time.time()-t),flush=True)
