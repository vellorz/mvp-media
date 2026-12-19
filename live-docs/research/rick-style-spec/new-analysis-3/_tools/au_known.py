#!/usr/bin/env python3
"""au_known.py OUTDIR SEED TONIC MODE BPM BARS_PER_LOOP SWING_DB GAP_DB [--bed real_bed.wav]
Known-answer mix for the audio track (v4): a looped music bed with KNOWN key (tonic, mode), tempo,
loop length and level swing (gain law), 12 synthetic SFX of KNOWN onset and class
(impact / whoosh / pop / tone), and our own narration (/root/work/known/sfx/vo_trim.wav) GAP_DB over the bed.
Writes mix.wav (44.1 kHz stereo), bed_clean.wav (bed + sfx, no voice = what a perfect nonvocal stem holds),
music_clean.wav (bed only), vo.wav, truth.json. With --bed the bed is our real Black Friday bed
(F major, 120 BPM, 8.000 s loop; known from its source) instead of the synth.
Duration 40 s. Everything is ours; no source material."""
import sys, json, os, numpy as np, soundfile as sf
from scipy import signal
out = sys.argv[1]; seed = int(sys.argv[2]); TON = sys.argv[3]; MODE = sys.argv[4]; BPM = float(sys.argv[5]); BARS = int(sys.argv[6])
SWING = float(sys.argv[7]); GAP = float(sys.argv[8]); realbed = sys.argv[sys.argv.index('--bed')+1] if '--bed' in sys.argv else None
os.makedirs(out, exist_ok=True); rng = np.random.default_rng(seed); SR = 44100; DUR = 40.0; N = int(DUR*SR)
NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']; tpc = NAMES.index(TON)
def midi_hz(m): return 440.0*2**((m-69)/12)
def adsr(L, a=0.01, d=0.2, s=0.6, r=0.1):
    t = np.arange(L)/SR; e = np.where(t < a, t/a, s+(1-s)*np.exp(-(t-a)/d)); rl = int(r*SR)
    if rl < L: e[-rl:] *= np.linspace(1, 0, rl)
    return e
def tone(f, L, harm=(1, .5, .3, .2, .1), ph=0.0):
    t = np.arange(L)/SR; return sum(a*np.sin(2*np.pi*f*(k+1)*t+ph*k) for k, a in enumerate(harm))
def synth_bed():
    beat = 60.0/BPM; bar = 4*beat; loopL = BARS*bar; Ln = int(round(loopL*SR)); x = np.zeros(Ln)
    maj = [0, 2, 4, 5, 7, 9, 11]; mnr = [0, 2, 3, 5, 7, 8, 10]; sc = maj if MODE == 'major' else mnr
    # progressions (scale degrees, 0-based) - minor uses i-VI-III-VII (relative-major ambiguous) on even seeds, i-iv-V-i (harmonic) on odd
    if MODE == 'major': prog = [0, 4, 5, 3]
    else: prog = [0, 5, 2, 6] if seed % 2 == 0 else [0, 3, 4, 0]
    prog = (prog*4)[:max(BARS, 1)] if BARS >= 4 else [prog[0], prog[1 if BARS == 2 else 0]][:BARS]
    if BARS == 2: prog = [0, 4 if MODE == 'major' else (3 if seed % 2 else 5)]
    for b, deg in enumerate(prog):
        root = 48+tpc+sc[deg % 7]; third = 48+tpc+sc[(deg+2) % 7]+(12 if (deg+2) >= 7 else 0); fifth = 48+tpc+sc[(deg+4) % 7]+(12 if (deg+4) >= 7 else 0)
        if MODE == 'minor' and seed % 2 == 1 and deg == 4: third = 48+tpc+11   # raised leading tone in V (harmonic minor)
        i0 = int(round(b*bar*SR)); Lb = int(round(bar*SR))
        for m in (root+12, third+12, fifth+12):                      # pad
            x[i0:i0+Lb] += 0.10*tone(midi_hz(m), Lb, (1, .4, .2, .1))*adsr(Lb, .08, 1.5, .7, .2)
        for q in range(4):                                            # bass on every beat
            j = i0+int(round(q*beat*SR)); Lq = int(beat*SR*0.9); x[j:j+Lq] += 0.25*tone(midi_hz(root-12), Lq, (1, .6, .3))*adsr(Lq, .005, .15, .5, .05)
        arp = [root+24, third+24, fifth+24, third+24]*2                # pluck arpeggio on 8ths
        for q, m in enumerate(arp):
            j = i0+int(round(q*beat/2*SR)); Lq = int(beat/2*SR); x[j:j+Lq] += 0.06*tone(midi_hz(m), Lq, (1, .3, .1))*adsr(Lq, .003, .08, .1, .02)
        for q in range(4):                                            # drums
            j = i0+int(round(q*beat*SR))
            if q in (0, 2):
                Lk = int(.15*SR); t = np.arange(Lk)/SR; x[j:j+Lk] += 0.5*np.sin(2*np.pi*(55*t+40*(1-np.exp(-t*30))/30*30))*np.exp(-t*25)
            else:
                Ls = int(.12*SR); x[j:j+Ls] += 0.18*signal.lfilter(*signal.butter(2, [1500/(SR/2), 7000/(SR/2)], 'band'), rng.standard_normal(Ls))*np.exp(-np.arange(Ls)/SR*30)
            for h in (0, 1):
                jh = j+int(round(h*beat/2*SR)); Lh = int(.03*SR); x[jh:jh+Lh] += 0.05*signal.lfilter(*signal.butter(2, 7000/(SR/2), 'high'), rng.standard_normal(Lh))*np.exp(-np.arange(Lh)/SR*120)
    reps = int(np.ceil(N/Ln))+1; return np.tile(x, reps)[:N], loopL
