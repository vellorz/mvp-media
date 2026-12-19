#!/usr/bin/env python3
"""measure2b.py <audio|mp4> --json out.json : method 2 (loop period -> loop-commensurate tempo; key from open-unmix bass+other)."""
import argparse, json, os, sys, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, scipy.signal as ss, scipy.ndimage as nd, librosa
import measure_frozen as m1
SR = m1.SR
HOPL = 1102          # 25 ms
NFFT = 2048

# method 2b loop feature: weighted sum of per-band normalised lag curves (300-3400 Hz excluded)
LBANDS = [('A', 40, 200, False, 1.0), ('D', 6000, 16000, True, 0.15)]   # weights chosen by grid on the 18 known files (see method2b.md)
def _band_curve(X, fps):
    X = X - nd.uniform_filter1d(X, int(10*fps), axis=1, mode='nearest')
    X = X / (X.std(1, keepdims=True)+1e-9)
    nrm = np.linalg.norm(X, axis=0); ok = nrm > 1e-3*np.median(nrm)
    Xn = X/(nrm+1e-9)*ok
    n = Xn.shape[1]; maxlag = int(28*fps); c = np.zeros(maxlag)
    for L in range(maxlag):
        c[L] = (Xn[:, :n-L]*Xn[:, L:]).sum()/max(1, (ok[:n-L] & ok[L:]).sum())
    d = c - nd.median_filter(c, size=int(6*fps)|1, mode='nearest')
    lo, hi = int(2*fps), int(26*fps)
    return d/(np.median(np.abs(d[lo:hi]))+1e-12)

def loop_period(x):
    S = np.abs(librosa.stft(x, n_fft=NFFT, hop_length=HOPL))
    f = np.fft.rfftfreq(NFFT, 1/SR); fps = SR/HOPL
    mh, mp = m1.hpss(S, 17, 17); Sp = S*mp
    d = 0
    for nm, lo_, hi_, perc, w in LBANDS:
        sel = (f >= lo_) & (f <= hi_)
        M_ = (Sp if perc else S)[sel]
        d = d + w*_band_curve(np.log1p(1000*M_/(S.max()+1e-9)), fps)
    lo, hi = int(2*fps), int(26*fps)
    med = float(np.median(np.abs(d[lo:hi])))
    pk, _ = ss.find_peaks(d[lo:hi], distance=int(0.3*fps)); pk = pk + lo
    P = []
    for p in pk:
        a, b, cc = d[p-1], d[p], d[p+1]; den = a-2*b+cc
        off = 0.5*(a-cc)/den if den != 0 else 0.0
        P.append(((p+off)/fps, float(b)))
    if not P: return None, None, 0.0, med, []
    LH, H = max(P, key=lambda r: r[1])
    strength = H/(med+1e-12)
    P0 = None
    for lag, h in sorted(P):
        if h >= 0.6*H:
            r = LH/lag
            if round(r) >= 1 and abs(r/round(r)-1) < 0.01: P0 = lag; break
    return P0, LH, strength, med, P[:10]

def is_octave(a, b):
    r = a/b
    return any(abs(r/k-1) < 0.01 for k in (0.25, 0.5, 1, 2, 4))

def tempo_from_loop(x, P0):
    env = m1.onset_envelopes(x); e = m1.comp_env(env)
    es = nd.gaussian_filter1d(e, 1.5); base = float(es.mean())
    cands = [(n, n*60.0/P0) for n in (4, 6, 8, 12, 16, 24, 32, 48) if 60 <= n*60.0/P0 <= 180]
    if not cands: return 'loop found, no pulse', None, None, None, [], 'no candidate in 60-180'
    sc = []
    for n, T in cands:
        v = m1.comb_curve(e, np.array([T]), nphase=48)[0]
        sc.append(max(0.0, float(v)-base))
    best = max(sc)
    table = [{'n': n, 'bpm': round(T, 2), 'score': round(s, 4), 'rel': round(s/best, 3) if best > 0 else 0} for (n, T), s in zip(cands, sc)]
    if best <= 0: return 'loop found, no pulse', None, None, None, table, ''
    i = int(np.argmax(sc)); n, T = cands[i]
    amb = [(nn, TT) for (nn, TT), s in zip(cands, sc) if s >= 0.85*best and not is_octave(TT, T)]
    if amb:
        pair = sorted([round(T, 2)] + [round(TT, 2) for _, TT in amb])
        return 'ambiguous pulse', round(T, 2), pair, n, table, ''
    return 'tempo', round(T, 2), None, n, table, ''

