# relative pause detector (rule 426 / EG-24 tooling): 250-3500 Hz band, 20 ms RMS, pause = >=150 ms at >=10 dB under the voiced median.
# Checks every VO sentence gap (words.json gap >= 0.25 s) shows a detected pause in the MIX (bed and SFX do not fill them).
import sys, json, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
mix, words = sys.argv[1], sys.argv[2]
x, sr = sf.read(mix); x = x.mean(1) if x.ndim > 1 else x
y = sosfilt(butter(4, [250, 3500], 'bandpass', fs=sr, output='sos'), x)
h = int(sr * 0.02); n = len(y) // h; r = np.sqrt((y[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-9; db = 20 * np.log10(r)
W = json.load(open(words)); W = W.get('words', W) if isinstance(W, dict) else W
OFF = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0   # VO start inside the mix (s)
st = lambda w: (float(w[1]) if isinstance(w, list) else float(w.get('start', 0))) + OFF; en = lambda w: (float(w[2]) if isinstance(w, list) else float(w.get('end', 0))) + OFF
vo = np.zeros(n, bool)
for w in W: vo[int(st(w) / 0.02):int(en(w) / 0.02) + 1] = True
med = np.median(db[vo[:n]]); low = db < med - 10
runs = []; i = 0
while i < n:
    if low[i]:
        j = i
        while j < n and low[j]: j += 1
        if (j - i) * 0.02 >= 0.15: runs.append((i * 0.02, j * 0.02))
        i = j
    else: i += 1
gaps = [(en(a), st(b)) for a, b in zip(W, W[1:]) if st(b) - en(a) >= 0.25]
hit = [g for g in gaps if any(r0 < g[1] and r1 > g[0] for r0, r1 in runs)]
ok = len(gaps) > 0 and len(hit) == len(gaps)
print(json.dumps({'pause_detector': f"{'PASS' if ok else 'FAIL'} {len(hit)}/{len(gaps)} VO gaps read as pauses in the mix ({len(runs)} pauses >=150 ms at >=10 dB under VO median {med:.1f} dBFS, 250-3500 Hz) [pausedet.py on {mix.split('/')[-1]}]"}))
