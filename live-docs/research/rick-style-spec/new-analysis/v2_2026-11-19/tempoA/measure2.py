#!/usr/bin/env python
"""measure2.py <wav> --json out.json : loop period -> loop-commensurate tempo; key from frozen tool. See method2.md"""
import argparse, json, os, sys
import numpy as np, scipy.signal as ss
from scipy.ndimage import median_filter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import measure_frozen as F

NS = [4, 6, 8, 12, 16, 24, 32, 48]
LSR, LHOP = 22050, 441

def loop_curve(x):
    import librosa
    S = np.abs(librosa.stft(x, n_fft=2048, hop_length=LHOP, center=True)) ** 2
    M = librosa.filters.mel(sr=LSR, n_fft=2048, n_mels=64, fmin=40, fmax=10000)
    P = M @ S
    L = np.log1p(1e3 * P / (P.max() + 1e-12))
    L = L - L.mean(1, keepdims=True)
    L = L / (np.linalg.norm(L, axis=0, keepdims=True) + 1e-9)
    n = L.shape[1]; nf = 1 << (2 * n - 1).bit_length()
    Fh = np.fft.rfft(L, nf, axis=1)
    cc = np.fft.irfft(Fh * np.conj(Fh), nf, axis=1)[:, :n].sum(0)
    maxlag = int(27 * LSR / LHOP)
    s = cc[:maxlag] / np.arange(n, n - maxlag, -1)
    trend = median_filter(s, size=301, mode='reflect')
    return s - trend

def loop_analysis(d):
    dt = LHOP / LSR
    lo, hi = int(2 / dt), int(26 / dt)
    seg = d[lo:hi + 1]
    idx, _ = ss.find_peaks(seg, distance=int(0.5 / dt))
    med = float(np.median(np.abs(seg)))
    if len(idx) == 0:
        return {'loop_class': 'no loop', 'peak_strength': 0.0}
    def lag(i):
        j = i + lo; a, b, c = d[j - 1], d[j], d[j + 1]; den = a - 2 * b + c
        return (j + (0.5 * (a - c) / den if den < 0 else 0)) * dt
    hts = seg[idx]; ih = int(np.argmax(hts)); H = hts[ih]; Lh = lag(idx[ih])
    strength = float(H / (med + 1e-12))
    out = {'highest_peak_lag_s': round(Lh, 3), 'peak_strength': round(strength, 2),
           'peaks_top': [(round(lag(i), 3), round(float(seg[i] / H), 3)) for i in idx[np.argsort(-hts)[:8]]]}
    if strength < 3:
        out['loop_class'] = 'no loop'; return out
    P0 = None
    for i in idx[np.argsort(idx)]:
        if seg[i] >= 0.6 * H:
            l = lag(i); k = round(Lh / l)
            if k >= 1 and abs(Lh / (k * l) - 1) <= 0.01:
                P0 = l; break
    out['P0_s'] = round(P0, 3); out['loop_class'] = 'loop'
    return out

def measure(wav, name=None, cache=os.path.join(HERE, 'cache')):
    if name is None:
        p = os.path.abspath(wav); name = os.path.splitext(os.path.basename(p))[0]
        if name == 'original': name = os.path.basename(os.path.dirname(os.path.dirname(p)))
    st = F.separate(wav, name, cache)
    L = {k: F.load_mono(st[k], LSR) for k in ('drums', 'bass', 'other')}
    n = min(len(v) for v in L.values())
    mix = L['drums'][:n] + L['bass'][:n] + L['other'][:n]
    r = {'file': os.path.basename(wav)}
    lp = loop_analysis(loop_curve(mix)); r.update(lp)
    dr, ba = F.load_mono(st['drums'], F.ENV_SR), F.load_mono(st['bass'], F.ENV_SR)
    m = min(len(dr), len(ba)); dr, ba = dr[:m], ba[:m]
    env = F.onset_env(dr + ba)
    sA, sB = F.acf_comb(env), F.dft_comb(env)
    Tfb = F.refine(np.sqrt(F.norm(sA) * F.norm(sB)), F.GRID, int(np.argmax(np.sqrt(F.norm(sA) * F.norm(sB)))))
    T = Tfb
    if r['loop_class'] == 'loop':
        P0 = r['P0_s']
        cands = [(n_, n_ * 60 / P0) for n_ in NS if 60 <= n_ * 60 / P0 <= 180]
        r['candidate_scores'] = []
        if cands:
            g = np.array([c[1] for c in cands])
            cA, cB = F.acf_comb(env, g), F.dft_comb(env, g)
            def nn(c, full): med = np.median(full); return np.maximum(c - med, 0) / (full.max() - med + 1e-12)
            sc = np.sqrt(nn(cA, sA) * nn(cB, sB))
            order = np.argsort(-sc); b = order[0]
            r['candidate_scores'] = [{'n_beats': cands[i][0], 'bpm': round(cands[i][1], 2), 'score': round(float(sc[i]), 4),
                                      'rel': round(float(sc[i] / (sc[b] + 1e-12)), 3)} for i in order]
            T = cands[b][1]; r['n_beats'] = cands[b][0]; r['tempo_bpm'] = round(float(T), 2)
            amb = [i for i in order[1:] if sc[i] >= 0.85 * sc[b] and not any(abs(cands[i][1] / T - q) <= 0.01 * q for q in (2, 0.5))]
            if sc[b] <= 0: r['tempo_class'] = 'no loop'
            elif amb:
                r['tempo_class'] = 'ambiguous pulse'
                r['pair'] = sorted([round(T, 2), round(cands[amb[0]][1], 2)])
            else: r['tempo_class'] = 'tempo'
        else:
            r['tempo_class'] = 'no loop'; r['note'] = 'no candidate tempo in 60-180'
    else:
        r['tempo_class'] = 'no loop'
    r['fallback_onset_comb_bpm'] = round(float(Tfb), 2)
    k = F.key_analysis(F.load_mono(st['bass'], 22050)[:n], F.load_mono(st['other'], 22050)[:n], env, float(T))
    r.update({kk: k[kk] for kk in ('key_signature', 'tonic', 'mode', 'signature_margin', 'vote_total', 'votes', 'evidence')})
    return r

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('wav'); ap.add_argument('--json', required=True)
    ap.add_argument('--name'); a = ap.parse_args()
    r = measure(a.wav, a.name); json.dump(r, open(a.json, 'w'), indent=1)
    print(json.dumps({k: r.get(k) for k in ('file', 'loop_class', 'P0_s', 'highest_peak_lag_s', 'peak_strength', 'tempo_class', 'tempo_bpm', 'n_beats', 'key_signature', 'tonic', 'mode')}))
