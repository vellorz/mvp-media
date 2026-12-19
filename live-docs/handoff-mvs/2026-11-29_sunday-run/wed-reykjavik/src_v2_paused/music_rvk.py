# Music bed + SFX for the Reykjavik book-flood short (rvk, from music_slz.py). Rule 396b: 1940s Reykjavik home Christmas - accordion
# (reed with musette beating), parlour upright piano, celesta, upright bass with a punchy thumb attack, brushed snare and sleigh bells; original loop.
# Bed: lilting 6/8 kept from slz, dotted-quarter 92 -> 8-bar loop 10.4 s (Rick 6-11 s); key G major I-I-V-I-IV-I-V-I (no carol quoted).
import numpy as np, wave, json
SR=48000; END_F=1710; DUR=END_F/30+0.6; N=int(SR*DUR); rng=np.random.default_rng(9)
DQ=60/92; E8=DQ/3; BAR=2*DQ
def mtof(m): return 440*2**((m-69)/12)
def mallet(m,dur=0.6,d=6.0):
    n=int(dur*SR); t=np.arange(n)/SR; f=mtof(m)
    x=np.sin(2*np.pi*f*t)*np.exp(-t*d)+0.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*d*3)+0.12*np.sin(2*np.pi*f*9.2*t)*np.exp(-t*d*6)
    return x*np.minimum(1,t/0.002)
def ks(m,dur=0.5,bright=0.7,decay=0.995):
    f=mtof(m); n=int(dur*SR); p=max(2,int(SR/f)); buf=rng.uniform(-1,1,p)*bright+(1-bright)*np.sin(np.linspace(0,2*np.pi,p,endpoint=False))
    out=np.empty(n)
    for i in range(n):
        j=i%p; out[i]=buf[j]; buf[j]=decay*0.5*(buf[j]+buf[(j+1)%p])
    return out
KC={}
def pluck(m,dur=0.5,**k):
    key=(m,dur,tuple(sorted(k.items())))
    if key not in KC: KC[key]=ks(m,dur,**k)
    return KC[key]
T={k:np.zeros(N) for k in ['glk','gtr','zit','bass','kick','bell','pad','acc']}
def put(tr,t,x,g=1.0):
    i=int(t*SR)
    if i>=N or i+len(x)<0: return
    j=min(N,i+len(x)); T[tr][i:j]+=x[:j-i]*g
def reed(m,dur):
    n=int(dur*SR); t=np.arange(n)/SR; f=mtof(m); x=sum(np.sin(2*np.pi*f*k*t)/k*(0.8 if k%2 else 0.35) for k in range(1,7))
    return x*np.minimum(1,t/0.12)*np.minimum(1,(dur-t)/0.12)*(1+0.03*np.sin(2*np.pi*4.6*t))
def ubass(m,dur=0.5):
    n=int(dur*SR); t=np.arange(n)/SR; f=mtof(m)
    return (np.sin(2*np.pi*f*t)+0.3*np.sin(2*np.pi*2*f*t))*np.exp(-t*6)*np.minimum(1,t/0.003)+0.5*pluck(m+12,dur,bright=0.5,decay=0.99)[:n]+0.25*rng.normal(0,1,n)*np.exp(-t*300)
