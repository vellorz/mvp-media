#!/usr/bin/env python3
"""au_sfx.py NONVOCAL.wav EFFECTS.wav OUT.json [--loop P]
S1: loop-model residual on the nonvocal stem (40-band log-mel, 10 ms hop).
S2: spectral-flux onsets on the bandit effects stem (5 ms hop) with a level gate.
Class (impact / whoosh / pop / tone / other) per event from the excess (event minus local bed) spectrum and envelope of the nonvocal stem.
Definitions: new-analysis-3/audio/PREREG_audio_v4.md s3."""
import sys, json, numpy as np, soundfile as sf, warnings; warnings.filterwarnings('ignore')
from scipy import signal, ndimage
FPS = 30.0
def mono(p):
    x, sr = sf.read(p, always_2d=True); return x.mean(1), sr
def melbank(f, n=40, lo=40, hi=16000):
    mel = lambda x: 2595*np.log10(1+x/700); e = 700*(10**(np.linspace(mel(lo), mel(hi), n+2)/2595)-1); W = np.zeros((n, len(f)))
    for i in range(n):
        a, c, b = e[i], e[i+1], e[i+2]; W[i] = np.clip(np.minimum((f-a)/(c-a), (b-f)/(b-c)), 0, None)
    return W
def loop_period(y, sr):
    sys.path.insert(0, '/root/work/tools4'); import au_keytempo as K
    (P, s), med = K.L2(y, sr); return P, s
def S1(y, sr, P, Psim):
    hop = int(sr*0.01); nper = 2048; f, t, Z = signal.stft(y, sr, nperseg=nper, noverlap=nper-hop, boundary=None)
    Pw = np.abs(Z)**2; Mb = melbank(f)@Pw+1e-12; X = 10*np.log10(Mb); n = X.shape[1]; dt = hop/sr; t0 = nper/2/sr
    use_loop = Psim >= 0.8 and P*4 < n*dt
    if use_loop:
        L = int(round(P/dt)); stack = []
        for k in range(-6, 7):
            if k == 0: continue
            sh = np.full_like(X, np.nan); a = k*L
            if a > 0: sh[:, :n-a] = X[:, a:]
            elif a < 0: sh[:, -a:] = X[:, :n+a]
            else: continue
            stack.append(sh)
        S = np.stack(stack); cnt = np.isfinite(S).sum(0); M = np.nanmedian(S, 0)
        tm = ndimage.median_filter(X, size=(1, 301), mode='nearest'); M = np.where(cnt >= 2, M, tm)
        g = np.median(X-M, 0); g = ndimage.median_filter(g, size=101, mode='nearest'); M = M+g[None, :]
    else:
        M = ndimage.median_filter(X, size=(1, 301), mode='nearest')
    num = (10**(X/10)).sum(0); den = (10**(M/10)).sum(0); w = 5
    R = 10*np.log10(np.convolve(num, np.ones(w)/w, 'same')/np.convolve(den, np.ones(w)/w, 'same'))
    lab, k = ndimage.label(R >= 6); ev = []
    exl = np.maximum(np.convolve(num, np.ones(w)/w, 'same')-np.convolve(den, np.ones(w)/w, 'same'), 0)   # linear excess power
    for r in range(1, k+1):
        ii = np.where(lab == r)[0]; pk = ii[int(np.argmax(R[ii]))]; o = ii[0]
        lim = max(o-30, 0)
        while o > lim and exl[o-1] >= 0.1*exl[pk]: o -= 1          # back to 10 % of the peak excess (<= 300 ms)
        ev.append(dict(t=round(float(o*dt+t0), 3), peak_excess_db=round(float(R[pk]), 1)))
    out = []
    for e in ev:
        if out and e['t']-out[-1]['t'] < 0.3:
            out[-1]['peak_excess_db'] = max(out[-1]['peak_excess_db'], e['peak_excess_db']); continue
        out.append(e)
    return out, dict(use_loop=bool(use_loop), P=P, Psim=Psim)
