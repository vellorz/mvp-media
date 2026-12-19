#!/usr/bin/env python3
"""au_keytempo.py WAV OUT.json - key (K1, K2, K3), tempo (T1, T2, T3), loop length (L1, L2). Definitions: new-analysis-3/audio/PREREG_audio_v4.md s2.
K1/T1/L1 use librosa; K2/K3/T2/T3/L2 use only numpy/scipy code written here (no librosa)."""
import sys, json, numpy as np, soundfile as sf, warnings; warnings.filterwarnings('ignore')
from scipy import signal
NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
KK_MAJ = [6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]; KK_MIN = [6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17]
TP_MAJ = [0.748, 0.060, 0.488, 0.082, 0.670, 0.460, 0.096, 0.715, 0.104, 0.366, 0.057, 0.400]; TP_MIN = [0.712, 0.084, 0.474, 0.618, 0.049, 0.460, 0.105, 0.747, 0.404, 0.067, 0.133, 0.330]
def best_key(ch, pm, pn):
    sc = []
    for t in range(12):
        sc.append((np.corrcoef(ch, np.roll(pm, t))[0, 1], NAMES[t], 'major')); sc.append((np.corrcoef(ch, np.roll(pn, t))[0, 1], NAMES[t], 'minor'))
    sc.sort(reverse=True); return dict(tonic=sc[0][1], mode=sc[0][2], r=round(float(sc[0][0]), 3), second=f'{sc[1][1]} {sc[1][2]}', r2=round(float(sc[1][0]), 3))
def load(p):
    x, sr = sf.read(p, always_2d=True); return x.mean(1), sr
def K1(y, sr):
    import librosa
    y22 = librosa.resample(y, orig_sr=sr, target_sr=22050); h = librosa.effects.harmonic(y22)
    ch = librosa.feature.chroma_cqt(y=h, sr=22050, hop_length=512).mean(1); return best_key(ch, KK_MAJ, KK_MIN), ch
