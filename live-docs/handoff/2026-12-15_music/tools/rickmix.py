"""rickmix: VO + Rick-style cue bed + SFX layer. usage: rickmix.py plan.json out.wav
plan: {vo, sr, cues:[{file, start, end, in, gain_db?}], sfx:[{t, file, gain_db?}], vo_over_bed_db:20.8, sfx_under_vo_db:8.5, lufs:-14, hishelf_target:0.01}
All levels measured from Rick stems (demucs htdemucs) Dec 15 2026; see RICK_SOUND_PROFILE.md."""
import sys, json, numpy as np, soundfile as sf, librosa, pyloudnorm as pyln, scipy.signal as ss
P=json.load(open(sys.argv[1])); SR=48000
def load(p, off=0.0, dur=None, mono=True):
    y,_=librosa.load(p,sr=SR,mono=mono,offset=off,duration=dur)
    if not mono:
        y=np.atleast_2d(y)
        if y.shape[0]==1: y=np.vstack([y,y])
    return y
def rms_db(x): return 20*np.log10(np.sqrt(np.mean(x**2))+1e-12)
def frames_db(x,hop=2400):
    n=len(x)//hop; return 20*np.log10(np.sqrt((x[:n*hop].reshape(n,hop)**2).mean(1))+1e-12)
vo=load(P['vo']); N=len(vo)+SR
def shelf(x, f0, gain_db):  # RBJ high shelf
    A=10**(gain_db/40); w=2*np.pi*f0/SR; a=np.sin(w)/2*np.sqrt(2); c=np.cos(w)
    b0=A*((A+1)+(A-1)*c+2*np.sqrt(A)*a); b1=-2*A*((A-1)+(A+1)*c); b2=A*((A+1)+(A-1)*c-2*np.sqrt(A)*a)
    a0=(A+1)-(A-1)*c+2*np.sqrt(A)*a; a1=2*((A-1)-(A+1)*c); a2=(A+1)-(A-1)*c-2*np.sqrt(A)*a
    return ss.lfilter([b0/a0,b1/a0,b2/a0],[1,a1/a0,a2/a0],x,axis=-1)
def hishare(x):
    x=x.mean(0) if x.ndim>1 else x
    f,S=ss.welch(x,SR,nperseg=4096); return S[f>4000].sum()/S.sum()
# ---- bed
bed=np.zeros((2,N))
vdb=frames_db(vo); sp=vdb>np.percentile(vdb,95)-20
vo_speech=np.median(vdb[sp])
for c in P['cues']:
    s,e=int(c['start']*SR),int(min(c['end'],N/SR)*SR); L=e-s
    seg=load(c['file'],c.get('in',0.0),mono=False)
    while seg.shape[1]<L: seg=np.concatenate([seg,load(c['file'],c.get('loop_in',c.get('in',0.0)),mono=False)],1)
    seg=seg[:,:L].copy()
    # tone match: high shelf until >4k share <= target (Rick bed 0.007, rule 571 1-2 %)
    tgt=P.get('hishelf_target',0.01); g=0
    while hishare(seg)>tgt and g>-18: g-=3; seg=shelf(seg,4000,-3)
    c['_shelf_db']=g
    w=P.get('width',0.5); mid=(seg[0]+seg[1])/2; sid=(seg[0]-seg[1])/2*w; seg=np.vstack([mid+sid,mid-sid])
    fi,fo=int(c.get('fade_in',0.005)*SR),int(c.get('fade_out',0.005)*SR)
    seg[:,:fi]*=np.linspace(0,1,fi); seg[:,-fo:]*=np.linspace(1,0,fo)
    # level: bed under VO by vo_over_bed (median over the cue's speech frames)
    sdb=frames_db(seg.mean(0)); cue_db=np.median(sdb[sdb>np.percentile(sdb,20)])
    gain=vo_speech-P.get('vo_over_bed_db',20.8)-cue_db+c.get('gain_db',0)
    bed[:,s:e]+=seg*10**(gain/20); c['_gain_db']=round(float(gain),1)
# ---- sfx
sfx=np.zeros((2,N)); vpk=np.percentile(np.abs(vo),99.9)
for ev in P.get('sfx',[]):
    x=load(ev['file']); x=x[:int(ev.get('max_len',1.2)*SR)]
    if len(x)>2400: x[-2400:]*=np.linspace(1,0,2400)
    pk=np.max(np.abs(x))+1e-9; g=10**((-P.get('sfx_under_vo_db',8.5)+ev.get('gain_db',0))/20)*vpk/pk
    s=int(ev['t']*SR); x=x[:N-s]; pan=ev.get('pan',0.0); sfx[0,s:s+len(x)]+=x*g*np.sqrt((1-pan)/2)*1.414; sfx[1,s:s+len(x)]+=x*g*np.sqrt((1+pan)/2)*1.414
mix=np.zeros((2,N)); mix[:,:len(vo)]+=vo; mix+=bed+sfx
m=pyln.Meter(SR); lu=m.integrated_loudness(mix.T); k=10**((P.get('lufs',-14)-lu)/20); mix*=k
pk=np.max(np.abs(mix)); 
if pk>0.97: mix*=0.97/pk
mix=mix[:,:len(vo)+int(0.5*SR)]
sf.write(sys.argv[2],mix.T,SR,subtype='PCM_16')
for nm,a in (('bed',bed),('sfx',sfx)):
    if P.get('stems'): sf.write(sys.argv[2].replace('.wav',f'_{nm}.wav'),(a*k).T,SR,subtype='PCM_16')
print(json.dumps({'cues':[{k2:v for k2,v in c.items() if k2.startswith('_') or k2=='file'} for c in P['cues']],'lufs_in':round(lu,1)}))