K2MAD, K2GATE = 6, 8   # set on k1, k2 (dev)
def S2(y, sr):
    hop = int(sr*0.005); nper = 1024; f, t, Z = signal.stft(y, sr, nperseg=nper, noverlap=nper-hop, boundary=None); A = np.log10(np.abs(Z)+1e-6)
    fl = np.maximum(np.diff(A, axis=1), 0).sum(0); fl = np.concatenate([[0], fl]); dt = hop/sr; t0 = nper/2/sr
    W = int(1/dt); med = ndimage.median_filter(fl, size=2*W+1, mode='nearest'); mad = ndimage.median_filter(np.abs(fl-med), size=2*W+1, mode='nearest')+1e-9
    pk, _ = signal.find_peaks(fl, height=med+K2MAD*mad, distance=int(0.3/dt))
    p = np.abs(Z)**2; pw = p.sum(0)+1e-14; w = int(0.1/dt); c = np.concatenate([[0], np.cumsum(pw)]); L100 = 10*np.log10((c[w:]-c[:-w])/w)
    Lb = ndimage.median_filter(L100, size=int(2/dt)+1, mode='nearest'); out = []
    for q in pk:
        if q >= len(L100): continue
        lo = max(q-int(0.05/dt), 0); hi = min(q+int(0.1/dt), len(L100)-1)
        if L100[lo:hi+1].max() >= Lb[min(q, len(Lb)-1)]+K2GATE: out.append(dict(t=round(float(q*dt+t0), 3)))
    return out
def classify(y, sr, t):
    """features of the excess spectrum: 0-300 ms after onset vs the 1 s before it"""
    i0 = int(t*sr); pre = y[max(i0-sr, 0):max(i0-int(0.02*sr), 1)]; nper = 2048
    def spec(x):
        if len(x) < nper: x = np.pad(x, (0, nper-len(x)))
        f, _, Z = signal.stft(x, sr, nperseg=nper, noverlap=nper*3//4, boundary=None); return f, np.abs(Z)**2
    f, Pb = spec(pre); base = np.median(Pb, 1)
    # envelope: 5 ms frames, excess over the bed level, duration until it falls 10 dB under its peak (within 1 s)
    h = int(sr*0.005); seg = y[i0:i0+sr]; nfr = len(seg)//h
    if nfr < 4: return dict(cls='other')
    e = 10*np.log10((seg[:nfr*h].reshape(nfr, h)**2).mean(1)+1e-14); bl = 10*np.log10(np.mean(pre**2)+1e-14) if len(pre) else -120
    ex = 10*np.log10(np.maximum(10**(e/10)-10**(bl/10), 1e-14)); pkk = int(np.argmax(ex[:int(0.4/0.005)])); j = pkk
    while j < nfr-1 and ex[j] > ex[pkk]-10: j += 1
    dur = (j)*5.0; rise = pkk*5.0
    f, Pe = spec(y[i0:i0+int(max(min(dur, 300), 30)*sr/1000)]); exs = np.clip(Pe.mean(1)-base, 0, None)+1e-14
    band = (f > 60) & (f < 12000); s = exs[band]; fb = f[band]
    cen = float((s*fb).sum()/s.sum()); flat = float(np.exp(np.mean(np.log(s)))/np.mean(s))
    peak_share = float(np.sort(s)[-3:].sum()/s.sum())
    return dict(dur_ms=dur, rise_ms=rise, centroid_hz=round(cen), flatness=round(flat, 4), peak_share=round(peak_share, 3))
TH = dict(tone_peak_share=0.35, tone_dur_ms=80, pop_dur_ms=90, pop_cen_hz=1800, whoosh_dur_ms=250, whoosh_rise_ms=60, impact_cen_hz=1800)   # set on k1, k2 (dev) only
def label(c):
    if 'dur_ms' not in c: return 'other'
    if c['dur_ms'] < TH['pop_dur_ms'] and c['centroid_hz'] >= TH['pop_cen_hz']: return 'pop'
    if c['peak_share'] >= TH['tone_peak_share'] and c['dur_ms'] >= TH['tone_dur_ms']: return 'tone'
    if c['dur_ms'] >= TH['whoosh_dur_ms'] or c['rise_ms'] >= TH['whoosh_rise_ms']: return 'whoosh'
    if c['centroid_hz'] < TH['impact_cen_hz']: return 'impact'
    return 'other'
def run(nv, fx, P=None):
    y, sr = mono(nv); Psim = 1.0
    if P is None: P, Psim = loop_period(y, sr)
    e1, info = S1(y, sr, P, Psim); yf, srf = mono(fx); e2 = S2(yf, srf)
    for lst in (e1, e2):
        for e in lst:
            c = classify(y, sr, e['t']); e.update(c); e['class'] = label(c); e['frame'] = int(np.floor(e['t']*FPS))+1
    return dict(S1=e1, S2=e2, info=info)
if __name__ == '__main__':
    P = float(sys.argv[sys.argv.index('--loop')+1]) if '--loop' in sys.argv else None
    r = run(sys.argv[1], sys.argv[2], P); json.dump(r, open(sys.argv[3], 'w'), indent=1); print(sys.argv[3], len(r['S1']), len(r['S2']), r['info'])
