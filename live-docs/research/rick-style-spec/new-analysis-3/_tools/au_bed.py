#!/usr/bin/env python3
"""au_bed.py BED.wav VO.wav OUT.json  - bed swing / closest gap, v4 track, both tools in one file but independent code paths:
 tool A: own BS.1770 K filter (analogue prototype -> bilinear at fs), ungated 3 s mean square via cumulative sums, 0.1 s step.
 tool B: ffmpeg ebur128 short-term S (ungated 3 s), t >= 3.0 s, 0.1 s step.
 Voice-active: L_vo >= I_vo - 10 LU (I_vo = BS.1770 gated integrated; A: own gating code, B: ffmpeg I).
 range_v4 = p95-p5, range_v3 = max-min; closest_v4 = p5(gap), closest_v3 = min(gap)."""
import sys, json, re, subprocess, numpy as np, soundfile as sf
from scipy import signal
def kfilter_coeffs(fs):
    # BS.1770 stage 1 (high shelf) and stage 2 (RLB high pass), derived from the analogue prototype (Mansbridge et al.)
    f0 = 1681.974450955533; G = 3.999843853973347; Q = 0.7071752369554196
    K = np.tan(np.pi*f0/fs); Vh = 10**(G/20); Vb = Vh**0.4996667741545416; a0 = 1+K/Q+K*K
    b1 = [(Vh+Vb*K/Q+K*K)/a0, 2*(K*K-Vh)/a0, (Vh-Vb*K/Q+K*K)/a0]; a1 = [1, 2*(K*K-1)/a0, (1-K/Q+K*K)/a0]
    f0 = 38.13547087602444; Q = 0.5003270373238773; K = np.tan(np.pi*f0/fs)
    b2 = [1, -2, 1]; a2 = [1, 2*(K*K-1)/(1+K/Q+K*K), (1-K/Q+K*K)/(1+K/Q+K*K)]
    return b1, a1, b2, a2
def seriesA(path, win=3.0, step=0.1):
    x, fs = sf.read(path, always_2d=True); b1, a1, b2, a2 = kfilter_coeffs(fs)
    y = signal.lfilter(b2, a2, signal.lfilter(b1, a1, x, axis=0), axis=0); p = (y**2).sum(1)
    c = np.concatenate([[0], np.cumsum(p)]); W = int(round(win*fs)); S = int(round(step*fs))
    st = np.arange(0, len(p)-W+1, S); ms = (c[st+W]-c[st])/W
    L = -0.691+10*np.log10(ms+1e-20); t = (st+W)/fs        # t = window END time (ffmpeg convention)
    # gated integrated (400 ms blocks, 75 % overlap, -70 abs, -10 rel)
    Bw = int(.4*fs); Bs = int(.1*fs); bs = np.arange(0, len(p)-Bw+1, Bs); bm = (c[bs+Bw]-c[bs])/Bw; bl = -0.691+10*np.log10(bm+1e-20)
    g1 = bm[bl > -70]; rel = -0.691+10*np.log10(g1.mean())-10; I = -0.691+10*np.log10(bm[(bl > -70) & (bl > rel)].mean())
    return t, L, float(I)
def seriesC(path, win=3.0, step=0.1):
    """tool C (amendment A2): 30-150 Hz level of the bed stem, offset to the full-band level by the median difference to tool A."""
    x, fs = sf.read(path, always_2d=True); sos = signal.butter(4, [30, 150], 'band', fs=fs, output='sos')
    p = (signal.sosfilt(sos, x, axis=0)**2).sum(1); c = np.concatenate([[0], np.cumsum(p)]); W = int(round(win*fs)); S = int(round(step*fs))
    st = np.arange(0, len(p)-W+1, S); L = 10*np.log10((c[st+W]-c[st])/W+1e-20); t = (st+W)/fs
    tA, LA, _ = seriesA(path); n = min(len(L), len(LA)); keep = LA[:n] > -70
    off = float(np.median(LA[:n][keep]-L[:n][keep])); return t, L+off, None
def seriesB(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    body = r[:r.rfind('Summary:')]; t = np.array([float(v) for v in re.findall(r't:\s*([\d.]+)', body)]); S = np.array([float(v) for v in re.findall(r'S:\s*(-?[\d.]+|-inf)', body)])
    I = float(re.search(r'I:\s*(-?[\d.]+)', r[r.rfind('Summary:'):]).group(1)); m = t >= 3.0-1e-6
    return t[m], S[m], I
def stats(tb, Lb, tv, Lv, Iv):
    keep = Lb > -70; tb, Lb = tb[keep], Lb[keep]
    d = {round(a, 1): b for a, b in zip(tv, Lv)}; gap = []; gt = []
    for a, b in zip(tb, Lb):
        v = d.get(round(a, 1))
        if v is not None and v >= Iv-10: gap.append(v-b); gt.append(a)
    gap = np.array(gap)
    r = dict(n_bed=int(len(Lb)), n_gap=int(len(gap)), range_v4=float(np.percentile(Lb, 95)-np.percentile(Lb, 5)), range_v3=float(Lb.max()-Lb.min()),
             bed_p5=float(np.percentile(Lb, 5)), bed_p95=float(np.percentile(Lb, 95)), bed_min=float(Lb.min()), bed_max=float(Lb.max()),
             bed_min_at_end_s=float(tb[np.argmin(Lb)]), bed_max_at_end_s=float(tb[np.argmax(Lb)]), I_vo=Iv)
    if len(gap): r.update(closest_v4=float(np.percentile(gap, 5)), closest_v3=float(gap.min()), closest_at_end_s=float(gt[int(np.argmin(gap))]), gap_median=float(np.median(gap)))
    return {k: (round(v, 2) if isinstance(v, float) else v) for k, v in r.items()}
if __name__ == '__main__':
    bed, vo, outp = sys.argv[1:4]
    tA, LA, _ = seriesA(bed); tvA, LvA, IvA = seriesA(vo); tB, LB, _ = seriesB(bed); tvB, LvB, IvB = seriesB(vo); tC, LC, _ = seriesC(bed)
    res = dict(bed=bed, vo=vo, A=stats(tA, LA, tvA, LvA, IvA), B=stats(tB, LB, tvB, LvB, IvB), C=stats(tC, LC, tvA, LvA, IvA))
    json.dump(res, open(outp, 'w'), indent=1); print(json.dumps(res))
