# Music bed + SFX for the Stockholm Nobel short (sth, from the bcn engine). Rule 396b: 1890s Stockholm/Paris salon instruments - pizzicato string quartet, celesta, reed-organ (harmonium), upright bass with a punchy attack, brushed snare; original, nothing licensed.
# (bcn header kept below for lineage) Music bed + SFX for the Barcelona short (bcn, from the Cape Cod engine) (all synthesized here, nothing licensed). Built on the BF music.py engine; new key, tempo, chords, melody, level map and SFX list.
# Bed (rules 8/188 revised Nov 21): loop-based E-minor garage bed, 92 BPM, 4-bar loop = 10.4 s (Rick 6-11 s), level rides the MAP (not constant), louder into the payoff
# (no swells, no ducking). Owner taste honoured inside it: melodic house feel, rounded sub bass, shuffled garage hats.
import numpy as np, wave, json, sys
SR=48000; END_F=1941; DUR=END_F/30+0.6; N=int(SR*DUR); rng=np.random.default_rng(7)
BPM=92; B=60/BPM; S16=B/4   # round 5 (C2): 92-100 BPM
def mtof(m): return 440*2**((m-69)/12)
def env(n,a=0.004,d=8.0):
    t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t*d)
def mallet(m,dur=0.6,d=6.0):
    n=int(dur*SR); t=np.arange(n)/SR; f=mtof(m)
    x=np.sin(2*np.pi*f*t)*np.exp(-t*d)+0.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*d*3)+0.12*np.sin(2*np.pi*f*9.2*t)*np.exp(-t*d*6)
    return x*np.minimum(1,t/0.002)
def ks(m,dur=0.5,bright=0.7,decay=0.995):
    f=mtof(m); n=int(dur*SR); p=max(2,int(SR/f)); buf=rng.uniform(-1,1,p)*bright+(1-bright)*np.sin(np.linspace(0,2*np.pi,p,endpoint=False))
    out=np.empty(n);
    for i in range(n):
        j=i%p; out[i]=buf[j]; buf[j]=decay*0.5*(buf[j]+buf[(j+1)%p])
    return out
KC={}
def pluck(m,dur=0.5,**k):
    key=(m,dur,tuple(sorted(k.items())))
    if key not in KC: KC[key]=ks(m,dur,**k)
    return KC[key]
T={k:np.zeros(N) for k in ['mal','plk','bass','kick','hat','pad']}
def put(tr,t,x,g=1.0):
    i=int(t*SR)
    if i>=N or i+len(x)<0: return
    j=min(N,i+len(x)); T[tr][i:j]+=x[:j-i]*g
# sth: D minor, i-VI-III-VII (Dm, Bb, F, C) - a sly salon tune with a push; 4-bar loop = 10.4 s at 92 BPM (Rick 6-11 s)
CH=[(38,[62,65,69,74]),(34,[62,65,70,74]),(41,[60,65,69,72]),(36,[60,64,67,72])]
MEL=[[81,0,77,79,81,0,84,81],[82,0,81,77,74,0,77,79],[81,0,77,76,72,0,76,77],[79,0,76,72,79,0,81,79]]
def reed(m,dur):   # harmonium: band-limited pulse, slow attack, soft
    n=int(dur*SR); t=np.arange(n)/SR; f=mtof(m); x=sum(np.sin(2*np.pi*f*k*t)/k*(0.8 if k%2 else 0.35) for k in range(1,7))
    return x*np.minimum(1,t/0.09)*np.minimum(1,(dur-t)/0.09)*(1+0.04*np.sin(2*np.pi*5.2*t))
def ubass(m,dur=0.5):   # upright pizz: sine body + low pluck + a short thumb click = punch
    n=int(dur*SR); t=np.arange(n)/SR; f=mtof(m)
    return (np.sin(2*np.pi*f*t)+0.3*np.sin(2*np.pi*2*f*t))*np.exp(-t*6)*np.minimum(1,t/0.003)+0.5*pluck(m+12,dur,bright=0.5,decay=0.99)[:n]+0.25*rng.normal(0,1,n)*np.exp(-t*300)
