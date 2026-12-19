import numpy as np, wave, json
SR=44100
def mtof(m): return 440*2**((m-69)/12)
def env(n,a=0.004,d=8.0):
    t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t*d)
def mallet(m,dur=0.6,d=6.0):
    n=int(dur*SR); t=np.arange(n)/SR; f=mtof(m)
    return (np.sin(2*np.pi*f*t)*np.exp(-t*d)+0.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*d*3))*np.minimum(1,t/0.002)
def saw(m,dur):
    n=int(dur*SR); t=np.arange(n)/SR; f=mtof(m); x=sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,9)); return x*env(n,0.01,3.0)
MAJ=[(0,[0,4,7,11]),(-3,[-3,0,4,7]),(5,[5,9,12,16]),(7,[7,11,14,17])]      # I vi IV V
MIN=[(0,[0,3,7,10]),(-4,[-4,0,3,7]),(3,[3,7,10,14]),(-2,[-2,2,5,8])]      # i VI III VII
MELM=[[12,0,7,9,12,0,14,12],[9,0,7,4,7,9,0,7],[9,12,0,9,5,7,9,0],[7,0,11,14,11,0,9,7]]
MELN=[[12,0,7,10,12,0,15,12],[8,0,7,3,7,8,0,7],[10,15,0,10,7,10,14,0],[5,0,10,14,10,0,8,5]]
def make(path,bpm,tonic,mode,kick='four',swing=0.0,lead='mallet',dur=58.0,seed=1,jit=0.0):
    rng=np.random.default_rng(seed); N=int(SR*dur); B=60/bpm; S16=B/4; out=np.zeros(N)
    def put(t,x,g=1.0):
        t+=rng.normal(0,jit); i=int(max(0,t)*SR)
        if i>=N: return
        j=min(N,i+len(x)); out[i:j]+=x[:j-i]*g
    CH=MAJ if mode=='major' else MIN; MEL=MELM if mode=='major' else MELN
    n=int(0.22*SR); t=np.arange(n)/SR; KICK=np.sin(2*np.pi*(48*t+(110-48)*(1-np.exp(-t*40))/40))*np.exp(-t*14)*np.minimum(1,t/0.002)
    bars=int(dur/(4*B))+1
    for bi in range(bars):
        t0=bi*4*B; r,ch=CH[bi%4]; root=36+tonic+r
        while root<34: root+=12
        for off,m,g in [(0,root,1.0),(1.5,root+12,0.5),(2.0,root,0.8),(3.5,root+12,0.5)]:
            n=int(0.45*SR); tt=np.arange(n)/SR; put(t0+off*B,(np.sin(2*np.pi*mtof(m)*tt)+0.25*np.sin(4*np.pi*mtof(m)*tt))*env(n,0.006,5.0),0.55*g)
        for k,m in enumerate(MEL[bi%4]):
            if m: put(t0+k*2*S16,(mallet(60+tonic+m) if lead=='mallet' else saw(60+tonic+m,0.5)),0.45)
        for k in range(16):
            if k%4==3: continue
            put(t0+k*S16+(swing*S16 if k%2 else 0),mallet(60+tonic+ch[(k*3)%4]+(12 if k%8>3 else 0),0.25,d=12),0.14)
        hits={'four':[0,1,2,3],'half':[0,2],'broken':[0,1.5,2.5],'none':[]}[kick]
        for h in hits: put(t0+h*B,KICK,0.65)
        if kick in('half','broken'):
            for h in (1,3):
                n=int(0.12*SR); put(t0+h*B,rng.normal(0,1,n)*np.exp(-np.linspace(0,10,n)),0.18)
        for k in range(16):
            if k%2==0 and k%4!=2: continue
            n=int(0.05*SR); put(t0+k*S16+(swing*S16 if k%2 else 0),np.diff(rng.normal(0,1,n),prepend=0)*np.exp(-np.linspace(0,9,n)),0.08)
    out=np.tanh(out*0.9)/0.9; out=out/np.abs(out).max()*0.7
    y=(out*32767).astype(np.int16); st=np.stack([y,y],1)
    with wave.open(path,'wb') as fh: fh.setnchannels(2); fh.setsampwidth(2); fh.setframerate(SR); fh.writeframes(st.tobytes())
NAMES=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
spec=[(96.0,2,'minor','four',0.0,'mallet'),(84.0,9,'minor','half',0.15,'saw'),(104.5,7,'major','four',0.0,'saw'),(75.0,4,'minor','four',0.2,'mallet'),
      (92.0,0,'minor','broken',0.0,'saw'),(132.0,10,'major','four',0.1,'mallet'),(99.3,6,'minor','half',0.0,'mallet'),(112.0,5,'minor','none',0.0,'saw')]
T=[]
for i,(bpm,tn,mode,kick,sw,lead) in enumerate(spec):
    p=f'/root/known/tempo/kt{i+1:02d}.wav'; make(p,bpm,tn,mode,kick,sw,lead,seed=10+i,jit=0.004)
    T.append(dict(file=p,bpm=bpm,key=NAMES[tn]+' '+mode,kick=kick,swing=sw,lead=lead))
json.dump(T,open('/root/known_truth/tempo_truth.json','w'),indent=1)
