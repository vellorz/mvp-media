import json, numpy as np, soundfile as sf, re
D = json.load(open('words_raw.json')); W = D if isinstance(D, list) else D['words']; W = [w for w in W if w.get('type', 'word') == 'word' and w['start'] > .145]; cuts = json.load(open('cuts.json')); TP = 1.10
def m(t): return (t - sum(max(0, min(t, b) - a) for a, b in cuts if t > a)) / TP
x, sr = sf.read('vo.wav'); h = 240; n = len(x) // h; e = 20 * np.log10(np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-7) < -42; s = []; i = 0
while i < n:
    if e[i]:
        j = i
        while j < n and e[j]: j += 1
        if (j - i) * .005 >= .05: s.append((i * .005, j * .005))
        i = j
    else: i += 1
L = [[l, k] for k, l in enumerate(open('/home/user/vk/script.txt').read().split())]; assert len(L) == len(W), (len(L), len(W))
O = [dict(w=w['text'], s=m(w['start']), e=m(w['end'])) for w in W]
for p, q in zip(O, O[1:]):          # at each word join, a real silence near it decides both times
    mid = (p['e'] + q['s']) / 2; c = [r for r in s if r[0] - .12 < mid < r[1] + .12 and r[0] > p['s'] + .04 and r[1] < q['e'] - .03]
    if c: r = max(c, key=lambda r: r[1] - r[0]); p['e'], q['s'] = r
    elif q['s'] - p['e'] > .02: p['e'] = q['s']
f = [r for r in s if r[0] < .02]; O[0]['s'] = f[0][1] if f else 0; l = [r for r in s if r[1] > len(x) / sr - .02]; O[-1]['e'] = l[0][0] if l else len(x) / sr
bad = [o for o in O if o['e'] - o['s'] < .05]; print('short', bad); json.dump([dict(w=o['w'], s=round(o['s'], 3), e=round(o['e'], 3)) for o in O], open('words.json', 'w'))
json.dump([dict(word=o['w'], start=round(o['s'], 3), end=round(o['e'], 3)) for o in O], open('words_ws.json', 'w'))
print(len(O), len(x) / sr, 'w/s', len(O) / (O[-1]['e'] - O[0]['s']), O[:4], O[-2:])