if realbed:
    b, sr0 = sf.read(realbed, always_2d=True); b = b.mean(1)
    if sr0 != SR:
        import librosa; b = librosa.resample(b, orig_sr=sr0, target_sr=SR)
    off = int(rng.uniform(0, 8)*SR); bed = b[off:off+N]; loopL = 8.0
else:
    bed, loopL = synth_bed()
# gain law: plateaus of 3 to 8 s at levels drawn in [-SWING, 0] dB (min and max both forced), 0.8 s linear-in-dB ramps
segs = []; t = 0.0
while t < DUR:
    segs.append([t, float(rng.uniform(-SWING, 0))]); t += float(rng.uniform(3, 8))
if len(segs) >= 2:
    k = rng.permutation(len(segs))[:2]; segs[k[0]][1] = 0.0; segs[k[1]][1] = -SWING
tt = np.arange(N)/SR; gdb = np.full(N, segs[0][1])
for (t0, l0), (t1, l1) in zip(segs[:-1], segs[1:]):
    a = int(t1*SR); r = int(0.8*SR); gdb[a:] = l1
    if a < N: gdb[a:a+r] = l0+(l1-l0)*np.linspace(0, 1, min(r, N-a))
bed = bed*10**(gdb/20)
# SFX: 12 events, 3 per class, onsets known (sample-exact), 8 to 16 dB over the local bed (100 ms peak vs 2 s median)
def env(L, a, d): t = np.arange(L)/SR; return np.minimum(t/a, 1)*np.exp(-np.maximum(t-a, 0)/d)
def make(cl):
    if cl == 'impact':
        L = int(.25*SR); t = np.arange(L)/SR; body = np.sin(2*np.pi*(70*t+50*(1-np.exp(-t*20))/20*20)); n = rng.standard_normal(L)*np.exp(-t*60)
        return (body+0.6*n)*env(L, .002, .07)
    if cl == 'pop':
        L = int(.05*SR); f = rng.uniform(1500, 3500); t = np.arange(L)/SR; return (np.sin(2*np.pi*f*t)+0.5*rng.standard_normal(L))*env(L, .001, .008)
    if cl == 'whoosh':
        L = int(rng.uniform(.35, .6)*SR); x = rng.standard_normal(L); fc = np.linspace(rng.uniform(300, 800), rng.uniform(3000, 6000), L)
        y = np.zeros(L); zi = None
        for s in range(0, L, 512):
            bb, aa = signal.butter(2, [max(fc[s]*0.5, 50)/(SR/2), min(fc[s]*1.6, 20000)/(SR/2)], 'band'); seg, zi = signal.lfilter(bb, aa, x[s:s+512], zi=(zi if zi is not None else signal.lfilter_zi(bb, aa)*0)); y[s:s+512] = seg
        w = np.sin(np.pi*np.arange(L)/L)**1.5; w[:int(.02*SR)] *= np.linspace(0, 1, int(.02*SR)); return y*w
    L = int(rng.uniform(.18, .35)*SR); f = midi_hz(rng.integers(72, 90)); return tone(f, L, (1, .2, .05))*env(L, .004, .12)   # tone (ding)
