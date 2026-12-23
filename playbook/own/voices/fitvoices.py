"""Cut the narrator out of the quoted lines and fit the character takes into the same slots.
python3 fitvoices.py CAST.json
CAST.json = {"full_narrator": "n1.wav", "raw": "raw_takes", "out": ".",
  "lines": [{"id": "monk_1", "who": "monk", "text": "I can bake", "t0": 18.76, "room": 19.54, "cut": [18.71, 19.53],
             "parts": [{"take": "dylanB_2.mp3", "a": 0.10, "b": 0.78, "t": 18.76, "max": 0.74}]}]}
a/b = seconds in the take, t = where that phrase starts in the film (the narrator's own word start, so mouths and captions stay right),
max = longest it may last. A phrase that is too long is sped up with the pitch kept; above 1.18x it fails: record a quicker take.
"narrator_moves": [{"from": [19.55, 22.14], "to": 19.77}] = start that narrator sentence later and speak it a touch faster so it still ends on time (max 1.12x).
"tone_share": 0.3 = keep more of the character's own colour (0.65 pulls the voice close to the narrator's sound).
"echo_db": -11 on a line = chapel echo; passed on in lines.json, added afterwards by chapel.py (run it on the output of castvo.py).
Writes narr_cut.wav, one dry wav per line and lines.json for castvo.py. Paths are relative to CAST.json."""
import sys, json, os, subprocess, tempfile, numpy as np, soundfile as sf, librosa, scipy.signal as ss
SR = 48000; base = os.path.dirname(os.path.abspath(sys.argv[1])); J = json.load(open(sys.argv[1]))
P = lambda *a: os.path.join(base, *a); OUT = P(J.get('out', '.'))
def fade(y, a=.004, b=.012):
    y = y.copy(); n, m = int(a * SR), int(b * SR); y[:n] *= np.linspace(0, 1, n); y[-m:] *= np.linspace(1, 0, m); return y
def level(y):
    e = np.sqrt((y[:len(y) // 480 * 480].reshape(-1, 480) ** 2).mean(1)); return np.sqrt((e[e > e.max() * .06] ** 2).mean())
def faster(y, r):
    with tempfile.TemporaryDirectory() as d:
        sf.write(d + '/a.wav', y, SR, subtype='FLOAT')
        subprocess.run(['ffmpeg', '-v', 'error', '-i', d + '/a.wav', '-af', f'rubberband=tempo={r}:formant=preserved:pitchq=quality', '-c:a', 'pcm_f32le', '-ar', str(SR), d + '/b.wav'], check=True)
        return sf.read(d + '/b.wav')[0]
def bands(y):
    f, p = ss.welch(y, SR, nperseg=2048); q = lambda a, c: 10 * np.log10(p[(f >= a) & (f < c)].mean() + 1e-15); r = q(400, 1250)
    return np.array([q(a, c) - r for a, c in ((120, 250), (2500, 5000), (5000, 9000), (12000, 16000))])
def tone(y, ref, share=.65, lim=8):
    """same microphone as the narrator: broad curve 65 % of the way to his tone (at most 8 dB), then air above 10 kHz made from the voice itself when the take has none"""
    g = np.clip((ref - bands(y)) * share, -lim, lim); fq = np.array([0, 120, 220, 500, 1100, 3500, 7000, 14000, SR / 2]); gq = np.array([g[0], g[0], g[0], 0, 0, g[1], g[2], g[2], g[2]])
    h = ss.firwin2(2049, fq, 10 ** (gq / 20), fs=SR); y = ss.fftconvolve(np.pad(y, 1024), h, 'same')[1024:-1024]
    miss = ref[3] - 4 - bands(y)[3]
    if miss > 0:
        b = ss.sosfiltfilt(ss.butter(4, 4000, 'hp', fs=SR, output='sos'), y); x = ss.sosfiltfilt(ss.butter(4, 10000, 'hp', fs=SR, output='sos'), b * np.abs(b))
        t = y + x; k = x * np.sqrt(np.mean(y ** 2) / (np.mean(x ** 2) + 1e-15)); lo, hi = 1e-5, 1.0
        for _ in range(25):
            m = np.sqrt(lo * hi); lo, hi = (m, hi) if bands(y + k * m)[3] < ref[3] - 4 else (lo, m)
        y = y + k * lo
    return y
N, sr = sf.read(P(J['full_narrator'])); assert sr == SR; N = N.copy(); REF = bands(N if N.ndim == 1 else N.mean(1)); bad = []; L = []
for l in J['lines']:
    a, b = (int(x * SR) for x in l['cut']); f = int(.006 * SR); w = np.zeros(b - a); w[:f] = np.linspace(1, 0, f); w[-f:] = np.linspace(0, 1, f)
    N[a:b] = (N[a:b].T * w).T
    t0 = l['parts'][0]['t']; line = np.zeros(int((l['room'] - t0 + .3) * SR)); end = 0; ref = None
    for p in l['parts']:
        y = librosa.load(P(J['raw'], p['take']), sr=SR)[0][int(p['a'] * SR):int(p['b'] * SR)]; d = len(y) / SR; r = d / p['max']
        if r > 1.18: bad.append(f"{l['id']}: '{p.get('text', '')}' needs {r:.2f}x")
        if r > 1.0: y = faster(y, r)
        y = fade(y); g = level(y); ref = ref or g; y = y * ref / g * 10 ** (p.get('gain_db', 0) / 20)
        i = int((p['t'] - t0) * SR)
        if i < end - int(.02 * SR): bad.append(f"{l['id']}: phrases overlap")
        line[i:i + len(y)] += y; end = i + len(y); print(f"{l['id']:12s} {p['t']:.2f}-{p['t'] + len(y) / SR:.2f}  speed {max(r, 1):.2f}x")
    if t0 + end / SR > l['room'] + .01: bad.append(f"{l['id']} runs past its room by {t0 + end / SR - l['room']:.2f} s")
    line = tone(line[:end], REF, J.get('tone_share', .65)); sf.write(os.path.join(OUT, l['id'] + '.wav'), line * .5 / np.abs(line).max(), SR, subtype='PCM_24')
    L.append(dict(who=l['who'], file=l['id'] + '.wav', t0=t0, t1=round(t0 + end / SR, 3), text=l['text'], gain_db=l.get('gain_db', 0), **({'echo_db': l['echo_db']} if 'echo_db' in l else {})))
for v in J.get('narrator_moves', []):
    (a, b), c = v['from'], v['to']; seg = N[int(a * SR):int(b * SR)]; r = (b - a) / (b - c)
    if r > 1.12: bad.append(f'narrator sentence at {a} needs {r:.2f}x')
    ch = [faster(np.pad(x, (0, 2400)), r) for x in np.atleast_2d(seg.T)]; n = int(b * SR) - int(c * SR); y = np.stack([fade(x[:n]) for x in ch], 1); y = y[:, 0] if N.ndim == 1 else y
    N[int(a * SR):int(b * SR)] = 0; N[int(c * SR):int(c * SR) + len(y)] = y; print(f'narrator {a}-{b} now starts {c}, {r:.2f}x')
sf.write(os.path.join(OUT, 'narr_cut.wav'), N, SR, subtype='PCM_24')
json.dump(dict(narrator='narr_cut.wav', full_narrator=os.path.relpath(P(J['full_narrator']), OUT), lines=L), open(os.path.join(OUT, 'lines.json'), 'w'), indent=1)
print('FIT', 'FAIL ' + '; '.join(bad) if bad else 'PASS'); sys.exit(bool(bad))