def pc_hist(y, sr, fmin, fmax, nfft=8192):
    f, t, Z = signal.stft(y, sr, nperseg=nfft, noverlap=nfft*3//4); M = np.abs(Z); h = np.zeros(12)
    band = (f >= fmin) & (f <= fmax); fb = f[band]; Mb = M[band]
    for j in range(Mb.shape[1]):
        col = Mb[:, j]; pk, _ = signal.find_peaks(col, height=col.max()*0.05 if col.max() > 0 else 1)
        if len(pk) == 0: continue
        pc = np.round(12*np.log2(fb[pk]/440.0)+69).astype(int) % 12; np.add.at(h, pc, col[pk])
    return h/(h.sum()+1e-12)
def K2(y, sr):
    h = pc_hist(y, sr, 50, 2000); return best_key(h, TP_MAJ, TP_MIN), h
def K3(y, sr, fullh):
    b = pc_hist(y, sr, 30, 250); ton = int(np.argmax(b)); maj3 = fullh[(ton+4) % 12]; min3 = fullh[(ton+3) % 12]
    return dict(tonic=NAMES[ton], mode='major' if maj3 > min3 else 'minor', maj3=round(float(maj3), 4), min3=round(float(min3), 4))
def K4(y, sr):
    import librosa
    y22 = librosa.resample(y, orig_sr=sr, target_sr=22050); h = librosa.effects.harmonic(y22)
    C = np.abs(librosa.cqt(h, sr=22050, hop_length=512, fmin=librosa.note_to_hz('C1'), n_bins=36, bins_per_octave=12))   # C1..B3 = bass
    bass = (C/(C.max(0, keepdims=True)+1e-9)).reshape(3, 12, -1).sum(0).mean(1); ton = int(np.argmax(np.roll(bass, -0)))
    full = librosa.feature.chroma_cqt(y=h, sr=22050, hop_length=512).mean(1)
    return dict(tonic=NAMES[ton], mode='major' if full[(ton+4) % 12] > full[(ton+3) % 12] else 'minor')
def fold(b):
    if b is None: return None
    while b >= 130: b /= 2
    while b < 60: b *= 2
    return round(b, 2)
def onset_fn(y, sr, hop_s=0.01):
    nper = 2048; hop = int(sr*hop_s); f, t, Z = signal.stft(y, sr, nperseg=nper, noverlap=nper-hop); P = np.abs(Z)**2
    edges = [0, 100, 200, 400, 800, 1600, 3200, 6400, 22050]; E = np.stack([np.log10(P[(f >= a) & (f < b)].sum(0)+1e-10) for a, b in zip(edges[:-1], edges[1:])])
    o = np.maximum(np.diff(E, axis=1), 0).sum(0); o = o-signal.medfilt(o, 51); return np.maximum(o, 0), 1/hop_s
def T1(y, sr):
    import librosa
    y22 = librosa.resample(y, orig_sr=sr, target_sr=22050); p = librosa.effects.percussive(y22)
    oe = librosa.onset.onset_strength(y=p, sr=22050, hop_length=256); _, bf = librosa.beat.beat_track(onset_envelope=oe, sr=22050, hop_length=256)
    bt = librosa.frames_to_time(bf, sr=22050, hop_length=256); ibi = np.diff(bt)
    return round(float(60/np.median(ibi)), 2) if len(ibi) > 2 else None
def T2(o, fr):
    W = int(8*fr); H = int(1*fr); bpms = np.arange(50, 200.01, 0.1); n = np.arange(W); acc = np.zeros(len(bpms))
    basis = np.exp(-2j*np.pi*np.outer(bpms/60/fr, n))*np.hanning(W)
    for s in range(0, len(o)-W, H): acc += np.abs(basis@(o[s:s+W]-o[s:s+W].mean()))
    k = int(np.argmax(acc))
    if 0 < k < len(acc)-1: a, b, c = acc[k-1], acc[k], acc[k+1]; d = 0.5*(a-c)/(a-2*b+c)
    else: d = 0
    return round(float(bpms[k]+d*0.1), 2)
def T3(o, fr):
    ac = np.correlate(o-o.mean(), o-o.mean(), 'full')[len(o)-1:]; ac /= ac[0]
    best = None
    for bpm in np.arange(50, 200.01, 0.1):
        L = 60/bpm*fr; s = sum(np.interp(k*L, np.arange(len(ac)), ac) for k in range(1, 5))
        if best is None or s > best[0]: best = (s, bpm)
    return round(float(best[1]), 2)
def loop_from_sim(sim, lags):
    mx = sim.max(); pk, _ = signal.find_peaks(sim)
    cand = [p for p in pk if sim[p] >= 0.95*mx]
    if not cand: p = int(np.argmax(sim))
    else: p = cand[0]
    d = 0
    if 0 < p < len(sim)-1: a, b, c = sim[p-1], sim[p], sim[p+1]; d = 0.5*(a-c)/(a-2*b+c) if (a-2*b+c) != 0 else 0
    return round(float(lags[p]+d*(lags[1]-lags[0])), 3), round(float(sim[p]), 3)
def lagsim(F, fr, lo=2.0, hi=25.0):
    F = F-F.mean(1, keepdims=True); F = F/(np.linalg.norm(F, axis=0, keepdims=True)+1e-9); n = F.shape[1]
    lags = np.arange(int(lo*fr), min(int(hi*fr), n-int(4*fr))); sim = np.array([(F[:, :n-l]*F[:, l:]).sum(0).mean() for l in lags])
    return sim, lags/fr
def L1(y, sr):
    import librosa
    y22 = librosa.resample(y, orig_sr=sr, target_sr=22050); hop = int(22050*0.05)
    C = librosa.feature.chroma_stft(y=y22, sr=22050, hop_length=hop, n_fft=4096); sim, lags = lagsim(C, 22050/hop); return loop_from_sim(sim, lags)
def L2(y, sr):
    hop = int(sr*0.05); nper = 4096; f, t, Z = signal.stft(y, sr, nperseg=nper, noverlap=nper-hop); P = np.abs(Z)**2
    mel = lambda x: 2595*np.log10(1+x/700); edges = 700*(10**(np.linspace(mel(40), mel(8000), 42)/2595)-1)
    E = np.stack([P[(f >= a) & (f < b)].sum(0) for a, b in zip(edges[:-1], edges[1:])]); E = np.log10(E+1e-10); E = E-signal.medfilt(E.mean(0), 1)
    sim, lags = lagsim(E, sr/hop); return loop_from_sim(sim, lags), float(np.median(sim))
def L3(y, sr):
    """third loop method (own code): pitch-class energy per 0.05 s frame from a 4096-point STFT, 55-2000 Hz, log-compressed; same lag rule."""
    hop = int(sr*0.05); nper = 4096; f, t, Z = signal.stft(y, sr, nperseg=nper, noverlap=nper-hop); P = np.abs(Z)**2
    band = (f >= 55) & (f <= 2000); pc = np.round(12*np.log2(f[band]/440.0)+69).astype(int) % 12
    C = np.zeros((12, P.shape[1]))
    for q in range(12): C[q] = P[band][pc == q].sum(0)
    C = np.log10(C+1e-10); C = C-C.mean(0, keepdims=True); sim, lags = lagsim(C, sr/hop); return loop_from_sim(sim, lags)
def run(p):
    y, sr = load(p); r = {}
    k1, _ = K1(y, sr); k2, h2 = K2(y, sr); k3 = K3(y, sr, h2); r.update(K1=k1, K2=k2, K3=k3, K4=K4(y, sr))
    o, fr = onset_fn(y, sr); r.update(T1_raw=T1(y, sr), T2_raw=T2(o, fr), T3_raw=T3(o, fr)); r.update(T1=fold(r['T1_raw']), T2=fold(r['T2_raw']), T3=fold(r['T3_raw']))
    l1 = L1(y, sr); l2, med = L2(y, sr); l3 = L3(y, sr); r.update(L1=l1[0], L1_sim=l1[1], L2=l2[0], L2_sim=l2[1], L2_median_sim=round(med, 3), L3=l3[0], L3_sim=l3[1]); return r
if __name__ == '__main__':
    r = run(sys.argv[1]); r['file'] = sys.argv[1]; json.dump(r, open(sys.argv[2], 'w'), indent=1); print(json.dumps(r))
