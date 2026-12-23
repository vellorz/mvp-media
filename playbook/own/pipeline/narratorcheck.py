#!/usr/bin/env python3
"""narratorcheck.py VOICE.wav [WORDS.json] : is this our finished narrator? For every sample and every film (owner, Dec 23: the bakery sample "sounded like a different voice", it was the raw take).
VOICE = the narrator alone (before music). Three numbers against the approved, finished narrators (narrator.json, numbers only):
  voice match with each approved narrator, middle pitch, tone (level of 160 Hz and 5 kHz). With WORDS.json also words a second, Rick 3.4-4.1.
usage to add an approved voice: narratorcheck.py --learn NAME VOICE.wav"""
import json, os, sys
import numpy as np, soundfile as sf, librosa
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'voices')); J = os.path.join(H, 'narrator.json')   # private (a voice print): kept on mvp-bridge, getkit.sh fetches it
def measure(p):
    import voicelib as v
    y, sr = sf.read(p, dtype='float32'); y = y if y.ndim == 1 else y.mean(1); y16 = librosa.resample(y, orig_sr=sr, target_sr=16000)
    E = [v.emb(y16[i:i + 128000], 16000) for i in range(0, max(1, len(y16) - 64000), 128000)]; e = np.mean(E, 0); e /= np.linalg.norm(e)
    f0 = librosa.yin(y16[:16000 * 40], fmin=60, fmax=350, sr=16000, frame_length=1024); r = librosa.feature.rms(y=y16[:16000 * 40], frame_length=1024, hop_length=256)[0][:len(f0)]
    f = f0[:len(r)][r > np.percentile(r, 60)]; S = np.abs(librosa.stft(librosa.resample(y, orig_sr=sr, target_sr=24000), n_fft=2048)) ** 2; q = librosa.fft_frequencies(sr=24000, n_fft=2048)
    P = S[:, S.sum(0) > np.percentile(S.sum(0), 40)].mean(1); b = lambda lo, hi: 10 * np.log10(P[(q >= lo) & (q < hi)].mean()); m = b(400, 1200)
    return dict(emb=[round(float(x), 4) for x in e], pitch=round(float(np.median(f)), 1), low=round(float(b(125, 200) - m), 1), high=round(float(b(4000, 6300) - m), 1))
if __name__ == '__main__':
    A = json.load(open(J)) if os.path.exists(J) else {}
    if sys.argv[1] == '--learn': A[sys.argv[2]] = measure(sys.argv[3]); json.dump(A, open(J, 'w')); print({k: v for k, v in A[sys.argv[2]].items() if k != 'emb'}); sys.exit()
    m = measure(sys.argv[1]); bad = []; s = [float(np.dot(m['emb'], a['emb'])) for a in A.values()]
    R = {k: (min(a[k] for a in A.values()), max(a[k] for a in A.values())) for k in ('pitch', 'low', 'high')}; TOL = dict(pitch=6, low=2.5, high=2.5)
    print('voice match', [round(x, 3) for x in s], ' '.join(f'{k} {m[k]} (approved {R[k][0]} to {R[k][1]})' for k in R))
    if max(s) < .85: bad.append(f'another voice: match {max(s):.2f}, needs 0.85')
    bad += [f'{k} {m[k]}, approved {R[k][0]} to {R[k][1]}: the finishing step is missing or different' for k in R if not R[k][0] - TOL[k] <= m[k] <= R[k][1] + TOL[k]]
    if len(sys.argv) > 2:
        w = json.load(open(sys.argv[2])); w = w if isinstance(w, list) else w['words']; g = lambda x, *k: float(next(x[q] for q in k if q in x)); p = len(w) / (g(w[-1], 'e', 'end') - g(w[0], 's', 'start'))
        print(f'{p:.2f} words a second'); bad += [f'{p:.2f} words a second, Rick 3.4-4.1'] if not 3.4 <= p <= 4.1 else []
    for b in bad: print('NARRATORCHECK FAIL', b)
    print('NARRATORCHECK', f'FAIL {len(bad)}' if bad else 'OK'); sys.exit(bool(bad))