_sep = None
def separate_bass_other(path, cache):
    if os.path.exists(cache):
        from scipy.io import wavfile
        return wavfile.read(cache)[1].astype(np.float32)/32768
    import torch
    from openunmix import utils
    global _sep
    torch.set_num_threads(2)
    if _sep is None:
        _sep = utils.load_separator('umxl', targets=['vocals', 'drums', 'bass', 'other'], residual=False, niter=1, pretrained=True, device='cpu')
        _sep.eval()
    x = m1.load(path)
    t = torch.tensor(np.stack([x, x]))[None]
    with torch.no_grad(): y = _sep(t)          # (1, targets, ch, T)
    names = ['vocals', 'drums', 'bass', 'other']
    mix = (y[0, 2] + y[0, 3]).mean(0).numpy()
    from scipy.io import wavfile
    os.makedirs(os.path.dirname(cache), exist_ok=True)
    wavfile.write(cache, SR, (np.clip(mix, -1, 1)*32767).astype(np.int16))
    return mix.astype(np.float32)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('audio'); ap.add_argument('--json', required=True)
    ap.add_argument('--stems', default='/root/work/v2/tempoB/stems2')
    a = ap.parse_args()
    name = os.path.splitext(os.path.basename(a.audio))[0]
    x = m1.load(a.audio)
    res = {'file': os.path.basename(a.audio), 'duration_s': round(len(x)/SR, 2)}
    P0, LH, strength, med, peaks = loop_period(x)
    res.update({'peak_strength': round(float(strength), 2), 'highest_peak_lag_s': None if LH is None else round(float(LH), 3),
                'median_abs_level': med, 'top_peaks_lag_height': [(round(a_, 3), round(b_, 4)) for a_, b_ in peaks]})
    if P0 is None or strength < 3:
        res.update({'loop_class': 'no loop', 'P0_s': None if P0 is None else round(float(P0), 3), 'n_beats': None, 'tempo_class': 'no loop', 'tempo_bpm': None, 'pair': None, 'candidate_scores': []})
    else:
        cls, T, pair, n, table, note = tempo_from_loop(x, P0)
        res.update({'loop_class': 'loop', 'P0_s': round(float(P0), 3), 'n_beats': n, 'tempo_class': cls, 'tempo_bpm': T, 'pair': pair, 'candidate_scores': table})
    xk = separate_bass_other(a.audio, f'{a.stems}/{name}_bass_other.wav')
    xh, full, bass, hopc, tuning = m1.key_analysis(xk)
    s, tonic, mode, info = decide_key(full, bass, hopc, LH)
    res.update({'key_signature': m1.sig_name(s), 'tonic': m1.NOTES[tonic], 'mode': mode, 'key_info': info})
    json.dump(res, open(a.json, 'w'), indent=1)
    print(res['file'], res['loop_class'], res['P0_s'], res['tempo_class'], res['tempo_bpm'], res['pair'], res['key_signature'], res['tonic'], res['mode'])

def decide_key(full, bass, hopc, LH):
    """Signature as method 1. Tonic: REDESIGNED ONCE on the 18 known files. Method-1 'first sustained root' failed when
    narration hid the first chord. New: fold the bass chroma modulo the loop length LH (highest-peak lag) and take the
    in-scale root at loop phase 0.1-0.6 s (the chord that opens each loop repetition, wherever the narration sits),
    plus the duration share of sustained roots, equal weights 1.0 / 1.0. No loop -> method-1 rule (first sustained root)."""
    s, tonic, mode, info = m1.decide_key(full, bass, hopc)
    if LH is None: return s, tonic, mode, info
    fps = SR/hopc
    scale = set(((s+m1.MAJ) % 12).tolist())
    b = bass/(bass.sum(0, keepdims=True)+1e-9)
    be = bass.sum(0); w = (be > 0.1*np.percentile(be, 95))
    t = np.arange(bass.shape[1])/fps
    ph = np.mod(t, LH)
    sel = (ph >= 0.1) & (ph <= 0.6) & w
    if sel.sum() < 3: return s, tonic, mode, info
    fold = b[:, sel].mean(1)
    cand_pc = [pc for pc in np.argsort(fold)[::-1] if pc in scale]
    root0 = int(cand_pc[0])
    cand = {'major': s, 'minor': (s+9) % 12}
    dur = info['sustained_root_duration_share']
    ev = {md: float((1.0 if root0 == tt else 0.0) + dur.get(m1.NOTES[tt], 0.0)) for md, tt in cand.items()}
    mode = 'major' if ev['major'] > ev['minor'] else 'minor'
    info = dict(info); info.update({'loop_fold_root': m1.NOTES[root0], 'fold_pc_weights': {m1.NOTES[i]: round(float(fold[i]), 3) for i in range(12)}, 'tonic_evidence': ev, 'tonic_rule': 'fold-start root (loop phase 0.1-0.6 s) + duration share'})
    return s, cand[mode], mode, info

if __name__ == '__main__':
    main()
