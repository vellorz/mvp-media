"""Join a cut narrator track and the character lines into one voice track for the mixer.
python3 castvo.py LINES.json OUT.wav
LINES.json = {"narrator": "narr_cut.wav" (full length, the character lines silent), "full_narrator": "n1.wav" (uncut, for level and leak checks),
              "lines": [{"who": "monk", "file": "monk_1.wav", "t0": 14.32, "t1": 15.10, "text": "I can bake", "gain_db": 0, "pan": 0}]}
t0/t1 = the slot in the film where the narrator is silent. Each line is levelled to the narrator's speech level, must fit its slot, gets 5 ms edges.
Fails (exit 1) when a line is longer than its slot + 0.06 s, the narrator is not silent in the slot, or lines overlap."""
import sys,json,os,numpy as np,soundfile as sf,librosa,scipy.signal as ss
SR=48000; J=json.load(open(sys.argv[1])); base=os.path.dirname(os.path.abspath(sys.argv[1])); P=lambda f:f if os.path.isabs(f) else os.path.join(base,f)
ld=lambda f:np.atleast_2d(librosa.load(P(f),sr=SR,mono=False)[0])
db=lambda x:20*np.log10(x+1e-9)
def speech(x):   # level of the loud half of the speech, 1-pole weighted like a meter
    m=ss.sosfilt(ss.butter(2,120,'hp',fs=SR,output='sos'),x.mean(0)); n=480; e=np.sqrt((m[:len(m)//n*n].reshape(-1,n)**2).mean(1)); a=e[e>e.max()*10**(-25/20)]; return db(np.sqrt((a**2).mean()))
N=ld(J['narrator']); N=N if N.shape[0]==2 else np.vstack([N,N]); ref=speech(ld(J.get('full_narrator',J['narrator']))); out=N.copy(); bad=[]; prev=-1
for l in sorted(J['lines'],key=lambda l:l['t0']):
    y=ld(l['file']); m=np.abs(y).max(0); on=np.where(m>m.max()*10**(-45/20))[0]; y=y[:,max(0,on[0]-240):on[-1]+960]; y=y if y.shape[0]==2 else np.vstack([y,y])
    a,b=int(l['t0']*SR),int(l['t1']*SR); d=y.shape[1]/SR; slot=l['t1']-l['t0']
    if d>slot+.06: bad.append(f"{l['who']} '{l.get('text','')}' is {d:.2f} s, slot {slot:.2f} s")
    if a<prev: bad.append(f"{l['who']} overlaps the line before")
    q=db(np.sqrt((N[:,a+960:b-960]**2).mean()+1e-12))
    if q>ref-35: bad.append(f"narrator still heard under {l['who']} ({q-ref:.0f} dB against his speech)")
    g=ref-speech(y)+l.get('gain_db',0); y=y*10**(g/20); y[0]*=10**(-l.get('pan',0)*2/20); y[1]*=10**(l.get('pan',0)*2/20)
    # peaks like the narrator's: gentle compression, then a soft ceiling at his own peak level, level corrected afterwards
    cl=np.percentile(np.abs(N[:,np.abs(N).max(0)>0]).max(0),99.95)
    for _ in range(3):
        e=np.sqrt(ss.fftconvolve((y**2).max(0),np.hanning(960)/np.hanning(960).sum(),'same').clip(0)); th=10**(ref/20)*1.25; y=y*np.minimum(1,(th/(e+1e-9))**.5)
        p=np.abs(y).max(0); q=ss.fftconvolve(np.minimum(1,cl/(np.maximum.reduce([np.roll(p,k) for k in range(-48,49,8)])+1e-9)),np.hanning(97)/np.hanning(97).sum(),'same'); y=y*q; y=y*10**((ref+l.get('gain_db',0)-speech(y))/20)
    y=np.clip(y,-cl*1.05,cl*1.05)
    w=l.get('room_db',J.get('room_db'))   # a little doorway/street room on the speaker only: early reflections, no long tail, nothing below 300 Hz
    if w is not None:
        rg=np.random.default_rng(11); k=int(.28*SR); t=np.arange(k)/SR; ir=np.stack([rg.standard_normal(k) for _ in 'LR'])*10**(-3*t/.28); ir[:,:int(.009*SR)]=0
        ir=ss.sosfilt(ss.butter(2,[300,5000],'bp',fs=SR,output='sos'),ir); ir/=np.sqrt((ir**2).sum(1,keepdims=True)); y=np.pad(y,((0,0),(0,int(.12*SR)))); y=y+10**(w/20)*np.stack([ss.fftconvolve(y.mean(0),ir[i])[:y.shape[1]] for i in(0,1)])
    f=240; y[:,:f]*=np.linspace(0,1,f); y[:,-f:]*=np.linspace(1,0,f); y=y[:,:out.shape[1]-a]; out[:,a:a+y.shape[1]]+=y; prev=a+y.shape[1]
    print(f"{l['who']:10s} {l['t0']:.2f}-{l['t0']+d:.2f} s  gain {g:+.1f} dB")
pk=np.abs(out).max(); out*=min(1,.98/pk); sf.write(sys.argv[2],out.T,SR,subtype='PCM_24'); print('CASTVO','FAIL '+'; '.join(bad) if bad else 'PASS',sys.argv[2]); sys.exit(bool(bad))
