"""trim.py raw48.wav out.wav cuts.json : shorten pauses longer than .15 s (keep .13 + 45 %), 10 ms crossfades inside the silence; cuts.json maps raw time -> trimmed time"""
import sys, json, numpy as np, soundfile as sf
x, sr = sf.read(sys.argv[1]); h = 480; n = len(x) // h; e = 20 * np.log10(np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-7) < -40
runs = []; i = 0
while i < n:
    if e[i]:
        j = i
        while j < n and e[j]: j += 1
        if (j - i) * .01 > .15: runs.append((i * .01, j * .01))
        i = j
    else: i += 1
out = []; pos = 0; cuts = []; xf = int(.01 * sr); prev = None
for a, b in runs:
    d = b - a; keep = .06 if a < .05 else (.25 if b > n * .01 - .05 else .085 + .45 * d); drop = d - keep
    if drop < .02: continue
    m = a if a < .05 else (a + b) / 2; c0, c1 = (0, drop) if a < .05 else (m - drop / 2, m + drop / 2); cuts.append((c0, c1)); 
y = []; pos = 0
for c0, c1 in cuts + [(len(x) / sr, None)]:
    s = x[pos:int(c0 * sr) + (xf if c1 else 0)].copy()
    if y: s[:xf] *= np.linspace(0, 1, xf); y[-1][-xf:] *= np.linspace(1, 0, xf); y[-1][-xf:] += s[:xf]; s = s[xf:]
    if len(s): y.append(s)
    if c1: pos = int(c1 * sr)
z = np.concatenate(y); sf.write(sys.argv[2], z, sr, subtype='FLOAT'); json.dump(cuts, open(sys.argv[3], 'w')); print(len(x) / sr, '->', len(z) / sr, len(cuts))
