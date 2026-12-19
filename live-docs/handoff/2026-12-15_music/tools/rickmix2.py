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
vo=load(P['vo']); N=len(vo)+int(SR*P.get('tail_s',1.0))
def shelf(x, f0, gain_db):  # RBJ high shelf
    A=10**(gain_db/40); w=2*np.pi*f0/SR; a=np.sin(w)/2*np.sqrt(2); c=np.cos(w)
    b0=A*((A+1)+(A-1)*c+2*np.sqrt(A)*a); b1=-2*A*((A-1)+(A+1)*c); b2=A*((A+1)+(A-1)*c-2*np.sqrt(A)*a)
    a0=(A+1)-(A-1)*c+2*np.sqrt(A)*a; a1=2*((A-1)-(A+1)*c); a2=(A+1)-(A-1)*c-2*np.sqrt(A)*a
    return ss.lfilter([b0/a0,b1/a0,b2/a0],[1,a1/a0,a2/a0],x,axis=-1)
def peak(x,f0,gain_db,Q=0.8):
    A=10**(gain_db/40); w=2*np.pi*f0/SR; al=np.sin(w)/(2*Q); c=np.cos(w)
    b=[1+al*A,-2*c,1-al*A]; a=[1+al/A,-2*c,1-al/A]
    return ss.lfilter(np.array(b)/a[0],np.array(a)/a[0],x,axis=-1)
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
    if P.get('pocket_db',0): seg=peak(seg,2500,P['pocket_db'])
    if P.get('low_db',0): seg=peak(seg,110,P['low_db'],0.6)
    sdb=frames_db(seg.mean(0)); f0=s//2400; spc=sp[f0:f0+len(sdb)][:len(sdb)]
    cue_db=np.median(sdb[:len(spc)][spc]) if spc.sum()>10 else np.median(sdb[sdb>np.percentile(sdb,20)])
    gain=vo_speech-P.get('vo_over_bed_db',20.8)-cue_db+c.get('gain_db',0)
    bed[:,s:e]+=seg*10**(gain/20); c['_gain_db']=round(float(gain),1)
# ---- short Rick drop-outs as dips (owner Dec 15: no long dead space; bed never silent > ~1 s)
for d in P.get('dips',[]):
    a,b=int(d['t0']*SR),int(d['t1']*SR); r=int(0.08*SR); g=np.ones(N)
    g[a:b]=10**(d.get('db',-12)/20); g[max(0,a-r):a]=np.linspace(1,g[a],min(r,a)); g[b:b+r]=np.linspace(g[a],1,len(g[b:b+r]))
    bed*=g
# ---- gentle ducking (Rick T123 by ear: ducks under speech, breathes up in gaps)
dk=P.get('duck_db',0.0)
if dk:
    env=np.zeros(N); a=np.abs(vo); env[:len(a)]=a
    h=int(0.03*SR); env=np.sqrt(np.convolve(env**2,np.ones(h)/h,'same'))
    act=(20*np.log10(env+1e-9)>vo_speech-22).astype(float)
    g=np.zeros(N); up=1-np.exp(-1/(0.06*SR)); dn=1-np.exp(-1/(0.35*SR)); v=0.0
    for i in range(0,N,48):
        tgt=act[i]; v+= (tgt-v)*(1-(1-(up if tgt>v else dn))**48); g[i:i+48]=v
    # dk dB of dip; gains were set on speech frames, so lift gaps instead of cutting speech
    bed*=10**((dk*(1-g))/20)
# ---- tail: after the VO ends Rick's music stays up (last 3 s at the video's median loudness); lift the bed with a 0.3 s ramp
if P.get('tail_lift_db'):
    a=int((len(vo)/SR+P.get('tail_lift_delay',0.15))*SR); r=int(0.3*SR); g=np.ones(N); L=10**(P['tail_lift_db']/20)
    g[a:]=L; g[a:a+r]=np.linspace(1,L,len(g[a:a+r])); bed*=g