bars=int(DUR/(4*B))+1
for bi in range(bars):
    t0=bi*4*B; root,tri=CH[bi%4]; var=(bi//4)%2
    for off,m,g in [(0,root,1.0),(1.0,root+7,0.7),(2.0,root+12,0.8),(3.0,root+7,0.7),(3.5,root+5,0.5)]:   # walking pizz bass, beat-led
        put('bass',t0+off*B,ubass(m),g)
    for k,m in enumerate(MEL[bi%4]):   # celesta melody (8ths), octave lift on the second half of each 8-bar phrase
        if m: put('mal',t0+k*2*S16,mallet(m+(12 if var and k%4==0 else 0),0.7,d=5.0),0.45)
    for k in range(16):   # pizzicato quartet arpeggio (violin/viola register), 16ths with gaps
        if k%4==3: continue
        m=tri[(k*3)%4]+(12 if k%8>3 else 0)-12; put('plk',t0+k*S16,pluck(m,0.28,bright=0.6,decay=0.99),0.32 if k%2 else 0.45)
    pad=sum(reed(m,4*B) for m in tri[:3])/3; put('pad',t0,pad,0.10)   # reed organ chord
    for k in range(16):   # brushed snare: swish on 2 and 4, light swung taps
        if k in (4,12): n=int(0.18*SR); x=rng.normal(0,1,n)*np.exp(-np.linspace(0,6,n)); put('hat',t0+k*S16,np.diff(x,prepend=0),0.35)
        elif k%2: n=int(0.04*SR); x=rng.normal(0,1,n)*np.exp(-np.linspace(0,9,n)); put('hat',t0+k*S16+0.03,np.diff(x,prepend=0),0.10)
# soft kick: short sine sweep, rounded (pulse, not a thump)
n=int(0.22*SR); t=np.arange(n)/SR; KICK=np.sin(2*np.pi*(48*t+ (110-48)*(1-np.exp(-t*40))/40))*np.exp(-t*14)*np.minimum(1,t/0.002)
T['kick'][:]=0
for bi in range(bars):
    for k in (0,2): put('kick',bi*4*B+k*B,KICK,0.8)   # sth: kick on 1 and 3 only (salon, not club), bass carries the push
# sth level map on take D's beats (doubter 12.4, escalations 18.6/21.4/25.8, turn 46.6, reveals 52.2/55.5, payoff 59-64.7 s); 396a swing allowed
MAP=[(0.0,3),(3.0,3.4),(5.4,-0.8),(11.8,-3.0),(13.0,1.0),(18.4,2.2),(21.2,-1.6),(25.6,2.4),(29.6,-1.4),(33.5,1.2),(37.8,2.6),(40.3,-2.0),(43.0,1.6),(46.2,-3.6),(46.9,3.4),(51.8,-1.0),(52.4,2.6),(55.3,-1.8),(55.8,3.0),(59.0,4.8),(62.0,5.6),(64.9,5.6)]
tt=np.arange(N)/SR-0.1   # VO plays 0.1 s late in the mix
mk=np.array([m[0] for m in MAP]); mv=1.3*np.array([m[1] for m in MAP],float)   # bcn r1b: verifier A4 bed std 2.04-2.19 dB (needs 2.3-4.0): swing x1.3
gdb=np.interp(tt,mk,mv)
k_=int(0.7*SR); gdb=np.convolve(np.pad(gdb,(k_//2,k_-k_//2-1),mode='edge'),np.ones(k_)/k_,mode='valid')   # rides take ~0.7 s (M8)
gl=10**(gdb/20)
# cc r2: stop-time on the payoff hit (mix time 59.74-60.10 s, ding at f1793): the bed drops 12 dB for the ding with 40 ms ramps, then returns at full payoff level (rule 319 payoff >= +6 over the local bed while rule 192 keeps it >= 8 LU under the VO)
# bcn r1b: stop-time dip REMOVED (rule 342 [C]: the bed is never lowered for an effect; verifier measured a 16-18 dB dip)
_tm=np.arange(N)/SR; _r=0.04; _st=0*np.clip(np.minimum((_tm-57.84)/_r,(58.20-_tm)/_r),0,1); gl=gl*10**(-12*_st/20)
thin=np.clip((gdb+1.0)/4.0,0,1)   # melody and plucks drop out in the -3..-5 dips, return on rises
bed=(T['mal']*0.9*thin+T['plk']*0.6*(0.4+0.6*thin)+T['bass']*0.62+T['kick']*0.7+T['pad']*1.0)*gl
# gentle bus compression for a constant level (no pumping: slow, light)
bed=np.tanh(bed*0.9)/0.9
# round 5 (S5): no fade, the bed ends with the last frame
# ---------------- SFX ----------------
S=np.zeros(N)
def sput(f,x,g=1.0):
    t=(f/30); i=int(t*SR); j=min(N,i+len(x)); S[i:j]+=x[:j-i]*g
def tone(f0,f1,dur,shape='sin'):
    n=int(dur*SR); t=np.arange(n)/SR; fr=np.linspace(f0,f1,n); ph=2*np.pi*np.cumsum(fr)/SR
    return np.sin(ph) if shape=='sin' else np.sign(np.sin(ph))*0.6
def noise(dur,lp=0.0,hp=0.0):
    n=int(dur*SR); x=rng.normal(0,1,n)
    if lp: a=np.exp(-2*np.pi*lp/SR); y=np.empty(n); s=0.0
    if lp:
        for i in range(n): s=a*s+(1-a)*x[i]; y[i]=s
        x=y/ (np.abs(y).max()+1e-9)
    if hp: x=np.diff(x,prepend=0)
    return x
def horn(dur=0.35,f=330):
    n=int(dur*SR); t=np.arange(n)/SR; x=(np.sign(np.sin(2*np.pi*f*t))+np.sign(np.sin(2*np.pi*f*1.26*t)))*0.3
    x=np.convolve(x,np.ones(12)/12,'same'); return x*np.minimum(1,t/0.01)*np.minimum(1,(dur-t)/0.03)
def whistle(dur=0.5,f=2900):
    n=int(dur*SR); t=np.arange(n)/SR; vib=1+0.03*np.sign(np.sin(2*np.pi*28*t)); x=np.sin(2*np.pi*np.cumsum(f*vib)/SR)*0.7+0.15*rng.normal(0,1,n)
    return x*np.minimum(1,t/0.01)*np.minimum(1,(dur-t)/0.04)
def whoosh(dur=0.5,up=True):
    n=int(dur*SR); t=np.arange(n)/SR; x=noise(dur,lp=1200); e=np.sin(np.pi*t/dur)**0.5; return x*e
def thump(f=70,dur=0.3):
    n=int(dur*SR); t=np.arange(n)/SR; return (np.sin(2*np.pi*f*t)*np.exp(-t*18)+0.6*noise(dur,hp=1)*np.exp(-t*60))
def click(): n=int(0.03*SR); return noise(0.03,hp=1)*np.exp(-np.linspace(0,12,n))
def ding(m=88,dur=1.2): return mallet(m,dur,d=3.0)
def chalk(dur=0.12): n=int(dur*SR); return noise(dur,hp=1)*(0.5+0.5*np.sign(np.sin(2*np.pi*35*np.arange(n)/SR)))*np.minimum(1,np.arange(n)/400)
def crowd(dur):
    x=noise(dur,lp=700); n=len(x); return x*np.minimum(1,np.arange(n)/(0.3*SR))*np.minimum(1,(n-np.arange(n))/(0.3*SR))
from scipy.signal import butter as _bt, sosfilt as _sf
def soft(x,fc=2600):   # every SFX is low-passed (4th order) so nothing shrill lands in the ear's 2-5 kHz peak (owner Nov 18: the 8 s screech)
    return _sf(_bt(4,fc,'lp',fs=SR,output='sos'),x)
def whoosh2(dur=0.45):
    n=int(dur*SR); t=np.arange(n)/SR; x=soft(rng.normal(0,1,n),900); e=np.sin(np.pi*t/dur)**1.5; return x/np.abs(x).max()*e
# Rick master guide: SFX are SPARSE, in the bed bus, well under the VO: whoosh on fast camera moves, thud on impacts, a bigger hit on the payoff.
EV=[]
def fizz(dur=0.5): n=int(dur*SR); return soft(rng.normal(0,1,n),2400)*(0.6+0.4*np.sign(np.sin(2*np.pi*31*np.arange(n)/SR)))*np.minimum(1,np.arange(n)/300)
def flutter(dur=0.6): n=int(dur*SR); t=np.arange(n)/SR; return soft(rng.normal(0,1,n),1400)*(0.5+0.5*np.sin(2*np.pi*14*t))**2*np.sin(np.pi*t/dur)
def pageflip(): n=int(0.12*SR); return soft(rng.normal(0,1,n),2200)*np.exp(-np.linspace(0,7,n))
def clap(n_=10,dur=1.6):
    x=np.zeros(int(dur*SR))
    for k in range(int(n_*dur*3)): i=int(rng.uniform(0,dur-0.05)*SR); m=int(0.02*SR); x[i:i+m]+=rng.normal(0,1,m)*np.exp(-np.linspace(0,8,m))*rng.uniform(0.4,1)
    return soft(x,2500)
EV+=[(2,fizz(0.7),0.5),                               # S01 fuse spark on word 1
     (26,whoosh2(0.45),0.55),                         # S01 whip up and out to the will
     (566,whoosh2(0.25),0.35),(602,whoosh2(0.35),0.5),(624,soft(thump(110,0.18),900),0.55),   # S06 tug, toss, will lands in the bin
     (646,whoosh2(0.4),0.5),(700,soft(thump(60,0.15),600),0.3),(740,soft(thump(80,0.25),800),0.6),   # S07 sprint, footfall, bank door
     (803,soft(pageflip(),2200),0.45),(836,soft(pageflip(),2200),0.45),(869,soft(pageflip(),2200),0.45),   # S08 calendar 1897 -> 1900
     (914,soft(thump(70,0.3),700),0.9),(918,soft(click(),1500),0.35),   # S09 slam, money bag jumps
     (1000,soft(pageflip(),1800),0.35),                # S10 scroll unrolls
     (1094,soft(ding(84,0.6),3000),0.2),(1116,soft(ding(86,0.6),3000),0.2),(1138,soft(ding(88,0.6),3000),0.2),(1160,soft(ding(89,0.6),3000),0.2),(1182,soft(ding(91,0.6),3000),0.2),   # S11 medals pop up
     (1210,fizz(1.0),0.45),(1240,soft(thump(140,0.12),1600),0.7),(1246,flutter(0.7),0.5),   # S12 fizz, POP, dove flutters off
     (1300,whoosh2(0.4),0.45),(1358,soft(thump(90,0.2),900),0.8),   # S13 crane dive, stamp lands
     (1394,whoosh2(0.5),0.5),(1480,clap(10,1.8),0.55),   # S14 crane down, guests clap
     (1562,whoosh2(0.5),0.6),                          # S15 dive along the map
     (1662,whoosh2(0.3),0.4),                          # S16 cut-in to Paris 1895
     (1770,whoosh2(0.4),0.5),(1800,flutter(0.8),0.35),(1880,soft(ding(81,1.4),3000),0.45),(1880,soft(ding(88,1.4),3000),0.32)]   # S17 payoff: dove crosses, poster ding
# r4 (rule 432 kinetic pass): whoosh leads each whip-in 2 f before the shot (rule 395); paper rip on the S10 -> S11 tear portal (418)
def rip(dur=0.4): n=int(dur*SR); t=np.arange(n)/SR; return soft(rng.normal(0,1,n),2400)*(0.55+0.45*np.sign(np.sin(2*np.pi*47*t)))*np.minimum(1,t/0.01)*np.exp(-t*3)
EV+=[(f_,whoosh2(0.3),0.4) for f_ in (80,162,310,452,554,768,898,976)]+[(1080,rip(0.45),0.6)]
exec(open('/root/cc/src/rb/music_patch.py').read())
# A6: level every SFX event against the bed under it so each lands at the same offset over the bed
# (one common offset; mix.py then sets the global SFX gain so the median offset is +10 dB in the mix)
BEDW=bed/np.abs(bed).max()*0.7
def rms(a): return float(np.sqrt(np.mean(a**2))+1e-9)
# A6 levelling, measured the strict way: onsets within 8 f form one group; a group's span runs from its first onset to its
# last onset + 0.3 s (at least 0.3 s of bed); the group's loudest 50 ms must sit 8-12 dB over the bed RMS across that span.
def pk50(a):
    n=int(0.05*SR); return max(rms(a[k:k+n]) for k in range(0,max(1,len(a)-n+1),n//4))
evs=sorted(EV,key=lambda e:e[0]); G=[]
for f,x,g in evs:
    if G and f-G[-1]['f0']<=8: G[-1]['ev'].append((f,x,g)); G[-1]['f1']=f
    else: G.append(dict(f0=f,f1=f,ev=[(f,x,g)]))
for gr in G:
    gr['i']=int(gr['f0']/30*SR); gr['w']=min(int((gr['f1']-gr['f0'])/30*SR)+int(0.3*SR),N-gr['i']); gr['k']=1.0
    tr=np.zeros(N)
    for f,x,g in gr['ev']:
        # gentle 2:1 compression inside each sound so its peak and body sit close together
        h=int(0.05*SR); n=len(x); env=np.array([rms(x[k:k+h]) for k in range(0,n,h)]); emax=env.max()
        gk=np.clip((np.maximum(env,emax*10**(-14/20))/emax)**-0.65,1,10**(7/20)); y=x*g*np.interp(np.arange(n),np.arange(len(env))*h+h/2,gk)
        i=int(f/30*SR); j=min(N,i+n); tr[i:j]+=y[:j-i]
    gr['tr']=tr*rms(BEDW[gr['i']:gr['i']+gr['w']])/pk50(tr[gr['i']:gr['i']+gr['w']])*10**(16/20)
for it in range(12):   # overlapping tails add up: re-level every group against the summed track until all sit at +16 (stem units)
    S[:]=sum(gr['tr']*gr['k'] for gr in G)
    for gr in G:
        i,w=gr['i'],gr['w']   # robust: average of three comparison spans (span, span+0.2 s, fixed 0.5 s)
        vv=[20*np.log10(pk50(S[i:i+ww])/rms(BEDW[i:i+ww])) for ww in (w,w+int(0.2*SR),int(0.5*SR))]; po=(min(vv)+max(vv))/2; gr['k']*=10**((16-po)/20*0.8)
ATT={1880:-6.8,1094:-4.0,1116:-4.0,1138:-4.0,1160:-4.0,1182:-4.0,1770:-2.0}   # tonal dings read louder than their RMS (K-weighting): keep every SFX >= 8 LU under the VO
for gr in G: gr['k']*=10**(ATT.get(gr['f0'],0.0)/20)
S[:]=sum(gr['tr']*gr['k'] for gr in G)
evlog=[dict(f=gr['f0'],f1=gr['f1'],i=gr['i'],w=gr['w']) for gr in G]
json.dump(evlog,open('/root/cc/audio/sfx_events.json','w'))
def w(path,x):
    x=np.clip(x,-1,1); y=(x*32767).astype(np.int16); st=np.stack([y,y],1)
    with wave.open(path,'wb') as fh: fh.setnchannels(2); fh.setsampwidth(2); fh.setframerate(SR); fh.writeframes(st.tobytes())
w('/root/cc/audio/bed.wav',bed/np.abs(bed).max()*0.7); w('/root/cc/audio/sfx.wav',S/np.abs(S).max()*0.7); print('MUSIC_OK',DUR)
