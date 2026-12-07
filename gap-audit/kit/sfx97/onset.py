# G97 transient-onset density probe: spectral flux in 1.5-10 kHz, peaks > median + 4*MAD, min gap 120 ms. Counts ALL transients
# (SFX + hard consonants), so compare Rick and ours with the same probe; also counts outside narration words (>=120 ms from any word onset).
import numpy as np,subprocess,json,sys,glob
def load(p,sr=22050):
    b=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(b,np.float32),sr
def flux(x,sr,hop=256,n=1024):
    w=np.hanning(n); fr=np.lib.stride_tricks.sliding_window_view(x,n)[::hop]*w
    S=np.abs(np.fft.rfft(fr,axis=1)); f=np.fft.rfftfreq(n,1/sr); b=(f>1500)&(f<10000)
    L=np.log1p(S[:,b]*100); d=np.maximum(0,np.diff(L,axis=0)).sum(1); return d,hop/sr
def peaks(d,dt,k=4,gap=0.12):
    med=np.median(d); mad=np.median(abs(d-med))+1e-9; th=med+k*mad; out=[]; last=-9
    for i in range(1,len(d)-1):
        if d[i]>th and d[i]>=d[i-1] and d[i]>=d[i+1] and i*dt-last>=gap: out.append(i*dt); last=i*dt
    return np.array(out)
if __name__=='__main__':
    p=sys.argv[1]; words=json.load(open(sys.argv[2])) if len(sys.argv)>2 else []
    x,sr=load(p); d,dt=flux(x,sr); pk=peaks(d,dt); dur=len(x)/sr
    W=np.array(words); off=[t for t in pk if (len(W)==0 or np.min(abs(W-t))>0.12)]
    print(json.dumps(dict(file=p.split('/')[-1],dur=round(dur,1),onsets_per_min=round(len(pk)/dur*60,1),off_word_per_min=round(len(off)/dur*60,1))))
