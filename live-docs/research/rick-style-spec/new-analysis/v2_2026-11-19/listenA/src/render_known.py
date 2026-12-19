# Render known-answer items for the instrument questions.
# Bed layers: copied (bed part only, SFX removed) from
# /mnt/project-files/modern-vista-social/experiments/2026-11-18_rick-99-test/src/music.py
# Extra layers written here: a snare/clap backbeat and a saw-synth lead (synthetic positives, weak evidence),
# and patterns built from earshot bank one-shots (marimba, glockenspiel, kick-like cut hit).
import numpy as np, wave, json, os, sys
OUT = '/root/work/v2/listenA/known_items'
os.makedirs(OUT, exist_ok=True)
SR=48000; END_F=1752; DUR=END_F/30+0.6; N=int(SR*DUR); rng=np.random.default_rng(7)
BPM=120; B=60/BPM; S16=B/4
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
T={k:np.zeros(N) for k in ['mal','plk','bass','kick','hat','pad','snare','lead']}
def put(tr,t,x,g=1.0):
    i=int(t*SR)
    if i>=N or i+len(x)<0: return
    j=min(N,i+len(x)); T[tr][i:j]+=x[:j-i]*g
CH=[(41,[65,69,72,76]),(38,[62,65,69,72]),(46,[62,65,70,74]),(36,[60,64,67,70])]
MEL=[[77,0,72,74,77,0,79,77],[74,0,72,69,72,74,0,72],[74,77,0,74,70,72,74,0],[72,0,76,79,76,0,74,72]]
bars=int(DUR/(4*B))+1
for bi in range(bars):
    t0=bi*4*B; root,tri=CH[bi%4]; var=(bi//4)%2
    for off,m,g in [(0,root,1.0),(1.5,root+12,0.55),(2.0,root,0.8),(3.5,root+12,0.55)]:
        n=int(0.45*SR); t=np.arange(n)/SR; x=np.sin(2*np.pi*mtof(m)*t)+0.25*np.sin(2*np.pi*mtof(m)*2*t); put('bass',t0+off*B,x*env(n,0.006,5.0)*g)
    for k,m in enumerate(MEL[bi%4]):
        if m: put('mal',t0+k*2*S16,mallet(m+(12 if var and k%4==0 else 0)),0.5)
    for k in range(16):
        if k%4==3: continue
        m=tri[(k*3)%4]+(12 if k%8>3 else 0); put('plk',t0+k*S16,pluck(m,0.3,bright=0.75,decay=0.993),0.28 if k%2 else 0.4)
    n=int(4*B*SR); t=np.arange(n)/SR
    pad=sum(2/np.pi*np.arcsin(np.sin(2*np.pi*mtof(m)*t*(1+d))) for m in tri[:3] for d in(-0.002,0.002))
    put('pad',t0,pad*np.minimum(1,t/0.08)*np.minimum(1,(4*B-t)/0.08),0.05)
    for k in range(16):
        if k%2==0 and k%4!=2: continue
        sw=0.035 if k%2 else 0.0; n=int(0.05*SR); h=np.diff(rng.normal(0,1,n),prepend=0)*np.exp(-np.linspace(0,9,n)); put('hat',t0+k*S16+sw,h,0.22 if k%4==2 else 0.12)
n=int(0.22*SR); t=np.arange(n)/SR; KICK=np.sin(2*np.pi*(48*t+ (110-48)*(1-np.exp(-t*40))/40))*np.exp(-t*14)*np.minimum(1,t/0.002)
for bi in range(bars):
    for k in range(4): put('kick',bi*4*B+k*B,KICK,0.9)
# ---- extra layers written here (not in the original bed) ----
# snare/clap backbeat on beats 2 and 4: band-passed noise burst + 190 Hz body, plus 3 clap-like micro bursts
from scipy.signal import butter, sosfilt
sos=butter(2,[1200,6000],btype='band',fs=SR,output='sos')
for bi in range(bars):
    for k in (1,3):
        n=int(0.18*SR); t=np.arange(n)/SR
        nz=sosfilt(sos,rng.normal(0,1,n))*np.exp(-t*22)*2.5
        body=np.sin(2*np.pi*190*t)*np.exp(-t*30)*0.6
        cl=np.zeros(n)
        for d in (0.0,0.011,0.022): i=int(d*SR); cl[i:]+=sosfilt(sos,rng.normal(0,1,n-i))*np.exp(-np.arange(n-i)/SR*120)
        put('snare',bi*4*B+k*B,nz+body+cl*1.5,0.5)
# saw-synth lead: same melody line one octave down, sustained 8th notes, bandlimited saw (additive) with vibrato
def saw(m,dur=0.24):
    n=int(dur*SR); t=np.arange(n)/SR; f=mtof(m)*(1+0.004*np.sin(2*np.pi*5.5*t)); ph=2*np.pi*np.cumsum(f)/SR
    x=sum(np.sin(k*ph)/k for k in range(1,int(9000/mtof(m))))
    return x*np.minimum(1,t/0.01)*np.minimum(1,(dur-t)/0.02)*0.5
for bi in range(bars):
    t0=bi*4*B
    for k,m in enumerate(MEL[bi%4]):
        if m: put('lead',t0+k*2*S16,saw(m-12),0.6)
# ---- bank one-shots (earshot sfx bank) ----
from earshot import api
import soundfile as sf
BK={}
def bank(id_,pitch=None):
    key=(id_,pitch)
    if key not in BK:
        f=f'{OUT}/_bank_{id_.replace("/","_")}_{pitch}.wav'
        api.sfx_render(id_, f, seed=1, pitch=pitch, peak_db=-6.0)
        y,sr=sf.read(f); y=y.mean(1) if y.ndim>1 else y
        assert sr==SR, sr
        BK[key]=y
    return BK[key]
def note(m):
    names=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']; return f'{names[m%12]}{m//12-1}'
for nm,src,shift in [('bmar','mallet/marimba',-12),('bglk','mallet/glock',0)]:
    T[nm]=np.zeros(N)
    for bi in range(bars):
        t0=bi*4*B
        for k,m in enumerate(MEL[(bi+1)%4]):
            if m: put(nm,t0+k*2*S16,bank(src,note(m+shift)),0.5)
T['bkick']=np.zeros(N)
for bi in range(bars):
    for k in range(4): put('bkick',bi*4*B+k*B,bank('cut_hit/kick'),0.9)
# ---- mixes ----
W=dict(mal=0.9,plk=0.6,bass=0.55,kick=0.7,hat=0.35,pad=1.0,snare=0.5,lead=0.5,bmar=0.9,bglk=0.7,bkick=0.7)
LAYER_TRUTH={'mal':'mallet','plk':'pluck','bass':'bass','kick':'kick','hat':'hat','pad':'pad','snare':'snare','lead':'lead',
             'bmar':'mallet','bglk':'mallet','bkick':'kick'}
FULL=['mal','plk','bass','kick','hat','pad']
items={
 'L_mal':['mal'],'L_plk':['plk'],'L_bass':['bass'],'L_kick':['kick'],'L_hat':['hat'],'L_pad':['pad'],
 'full':FULL,'full_no_kick':[x for x in FULL if x!='kick'],'full_no_hat':[x for x in FULL if x!='hat'],
 'full_no_bass':[x for x in FULL if x!='bass'],'full_no_mal':[x for x in FULL if x!='mal'],
 'full_no_plk':[x for x in FULL if x!='plk'],'full_no_pad':[x for x in FULL if x!='pad'],
 'drums_only':['kick','hat'],'no_drums':['mal','plk','bass','pad'],'bass_kick':['bass','kick'],'mal_pad':['mal','pad'],
 'plk_bass_hat':['plk','bass','hat'],
 'X_snare':['snare'],'X_lead':['lead'],'full_plus_snare':FULL+['snare'],'lead_for_mal':['lead','plk','bass','kick','hat','pad'],
 'kit_k_s_h':['kick','snare','hat'],'lead_pad_bass':['lead','pad','bass'],
 'B_marimba':['bmar'],'B_glock':['bglk'],'B_kick':['bkick'],'B_mar_kick':['bmar','bkick'],'B_glk_hat_bass':['bglk','hat','bass'],
}
QK=['kick','snare','hat','bass','pluck','mallet','pad','lead']
meta={}
seg=[(2.0,22.0),(22.0,42.0)]
for ii,(name,lay) in enumerate(items.items()):
    a,b=seg[ii%2]
    x=sum(T[l]*W[l] for l in lay); x=np.tanh(x*0.9)/0.9; x=x[int(a*SR):int(b*SR)]
    x=x/np.abs(x).max()*0.7
    y=(np.clip(x,-1,1)*32767).astype(np.int16)
    with wave.open(f'{OUT}/{name}.wav','wb') as fh: fh.setnchannels(1); fh.setsampwidth(2); fh.setframerate(SR); fh.writeframes(y.tobytes())
    present={LAYER_TRUTH[l] for l in lay}
    truth={q:(q in present) for q in QK}
    for q in ['piano','strings','brass','flute','eguitar','choir']: truth[q]=False
    meta[name]=dict(layers=lay,segment_s=[a,b],truth=truth,source='bed code (music.py)' if all(l in FULL for l in lay) else 'bed code + extra layers written in render_known.py / earshot bank')
json.dump(meta,open(f'{OUT}/items.json','w'),indent=1)
print('ok',len(meta))
