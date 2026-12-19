#!/usr/bin/env python3
"""mu_beats.py - beat-change methods (PREREG_music_v6.md s2/s5), fixed before first run.
seg_stats(wav, segs) -> per segment: level_db (mean power, dBFS), onset_rate (librosa onset_detect per s).
E-A: UVR non-vocal stem; E-B: htdemucs non-vocal stem; E-C: the mix itself, only in voice gaps
(frames where the UVR vocal stem's 50 ms RMS is more than 20 dB under its 95th percentile), onset rate = onsets
inside gap frames / gap seconds. Change at a boundary: |d level| >= 3 dB (energy), |d onset rate|/rate_before >= 25 % (density)."""
import numpy as np, soundfile as sf, librosa
def load22(p):
    x, sr = sf.read(p, always_2d=True); return librosa.resample(x.mean(1), orig_sr=sr, target_sr=22050)
def seg_stats(y, segs, mask=None, sr=22050):
    out = []; hop = 512
    on = librosa.onset.onset_detect(y=y, sr=sr, hop_length=hop, units='time')
    for a, e in segs:
        i0, i1 = int(a*sr), int(e*sr); s = y[i0:i1]
        if mask is None:
            p = float(np.mean(s**2)); dur = (e-a); n = int(((on >= a) & (on < e)).sum())
        else:
            m = mask[i0:i1]
            if m.sum() < 0.5*sr: out.append(dict(level_db=None, onset_rate=None, gap_s=round(float(m.sum()/sr), 2))); continue
            p = float(np.mean(s[m]**2)); dur = m.sum()/sr
            idx = (on*sr).astype(int); sel = (on >= a) & (on < e); n = int(sum(mask[min(k, len(mask)-1)] for k in idx[sel]))
        out.append(dict(level_db=round(10*np.log10(p+1e-12), 2), onset_rate=round(n/dur, 3)))
    return out
def gap_mask(vocal_path, n, sr=22050):
    v = load22(vocal_path)[:n]; v = np.pad(v, (0, max(n-len(v), 0))); w = int(0.05*sr)
    r = np.sqrt(np.convolve(v**2, np.ones(w)/w, 'same')); db = 20*np.log10(r+1e-9); thr = np.percentile(db, 95)-20
    return db < thr
def changes(st):
    res = []
    for a, b in zip(st[:-1], st[1:]):
        if a['level_db'] is None or b['level_db'] is None: res.append(dict(energy_change=None, density_change=None)); continue
        de = b['level_db']-a['level_db']; dd = (b['onset_rate']-a['onset_rate'])/a['onset_rate'] if a['onset_rate'] > 0 else (0 if b['onset_rate'] == 0 else 9.9)
        res.append(dict(energy_delta_db=round(de, 2), energy_change=bool(abs(de) >= 3), density_rel=round(dd, 3), density_change=bool(abs(dd) >= 0.25)))
    return res
def three(nv_uvr, nv_dm, mix, voc_uvr, segs):
    yA = load22(nv_uvr); yB = load22(nv_dm); yM = load22(mix); m = gap_mask(voc_uvr, len(yM))
    sA, sB, sC = seg_stats(yA, segs), seg_stats(yB, segs), seg_stats(yM, segs, m)
    return dict(EA=dict(seg=sA, bnd=changes(sA)), EB=dict(seg=sB, bnd=changes(sB)), EC=dict(seg=sC, bnd=changes(sC), gap_share=round(float(m.mean()), 3)))