def gtr(m,dur=0.9): return 0.6*pluck(m,dur,bright=0.8,decay=0.994)+0.5*mallet(m,dur,d=4.0)   # rvk: parlour piano = bright string + hammer body
def zither(m,dur=0.7): return pluck(m,dur,bright=0.9,decay=0.996)+0.3*pluck(m+12,dur,bright=0.9,decay=0.994)
G_=(43,[67,71,74,79]); C_=(36,[64,67,72,76]); D=(38,[66,69,74,78])
PROG=[G_,G_,D,G_,C_,G_,D,G_]
ZIT=[[83,0,81,79,0,81],[83,0,86,0,83,0],[81,0,78,76,0,78],[79,0,0,74,0,0],[79,0,81,84,0,81],[83,0,79,0,83,86],[84,0,81,78,0,81],[79,0,0,0,0,0]]
STRUM=[]   # rvk: no strum spans   # guitar strum spans (scene STRUMS: S07 priest, S17 kid): guitar comes forward
def strumon(t): return any(a<=t<=b for a,b in STRUM)
bars=int(DUR/BAR)+1
for bi in range(bars):
    t0=bi*BAR; root,tri=PROG[bi%8]
    for off,m,g in [(0,root,1.0),(3,root+7,0.75),(5,root+12,0.5)]: put('bass',t0+off*E8,ubass(m),g)   # dotted-quarter pulse + pickup
    for k in range(6):   # guitar 6/8 arpeggio: root, 5th, 10th, octave, 10th, 5th; strummed 3-note chords inside the strum spans
        tk=t0+k*E8
        if strumon(tk):
            for q,m in enumerate(tri[:3]): put('gtr',tk+q*0.012,gtr(m,0.8),0.32 if k in (0,3) else 0.22)
        else:
            m=[tri[0]-12,tri[2]-12,tri[1],tri[3],tri[1],tri[2]-12][k]; put('gtr',tk,gtr(m),0.40 if k in (0,3) else 0.28)
    for k,m in enumerate(ZIT[bi%8]):
        if m and (bi//8)%2==1: put('zit',t0+k*E8,zither(m),0.30)   # zither answer every second loop
    put('pad',t0,sum(reed(m,BAR) for m in tri[:3])/3,0.06); put('acc',t0,sum(reed(m+12,BAR)*0.5+reed(m+12.12,BAR)*0.5 for m in tri[:2])/2,0.08)   # accordion: two reeds 12 cents apart (musette)
    for k in range(6):   # sleigh-bell shaker: 8ths, accent on the dotted-quarter beats
        n=int(0.09*SR); x=np.diff(rng.normal(0,1,n),prepend=0)*np.exp(-np.linspace(0,7,n))*(0.5+0.5*np.sin(2*np.pi*95*np.arange(n)/SR))
        put('bell',t0+k*E8+0.008*(k%2),x,0.20 if k in (0,3) else 0.09)
n=int(0.22*SR); t=np.arange(n)/SR; KICK=np.sin(2*np.pi*(48*t+(110-48)*(1-np.exp(-t*40))/40))*np.exp(-t*14)*np.minimum(1,t/0.002)
for bi in range(bars):
    for k in (0,3): put('kick',bi*BAR+k*E8,KICK,0.7)
# celesta answer phrase (original) on the S10 unwrap and the payoff
SN=[(83,0,2),(86,2,1),(84,3,2),(83,5,1),(81,6,3),(79,9,3)]
def quote(ts,g=0.5):
    for m,o,l in SN: put('glk',ts+o*E8,mallet(m,max(0.5,l*E8*1.4),d=3.5),g)
quote(np.ceil((944/30)/BAR)*BAR,0.45); quote(np.ceil((1600/30)/BAR)*BAR,0.55)
# level map on vo_final beats (doubter 12.66, S07 first performance 20.1-26, turn 38.5/41.98, reveal 48.82/53.18, last word 58.6)
MAP=[(0,2.0),(5.4,-1.5),(6.1,1.0),(12.6,-3.0),(13.3,0.5),(16.0,-2.0),(18.0,2.5),(25.0,1.0),(29.4,2.0),(33.0,-1.0),(34.4,2.5),(38.4,-2.0),(39.2,1.0),(41.2,0.0),(46.5,1.5),(49.6,0.5),(50.4,3.5),(53.0,4.5),(57.0,5.0)]
tt=np.arange(N)/SR-0.1   # VO plays 0.1 s late in the mix
gdb=np.interp(tt,[m[0] for m in MAP],[m[1] for m in MAP])
k_=int(0.5*SR); gdb=np.convolve(np.pad(gdb,(k_//2,k_-k_//2-1),mode='edge'),np.ones(k_)/k_,mode='valid')
# rule 437 dramatic-reveal dip: one-off -13 dB bed move (pocket ~12 + 13 = ~25 dB, 437 range 20-26) in the 0.57 s pause before the reveal 'Back then' (VO 41.36-41.93), 0.12 s down, recover in 1.3 s
dip=np.interp(tt,[41.24,41.36,41.93,43.2],[0,-13,-13,0],left=0,right=0); gdb=gdb+dip
gl=10**(gdb/20)
thin=np.clip((gdb+2.0)/4.0,0,1)
bed=(T['glk']*0.8+T['gtr']*0.9+T['acc']*1.0+T['zit']*0.7*thin+T['bass']*0.62+T['kick']*0.6+T['pad']*1.0+T['bell']*0.8*(0.5+0.5*thin))*gl
bed=np.tanh(bed*0.9)/0.9
# ---------------- SFX (sparse, low-passed, levelled as in music_sth) ----------------
from scipy.signal import butter as _bt, sosfilt as _sf
def soft(x,fc=2600): return _sf(_bt(4,fc,'lp',fs=SR,output='sos'),x)
def noise(dur): return rng.normal(0,1,int(dur*SR))
def whoosh2(dur=0.45):
    n=int(dur*SR); t=np.arange(n)/SR; x=soft(noise(dur),900); e=np.sin(np.pi*t/dur)**1.5; return x/np.abs(x).max()*e
def thump(f=70,dur=0.3):
    n=int(dur*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*f*t)*np.exp(-t*18)+0.6*np.diff(noise(dur),prepend=0)*np.exp(-t*60)
def ding(m=88,dur=1.2): return mallet(m,dur,d=3.0)
def pageflip(): n=int(0.12*SR); return soft(noise(0.12),2200)*np.exp(-np.linspace(0,7,n))
def pop(): n=int(0.12*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*(300+900*t/0.12)*t)*np.exp(-t*30)
def tick(): n=int(0.025*SR); return soft(noise(0.025),2400)*np.exp(-np.linspace(0,10,n))
def horn(dur=0.9,f=110):
    n=int(dur*SR); t=np.arange(n)/SR; x=(np.sign(np.sin(2*np.pi*f*t))+np.sign(np.sin(2*np.pi*f*1.5*t)))*0.3
    return soft(x,900)*np.minimum(1,t/0.05)*np.minimum(1,(dur-t)/0.1)
def scratch(dur=0.5): n=int(dur*SR); t=np.arange(n)/SR; return soft(noise(dur),2000)*(0.5+0.5*np.sign(np.sin(2*np.pi*9*t)))*0.6
def laugh(dur=0.8):
    n=int(dur*SR); t=np.arange(n)/SR; return soft(np.sin(2*np.pi*160*t)*(0.5+0.5*np.sign(np.sin(2*np.pi*6*t)))*np.exp(-t*1.5),1200)
def clap(dur=1.4):
    x=np.zeros(int(dur*SR))
    for k in range(40): i=int(rng.uniform(0,dur-0.05)*SR); m=int(0.02*SR); x[i:i+m]+=rng.normal(0,1,m)*np.exp(-np.linspace(0,8,m))*rng.uniform(0.4,1)
    return soft(x,2500)
def stamp(): return soft(thump(120,0.16),1400)
def rollsnd(dur=1.4): n=int(dur*SR); t=np.arange(n)/SR; return soft(noise(dur),500)*(0.6+0.4*np.sin(2*np.pi*3*t))*np.sin(np.pi*t/dur)
def press(dur=0.9): n=int(dur*SR); t=np.arange(n)/SR; return soft(noise(dur),1200)*(0.5+0.5*np.sign(np.sin(2*np.pi*6*t)))*0.7
def rip(dur=0.4): n=int(dur*SR); t=np.arange(n)/SR; return soft(noise(dur),2400)*(0.55+0.45*np.sign(np.sin(2*np.pi*47*t)))*np.minimum(1,t/0.01)*np.exp(-t*3)
EV=[(2,soft(ding(84,0.5),3000),0.4),                          # S01 opener: the shop lamp flares on word 1 (rule 457 transient)
    (210,stamp(),0.7),(220,soft(thump(80,0.2),800),0.5),(232,soft(thump(80,0.2),800),0.5),(244,soft(thump(80,0.2),800),0.5),   # S03 STAMP, crates hop back
    (392,laugh(0.8),0.5),                                      # S04 fisherman chuckles
    (560,press(1.2),0.5),(600,soft(pageflip(),2200),0.45),     # S07 press runs, catalogue lifted
    (700,soft(thump(140,0.1),1200),0.4),(722,soft(thump(140,0.1),1200),0.4),(744,soft(thump(140,0.1),1200),0.4),   # S08 letter slots
    (800,soft(pageflip(),2200),0.4),                           # S09 page turn
    (944,rip(0.45),0.6),(960,soft(ding(88,1.0),3000),0.3),     # S10 wrap torn, tree lights pop
    (1000,laugh(0.6),0.35),                                    # S11 giggle
    (1046,soft(pageflip(),1800),0.35),(1068,soft(pageflip(),1800),0.35),(1090,soft(pageflip(),1800),0.35),   # S12 calendar flips
    (1200,soft(pop(),2400),0.6),                               # S14 question mark
    (1290,stamp(),0.7),(1346,soft(ding(81,0.8),3000),0.3),(1350,rollsnd(1.4),0.5),   # S15 red X stamp, green tick, rolls roll ashore
    (1410,press(1.6),0.5),                                     # S16 press
    (1650,soft(ding(74,1.4),3000),0.45),(1650,soft(ding(81,1.4),3000),0.3)]   # S17 payoff ding on the poster (octave-low pair, rule 342)
WH=[94,176,304,540,674,759,1024,1109,1159,1249,1398,1494]   # shot starts with a whip-in (scene WHIP): whoosh leads 2 f early (rule 395)
EV+=[(f_-2,whoosh2(0.3),0.4) for f_ in WH]
BEDW=bed/np.abs(bed).max()*0.7
def rms(a): return float(np.sqrt(np.mean(a**2))+1e-9)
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
        i=int(f/30*SR); j=min(N,i+len(x)); tr[i:j]+=x[:j-i]*g
    gr['tr']=tr*rms(BEDW[gr['i']:gr['i']+gr['w']])/pk50(tr[gr['i']:gr['i']+gr['w']])*10**(16/20)
for it in range(12):
    S=sum(gr['tr']*gr['k'] for gr in G)
    for gr in G:
        i,w=gr['i'],gr['w']; vv=[20*np.log10(pk50(S[i:i+ww])/rms(BEDW[i:i+ww])) for ww in (w,w+int(0.2*SR),int(0.5*SR))]; po=(min(vv)+max(vv))/2; gr['k']*=10**((16-po)/20*0.8)
ATT={1650:-6.8,960:-4.0,1346:-4.0,2:-3.0}
for gr in G: gr['k']*=10**(ATT.get(gr['f0'],0.0)/20)
S=sum(gr['tr']*gr['k'] for gr in G)
json.dump([dict(f=gr['f0'],f1=gr['f1'],i=gr['i'],w=gr['w']) for gr in G],open('/root/cc/audio/sfx_events.json','w'))
def w(path,x):
    x=np.clip(x,-1,1); y=(x*32767).astype(np.int16); st=np.stack([y,y],1)
    with wave.open(path,'wb') as fh: fh.setnchannels(2); fh.setsampwidth(2); fh.setframerate(SR); fh.writeframes(st.tobytes())
w('/root/cc/audio/bed.wav',bed/np.abs(bed).max()*0.7); w('/root/cc/audio/sfx.wav',S/np.abs(S).max()*0.7); print('MUSIC_OK',DUR)