# ---- sfx
def _mom(x,sr,win,hop):
    m=pyln.Meter(sr); y=x.copy()
    for f in m._filters.values(): y=f.apply_filter(y)
    w=int(win*sr); h=int(hop*sr); cs=np.concatenate([[0],np.cumsum(y**2)]); n=max(1,(len(y)-w)//h)
    return -0.691+10*np.log10(np.array([(cs[min(i*h+w,len(y))]-cs[i*h])/w for i in range(n)])+1e-12)
_v=vo.mean(0) if vo.ndim>1 else vo; _vm=_mom(_v,SR,0.1,0.02); VOL90=np.percentile(_vm[_vm>-50],90)
sfx=np.zeros((2,N)); vpk=np.percentile(np.abs(vo),99.9)
for ev in P.get('sfx',[]):
    x=load(ev['file'])
    if P.get('sfx_trim_onset',True):   # Dec 16: some CC0 files have 0.3-1.0 s lead-in -> sound landed late and quiet; start at the onset (-30 dB of peak, 5 ms pre-roll)
        h=int(0.01*SR); e=np.sqrt(np.convolve(x**2,np.ones(h)/h,'same')); pk=int(np.argmax(e))   # main hit = loudest 10 ms
        lo=max(0,pk-int(0.15*SR)); w=e[lo:pk+1]; on=lo+int(np.argmax(w>e[pk]*0.1))                # back to -20 dB of the hit, max 150 ms (Rick attack ~50 ms)
        x=x[max(0,on-int(0.005*SR)):]
    x=x[:int(ev.get('max_len',1.2)*SR)]
    if len(x)>2400: x[-2400:]*=np.linspace(1,0,2400)
    if P.get('sfx_norm')=='loudness':
        # owner Dec 16 'too loud in spots, too quiet in others': peak-normalised files ranged 33 dB in loudness.
        # level every effect by its loudest 100 ms (K-weighted) to VO speech-loudness - sfx_under_vo_lu (+ per-event gain_db)
        xm=x.mean(1) if x.ndim>1 else x; L=_mom(xm,SR,0.1,0.01); g=10**((VOL90-P.get('sfx_under_vo_lu',14)+ev.get('gain_db',0)-L.max())/20)
    else:
        pk=np.max(np.abs(x))+1e-9; g=10**((-P.get('sfx_under_vo_db',8.5)+ev.get('gain_db',0))/20)*vpk/pk
    s=int(ev['t']*SR); x=x[:N-s]; pan=ev.get('pan',0.0); sfx[0,s:s+len(x)]+=x*g*np.sqrt((1-pan)/2)*1.414; sfx[1,s:s+len(x)]+=x*g*np.sqrt((1+pan)/2)*1.414
if P.get('sfx_hishelf_db',0): sfx=shelf(sfx,P.get('sfx_shelf_hz',3000),P['sfx_hishelf_db'])
mix=np.zeros((2,N)); mix[:,:len(vo)]+=vo; mix+=bed+sfx
m=pyln.Meter(SR); lu=m.integrated_loudness(mix.T); k=10**((P.get('lufs',-14)-lu)/20); mix*=k
pk=np.max(np.abs(mix)); 
if pk>0.97: mix*=0.97/pk
mix=mix[:,:len(vo)+int(SR*P.get('tail_s',0.5)) if 'tail_s' in P else len(vo)+int(0.5*SR)]
if P.get('end_fade_s'): f=int(P['end_fade_s']*SR); mix[:,-f:]*=np.linspace(1,0,f)
sf.write(sys.argv[2],mix.T,SR,subtype='PCM_16')
for nm,a in (('bed',bed),('sfx',sfx)):
    if P.get('stems'): sf.write(sys.argv[2].replace('.wav',f'_{nm}.wav'),(a*k).T,SR,subtype='PCM_16')
# ---- gap check: bed below its median by 15 dB for >= max_gap s anywhere inside the cues = FAIL
h=SR//10; bm=bed.mean(0); n=len(bm)//h; bdb=20*np.log10(np.sqrt((bm[:n*h].reshape(n,h)**2).mean(1))+1e-9)
lo,hi=int(min(c['start'] for c in P['cues'])*10),int(max(c['end'] for c in P['cues'])*10)-5
med=np.median(bdb[lo:hi]); q=bdb<med-15; gaps=[]; i=lo
while i<hi:
    if q[i]:
        j=i
        while j<hi and q[j]: j+=1
        if (j-i)/10>=P.get('max_gap',1.0): gaps.append((i/10,j/10))
        i=j
    else: i+=1
print('GAPCHECK', 'FAIL' if gaps else 'PASS', gaps)
# ---- SFX density check (gap BA.3): Rick median ~33/min, p25 20; WARN below min_sfx_per_min (default 18)
dur=N/SR/60; spm=len(P.get('sfx',[]))/max(dur,1e-6)
print('SFXDENSITY', 'WARN' if spm<P.get('min_sfx_per_min',18) else 'PASS', round(spm,1), '/min (Rick median 33, target 20-30)')
print(json.dumps({'cues':[{k2:v for k2,v in c.items() if k2.startswith('_') or k2=='file'} for c in P['cues']],'lufs_in':round(lu,1)}))
