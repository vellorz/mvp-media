#!/usr/bin/env python3
"""Audio audit from demucs stems. usage: audio_stats.py SEPDIR OUT.csv
SEPDIR/htdemucs/<name>/{vocals,no_vocals}.wav"""
import sys, glob, os, csv
import numpy as np, soundfile as sf, librosa
sep, out = sys.argv[1], sys.argv[2]
rows = []
def db(x):
    return 20 * np.log10(np.maximum(x, 1e-6))
for d in sorted(glob.glob(sep + "/htdemucs/*")):
    n = os.path.basename(d)
    v, sr = sf.read(d + "/vocals.wav"); b, _ = sf.read(d + "/no_vocals.wav")
    v = v.mean(1) if v.ndim > 1 else v; b = b.mean(1) if b.ndim > 1 else b
    hop = int(sr * 0.1)
    rv = librosa.feature.rms(y=v, frame_length=hop * 2, hop_length=hop)[0]
    rb = librosa.feature.rms(y=b, frame_length=hop * 2, hop_length=hop)[0]
    speech = db(rv) > db(rv).max() - 25
    gap = db(rv[speech]) - db(rb[speech])
    # bed level per 1 s window (dB) -> range
    k = 10
    bw = np.array([db(np.sqrt(np.mean(rb[i:i + k] ** 2))) for i in range(0, len(rb) - k, k)])
    # bed spectrum: share of energy < 250 Hz, centroid
    S = np.abs(librosa.stft(b, n_fft=4096, hop_length=2048)) ** 2
    f = librosa.fft_frequencies(sr=sr, n_fft=4096)
    low = S[f < 250].sum() / S.sum(); sub = S[f < 100].sum() / S.sum(); hi = S[f > 4000].sum() / S.sum()
    cen = float(librosa.feature.spectral_centroid(y=b, sr=sr).mean())
    # SFX proxy: strong transient onsets in the bed stem (onset strength peaks), per 10 s
    oenv = librosa.onset.onset_strength(y=b, sr=sr, hop_length=512)
    on = librosa.onset.onset_detect(onset_envelope=oenv, sr=sr, hop_length=512, delta=0.5 * oenv.std() + oenv.mean() * 0.0, wait=4)
    strong = [o for o in on if oenv[o] > np.percentile(oenv, 97)]
    dur = len(b) / sr
    # tempo
    tempo = float(np.atleast_1d(librosa.beat.beat_track(y=b, sr=sr)[0])[0])
    # vocal brightness
    vcen = float(librosa.feature.spectral_centroid(y=v, sr=sr)[0][speech[: len(librosa.feature.spectral_centroid(y=v, sr=sr)[0])] if False else slice(None)].mean())
    # silence of the bed (fully stopped music) longest run
    quiet = db(rb) < db(rb).max() - 40
    run = mx = 0
    for q in quiet:
        run = run + 1 if q else 0; mx = max(mx, run)
    rows.append(dict(video=n, dur=round(dur, 1), vo_minus_bed_med=round(float(np.median(gap)), 1),
                     vo_minus_bed_p10=round(float(np.percentile(gap, 10)), 1), vo_minus_bed_p90=round(float(np.percentile(gap, 90)), 1),
                     bed_range_p5_p95=round(float(np.percentile(bw, 95) - np.percentile(bw, 5)), 1),
                     bed_low250=round(float(low), 3), bed_sub100=round(float(sub), 3), bed_hi4k=round(float(hi), 3),
                     bed_centroid=round(cen), strong_onsets_per10s=round(len(strong) / dur * 10, 2),
                     all_onsets_per10s=round(len(on) / dur * 10, 2), tempo=round(tempo), vo_centroid=round(vcen),
                     bed_dropout_max_s=round(mx * 0.1, 1)))
    print(rows[-1], flush=True)
with open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