classes = ['impact', 'pop', 'whoosh', 'tone']*3; rng.shuffle(classes)
times = np.sort(rng.uniform(1.5, DUR-2, 12))
for i in range(1, 12):
    if times[i]-times[i-1] < 1.0: times[i] = times[i-1]+1.0+rng.uniform(0, .4)
times = times[times < DUR-1.0]; sfx = np.zeros(N); ev = []
for t0, cl in zip(times, classes):
    s = make(cl); i0 = int(round(t0*SR)); s = s[:N-i0]
    seg = bed[max(i0-SR, 0):i0+SR]; w = [10*np.log10(np.mean(seg[k:k+SR//10]**2)+1e-14) for k in range(0, len(seg)-SR//10, SR//20)]; B = float(np.median(w))
    over = float(rng.uniform(8, 16)); k100 = SR//10; sp = np.pad(s, (0, max(k100-len(s), 0)))
    pk = max(10*np.log10(np.mean(sp[k:k+k100]**2)+1e-14) for k in range(0, len(sp)-k100+1, SR//100))
    s = s*10**((B+over-pk)/20); sfx[i0:i0+len(s)] += s
    ev.append(dict(t=round(float(i0/SR), 4), frame=int(np.floor(i0/SR*30))+1, over_bed_dB=round(over, 1), **{'class': cl}))
v, sr2 = sf.read('/root/work/known/sfx/vo_trim.wav', always_2d=True); v = v.mean(1)
if sr2 != SR:
    import librosa; v = librosa.resample(v, orig_sr=sr2, target_sr=SR)
off = int(rng.uniform(0, max(len(v)/SR-DUR-0.1, 0.01))*SR); v = v[off:off+N]; v = np.pad(v, (0, N-len(v)))
import pyloudnorm as pyln
M = pyln.Meter(SR); bedmix = bed+sfx
lb = M.integrated_loudness(np.stack([bedmix, bedmix], 1)); lv = M.integrated_loudness(np.stack([v, v], 1))
gb = 10**((-31.0-lb)/20); gv = 10**((-31.0+GAP-lv)/20)     # bed at -31 LUFS (Rick median), voice GAP dB over it
bed, sfx, v = bed*gb, sfx*gb, v*gv
mix = bed+sfx+v; pk = np.abs(mix).max()
if pk > 0.89: g = 0.89/pk; bed, sfx, v, mix = bed*g, sfx*g, v*g, mix*g
st = lambda x: np.stack([x, x], 1)
sf.write(out+'/mix.wav', st(mix), SR, subtype='FLOAT'); sf.write(out+'/bed_clean.wav', st(bed+sfx), SR, subtype='FLOAT'); sf.write(out+'/music_clean.wav', st(bed), SR, subtype='FLOAT'); sf.write(out+'/vo.wav', st(v), SR, subtype='FLOAT')
beatsL = round(loopL*BPM/60)
json.dump(dict(seed=seed, tonic=TON, mode=MODE, bpm=BPM, beats_per_bar=4, loop_s=round(loopL, 4), beats_per_loop=beatsL, swing_design_db=SWING, gap_design_db=GAP,
               gain_law=segs, real_bed=realbed, sfx=ev, duration_s=DUR), open(out+'/truth.json', 'w'), indent=1)
print(out, TON, MODE, BPM, round(loopL, 3), len(ev))
