#!/usr/bin/env python3
"""measure.py <audio|mp4> --json out.json   TEMPO + KEY measurer B (classic DSP, no source separation)."""
import argparse, json, subprocess, sys, os, tempfile
import numpy as np, scipy.signal as ss, scipy.ndimage as nd
from scipy.io import wavfile
import librosa

SR = 44100
HOP = 220            # 5.0 ms
NFFT = 2048
NOTES = ['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
FLAT = ['C','Db','D','Eb','E','F','F#','G','Ab','A','Bb','B']

def load(path):
    tmp = tempfile.mktemp(suffix='.wav')
    subprocess.run(['ffmpeg','-v','error','-y','-i',path,'-vn','-ac','1','-ar',str(SR),tmp],check=True)
    sr, x = wavfile.read(tmp); os.remove(tmp)
    x = x.astype(np.float32)
    if x.dtype != np.float32 or np.abs(x).max() > 2: x /= 32768.0
    return x

def hpss(S, kh=31, kp=31):
    """median filter HPSS on magnitude, soft (Wiener p=2) masks. S: (freq,time)"""
    H = nd.median_filter(S, size=(1, kh), mode='reflect')
    P = nd.median_filter(S, size=(kp, 1), mode='reflect')
    eps = 1e-10
    mh = H**2 / (H**2 + P**2 + eps)
    return mh, 1 - mh

# ---------------- TEMPO ----------------
def onset_envelopes(x):
    S = np.abs(librosa.stft(x, n_fft=NFFT, hop_length=HOP, window='hann'))
    f = np.fft.rfftfreq(NFFT, 1/SR)
    # HPSS on a coarser-time copy would be cheaper; here kernel in 5 ms frames: 'harmonic' ~ 0.15 s, percussive 31 bins ~ 1.3 kHz
    mh, mp = hpss(S, kh=31, kp=31)
    P = S * mp
    def band_flux(M, lo, hi):
        sel = (f >= lo) & (f < hi)
        B = np.log1p(1000 * M[sel] / (M.max()+1e-9))
        d = np.diff(B, axis=1, prepend=B[:, :1])
        d = np.maximum(d, 0).sum(0)
        return d
    # NOTE: low band uses unsplit-or-split? use percussive part for hi band, and full spectrum (kick tonal) for low band
    env = {}
    env['low_P']  = band_flux(P, 30, 200)
    env['low_S']  = band_flux(S, 30, 200)
    env['high_P'] = band_flux(P, 6000, 16000)
    env['speech_P'] = band_flux(P, 300, 3400)
    env['mid_P']  = band_flux(P, 200, 6000)      # includes speech band: used only for the speech test
    env['upper_P'] = band_flux(P, 3400, 6000)    # above the speech band
    env['all_P']  = band_flux(P, 30, 16000)
    return env

def norm_env(e):
    e = e - nd.uniform_filter1d(e, 200)   # remove 1 s local mean
    e = np.maximum(e, 0)
    e = e / (np.percentile(e, 99) + 1e-9)
    return np.minimum(e, 3)

def comp_env(env, speech=False):
    """low + high (speech band excluded unless speech=True)."""
    z = [0.5*(norm_env(env['low_P']) + norm_env(env['low_S'])), norm_env(env['upper_P']), norm_env(env['high_P'])]
    if speech: z.append(norm_env(env['speech_P']))
    return sum(z)

FPS = SR / HOP
def acf_curve(e, bpms):
    e = e - e.mean()
    n = len(e); nf = 1 << (2*n-1).bit_length()
    F = np.fft.rfft(e, nf); ac = np.fft.irfft(np.abs(F)**2, nf)[:n]
    ac /= ac[0] + 1e-12
    ac *= (1 - np.arange(n)/n)**-1 * 0 + 1  # raw (biased) acf
    lag = 60.0 * FPS / bpms
    # linear interpolation of acf at fractional lags
    out = np.interp(lag, np.arange(n), ac)
    # harmonic reinforcement: lag, 2 lag, 3 lag, 4 lag
    tot = np.zeros_like(bpms)
    for k, w in [(1,1.0),(2,0.7),(3,0.5),(4,0.35)]:
        tot += w * np.interp(k*lag, np.arange(n), ac)
    return tot / 2.55, out

def comb_curve(e, bpms, nphase=24):
    """pulse-train (fold) score: for each BPM, mean of envelope smoothed at beat positions, max over phase,
    minus mean of off-beat positions (contrast). Sub-bin: continuous period via linear interpolation."""
    es = nd.gaussian_filter1d(e, 1.5)   # 7.5 ms
    n = len(es); t = np.arange(n)
    out = np.zeros(len(bpms))
    for i, b in enumerate(bpms):
        P = 60.0 * FPS / b
        k = np.arange(int(n // P) - 1)
        best = -1
        for ph in np.linspace(0, P, nphase, endpoint=False):
            pos = ph + k * P
            v = np.interp(pos, t, es).mean()
            if v > best: best = v
        out[i] = best
    return out

def peaks_interp(x, bpms, thr=0.0):
    pk, _ = ss.find_peaks(x)
    res = []
    for p in pk:
        if p == 0 or p == len(x)-1: continue
        a, b, c = x[p-1], x[p], x[p+1]
        d = a - 2*b + c
        off = 0.5*(a - c)/d if d != 0 else 0
        step = bpms[1]-bpms[0]
        res.append((bpms[p] + off*step, b))
    return sorted(res, key=lambda r: -r[1])

def estimate_T(e, lo=60, hi=180, step=0.1):
    bpms = np.arange(lo, hi+step, step)
    acf_h, acf_raw = acf_curve(e, bpms)
    comb = comb_curve(e, bpms)
    # comb: remove trend (mean level) then normalise
    combn = comb - np.median(comb); combn = combn / (combn.max()+1e-12)
    acfn = acf_h / (acf_h.max()+1e-12)
    return bpms, acfn, combn

def tempo_analysis(env):
    e = comp_env(env)
    bpms, acfn, combn = estimate_T(e)
    pa = peaks_interp(acfn, bpms); pc = peaks_interp(combn, bpms)
    # combined score: geometric-ish mean on agreeing locations
    comb2 = np.sqrt(np.clip(acfn,0,None) * np.clip(combn,0,None))
    pj = peaks_interp(comb2, bpms)
    raw_top = pj[0][0]
    # METRICAL-GRID RULE: a candidate T explains candidate c when c's beat period is an integer number (1..12) of T's
    # sixteenth-note periods (T/4 grid) within 1.5 %; 3:2, 4:3, 5:4 style relations are explained one way only
    # (e.g. 74.7 lies on the sixteenth grid of 112, but 112 does not lie on that of 74.7). Pick the candidate with best
    # strength * (1 + sum of strengths of the candidates it explains).
    top = [(b, s_/pj[0][1]) for b, s_ in pj if s_ >= 0.6*pj[0][1]]
    def explains(Tb, cb):
        u = 15.0 / Tb            # sixteenth period (s)
        m = (60.0/cb) / u
        return 1 <= round(m) <= 12 and abs(m/round(m) - 1) < 0.015
    sc = []
    for b, s_ in top:
        sc.append(s_ * (1 + sum(s2 for b2, s2 in top if b2 != b and explains(b, b2))))
    T = top[int(np.argmax(sc))][0]
    best = pj[0][1]
    cands = [{'bpm': round(b,1), 'strength': round(s/best,3), 'ratio': round(b/T,3)} for b,s in pj if s >= 0.85*best and abs(b/T-1) > 0.015]
    # refine T: local parabolic already; additionally local fine search on comb score at 0.02 BPM
    fine = np.arange(T-0.6, T+0.6, 0.02)
    cf = comb_curve(e, fine)
    Tf = float(fine[np.argmax(nd.gaussian_filter1d(cf, 3))])
    fam = {'acf_top': round(pa[0][0],2), 'comb_top': round(pc[0][0],2), 'joint_top': round(raw_top,2), 'grid_rule_choice': round(T,2), 'grid_scores': [(round(b,1), round(float(v),3)) for (b,_), v in zip(top, sc)], 'comb_fine': round(Tf,2),
           'acf_top3': [round(p[0],1) for p in pa[:3]], 'comb_top3': [round(p[0],1) for p in pc[:3]]}
    return T, Tf, cands, fam, e

def stability(e, T, win=12.0, hopw=4.0):
    n = len(e); W = int(win*FPS); H = int(hopw*FPS)
    lo, hi = T*0.94, T*1.06
    bpms = np.arange(lo, hi, 0.1)
    hits = []
    for s in range(0, n-W+1, H):
        seg = e[s:s+W]
        a, _ = acf_curve(seg, bpms); c = comb_curve(seg, bpms, 16)
        a = a/(a.max()+1e-12); c = (c-np.median(c)); c = c/(c.max()+1e-12)
        j = np.sqrt(np.clip(a,0,None)*np.clip(c,0,None))
        bt = bpms[np.argmax(j)]
        hits.append(float(bt))
    hits = np.array(hits)
    frac = float(np.mean(np.abs(hits/T - 1) <= 0.015)) if len(hits) else 0.0
    return frac >= 0.75, frac, hits

# ---------------- KEY ----------------
BPO = 36
def key_analysis(x):
    """harmonic part of an own median-filter HPSS -> tuned constant-Q (36 bins/oct) -> two chromas:
       full (110-2000 Hz; below 110 Hz is excluded because kick-drum pitch sweeps and sub-bass pollute it)
       bass (40-250 Hz)."""
    D = librosa.stft(x, n_fft=4096, hop_length=1024)
    S = np.abs(D)
    mh, mp = hpss(S, kh=17, kp=17)
    xh = librosa.istft(D*mh, hop_length=1024, length=len(x))
    tuning = float(librosa.estimate_tuning(y=xh, sr=SR, n_fft=8192, bins_per_octave=12))
    hopc = 2048
    fmin = librosa.note_to_hz('C1')*2**(tuning/12)
    C = np.abs(librosa.cqt(xh, sr=SR, hop_length=hopc, fmin=fmin, n_bins=BPO*7, bins_per_octave=BPO))
    freqs = fmin*2**(np.arange(BPO*7)/BPO)
    def chroma(lo, hi):
        ch = np.zeros((12, C.shape[1]))
        for i in np.where((freqs >= lo) & (freqs <= hi))[0]:
            midi = 69 + 12*np.log2(freqs[i]/(440*2**(tuning/12)))
            ch[int(round(midi)) % 12] += C[i]**2
        return ch
    return xh, chroma(110, 2000), chroma(40, 250), hopc, tuning

MAJ = np.array([0,2,4,5,7,9,11])
def decide_key(full, bass, hopc):
    fps = SR/hopc
    # 1. SIGNATURE: mean of frame-normalised full chroma; in-scale mass for each of the 12 diatonic sets
    f = full / (full.sum(0, keepdims=True)+1e-9)
    fm = f.mean(1)
    sig_scores = np.array([fm[(s+MAJ) % 12].sum() for s in range(12)])
    s = int(np.argmax(sig_scores))
    scale = set(((s+MAJ) % 12).tolist())
    # 2. TONIC among the two candidates of that signature (major tonic s, relative-minor tonic s+9).
    #    Evidence = bass root sequence: bass chroma smoothed over 0.5 s (removes kick sweeps), dominant pc per frame,
    #    runs >= 0.8 s are "sustained chord roots".  (a) first sustained root inside the scale (the loop/piece start),
    #    (b) share of total sustained-root duration.   Weights 1.0 and 1.0.  (The last chord is NOT used: files and
    #    videos are cut at arbitrary points.)
    bs = nd.uniform_filter1d(bass, size=max(1, int(0.5*fps)), axis=1)
    be = bs.sum(0); valid = be > 0.1*np.percentile(be, 95)
    dom = bs.argmax(0)
    runs = []; i = 0; n = len(dom)
    while i < n:
        j = i
        while j+1 < n and dom[j+1] == dom[i]: j += 1
        if valid[i:j+1].mean() > 0.5 and (j-i+1)/fps >= 0.8: runs.append((int(dom[i]), (j-i+1)/fps, i/fps))
        i = j+1
    inscale = [r for r in runs if r[0] in scale]
    first = inscale[0][0] if inscale else None
    dur = np.zeros(12)
    for pc, d, _ in inscale: dur[pc] += d
    dur = dur/(dur.sum()+1e-9)
    cand = {'major': s, 'minor': (s+9) % 12}
    ev = {}
    for mode, t in cand.items():
        ev[mode] = float((1.0 if first == t else 0.0) + dur[t])
    mode = 'major' if ev['major'] > ev['minor'] else 'minor'   # tie -> minor (never occurs in practice)
    tonic = cand[mode]
    info = {'sig_scores_top3': sorted([(NOTES[i]+' major', round(float(sig_scores[i]),3)) for i in range(12)], key=lambda r: -r[1])[:3],
            'full_chroma_110_2000': {NOTES[i]: round(float(fm[i]),3) for i in range(12)},
            'sustained_root_duration_share': {NOTES[i]: round(float(dur[i]),3) for i in range(12) if dur[i] > 0},
            'first_sustained_root': NOTES[first] if first is not None else None,
            'n_sustained_runs': len(runs), 'tonic_evidence': ev,
            'first_runs': [(NOTES[p], round(d,2), round(t0,1)) for p,d,t0 in runs[:8]]}
    return s, tonic, mode, info

def sig_name(s):
    return f"{NOTES[s]} major / {NOTES[(s+9)%12]} minor"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('audio'); ap.add_argument('--json', required=True)
    ap.add_argument('--vocals', default=None, help='optional vocals.wav, only used for the speech-subtraction test')
    ap.add_argument('--verbose', action='store_true')
    a = ap.parse_args()
    x = load(a.audio)
    res = {'file': os.path.basename(a.audio), 'duration_s': round(len(x)/SR, 2)}
    env = onset_envelopes(x)
    T, Tf, cands, fam, e = tempo_analysis(env)
    stable, frac, hits = stability(e, Tf)
    # speech tests: result with speech band added; with speech band only (should differ if speech not driving)
    e_sp = comp_env(env, speech=True)
    _, Tsp, _, famsp, _ = tempo_analysis({**env, 'low_P': env['low_P']}) if False else (None, None, None, None, None)
    bp, an, cn = estimate_T(e_sp); Tspeech_added = float(peaks_interp(np.sqrt(np.clip(an,0,None)*np.clip(cn,0,None)), bp)[0][0])
    bp, an, cn = estimate_T(norm_env(env['speech_P'])); Tspeech_only = float(peaks_interp(np.sqrt(np.clip(an,0,None)*np.clip(cn,0,None)), bp)[0][0])
    res.update({'tempo_bpm': round(Tf, 1), 'tempo_joint_bin_peak': round(float(T), 2), 'families': fam,
                'other_candidates': cands, 'stable': bool(stable), 'stable_fraction': round(frac, 3),
                'window_estimates': [round(h,1) for h in hits],
                'speech_test': {'T_without_speech_band': round(Tf,2), 'T_with_speech_band_added': round(Tspeech_added,2), 'T_speech_band_only': round(Tspeech_only,2)}})
    xh, full, bass, hopc, tuning = key_analysis(x)
    s, tonic, mode, info = decide_key(full, bass, hopc)
    res.update({'key_signature': sig_name(s), 'tonic': NOTES[tonic], 'mode': mode, 'key_info': info, 'tuning_cents': round(float(tuning*100),1)})
    json.dump(res, open(a.json, 'w'), indent=1)
    if a.verbose: print(json.dumps(res, indent=1))
    else: print(res['file'], res['tempo_bpm'], res['stable'], res['key_signature'], res['tonic'], res['mode'])

if __name__ == '__main__':
    main()
