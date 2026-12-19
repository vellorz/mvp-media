import numpy as np, wave
SR=48000; DUR=10.0; N=int(SR*DUR); rng=np.random.default_rng(3)
BPM=132; beat=60/BPM; s16=beat/4
def mtof(m): return 440*2**((m-69)/12)
def ks(freq,dur,bright=0.6,decay=0.996):
    n=int(dur*SR); p=max(2,int(SR/freq)); buf=rng.uniform(-1,1,p)*bright+ (1-bright)*np.sin(np.linspace(0,2*np.pi,p,endpoint=False))
    out=np.zeros(n)
    for i in range(n):
        out[i]=buf[i%p]; buf[i%p]=decay*0.5*(buf[i%p]+buf[(i+1)%p])
    return out
cache={}
def pluck(freq,dur,**k):
    key=(round(freq,2),round(dur,3),tuple(sorted(k.items())))
    if key not in cache: cache[key]=ks(freq,dur,**k)
    return cache[key]
mix={'mand':np.zeros(N),'bass':np.zeros(N),'pad':np.zeros(N),'glock':np.zeros(N),'shk':np.zeros(N)}
def put(tr,t,x,g=1.0):
    i=int(t*SR); j=min(N,i+len(x)); 
    if i<N: mix[tr][i:j]+=x[:j-i]*g
# chords (root midi, triad)
D,A,Bm,G=(50,[62,66,69]),(45,[61,64,69]),(47,[62,66,71]),(43,[62,67,71])
bars=[D,A,Bm,G,A,D]
# melody (scale degrees in D major), 8th notes, mandolin tremolo
mel=[74,76,78,76,74,73,71,73, 76,78,76,73,69,71,73,76, 78,79,78,76,74,76,78,81, 79,78,76,74,71,74,76,79, 78,76,73,76,81,78,76,73, 74,78,81,86,0,0,0,0]
t0=0.0
for bi,(root,tri) in enumerate(bars):
    bt=t0+bi*4*beat
    # bass: pizzicato root on 1 and 3, fifth on 2+
    for k,(off,m) in enumerate([(0,root),(1.5,root+7),(2,root),(3.5,root+12)]):
        put('bass',bt+off*beat,pluck(mtof(m),0.5,bright=0.3,decay=0.993),0.9)
    # pad (accordion-ish): detuned saws filtered
    tt=np.arange(int(4*beat*SR))/SR
    pad=sum(np.sign(np.sin(2*np.pi*mtof(m)*tt*(1+d)))*0.3 for m in tri for d in(-0.003,0.003))
    pad=np.convolve(pad,np.ones(40)/40,'same')*np.minimum(1,tt/0.15)*np.minimum(1,(4*beat-tt)/0.1)
    put('pad',bt,pad,0.12)
    # mandolin melody: each 8th note = tremolo of 16ths
    for k in range(8):
        m=mel[(bi*8+k)%len(mel)]
        if m==0: continue
        for r in range(2): put('mand',bt+k*2*s16+r*s16,pluck(mtof(m),0.35,bright=0.8,decay=0.992),0.55 if r==0 else 0.35)
    # shaker on 8ths
    for k in range(8):
        n=int(0.06*SR); sh=rng.normal(0,1,n)*np.exp(-np.linspace(0,8,n)); sh=np.diff(sh,prepend=0)
        put('shk',bt+k*2*s16,sh,0.10 if k%2 else 0.16)
# glock sparkle from the pivot (7.4 s) on
for k,m in enumerate([86,90,93,98,93,90]):
    tt=np.arange(int(1.2*SR))/SR; g=np.sin(2*np.pi*mtof(m)*tt)*np.exp(-tt*4)+0.3*np.sin(2*np.pi*mtof(m)*2.76*tt)*np.exp(-tt*9)
    put('glock',7.45+k*beat/2,g,0.35)
# final D chord ring at 9.45
for m in [50,62,66,69,74]: put('mand',9.45,pluck(mtof(m),0.9,bright=0.7,decay=0.997),0.5)
bed=mix['mand']*1.0+mix['bass']*0.9+mix['pad']+mix['glock']+mix['shk']
# end: fade the bed tail
fade=np.ones(N); fade[int(9.7*SR):]=np.linspace(1,0,N-int(9.7*SR)); bed*=fade
bed/=np.abs(bed).max()*1.1
st=np.stack([bed*0.95,np.roll(bed,int(0.012*SR))*0.95],1)
w=wave.open('music.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
print('music ok')
